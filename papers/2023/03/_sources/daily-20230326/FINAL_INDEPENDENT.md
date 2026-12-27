# 2023-03-26 Daily：日级独立复核

复核者：主线程（非日报作者，无 Books 写入）。

结论：原稿的零候选和不改书判断通过。须先把两条已恢复的具名源响应及 ChatGLM PR 排除写回日报，才同步完成状态。

- 复算窗口：北京时间 03-25 自然日；UTC `[03-24 16:00,03-25 16:00)`，有效例行 arXiv 前后为北京时间 03-24 08:00 与 03-27 08:00。独立重取 [UTC 窗首](https://web.archive.org/web/20230324162736id_/https://arxiv.org/list/cs/new)与[窗中](https://web.archive.org/web/20230325035838id_/https://arxiv.org/list/cs/new)，两份 SHA-256 都是 `557036e9d1e4736eb04a896fcdf041bf9b19024cda6db46d3bd9674f13cfeb31`；[窗后回放](https://web.archive.org/web/20230325160302/https://arxiv.org/list/cs/new)也实读到同一公告头及三段。#1–552 是 03-24 旧公告的宽列表，不是当窗候选，不逐条复审。同窗 DataCite 官方 arXiv 登记查询实返 0 条/0 页，仅支持登记口径。
- 分层复核明确排除：旧公告三个分段整体按日期排除；另重取 Google Blog 同窗 Atom 的唯一题名，发布时间落本窗但属于临床应用，仅核题名与项目范围、未追医学机制。OpenAI RSS 裁 1,492 项得 0；Meta Newsroom 的 0 与 FAIR 题录缺口分开；重取 Anthropic Availability 得 UTC 03-26 17:45:30，晚于目标窗口。不宣称查完不可恢复的日级研究目录，Hunyuan 未访问。
- ERNIE 默认分支的[同一查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-24T16:00:00Z&until=2023-03-25T15:59:59Z&per_page=100)此次返回 200 空数组，原 403 只作访问历史，仍不能替代机构 Blog。
- [ChatGLM-6B 仓查询](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-24T16:00:00Z&until=2023-03-25T15:59:59Z&per_page=100)此次 200，三个具名 commit 逐一核。[`ff260ff`](https://github.com/THUDM/ChatGLM-6B/commit/ff260ffa51789ed9cebc4ba250e30d451a716d35)删演示链接；[`963d564`](https://github.com/THUDM/ChatGLM-6B/commit/963d5645ef14304b25162ea1a013ff2552af2e73)相关变更为模块字符串拼写及模型路径，不提供新推理或资源管理机制；不拿 commit 时间宣称公开。
- 对有纠错信号的 [PR #235](https://github.com/THUDM/ChatGLM-6B/pull/235)深入核。原[PR 记录](https://api.github.com/repos/THUDM/ChatGLM-6B/pulls/235)为 `created_at=2023-03-25T11:07:21Z`（北京 03-25 19:07），head `023c46a`，目标 `dev_api`、`merged_at=2023-03-28T11:28:57Z`。原 [11Z 事件流](https://data.gharchive.org/2023-03-25-11.json.gz)记录 `PullRequestEvent 27974049780` 11:07:22Z，action opened，base `963d564`。当窗只有公开提案，不是已合入发布；合并日期只作跨日期去重依据。
- 读两个精确 `api.py`：旧路径将 Python 模块字符串传给 server，新路径直接交对象、增加 `max_length/top_p/temperature` 转发和请求后 `empty_cache/ipc_collect`。作者所述避免重复加载和长期显存问题不是同配置的测量；两版的模型/tokenizer 初始化仍位于直接运行分支之后，代码不能证明实际 cold-start 运行、线程或 IPC 生命周期已经正确，更不能把释放 allocator 保留块写成修复 live tensor 泄漏。无新增模型、分组调度、量化、状态 ownership 或受控显存/性能证据；API demo 形状改变不足以入选，书稿不改。与 [Ch54 GPU Memory](../../../../../books/part-05-inference-system/54-gpu-memory.md)的逻辑占用、保留及回收不是同一个计数的论证一致。未执行 PR、无运行时复现。

待作者同步缺口后，以 V3 校验、局部链接和 scoped diff 作机械复核；它们不替代上述判断。
