# 2025-05-30 Daily：发现与复核证据

检查窗口：北京时间 2025-05-29。只记录本窗可用原件和点查去重，不从旧 Weekly 推候选。

## arXiv 公告

- [Wayback Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250529180000) 返回 capture `20250529181757`。重取的[官方原站 HTML](https://web.archive.org/web/20250529181757id_/http://arxiv.org/list/cs/new) 页头为 Thursday, 29 May 2025；单页最大 2000，实际 New 660/660、Cross 82/82、Replacement 475/475，三组均到尾。[2025 年官方公告规则原版](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)以东部时间周三晚 20:00 揭示对应次日列表，在夏令时为北京时间周四；快照时间戳只标抓取，不作为论文公开时间。
- 入口先按 cs.CL/LG/DC/AI 及 CV/RO/AR/PL/OS/PF/IR/MA 同分类规则缩到主线主题，再浏览相关标题，保留精确编号后查官方完整摘要。标题词只是发现：通用的 generation / inference / agent / token 可带入域外噪声，不据宽名单全量审阅提出贡献；后续收窄到受机制影响的决策。发现主题：草稿与验证、KV cache 与填充、GPU kernel 编译/测量、长上下文/SSM 和 diffusion、后训练 RL/梯度、MoE 分工、多模态表示/World Model 及 VLA、检索/记忆与评价协议。新稿、交叉、修订是三类事件，不合计为 1217 份新论文。
- 首批原榜位置：2505.22101v1 #356（提交 05-28 08:27:12 UTC）、2505.22169v1 #401（05-28 09:40:48 UTC）、2505.22179v1 #405（05-28 09:55:08 UTC）。官方组为 New，原榜链接精确 v1；未将同日/稍后提交的 v2 日期当公开。
- 首批代表排除：[EvidenceMoE v1](https://arxiv.org/abs/2505.21532v1) #16，物理专家、证据 critic 与 decider 的组合只在组织内荧光深度/寿命反演测试，MoE 标签不改变 LLM router 或专家并行；[数据混合综述 v1](https://arxiv.org/abs/2505.21598v1) #66，题摘给出已有方法再分类和比较，未提出或证实需改变的配比机制；作者提及较早 ARR 投稿，因不准入不请求精确日期。

### 有界主题回查

在已完整获取的一份公告上检查预先定义的主题切片；标题回查不把捕获中的 660/82/475 逐条做全文判断。各候选的当窗归属由表中所在 New、Cross 或 Replacement 官方组与精确版本页共同约束。技术原件逐条链接于[报告 §4](../../30/README.md#4-证据与知识整合)。序号是官方 `#item`，以下只列选中或具审计意义的条目。

| 主题/同义检索 | 范围与入选位置 | 停止/归并 |
| --- | --- | --- |
| 草稿 / speculative、verification、KV / prefix cache、infilling、GPU kernel / profiling | cs.CL/DC/AR/PL/PF，新稿 #64、#94、#220、#243、#405；具名 revision #1143/#1157 | 实际剩余验证轮、通信/元数据与代价条件分开；不把普通 GPU 应用或孤立 benchmark 当机制 |
| Transformer / SSM / attention substitute、专家 / MoE、sequence parallel / collective、宽度 / max stable LR、procedure pretraining、RL / entropy | cs.LG/CL/AI/DC/AR，新稿 #19、#164、#380、#464、#473、#481、#531、#564、#627；修订 #968/#1110 | 对照设计优先，长上下文、训练和 serving 曲线不串成一份报告；#883 只复核技术差额 |
| Visual grounding、action conditioning / world dynamics / long memory、VLA / force / flow policy、multimodal collapse / token compression、diffusion text / guidance | cs.CV/RO/AI/CL/LG，新稿 #9、#291、#351、#397、#399、#438、#560、#582、#628、#652 | 实体任务与仿真分开，质量、计算与状态权限分别验；不反查全部视觉应用 |
| RAG chunk / retrieval、memory lifecycle、evaluation resampling / verification、agent sandbox / defensive evaluation、contamination | cs.CL/IR/OS/MA/AI/CV，新稿 #119、#251、#330、#356、#401、#450、#649；Cross #711 | 文件中的日期是公告日期；同一 arXiv ID 跨分类不增计。防御证据只保指标/权限/适用面，无攻击步骤 |

具名排除和受影响复核：

- #40 医学 CT 的多实例下游分类，是领域迁移应用，非基础模型训练、推理或关键负结果；#16 专用荧光反演同理。#66 数据混合是综述 taxonomy；#554 [Agent 拓扑立场稿](https://arxiv.org/abs/2505.22467v1) 只有三阶段研究议程，题摘无已验证的选择/调度机制。#506 [AgentDNS](https://arxiv.org/abs/2505.22368v1) 的原始题摘新增注册/发现设计意向与 use cases，没有独立兼容/访问安全证据、可验证协议不变量或实现取舍，不把 DNS 类比当协议已经成立。
- #317 安全 benchmark 论文做测试材料生成与筛选；不采用它的攻击产生与复用细节，不用筛选后的高命中率认定未知攻击、未知模型或生产风险。保留同日 #251、#330、#450 的有限防御审阅，不把 scope/安全审查描述成「无安全发现」。
- #883 [Kimi k1.5 v3](https://arxiv.org/html/2501.12599v3) 前版 [v2](https://arxiv.org/html/2501.12599v2)，05-28 03:57:30Z 提交，05-29 官方 Replacement；定点对照作者/正文段落页、方法、评价主结构，所见差额为作者信息，没有足以修正训练/推理判断的变化。后来的 v4 不作为 05-29 证据。
- #1143 FireQ v2 提交 05-28 12:51:23Z，[前日报 FireQ v1](../../29/README.md#fireq) 已另建本族第一次事件；#1157 Sage v2 提交 05-28 06:22:06Z、v1 于 05-27 12:50:36Z 提交且另有更早公开；本快照在 Replacement 区并用官方提交版本界定位 v2，不把 06-06 提交的 v3 并入。#968 GRPO v3 05-28 11:22:18Z；#1110 SynLogic v3 05-28 16:04:03Z（北京时间提交在窗内也不能代公告）。四项均出现实质技术、样本或量化身份差额，不重复评分。
- #405 SpecMQuant exact v1 与 v2 的正文段落对照未见实质变化，v2 不在同家族的当窗 New 精确链接，不把提交时间挪作发布。MemOS 标题页作者日期 05.27 不证提前公开；原公告和 DOI 登记联合限定 05-29，北京时间 [DataCite arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2505.22101) `registered=2025-05-29T02:08:38.000Z`，无更早同核心公开可采。

## 机构查找与事件差额

- 原始入口先访 Research/Blog/公开发版说明，再定点取需要的源。辅助主题查询域限定 OpenAI、Anthropic、Google/Rsch/DeepMind、Meta、QwenLM、MoonshotAI、zai/THUDM、Seed、ERNIE、MiMo、MiniMax 原站，时间 US 05-28 至 05-30 仅为日期护栏；未使用列表摘要做技术证据。GitHub 原始 API 对 `org:ORG created:2025-05-28..2025-05-30` 返回前 30 条，QwenLM、MoonshotAI、zai-org、THUDM、ByteDance-Seed、MiniMax-AI、PaddlePaddle 均 total_count=0，XiaomiMiMo 1 条 MiMo-VL；新仓查询不覆盖已有仓库改版，不把 0 条作为近窗没有活动的充分证据。
- DeepSeek：[API 官方公告](https://api-docs.deepseek.com/news/news250528/)标 2025-05-28；[HF 官方提交 API](https://huggingface.co/api/models/deepseek-ai/DeepSeek-R1-0528/commits/main)给固定卡 commit `4236a6af538feda4548eca9ab308586007567f52` 日期 `2025-05-29T11:37:44.000Z`。5 月 28 日 UTC 的上传、gitattributes 与 README 属不同载荷事件。最初仓库对象、上传/提交时间、当前公告链接不能单独判历史首次公网可取得权重；本窗采精确卡，不采权重首发声明。
- 小米：[当天边界内提交查询](https://api.github.com/repos/XiaomiMiMo/MiMo-VL/commits?until=2025-05-30T16%3A00%3A00Z&per_page=30)最早实质提交 `7280a2d029ce99fbbb50607d661dbf06c690e7b4` 为 05-30 01:30:03Z；[RL 卡历史](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-RL/commits/main)与[SFT 卡历史](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-SFT/commits/main)初始提交为 05-30 UTC。建仓 api.created_at 05-29 06:40:28Z 非正文。精确 PDF 初稿和模型发布归下一窗，由该日报独立验。
- 明确停止：腾讯混元的各来源及同一指定 Google OpenReview 身份；未恢复、未替查。

| 清单源 | 实际历史边界、范围与停止证据 |
| --- | --- |
| SRC-OPENAI | [Research 06-01](https://web.archive.org/web/20250601040513id_/https://openai.com/research/) 的 evergreen 入口不能证明日期，顺同站 [Research index 06-02](https://web.archive.org/web/20250602152651id_/https://openai.com/research/index/) 看到有日期的首屏从 05-23 至 04-14；[o3 Operator 系统卡](https://openai.com/index/o3-o4-mini-system-card-addendum-operator-o3/) 05-23 出窗，未将模型/Agent 窗内搜索的 crawl date 当事件。 |
| SRC-ANTHROPIC | [05-29 Research](https://web.archive.org/web/20250529063748id_/https://www.anthropic.com/research) 接[05-30 News](https://web.archive.org/web/20250530032232id_/https://www.anthropic.com/news)，新闻首条 [董事任命](https://www.anthropic.com/news/reed-hastings) 的 `publishedOn=2025-05-28T15:59:00.000Z` 是北京 05-28 23:59，且非技术。Claude 4 主题正文 05-22。 |
| SRC-GOOGLE-AI | [DeepMind Research 05-28](https://web.archive.org/web/20250528004201id_/https://deepmind.google/research/) 与 [Google Research Publications 06-03](https://web.archive.org/web/20250603014342id_/https://research.google/pubs/) 的窗口附近原站条目，以及限定源域和日期的模型/训练/多模态查找。AlphaEvolve 原稿日期 05-14；馆藏页年份不冒充新发布。不追用户停止的身份或镜像；未对动态库宣称全召回。 |
| SRC-META-AI | [05-29 Research](https://web.archive.org/web/20250529043108id_/https://ai.meta.com/research/) 与 [05-30 Blog](https://web.archive.org/web/20250530040751id_/https://ai.meta.com/blog/)；[FAIR 开放研究](https://ai.meta.com/blog/meta-fair-science-new-open-source-releases/) 05-14，[Llama Startup](https://ai.meta.com/blog/llama-startup-program/) 05-21 列表活动，不进入研究候选。 |
| SRC-QWEN | [05-29 UTC 晚间博客快照](https://web.archive.org/web/20250529205847id_/https://qwenlm.github.io/blog/) 已到北京次日，首条 `2025-04-29 04:00 +0800` Qwen3，再前 QVQ 03-28；定点开 Qwen3 原发布，不猜新仓与已有分支差额。 |
| SRC-MOONSHOT | Kimi 博客中的 [MoBA](https://platform.kimi.com/blog/posts/moba)、[Moonlight](https://platform.kimi.com/blog/posts/moonlight) 在当前主题时间线均更早；唯一有实质判断必要的具名当日痕迹为上方 Kimi k1.5 唯一 v3 修订。 |
| SRC-ZAI | [当前 Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)、[历史可用性](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.zhipuai.cn%2Fzh%2Fresearch&timestamp=20250529090000) 与 THUDM、zai-org 创建日期切片；最近快照 2026-06-28，当前内容与旧命中不足以复原历史目录。 |
| SRC-BYTEDANCE-SEED | [Research 06-06](https://web.archive.org/web/20250606054206id_/https://seed.bytedance.com/en/research) 的可见题名 BAGEL/Seed1.5-VL 05-20、MMaDA 05-21；当前 [public_papers](https://seed.bytedance.com/en/public_papers) 的 `_ROUTER_DATA` 首页 `article_list=19,total=279,has_more=true`（可见 2026-08-12 至 2026-11-12，不代表历史窗口）。补模型时间线和组织查询，不按当前大列表全遍历。 |
| SRC-BAIDU-ERNIE | [06-30 中文博客快照](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)，语义查找与 [ERNIE 4.5 原报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)（06-29）排窗；6 月末页面条目不是 05-29 的全文归档。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术](https://agent.minimax.io/docs/techblog) 看研究主题当前入口，M1 的可核资料在 06 月；[历史可用性](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimax.io%2Fblog&timestamp=20250529090000) 最近为 2026-06-01。不拿空窗口的搜索页假冒发布目录。 |

## 首批准入

父任务协调者独立复取精确原件后，通过三篇 arXiv 准入和两类代表排除。限定 ReliableEval 只对应声明的等义变体空间；量化/猜测性能不跨模型和 kernel 拼接；DeepSeek 允许卡片的局部对比，不能用卡片时间给最初权重或 05-28 API 公告改日期。未授予 Books 写入或整日验收。

## Books 写前与写后

父任务协调者据 exact v1、拟文与上下文给予两处写前复核采用，同一非写入者随后实际读回两处及相邻正文，均通过。以下是写后核对时的完整文件哈希；不是对其它在途编辑的签字。

| 稳定节点 | 实际写入标记 | SHA-256 |
| --- | --- | --- |
| INFER-SPECULATIVE-DECODING | Ch48 验证形状/批成分之后的 `SF-2025-ARXIV-2505-22179` | `b24a730f53c6773ab386b9a199609a4009aae26a04a477dcd2586a03fa37caf6` |
| PLATFORM-EVALUATION-SYSTEM | Ch66 同问法/跨问法段之后的 `SF-2025-ARXIV-2505-22169` | `df91d4532e6bf1126131cfb51675f3948af60de801d5d4d4f306cd5ef581b13a` |
