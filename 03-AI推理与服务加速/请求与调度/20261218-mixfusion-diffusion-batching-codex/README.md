# MixFusion

## 一句话总结

vLLM-Omni v0.34.0 的 MixFusion 通过等长切块，让 Qwen-Image 文生图服务把兼容的不同分辨率请求编入同一去噪批次，在单张 H200 的两轮四种分辨率 HTTP 回放中将吞吐提高了 5.9%–6.6%。

## 任务信息

- 序号：388
- 任务编号：TASK-20261216153037-b2b9a532
- 热点编号：HS-20261216-article1797406237822017
- 周期：2026-W51
- 指定分类：由 AI 自动分类
- 实际归档分类：03-AI推理与服务加速/请求与调度
- 归类依据：扩散服务按尺寸拆批、跨分辨率准入和同一步组批是报告主体，等长分块与样本内注意力是实现机制。
- 任务正文：vLLM-Omni合入MixFusion，混合分辨率扩散推理吞吐提升5.9%–6.6%快报
- 任务来源：[任务原始链接](<https://vllm.ai/blog/2026-12-07-mixfusion>)

## 交付件说明

- [MixFusion.html](./MixFusion.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [MixFusion.pptx](./MixFusion.pptx)：一页式可编辑技术洞察 PPTX。
- [MixFusion.png](./MixFusion.png)：最终 PPTX 的整页放映预览，可直接查看。

## 引用信息源说明

- [MixFusion in vLLM-Omni: Mixed-Resolution Batching for Diffusion Serving](<https://vllm.ai/blog/2026-12-07-mixfusion>)：用于核实实现、原图、两轮 HTTP 回放与去噪单步实测。
- [vLLM-Omni v0.34.0 官方兼容表](<https://docs.vllm.ai/projects/vllm-omni/en/v0.34.0/user_guide/feature_compatibility/>)：用于核实适配版本、默认开关和兼容条件。
