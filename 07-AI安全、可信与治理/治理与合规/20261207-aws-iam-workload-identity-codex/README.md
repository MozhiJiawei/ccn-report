# AWS-IAM工作负载身份

## 一句话总结

AWS IAM 于 2026 年 12 月 1 日推出工作负载身份预览，通过运行时证明为 EKS 和 AgentCore 工作负载生成 SPIFFE 身份。AWS 服务通过附带身份的角色会话授权和审计，外部 SaaS 和本地服务可验证短时 JWT-SVID 或 X.509-SVID。

## 任务信息

- 序号：358
- 任务编号：TASK-20261203193123-c0ca5b34
- 热点编号：HS-20261203-article1796297484122534
- 周期：2026-W49
- 指定分类：由 AI 自动分类
- 实际归档分类：07-AI安全、可信与治理/治理与合规
- 归类依据：正文围绕身份粒度、临时会话的权限条件及 CloudTrail 审计归因，计算运行时负责举证和接入。
- 任务正文：AWS IAM预览智能体与工作负载身份，为每个Agent签发可审计短时凭证快报
- 任务来源：[任务原始链接](<https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/>)

## 交付件说明

- [AWS-IAM工作负载身份.html](./AWS-IAM工作负载身份.html)：可离线打开的 SingleFile HTML 技术分析报告。
- [AWS-IAM工作负载身份.pptx](./AWS-IAM工作负载身份.pptx)：一页式可编辑技术洞察 PPTX。

## 引用信息源说明

- AWS Security Blog 的指定地区链接用于核对身份提供者、模板和证明流程、三类凭证及三个架构案例。本次链接返回英文正文。[AWS Security Blog](<https://aws.amazon.com/cn/blogs/security/aws-iam-now-gives-each-ai-agent-and-workload-its-own-identity-preview/>)
- AWS 的发布公告用于核对发布时间、预览服务范围与接入条件。[AWS IAM 预览公告](<https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/>)
- AWS IAM 用户指南用于核对签发机制、配置与身份边界。[AWS IAM 用户指南](<https://docs.aws.amazon.com/IAM/latest/UserGuide/agent-workload-identity.html>)
- AWS 的日志指南用于核对签发事件、角色会话归因及 S3 对象读取的日志采集条件。[AWS CloudTrail 日志指南](<https://docs.aws.amazon.com/en_en/IAM/latest/UserGuide/workload-identity-logging-monitoring.html>)
