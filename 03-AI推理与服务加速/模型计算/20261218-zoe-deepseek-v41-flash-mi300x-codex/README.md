# ZOE-MI300X推理加速

## 一句话总结

Zyphra 于 2026 年 12 月 11 日披露，以融合 FP8 MoE、HIP 稀疏注意力和通信优化加速 MI300X 上的 DeepSeek-V4.1-Flash-1017，在单节点 8 卡、128 个并发 AgentX 会话的同配置回放中，ZOE 相比 vLLM 0.33.0rc1 将每用户生成速度 p90 从 13.8 提至 56.7 token/s，首词元时延 p90 从 1.80 秒降至 0.70 秒。

## 任务信息

- 序号：397
- 任务编号：TASK-20261216170937-e3a4ab54
- 热点编号：HS-20261216-article1797412177418831
- 周期：2026-W51
- 指定分类：由 AI 自动分类
- 实际归档分类：03-AI推理与服务加速/模型计算
- 归类依据：主对照固定部署布局、缓存层和路由，报告主要解释 MoE 与稀疏注意力内核及张量并行通信优化。
- 任务正文：Zyphra在AMD MI300X上优化DeepSeek推理，p90吞吐提升4.1倍快报
- 任务来源：[任务原始链接](<https://aihot.news/items/lqpurip5apljawqjo99cypskq>)

## 交付件说明

- [ZOE-MI300X推理加速.html](./ZOE-MI300X推理加速.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [ZOE-MI300X推理加速.pptx](./ZOE-MI300X推理加速.pptx)：一页式可编辑技术洞察 PPTX。
- [ZOE-MI300X推理加速.png](./ZOE-MI300X推理加速.png)：最终 PPTX 的整页放映预览，可直接查看。

## 引用信息源说明

- [Optimizing DeepSeek-V4.1-Flash on AMD MI300X](<https://www.zyphra.com/our-work/optimizing-deepseek-v4.1-flash-on-amd-mi300x>)：用于核实同配置回放、原始指标和单项实测。官方图像资源不可用，归档正文摘录可核验数值并保留原图链接。
