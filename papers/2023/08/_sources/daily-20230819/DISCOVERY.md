# 2023-08-19 Daily：发现与筛选

执行时间 2026-12-16T10:24:29+08:00，只取北京时间 2023-08-18，即 UTC `[2023-08-17T16:00:00Z, 2023-08-18T16:00:00Z)`。无已验收当日正文或既有候选可继承；不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230817&to=20230819&output=json&filter=statuscode:200&fl=timestamp,digest)。[延期通知](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)取消美东周四常规公告；截至本窗 [08-18 10:07:37Z 快照](https://web.archive.org/web/20230818100737id_/https://arxiv.org/list/cs/new)仍为 08-17 的三段、481 项

延期公告规定原计划美东 08-17 20:00（北京 08-18 08:00）的常规新发延到美东 08-20 20:00（北京 08-21 08:00）。直接回放原榜佐证没有看到新批。若有异常替换或临时公告的线索才针对具名项核查，不派发 481 项旧榜，不用 Catchup。

## 具名筛选及复核样本

- 拟入 llama.cpp #2553 和 #2626。排除对照：[LocalStorage 模板 #2486](https://github.com/ggml-org/llama.cpp/pull/2486)只改变浏览器端模板持久化，不涉及引擎复用或运行时调度；[AVIS 较早论文](https://arxiv.org/abs/2306.08129)不是 08-18 博客首发。
- 待核 [IP-Adapter SDXL](https://github.com/tencent-ailab/IP-Adapter#release)作者声明 08-18 增加代码和模型；区分单纯支持新底座与能实证的新条件兼容约束。另核 [GGUF 变更预告](https://github.com/ggml-org/llama.cpp/commit/7af633aec339367e36c867ae709088d6a801aa75)的确切文档内容，不把预告当格式生效。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。#2553 公开合入 08-17 23:54:44Z（北京 08-18 07:54:44）；#2626 08-18 10:44:58Z（北京 18:44:58），实际 tag 发布另查。IP-Adapter 检查只限已命中的具名项目，不恢复暂停混元。

从[报告 §5](../../19/README.md#5-缺口与下一步)继续。

- [DataCite registered 同窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-08-17T16:00:00Z%20TO%202023-08-18T15:59:59Z%5D&page%5Bsize%5D=10)和相同输入下的 `created` 两接口均实际返回 total=0，只作补证，不证明无实质修订或索引迟录。
- 确版 release 原件均取得：604b8bd 08-18T00:25:29Z 以及 097e121 08-18T11:20:42Z，和本窗合并事件去重。IP-Adapter SDXL 作者日志、HF `c8a452fe3` 与代码提交 `ca2e4a3` 相互支持本窗制品变化；另一个初代 checkpoint 的 08-16 上传不应和 SDXL 重计为同一个 release。
- 机构当窗恢复使用 CDX `from=20230817&to=20230818&limit=8&filter=statuscode:200&output=json`，Anthropic Research、Google Publications、DeepSeek 官网、Moonshot 官网、智谱 Research、Seed Research、ERNIE Blog 和 MiniMax Blog 八个精确 URL 均实取空。缺档与可继续执行的确版和作者公开条件分开，不能由空索引断言零命中。

## 独立局部回执与补证

- 本对话核 [#2553 主线确版](https://github.com/ggml-org/llama.cpp/commit/604b8bdfa6320bbcb018eebcc1252dfede603c6b.patch) 的候选试算与正式接受是两条调用：候选仅借已提交的 UTF-8 前缀作临时判断，只有接受路径更新持久部分状态；测试代码变更不等本次执行过测试。Ch51 已有约束提交/回退，[Ch11 正文](../../../../books/part-02-model/11-tokenizer.md)在 UTF-8 段已写 partial decoder state，不另为相同职责建议写入。
- [#2626 主线确版](https://github.com/ggml-org/llama.cpp/commit/097e121.patch)的 benchmark 分开构造只处理 prompt 与只逐 token 生成的测试实例并保留重复测量，不能从示例推出一个用户请求的真实净速。独立新增的窄补证：该合入另把函数内静态的 `MEM_REQ_SCRATCH0(n_ctx)` 结果改成依传入参数每次构表，不是 benchmark 功能或加速来源，也不签新公式覆盖任意 n_ctx。
- 复取 [IP-Adapter HF 提交 API](https://huggingface.co/api/models/h94/IP-Adapter/commits/main)，确版 `c8a452fe3981dfbf208ecaeb26b0e19a9fbdb6ff` 于 08-18 07:41:08Z 提交；GitHub 作者 08-18 记录与 `IPAdapterXL` 传递 pooled/negative pooled text 匹配。只签兼容界面，不读取或执行权重，不把该具名项目当作恢复暂停机构源。
- 本窗 structured GitHub 复查：Moonshot master `4501715f7ca55f891990701e91a8bc58b37a7656`、ChatGLM2 main `cb8e8b43c0951b32614f25c03e1ab593a0603a1c`、ERNIE release/v1.5 `c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe` 均有效空、无续页。Qwen 两行都在窗外，HF 7B/7B-Chat 各 30/36 条均当窗空。
- llama.cpp 主线 15 条中 8 条窗内、末页；[GGUF 预告](https://github.com/ggml-org/llama.cpp/commit/7af633aec339367e36c867ae709088d6a801aa75.patch)只改 README，不改制品格式、解析器或加载；#2486 是浏览器 LocalStorage 模板，#2647 说明、#2554 Zig 构建、Rust 链接及 ETA 显示不为此日报单独增加 runtime 候选。原始目录仍按 §2 的具体口径保留。

## 当日机构普通待办补检

- Google 月档第 1/2 页各显示 9/3 个带日期博客卡，只有 08-18 AVIS 进入本窗。对读 [Results](https://research.google/blog/autonomous-visual-information-seeking-with-large-language-models/#results) 与 [六月 exact v1 §4、附录 B 表 3](https://arxiv.org/html/2306.08129v1#S4)：Infoseek 未见实体 50.7 与 OK-VQA 60.2 均已有，决策图和工具反馈也非八月新增。博客有一张相邻图的 caption 写 A-OKVQA，与正文的 OK-VQA 不一致；不据 caption 断有独立新测试。DeepMind 第 9 页近邻 08-19 Levin Tree Search、08-22 Nevis’22，未见 08-18 日标。不扩写旧工作。
- Anthropic [Research](https://www.anthropic.com/research)首个 HTML 有 68 个唯一 `publishedOn` 日期；`?page=2/3` 日期同摘要 `786c5ac1af`，未真正翻页。[alignment 新闻](https://www.anthropic.com/news?subjects=alignment)有 95 个唯一日期，无本窗。随后实际通过 Research 页 `See more` 加载，计日期文本而不计唯一论文：首屏 25 条，首七次各扩 24 条；最后页面状态确认又增加 8 篇且按钮消失，完整可见快照 225 个日期文本（含重复组件）。最后一批日期跨 [10-04 Challenges in evaluating AI systems](https://www.anthropic.com/research/evaluating-ai-systems)至 08-08 influence-functions 两条，未见 08-18。Sitemap 的 `lastmod` 不代首发。此停止点只保证可遍历作者目录，不外推删除项。
- DeepSeek [公开组织仓库](https://github.com/orgs/deepseek-ai/repositories?type=all)返回 47 个仓的两页列表，首屏 30；[具名 DeepSeek-Coder 主线日切片](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-08-17T16%3A00%3A00Z&until=2023-08-18T16%3A00%3A00Z)独立取到 `currentOid=2f9fd85927c669dae3c0fbb2d607274023af243e`，空分组且 `hasNextPage=false`。现行组织列表未按历史创建日排序，不把首屏仓数当同日覆盖；同期官网 CDX 空后只保留具名研究原件或当时目录作为重开条件。
- MiniMax 英文博客 HTML 实取 200，24 个唯一 ISO 字符串横跨 2025-10-27～2026-12-16；没有直接历史筛选命中 2023，本日 exact CDX 也为空。重开需要同窗文章日期或历史可枚举目录，不使用现页最早日期断言机构当时没有研究。
