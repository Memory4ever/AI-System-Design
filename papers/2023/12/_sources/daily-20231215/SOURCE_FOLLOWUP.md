# 2023-12-15 机构与公开工件补筛

作者本日独立上下文，窗口 BJT 2023-12-14，UTC 12-13 16:00～12-14 16:00（不含右界）。只记录新增来源和候选线索，不重复 FunSearch、SwitchHead 或共享 Books。

## 可归窗部署契约交接

[Qwen #804](https://github.com/QwenLM/Qwen/pull/804#event-11245509957)官方页面实取 200：创建 12-14 08:59:02Z，公开合入 `mergedTime=2023-12-14T09:15:46Z`（BJT 17:15:46）；不是主支列表内 commit 时间，也不是相邻 09:15:37Z 时间字段。[精确父子补丁](https://github.com/QwenLM/Qwen/commit/b7eb73d6ec4dca4dd1433033ef731b1eb88bd053.patch)实取 200，只变动英、中、日三份 README。拟窄入 2+1+2=5、Ch50 仅报告：当期作者区分上游 vLLM 安装路径和供此模型 INT4 GPTQ 的 fork 安装路径，INT8 则仍是将来说明；新文档的模型选择、dtype 与 TP 示例不等执行证明。不要从此 PR 推 fork 首次公开、上游版本全不支持 GPTQ 或实际吞吐。请非作者先校准同家族前史和文档边界。

Qwen 官方日期页实际返回三条，窗口内同一 PR 的父/合入记一族，前日 BJT 23:32 的 `07602f7` 只是图片且出窗。Qwen-VL 主支页为 HTTP 200、明确无提交；只闭该入口。

## 其他实取及恢复边界

- [OpenAI Research 12-14 00:53:51Z](https://web.archive.org/web/20231214005351id_/https://openai.com/research)本窗实得 200、333546 bytes，标题 `Research index`、21 个目录路径加 `_payload`。同期 Blog [00:53:47Z](https://web.archive.org/web/20231214005347id_/https://openai.com/blog/)确有索引记录，该原始回放本次读超时；Research 另一条 21:26Z 已出 BJT 右界。单帧不替全站，不改变本日已有两技术项在右界后才得正文的约束。
- Anthropic Research/News、Meta FAIR Research/Blog、Kimi Blog、MiniMax 双域、ERNIE 技术博客，用 UTC 12-13～15 exact CDX 实取 HTTP 200；无归窗记录。Meta Research 较近捕获为 12-15 20:37:07Z，窗外。只在取到同期可读目录或具名正文后补，未将空档归零。
- Moonshot 的 [Cookbook](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook/commits?since=2023-12-13T16%3A00%3A00Z&until=2023-12-14T15%3A59%3A59Z&per_page=100)、[站点仓](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?since=2023-12-13T16%3A00%3A00Z&until=2023-12-14T15%3A59%3A59Z&per_page=100)与[组织配置仓](https://api.github.com/repos/MoonshotAI/.github/commits?since=2023-12-13T16%3A00%3A00Z&until=2023-12-14T15%3A59%3A59Z&per_page=100)的默认分支精确日切分别实得 HTTP 200 / 5 bytes / JSON 空数组。这个范围只限三个可枚举仓，不替同期可见的技术 Blog、删仓或未署名的发布；没有独立具名信号时不继续遍历其它年份。
- DeepSeek LLM/Coder 两个官方主支日期页均 200、解析至末页没有提交；ChatGLM3 同口径没有提交。CogVLM 主支日期页 200、回带 6 条，手动以字段原时区剔除 b7aa26f（BJT 12-13）、69dabbf、6948a38（BJT 12-15），余 3 条本窗 Git 时间。实际补丁 [4d53d99](https://github.com/zai-org/CogVLM/commit/4d53d99aa3bfdb8d6c4f7ee7138ecffe3b17de88.patch)不是单纯 typo，改 CLI 路径、低位加载和参数绑定；[76b44c7](https://github.com/zai-org/CogVLM/commit/76b44c7a2e6c12a15d1a525a1e7cffe200447142.patch)改 web demo 组织；[4b99e19](https://github.com/zai-org/CogVLM/commit/4b99e1983da78e3473f84d214547c64b58bb1f96.patch)改模型和 tokenizer 环境变量默认值。三件留作一个静态兼容线索，等实际公开事件原时钟再定准入，不借当前默认权重或 Git 作者时钟认发布日期。

## 日期与目录定点终止条件

- **Google：** [官方 Research Blog 的 2023-12 月档](https://research.google/blog/2023/12/)在 12-10 与 12-15 之间无文章条目，仅限定这一个月档入口。[DeepMind 选集第 7 页](https://deepmind.google/research/publications/page/7/)的 [Meta-in-context learning](https://deepmind.google/research/publications/33809/)标 12-14，回查 [2023-05 的 arXiv v1](https://arxiv.org/abs/2305.12907v1)已含任务序列、随经验调整学习策略及现实数据实验，不重计。只在取得同期可枚举的 Pubs 批次或具名新增正文后恢复，不能用当前选集证明全日覆盖。FunSearch / Imagen 两个真实事件单列。
- **CogVLM：** 逐 commit 调官方关联 PR 端点均得 HTTP 200。4d53d99 关联 [#192](https://api.github.com/repos/zai-org/CogVLM/pulls/192)，创建 `12-15 14:51:30Z`、合入 `14:51:55Z` 均出窗；其 Git 时间不是发布钟。另两条归 [#185](https://api.github.com/repos/zai-org/CogVLM/pulls/185)，公开 PR 创建 `12-14 15:11:52Z`，即 BJT 23:11:52；合入 `12-15 01:54:17Z`，即 BJT 09:54:17（窗外）。[PR commits](https://api.github.com/repos/zai-org/CogVLM/pulls/185/commits)和[事件线](https://api.github.com/repos/zai-org/CogVLM/issues/185/timeline)亦为 200：当前两次 commit 分别记录 `15:11:02Z`、`15:12:24Z`，后者晚于 PR 创建；`committed` 项没有实际事件公开钟，PR 初版无正文。不能把当前三件都算入本窗，也不能说 PR 创建在窗外。恢复只要能确定 #185 `opened`/`synchronize` 的当期公开 head 或其可读差分；#192 的旧 Git 时间不再追。
- **百度 ERNIE：** [官方仓库元数据](https://api.github.com/repos/PaddlePaddle/ERNIE)给当前默认 `release/v1.5`；该 ref 与 `develop` 在 `[12-13 16:00Z, 12-14 15:59:59Z]` 的提交公开接口均实取 200 `[]`。这是所查两个 ref 的提交窗口，不代表历史全部 refs、文档或发布；[千帆月更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)的相邻日记录不替 ERNIE 实验档。仅具名同期技术原件或可枚举历史 Research 目录可重开，不把缺档写零。
