# W16 · 周频来源的有界检查与原值

实际检查：2026-11-22 BJT。新增窗 04-12～04-18，日频只从[已验日报](./REUSE.md#七个日窗)复用。先读当窗和上下止点；不把完整站点或 Releases 各页当成逐项阅读队列。日期级展示保留原粒度；GitHub 的原值取同一个 `section[data-release-anchor]`、`released this` 后的 `relative-time.no-wrap[datetime]`，不会使用 tag commit、合入、曾上传资产或推荐日期。资料包括同日已有官方 HTML 快照与打开必要的精确官方条目，下表链接为逐行复查入口。

| 周频 ID | 入口、实际停点及日期或范围 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 04-27 Workflows→04-07 Playbook；[版本日志](https://docs.mistral.ai/resources/changelogs) 04-28 Medium 3.5→03-23 Voxtral TTS，无当窗 Mainline 版本。另一年份的 04-16 Classifier Factory 不属于 2026。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)只给精选、主题与年份，保留历史日期目录限制。[Latest](https://allenai.org/research?o=27)与邻段跨 04-23 OlmPool→04-07 WildDet3D；[四月月报](https://allenai.org/newsletters/2026-04-newsletter)中，VLA Evaluation Harness [正式 v0.1.0](https://github.com/allenai/vla-evaluation-harness/releases/tag/v0.1.0)发布 `2026-04-05T15:13:00Z`，SQA Eval 指向[同题 2603.06942](https://arxiv.org/abs/2603.06942)，MolmoWeb 04-10 代码更新具名窗外；不把月报月名转成当周发布。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 四张可见技术卡，04 月邻接由 09-22 FLUX 3 Action→03-03 Self-Flow 跨过，不以较短 Blog 首页声称全年全部覆盖。 |
| SRC-PHYSICAL-INTELLIGENCE | 原明确停止，不作查询或使用等价、转交入口。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 06-03 Taxonomy→[04-14 Spark 2.0](https://worldlabs.ai/blog/spark-2.0)→03-03 3D as Code；读 Spark 2.0、LoD 树、渐进流及 GPU pool 段，见下方排除。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)公开 3 张卡：2026-07-26→2025-07-03→2024-09-04。 |
| SRC-REFLECTION-AI | 可用的[独立 Blog](https://reflection.ai/blog) 2026-10-05 Beam→2025-08-09 Building Frontier Open Intelligence，非 Newsroom，不尝试后者。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)目录可见 03-10 Official launch；Webflow 页面构建时刻非研究发布日期。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 05-11 Interaction Models→2025-10-27 On-Policy Distillation，限注册技术卡。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 04-20 Zapier case→[04-16 FrontierSWE](https://www.primeintellect.ai/blog/frontier-swe)→03-30 Browserbase。只读 Granite 推理评估及项目发布说明；只用 Prime 日期定位 hub 上线，不声明 Proximal 全站榜单同日的历史内容。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)邻接 04-21→[04-19 Digital Ecosystems](https://sakana.ai/digital-ecosystem/)→04-07；04-19 是原公开日粒度，模板所有条目的 `00:00+09:00` 不证明具体公告时刻。 |
| SRC-RECURSIVE | [Recent Stories／Updates](https://recursive.com/updates)公开技术原稿最早可见 06-11，早报道也过窗；不从媒体回忆推断早期公开的技术实现。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 04-23 GLM/MinT→04-20 Rank Scaling→04-03 Skill，跨窗；原注册 Publications 是精选，不通过受限跳链。 |
| SRC-SAND-AI | [MagiAttention Releases p1](https://github.com/SandAI-org/MagiAttention/releases) v1.1.1 `05-21T04:11:06Z`→v1.1.0 `02-28T06:55:52Z`，10 个 release 卡；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)无卡，不把普通 tag/提交填作发行。 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 04-17 mRAG、Self-Evolving Agent Memory→03-18 MSA；04-13 有术语与选型短文。对照一月论文 §3.5 和[EverOS Releases p3](https://github.com/EverMind-AI/EverOS/releases?page=3)最早正式软件 v1.0.0 `06-06T05:50:36Z`。不把 Blog 当同日开源版本。 |
| SRC-METR | [Research](https://metr.org/research/) 05-08→04-10 MirrorCode；[Notes](https://metr.org/notes/) 04-21 NanoGPT→04-01 CoT 控制；[Updates](https://metr.org/blog/)可见邻段跨窗。报告中内部发送日与后来的公开日不是同一事件。 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) 10 卡，v2.12.0 `05-13T17:38:06Z`→v2.11.0 `03-23T18:38:28Z`。 |
| SRC-MEGATRON-LM | [Releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10 卡，26.04-alpha.rc1 `04-23T08:22:11Z`→core_v0.17.0 `04-16T19:59:42Z`→core_v0.16.1 `03-20T21:24:09Z`。0.17.0 实际发布在 BJT 04-17，是旧档的同版本，不改旧日期或重估旧证。 |
| SRC-DEEPSPEED | [Releases p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 卡，v0.19.0 `05-06T21:47:04Z`→v0.18.9 `03-30T16:42:21Z`。 |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) 10 卡，v0.8.0 `06-01T11:24:51Z`→v0.7.1 `03-16T03:18:38Z`；不扩大到普通提交。 |
| SRC-VLLM | [Releases p2 末](https://github.com/vllm-project/vllm/releases?page=2)及[p3 首](https://github.com/vllm-project/vllm/releases?page=3)，v0.20.0 `04-27T21:20:28Z`→v0.19.1 `04-18T05:44:42Z`→v0.19.0 `04-03T02:19:12Z`。0.19.1 已在旧档具名低分排除；身份相同不重评。 |
| SRC-SGLANG | [Releases p2](https://github.com/sgl-project/sglang/releases?page=2)，10 卡，v0.5.11 `05-05T21:28:56Z`→v0.5.10.post1 `04-09T03:21:07Z`；旧 Q2 Roadmap 不是 runtime release。 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) 8 卡，v3.7.0 `05-07T22:19:06Z`→v3.6.0 `01-21T23:27:22Z`，非推理服务产品。 |
| SRC-FLASHINFER | 官方稳定 [v0.6.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.9) `04-24T14:09:20Z`→[v0.6.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.8) `04-16T00:32:01Z`→[v0.6.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.7) `03-25T04:25:39Z`；只回看与发行判断直接有关的 #2844／#2956 和 GDN 变更说明。 |
| SRC-NCCL | [Releases p2](https://github.com/NVIDIA/nccl/releases?page=2) 8 卡，v2.30.4-1 `04-22T23:52:44Z`→v2.30.3-1 `04-15T03:03:54Z`→v2.29.7-1 `02-27T20:38:14Z`。目标精确发行的 GDAKI、CPU Proxy、进程、硬件和版本约束分别保存，不将后期功能倒灌。 |
| SRC-HF-TRANSFORMERS | [GitHub Releases p4](https://github.com/huggingface/transformers/releases?page=4) 10 卡，v5.6.0 `04-22T15:52:30Z`→v5.5.4 `04-13T16:58:06Z`→v5.5.3 `04-09T15:53:11Z`。v5.5.4 转 04-14 BJT；核 #45349 最终 tag 与回归，非旧 HF Papers 入口。 |
| SRC-KSERVE | [Releases p2](https://github.com/kserve/kserve/releases?page=2) 10 卡，v0.18.0-rc0 `04-20T15:31:27Z`→v0.17.0 `03-13T23:12:37Z`。前者日期是各自 release 卡的 `released this`，不是较早开发时间；不回拨。 |
| SRC-RAY | [Releases p2](https://github.com/ray-project/ray/releases?page=2) 10 卡，ray-2.55.1 `04-22T20:24:41Z`→ray-2.55.0 `04-15T20:34:27Z`→ray-2.54.1 `03-25T23:37:39Z`。2.55.0 转 04-16 BJT。同一 release 的 #62117 已核最终实现；#61605 是旧合入、只作同 release 关联，不给额外新家族。安全条款仅维护者发布风险／升级层，不做触发或复现。 |
| SRC-MCP | [规范 Releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) `2026-07-28-RC` 的 release 原值 `05-29T12:51:22Z`→`2025-11-25` 的 `2025-11-25T21:17:42Z`，不随各语言 SDK 月内版本改变。 |

## CAFM 具名日期

从 04-13／14 自然日补窗 §5 同一具名冲突出发，只联读 [精确 v1](https://arxiv.org/abs/2604.11521v1)、[原 DOI REST 响应](https://api.datacite.org/dois/10.48550/arxiv.2604.11521)及 [arXiv 公告／发号规则](https://info.arxiv.org/help/availability.html)。复算所用原字段：

```text
DOI                          10.48550/arxiv.2604.11521
relationships.client.data.id arxiv.content
state                        findable
Submitted v1                 2026-04-13T14:23:31Z
Updated v1                   2026-04-14T01:56:24Z
registered                   2026-04-14T03:59:11.000Z
```

周一在 EDT 10:23 提交，最近可能公告为周一 EDT 20:00／04-14 00:00 UTC；公告发号不晚于同一精确 DOI 的 findable 注册。故原规则界为 `[04-14T00:00:00Z, 04-14T03:59:11.000Z]`，即北京时间 04-14 全同日，`Updated` 不参与证成。Seed CMS 曾有 `2026-04-12T16:00:00Z`，其指的是目录字段、指向相同 arXiv 身份，不是独立当时正文。作者[官方仓库](https://github.com/ByteDance-Seed/Adversarial-Flow-Models)现有说明和空 Releases 不足以断言全球首发、也不证明没有早稿。04-13 与 04-14 均落本周；仅登记已证的 arXiv 事件，不回写旧日报。若收到了在此前已公开且绑定同内容的独立正文原件，仅重开真实第一公开归属。§4.1 JiT prose 的 4.57 与 Table 2 的 3.57 明确不一致，不拿后版无声覆盖 v1。

## 实际触发、排除与同家族

- 旧档具名的 Dynamo、NemoClaw／OpenShell、PEFT 0.19.0、OpenReview/TMLR attribution 只以冻结原件作正当复用。旧 3 个低分项不因换评分表重开。其他待触发来源不扫；既有拒绝的腾讯混元、Physical Intelligence、Reflection Newsroom、HF／OpenReview 精确请求保持停止。
- FlashInfer v0.6.8 发版提及 [#2844](https://github.com/flashinfer-ai/flashinfer/pull/2844) 的实际 K/V block-scale 步幅和 [#2956](https://github.com/flashinfer-ai/flashinfer/pull/2956) 的 Blackwell Ultra FMHA 回退；[同一 cherry-pick `49e2c92`](https://github.com/flashinfer-ai/flashinfer/commit/49e2c92) 明列两项，已随 04-04 [W14 的 post2](../../2026-W14/README.md#3-候选与判断)交付。v0.6.8 的发布记录不是两项首发，维护者回退标题也不足以解释死锁因果。其他 GDN checkpoint、MTP 与 GEMM 条目为具名接口或后端资格扩展，已有局部机制或未见独立端到端评价，不开无差别 PR 队列。
- Spark 2.0：LoD、相机条件优先传输和固定 GPU 页池对 Web 渲染有真实增量，但只消费已经给定的 3DGS 场景；不改变生成、学习或世界状态转移。已读核心机制后范围关闭，不拿网页性能类比给模型候选评分。
- EverMind 04-17 [Self-Evolving Agent Memory](https://evermind.ai/blogs/introducing-self-evolving-agent-memory-how-everos-helps-your-ai-agents-learn-from-experience)：流程从案例归纳步骤、再由查询检索案例及 skills，公开主要是演示；没有归纳策略或写入门的新验证、持续回归对照、失败代价或独立技能生命周期证据，未另立入选家族。04-13 术语与产品选型文章没有较旧研究／产品之外的具体机制。mRAG 条目的新增是公开的父/子替换与早停选择，不分拆另一项“多模态产品发布”。
- Ai2 月报所列 VLA Evaluation Harness 与 SQA Eval 均定点定位到窗外，非“本周无 AI2 论文”的证明。METR 04-21 NanoGPT、KServe 04-20 RC、Sakana 日期级 04-19 分别留公开原证，不按发现日移期。
- 未运行所有候选的实验/代码。单位测试和厂商对照只证明文中具体条件；不能把 Markdown 或程序校验当作又一轮原始语义验收。
