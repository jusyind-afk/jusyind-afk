![jusyind-afk — Python、信息检索与机器学习](banner.svg)

我是一名本科生，正在学习 Python 后端开发和机器学习评测。我喜欢把问题做成可重复的小实验：只改一个条件，看看结果为什么不同。

[浏览作品集](https://jusyind-afk.github.io/#zh/flowpilot) · [实验笔记](https://jusyind-afk.github.io/blog/#zh) · [English](README.md)

### 浏览器里可以试什么？

| 源码 | 试一试 | 演示 |
| --- | --- | --- |
| [FlowPilot](https://github.com/jusyind-afk/flowpilot) | 把紧急工单改成普通请求，检查模拟工作流跳过了哪条分支。 | [运行工作流 ↗](https://jusyind-afk.github.io/flowpilot/) |
| [RAGForge](https://github.com/jusyind-afk/ragforge) | 调节 BM25 的权重，观察两篇文档如何交换排名。 | [比较排名 ↗](https://jusyind-afk.github.io/ragforge/) |
| [TraceDock](https://github.com/jusyind-afk/tracedock) | 找出慢请求，比较模型的词元消耗与费用。公开演示使用样例数据。 | [查看看板 ↗](https://jusyind-afk.github.io/tracedock/) |
| [NeuralLab](https://github.com/jusyind-afk/neural-lab) | 调整学习率，观察分类器的决策边界如何变化。 | [训练网络 ↗](https://jusyind-afk.github.io/neural-lab/) |
| [RepoCanvas](https://github.com/jusyind-afk/repo-canvas) | 把仓库简介制作成 SVG 或 PNG 分享图。 | [制作卡片 ↗](https://jusyind-afk.github.io/repo-canvas/) |

### 三个可以在本地复现的问题

- [LeaseQueue](https://github.com/jusyind-afk/leasequeue/blob/main/README.zh-CN.md) — 新进程接管任务后，如何防止旧进程迟到的确认误改任务状态？
- [RagCheck](https://github.com/jusyind-afk/ragcheck-local/blob/main/README.zh-CN.md) — 什么情况下增加检索条数也找不到答案？
- [SplitProbe](https://github.com/jusyind-afk/splitprobe/blob/main/README.zh-CN.md) — 没有完全重复的记录，模型为什么也能对随机标签猜对 100%？

这三个项目只需要 Python 3.11 及以上版本的标准库，都包含数据样例或模拟实验、自动化测试与双语说明。
