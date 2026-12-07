# DualBandAttention

## 一句话总结

2026 年 12 月 1 日发布的 Dual-Band Attention 预印本提出免训练的动态块稀疏预填方法，在 Llama-3.1-8B-Instruct、A100、128K 上下文和 batch=1 下将整模型预填提至 FlashAttention 2 的 2.07 倍，RULER 六种长度的平均分较稠密注意力低 0.51 分。

## 任务信息

- 序号：361
- 任务编号：TASK-20261203193337-d8eb19d9
- 热点编号：HS-20261203-article1796297617488410
- 周期：2026-W49
- 指定分类：由 AI 自动分类
- 实际归档分类：03-AI推理与服务加速/模型计算
- 归类依据：正文核心是预填阶段的块重要性估计、稀疏掩码和硬件内核，用于减少注意力计算和访存。
- 任务正文：Dual-Band Attention让128K上下文预填提速2.07倍，RULER仅降0.5分快报
- 任务来源：[任务原始链接](<https://arxiv.org/abs/2612.01823>)

## 交付件说明

- [DualBandAttention.html](./DualBandAttention.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [DualBandAttention.pptx](./DualBandAttention.pptx)：一页式可编辑技术洞察 PPTX。

## 引用信息源说明

- [Dual-Band Attention v1](<https://arxiv.org/abs/2612.01823v1>)：支撑预印本版本、机制和核心实验指标。
- [Dual-Band Attention v1 PDF](<https://arxiv.org/pdf/2612.01823v1>)：支撑块稀疏机制原图、GPU 预填测量和 RULER、LongBench 对照原表。
