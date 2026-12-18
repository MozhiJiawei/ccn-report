# vLLM单卡百万上下文推理

## 一句话总结

2026 年 12 月 4 日，vLLM 首日支持 Qwen4-35B-A3B，借助 30 层定长循环状态、10 层 NVFP4 KV 和主机端 N-gram 表，在单张 B300 部署原生百万 token 上下文，其中 KV 缓存约占 8 GiB。

## 任务信息

- 序号：386
- 任务编号：TASK-20261216153028-9bac2bcc
- 热点编号：HS-20261216-article1797406228295591
- 周期：2026-W51
- 指定分类：由 AI 自动分类
- 实际归档分类：03-AI推理与服务加速/KV Cache
- 归类依据：报告聚焦混合注意力和 NVFP4 如何改变百万 token 上下文的 KV 缓存开销，主机卸载和部署性能用于说明单卡运行条件。
- 任务正文：vLLM 首日支持 Qwen4-35B-A3B：单卡 B300 以 8GiB 缓存跑 1M 上下文快报
- 任务来源：[任务原始链接](<https://vllm.ai/blog/2026-12-04-qwen4-35b-a3b>)

## 交付件说明

- [vLLM单卡百万上下文推理.html](./vLLM单卡百万上下文推理.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [vLLM单卡百万上下文推理.pptx](./vLLM单卡百万上下文推理.pptx)：一页式可编辑技术洞察 PPTX。
- [vLLM单卡百万上下文推理.png](./vLLM单卡百万上下文推理.png)：最终 PPTX 的整页放映预览，可直接查看。

## 引用信息源说明

- [Qwen4-35B-A3B on vLLM: Day-0 Support](<https://vllm.ai/blog/2026-12-04-qwen4-35b-a3b>)：用于核实首日支持、KV 缓存预算及单卡 SPEED-Bench 测试。
- [vLLM Recipes 的 Qwen4-35B-A3B 部署说明](<https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B>)：用于核实 B300 TP1 的推荐部署条件。
- [Qwen4-35B-A3B 官方模型卡](<https://huggingface.co/Qwen/Qwen4-35B-A3B>)：用于核实模型结构、原生上下文上限及 MTP 更新。
