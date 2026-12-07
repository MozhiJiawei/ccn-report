# DFly2-稀疏投机解码

## 一句话总结

腾讯于 2026 年 11 月 26 日开源的 DFly2 复用目标层的 KV 缓存与稀疏索引进行块并行草拟，并在 DeepSeek-V4.1-Flash 的 H20 测试中，以与 DSpark 相同的单用户解码速度将 CodeSpan 和 SWE 两项 64K 负载的总吞吐分别提高 62% 和 81%。

## 任务信息

- 序号：370
- 任务编号：TASK-20261204124142-43c65ead
- 热点编号：HS-20261204-article1796359302486528
- 周期：2026-W49
- 指定分类：由 AI 自动分类
- 实际归档分类：03-AI推理与服务加速/解码
- 归类依据：核心改动是投机解码的块并行草拟阶段，读取目标模型现有 KV 和稀疏索引用于降低草拟代价。
- 任务正文：腾讯开源投机解码器 DFly2，复用目标模型稀疏 KV Cache 提升长上下文吞吐快报
- 任务来源：[任务原始链接](<https://aihot.news/items/qq5cif74wcxwy61ahnv9cpncg>)

## 交付件说明

- [DFly2-稀疏投机解码.html](./DFly2-稀疏投机解码.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [DFly2-稀疏投机解码.pptx](./DFly2-稀疏投机解码.pptx)：一页式可编辑技术洞察 PPTX。

## 引用信息源说明

- [DFly2 作者论文 v1](<https://arxiv.org/abs/2611.34776v1>)：支撑 KV 和索引共享机制、受控草拟器对照与长上下文性能。
- [腾讯 AngelSpec 固定提交 README](<https://github.com/Tencent/AngelSpec/blob/9f11dd0450c44ec5a0a7c18eb35f8a8565fb52ee/README.md>)：支撑开源日期、草拟权重和训练范围。
- [Hy4 flash 固定版本模型卡](<https://huggingface.co/tencent/Hy4-flash/blob/1e3e4005da28b6ef7f53c1298b09c8e00bfc659e/README.md>)：支撑在 Hy4 flash 中集成的五层草拟器和部署条件。
