# LoopMax循环模型解码

## 一句话总结

2026 年 12 月 7 日发布的 LoopMax 预印本提出用浅层验证筛选可继续草拟的候选并合并完整验证，在单张 H200 的 Transformers 后端以 batch=1 做贪心解码时，三种模型与七项基准的 21 个组合等权平均达到同模型普通自回归解码速度的 9.90 倍。

## 任务信息

- 序号：393
- 任务编号：TASK-20261216153419-ed3945c4
- 热点编号：HS-20261216-article1797406460083318
- 周期：2026-W51
- 指定分类：由 AI 自动分类
- 实际归档分类：03-AI推理与服务加速/解码
- 归类依据：报告重点是循环 Transformer 的候选续草、浅层门控和跨块完整验证，缓存复用为解码配套机制。
- 任务正文：LoopMax面向循环Transformer做推测解码，自回归解码平均加速9.9倍快报
- 任务来源：[任务原始链接](<https://arxiv.org/abs/2612.11533>)

## 交付件说明

- [LoopMax循环模型解码.html](./LoopMax循环模型解码.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [LoopMax循环模型解码.pptx](./LoopMax循环模型解码.pptx)：一页式可编辑技术洞察 PPTX。
- [LoopMax循环模型解码.png](./LoopMax循环模型解码.png)：最终 PPTX 的整页放映预览，可直接查看。

## 引用信息源说明

- [LoopMax: Aggressive Speculative Decoding for Looped Transformers](<https://arxiv.org/abs/2612.11533v1>)：用于核实草拟与验证机制、单序列对照和 SGLang 并发实验。
