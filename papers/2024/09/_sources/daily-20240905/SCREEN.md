# 2024-09-04 官方原榜主题筛选

[原始 947 New + 153 Cross + 580 Replacement](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new)采用页面声明日期。重复身份按 arXiv ID/实际版本、具名官方发布或工件的同一机制及先后事件合并。当期首次与重要 Replacement 逐篇在日报 §3、§4 标实际榜位并采用精确 HTML。Nanhu 与 CVXQ 的 exact-v1 HTML 404，已读对应 PDF。LLaVAOLMoBitNet 的两版对照也采用精确 PDF。相邻窗只为具体首发/重复纠正。

## 关闭与交接

| 材料 | 读到的位置 | 判断 |
| --- | --- | --- |
| GLM-4-9B-Chat vLLM LoRA demo | [fafa33d](https://github.com/zai-org/GLM-4/commit/fafa33d3510d336d76baace69fa48779513cb9e2.patch)、[d4a3b7d](https://github.com/zai-org/GLM-4/commit/d4a3b7ddbaf4643460ce0a25dc2e846cf6d804f1.patch)、[af2fc45](https://github.com/zai-org/GLM-4/commit/af2fc4558547dedfd0d49e6cc94229189a517aeb.patch)和 author README | 北京 09-04 同日 demo/完善事件，既有 LoRARequest 接入，缺新调度、kernel 或加载责任，排除。 |
| Qwen2-VL vLLM 支持 [#8139](https://github.com/vllm-project/vllm/issues/8139) | 当日 issue 与维护者回复 | 讨论正式 Transformers 版本与待发支持，输入了现有模型，没有交付新的 pipeline。 |
| OpenAI、Google technical product date | [OpenAI RSS](https://openai.com/news/rss.xml)，[Gemini 1.5 schema](https://developers.googleblog.com/en/mastering-controlled-generation-with-gemini-15-schema-adherence/) | Ada 是 09-05 的应用案例，o1 09-12，schema 是 09-03 的已具名博客。 |
| Meta 09-04 Sustainability | [工程月归档](https://engineering.fb.com/2024/09/) | 09-04 链接为企业可持续性综合报告。SIMRL 制冷原文是 09-10，两个时间不互换。 |
| N#53 On-Device Language Models 2409.00088 | 当日题摘 | 综述按设备复盘方法，没有本窗新实验、统一受控比较或系统实现边界。 |
| N#54 Watermarking survey 2409.00089 | 当日题摘 | 来源图谱/研究综述，未发现足以改写模型训练或评价作用边界的新受控证据。 |
| N#64 [Negation Blindness v1](https://arxiv.org/pdf/2409.00105v1) | 精确 PDF §3–4/Table 3 | 有限跨语种提示的比较暴露 Ask→图像执行的边界。模型因语言路由不生成，与实际生成后否定约束失败具有不同分母，缺同设置的正向提示/原图对照和稳定评判协议。不能由这组响应分开归因于生成器或内部监督，不采用其通用缺陷或修复主张。 |
| N#80 HoneyComb 2409.00135、N#120 laser powder bed 2409.00248 | 当日题名和 HoneyComb 题摘 | 材料科学工作流与领域指标；AI for Science 暂缓。 |
| N#188 2409.00369 | 当期原榜 admin note 与题摘 | 原榜标与 2305.14450 substantial text overlap。[当前官方记录](https://arxiv.org/abs/2409.00369)显示 v3 withdrawn，并明确 2409.00369 原意是 2305.14450 的替换，正文现在归 2305.14450v2。剔除退回身份及其采用链，前文原家族仍按实际日期审。 |
| N#253 2409.00544、C#953 2409.00032、N#881 2409.01941 | 当期题目所指临床应用 | 稀有肿瘤医疗数字孪生、EEG 阿尔茨海默诊断、临床问答评价为领域应用。神经或生成架构同名不改变用途。 |
| N#381 2409.00787、#882 2409.01944、#885 2409.01952、#903 2409.01992 | 当日原榜身份 | 超出可采用边界的主动攻击或攻击自动化，关闭。 |
| N#411 JaxLife 2409.00853 | 原榜题摘与 v1 仿真/环境/网络章节 | 模拟人工生命、程序机器人和群体涌现的环境，没给本项目 LLM/VLA 系统接口的独立验证。使用 JAX 框架没有触发版本核查。 |
| N#424 Self-evolving agents 2409.00872 | v1 §3.1–3.2 及摘要 | 反馈反思、带时间衰减检索的已有流程组合，缺区分长期记忆相对额外反馈或代理调用的证据。 |
| 常见领域示例 | 当日定位表的医学、古文、交通、教学、图像低层恢复各主题 | 项目主线不因使用 Transformer、RL、diffusion 或 Agent 标签而扩至独立应用；例 DAP 2409.00499 是特定放置任务，DiVE 2409.01595 是给定 BEV 的交通可控生成，无通用世界状态或闭环证据，其题目及摘要作有限筛选。 |
| N#645 PREP 2409.01345 | v1 §3–4 | 当窗只是另一模型先写提示知识、第二模型再读后回答。在特定题型比较后，未分离额外 token 或调用预算，未增加知识有效性门。 |
| N#699 Compressor-Retriever 2409.01495 | v1 §§3–5 | compression/retrieval 学到的表示在局部 ICL 对照验证，并无部署中跨会话状态提交、版本或长期保真证据。作为初步架构组合关闭。 |
| N#742 Foreactor 2409.01580；N#939 SELCC 2409.02088 | 原始题摘，后者 v1 §3–5 | 通用存储 I/O 与 RDMA latch/cache 一致性。论文的评测是通常存储、数据结构或事务，未当作大模型缓存/scheduler 证据。 |
| N#773 2409.01658；N#774 2409.01659 | 原榜 comments 与 ICML [Pinpoint Tuning](https://proceedings.mlr.press/v235/chen24u.html)、[Arithmetic Calculation](https://proceedings.mlr.press/v235/zhang24bk.html) | 原成果在本窗之前已正式发表，零散的 arXiv v1 重发无新的控制、结果或版本增量信号。 |
| N#870 2409.01909、N#888 2409.01957 | 原榜题目和模糊项摘要 | 给日志任务外挂模型专家，或通信功率/服务模式问题，没有基础模型训练推理或平台机制的明确增量。 |
| C#957 2409.00046、C#967 2409.00101、C#998 2409.00552 | Cross 原始题名和需补读摘要 | 分子生成、神经临床模态、脉冲数字识别归具体领域与任务，不从跨分类事件新入选。 |
| R#1152 2305.03509 v3 | 对照 [v2](https://arxiv.org/html/2305.03509v2) [v3](https://arxiv.org/html/2305.03509v3) §5 | 教学可视化新增用户研究，支持教学任务可用性。未改变 diffusion 执行/训练知识。 |
| R#1281 2402.04315 v3；R#1332 2404.01663 v4；R#1599 2408.17095 v2 | 已比当前 Replacement 实际版本与前版抽取正文 | 相关正文文本相同，未发现新增机制、反证或运行口径。 |
| R#1441 FastMem 2406.16069 | v1→v2 | 章节一致，抽取改变集中表题与措辞，保留原 scope。R#1420 是 OccamLLM，另有重要 v4 证据并单列。 |
| R#1534 Video Diffusion Models are Strong Video Inpainter 2408.11402 | v1→v2 的新标题渲染与少量文字差 | 未改实质机制和对照，排除当窗重复。 |
| R#1560 Galley 2408.14706；R#1569 Squid 2408.15518 | 前后版标题、摘要、方法/核心表 | Galley 减少表述与图题调整，当前作稀疏 Tensor 查询优化，已有 core 无本日推理系统增量。Squid 为同一压缩/端侧研究，未由日版文字差异提出新的设施约束。 |
| R#1597 InkubaLM 2408.17024 v2 | 对照 [v1](https://arxiv.org/html/2408.17024v1) 与 [v2](https://arxiv.org/html/2408.17024v2) | 作者名单/表达和排版更新。模型规模、数据和评测主机制保持，不能由 PDF 字节较少下结论。 |

需要跨日点验的已有日期事实在日报 §5。CogVideo [PR #224](https://github.com/zai-org/CogVideo/pull/224#event-14096655544)实际合并 09-02 02:21:17 UTC，早于本窗。该 PR 的两个补丁日期早于合入，作为两个事件角色处理。

### 同核家族与跨日版本

- [ViewCrafter New #921](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item921)的[精确作者仓库 README](https://raw.githubusercontent.com/Drexubery/ViewCrafter/950bbbe54f6623a646527ff7411cec86ac59fadf/README.md#L105-L116)在 09-01 条目记项目、预印稿和单视角代码/权重公开，同版后续 sparse、iterative、3D-GS 代码仍为未交付。该 main commit 含北京时间 09-01 21:29:04 的 author/committer 时间，GitHub 结构无 push 时间。[HF 权重上传](https://huggingface.co/Drexubery/ViewCrafter_25/commit/a6aa84dca71f7b6dc2a3d8cbabc0846dd06540cc)在 08-29，早写入不证明在早日已对外。09-04 [789cbab](https://github.com/Drexubery/ViewCrafter/commit/789cbabf4bbb868217d8be1d6f30963cdd06f0a8.patch)只有作者页面中既有在线 Space 入口的开放，不重复入选。未取得早期所说的独立作者预印稿字节，9/4 精确 v1 只作可回读的后到论文，不宣称当天才第一次出现 same-core 或所有较晚作者表都新增。
- [OLMoE New #927](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item927)是本日报采用的训练/评测论证。[Ai2 作者长文](https://allenai.org/blog/olmoe-an-open-small-and-state-of-the-art-mixture-of-experts-model-c258432d0514)标明 September 4，今日官方 release notes 的 September 3 是模型 release 角色。HF 目录内部可见 07/08 月准备提交，未用于推断对外发布。博客与正式正文只计一家族。
- 题名和日期版本具名复查包括 2409.00509、2409.00557、2409.00899、2409.01821 的 v1 与后续同月 v2 时间。09-04 New 仍采用精确 v1。没有从吸收了 v2 内容的活动摘要中选用后来更改。
- [SRC-LLAMA-CPP](https://github.com/ggml-org/llama.cpp/releases/tag/b3631)按 TinyAgent §3.5 定点触发。b3631 release 不是本窗事件，受检 [ggml-quants.c](https://github.com/ggml-org/llama.cpp/blob/b3631/ggml/src/ggml-quants.c#L661)实际行内符号与 block 量化路径只验证框架支持事实。作者未披与该 tag 一致的运行绑定，论文报告的 planner 时延/精度不作本 repo 复现。
- 软词未直中而补入的代表项为 N#263 Sparse Mamba、N#429 Soft MoE 隐式偏差、N#455 SoCodec。另查跨类 C#1057 2409.01438，只在论文的电话数据/meeting ASR 任务比较既有端侧 PEFT，当前不把特定 cpWER 当作通用语音 foundation 架构结论。

### 版本对照抽查边界

- [KTO R#1274](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1274)逐段对照 [v2](https://arxiv.org/html/2402.01306v2)、[v3](https://arxiv.org/html/2402.01306v3)的 HALO 目标及 KTO 默认公式。v3 把正、负样本系数纳入 value 的分段写法并脚注解释与旧权重函数的代数对应。主要目标及既有对照没有从此次改写产生新候选。
- [LLaVAOLMoBitNet R#1549](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1549)的前后 PDF 已恢复。虽训练机制延续，实际 Table 2 换了评价任务和对手缺测口径，因此按重要修订审阅。格式或篇幅变化没有作为入选依据。
- 重要修订的结论均绑定本窗原榜 R 位点及被定位的原始前、后版。早前/以后公开的同核机制不重复评分。表外目录仅用于确证作者发布身份，不替代受限的日期栏目。
- [ConFiner R#1550](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1550)复核 [v2](https://arxiv.org/html/2408.13423v2) 与 [v3](https://arxiv.org/html/2408.13423v3)后闭合。Table 5 的低控制步数负例、时序步骤和 Eq. 12 已在 v2。v3 改用一张与 StreamingT2V 的质量演示并删原三策略视觉消融，新演示未给独立的设计控制，移出候选。
- [Into the Unknown R#1287](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1287)复核 [v2](https://arxiv.org/html/2402.09147v2) 与 [v3](https://arxiv.org/html/2402.09147v3)。v2 已有 Oracle、internal/external、brevity/SLC 与受限两 adapter 对照，v3 收窄主实验与限制。没有独立的新未知识别边界。
- ReST-MCTS R#1411、DiscoPOP R#1422、BRU R#1426 与 PD-APE R#1476 由独立复核检出。新增墙钟对照、公式冲突、路由分级和门控反例分别回到正本对应精确版本，沿用旧家族身份。FRDiff、FastV、LongRAG 等对照限定为本窗实际新增，旧实验只说明沿革。
- [Yi-Coder 署名技术原文](https://web.archive.org/web/20240904152717id_/https://huggingface.co/blog/lorinma/yi-coder) 回放 70,018 bytes，SHA-256 `8e735c4a601be5805a6825a8aabfda1881679948febced2456960f6a05b12ebc`。捕获北京时间 09-04 23:27:17，标题区原日期 September 4，保留 9B 从 Yi-9B 的续训及原 `Needle in the code` 小节。正文已称四个模型形态公开。作者当前仓库的 09-05 News 为另一渠道描述，不移走这一技术正文，也不以另一个模型仓内部写入日期代替实际放开。
