# RVV索引块访存

## 一句话总结

2026 年 12 月 11 日发布的 RVV 索引块访存预印本提出由向量访存单元按索引搬运连续块，在 Ara 的 RTL 仿真中，相较优化的传统 RVV，使用 16 B 码字和 8 KiB 码本的 AQLM 矩阵向量乘内核及使用 256 B 特征块的 GraphSAGE 聚合内核分别加速 8.32 倍和 1.37 倍。

## 任务信息

- 序号：392
- 任务编号：TASK-20261216153356-ba43caa7
- 热点编号：HS-20261216-article1797406436677229
- 周期：2026-W51
- 指定分类：由 AI 自动分类
- 实际归档分类：09-AI与通算硬件/体系架构（含内存与互联）
- 归类依据：主要贡献是 RISC-V 向量 ISA 和向量访存单元的块地址生成机制，量化推理和图计算为内核验证场景。
- 任务正文：RISC-V新增索引块访存指令，LLM推理与图计算负载最高提速8.32倍快报
- 任务来源：[任务原始链接](<https://arxiv.org/abs/2612.18491>)

## 交付件说明

- [RVV索引块访存.html](./RVV索引块访存.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [RVV索引块访存.pptx](./RVV索引块访存.pptx)：一页式可编辑技术洞察 PPTX。
- [RVV索引块访存.png](./RVV索引块访存.png)：最终 PPTX 的整页放映预览，可直接查看。

## 引用信息源说明

- [Elements to Blocks: Extending RISC-V Vector Memory Operations for Efficient Indexed-Block Accesses](<https://arxiv.org/abs/2612.18491v1>)：用于核实指令、块寻址、内核仿真与布局布线估算。
