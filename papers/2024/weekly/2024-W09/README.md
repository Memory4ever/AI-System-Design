# Weekly Research — 2024-W09

**规范：** V3
**窗口：** 2024-02-25 ～ 2024-03-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:38:20+08:00

## 1. 结论

本窗以 2024-03-03 周日汇编，复用七份已独立验收的 Daily，不把日报候选加到周级计数。七个周级家族已完成作者审阅和主协调独立候选阶段核验。KServe 的 Ingress 开关不等于已有对象被删除；Transformers 的 FP32 操作数不等于相位乘法不受 autocast 影响；Megatron 的二月 wheel 已交付不依赖 All-to-All 的 EP 分支。TensorRT-LLM 从日报邻日线索恢复真正的本周触发。Ch13、Ch21 已过主协调实际 POST，Ch21 旧锚也已定点复校通过。工程 A 正式 Release 清单补齐，窗内两项均已处置；候选与日期不变，待整周终验。

## 2. 来源覆盖

直接核对 Daily 的窗口、来源、证据、Books 决定及独立记录：[02-26](../../02/26/README.md)、[02-27](../../02/27/README.md)、[02-28](../../02/28/README.md)、[02-29](../../02/29/README.md)、[03-01](../../03/01/README.md)、[03-02](../../03/02/README.md)、[03-03](../../03/03/README.md)。下表中的日级计数按 [W09 复用账](../_sources/DAILY_REUSE.md#2024-w09)与实际条目核对；原清单不再重扫。每周来源复用[工程 A 恢复清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B](../_sources/RELEASES_B.md)、[PyPI](../_sources/PYPI.md#2024-w09)、[机构](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)，只定点核有差额的原件。时间归周用北京时，区分 Release、构建包、PR 和论文公告。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7/7 已验 Daily 官档与具名发布 | 已检查 | 限日级登记入口 |
| SRC-ANTHROPIC | 4/7 已查，3/7 继承 Research/News 历史访问缺口 | 受阻 | 当期日期目录或具名一手原件 |
| SRC-GOOGLE-AI | 1/7 已查，6/7 当期出版列表缺；具名 Re-Align 见 §5 | 受阻 | 不把博客零命中替代 Research 与 DeepMind 原件 |
| SRC-META-AI | 1/7 已查，6/7 限 FAIR 精选、工程档及具名定点 | 受阻 | 同期可枚举技术目录或具名作者正文 |
| SRC-QWEN | 7/7 日级官方项目与博客 | 已检查 | 不从第三方支持推首发 |
| SRC-DEEPSEEK | 3/7 已查，4/7 继承历史入口缺口 | 受阻 | 可定日的同期研究或制品 |
| SRC-MOONSHOT | 1/7 已查，6/7 旧官网、平台和项目只见局部 | 受阻 | 只恢复同期署日期的官方/作者原件 |
| SRC-TENCENT-HUNYUAN | 7/7 暂停；本周未访问 | 受阻 | 仅在用户明确恢复后定点重开 |
| SRC-ZAI | 2/7 已查，5/7 只有旧产品、研究入口或原仓切片 | 受阻 | 同期研究档或具名作者稿 |
| SRC-BYTEDANCE-SEED | 1/7 已查，6/7 当期目录/实体不全；MegaScale 已有日稿 | 受阻 | 年筛实返与声明不符；只重开有关历史目录 |
| SRC-BAIDU-ERNIE | 2/7 已查，5/7 仅局部官档与仓库记录 | 受阻 | 当期非产品技术发布或可定日原件 |
| SRC-XIAOMI-MIMO | 7/7 沿用日级所核 MiMo 公开入口起点 | 不适用 | 只限该发布线 |
| SRC-MINIMAX | 1/7 已查，6/7 中英文站档与项目历史不足 | 受阻 | 同期技术正文或日期目录 |
| SRC-ARXIV | 7/7 公告窗与最终裁决，实际停止位置见逐日原始记录 | 已检查 | 原日级主题范围；不使用 Catchup |
| SRC-MISTRAL | News 与 release notes 夹窗；02-26 两份 dated API 原件与 Large 公告归同族 | 已检查 | 03-28 扩围不倒填 |
| SRC-AI2 | 机构账 Research offsets 81/90/99/108 至 2023 年底；Papers 年页与主题切片限原路由 | 已检查 | 发表年不能重置先前 arXiv；不把宽列表当队列 |
| SRC-BLACK-FOREST-LABS | 可核官方公开启动和首模型 08-01 在窗后 | 不适用 | 限该公开发布线 |
| SRC-PHYSICAL-INTELLIGENCE | 官研目录下界 10-31 π₀ | 受阻 | 缺当期可定日官档；不证明组织此前不存在 |
| SRC-WORLD-LABS | 官研最旧技术原型 12-02；个人外链不当发布 | 受阻 | 当期官方技术公告或历史目录 |
| SRC-SSI | Updates 最早可见 09-04 融资，静态主页无当期技术日签 | 受阻 | 当期原始日期与正文；不扩风险主题 |
| SRC-REFLECTION-AI | Blog 实返卡片下界 2025-08-09，Newsroom 更晚 | 受阻 | 不据当前范围判 2024 历史空白 |
| SRC-AMI-LABS | Updates 明示 2026-03-10 公开启动 | 不适用 | 不以成员前身填档 |
| SRC-THINKING-MACHINES | Connectionism 止于 2025-09-10、News 10-01 | 受阻 | 同期技术档或可定日公开起点 |
| SRC-PRIME-INTELLECT | 官网 2024 五项至 04-23；可见档未到本窗 | 受阻 | 当期机构原件，不能以四月文章证明二月没有 |
| SRC-SAKANA-AI | 同一 Blog 英日去重，2023-07-07 与 2025-01-15 包夹 2024 | 已检查 | 限机构账实际公开目录，有关新技术下一信号 03-21 |
| SRC-RECURSIVE | 机构原始发布线于 2026 公开 | 不适用 | 不判断此前私人活动 |
| SRC-MIND-LAB | Updates 向下止于自报 2025-12-01 Introducing Mind Lab | 不适用 | 不拼接母机构前史 |
| SRC-SAND-AI | Research 三张卡均 2025-04-21，同查其正式 Release 目录 | 受阻 | 同期可定日原件或公开制品 |
| SRC-EVERMIND | 官方 Blogs 混排至 2025-11-18 | 受阻 | 同期署名 EverMind 的日期/原件 |
| SRC-METR | Research 目录在 2023-07-31 与 2024-02-29 可见边界，定点 02-29 原公告 | 已检查 | 只取非操作性评价合同，不将现行规范投回当日 |
| SRC-PYTORCH | A p1 末页，本窗无正式对象；PyPI 本周无 torch | 已检查 | 限正式发行与包，不扫主支 |
| SRC-MEGATRON-LM | A p1 末页，本窗无正式对象；02-26 PyPI 0.5.0 两版对照，03-23 GitHub Release 单列 | 已检查 | 只检确版 wheel 选定模块，不推同名对象代码等价 |
| SRC-DEEPSPEED | A p1–p2（末页），本窗仅 v0.13.4；实核 02-27 Release 与同日 PyPI，已排除 | 已检查 | 只核确版可选编译和构建差额 |
| SRC-VERL | A p1 末页，本窗无正式对象；PyPI 本窗无 | 已检查 | 限可见正式发行与包 |
| SRC-VLLM | A p1–p2（末页），本窗仅 v0.3.3；实核 03-02 GitHub+PyPI 与 v0.3.2，保留原候选 | 已检查 | 不把发布摘要其余功能逐项展开 |
| SRC-SGLANG | A p1 末页，本窗无正式对象；PyPI 本窗无 | 已检查 | 限正式发行与包，不推未发布提交 |
| SRC-TRITON-LANGUAGE | A p1 末页，无 2024 正式 Release 对象；本窗无 PyPI | 受阻 | 旧 tag 独立待证，不能用目标 commit 日期冒充发布 |
| SRC-FLASHINFER | B 官源夹界 v0.0.2（02-16）、v0.0.3（03-08），本窗无发布对象 | 已检查 | 限官方 Release，不查未发布提交 |
| SRC-NCCL | B 的 Release/旧说明档与 PyPI 边界沿用 | 受阻 | 原 API 具名确定为 404；不以手册日期替代，不绕过 |
| SRC-HF-TRANSFORMERS | B 窗内 v4.38.2；同家族 PyPI，固定版与 #29285 | 已检查 | 只取数值修正，不重报 W08 初版 |
| SRC-KSERVE | B 的稳定 v0.12.0 + PyPI；与 W04 RC1 的固定代码做差分 | 已检查 | 不重报 RC 图路由、HF 容器或 PVC 行为 |
| SRC-RAY | B Ray 2.9.3（02-23）到 2.10.0（03-22）夹窗；PyPI 复用 | 已检查 | 正式发行与包范围 |
| SRC-MCP | B 协议及 Python/TS SDK 公开对象均晚于本窗 | 不适用 | 早期工具 API 不是 MCP |
| SRC-OPENREVIEW | 5 个日级定点受阻，1 个日级明确未触发；保论坛身份与原件停点 | 受阻 | 缺可定日修订史；含明确暂停的身份不重开 |
| SRC-USENIX | 02-28 Daily 核 MegaScale 同族；03-01 Daily 核 FAST ’24 技术目录/公开时钟 | 已检查 | 不以会议现场日重发论文，不扩扫 proceedings |
| SRC-LLAMA-CPP | 4 个实际触发日复用版本/合并时刻与独立原件 | 已检查 | 主线范围，晚于 03-02 的北京时间事件不搬入 |
| SRC-TENSORRT-LLM | 03-02 Daily 给出邻日公告；本周 02-29 实际触发，只查 v0.8.0 的固定文档 | 已检查 | v0.9 的组合能力不回填 |

## 3. 候选与判断

主协调独立候选阶段核验 7/7 通过，Books 处置获确认，两处实际写入已另做独立 POST。[逐项边界](_sources/EVIDENCE.md#独立候选阶段复核)；不代来源及整周终验。评分限本窗可证差额，不按版本大小、厂商或分类加分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mistral Small/Large 工具调用与 JSON mode](https://docs.mistral.ai/resources/release-note/2024-02-26-function-calling-and-json-mode) | 2024-02-26 | 托管端点公开区分结构化工具参数和 JSON 响应选项；2+2+2=6 | 标准完成 | 已有覆盖 · `AGENT-TOOL-CALLING` · [Ch78](../../../../books/part-07-agent/78-tool-calling.md#L32) |
| [KServe v0.12.0](https://github.com/kserve/kserve/releases/tag/v0.12.0) | 2024-02-26 | RawDeployment 可把 Kubernetes Ingress 创建/更新从本控制器路径移出，而 URL/Address 条件仍独立写；[W04 RC1](../2024-W04/README.md#4-证据与知识整合) 同族重要修订，不重复评分 | 深入完成 | 已有覆盖 · `PLATFORM-KSERVE` · [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#L122) |
| [Megatron Core 0.5.0 分发包](https://pypi.org/project/megatron-core/0.5.0/#files) | 2024-02-26 | 确版 wheel 以 gather、本地筛选和 reduce-scatter 完成 dropless Top-K 派发/合并，反证 EP 必需 All-to-All；3+2+2=7 | 深入完成 | 整合 · `MODEL-MOE` · [Ch21](../../../../books/part-02-model/21-moe.md#L171)（独立写后通过） |
| [METR Portable Evaluation Tasks](https://metr.org/blog/2024-02-29-metr-task-standard/) | 2024-02-29 | 公开任务定义、环境与评分规则的可移植边界，runner 仍定义和验证本地执行；2+2+2=6 | 标准完成 | 已有覆盖 · `PLATFORM-EVALUATION-SYSTEM` · [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L101) |
| [TensorRT-LLM v0.8.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.8.0) | 2024-02-29 | Context 可分片与 Decode 同批，非最后一片对齐 KV block 且要开启 FMHA paged KV；2+2+2=6 | 标准完成 | 仅报告 · 确版执行约束，通用预算与页规划已在 [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#L168) |
| [Transformers v4.38.2](https://github.com/huggingface/transformers/releases/tag/v4.38.2) | 2024-03-01 | Llama/Gemma rotary 相位与三角函数在禁用 autocast 的 FP32 区域内执行，再转回输入 dtype；3+1+2=6 | 深入完成 | 整合 · `MODEL-POSITION-ENCODING` · [Ch13](../../../../books/part-02-model/13-position-encoding.md#L382)（独立写后通过） |
| [vLLM v0.3.3](https://github.com/vllm-project/vllm/releases/tag/v0.3.3) | 2024-03-02 | OpenAI-compatible chat/completion 接上请求粒度的实验性 logits processor，并拒绝多类 guide 混用；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-SGLANG` 结构化 runtime 机制 · [Ch51](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |

## 4. 证据与知识整合

### [Mistral Small/Large 工具调用与 JSON mode](https://docs.mistral.ai/resources/release-note/2024-02-26-function-calling-and-json-mode)

02-26 [端点说明](https://docs.mistral.ai/resources/release-note/2024-02-26-mistral-large-and-mistral-small-api-endpoints)与功能说明证明支持范围和端点身份：当时是 Small 和 Large，滚动 alias 与版本身份分离。生成 JSON 和生成一份结构化工具提案是两个接口，都不代 schema 通过、授权或 effect commit；不推服务采用的解码策略。Ch78 已把模型提案、可信执行器的验证及实际状态变更拆开，不为具体供应商再复制该机制。[证据边界](_sources/EVIDENCE.md#mistral)。

### [KServe v0.12.0](https://github.com/kserve/kserve/releases/tag/v0.12.0)

固定版 [RawIngressReconciler](https://github.com/kserve/kserve/blob/v0.12.0/pkg/controller/v1beta1/inferenceservice/reconcilers/ingress/kube_ingress_reconciler.go#L267-L319) 将非内部服务的 Ingress 创建/更新分支加上 `!DisableIngressCreation`；状态 URL、Address 和 `IngressReady` 赋值在该分支外。默认仍为 false。[#3436](https://github.com/kserve/kserve/pull/3436) 的评审明确指出把开关打开不会自动清除旧 Ingress；它不是原有资源交接或外部路由验收。RC1 已含 HF server 和 PVC 相关配置，图路径是 W04 同族。Ch61 的 applied 配置、observed route 和实际 eligibility 已分账，这项是具体反例，不重写主机制。[旧/新精确锚](_sources/EVIDENCE.md#kserve)。

### [Megatron Core 0.5.0 分发包](https://pypi.org/project/megatron-core/0.5.0/#files)

0.4.0 与 0.5.0 CPython 3.10 Linux x86-64 wheel 的 SHA-256 均与 PyPI 相符。后者在 sequence parallel 或 EP>1 的分支 gather hidden states 和 expert indices，k>1 另 gather 权重，再按本地 expert 筛选和排序。返回时按原 token 索引加权累加，再 reduce-scatter；这会支付组范围状态、排序和返回缓冲成本。这个分支必须把任务交给拥有专家的 rank，但不要求 All-to-All。主协调独立重取 wheel 后实际检查该分支，授窄位纠正 Ch21 对 collective 的绝对化表述；[正文](../../../../books/part-02-model/21-moe.md#L184) 与[末注](../../../../books/part-02-model/21-moe.md#L1385) 已保存，原按目标派发图与 combine 不变量保留。未安装、运行或推吞吐，不用三月正式稿倒证。

### [METR Portable Evaluation Tasks](https://metr.org/blog/2024-02-29-metr-task-standard/)

采用当期官方说明的一般接口：任务定义和可选判分可由任务包提供，不必绑定某个 runner；迁移时仍须单验环境、输入输出、执行适配和判分一致性，不能由可运行推出分数可比。Ch66 已用 EvalSpec 与 subject identity 分开任务、环境、评分、协议适配层和运行配置；平台权限实现不是这次证据。只取非操作性评价范围，不读或采用高风险任务；未核现行函数签名为 2024 接口。

### [TensorRT-LLM v0.8.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.8.0)

当期 [gpt_attention.md](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.8.0/docs/source/gpt_attention.md#chunked-context) §Chunked Context 把原先整段处理的 context 分片，允许同 generation token 一起形成 batch，同时明确 paged KV 的 FMHA 前置条件和非末片整页对齐。版本说明只支撑接口，不证明普遍吞吐或时延，亦不证明同一版与 KV reuse 或 C++ Medusa 组合成立。调度 owner Ch56 已讲真实物理页和可售 token budget 的联合验收，保本版组合限制于报告。[触发与时钟](_sources/EVIDENCE.md#tensorrt-llm)。

### [Transformers v4.38.2](https://github.com/huggingface/transformers/releases/tag/v4.38.2)

[#29285](https://github.com/huggingface/transformers/pull/29285/files) 的被删除实现已经把输入写成 float；固定 Llama/Gemma 新实现才为频率矩阵乘法、拼接相位和 sin/cos 禁用 autocast，最后按 `x.dtype` 返回。这区分位置精度丢失点和后续 Q/K 舍入，不能由局部修正批准全 BF16 长窗正确、吞吐或模型质量。Ch13 的共同平移检验及后舍入原文保留；主协调独立核验了落盘的[相位执行边界](../../../../books/part-02-model/13-position-encoding.md#L382)及直接两侧，写后通过。

### [vLLM v0.3.3](https://github.com/vllm-project/vllm/releases/tag/v0.3.3)

v0.3.3 的 [请求定义](https://github.com/vllm-project/vllm/blob/v0.3.3/vllm/entrypoints/openai/protocol.py#L89-L148) 与 [chat](https://github.com/vllm-project/vllm/blob/v0.3.3/vllm/entrypoints/openai/serving_chat.py#L61-L75)、[completion](https://github.com/vllm-project/vllm/blob/v0.3.3/vllm/entrypoints/openai/serving_completion.py#L284-L298) 两个消费点相对 v0.3.2 新出现：验收 JSON/regex/choice 互斥，构建后挂到本请求的 sampling params。这确证实验性服务器接口，不授完整 JSON Schema 覆盖、零开销、工具执行安全或 Mistral 采用相同后端。Ch51 的运行时约束状态与逐步筛 token 是既有机制，Ch50 不另补一份历史 API 目录。

### 跨日复用

- [03-01 Daily 的 Constrained Decoding](../../03/01/README.md#4-证据与知识整合)用前缀和固定后缀共同限制可补全语言；[03-02 Daily 的 FoFo](../../03/02/README.md#4-证据与知识整合)把复杂格式条件是否全满足独立评价。它们分别说明可生成语言和评价口径；Mistral 的公开接口与 vLLM 的确版采样实现也不互证，更不代应用条件与授权。
- [02-28 Daily 的 MegaScale](../../02/28/README.md#4-证据与知识整合)把大系统 MFU 与长期恢复分证；Megatron wheel 和 TRT 确版文档给出的本地实现/接口并不授同样的跨层性能证据。[02-29 Daily 的 BitNet b1.58](../../02/29/README.md#4-证据与知识整合)已有 Ch49 的训练约束与执行表示写后记录，不由相邻推理 release 重复评分或改写。

## 5. 缺口与下一步

**本窗终态保留项：** 每日机构缺口恢复按相应日报 §5 的日期、入口和条件；不把可见切片当完整目录。混元和明确暂停的 OpenReview 身份须等用户解禁；其余具名 OpenReview 只接受同期修订公开字段和对应正文。尤其 [Re-Align](../../03/03/README.md#5-缺口与下一步) 需要 03-02 日期可绑定的版本历史/作者稿与其样本和汇总方法，不能用后来 arXiv 数字填补。02-29 的 MiniLLM 已有 arXiv Replacement 身份，论坛缺件仅影响跨源版次。周级机构只定点补 §2 中具体缺少的可定日官方项，不以现代站首页或成员历史消除缺口。 对应同期原件、确版日期或授权齐备时才定点重开；不用于正面证据、Books 或无遗漏断言。

**工程日期层：** [A 的正式 Release 对象清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)已恢复。W09 只有 DeepSpeed v0.13.4（02-27，已排除）和 vLLM v0.3.3（03-02，已入选），SGLang 无当窗正式对象，原候选和日期不变。此结论不覆盖裸 tag：Triton 只在具名旧 tag 获得可验同期官方发布时钟时定点重开，不用目标 commit 日期。[NCCL 旧档](../_sources/RELEASES_B.md#nccl-旧档与受阻)原 API 恢复后八个具名对象均返回 404，不是旧版未发行，只接受原 Release 日期+对象或同期 NVIDIA 一手公告，不拿旧说明文档代发布，不绕过限制。

**窗外：** Megatron GitHub 正式对象归 03-23，不倒填。[W12 比对](_sources/EVIDENCE.md#ch21-写前协调)显示本周采用的 router、MoE layer、dispatcher、collective mapping 四文件与 02-26 wheel 逐字节相同，机制不重报；不把四文件相同扩为整个版本无差分。Mistral 03-28 JSON mode 扩围和 FlashInfer 03-08 v0.0.3 不在本表；03-03 的 llama.cpp 两条合并沿日报原归属。

## 6. 复核

复核者：主协调者（非本周作者、非本周 Books 写入者）

结论：通过

02-26～03-03 七份 Daily 已按原窗口、触发与结论核对；A 两正式对象、B 与包分发日期、Megatron 的 02-26／03-23 两时钟与相同四文件的界限均已对读。七候选及排除已核，重查了本窗未另收的 DeepSpeed 编译差额、Re-Align 同版日期缺件和同族跨周材料。Ch13 FP32 局部相位路径与 Ch21 gather/reduce-scatter 实际落盘独立 POST 均通过；另核 Ch21 历史链接兼容锚。没有用正式发布推断整个模型路径相同。
