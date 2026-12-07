# W15 来源增量：原始入口和停止点

窗口为北京时间 2026-04-05～04-11，读取于 2026-11-22。只检查 ROADMAP 主线的公开研究、训练与推理实现、平台和 Agent 评估，先日期再主题与贡献；未扫描全论文目录、常规提交或夜构。下列周频已有官方 HTML 原响应的，由当前周重新裁出日期/主题邻段；GitHub 用实际 `released this` 字段，不把验证签名时间、tag commit 或上游依赖发布时间当项目 release。临时只读 HTTP 原件在 `/tmp/w02-research.V2qqht`、本周新响应在 `/tmp/w15-research.jtQFBB`；关键原始身份、查询范围及决定在本文件持久化。

## 1. 机构与研究窗口

| 来源 | 入口、边界与实际处置 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 发布日与 Research/Engineering 相邻条目：04-27 Workflows → 03-31 Spaces → 03-23 Voxtral；无本窗公开研究卡。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)只选刊、只给部分年/venue，不能当日级历史目录。[Latest o=27](https://allenai.org/research?o=27) 从 04-23/20/13 到 04-07 WildDet3D、03-24 MolmoWeb、03-18 MolmoPoint，见 04-07 作者原文及其 Tech Report 链接。其它切片不扩扫。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22 FLUX 3 Action→03-03 Self-Supervised Flow；[Blog 第 2 页](https://bfl.ai/blog?page=2)实际从 05-28 到 05-07 后接 02-24，补齐首屏 06-03 截断。仅公开日期卡及相关标题。 |
| SRC-PHYSICAL-INTELLIGENCE | 按已有访问停止，不访问、不替代、不转交。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 技术卡 04-14 Spark LOD→03-03 3D as code→01-21 World API；研发条件，不推未公开研究。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三项 2026-07-26→2025-07-03→2024-09-04；公共更新片段跨窗。 |
| SRC-REFLECTION-AI | [独立 Blog](https://reflection.ai/blog) 所见 2026-10-05 Beam→2025-08-09 Building Frontier Open Intelligence；Newsroom 依停止规则不访问，无覆盖推断。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 单条 03-10 正式启动；限可见已发布 Research/Updates，不由任职或资金新闻推技术。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 七张技术卡，05-11 Interaction Models→2025-10-27 On-Policy Distillation；[News](https://thinkingmachines.ai/news/) 05-19 Grants→03-19 Mantic→03-10 NVIDIA，未见窗内技术稿。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 04-20 Ramp→04-16 Zapier→03-30 Browserbase→03-16 NVIDIA，相关训练/环境项目邻段已到窗前。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 04-19→04-07→04-02；04-07 [SNS 业务项目](https://sakana.ai/mic-project/)实读主要成果段，分别用已有搜索/多模型识别/模拟组成业务流程，未披露可分离对照、可泛化评估或新模型/Agent 执行机制。业务技术落地不等长期机制，贡献前关闭；官网日历值保原显示，不为已排除观点推秒级时区。 |
| SRC-RECURSIVE | [近期更新](https://www.recursive.com/) 05-13/14 机构/报道、06-11 First Steps 为公共技术稿下界；不回填该后出结果，限现有公开目录。 |
| SRC-MIND-LAB | [Updates](https://macaron.im/mindlab) 04-23 GLM MinT→04-20 LoRA rank→04-03 Skill Security→03-24；相关研究切片跨窗，不访问任何曾受限的 HF 精确请求。 |
| SRC-SAND-AI | [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) v1.1.0 02-28→v1.1.1 05-21，原响应两个实际发布时间；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)明确无 release，非普通提交/模型全史。 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 04-17 mRAG/Self-Evolving → 03-18 MSA，文章/教程最邻 04-13；[EverOS Release p3](https://github.com/EverMind-AI/EverOS/releases?page=3)最早正式发行 06-06，未漏检查软件入口。 |
| SRC-METR | [Research](https://metr.org/research/) 05-08 Task Substitution→04-10 MirrorCode，后者是同日合作者发布的项目入口；[Notes](https://metr.org/notes/) 04-21→04-01， [Updates](https://metr.org/blog/) 05-08→03-26 相邻栏；不以原始稿外的后续项目页复写 April 测量。 |

## 2. 发行、协议和实际触发

| 来源 | 入口、边界与实际处置 |
| --- | --- |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) v2.11.0 03-23 BJT → v2.12.0 05-14 BJT；仅实际发行，签名/规划表日期另轴。 |
| SRC-MEGATRON-LM | [Releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core v0.16.1 03-21→core v0.17.0 04-17→26.04-alpha.rc1 04-23，非 tag 名月份。 |
| SRC-DEEPSPEED | [Releases p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 0.18.9 03-31→0.19.0 05-07 BJT，两版本跨窗。 |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) v0.7.1 03-16→v0.8.0 06-01，非普通 PR。 |
| SRC-VLLM | [Releases p3](https://github.com/vllm-project/vllm/releases?page=3) v0.19.0 04-03→v0.19.1 04-18；不拿其间 CI 及模型支持提交当正式发布。 |
| SRC-SGLANG | [Releases p2](https://github.com/sgl-project/sglang/releases?page=2) v0.5.10 正式发行 `2026-04-06T04:42:12Z` 已在冻旧档；v0.5.10.post1 `2026-04-09T03:21:07Z` 是同家族新依赖纠错，正式改用 FlashInfer post3；后邻 v0.5.11 05-06 BJT。只补这个事件的必要机制，不回顾旧家族或重复评分。 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) v3.6.0 01-22→v3.7.0 05-08 BJT；不是 NVIDIA Triton 推理服务器。 |
| SRC-FLASHINFER | [PyPI 历史邻段](https://pypi.org/project/flashinfer-python/#history) 0.6.7.post2 04-04→0.6.7.post3 04-06→0.6.8rc1 04-14→0.6.8 04-16。确切 [GitHub post3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.7.post3) `2026-04-06T01:31:41Z`、[post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.7.post2) `2026-04-04T06:53:53Z` 与 [tag compare](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.7.post2...v0.6.7.post3)。覆盖发布而非所有 CI 或 nightly。 |
| SRC-NCCL | [Releases p2](https://github.com/NVIDIA/nccl/releases?page=2) 2.29.7-1 02-28→2.30.3-1 04-15 BJT，正式集合通信发行。 |
| SRC-HF-TRANSFORMERS | [GitHub Releases p4](https://github.com/huggingface/transformers/releases?page=4) v5.5.0 04-03→v5.5.1/2/3 04-09→v5.5.4 04-14 BJT，三个在窗 release datetime 分别 `05:53:03Z`、`14:05:16Z`、`15:53:11Z`，非 HF Papers。v5.5.1 导出/CI、v5.5.3 `device_map=auto`、v5.5.2 同版本其他映射只作版本上下文；深入仅本次模型合同和持久状态分离的纠错。 |
| SRC-KSERVE | [Releases p2](https://github.com/kserve/kserve/releases?page=2) v0.17.0 03-14→v0.18.0-rc0 04-20 BJT；不是该 RC commit 创建日。 |
| SRC-RAY | [Releases p2](https://github.com/ray-project/ray/releases?page=2) 2.54.1 03-26→2.55.0 04-16 BJT。2.55.0 所见 04-11 字段对应签名验证，不是 release；不误收。 |
| SRC-MCP | [协议 Releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2025-11-25→2026-07-28-RC（该 RC 实际于 2026-05-29 发布），不以 tag 名当时点，不逐扫 SDK。 |
| SRC-TENSORRT-LLM | 旧档具名 [v1.3.0rc11](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc11)，`2026-04-09T12:57:17Z`，确为预发行。复用旧 18/30 条，只读精确 release 的身份和执行范围；RC 不能作稳定版无条件特性或 SLO，不扫无关分支。 |

[MLCommons Inference v6.0](https://mlcommons.org/2026/04/mlperf-inference-v6-0-results/)结果公开 04-01，[ICLR](https://iclr.cc/Conferences/2026/Dates) 04-23 起、[NSDI](https://www.usenix.org/conference/nsdi26/technical-sessions) 05-04 起、[MLSys](https://mlsys.org/Conferences/2026) 05-18 起，均不因月底会议计划触发全站。已出现的具名旧早稿首公开问题按各日报已记录，不能把此前停用的精确 OpenReview/HF 请求重做、替代或转交。未见本周必须全扫的基准协议/主会发布批次；旧档固定 release/venue 名单不是本周新增扫描授权。

## 3. 日级具体差额与证据限制

- 复用对应七份 Daily §2/5：OpenAI Research 历史页、Google Publications 日序、Meta Research/Publications、Kimi April Research、MiMo undated Blog、MiniMax Tech Blog、特定日期 DeepSeek News 目录仍以其实际有限证据为界；不由部分站点有界恢复抹掉其他日期子入口，不重抓整个日频组。
- Meta 具名 [Safety and Preparedness Report](https://ai.meta.com/static-resource/muse-spark-safety-and-preparedness-report/)本次定点取 HTTP 200，PDF 160 页，Creation/ModDate 同为 May 26；早期日报已辨后版说明及受影响结论。绝不以后版修正倒填 04-08 的证据。缺当时 PDF／发布方版本清单，才重开该 Apr08 版本。
- [arXiv 公告日历与发号规则](https://info.arxiv.org/help/availability.html)各日按 EDT；优先复用已审相邻自然日。DataCite 原件中的 `registered` 为可核公告最晚界，不称为实际宣布时间，`created/Updated` 不作独立日期证据，`arxiv.content/findable` 身份经回读。
- [08426](https://api.datacite.org/dois/10.48550/arXiv.2604.08426) v1 `Submitted=2026-04-09T16:30:44Z`、`registered=2026-04-10T02:15:08.000Z`；Thu 20:00 EDT 是最早，周窗精确为 04-10 BJT。旧日报 09:00 以前与否仍未知，未搬旧行。04-10 和 04-11 的其他具名有 04202／07277／07345／08369／08401／08451／08545 已在对应实际自然日结果内，非新差额。
- [03675](https://api.datacite.org/dois/10.48550/arXiv.2604.03675) exact-v1 [PRAISE](https://arxiv.org/abs/2604.03675v1) sole v1 `2026-04-04T10:23:46Z`、同 DOI `registered=2026-04-07T02:46:56Z`；Mon 20 EDT 则 04-07 BJT 下界。现 DOI 标题是后来的 OASES、v1 Updated 晚字段与后续 v2 相邻；更新字段不否定在 Apr07 已分配的同一 DOI。精确 v1 题目与作者、首次分配记录和修订分开，不能采用 v2/v3 内容或将登记当实际公告时分。
- [Seed Nexus](https://api.datacite.org/dois/10.48550/arXiv.2604.09258) v1 `2026-04-10T12:17:18Z`、同 DOI `registered=2026-04-13T01:56:12Z`；Fri before cutoff 后常规 Sun 20 EDT → 04-13 BJT，与最晚界同日，仅 arXiv 事件窗外。Apr10 目录似有同家族发布但无相应当时原文；待确切原始官方稿／公告才判全家族首公开。Seed [07026](https://api.datacite.org/dois/10.48550/arXiv.2604.07026) 的 04-09 arXiv 日也不能替 Apr08 CMS 的当时正文，候选身份在日级隔离继续有效。
- [07397](https://api.datacite.org/dois/10.48550/arXiv.2604.07397) v1 `2026-04-08T08:55:49Z` 对应 Wed 20 EDT 最早公告槽（04-09 08:00 BJT），`registered=2026-04-10T01:50:05Z`；跨两个北京时间日期。两日均在周窗，但未定一日，需对应精确公告，先不评分。[03263](https://api.datacite.org/dois/10.48550/arXiv.2604.03263) v1 `2026-03-12T21:21:51Z`／`registered=2026-04-07T02:37:15Z` 范围甚至跨周，Apr11 OAI/Updated 不能补首日和实质修订。[02947](https://api.datacite.org/dois/10.48550/arXiv.2604.02947) v1 `2026-04-03T10:29:31Z`／`registered=2026-04-06T01:38:21Z` 支持仅 arXiv 日期界限；[原日报 §4](../../../04/06/README.md#260402947v1--agenthazard)另有官方 OAI 身份冲突，不由字段覆盖，未将其内容作本周正面证据，不重查相关操作性材料。
- 栏目范围复核样本：机构技术邻段、论文与项目发表差异、Sakana 应用、Ray 签名日期、FlashInfer→SGLang 依赖继承、Gemma4 三个 patch 不同修正。安全或纠错项只审实际影响与防御治理，未采操作性网络攻击或 AI for Science 实现。
