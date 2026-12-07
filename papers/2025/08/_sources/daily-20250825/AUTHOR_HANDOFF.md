# 2025-08-25 Daily：作者交接

作者范围到 [V3 正文](../../25/README.md) 和本目录止；没有其他日、索引、Books、State 或 Git 写入。首批收到的独立反馈在 [CALIBRATION](CALIBRATION.md)，未收到的范围不预签。整日状态仍是「进行中」，不是把作者写完当作合同完成。

## 主会话独立复核路径

1. [来源边界与 arXiv 正控](SOURCES.md#arxiv公开批而非提交日)：对照规则版本、DC 原榜、同查询窗前/后非零、精确 DOI 的时区包络及 `2508.17361v1` 的提交/公开分歧；勿将 11 个 CDX 空响应或 HF 重定向当判定。复看每日 14 行实际入口/停止边界与必要历史目录保留项；停查腾讯，不请求验证访问。
2. [当前一个项目家族](../../25/README.md#3-候选与判断) 的四组事件及 [逐项证据](EVIDENCE.md) 全核。已收到 #15537、#15504 首批准入反馈，可复用该层；#15281 的合并与 b6258 日期字段、#15526 的实际支持范围、统计冲突与新日期证据尚须主会话独立复核。#15281 比对 PR prose 和最终 shader 的 partial 写入方式，#15504 复查 b6264 是下一 BJT 日而非合并日。25334049 既有主题/因果反馈保留；这三份同版 medRxiv JATS 的带 `-07:00` 的 `epub`/`epub-version` 属 BJT 08-25，原发布页面日级标签均保留 08-24，新增证据没有获得独立日期签收。`25334087` 尤应核图文颜色/标签与区间、Wilson 分母和 paired 设计的可验条件，不扩查全文。
3. 重点排除项全核：日期/防护反例 IPIGuard、`2508.17361v1`、具体兼容性信号 #15529 和 #15506、WanGP 日期冲突；前者仅做防护判断。其他明确排除按层抽：medRxiv 材料从领域抽取 `25333995`、应用负结果 `25334182` 各一；跨源旧日期从 [来源表](SOURCES.md#每日机构来源实查) 各挑一个完整前后切片及一个仅恢复了单篇日期的切片。可补抽一项「应用拼接无增量」（Griffith Voice）；不用逐读未触发的 105 原始目录或月榜全部。记录真实抽到的数量、未抽范围与重开哪些理由。
4. `Books：纳入本次`，逐项判断见日报；不代表授权本作者写 Books。#15281 在主会话实际落实以前为「暂缓」，不把拟稿叫已有写入；获准落盘须另做实际写后检查。最后由非作者记录实查结果，才能定本日报是否完成。发现共性错误时只重开受影响组。

## 供主会话核验的 Books 差额

**候选位置：** `INFER-TENSORRT-LLM`（Ch49）[融合范围与调度粒度都受真实资源约束](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)，建议在该小节开头、FlashFuser 的 cluster/DSM 例之前。该小节已说明跨算子融合受共享介质与同时驻留约束；缺的是在不做全融合时，把后继归约的**部分状态**提到 producer，改变单行的并行粒度而不是仅减 HBM。Ch45/Ch19 不同属该计算机制。

**证据：** [#15281 精确 patch](https://github.com/ggml-org/llama.cpp/commit/611f419cff11e4952228162a1c44cb35dff2274a.patch) 中 Add/MultiAdd 的 per-workgroup `partial_sums` 写入、`rms_norm_partials.comp` 的读/归一化、`ggml_vk_build_graph` 的单行与 producer 判断、buffer 初始化同步；[#15506](https://github.com/ggml-org/llama.cpp/commit/e78cf0d4b1bdbbc2479f11d58ce0c8f51f755875.patch) 只补受限编译边界，不混同上游版本或全设备验证。和现段 DSM 中间张量共享不同，不是跨 CTA 共享同一完整中间值；使用普通 scratch；没有单项融合测量。

**窄拟稿：**

> 不能把 Add→RMSNorm 放成一整个持久 kernel 时，仍可把后继归约的一部分提早做：单行缺少行间并行，Add 在原本分块写结果时同时写各块的平方和，Norm 读取这组 partials 再归约并并行缩放。收益是改写调度粒度，不是消灭全局依赖；scratch 的初始化、存储和同步依然付费。已有行间并行、前驱不匹配或 backend 无合适 subgroup 路径时保留普通按行归约。llama.cpp 的受限前后测量同时改了循环展开，不能把整段增益归给这条规则。

**不重复写入：** #15504 的缓存生产/映射边界已有 [Ch19 对应段](../../../../../books/part-02-model/19-kv-cache.md#depth-wise-kv-sharing-是-model-contract不是-runtime-eviction)；两个交互评估已有 [Ch66 披露和状态](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#交互任务须保存隐藏需求披露时点与状态变化)；混合任务对照已有 [Ch82 同预算及总成本](../../../../../books/part-07-agent/82-multi-agent.md#多-agent-拓扑必须先通过-equal-budget-pareto-admission)。#15537/#15526 保留为具体 runtime capability 证据，不让版本例子重复 Ch49 的布局/回退与 Build–Dispatch 论点。

## 机械验收

- V3：`python3 -B scripts/validate_research.py --report papers/2025/08/25/README.md` 通过，1 份 V3。当前仍为「进行中」。
- 链接：5 个 Markdown 共 31 处本地链接，其中 21 个锚点，全部解析。外链实际用于证据的 canonical 入口与替代原件见各段：medRxiv 部分 v1 展示 URL 对 curl 返回 403，本轮用 200 的官方归档 PDF/JATS；同批 GitHub API 后续限流，首读记录原字段，保留公开 release/merge patch/compare 供检查；不宣称所有远端链接随时可取。
- Diff：限定本日报与本日 `_sources`，首次建档共五个未跟踪 Markdown；`git diff --check` 无诊断，逐文件 `git diff --no-index --check /dev/null <文件>` 也无诊断（退出 1 表示文件相对空文件有新增）。检查了本日内容、范围和空 staged diff；未 stage、commit 或 push。
- 机械检查不代替日期、准入、采用或写后独立复核。
