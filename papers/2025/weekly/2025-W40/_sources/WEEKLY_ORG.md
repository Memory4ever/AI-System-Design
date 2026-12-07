# W40 周级机构来源

窗口为 2025-09-28 至 2025-10-04（北京时间）。以下只记录实际可见的官方目录段和具名原件。[原请求及 SHA-256](./ORIGINAL_REQUESTS.json)

| 来源 | 实际范围、路径与止点 | 结果 | 保留 |
| --- | --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-09 融资 → 10-24；[发布日志](https://docs.mistral.ai/resources/release-notes) 09-17 Magistral 1.2 → 12-02 Mistral Large 3。 | 已检查 | 可见段无适用的当周技术更新。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 历史列表不足，另读 [Research 第 54 偏移](https://allenai.org/research?o=54) 从 09-16 Fluid 到 10-01 DataVoyager、10-08 Asta 引文。 | 受阻 | 10-01 原发布限科学数据产品。12-08 加写公开可用及其他政策，不回填当周。Papers 尚缺发布历史切片或当周具名论文。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 05-29 与 11-25 邻接；[Blog](https://bfl.ai/blog) 的日期字段包含 09-25 Adobe 集成和后续 10 月条目。 | 已检查 | 09-25 属 W39，按本窗可见技术范围停止。 |
| SRC-PHYSICAL-INTELLIGENCE | [原机构 Blog](https://www.pi.website/blog) 早期 429 的实际停止沿 [W38 记录](../../2025-W38/_sources/WEEKLY_ORG.md)，未发新请求。 | 受阻 | 等获准可读的 09-28～10-04 原目录或具名有日的原文。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 09-16 Marble → 10-16 RTFM。 | 已检查 | 两端属于前后窗。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 → 2026-07-26。 | 已检查 | 原目录无当窗技术事件。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[News](https://reflection.ai/news) 可见目录停点晚于本窗，已知作者 08-09 正文不覆盖本周。 | 受阻 | 待可读的当周历史官方档或带日具体正文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 已知公开启动日期 2026-03-10。 | 不适用 | 本窗在公开启动之前。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 09-26 Manifolds → 09-29 LoRA → 10-27 On-Policy Distillation；[News](https://thinkingmachines.ai/news/) 另有 10-01 Tinker。 | 已检查 | 研究对照和训练服务接口分别算家族，beta 不作为 GA。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-27 Environments Hub → 10-27 Environments Program；具名查 [RL Compositionality](https://github.com/PRIME-RL/RL-Compositionality) 对应论文。 | 已检查 | 窗内作者工件按精确论文命题，不能把现存 README 当新增运营。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 09-25 ShinkaEvolve、10-03 大和证券合作的英日公告 → 10-16 ShinkaEvolve 案例。 | 已检查 | 10-03 合作公告没公开训练或验收机制，关闭。09-25 项先在 W39。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构首次已证公开 2026-05。 | 不适用 | 早于实际公开启动。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早已证 2025-12-01，[Publications](https://www.mindlab.im/publications) 起点更晚。 | 不适用 | 当周早于已有成立公开证据。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 和 [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 已见原列表；[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) v1.0.3 07-30 → v1.0.4 10-13。 | 已检查 | 无当周分发的重要变化，停于已发布版本。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 09-30 [LoCoMo 说明](https://evermind.ai/blogs/everos-hits-sota-performance-on-locomo)，细读原评分口径与页面后来更新。 | 已检查 | 只保 09-30 原作者的相对评价口径。92.3%/图 92.36 为 GPT-4.1-mini、LLM judge；各表行评测设置不相同，94.61 及 best-of-three 属后续 doc。未见可复核新增记忆机制。 |
| SRC-METR | [Research](https://metr.org/research/) 08-20 → 10-14、[Blog](https://metr.org/blog/) 08-12 → 10-23、[Notes](https://metr.org/notes/) 08-22 → 10-06。 | 已检查 | 三条历史目录可见边界内无目标事件；10-06 后窗。 |

## 确认的额外角色

- [LoRA 原报告](https://thinkingmachines.ai/blog/lora/) 09-29 DOI `10.64434/tml.20250929`。Methods 每条件学习率 sweep，Fig3 的 OpenThoughts3 10,000 子集区分有效 batch 与 rank，§Layers 报近参数量 MLP-only/attention-only 实验，§Reinforcement learning 另有可验证数学反馈的对照。只有有效 batch 的独立失配写入 Ch30。

- [Tinker](https://thinkingmachines.ai/news/announcing-tinker/) 10-01 提供受邀 private beta 和公开 Cookbook。训练端的算法、数据与调用仍由客户控制，平台管理分布式调度、资源、故障并以 LoRA 共享基座。客户公开案例不当作统一比较，当前接口文档与之后的技巧不反推 beta 的所有能力。

- [NVIDIA ADLR 的 RLP](https://research.nvidia.com/labs/adlr/RLP/) 标记 09-30，页面主机制与精确 v1 同题，原 arXiv New 10-03 #60，09-26 v1 提交日不代表更早公开。ICLR 2026 发布页是出版角色。

- [Asta DataVoyager](https://allenai.org/blog/asta-datavoyager) 默认显示后来附加的 12-08 update。初始 10-01 科学场景演示包含可读 Python/cells/可解释结果，但无独立泛工具机制或可复核质量/执行边界，按 ROADMAP 的科学应用阶段关闭。

