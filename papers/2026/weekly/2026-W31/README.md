# Weekly Research — 2026-W31

**规范：** V3
**窗口：** 2026-07-26 ～ 2026-08-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:48:53+08:00

按运行周日 08-02 的 ISO 周号归档。复用 07-27～08-02 七份已验 Daily 对应的前一完整自然日；原日报小时窗、候选日期及有效证据不动。[旧 W31 原档指针](./_sources/RESEARCH.md#冻结旧档)保持原 07-27～08-02 口径和评分，只用于恢复身份、证据与早期判断，不继承旧完成声明。

## 1. 结论

MCP 稳定规范把“服务端明确表示还不能完成”与断流重发区分开。新版用显式中间结果、需要时提交的输入与新请求 ID 继续；旧协议结果缺少类型字段仍是普通完成结果。Ch83 已补上这条兼容规则；它不替 Agent workflow 承担授权、重试幂等或副作用确认。FlashInfer 和 TensorRT-LLM 的差额对应另两条边界：同批请求可有不同的实际 draft 长度，但仍要按每行位置验证掩码；执行器为对齐填入的占位请求可以消耗设备时间，却不属于用户请求的 acceptance 统计人口。后一条计量规则已补到 Ch48。

本次周级增量有 **5 个新评分候选家族、2 个既有家族的新事件**，7 项均有相应证据处置；Ch83、Ch48 两处增补都经过独立于写入者的实际读回。已验 Daily 与旧档保留项不加总为周候选数。World Labs 的策略排序依据限一个配对的 ALOHA 任务；METR 的调查流程是提案而非实测；漏洞修复只记录防御与发布范围。未运行 GPU、机器人、网络兼容矩阵或安全复现。外部缺片见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七个补充日窗](./_sources/RESEARCH.md#七个日窗) §2 的 Research/News/RSS 记录；任务交叉研究沿 07-28 N | 已检查 | 限实际日级入口，不声称覆盖未标记修订 |
| SRC-ANTHROPIC | 复用七日 Research 记录；07-29 Daily 已核 07-28 密码研究发布身份与范围 | 已检查 | 不复现能力演示、不把相关卡片当机构完整清单 |
| SRC-GOOGLE-AI | 复用七日 DeepMind 与 Google Research Blog/可读 Publications；07-31 的 ScienceOne 已分流 | 受阻 | 独立 Pubs 的历史逐日片按日报保留，博客不替代 |
| SRC-META-AI | 复用 FAIR/Meta Blog 和已恢复 Publications；07-29 Daily 的目标 Pubs 已补齐 | 受阻 | 北京 07-31、08-01 的 Research 历史片，独立于已见 Blog |
| SRC-QWEN | 复用已验 Research/Blog、具名模型和日期分流 | 已检查 | 评估可见目录，不把 rehost 或普通版本记录作技术发布 |
| SRC-DEEPSEEK | 复用七日官网 Research/API 记录及具名 V4-Flash-0731 事件 | 已检查 | 版本事实不证明全面兼容或吞吐 |
| SRC-MOONSHOT | 复用 Platform Blog/Kimi 技术原件；07-16 早公告、后续 K3 报告分账 | 已检查 | 不重评 K3，沿已验日期与访问停止 |
| SRC-TENCENT-HUNYUAN | 继承已有目录证据及全源停止；本次未请求、替代、委派或重试 | 受阻 | 仅可合法使用的当期官档或明确解除后恢复 |
| SRC-ZAI | 复用已验 Research 与具名发布说明 | 已检查 | 不以更新日代公开日 |
| SRC-BYTEDANCE-SEED | 复用官方目录、研究 Blog 和实际停止；保留 Seedance 2.5 处置 | 已检查 | 不扩大到科学应用或一般产品更新 |
| SRC-BAIDU-ERNIE | 复用技术 Blog 和具名发布证据 | 已检查 | 限日期化可见研究切片 |
| SRC-XIAOMI-MIMO | 复用 Paper/Blog 和具名版本证据 | 已检查 | 月级只作月级，不补造自然日 |
| SRC-MINIMAX | 复用中英 Blog 与现有 Agent/Code 入口 | 受阻 | 旧 Agent Tech Blog 正式日期片；迁站后目录不填旧缺口 |
| SRC-ARXIV | 七日已验主题窗、公告与版本记录；只定点核 HarnessBank v2 和旧档 ResKV/SLIM 日期差额 | 受阻 | 原日报具名公告/早稿限制仍隔离；不重抓分类 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 08-04→07-09 Studio→07-08 目标夹段 | 已检查 | 没有本窗具名机制事件，不推断未列内容 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 当前精选，核 [Latest](https://allenai.org/research?o=12) 07-28 OlmoEarth→07-13 Shippy→06-29 和 OlmoEarth 原文 | 受阻 | 日期化 Blog 片有效，缺独立 Papers 历史日片 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 与 [Blog](https://bfl.ai/blog) 08-04 Video→07-23 FLUX 3→06-18 | 已检查 | 07-23 同家族和后发系列不入当周 |
| SRC-PHYSICAL-INTELLIGENCE | 沿全源停止，没有请求、替代、委派或重试 | 受阻 | 需合法可用的本窗公开原件或停止明确解除 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28 R2S2R→07-21 SceniX→06-03 taxonomy，读 07-28 原文 | 已检查 | 07-21 只是先行公司事件，不倒填技术对照 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 07-26 NVIDIA 合作→2025-07-03 | 已检查 | 合作没有公开新的训练/安全机制 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 可见 10-05 Beam→2025-08-09；不触达 Newsroom | 受阻 | Blog 不替 Newsroom 的历史部分 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 日期化可见发布，读至 03-10 launch | 已检查 | 不推断未公开研究 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-31 Open Weights→07-10；[News](https://thinkingmachines.ai/news/) 07-30 Inkling-Small→07-15 Inkling；读具名主文和卡 | 已检查 | 政策框架不是对现实风险的实证；不将效率估算当部署数据 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 07-22 Agentic RL→07-12 Verifiers→06-22；[prime-rl Releases](https://github.com/PrimeIntellect-ai/prime-rl/releases) 北京 08-08 v0.8.0→07-14 v0.7.0，[verifiers](https://github.com/PrimeIntellect-ai/verifiers/releases) 具名 v0.2.1 北京 07-21 | 已检查 | 分开两仓发布及下游引用，不把版本 bump 视为 release |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 07-31 访谈→07-30 CTF→07-29 Dream-Cubed→07-24 Fugu；核 Dream-Cubed 技术页与早稿 | 已检查 | 同稿宣介不再次计分；安全项只作方向与证据边界判断 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 可见 06-11 研究卡→05-13/14 | 受阻 | 缺历史目录完整性；不重开已拒的精确 API |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 08-10 serving→07-21 V1→07-18 UI4A | 已检查 | 本窗目录切片无新卡；窗外旧正文缺口不转成本窗零证据 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 无正式发行卡；[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 09-15 v1.1.2→05-21 v1.1.1 | 已检查 | 只核发行及相关资料，不把组织全部 commits 变成队列 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 08-03→07-30 HarnessBank→07-29 harness 导读→07-14；[EverOS Releases p2](https://github.com/EverMind-AI/EverOS/releases?page=2) v1.2.2→1.2.1→1.2.0→1.1.4 | 已检查 | v1.2.1 提供正式发布及修复；Git tag 与 PyPI artifact 针对 1.1.4 不同 |
| SRC-METR | [Research](https://metr.org/research/) 07-21→05-19、[Blog](https://metr.org/blog/) 07-28→06-26、[Notes](https://metr.org/notes/) 07-24→07-08；采用 07-28 原问题与未变的访问/披露段 | 已检查 | 09-05 更新不回填；不打开或复现攻击附件 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) 09-03 v2.14.0→07-09 v2.13.0 | 已检查 | 不逐一评审中间普通提交 |
| SRC-MEGATRON-LM | [Releases p1/p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core v0.19.0→07-21 0.18.2→0.18.0 | 已检查 | 不触达既有 #4556 精确停止 |
| SRC-DEEPSPEED | [Releases p1](https://github.com/deepspeedai/DeepSpeed/releases) 0.19.4→07-23 0.19.3→0.19.2 | 已检查 | 已核上一周变化不重读、不移日期 |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) 08-14 v0.9.0→06-01 v0.8.0 | 已检查 | 不把下游依赖升级作上游正式变更 |
| SRC-VLLM | [Releases p1/p2](https://github.com/vllm-project/vllm/releases?page=2) 08-11 v0.27.0→07-27 v0.26.0→07-14 v0.25.1；定点核旧项 KV 条目 | 已检查 | 同发行已保有 Ch50 证据，不重复评分或泛推兼容 |
| SRC-SGLANG | [Releases p1](https://github.com/sgl-project/sglang/releases) 08-08 v0.5.17→07-25 v0.5.16→0.5.15.post1 | 已检查 | 旧项和后续模型支持均不移到本窗 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) 08-29 v3.8.0→06-18 v3.7.1 | 已检查 | 这里是编译语言，不由 TensorRT-LLM 的名字推断触发 |
| SRC-FLASHINFER | [v0.6.16](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.16)、[PyPI 包历史](https://pypi.org/pypi/flashinfer-python/json)，07-31 tag/包与小版本 RC 分开，核 XQA PR | 已检查 | 只认该版可核 SM/掩码范围，后续 v0.6.17 正式发行不回填；可选 diff 读取超时，未用于实现断言 |
| SRC-NCCL | [Releases p1](https://github.com/NVIDIA/nccl/releases) Core 08-11 2.31.2→06-05 2.30.7，nccl4py 08-12 0.4.1→06-12 0.3.1 | 已检查 | 不因下游合并 collective 宣称 NCCL 新版，不访问递归树 API |
| SRC-HF-TRANSFORMERS | [Releases p2](https://github.com/huggingface/transformers/releases?page=2) 08-10 v5.15.0→07-16 v5.14.1；限正式发行 | 已检查 | 不重新访问旧 #42894／#47174 受限请求；不以 commit 签名顶正式 release |
| SRC-KSERVE | [Releases p1](https://github.com/kserve/kserve/releases) 08-04 v0.20.0-rc1→07-17 rc0→07-15 0.18.1 | 已检查 | rc1 是 07-29 commit 签名与 08-04 北京发行两件事 |
| SRC-RAY | [Releases p1](https://github.com/ray-project/ray/releases) 08-11 ray-2.57.0→07-18 ray-2.56.1 | 已检查 | 已可夹住窗口，不扩到非相关普通 PR |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 05-29 RC→07-29 北京 GA；核 final Basic/MRTR 与 changelog | 已检查 | 已验 SDK beta、RC 不重评分；不访问旧精确 API |
| SRC-TENSORRT-LLM | 由 FI/TRT-LLM 后端差额触发；[Releases p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) 07-23 rc22→08-01 rc23→08-12 邻版，核具名指标纠错 | 已检查 | 只核 Core RC 及 PR 作者观察，单提交页 cache miss，不假称实现复现 |
| SRC-DEEPGEMM | FI v0.6.16 `deep_gemm_mega` 触发定点 [Releases](https://github.com/deepseek-ai/DeepGEMM/releases)；公开列表的 07-20 nv_dev 同步及既有稳定系列 | 已检查 | 下游交付不同于上游版本事件 |
| SRC-DEEPEP | FI `moe_ep` 组合依赖触发定点 [Releases](https://github.com/deepseek-ai/DeepEP/releases)；可见 v1.2.1 正式卡与已验上游 identity | 已检查 | 不以 FI 的 Mega 集成代替 DeepEP 发布 |
| SRC-LLAMA-CPP | 旧档 continuous-build 线索及 DeepSeek-V4 具名合入，复用 [08-03 Daily 已验精确分流](../../08/_sources/daily-20260803/SUPPLEMENT_20261121.md#p1--llamacpp-deepseek-v4-speculative-与-dspark-gguf) | 已检查 | 两个实质合入系 08-02（窗外），旧泛用构建不是本周机制候选 |

其余按需来源未触发。本窗未见需新增检查的正式会议、评测或具名版本差额；不把未触发记成扫描或零命中，日级具名证据和 MLSys、OpenReview、ICML 的既有停止保持。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [World Labs：Building Worlds That Train Robots](https://worldlabs.ai/blog/real-to-sim-to-real) | 2026-07-28 | 将仿真评价的任务从贴合绝对成功率收窄为保留真机策略选择、训练进度与失效边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单一披露配对任务，不扩张 Ch26 已有 real calibration/真机验收规则 |
| [METR：Independent AI propensity investigations](https://metr.org/blog/2026-07-28-investigating-ai-propensities-after-incidents/) | 2026-07-28 | 将事故观察、原因归因和公开可验证范围分别绑定证据访问级别与删节说明；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具体调查设计提案，不是根因识别能力或事故率估计 |
| [MCP 2026-07-28 stable](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28) | 2026-07-29 | 同家族重要修订（RC → GA 定稿）：核显式结果分流续接与普通结果，明确旧响应兼容；不重复评分 | 深入完成 | 整合：`AGENT-MCP`，[Ch83 稳定规范小节](../../../../books/part-07-agent/83-mcp.md#update-2026-07-29--从连接会话到显式请求契约) |
| [EverOS 1.2.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.2.1) | 2026-07-30 | 可用的派生读路由与底层记忆状态分离，并明确一个修复在并行发行支线的实际覆盖；2 + 2 + 2 = 6 | 深入完成 | 仅报告：该版本的 capability、迁移与安全工件边界，不替 Ch77/Ch72 作普遍实现保证 |
| [EverMind HarnessBank 作者发布](https://evermind.ai/blogs/self-evolving-agents-have-a-measurement-problem) | 2026-07-30 | 同一家族重要修订：v2 增加冻结 backbone 下的移植对照与失败类型反例，收窄“改过的 harness 可直接复用”；不重复评分 | 深入完成 | 仅报告：原 v1 机制不重审，v2 差额不普适化 |
| [FlashInfer v0.6.16](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.16) | 2026-07-31 | 异长 draft 用逐请求实际 Q 边界及逐行窗口蒙版，扩展特定 SM 的验证 kernel 适用范围；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 已绑定逻辑 prefix、position/mask、接受长度和 cache 提交 |
| [TensorRT-LLM v1.3.0rc23](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc23) | 2026-08-01 | 排除执行占位请求造成的 acceptance 偏差，分开算法效果与运行指标口径；3 + 1 + 2 = 6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING`，[Ch48 接受率的测量人口](../../../../books/part-05-inference-system/48-speculative-decoding.md)；RC 专项兼容留报告 |

## 4. 证据与知识整合

### [World Labs：Building Worlds That Train Robots](https://worldlabs.ai/blog/real-to-sim-to-real)

07-28 作者文章的 Real-to-Sim 段用匹配的开环交互对齐观测、物体响应和结果，而非只拟合视觉；随后 Evaluation 段把策略放到仿真和真机各自独立闭环。双臂 ALOHA 方块交接按每 checkpoint 2,000 个仿真试次和 100 个真机试次比较，各自按方块位置等分 ID/OOD；展示了跨检查点排序趋势、共同的近失败/失败行为和相似的成功空间区域。它支持“先用仿真筛值得去真机测的候选”的局部用法，不证明绝对成功率校准、未披露任务或新本体的排序必然保真。“零真机训练数据”只限所述 policy 训练，不包括采集用于重建、校准和实机评价的物理信号。模拟器及完整配对协议未开源；需要实机前仍保守验收，报告不以示范视频签安全。

### [METR：Independent AI propensity investigations](https://metr.org/blog/2026-07-28-investigating-ai-propensities-after-incidents/)

07-28 原问题保存在页面 Update log；仅按七月版问题、Access and resources 与 How the results should be shared 段审阅。短调查可依据受控转录、访谈确定实际发生过的范围；把行为归因至模型或训练，还须独立取得适当工件、评价预算及可比反事实。对外说明删节、可用访问、资源和任务范围，避免把可获准披露的结论当作全部已知事实。快速出具基本事实与全面归因取舍不同；此处是独立调查和披露提案，没有观察率、统计对照或经验证的因果识别。不纳 09-05 的具体事故重述或补充问题，也不处理攻击细节。

### [MCP 2026-07-28 stable](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28)

正式发行 §发布元数据为 `2026-07-28T16:47:49Z`，北京 07-29，区别 05-29 RC 与 [06-29 四 SDK beta](../2026-W27/README.md#4-证据与知识整合)。本次只补核 final [Basic](https://modelcontextprotocol.io/specification/2026-07-28/basic)、[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr) 的 Supported Requests、Core Types、Client/Server Requirements 及 [Changelog Major 7–9](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。三种受支持请求可返回 `input_required`；客户端可不续接。若续接是新 JSON-RPC ID，同一操作，按需附输入及原样携回已给 opaque state；单有 opaque state 也可构成中间结果，不能假定必有输入请求。早期协议响应缺 `resultType` 按 `complete`，不意味着新版可以省字段。这里核采正式规范，不称 MRTR 到 GA 当日才第一次出现，也不称任一 SDK/网关已迁移。Ch83 已实写；[非写入者实际读回](./_sources/RESEARCH.md#books-写后读回)只验规范与文字，不是运行测试。

### [EverOS 1.2.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.2.1)

发行 `2026-07-29T17:21:27Z`，北京 07-30。Added、Changed、Upgrade 对齐三层状态：只有 LLM 配置也可启动并保留文本/基础读写，LanceDB v2 允许缺 vector；依赖未配置的 read/write 能力有类型化的禁用声明和明确失败，不把基本健康等同向量检索可用；补配可将已写记录回填，付迁移、索引与监控成本。Security 段限定上传路径约束修复及分支回归；[1.1.4 官方发行注](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.4)明确 PyPI 工件含修复而同名 Git tag source 不含，1.2.0 又未带入该修复。防御上应核部署的是哪一份工件，不从“版本更高”推回补自动继承；只记录官方受影响边界，不做复现、不主张其他弱点已排除，未以独立运行证明迁移或修复。

### [EverMind HarnessBank 作者发布](https://evermind.ai/blogs/self-evolving-agents-have-a-measurement-problem)

作者 Blog 日期 07-30；对应 [2607.13683v2](https://arxiv.org/html/2607.13683v2) 的提交字段不是公告时刻。[07-17 已验 v1](../../07/17/README.md#4-证据与知识整合) 已核 diagnose/credit 分离、activation beacon、train paired gate 和 sealed test，不把标题变更或这些旧门槛再列为新增。v2 §4.1、§4.4–4.7/Table 2–3 新对照显示：基准分别冻结 backbone，失败类型相合的移植能在所测对照中近似保持收益，共享机制可能部分受益，反向调整也会退步；显著性 gate 的消融中，最终部署可不变但惰性变体仍能进入 archive 影响后继预算。保留 train/test、不同 backbone、每题三次尝试和筛查代价分账；这不是所有 harness 可移植规律，门槛也不保证因果归因或无选择偏差。

### [FlashInfer v0.6.16](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.16)

GitHub 发行为 `2026-07-31T07:55:09Z`（页面标 Pre-release），无后缀 PyPI 工件稍后上传；后出的 post 修复不属于原 tag。采 XQA Highlights 和 [#4137 作者 Summary/Tests/Reviewer Notes](https://github.com/flashinfer-ai/flashinfer/pull/4137)：`q_cu_seq_lens` 表达各请求实际验证长度，粗粒度跳块仍保守，窗口精确边沿按行计算。SWA 的位置语义以线性 draft chain 为条件，不授 tree draft；SM90 FP8 wrapper 拒绝 ragged，作者报 SM120/121 reference tests（到 64K），不外推 SM90/SM100 或任意 layout/dtype。对照是 kernel、batch=1、BF16 KV、head_dim 128、32 Q/2 KV heads，在 GB10/RTX PRO 6000 上的 1K/4K/32K context；比 FA2 时双方关 sink，比 Triton 时双方开 sink，有未加速切片。不能把它当 E2E、所有 draft 形态支持、接受率改变或分布精确证明。[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)已有异长矩形布局与逻辑状态/提交一致的原则，不写版本专属支持表。

### [TensorRT-LLM v1.3.0rc23](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc23)

发布 `2026-07-31T18:55:20Z`（北京 08-01）；只深审与判断有关的 [#16571](https://github.com/NVIDIA/TensorRT-LLM/pull/16571) 原作者说明及发行命中。原统计计入了用于 attention-DP 空闲 rank 或 CUDA Graph 对齐的 dummy generation 请求；这类执行形状所需占位被计作真实 draft 时可压低接受率/长度。fix 对统计入口过滤 `is_dummy`，不从调度、forward、sampling 或资源路径删掉占位。作者只报 GB200 上 GLM-5.2 MTP、1p1d、attention-DP、CUDA Graph（原文标 c128/SLO20）的单配置验收：数字修正而 SSE throughput 未见相应变化；精度与完整输入/输出工作集未披露。Ch48 只纳真实统计人口和执行成本分账，[实际写后读回](./_sources/RESEARCH.md#books-写后读回)通过；不采质量/吞吐收益，不关闭 RC 的其余已知问题。

在已验材料之间，KV tiering、语义 KV 和 residual KV 分别改变的是存放与归属、同内容可组合条件、有限预算下的近似精度，不是三个等价替代。复用 [vLLM 0.26.0](./_sources/RESEARCH.md#旧事件与具名纠错) 的 tier-owned events、workload identity 与 replica-aware region，以及 [07-31 Daily 的 SemPIC](../../07/31/README.md#4-证据与知识整合) 的位置兼容证据；不能把这些层的缓存命中、语义等价或压缩误差相互代证。

## 5. 缺口与下一步

以下是**本窗终态保留项**，不用于正面证据、Books、性能／安全保证或无遗漏判断；只按各项条件定点重开：

- [七日各 §5](./_sources/RESEARCH.md#七个日窗) 的历史 Google Pubs、07-31/08-01 Meta Research、迁站前 MiniMax Agent Tech Blog、arXiv 历史日公告和具名必要日期/反证，只在取得相应的目标日官方清单、确切正文或独立必要材料时定点重开，已验部分不重跑。[腾讯混元 Research](https://hunyuan.tencent.com/research) 的停止继承，不从其它网络入口替代恢复。
- [Ai2 Papers](https://allenai.org/papers) 的当期历史逐日目录与 [Recursive Recent Stories](https://www.recursive.com/) 的当期正式技术切片尚未恢复；官网 Latest/Blog 可见片不代完整名单。分别需可合法访问的当期目录或具名原文；Recursive 既有 API 停止仍有效。
- [Physical Intelligence](https://www.pi.website/) 全源与 [Reflection Newsroom](https://reflection.ai/news) 独立入口保持停止；不登录、不替代拉取、不重试或交给他人。只有可合法使用的同一窗官方材料到达或限制明确解除才重开；Reflection 独立 Blog 仅支持自身切片。

核验边界：[XQA #4137 Files](https://github.com/flashinfer-ai/flashinfer/pull/4137/files) 单次抓取超时、[TRT-LLM #16571 单 commit 页](https://github.com/NVIDIA/TensorRT-LLM/pull/16571/commits/223df8c629660862697d4ddd7c10dada3f2eebd5) cache miss。已见官方发布与作者正文足以支持本次限定判断；不声称独立逐行核验或复现。若后续需要该层主张，须取得相同固定原件后定点复核。

窗外：旧档的 ResKV、SLIM 的 07-31 提交字段不等公告，[当窗联合核验](./_sources/RESEARCH.md#旧事件与具名纠错)限定 arXiv 公告为北京 08-03；旧档及已验 Daily 的受保护日期都不移动，不重评分。llama.cpp 具名合入 08-02、KServe rc1 北京 08-04，均不作为本窗正式发布。其余暂停历史游标不启动。

## 6. 复核

复核者：`root`（非本周报告作者）；Ch83、Ch48 写后复核：`w31_recover`（非书稿写入者）。

结论：通过

核七份日报补窗、29 个周频及具名来源触发、五个新评分和两个同家族修订。逐项确认 R2S2R 配对任务不能代绝对校准、METR 不把调查方法当实测、EverOS 同名 tag／包的覆盖不同、HarnessBank 原 v1 不重评、FlashInfer 逐行位置与版型限制不授批间通用支持。Ch83 区分主动续接、断流和旧结果兼容，Ch48 区分占位成本和真实统计人口；均实际写入并经过非写入者原版及前后文读回。另抽查旧作者稿、ResKV／SLIM 公告联合界及 KServe 次窗版本，原日期和旧评分保留，不重扫已验日报或扩开受限入口。V3、实际链接与空白检查通过，§5 具名限制不构成覆盖保证。
