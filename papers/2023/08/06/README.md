# Daily Research — 2023-08-06

**规范：** V3
**窗口：** 2023-08-05 ～ 2023-08-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:13:54+08:00

## 1. 结论

北京时间 2023-08-05 无 arXiv 常规公告批；同期日历和官方延期渠道未见本窗例外。2 个正式发布家族经深入审阅和独立复核：LocalAI 扩大标量根表达范围，但函数返回仍需单独解析；llama.cpp 将量化 CUDA 路径的能力判断收窄至配置正宽的设备。Books：Ch51 已覆盖约束与解析的分工；Ch49 补入设备可见、配置正宽与实际参与的区别，并通过独立写后复核。`f514d1b` 不入本窗；落窗日期不明及未恢复的史料按 §5 隔离，不计零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 限 08-05 模型/训练/系统；[ChatGPT 日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 核 08-03→08-09；GPTBot 定点核现行原件和旧 URL 档案 | 受阻 | GPTBot 缺可界定首公开的当期正文，见 §5 |
| SRC-ANTHROPIC | [Alignment 历史](https://alignment.anthropic.com/) 8 月相关研究与解说原件均标 08-08；Research 主题补检 | 已检查 | 未见窗内研究；限定实际栏目与主题 |
| SRC-GOOGLE-AI | [DeepMind 日期交界](https://deepmind.google/blog/page/10/)、[Research 8 月归档末页](https://research.google/blog/2023/08/?page=2) 仅 08-03、08-08、08-09；论文目录定点按日期和模型主题 | 已检查 | 未见窗内原件；博客归档不代替所有论文 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/research/publications/) 按日期和开权重/多模态主题；[AudioCraft 原件](https://about.fb.com/news/2023/08/audiocraft-generative-ai-for-music-and-audio/) 标 08-02 | 已检查 | 未见窗内同系列发布；限已检范围 |
| SRC-QWEN | [初代发布历史](https://github.com/QwenLM/Qwen#news-and-updates)、[上游源码历史](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-04&until=2023-08-06) 的北京 08-05；核流式 CLI 和 ReAct FAQ 实际差分 | 已检查 | 示例与文档修订不当成新权重或推理/Agent 机制 |
| SRC-DEEPSEEK | [官方模型目录](https://deepseek.com/en/transparency/)、[Coder 早期仓库制品](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-base) 建于 2023-10-28，另核技术稿 | 已检查 | 未见当窗具名公开材料；不由制品时钟推断成立时间或全历史覆盖 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog) 可见末端为 2024-05，[Moonshot AI](https://github.com/MoonshotAI) 现行研究集和精确日期补检 | 受阻 | 未恢复当期官方研究/发布日档，见 §5 |
| SRC-TENCENT-HUNYUAN | 按授权继续暂停，不访问 | 受阻 | 不计覆盖 |
| SRC-ZAI | [Research 中文页](https://www.zhipuai.cn/zh/research) 不露 2023；[ChatGLM2 上游更新](https://github.com/zai-org/ChatGLM2-6B#更新信息) 07-31，主线历史无该窗代码记录 | 受阻 | 已核主模型切片，未恢复当期机构研究目录，见 §5 |
| SRC-BYTEDANCE-SEED | [2023 目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)复取 11/12 条、无下一页；[火山方舟的 2023 回顾](https://docs.volcengine.com/docs/in-depth-report/2023-the-yearof-volcano-engines-volcano-engines?lang=en) 证实 6 月云雀已存在；08-05 批式大数据峰会材料不属本窗主线 | 受阻 | 未恢复当期 Seed/云雀技术档，缺第 12 条身份，见 §5 |
| SRC-BAIDU-ERNIE | 恢复[千帆版本更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2023 年 8 月整节，窗两侧为 08-02 LoRA、08-08 插件回显和模型调优；另核技术博客与源码 | 已检查 | 无 08-05 千帆条目；该表不代表百度全部研究 |
| SRC-XIAOMI-MIMO | [小米官方里程碑](https://www.mi.com/global/about/)及开源目录确认 MiMo 属 2025 来源 | 不适用 | 非小米其他研究的判断 |
| SRC-MINIMAX | 中英博客/开源组织和 [MiniMax 申报历史里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212) 的 5、6、9、11 月早期发布对照 | 已检查 | 未见窗内具名发布；已知里程碑不是日级档案 |
| SRC-ARXIV | [2023-08-03 同期日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 和[官方博客](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)，并定点核 `2308.02828v1` | 已检查 | 未见临时批；不以此声明已取得同期事故档案 |
| SRC-LLAMA-CPP | [上游主线](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-04&until=2023-08-06)、4 个落窗 tag 和具名 PR；低位 CUDA 资格/空事件修复同版计 1 家族 | 已检查 | 排除已交代去重的 #2525 和窗外 `f514d1b` 发布 |
| 表外：[LocalAI](https://github.com/mudler/LocalAI/releases/tag/v1.23.2) | 精确 tag、发布正文和前版差异的 8 个补丁；深入核 #862/#864 | 已检查 | 不声称 runtime 性能或全面 schema 兼容 |
| 表外：[Stability AI StableLM](https://github.com/Stability-AI/StableLM#news) | 裸日期、[技术 PR #95](https://github.com/Stability-AI/StableLM/pull/95) 和 HF 的 3B/7B 两个精确上传、恢复快照对照 | 受阻 | 08-05 的权重外部可访问时间未知；可核技术 PR 在北京 08-06，见 §5 |
| 表外：[KDD 2023](https://kdd.org/kdd2023/) | 查看本届正文目录的 token pruning、embedding compression、Prompt；定点核 ToP、MetricPrompt、LightToken | 受阻 | 前两项已有 6 月稿；只留 LightToken 的公开日问题，见 §5 |
| 表外：[纽约联储的会议存档](https://www.newyorkfed.org/medialibrary/media/research/conference/2023/fintech/400pm_hansen_paper_kazinnik_2023.pdf#page=1) | 核唯一具名 Fedspeak 摘要；仅既有 LLM 在货币政策表述任务的应用 | 已检查 | 不为不在主线的稿追首公开时刻 |

原件、查询和停点见[来源记录](../_sources/daily-20230806/DISCOVERY.md)。

主要排除：[llama.cpp #2525](https://github.com/ggml-org/llama.cpp/pull/2525) 北京 08-05 22:18:08 开帖，但与 [北京 08-06 00:54:36 的 `f514d1b` 发布](https://github.com/ggml-org/llama.cpp/releases/tag/master-f514d1b) 没有独立机制或边界，不重复计数；[`2308.02828v1`](https://arxiv.org/abs/2308.02828v1) 的 08-05 是提交日，公告联合约束落在北京 08-08。KDD 的 ToP 和 MetricPrompt 有 6 月公开原件；Qwen 的 CLI 与 stop-token 文档修订未改变现有推理或 Agent 接口。三个日期不明项不当作已排除贡献，见 §5。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LocalAI v1.23.2](https://github.com/mudler/LocalAI/releases/tag/v1.23.2) | 2023-08-05 | 扩展语法转换器的标量根与部分 JSON 词法，函数返回的换行修复揭示语法掩码和 API 解析不能互相代替。2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 结构化生成](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |
| [llama.cpp `master-4329d1a`](https://github.com/ggml-org/llama.cpp/releases/tag/master-4329d1a) | 2023-08-05 | 按配置正宽而不是进程全部可见设备计算低位路径的共同能力门槛；另一修补避免等待不存在的事件。2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 Build-time 与 Runtime-time](../../../../books/part-05-inference-system/49-tensorrt-llm.md#build-time-与-runtime-time) |

## 4. 证据与知识整合

### [LocalAI v1.23.2](https://github.com/mudler/LocalAI/releases/tag/v1.23.2)

发布原页的 `relative-time` 为 `2023-08-05T13:11:39Z`，即 `2023-08-05T21:11:39+08:00`，指向 `acd829a7a0e1623c0871c8b34c36c76afd4feac8`。在[前后版本的 8 个补丁](https://github.com/mudler/LocalAI/compare/v1.23.1...v1.23.2.patch) 中，#862 与 #864 改变不同的验收层；#856 模板、#860 参数下传与依赖更新不视作同一机制的证据。

- **编译到语法。** [转换器](https://github.com/mudler/LocalAI/blob/acd829a7a0e1623c0871c8b34c36c76afd4feac8/pkg/grammar/json_schema.go#L173) 已有对象/数组路径；#862 将标量位于根时的规则名改为入口 `root`，避免只有 `integer` 等名而没有入口。`integer` 增负号，`number` 增小数/指数，`string` 增转义；不是仅开了参数开关。变更中的[golden 文本](https://github.com/mudler/LocalAI/blob/acd829a7a0e1623c0871c8b34c36c76afd4feac8/pkg/grammar/json_schema_test.go) 更新的是嵌套字符串文法，未见本次补丁增加独立的标量根运行时正反例。静态规则也不推出完整 JSON Schema 方言覆盖；不把数字、转义支持与任意约束或语义正确混同。
- **解析到 API。** 确版 [ChatEndpoint 的请求分支](https://github.com/mudler/LocalAI/blob/acd829a7a0e1623c0871c8b34c36c76afd4feac8/api/openai/chat.go#L99) 将函数声明编译成语法时仍使用对象合同，且函数模式不走流式分支。[返回分支](https://github.com/mudler/LocalAI/blob/acd829a7a0e1623c0871c8b34c36c76afd4feac8/api/openai/chat.go#L274) 的 #864 只在解析前把引号包围的 CR/LF 转成转义文本，再反序列化、映射函数名和重新编码 `arguments`；仍没有处理这里的 `Unmarshal` 错误。因而它是输入清理，不是完全验证、语义保真或标量函数返回合同。无性能对照或端到端接受率，未执行该版本测试。

**Books 作者建议：已有覆盖。** [Ch51 `INFER-SGLANG` 的 Structured Generation](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) 明确分开逐 token 约束与生成后的解析，并要求以模板、tokenizer、stop、parser 的同版本验载荷边界。此版提供转换器入口和非流式解析前换行转义的历史例子，但不改变该分层或引入新通用安全门槛；不新增书稿，也不写成 SGLang 特性。

### [llama.cpp `master-4329d1a`](https://github.com/ggml-org/llama.cpp/releases/tag/master-4329d1a)

发布原页的 `relative-time` 为 `2023-08-04T16:21:36Z`，即 `2023-08-05T00:21:36+08:00`，对应 `4329d1acb01c353803a54733b8eef9d93d0b84b2`。[#2506](https://github.com/ggml-org/llama.cpp/pull/2506) 更早开帖及合入；[相对前一个 nightly](https://github.com/ggml-org/llama.cpp/compare/3498588...4329d1a.patch) 只有 #2505 和 #2506 两项，不含 #2525 的计算重排。

- **旧路径和修正。** [确版 dispatch](https://github.com/ggml-org/llama.cpp/blob/4329d1acb01c353803a54733b8eef9d93d0b84b2/ggml-cuda.cu#L5334) 原来用所有 CUDA 可见卡的最低能力作为整数矩阵路径门槛；现在只对累计 `g_tensor_split` 的正宽区间取最小值。PR 报告给出 P40（6.1）和 GTX 970（5.2）、分片 `1,0`：由代码可推，新集合最低值是 6.1，旧值则是 5.2；若两张卡都承担正比例，最低值仍为 5.2。在开关已打开、权重已量化且走该矩阵分支的前提下，前者允许 DP4A 路径，未满足则仍可选 cuBLAS。它没有重写已更早分支处理的单列向量路径，不等于支持在旧卡运行 DP4A。
- **同步和反例边界。** #2505 只在回到主流等待时先检查 peer event 存在，不取消有效依赖。实际 [row range](https://github.com/ggml-org/llama.cpp/blob/4329d1acb01c353803a54733b8eef9d93d0b84b2/ggml-cuda.cu#L4984) 还按 tile 取整并跳过空区间；所以 #2506 使用的是配置分片判据，并不逐算子重算物理参与集合。PR 中隐藏旧卡是以前可用但改变进程可见硬件的替代；本次无需隐藏显示卡。不以报告者能切到该路径推断速度、数字等价或同步对所有拓扑正确。模型、权重、输入输出长度、batch、并发、SLO 和可比时延均未实测或披露；未复现。

**Books：已整合。** [`INFER-TENSORRT-LLM` Ch49「Build-time 与 Runtime-time」](../../../../books/part-05-inference-system/49-tensorrt-llm.md#build-time-与-runtime-time) 原本没有区分可见、配置正宽、实际参与三组。新段保留相反两种取整边界：正宽可能变空；零宽末卡的上界取总行数，可能承担未对齐尾行。它要求依本算子的实际切分验公共指令门槛，另核同步依赖，保留兼容路径；没有把本版分派当实际参与的测量或写成 TensorRT-LLM 实现。非作者写前核对纠正了末卡总行数的定义；Dirac 写后读回两段及相邻内容，并按确版检查通过。

## 5. 缺口与下一步

**本窗终态保留项**：以下外部缺口已隔离，不计作候选、零命中或覆盖通过，不用于正面证据、Books、「无遗漏」断言或性能/安全保证。仅在所列原件到达后定点重开，不回跑整日。

- **StableLM-Alpha v2**：[README 裸日期](https://github.com/Stability-AI/StableLM#news) 与 [PR #95](https://github.com/Stability-AI/StableLM/pull/95) 的北京 08-06 开帖不是同一事件；HF `main` 的 08-04 上传不是对外发布时间。要判定 08-05 是否可收，需 HF 权重版本的带日期可访问快照、平台可见性日志或作者同版公告。只重开该家族的制品/首发归属，不把 PR 前移。
- **LightToken**：[作者稿](https://www.amazon.science/publications/lighttoken-a-task-and-model-agnostic-lightweight-token-embedding-framework-for-pre-trained-language-models) 可读，但 [ACM 逐篇页](https://dl.acm.org/doi/10.1145/3580305.3599416) 遇验证，Crossref 仅核到总集 08-04 日期级元数据；KDD 08-05 可用性新闻不证明逐篇首次上线。得到带可核时区的逐篇上线记录或作者首发原件，再只重查 DOI `10.1145/3580305.3599416` 是否落在北京 08-05。
- **GPTBot**：[现行官方文档](https://developers.openai.com/api/docs/bots) 无历史首发时钟；旧 URL 几日后捕获的是渲染外壳。取得同期正文及可界定 08-05 的原始发布/部署记录后再定点判断。仅一个家族日期问题，不先分配给两个日报。
- **机构日档**：[月之暗面](https://platform.kimi.com/blog)、[智谱 Research](https://www.zhipuai.cn/zh/research)、[Seed/云雀](https://seed.bytedance.com/en/public_papers) 尚无可读的当期技术公告日档；已恢复的现行目录或项目切片不能替代机构日档。取得任一机构的目标日官方目录、技术原件或可核快照，只复查该来源的主线切片。
- **arXiv 例外**：[同期日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)与官方博客未见本窗异常批次，但未恢复同期事故档案。仅在取得落窗的官方异常公告、原始订阅抬头或确切公告记录后，重开受影响批次或事件。

**授权暂停（非外部缺件）**：`SRC-TENCENT-HUNYUAN` 保持不访问、不计覆盖，只有另行授权才重开。

## 6. 复核

复核者：主会话（非报告作者）；Ch49 实际写后由 Dirac 独立检查

结论：通过

独立重取两份 release 页的原时钟和确版补丁，核 LocalAI grammar 根规则与 API 解析不是同一修正；复读 Ch51 的 token 允许集、parser 和载荷合同，已有覆盖。复核 llama.cpp 能力选择与 event guard 不同，并采用 Ch49 的独立写后结论。抽核同族的 #2525 与窗外 `f514d1b` 时钟、arXiv 提交日和同期日程、千帆 8 月功能档、Seed 实际返回 11/12。承认机构和具名材料缺档，不称全域无遗漏；两项发布均不据代码差异声称生产性能或端到端可用性。

机器检查：V3 格式与一致性、42 项窗口测试通过，不替代语义复核。
