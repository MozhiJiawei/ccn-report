from __future__ import annotations

import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import zipfile
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from report_archive_layout import find_report_dirs, report_date  # noqa: E402
import release_compressed_archive as release  # noqa: E402
from download_full_archive import (  # noqa: E402
    ensure_cached_package,
    extract_packages,
    filesystem_path,
    merge_tree,
    package_records,
    safe_member_path,
    sha256,
)
from release_compressed_archive import (  # noqa: E402
    copy_report_dirs,
    group_reports_by_month,
    select_release_changes,
    write_zip,
)


class ReportArchiveLayoutTests(unittest.TestCase):
    def test_discovers_reports_under_arbitrary_roots_and_stops_at_report(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first = root / "新分类" / "对象" / "20260713-first-report-mozhi"
            second = root / "另一个分类" / "多层" / "方向" / "20260713-second-report-墨之"
            nested_fake = first / "assets" / "20260714-not-a-separate-report-codex"
            invalid = root / "新分类" / "对象" / "20260230-invalid-date-mozhi"
            for directory in (first, second, nested_fake, invalid, root / ".git" / "x" / "20260713-hidden-report-x"):
                directory.mkdir(parents=True)

            self.assertEqual(find_report_dirs(root), [second, first])
            self.assertEqual(report_date(first.name), "20260713")
            self.assertIsNone(report_date(invalid.name))

    def test_root_report_directory_is_not_discovered(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "20260713-root-report-x").mkdir()
            shallow = root / "category" / "20260713-valid-shallow-x"
            shallow.mkdir(parents=True)
            valid = root / "category" / "subject" / "20260713-valid-report-x"
            valid.mkdir(parents=True)
            self.assertEqual(find_report_dirs(root), [shallow, valid])


class MonthlyPackageTests(unittest.TestCase):
    def test_release_preserves_same_name_pptx_preview(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            report = root / "AI模型" / "20260908-survey-codex"
            report.mkdir(parents=True)
            (report / "report.pptx").write_bytes(b"slide")
            (report / "report.png").write_bytes(b"preview")
            (report / "diagram.png").write_bytes(b"other asset")

            self.assertEqual(release.candidate_assets(root), [report / "diagram.png"])

    def test_offline_release_contains_only_monthly_packages_and_assembler(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "repo"
            report = root / "AI模型" / "20260908-survey-codex"
            report.mkdir(parents=True)
            (report / "report.html").write_text("<html>Report</html>", encoding="utf-8")
            scripts = root / "scripts"
            scripts.mkdir()
            (scripts / "download_full_archive.py").write_text("# assembler\n", encoding="utf-8")
            work = Path(temporary) / "build"
            with patch.object(release, "REPO_ROOT", root), patch.object(sys, "argv", ["release", "--no-upload", "--work-dir", str(work)]), redirect_stdout(io.StringIO()):
                self.assertEqual(release.main(), 0)
            assets = work / "assets"
            self.assertEqual({p.name for p in assets.iterdir()}, {
                "ccn-report-202609-q70.zip", "download_full_archive.py", "manifest.json", "SHA256SUMS.txt", "release-notes.md",
            })
            manifest = json.loads((assets / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["manifest_schema_version"], 6)
            self.assertEqual(manifest["report_count"], 1)
            self.assertEqual(len(manifest["packages"]), 1)
            sums = (assets / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines()
            self.assertEqual({line.split("  ", 1)[1] for line in sums}, {"ccn-report-202609-q70.zip", "download_full_archive.py"})

    def test_release_helpers_import_without_pillow_installed(self) -> None:
        script = """
import importlib.abc
import sys
class BlockPillow(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        if fullname == 'PIL' or fullname.startswith('PIL.'):
            raise ModuleNotFoundError("blocked Pillow for test")
        return None
sys.meta_path.insert(0, BlockPillow())
import release_compressed_archive
"""
        completed = subprocess.run(
            [sys.executable, "-c", script],
            cwd=SCRIPTS,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_zip_preserves_repository_relative_paths_without_wrapper(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "repo"
            report = root / "任意分类" / "对象" / "20260713-demo-report-x"
            report.mkdir(parents=True)
            (report / "report.html").write_text("ok", encoding="utf-8")
            package_root = Path(temporary) / "package"
            copy_report_dirs(root, package_root, [report])
            archive = Path(temporary) / "date.zip"
            write_zip(package_root, archive)
            with zipfile.ZipFile(archive) as handle:
                self.assertEqual(handle.namelist(), ["任意分类/对象/20260713-demo-report-x/report.html"])

    def test_incremental_selection_skips_unchanged_and_removes_old_big_zip(self) -> None:
        paths = [Path("ccn-report-202606-q70.zip"), Path("ccn-report-202607-q70.zip")]
        packages = [
            {"filename": paths[0].name, "sha256": "same"},
            {"filename": paths[1].name, "sha256": "new"},
        ]
        previous = {
            # Schema 4 used the same monthly package records and can be reused
            # during the one-time migration that removes the full archive.
            "manifest_schema_version": 4,
            "packages": [
                {"filename": paths[0].name, "sha256": "same"},
                {"filename": paths[1].name, "sha256": "old"},
            ],
            "assembler": {"filename": "download_full_archive.py", "sha256": "assembler-same"},
        }
        existing = {
            paths[0].name,
            paths[1].name,
            "ccn-report-latest-compressed-q70.zip",
            "unrelated-download.zip",
            "ccn-report-full-q70.zip",
            "ccn-report-full-q60.zip",
            "ccn-report-20260713-q70.zip",
            "download_full_archive.py",
        }
        changed_packages, changed_assets, obsolete = select_release_changes(
            paths,
            packages,
            Path("download_full_archive.py"),
            {"filename": "download_full_archive.py", "sha256": "assembler-same"},
            previous,
            existing,
        )
        self.assertEqual(changed_packages, [paths[1]])
        self.assertEqual(changed_assets, [paths[1]])
        self.assertEqual(
            obsolete,
            {
                "ccn-report-20260713-q70.zip",
                "ccn-report-full-q70.zip",
                "ccn-report-full-q60.zip",
                "ccn-report-latest-compressed-q70.zip",
            },
        )

    def test_incremental_selection_rejects_misaligned_package_records(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "different lengths"):
            select_release_changes(
                [Path("ccn-report-202607-q70.zip")],
                [],
                Path("download_full_archive.py"),
                {},
                {},
                set(),
            )

    def test_groups_reports_from_the_same_month_together(self) -> None:
        reports = [
            Path("分类/对象/20260702-first-report-x"),
            Path("其他/对象/20260731-second-report-x"),
            Path("分类/对象/20260801-third-report-x"),
        ]
        self.assertEqual(
            group_reports_by_month(reports),
            {"202607": reports[:2], "202608": reports[2:]},
        )

    def test_downloaded_packages_combine_into_full_tree(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first = root / "first.zip"
            second = root / "second.zip"
            with zipfile.ZipFile(first, "w") as archive:
                archive.writestr("分类A/对象/20260712-first-report-x/a.html", "a")
            with zipfile.ZipFile(second, "w") as archive:
                archive.writestr("分类B/对象/20260713-second-report-x/b.html", "b")
            destination = root / "full"
            destination.mkdir()
            self.assertEqual(extract_packages([first, second], destination), 2)
            self.assertEqual(
                sorted(path.relative_to(destination).as_posix() for path in destination.rglob("*") if path.is_file()),
                [
                    "分类A/对象/20260712-first-report-x/a.html",
                    "分类B/对象/20260713-second-report-x/b.html",
                ],
            )

    def test_existing_output_is_merged_and_matching_paths_are_overwritten(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            assembled = root / "assembled"
            output = root / "output"
            (assembled / "分类" / "报告").mkdir(parents=True)
            (output / "分类" / "报告").mkdir(parents=True)
            (assembled / "分类" / "报告" / "same.html").write_text("new", encoding="utf-8")
            (assembled / "分类" / "报告" / "added.html").write_text("added", encoding="utf-8")
            (output / "分类" / "报告" / "same.html").write_text("old", encoding="utf-8")
            (output / "local-only.html").write_text("keep", encoding="utf-8")

            self.assertEqual(merge_tree(assembled, output), 2)
            self.assertEqual((output / "分类" / "报告" / "same.html").read_text(encoding="utf-8"), "new")
            self.assertEqual((output / "分类" / "报告" / "added.html").read_text(encoding="utf-8"), "added")
            self.assertEqual((output / "local-only.html").read_text(encoding="utf-8"), "keep")

    def test_download_manifest_package_records_are_validated(self) -> None:
        digest = "a" * 64
        self.assertEqual(
            package_records({"packages": [{"filename": "ccn-report-202607-q70.zip", "sha256": digest}]}),
            [("ccn-report-202607-q70.zip", digest)],
        )
        with self.assertRaisesRegex(RuntimeError, "unsafe or duplicate"):
            package_records({"packages": [{"filename": "../archive.zip", "sha256": digest}]})

    def test_download_reuses_matching_cached_package(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            cache = Path(temporary) / "cache"
            cache.mkdir()
            package = cache / "ccn-report-202607-q70.zip"
            package.write_bytes(b"cached")
            fetches: list[Path] = []

            result, downloaded = ensure_cached_package(
                cache,
                package.name,
                sha256(package),
                lambda destination: fetches.append(destination),
            )

            self.assertEqual(result, package)
            self.assertFalse(downloaded)
            self.assertEqual(fetches, [])

    def test_download_replaces_changed_cached_package(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            cache = Path(temporary) / "cache"
            cache.mkdir()
            package = cache / "ccn-report-202607-q70.zip"
            package.write_bytes(b"old")
            expected = hashlib.sha256(b"new").hexdigest()

            result, downloaded = ensure_cached_package(
                cache,
                package.name,
                expected,
                lambda destination: destination.write_bytes(b"new"),
            )

            self.assertEqual(result, package)
            self.assertTrue(downloaded)
            self.assertEqual(package.read_bytes(), b"new")

    def test_download_extraction_rejects_traversal(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "unsafe ZIP entry"):
            safe_member_path("../outside.txt")

    def test_download_extraction_supports_deep_paths(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = root / "deep.zip"
            relative = "/".join(["segment-" + "x" * 62] * 4) + "/report.html"
            with zipfile.ZipFile(package, "w") as archive:
                archive.writestr(relative, "deep")
            destination = root / "assembled"
            destination.mkdir()
            try:
                self.assertEqual(extract_packages([package], destination), 1)
                self.assertEqual(filesystem_path(destination / Path(*relative.split("/"))).read_text(), "deep")
            finally:
                shutil.rmtree(filesystem_path(destination))

    def test_zip_hash_is_stable_when_file_mtime_changes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "tree"
            root.mkdir()
            source = root / "report.html"
            source.write_text("same content", encoding="utf-8")
            first = Path(temporary) / "first.zip"
            second = Path(temporary) / "second.zip"
            write_zip(root, first)
            time.sleep(0.01)
            source.touch()
            write_zip(root, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())


if __name__ == "__main__":
    unittest.main()
