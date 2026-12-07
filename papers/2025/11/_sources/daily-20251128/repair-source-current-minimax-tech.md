> ## Documentation Index
> Fetch the complete documentation index at: https://agent.minimaxi.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 研究

> MiniMax Code 团队的研究与工程实践。

这里汇集 MiniMax Code 团队关于 Agent、编程工作流和 Mini App 的研究与工程实践文章。

## 2026-11-05

### [好奇心、执行力、科学素养：AI 时代真正稀缺的三样东西](https://agent.minimaxi.com/docs/techblog/why-be-in-ai)

实验几乎免费以后，稀缺的是问对问题、设计对对照。好奇心、执行力、科学素养，三者怎么叠起来。

观点

### [从 Personal Agent 到 Agent Team：BYOB 协作协议的设计与开源实现](https://agent.minimaxi.com/docs/techblog/byob-agent-table)

在互相信任的团队里，人成了 bot 之间的中继。我们把每个人的 bot 放到同一张桌子上：共享账本、席位、发言权和提交网关，协议和参考实现已开源。

Agent 协作

## 2026-10-29

### [MCode 工程笔记 05｜怎么让 Agent 知道当前时间](https://agent.minimaxi.com/docs/techblog/mcode-notes-05-prefix-cache)

模型没有时钟。最直接的做法是往系统提示词里注入时间，但时间每轮都变会拖垮前缀缓存。由浅入深：为什么前缀这么重要，以及 MCode 现在怎么做。

MCode 工程笔记

## 2026-10-27

### [MCode 工程笔记 04｜一条 bash 命令该等多久：从前台阻塞到后台任务](https://agent.minimaxi.com/docs/techblog/mcode-notes-04-bash-background)

Agent 跑一条 bash 命令，要不要等它跑完？从前台阻塞一路推到后台任务，以及随之而来的通知、防轮询、回收和压缩后的提醒。

MCode 工程笔记

### [MCode 工程笔记 03｜长会话怎么不变傻：compaction 和 memory 的取舍](https://agent.minimaxi.com/docs/techblog/mcode-notes-03-compaction-memory)

会话越来越长以后怎么办：compaction 和 memory 各管什么、各自会在哪儿出问题、怎么配合。

MCode 工程笔记

## 2026-10-26

### [MCode 工程笔记 02｜工具一多，context 就爆：从 tool search 到 PTC](https://agent.minimaxi.com/docs/techblog/mcode-notes-02-tool-search-ptc)

按 MiniMax Code 实际走过的顺序：先做减法，再上 tool search，最后走到 PTC（让模型写程序调工具）。

MCode 工程笔记

## 2026-10-25

### [MCode 工程笔记 01｜subagent 不是越多越好：先管好 context，再谈并行](https://agent.minimaxi.com/docs/techblog/mcode-notes-01-subagent)

subagent 是用来管 context 的，不是用来分地盘的：什么时候该拆、什么时候别拆，拆多了怎么收回来。

MCode 工程笔记

## 2026-10-20

### [产品日记：构建生长在 Agent OS 之上的专业级 Mini App](https://agent.minimaxi.com/docs/techblog/agent-as-os)

从 Chatbot、工作流到 Agent，再到 Mini App，为什么我们选择让 Agent 内化为一种系统服务？

Mini App

### [插件即应用：MiniMax Code Mini App 正式发布](https://agent.minimaxi.com/docs/techblog/minimax-code-mini-app)

Mini App 是一种带前端和后端、可以长期运行的应用，以插件形式安装，能和 Agent 互相调用，让 Agent 干的活留在一个一直在跑的页面上。

Mini App

## 2026-10-08

### [Agent 越多，我越忙：我如何走出 AI 编程的监工困境](https://agent.minimaxi.com/docs/techblog/coding-agent-workflow-and-skills)

从一次多 Agent 编排的审计出发，分享我现在使用的需求定义、独立验证和交付工作流，以及 core-grill、core-spec、deliver 三个 Skill。

Agent 工作流

## 2026-09-22

### [给 Coding Agent 建一座试验场](https://agent.minimaxi.com/docs/techblog/coding-agent-eval)

MiniMax Code 工程手记（二）：任务包、Runner、独立验收、压缩实验与 A/B 比较——改完 Harness，怎么知道它真的变好了。

Agent 评测

## 2026-09-19

### [MiniMax Code 正式开源：拆解 Coding Agent 背后的 Harness 架构](https://agent.minimaxi.com/docs/techblog/minimax-code-harness)

MiniMax Code 工程手记（一）：能力装配、上下文压缩、工具执行资格、canonical history 提交与子任务交付。

Agent Harness
