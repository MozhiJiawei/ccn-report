# MemT-1.0-Pro

## 一句话总结

MemTensor 于 2026 年 11 月开放在 NVIDIA 研究合作下开发的 MemT-1.0-Pro 权重，作者标示模型有 554B 总参数和 59B 激活参数，并在 Nemotron 3 Ultra 的 12 个全注意力层加入每轨迹合计 48 MiB 的 FP32 动态记忆状态，以便在查询时从状态读取长历史。

## 任务信息

- 序号：379
- 任务编号：TASK-20261207100632-b1560e62
- 热点编号：HS-20261207-article1796609192472116
- 周期：2026-W50
- 指定分类：由 AI 自动分类
- 实际归档分类：04-AI模型/文本模型与模型架构
- 归类依据：正文主要介绍将记忆分支嵌入文本模型主体、在推理中动态更新其持久状态，以及模型权重与评测。
- 任务正文：记忆张量联合NVIDIA开源554B记忆原生模型MemT-1.0-Pro快报
- 任务来源：[任务原始链接](<https://www.mittrchina.com/news/detail/17278>)

## 交付件说明

- [MemT-1.0-Pro.html](./MemT-1.0-Pro.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [MemT-1.0-Pro.pptx](./MemT-1.0-Pro.pptx)：一页式可编辑技术洞察 PPTX。

## 引用信息源说明

- [MemT v5 技术报告](<https://arxiv.org/pdf/2610.26825v5>)：支撑架构、状态规模、NVIDIA 合作及同主干与其他记忆评测。
- [MemT-1.0-Pro 固定模型卡](<https://huggingface.co/MemTensor/MemT-1.0-Pro/blob/046a1626642f804033cd05330dced47955acdf58/README.md>)：支撑参数口径、权重许可和文件版本。
- [MemTensor 官方固定仓库](<https://github.com/MemTensor/MemT-1.0/tree/4b08b5d54072b80221f22c912a0d560e02847295>)：支撑发布代码、许可和模型系列。
