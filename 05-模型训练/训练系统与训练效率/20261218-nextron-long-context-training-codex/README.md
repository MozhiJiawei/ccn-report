# NexTron长上下文全参训练

## 一句话总结

Physion Labs 于 2026 年 12 月 12 日发布的论文显示，NexTron 将持久模型状态放在主机内存，并以并行方式分摊激活和注意力计算，在 224 张 H100 上以每卡每秒 415 token 跑通了 2.8T 参数 Kimi-K3.1-Pro 的 1,048,576-token 序列全参训练。

## 任务信息

- 序号：391
- 任务编号：TASK-20261216153353-f87eb89f
- 热点编号：HS-20261216-article1797406433230618
- 周期：2026-W51
- 指定分类：由 AI 自动分类
- 实际归档分类：05-模型训练/训练系统与训练效率
- 归类依据：报告重点为训练运行时的状态分层、上下文并行及长序列训练效率，集群和内存是运行条件。
- 任务正文：Physion Labs推出NexTron训练引擎，以内存为中心提升大模型训练吞吐快报
- 任务来源：[任务原始链接](<https://arxiv.org/abs/2612.20313>)

## 交付件说明

- [NexTron长上下文全参训练.html](./NexTron长上下文全参训练.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [NexTron长上下文全参训练.pptx](./NexTron长上下文全参训练.pptx)：一页式可编辑技术洞察 PPTX。
- [NexTron长上下文全参训练.png](./NexTron长上下文全参训练.png)：最终 PPTX 的整页放映预览，可直接查看。

## 引用信息源说明

- [NexTron: Next-Generation Training Engine for Frontier Models](<https://arxiv.org/abs/2612.20313v1>)：用于核实分层架构、上下文并行、长序列训练步实测和跨配置对照的限制。
