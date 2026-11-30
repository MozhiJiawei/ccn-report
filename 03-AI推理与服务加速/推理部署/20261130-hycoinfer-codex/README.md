# HyCoInfer

## 一句话总结

2026 年 11 月发布的 HyCoInfer 预印本 v1 将大模型预填充放在云端 GPU，由云端 GPU 与边缘 FPGA 分担解码，在 500 Mbps 云边链路上的 Qasper 长文档问答测试中达到纯云 vLLM 的 4.11 倍双延迟目标达标请求吞吐。

## 任务信息

- 序号：337
- 任务编号：TASK-20261120100222-af269988
- 热点编号：HS-20261120-article1795140142298824
- 周期：2026-W47
- 指定分类：由 AI 自动分类
- 实际归档分类：03-AI推理与服务加速/推理部署
- 归类依据：正文核心是预填充和解码在云、边之间的异构部署与资源分工，KV 迁移和压缩服务于该部署。
- 任务正文：HyCoInfer将预填充放云端GPU、解码分到边缘FPGA，500Mbps下吞吐提升4.11倍快报
- 任务来源：[任务原始链接](<https://arxiv.org/abs/2611.22086>)

## 交付件说明

- [HyCoInfer.html](./HyCoInfer.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [HyCoInfer.pptx](./HyCoInfer.pptx)：一页式可编辑技术洞察 PPTX。

## 引用信息源说明

- [HyCoInfer, arXiv:2611.22086v1](<https://arxiv.org/abs/2611.22086v1>)：支撑云边架构、逐层 KV 传输、原始图表及 Qasper 双 SLO goodput 和端到端时延对照。
