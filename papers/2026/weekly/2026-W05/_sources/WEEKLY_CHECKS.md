# W05 · 官方周源、工程触发与有限恢复

作者 `/root/w05_recover`，2026-11-22 BJT。按 01-25～01-31 单独窗口筛选，不重抓日频、不扩大普通仓库提交或跨年论文队列。GitHub 日期按原 release section 的 `released this` 时间和实际 `id="release-<tag>"` 绑定，并转换 BJT；不能取最近一条全局 tag link 或 commit 代替。多语、后续公开说明、镜像和同版本工件不增加家族数。

## 已核周源入口与停止点

相关官方页面的可重取 URL 与日期边界见下。带缓存名的记录复用同日同一公开 URL 的原响应并对 W05 重新确定截止；原始 `.body/.headers` 本轮可读于 `/tmp/w02-research.V2qqht`，所用有效字段及取舍在本报告留存，不能以路径缓存将主题无限扩大。以下未访问停止源的 URL、替代路径或会话。

| 入口 | 原输出、日期范围与停止 |
| --- | --- |
| [Mistral](https://mistral.ai/news/) | 实际邻接 02-04 Voxtral→01-27 Vibe→01-21 内存排错 (`MISTRAL`)；只读 [01-27 Vibe 2.0](https://mistral.ai/news/mistral-vibe-2-0) 的 subagent、clarification、skills、modes 核心。未公开新跨权限执行、可核协议或受控机制，商业和交互组合贡献关闭；与 01-31 vLLM 作者文不是同一产品事件。 |
| [Ai2 Latest 页5](https://allenai.org/research?o=36) / [页6](https://allenai.org/research?o=45) / [Papers](https://allenai.org/papers) | 页5普通官方源实际 HTTP 200，偏移36，目标相邻 `02-04 Nature OpenSciLM → 01-28 Theorizer → 01-27 Open Coding Agents`；页6 46–54 的 Jan21 HiRO-ACE→Dec15 Bolmo 见同次批次 [原日期证据](../../2026-W02/_sources/SUPPLEMENT_20261122.md#续核处置与恢复条件)。Jan28 [Theorizer](https://allenai.org/blog/theorizer) 作者公开核心是科学理论综合和论文结果的领域适用性表达，原示例和测评为自动科学发现，不借 RAG/Agent 模块将暂缓路线重新纳入；Jan27 [SERA](https://allenai.org/blog/open-coding-agents) 原文与旧档同家族，02-03 更新块明确分档。Papers `AI2P` 只年级精选；目标官方日级段缺失，等原件。 |
| [BFL Research](https://bfl.ai/research) / [Blog](https://bfl.ai/blog) | `BFLR` 年月到 2025-11，`BFLB` 有 2026-02-24→01-15 dated 技术卡；窗口无所见具名技术发布，不走未日期的类别库存。 |
| [World Labs](https://www.worldlabs.ai/blog) | `WORLD` 与 live 原卡研究栏 03-03 3D as code→01-21 World API→旧年 Marble；访谈类别同页分栏，未代研究目录。 |
| [SSI](https://ssi.inc/updates) / [Reflection Blog](https://reflection.ai/blog) / [AMI](https://amilabs.xyz/updates) | `SSI` 可见 2026夏→2025→2024；`REFLB` 工程可见 2026-10→2025-08，禁止接触 Newsroom；`AMI` 明确公开启动 03-10，窗口组织入口不适用。 |
| [TML Connectionism](https://thinkingmachines.ai/blog/) / [News](https://thinkingmachines.ai/news/) | `TMLB` 2026-05→2025-10，`TMLN` 2026-03→2025-12；文章与活动各自越界，日期仅授该切片。 |
| [Prime Intellect Blog](https://www.primeintellect.ai/blog) / [Sakana Blog](https://sakana.ai/blog/) / [Recursive Updates](https://recursive.com/updates) | `PRIME` 02-10→01-01 RLM，`SAK` 02-16 后直接到 01-23 组织合作和 01-20，`REC` 可见文章在 06-11。无本窗相关具名条目，不拿最新卡和全站旧条目作为深审库存。 |
| [Mind Lab Updates](https://www.mindlab.im/updates) | `MIND` 与正常入口 L26–30 对齐：02-28、01-28、01-24、01-01；仅当窗 Router Replay 入选。作者博客原版本时间到天，不能从后来 PR 状态回填实现。 |
| [MagiAttention release](https://github.com/SandAI-org/MagiAttention/releases?page=1) / [MAGI-1 release](https://github.com/SandAI-org/MAGI-1/releases?page=1) | `MAGI` 10 个 release sections，02-28 `v1.1.0`→2025-11-19 `v1.0.5`；`MAGIGEN` 网页明示无 release。没有推导未标记提交、其他仓库或预发布不存在。 |
| [EverMind Blog](https://evermind.ai/blogs) / [EverOS release 页3](https://github.com/EverMind-AI/EverOS/releases?page=3) | `EVER` 的有日期研究卡最近旧端 01-05 EverOS（原文链接 `2601.02163v1`）；对同月窗口，仅核公开卡，不把同名新营销索引认作古老工件。`EOS3` 6 条，最后版本 `v1.0.0` 06-06 05:50:36Z，验证仓库归档其正式工件从六月起，不能证明 01-05 前后没有代码。 |
| [METR Research](https://metr.org/research/) / [Notes](https://metr.org/notes/) / [Updates](https://metr.org/blog/) | `METRR/METRN/METRB` 及原文只核 01-29 两件：TH1.1 是方法协议修订（同一评估项目，不把旧论文重新发明）；[法规参考](https://metr.org/notes/2026-01-29-frontier-ai-safety-regulations/) 是公共政策义务导航，不足以改变平台机制/技术验证，贡献关闭。Research 邻接下一项 01-22、Notes 01-22、Updates 的 Jan29 同一机制文章不重复。 |

## 精确发布与原入口

| 原页/缓存 | 到窗范围、正式发布日期或停止 |
| --- | --- |
| [PyTorch p1](https://github.com/pytorch/pytorch/releases?page=1) `PT1` | 10 个正式 section；03-24 `v2.11.0`→01-22 `v2.10.0`，后一条已窗前；团队同时维护分支并不改变按发布边界筛选。 |
| [Megatron p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) `MG2` / `MG3` | 第2页 10 项，02-07 Core v0.15.3→01-08 Core v0.15.2/.1；第3页第一条 2025-12-18。Megatron 是本窗 Router Replay 消费端，不从框架参与自动推出本窗 Core release。 |
| [DeepSpeed p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) `DS2` | 第2页10，02-13 v0.18.6→01-31 v0.18.5 `2026-01-30T18:21:49Z`→01-08 v0.18.4。核心 bins 只采用 [#7661](https://github.com/deepspeedai/DeepSpeed/pull/7661) 和 [#7780](https://github.com/deepspeedai/DeepSpeed/pull/7780)；[#7817](https://github.com/deepspeedai/DeepSpeed/pull/7817) 的作者摘要不能覆盖 [#7832](https://github.com/deepspeedai/DeepSpeed/pull/7832) 的实际后续纠错。文档/CI/MPS 单独不建候选。 |
| [verl p1](https://github.com/verl-project/verl/releases?page=1) `VR1` | 10 条，03-16 v0.7.1→01-05 v0.7.0，原页两端夹窗；Mind Lab 官方文章链接的具名参与 PR 是支持证据，不把 PR 当此次另一个稳定版。 |
| [vLLM p3](https://github.com/vllm-project/vllm/releases?page=3) / [p4](https://github.com/vllm-project/vllm/releases?page=4) `VL3/VL4` | 两页各10；02-05 v0.15.1→01-29 v0.15.0 `2026-01-29T10:21:01Z`→01-25 v0.14.1 `2026-01-24T20:29:27Z`→01-20 v0.14.0。01-31 streaming 作者文核原专节，作为 0.15.0 incremental 路径的同家族释义。0.14.1 只记维护者指定 patch 边界与既有防御原则，不保利用操作。 |
| [SGLang p2](https://github.com/sgl-project/sglang/releases?page=2) `SG2` / `SG3` | 第2页10，02-24 `v0.5.9`→01-24 `v0.5.8`；第3页首个为 01-09 `gateway-v0.3.1`。不把 gateway 与 engine 点映射或重记窗前版本。 |
| [Triton p1](https://github.com/triton-lang/triton/releases?page=1) `TR1` | 第1页8，05-08 v3.7.0→01-22 v3.6.0；不混推理服务器。 |
| [FlashInfer v0.6.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.2) / [v0.6.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.3) / [PyPI](https://pypi.org/project/flashinfer-python/#history) | v0.6.2 01-23 21:48 UTC→01-24 BJT，v0.6.3 02-06 左右，包历史 02-06→01-23 UTC；[nightly 根索引](https://flashinfer.ai/whl/nightly/) 按 CUDA / 工件类别无日级，未扩各架构开发包库存。不把正式相邻版或 vLLM 已用 v0.6.1 倒算为本周 FlashInfer 新机制。 |
| [NCCL p2](https://github.com/NVIDIA/nccl/releases?page=2) `NC2` | 第2页8，02-03 v2.29.3-1→2025-12-24 v2.29.2-1，已越日期边界。 |
| [Transformers p5](https://github.com/huggingface/transformers/releases?page=5) `TF5` | 第5页10，02-05 v5.1.0→01-26 v5.0.0 `10:17:10Z`及 rc3 `10:02:55Z`→01-16 v4.57.6。相邻版不按 page 裸 tag link 识别，而用 release section id。rc3 核 [PyPI 工件 Jan14](https://pypi.org/project/transformers/5.0.0rc3/) 与 GitHub 的较晚发布记录不同口径，和 W03 证据一致；只择最终稳定发布的 WeightConverter 接口，不重审 RC 及所有 changelog。 |
| [KServe p2](https://github.com/kserve/kserve/releases?page=2) `KS2` / [Ray p2](https://github.com/ray-project/ray/releases?page=2) `RY2` | 各10项。KServe 03-07 v0.17.0-rc0→2025-11-03 v0.16.0；Ray 02-19 ray-2.54.0→2025-12-20 ray-2.53.0。仅主仓实际 release 章节。 |
| [MCP p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) `MCP1` | 第1页9，2026-05-29 `2026-07-28-RC`→2025-11-26 `2025-11-25`；本窗口无可见正式规范发布，不扩 SDK/草案。 |

## 明确触发、边界与复核交接

- [ICLR 2026 官方 CFP](https://iclr.cc/Conferences/2026/CallForPapers) 记 01-25 AoE final decisions；这只是计划的决定节点，而不是会议大批论文当周首次公开原件。它和日帐中的两个 exact ICLR 同稿构成 OpenReview 定点触发；复用 [01-29 日报](../../../01/29/README.md#2-来源覆盖) 的确切七项同稿与访问停点，本周不另开官方会议平台会话或所停对象。需要实际可读取同稿首次公开日期、有效版本或具名改变中心命题的审稿材料才重开。EACL/LAST-X 仍按已有正式原件与更早正文日期分账。
- [vLLM v0.15.0 兼容说明](https://github.com/vllm-project/vllm/releases/tag/v0.15.0) 提到 Blackwell MLA 在 vLLM 的 FlashInfer/TRTLLM prefill backend 默认选择；仅是该引擎配方变动，不自行证 TensorRT-LLM 本身发布机制改变。MCP 规范没有因独立 Realtime HTTP/WebSocket API 动作而触发另一个规范修订。未看到新有独立协议、会议论文发布批次或必要原件触发 MLCommons、Stanford CRFM、MLSys、USENIX、Kueue、Gateway Inference、llm-d 及 A2A 的当窗目录重扫。
- 有灵敏度的排除集中在 Mistral 顶层产品功能、Ai2 科学应用与旧 SERA 身份、METR 法规索引、Transformers RC 工件时间、FlashInfer/其他依赖窗外。完整非作者初筛优先看这些代表和所有候选；权重转换使用稳定 release 声明，不授逆操作总成立；媒体抓取只作防御/版本约束。

## 定点日期恢复与相邻周去重

只对已具名日期缺口和 W04 纠正后的交接日期做有限回查，非 arXiv 搜索重跑。下表使用 [官方公告安排、时区和发号规则](https://info.arxiv.org/help/availability.html)，按同一精确 DOI 的 `arxiv.content/findable` 与 `registered` 限定公告最晚界；UTC 端点转 BJT，均非实际公告时刻，不能排除同正文更早官方原件。`created`、稿件页上的 Submitted 标记、年/月级 Available 均不能单独当公开日。下方多行用相同 [DataCite 官方精确路径](https://api.datacite.org/dois/10.48550/arXiv.2601.17869) 仅读表中 ID，不将 November 采样时间倒填 Jan。

| exact v1 事件 | UTC 提交、最早公告界、登记界 | 当前处置 |
| --- | --- | --- |
| [2601.17768](https://arxiv.org/abs/2601.17768v1) | `01-25 09:58:57`；`01-27 01:00:00` → `01-27 03:57:14` | BJT Jan27，[01-28 日稿](../../../01/28/README.md#3-候选与判断)已有，不重评分。v2 提交 01-30 17:59:09Z，常规最早 Feb02 BJT，未在 W05 当作修订采用；【Updated】只是另一个日期字段。 |
| [2601.17958](https://arxiv.org/abs/2601.17958v1) | `01-25 19:21:25`；同 Jan27 下界 → `01-27 04:01:39` | BJT Jan27；[01-28 日稿](../../../01/28/README.md#3-候选与判断)已有，本周不重评分。 |
| [2601.17869](https://arxiv.org/abs/2601.17869v1) | `01-25 15:02:25`；同 Jan27 下界 → `01-27 03:59:33` | BJT Jan27；宽列表有标题但无日级候选，必要核心与相反证据本周现行 §4 补齐。 |
| `2601.22208/22209` | 提交 `01-29 18:23:26/18:26:12`；`01-30 01:00:00` → `02-02 02:51:34/02:51:35` | 改用 registered 后仍跨周，保留原具名缺口。 |
| `2601.19912/19904/19944` | 提交 `2025-12-25 11:59:54` / `2025-12-04 22:43:14` / `01-19 18:23:36`，登记 `01-29 02:40:34/02:40:22/02:41:18` | 代表三个原 Jan29 early 队列：一个数值反侧、一个侧重系统反侧、一个旧范围纠正。用 registered 也不能使长提交至登记区间同日；现有证据未给更紧事实，不据此重跑其余 12 个早稿或重审全文。 |
| `2601.22443/22876/22614/23236/22580` | 依次提交 `01-30 01:25:54/11:53:42/06:12:07/18:06:21/05:21:57`；均在 Fri 14:00 EST 前且晚于 Thu 截止，公式得 `02-02 01:00:00`→ `02-02 02:56:58/03:07:12/03:01:00/03:15:37/03:00:12` | BJT、UTC 与 Eastern 的可能时间段均在 02 月，跟 `2601` ID 月份冲突（`id_month_conflict`）；不采用 Feb02 或 Jan30、不当已证转移。只接受具名官方公告或可澄清冲突的同身份原件；22443 当前 revision 不等于 v1。 |
| `2602.00748/00475` | 提交 `01-31 14:29:13/02:57:47`；`02-03 01:00:00`→ `02-03 04:45:04/04:38:41` | arXiv 同限 Feb03 BJT；项目页可能更早但没有具名公开首日证据，不能作本窗候选。 |

相邻 W04 的 [旧档日期纠正](../../2026-W04/_sources/DAILY_REUSE.md#旧档的精确归档和-23-项差额) 只作身份交接：`16956/16746/16443` 的 Jan26 已在 [01-27 日稿](../../../01/27/README.md#3-候选与判断)；`17654/17668/17768/17855` 的 Jan27 已在 [01-28 日稿](../../../01/28/README.md#3-候选与判断)。`16725` 的 arXiv Jan26 不覆盖原 Daily 定点证实的早于周窗的匹配作者正文；`17606` 已有同稿 2025 SC Workshop 正文，不当新论文。`17111` 只限 Jan26～27，虽本周内仍不能填单日。另两项 `17617/17744` 的 Jan27 没有日级候选：重核准确版本及现存 Books 边界，不沿用旧错日、旧分制或旧安全保证。`17617` 当时登记 `01-27 03:53:48Z`，`17744` 为 `01-27 03:56:41Z`，均早界 `01-27 01:00:00Z`。不改 W04 或任何 Daily 原稿。
