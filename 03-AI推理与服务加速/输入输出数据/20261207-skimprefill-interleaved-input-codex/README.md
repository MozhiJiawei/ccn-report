# SkimPrefill

## 一句话总结

2026 年 11 月 18 日发布的 SkimPrefill 预印本用 Qwen3.5-0.8B 预筛长交错图文，以约 10% 输入 token 将 Qwen3.5-9B 在 190 道计时题上含筛选的首 token 等待由 7.19 秒缩至 1.93 秒，并将 128K MMLongBench 五类任务宏平均由 60.5 提高到 62.7。

## 任务信息

- 序号：374
- 任务编号：TASK-20261207100606-d62b04cb
- 热点编号：HS-20261207-article1796609166763561
- 周期：2026-W50
- 指定分类：由 AI 自动分类
- 实际归档分类：03-AI推理与服务加速/输入输出数据
- 归类依据：主要改动是在目标模型预填充前筛选完整图片和段落，压缩实际处理的图文输入。
- 任务正文：SkimPrefill用0.8B小模型预筛长交错图文，Qwen3.5-9B预填充提速3.7倍且精度不降快报
- 任务来源：[任务原始链接](<https://arxiv.org/abs/2611.24431>)

## 交付件说明

- [SkimPrefill.html](./SkimPrefill.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [SkimPrefill.pptx](./SkimPrefill.pptx)：一页式可编辑技术洞察 PPTX。

## 引用信息源说明

- [SkimPrefill v1 论文](<https://arxiv.org/html/2611.24431v1>)：支撑筛选机制、完整单元保留、图表、计时和精度口径。
