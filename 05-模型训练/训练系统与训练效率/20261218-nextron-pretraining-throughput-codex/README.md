# NexTron-预训练吞吐

## 一句话总结

Physion Labs 于 2026 年 12 月 12 日发布的论文介绍了以主机 RAM 保存持久模型状态、将权重流送和 CPU 更新与 GPU 计算重叠的 NexTron 训练引擎，在 35B-A4B MoE 预训练弱扩展中把 H100 从 8 张增至 224 张时，总吞吐由 4.06 增至 110.9 PFLOPS，达到理想线性吞吐的 97.5%。

## 任务信息

- 序号：390
- 任务编号：TASK-20261216153352-02887319
- 热点编号：HS-20261216-article1797406432761222
- 周期：2026-W51
- 指定分类：由 AI 自动分类
- 实际归档分类：05-模型训练/训练系统与训练效率
- 归类依据：主贡献在训练运行时的分层状态、计算流水和通信同步，以生产预训练弱扩展检验吞吐。
- 任务正文：Physion Labs推出NexTron训练引擎，以内存为中心提升大模型训练吞吐快报
- 任务来源：[任务原始链接](<https://arxiv.org/abs/2612.20313>)

## 交付件说明

- [NexTron-预训练吞吐.html](./NexTron-预训练吞吐.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [NexTron-预训练吞吐.pptx](./NexTron-预训练吞吐.pptx)：一页式可编辑技术洞察 PPTX。
- [NexTron-预训练吞吐.png](./NexTron-预训练吞吐.png)：最终 PPTX 的整页放映预览，可直接查看。

## 引用信息源说明

- [NexTron: Next-Generation Training Engine for Frontier Models](<https://arxiv.org/abs/2612.20313v1>)：用于核实内存架构、预训练弱扩展实测、其他训练指标及基线限制。
