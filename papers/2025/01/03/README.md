# Daily Research — 2025-01-03

**规范：** V3
**窗口：** 2025-01-02 ～ 2025-01-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T09:29:17+08:00

## 1. 结论

本窗确认一个材料家族：llama.cpp b4406 把已加载 LoRA 的缩放配置从全局默认扩到每个请求。该版本一次组批只能给共享执行上下文应用一组 adapter；即使基座和 token 形状相同，不同配置也要分批。切换配置还会使同一 slot 的旧前缀失去普通复用资格。这是特定实现的正确性与兼容性边界，不是吞吐实测或所有后端必须分批的结论。

一个候选已完成源码证据审阅及独立复核，其只读权重的合批资格已写入 [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md#只读权重也可能有合批限制)并通过写后复核。arXiv 当天的例行公告因美国元旦顺延，DataCite 同窗也没有可见 arXiv DOI 登记；目标日的历史非例行公告和若干机构同期档案仍不能完全恢复。Meta 目录上的具名计算图放置论文是旧稿再索引，不计本窗候选。

## 2. 来源覆盖

逐入口范围、近邻日期、停止点和排除记录见[本窗追踪](../_sources/daily-20250103/DISCOVERY.md)。没有扫描每周来源；按需仅处理已有发布/论文线索。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 及 [官方 RSS](https://openai.com/news/rss.xml)，完整解析 1,434 条 `pubDate` 换算 BJT；最近邻 12-27 → 01-14，窗口无条目 | 已检查 | 仅对 RSS 所含发布有效；相邻 GPT-4o-mini 微调修复不在窗内 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [News](https://www.anthropic.com/news) 所返历史日期、模型/训练/Agent 的限日域检索；核 [Building effective agents](https://www.anthropic.com/research/building-effective-agents) 12-19 | 受阻 | 当前研究入口只给选集，缺 01-02 的可核官方研究目录 |
| SRC-GOOGLE-AI | [DeepMind News 第 8 页](https://deepmind.google/blog/page/8/) 跨 2025-02 → 2024-12；[Google Research 1 月 Blog](https://research.google/blog/2025/01/) 3 项至 01-16 | 受阻 | 两个 Blog 切片未见窗内项；Publications 不能用 Blog 替代，指定家族遵循现行访问停止 |
| SRC-META-AI | [Publications 第 10 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=relevance) 越过 01-04、01-02 至 12-18；01-02 条目与 2024 预印本和 NeurIPS 正文匹配；第 11 页已到 2024-10 | 受阻 | 已处置具名目录条目；现有滚动搜索混排日期，并非当期 FAIR 公告/研究原件的完整切片 |
| SRC-QWEN | [官方 Blog 第 4 页](https://qwenlm.github.io/page/4/) 尾 01-14，[第 5 页](https://qwenlm.github.io/page/5/) 首 12-25，核 10 项的站点日期后停止 | 已检查 | 目录没有目标日；不把相邻发布移入本窗 |
| SRC-DEEPSEEK | [官网 V3](https://www.deepseek.com/news/deepseek-v3/)、[变更记录](https://api-docs.deepseek.com/updates/)及 [V3 仓主支窗内提交](https://api.github.com/repos/deepseek-ai/DeepSeek-V3/commits?since=2025-01-01T16:00:00Z&until=2025-01-02T15:59:59Z&per_page=100)；12-26 V3 → 01-20 R1；窗内仅一处 README 排版 | 已检查 | 只核该具名研究工件与变更记录，不当组织历史总目录 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 与 [API 变更日志](https://platform.kimi.com/blog/posts/changelog)，日志邻接 12-02 → 01-13；[研究仓入口](https://github.com/MoonshotAI)限于近窗公开具名项目 | 已检查 | 该官方切片未见 01-02；没有遍扫组织历史 |
| SRC-TENCENT-HUNYUAN | 维持既有访问停止；本轮未请求、未变更路径、未交给他人恢复 | 受阻 | 不视作零命中或覆盖完成 |
| SRC-ZAI | [Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2) 止于 2025-12-07（`hasMore=false`）；[发布说明](https://docs.z.ai/release-notes/new-released)所返 2025 日期只补到 09-30；[GLM-4 主支](https://github.com/zai-org/GLM-4) 目标 UTC 切片无提交 | 受阻 | 缺 01-02 官方历史 Research/release 切片；具名仓无提交不等机构无发布 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 经官方列表 API，在两年边界检查 2024 降序首批和 2025 升序首批；论文 12-19 → 01-14，Blog 12-12 → 01-06 | 已检查 | 仅官方目录中可见的 US 条目；目录日期不作首公开日期 |
| SRC-BAIDU-ERNIE | [中文 Blog 终页 2/2](https://ernie.baidu.com/blog/zh/page/2/) 止于 2025-06-30；[官方研究页](https://ernie.baidu.com/zh/research/)及 [ERNIE 具名仓](https://github.com/PaddlePaddle/ERNIE) 目标 UTC 主支切片 | 受阻 | 旧 Blog 未到 01-02，目标日该仓无提交不弥补官方档案 |
| SRC-XIAOMI-MIMO | 现 [MiMo Paper](https://mimo.xiaomi.com/) 最早条目 2025-05-12；现 [MiMo 官方组织](https://api.github.com/orgs/XiaomiMiMo) 和 [首个 MiMo 模型仓](https://api.github.com/repos/XiaomiMiMo/MiMo) 分别到 2025-04-19、04-26 才创建 | 不适用 | 指注册表的 MiMo 来源与系列，不涉及其他小米研究 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)与 [Agent Tech Blog](https://code.minimax.io/docs/techblog)；核 [MiniMax-01 公开公告](https://www.minimax.io/news/minimax-01-series-2) 01-15、作者仓 01-14 创建 UTC | 受阻 | 具名模型发布在窗外；未恢复该机构 01-02 当期研究目录 |
| SRC-ARXIV | [2025-01-06 的官方历史日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#on-deferred-mailings) 明列 01-01 美东顺延；[DataCite 本窗登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-01-01T16%3A00%3A00Z+TO+2025-01-02T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10) 合计 0、无分页，次窗查询及具名 DOI 是阳性对照 | 受阻 | 无例行批次或登记不等同于无非例行公开；缺历史非例行公告切片，月列表和 OAI 不能代替它 |
| SRC-OPENREVIEW | 既定 Google/OpenReview 指定家族 `FDruZlKWUb` 已有访问停止；本轮未访问、恢复或使用替代原件 | 受阻 | 对该家族不判断日期、内容、准入或是否重复；未扫描会议全站 |
| SRC-LLAMA-CPP | [01-02 BJT 主支 UTC 切片](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2025-01-01T16:00:00Z&until=2025-01-02T15:59:59Z&per_page=100) 2 项，定点核 [PR #10994](https://github.com/ggml-org/llama.cpp/pull/10994) 与 [b4406 正式工件](https://github.com/ggml-org/llama.cpp/releases/tag/b4406)，上一/下一有发布记录的相邻 tag 为 b4404/b4409 | 已检查 | 收一个发布家族；其余 README 链接项不改变执行。未运行模型或测性能 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp b4406：请求级 LoRA 适配器](https://github.com/ggml-org/llama.cpp/releases/tag/b4406) | 2025-01-02 | 从全局默认切换到请求选择后，将 LoRA 配置写入合批相容性和同 slot 前缀复用边界；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 只读权重也可能有合批限制](../../../../books/part-05-inference-system/46-continuous-batching.md#只读权重也可能有合批限制)；已写入并复核 |

## 4. 证据与知识整合

### [llama.cpp b4406：请求级 LoRA 适配器](https://github.com/ggml-org/llama.cpp/releases/tag/b4406)

事件是 `b4406` 发布，不是 PR 或机制的首次公开。[GitHub release API](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/b4406) 的 `published_at=2025-01-02T14:41:32Z` 即 01-02 22:41:32 BJT，指向 `0da5d860266c6928b8c9408efbd264ae59fedda6`；同一 SHA 01-02 14:05:18Z 合入，不另计。PR 12-27 UTC 已创建，01-01 19:16:50Z 转成可审阅。所收的是源码与发布接口的兼容性变化，按研究合同加深审阅。[详细位置](../_sources/daily-20250103/DISCOVERY.md#llamacpp-b4406)。

这个后端在解码所组批次前，将代表 slot 的一组 adapter 应用到共享 `llama_context`，后续 decode 可以分块。旧接口用服务端全局 scale；新请求未指定 `lora` 时仍取默认配置，显式列出时先把所有已加载项 scale 置零，再更新给出的 ID/scale，不接受从请求任意加载模型。一次 iteration 先选可推进 slot，以同 causal 类别以及逐项相等的已加载 adapter 指针和 scale 判定能否同批；不匹配的 slot 这一轮跳过。同批 decode 与可加入的 prompt 都沿用这一约束。此处的分组是单上下文使用同一组 adapter 的实现限制，不是所有多 LoRA kernel 必须拆批。

另一方面，slot 开始新请求时若 adapter 配置不同，先清空 `cache_tokens`，随后普通 prompt reuse 根据共同前缀决定 `n_past`，并移除不再属于该前缀的 slot KV。这里是同 slot 普通前缀路径拒绝沿用旧状态，不等于清空全部物理 cache 或审计出跨请求安全保证。官方版本的并发测试包括同 prompt、不同 scale 的分组，检查状态码与文本模式，且显式关闭 `cache_prompt`；它没有直接验证 cache-on、同 slot 重用时的等价性。这里只做静态审阅，没有执行测试，没有接受吞吐/时延数字：部署硬件、工作负载分布、精度和 SLO 测量未披露，不将合批变窄等同于任何固定性能降幅。

Books：[Ch46 新增小节](../../../../books/part-05-inference-system/46-continuous-batching.md#只读权重也可能有合批限制)补足即使权重只读，**所读参数集合仍可能不同**：若一个 context 每批只有一组 adapter，则按配置拆组；[Ch50](../../../../books/part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么)承载能按 token 行选低秩增量的另一条分支。写入位置接续计算兼容性，并先于更严格的可写参数提交约束。[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#跨-adapter-复用要分开语义近似与物理共享)已拥有 adapter KV 身份和不兼容时独立 Prefill，未重复写；Ch56 的集群放置/SLO、Ch30 的低秩训练机制均未改动。

## 5. 缺口与下一步

本窗终态保留项：Anthropic、Google、Meta、Z.ai、ERNIE、MiniMax 的当期研究目录不足，arXiv 非例行公告切片未恢复。只用当时带覆盖边界的官方目录、异常公告或精确版本与公开日期可查的作者原件定点重开相应来源；这些缺口不用于正面证据、Books 或无遗漏断言。对腾讯混元和指定 Google/OpenReview 家族的既有访问停止保持不变；无主动探测，不经替代入口，不委派。只有在授权变更或获准交付具体官方材料后才定点重开。

窗外说明：Meta 的 [A Structure-Aware Framework](https://ai.meta.com/research/publications/a-structure-aware-framework-for-learning-device-placements-on-computation-graphs/) 标成 01-02，但其核心机制及评价已有 [2024 v1](https://arxiv.org/abs/2405.14185v1) 和 [NeurIPS 2024 原文](https://papers.neurips.cc/paper_files/paper/2024/hash/94bd1b8c906494bada774096bd0fdd73-Abstract-Conference.html)；未见新增发布、复现工件或实质修订信号。相关 arXiv v2 提交在 01-12，不推成本日事件。OpenAI 论坛近窗修复的源声明 `Jan 2 1:48pm PST` 对应 BJT 01-03，不移入本窗。

## 6. 复核

复核者：`/root/jan03_independent`（非日报及书稿写入者）。

结论：通过

复核 1/1 候选：直接确认 b4406 的 `published_at`、tag SHA 与 PR 早于 release 的时间边界，核实该 SHA 的请求默认/显式配置、逐项比较、共享上下文与同 slot 前缀失效；并发用例关闭缓存，不证明 cache-on 等价。写后读回 Ch46 的计算深度 → 只读权重 → 可写状态衔接，核 Ch45/50 的职责边界。抽查 Meta 旧稿再索引、llama.cpp 外链与 DeepSeek 排版三条排除，以及 Qwen 归档边界、arXiv 假日与 DOI 登记区间。未重扫全部机构档案、未恢复非例行公告及停止来源、未运行实验；这些限制保留。V3 结构及 `git diff --check` 通过。
