# Weekly Research — 2026-W06

**规范：** V3
**窗口：** 2026-02-01 ～ 2026-02-07
**窗口说明：** 2026-11-22 增量恢复；旧档 02-02～02-08 的候选日期、证据、分数和处置冻结。当前差额按七个北京时间自然日判断，不把新结论倒填旧稿。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:28:19+08:00

## 1. 结论

最重要的周级差额是三类执行约束：混合注意力的可复用前缀不能沿用所有组都向下封闭的假设；流式语音的模型等待预算不能当作服务端到端时延；低层 kernel／通信版本必须分别验证状态布局、临时显存和 liveness，而不是从发版号推性能。另一条模型线索是把现有词元模型迁到 byte 接口时，已知输入可看下一 byte，AR 生成不能，边界蒸馏的训练和部署合同需显式分开。

41 个旧评分行及原证据见[原始 Git blob](./_sources/LEGACY_ARCHIVE.md)，不重新评分，不把旧发现缺口或旧结论当作本轮验收。复用[七份验收后的 Daily](./_sources/DAILY_REUSE.md)，168 是未去重的原表行数，不是当前新增。周级差额为 10 个家族：5 项深入、5 项标准，1 项 Books 整合、4 项具体已有覆盖、5 项仅报告。安全/范围限制、原系统卡缺口及有争议的原论点不用于正面采用。未运行部署、训练、复现或 benchmark。

## 2. 来源覆盖

每日源只复用上述日记的实际范围、已验证事件和限制；需要重开的具名日期线索见[本轮原值](./_sources/SUPPLEMENT_20261122.md#已知-daily-日期缺口)。每周源保留实际入口和[日期邻接、停止点](./_sources/SUPPLEMENT_20261122.md#周频入口与停止点)。腾讯混元、Physical Intelligence 与 Reflection Newsroom 全程未访问、重试、绕行或委派；Reflection Blog 是独立注册入口。没有证据触发本周会议批次或协议按需大扫，旧材料中后来正式发表的事件不当本周触发。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份原官方研究/RSS切片；复用 02-02、02-05/06 原事件，原晚发编辑单列 | 受阻 | 02-05 补查 RSS 403；原阳性不授未知日级目录完整性 |
| SRC-ANTHROPIC | 七份原研究记录；02-06 Opus 发布精确字段与局部接口、02-07 fast mode/产品更正 | 受阻 | 首发系统卡必要条款时间版本未立；Hot Mess 网页仅月级，原 v1 日期联合证据冲突 |
| SRC-GOOGLE-AI | 七份 Research/DeepMind 原有限列表、具名公开页及日级补检 | 受阻 | 部分历史 Blog/Pubs 无可核日级片段，不扩全年目录 |
| SRC-META-AI | 七份原动目录、具名及官方域有界补检 | 受阻 | 动态空／非时间排序不足以恢复历史片段 |
| SRC-QWEN | 原静态入口、定点作者发布；具名 Coder/Next 只按原报告身份 | 受阻 | 02-01～03 新站日级动态历史目录缺段 |
| SRC-DEEPSEEK | 七份原 Research/News 与目标邻域 | 受阻 | 02-06 当前站不能恢复本窗完整日级目录 |
| SRC-MOONSHOT | 七份 Blog/官方具名报告；CLI 普通修复和原模型家族不重复计 | 受阻 | Platform 历史未至目标时段；K2.5 刊页 `Today` 不证明另一首公开或修订 |
| SRC-TENCENT-HUNYUAN | 只引用已验 Daily 的本地旧证据，遵循全源 Stop | 受阻 | 本轮无新访问或增量覆盖判断 |
| SRC-ZAI | Research 02-02 GLM-OCR 与 02-03 API 按两事件复用；已核初版核心/产品事件筛选 | 已检查 | 仅有界原设施；不由 March 技术报告倒推首版 |
| SRC-BYTEDANCE-SEED | 原目录与 type1/type2 有界首段；SPARKLING、VTok 已验机制和日期各自复用 | 受阻 | 02-01/07 原 Blog/type2 未恢复段不可由论文补齐 |
| SRC-BAIDU-ERNIE | 复用七份技术 Blog/有限精确发布和 ERNIE 机制家族 | 已检查 | 按原实际切片，不重抓或外推机构全量 |
| SRC-XIAOMI-MIMO | Paper 01-08→02-03 HySparse→03 月；具名 HySparse 已验版本 | 受阻 | 其余 Blog 卡片未有可核历史日期 |
| SRC-MINIMAX | 原英中 Blog 01-27/28→02-12 邻接与 Agent Tech 有限入口 | 受阻 | 原导航/单项响应不恢复 02-01/02/07 Agent Tech 历史段 |
| SRC-ARXIV | 复用四主题原题摘、截止和日期保留；只定点复算首次公告证据、精确版本及具名早晚边界 | 受阻 | 非完整历史日公告，未因窗口变宽将各类元数据暂项改为已核；详 §5 |
| SRC-MISTRAL | [官方 News](https://mistral.ai/news/) 本窗卡片 Voxtral 02-04，核精确发布、前周同机制和后发正文 | 已检查 | 新公开可用性和受限对照不等内部结构首发或部署保证 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 精选页与第 2 页；Latest 第 5 页 02-10→02-04 正式发表消息→01-28/27 | 受阻 | Latest 实际跨周；Papers 仍缺独立历史日级切片，月级新闻不能代替 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03→2025-11-25；官方 Blog 02-24→01-15 日期段 | 已检查 | 仅当前可读目录的原研究切片 |
| SRC-PHYSICAL-INTELLIGENCE | 继承停点，本轮未触达 URL、替代路径或代理 | 受阻 | 需恢复常规公开入口或收到授权原件 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 03-03→01-21；News 02-18→2025-10-28 | 已检查 | 资金与公开模型机制分开 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 显示 2026-07→2025-07→2024-09 | 已检查 | 无本窗公开目录项；不可由愿景推机制 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 2026-10-05→2025-08-09，未访问 Newsroom | 受阻 | 新闻页平台停点保留，Blog 不代替 Newsroom |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 确认 03-10 正式公开启动 | 不适用 | 组织源在本窗未启动，不推断团队个人发表 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 05-11→2025-10-27；保研究与产品分组 | 已检查 | 仅可读官方目录 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 02-10→01-01 | 已检查 | 01-01 RLM 旧事件不新计 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 02-16→01-23；停止 01-20/19 相邻记录 | 已检查 | 不将仓库活动当研究首发 |
| SRC-RECURSIVE | [Recent Stories/Updates](https://recursive.com/updates) 机构技术文章最早 06-11，05-13/14 为第三方出潜报道 | 已检查 | 只核已公开栏目，不假定未公开研发为空 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 02-28→01-28；Publications 精选有限 | 已检查 | 日界来自可读 Updates，不将论文入口排名当日期 |
| SRC-SAND-AI | MagiAttention Release 第1页 v1.1.0 02-28→v1.0.5 2025-11-19；MAGI-1 的本地正式 Release 空页 | 已检查 | 仅已列正式发布，不由空 release 推仓库未开发 |
| SRC-EVERMIND | 研究入口 Jan05→Mar18 可读公布片段；EverOS Release 第3页至 Jun06 v1.0.0 | 已检查 | 分开作者研究与正式 release，未扫其他开发记录 |
| SRC-METR | Research 02-24→01-29；Notes 02-10→01-29；Updates 02-17→01-29 | 已检查 | 三栏目各自日界，不将观测同机构评测全文混用 |
| SRC-PYTORCH | Release 第1页共 10 项；v2.11.0 03-24→v2.10.0 01-22（BJT） | 已检查 | 仅正式 Release，非 PR/夜构全量 |
| SRC-MEGATRON-LM | 第2页跨 v0.16.0→Core v0.15.3→v0.15.2；精确发布及后到厂商升级说明 | 已检查 | 02-07 只按已修补版本事实，不推出训练机制或还原攻击 |
| SRC-DEEPSPEED | Release 第2页 10 项；v0.18.6 02-13→v0.18.5 01-31（BJT） | 已检查 | 无正式窗内版本；两边不重审 |
| SRC-VERL | Release 第1页 10 项；v0.7.1 03-16→v0.7.0 01-05 | 已检查 | 不由合并或 tag 当正式发版 |
| SRC-VLLM | Release 第3页 10 项；v0.16.0 02-26→v0.15.1 02-05→v0.15.0 01-29；对应具名修复及旧 P/D Roadmap 去重 | 已检查 | EAGLE 多组修复非本版一般保证；当前 RFC 不回填原 issue 内容 |
| SRC-SGLANG | Release 第2/3页跨 v0.5.9 02-24→v0.5.8 01-24→gateway 01-09 | 已检查 | 只涵盖可见稳定引擎/gateway发布，不扩 PR |
| SRC-TRITON-LANGUAGE | 第1页 8 项，v3.7.0 05-08→v3.6.0 01-22（BJT） | 已检查 | 正式 kernel 编译语言，非推理服务器 |
| SRC-FLASHINFER | [公开制品相邻版本](https://pypi.org/project/flashinfer-python/#history) 02-19→02-06→01-23（显示页原日期）；v0.6.3 release 与 GDN #2415 已核 | 受阻 | 有界稳定版已处理；早期 nightlies 历史未到，cuDNN #2414 原PR未恢复，不推广其回归范围 |
| SRC-NCCL | Release 第2页八项，v2.29.7-1 02-28→v2.29.3-1 02-03→v2.29.2-1 2025-12-24；原发布说明核兼容与 hang 修复 | 已检查 | 只适用指定 ARM 编译配置，不推出通用 liveness 或带宽 |
| SRC-HF-TRANSFORMERS | 第5页 10 项，v5.2.0 02-17→v5.1.0 02-05→v5.0.0 01-26；精确维护说明 | 已检查 | 新模型适配与 TP/运行回归分开，不授全支持矩阵 |
| SRC-KSERVE | Release 第2页 10 项；v0.17.0-rc0 03-07→v0.16.0 2025-11-03（BJT） | 已检查 | 只按 release，不以资产上传补发版 |
| SRC-RAY | Release 第2页 10 项；2.54.0 02-19→2.53.0 2025-12-20（BJT） | 已检查 | 不从普通分支提交推正式版本 |
| SRC-MCP | 规范 Release 第1页九项，2026-07-28-RC→2025-11-25 | 已检查 | 无正式窗内协议版本；不扩 SDK 或普通草案 |
| 表外：[NVIDIA TensorRT](https://github.com/NVIDIA/TensorRT/releases/tag/v10.15) | 仅核旧档的 v10.15 正式版；GitHub 02-03 22:22 UTC，在周窗；非 TensorRT-LLM 触发 | 已检查 | 旧日期保持；独立文档失效限制按旧档，不以 parser 支持推性能 |

## 3. 候选与判断

仅本轮新增材料和必要事件差额。旧 NixlConnector RFC、DFlash、Multi-Task GRPO、HySparse、SPARKLING、Opus 公开接口与 VTok 等按原记录或已验 Daily 复用，不重复评分。不把最近版本页面更新、论文提交日期、后来的会议录用或早期 PR 日期当正式 release。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Distilling Token-Trained Models into Byte-Level Models v1](https://arxiv.org/html/2602.01007v1) | 2026-02-03 | 不一致的 teacher token/student byte 分段先做表征对齐；prefill 可后看，decode 必须用可因果提交的边界。2 + 2 + 3 = 7 | 深入完成 | 整合 — `MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#dynamic-byte-patch-把分词边界变成-runtime-state)，单段及来源注，独立写后已回读 |
| [CoSA v1](https://arxiv.org/html/2602.05148v1) | 2026-02-06 | 用双冻结随机投影与小可训 dense core，分开可训练数、适配支集、产物重建和实际执行费。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)，固定输入／两侧 basis 与小核、seed 保存和驻留已分责 |
| [Parity, Sensitivity, and Transformers v1](https://arxiv.org/html/2602.05896v1) | 2026-02-06 | 全局可见不等组合能力；对限定的一层一头模型用平均 bit-flip 敏感性分离 parity，再给多层存在性构造。2 + 1 + 3 = 6 | 标准完成 | 已有覆盖 — `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#全局可见不等于单层能够表达全局函数)，不扩写到现代模型全类 |
| [GPU-to-Grid v1](https://arxiv.org/html/2602.05116v1) | 2026-02-06 | 一部分负载可用最大 batch 调节功率和延迟；设施需求下调 batch 时吞吐／排队反过来限制反馈可行集。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部拟合加仿真，不改变 `PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) 的独立设施验收与本地回退 |
| [Voxtral Realtime 正式发布](https://mistral.ai/news/voxtral-transcribe-2/) | 2026-02-04 | 从 01-31 已公开运行机制进入作者可交付版本；可调等待必须与 WER 共同验收，不能将离线精度和流式配置混算。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#流式输入把-cache-变成可续租的-session-state)，流式保状态及不可由增量 IO 推任意端到端延迟；本次仅附 release 边界 |
| [vLLM v0.15.1](https://github.com/vllm-project/vllm/releases/tag/v0.15.1) | 2026-02-05 | 修复指定混合注意力模型前缀缓存退化，保留无向下封闭、EAGLE 多组非普遍修复的反侧。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，原有合同已有 strict-prefix、typed state 与恢复检查；版本事实仅报告 |
| [FlashInfer v0.6.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.3) | 2026-02-06 | Hopper GDN prefill 移除重复临时 workspace 分配；kernel 性能与调用端分配路径分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告：具名分配路径优化，不授跨硬件吞吐或 cuDNN 回归范围 |
| [NCCL v2.29.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.3-1) | 2026-02-03 | 旧 ARM 编译路径的弱 CAS 失败可能挂住 collective；发行修复缩小特定 liveness 风险。2 + 2 + 1 = 5 | 深入完成 | 仅报告：原工具链条件明确，不以补丁证明普遍 deadlock-free |
| [Megatron Core v0.15.3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.3) | 2026-02-07 | 维护线新增厂商安全修补，升级阈值需绑定直接维护者产物，不由包名或主支判断。1 + 2 + 1 = 4 | 深入完成 | 仅报告：具名修补版本的防御部署边界；不描述漏洞触发、验证攻击或训练变更 |
| [Transformers v5.1.0](https://github.com/huggingface/transformers/releases/tag/v5.1.0) | 2026-02-05 | MoE 张量并行不能沿用只保设备本地专家的 EP 过滤；版本含分布式训练测试/布局修复。2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本化 TP 兼容事实，不改训练或 TP 数值等价合同 |

## 4. 证据与知识整合

### [Distilling Token-Trained Models into Byte-Level Models v1](https://arxiv.org/html/2602.01007v1)

§4.1–4.2 Eq.2–4：用教师词元边界对齐 byte encoder 的段尾表征，接同边界下的 teacher-forced KL 与边界学习；到下一阶段才换成 byte 生成。完整输入可用时，段尾比较可看下一字节，但上采样只在段尾交付新 patch hidden，较早位置仍取前段。AR 生成没有真实未来字节，联合预测 byte 和 boundary 继承 Bolmo，辅助头预测未来字节则只产生 proxy。§6.1 同 20B 训练 bytes 的分阶段／直接蒸馏对照按数据量而非 FLOPs；§6.2 proxy 在受测数学推理反退。不同 teacher／模型的 Table 1 不授普遍能力保留、节省成本或生产时延。`MODEL-TOKENIZER` 的 [Ch11 实际段落](../../../../books/part-02-model/11-tokenizer.md#dynamic-byte-patch-把分词边界变成-runtime-state) 增加因果交接，不重讲 H-Net 或声称本文首创 JBP。非写作者 `w06_recover` 已读盘上新增正文、来源注及两侧 H-Net→迁移→ATDC，核 Ch18 Bolmo 交接和该书稿局部 diff；未核运行实现或复现。

### [CoSA v1](https://arxiv.org/html/2602.05148v1)

§4.1–4.2 将增量限制成 `L Y R`：两边冻结 Gaussian projection，只训练从零开始的 `a×b` dense core，而不是只学对角缩放；可在受限支集内混合，不等于原坐标任意 rank，秩仍至多 `min(a,b)`。§5.1–5.3/Tables 2–4 有 RoBERTa GLUE、其他模型 math/code 和三次运行的受限对照；例如 base-RoBERTa，CoSA 的 1.18M/83.23 对 VeRA 0.75M/83.50，不授最少参数或全面优势。优化器、冻结基驻留、重建和物化费用分开，RIP 不证明每个任务可适配。Ch30 的两侧冻结与可训中核、seed 与物化账本已承载本次命题，不将随机分支局部结果改成普遍优势。

### [Parity, Sensitivity, and Transformers v1](https://arxiv.org/html/2602.05896v1)

§2–4 Theorems 1/2：固定一层一头、指定位置读出与 Boolean 阈值的模型，平均单位 bit-flip 敏感性至多 `O(√n)`，parity 为 `n`。作者另给四层 softmax 存在性构造（全/因果、按索引呈多项式规模的位置值、无 LayerNorm）。不能由存在性推可训练，不能把下界推广至多个 heads、任意位置编码/精度或 serving。Ch14 已具体分开全局可见、后处理和多层组合；新理论可作不同条件下的反侧，不推翻原论证或把 O 记号变成部署建议。

### [GPU-to-Grid v1](https://arxiv.org/html/2602.05116v1)

§II 原测量用 ML.ENERGY v3.0、vLLM 0.11.1、H100 80 GB SXM5/NVSwitch、Llama 3.1 与 Qwen3（BF16/FP8 按模型），拟合配置最大 batch 与功率、平均 ITL 和 token throughput；持续到达时实际 batch 才接近配置上限，吞吐和功率收益会饱和。§III–IV 的电网与副本动态是用原测量轨迹与拟合做仿真，不是生产闭环或实测设施；平均 ITL 不替代 p99、排队或 SLO，作者明确保留硬件在环验证。Ch63 已分开能源反馈、本地保守回退与设施计量；局部 batch 调节是受限例证，不推出操作参数或通用履约。

### [Voxtral Realtime 正式发布](https://mistral.ai/news/voxtral-transcribe-2/)

02-04 作者公布的 native streaming、可配置模型等待与 FLEURS WER 不能与线上统一硬件、段长、并发或 p99 互换。01-31 的 [vLLM 与 Mistral 工程文](https://vllm.ai/blog/2026-01-31-streaming-realtime) 已描述增量音频输入、等待对齐与持续的 decoder 上下文；02-04 是发行及作者评测，不是机制首公开。02-11 才提交的论文不能回填。Ch45 原有流式可恢复状态，与低模型等待不等生产端到端延迟的分责已覆盖；不以单一 WER 排名为新机制背书。

### [vLLM v0.15.1](https://github.com/vllm-project/vllm/releases/tag/v0.15.1)

Release Bug Fixes 对应 [#33524](https://github.com/vllm-project/vllm/pull/33524) Purpose/Test Plan：为一组 Full Attention 加一组 SWA 的 GPT-OSS-style layout 走特例，省去循环收敛路径；作者报告受限 prefix cache 单测通过，明确不含复杂多组 EAGLE。更晚命中不保证 SWA/Mamba 更早仍命中，不推任意混合态完全修复、命中等于可恢复或零重算。SM120 NVFP4 装载与 FP8 后端是各自兼容路径，无性能保证。Ch45 typed restore、strict-prefix 和 scheduler credit 已有该类局部有效态检查；旧 #33702 不计作本补丁的具体实现。

### [FlashInfer v0.6.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.3)

Release 与 [#2415](https://github.com/flashinfer-ai/flashinfer/pull/2415) Description/Test Checklist：Hopper GDN prefill 的 TMA 输出 workspace 改由 torch 创建并传到 kernel，避免 kernel 路径中的重复 GPU 分配／释放；没有删除 workspace 或改变递推，不能推驻留和 overlap 不变。Checklist 不足以证实任意模型、硬件、精度、输入、并发/SLO 下的端到端收益；#2414 cuDNN stride 仅有 release 级声明，未验证该修复的回归范围，不采用。

### [NCCL v2.29.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.3-1)

[官方 2.29.3 说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2303/release-notes/rel_2-29-3.html) Fixed Issues 明确早于 GCC 10 的 ARM 编译路径在 CAS 弱失败条件可能挂起；修复受影响的使用方式。Compatibility 列 CUDA 12.x/13.x，不等所有框架、网卡和拓扑回归。没有独立对照授一般 collective 性能或无死锁结论，保留 Ch36 通信合同；仅按发布事实验本地链路。

### [Megatron Core v0.15.3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.3)

精确稳定版 `309ffca` 只披露安全修补；后到的 [NVIDIA Security Updates](https://nvidia.custhelp.com/app/answers/detail/a_id/5769) 核实厂商修补版本阈值。2 月发行与 3 月公告公开分别记账；只保防御性版本处置，不更新训练并行机制，不披露攻击/复现，也不推出安全保证。

### [Transformers v5.1.0](https://github.com/huggingface/transformers/releases/tag/v5.1.0)

[具名 #42809](https://github.com/huggingface/transformers/pull/42809) 的原维护者讨论：TP 中专家权重分片跨 rank，不能用 EP 的本地完整专家假设选择 TP 参与者，否则分片累积漏项；版本含路径和分布式回归测试。PR 较早合并，当前只记稳定版交付；#43695 只核原 release 的 GPT-OSS TP 崩溃修复标签，不把根因等同 #42809。未运行其他模型、并行度、运行时和数值等价矩阵，不改一般 TP 知识合同。

## 5. 缺口与下一步

无尚可执行的本窗普通待办；Ch11 必要改动已落实并经非作者回读，不把写后复核替代整周验收。

受阻来源与证据为本窗终态保留项，按[补查原值和停止点](./_sources/SUPPLEMENT_20261122.md)隔离：原七份 Daily 有界动态历史目录、arXiv 原历史日公告/具名版本与联合约束冲突，Ai2 历史日级 Papers，Physical Intelligence、Hunyuan、Reflection Newsroom、FlashInfer 夜构与具名未读 PR，以及 Opus 首发系统卡条款。它们不支持本窗正面证据、Books、性能/安全保证或无遗漏断言。只有获得可核目标周官方日期原件，或恢复被暂停入口的正常访问授权后，才定点重开受影响源/事件；不复查全年、所有普通 PR 或其他日报。

窗外：nanobot v0.1.3.post5 正式版本明确 02-08 BJT，保持原日报；Parallel Track Transformers 的 arXiv 公告联合日期在 02-10，Apple 作者页仅月份，不能推定 W06 有较早原稿。Voxtral 论文 02-11 才提交，不回填此周。均不计本周新增证据或 Books。

## 6. 复核

复核者：`/root`（独立于报告研究作者）；Ch11 写后回读由非写入者 `/root/w06_recover` 执行。

结论：通过

读回七份原日报的日期和复用边界、本周 29 个周频来源和实际分组，核对 41 条旧评分原档身份及 10 个差额家族的精确版本、证据边界和 Books 判断。根据 DataCite 与 arXiv 公告时限确认 ByteDistill、CoSA、Parity、GPU-to-Grid 四条具名日界；Hot Mess 的现有冲突不用于准入。核 ByteDistill 的段尾可见性及同数据量非同算力、CoSA 的冻结支集与实证反侧、Parity 的单头假设及多层存在性、GPU-to-Grid 的测量与仿真分界；核发布声明、确切变更和对应硬件/版本条件，不把 5～6 分的工程优化默认扩到全面深审。复核纠正了 Ai2 Latest 误留缺口、Voxtral 机制与制品交付的混计及 FlashInfer workspace 的采用口径。分层核域外 AI for Science、早期资料同家族、窗后正式版本与缺日期作者页；没有无差别重读已验日报或附件。V3 校验与文件范围、空白检查另行通过，不作为语义结论的来源。
