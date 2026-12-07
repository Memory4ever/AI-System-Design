# 2024-03-07 历史 Daily：原始发现与筛选

BJT 公开窗：2024-03-06；具时区的边界为 UTC 2024-03-05 16:00 至 2024-03-06 16:00（不含终点）。检查 2026-12-03 07:04 起（UTC+08:00）。本日不使用 Catchup、不扫描每周组，不访问用户暂停的来源及其等价入口。不把 AI for Science 混进模型工程主题。

## 原榜与补检

- [arXiv 官方 cs/new 当日原榜回放](https://web.archive.org/web/20240306021411id_/https://arxiv.org/list/cs/new)：Wayback capture `2024-03-06T02:14:11Z`，CDX digest `3VO2KP3MRROCWLVJRQGSBDMQFINSE7CI`，取得文件 SHA-256 `f1e14733fc0b49a2921933f99be459b6808778a426b33ac32650770934a1b471`。原榜 dateline 是 “announced Wed, 6 Mar 24”，包含 1–684：New 1–363，Cross 364–414，Replacement 415–684，show=2000、无续页。684 是全 CS 的原始上下文量，不是逐篇审阅数、唯一家族数或筛选队列。
- 按[官方截止与公告口径](https://info.arxiv.org/help/availability.html)区分提交与公告；该档的 Tue Mar 5 公告段落在同一个 BJT 03-06，自原榜头与捕获共同核定公告自然日，不把捕获时刻当成上线时刻。新稿和交叉归档按 arXiv 家族 ID 归并；Replacement 的无版本号链接不能代替当期版本，涉及变化再核官方提交表和精确版。
- 在同一份档案按条目实际 subjects 切出 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，用标题和有限补检定位：(1) foundation/language model、FFN/Transformer、MoE/SSM、scaling、in-context learning；(2) pretraining/preference/post-training、instruction tuning、distillation、data filtering、signal propagation；(3) serving/quantization/KV/low-rank attention、GPU/accelerator/kernel、compilation/parallelism/latency；(4) vision-language/codec/diffusion/flow、world model、robot/imitative policy/latent action；(5) RAG、retrieval、trajectory、tool/GUI agent；(6) judge/calibration、hallucination、benchmark/robustness。补检标题含 NAS、Breeze、Design2Code、Behavior Generation 等不直接命中 LLM 术语者；无关业务、传统 MA 博弈、单领域预测或普通计算机系统标题不送题摘队列。可能相关者读完整题摘；不得由搜索词、标题中的“第一”“提速”或机构名判贡献。
- [HF 2024-03-06 Papers](https://huggingface.co/papers/date/2024-03-06) 及 [同日 JSON](https://huggingface.co/api/daily_papers?date=2024-03-06) 正常返回 10 行：03100、02677、02884、02545、03194、02775、02626、03003、02709、02460（均为 `2403.`）。用来交叉查漏；不是公开日期、正文证据或本日额外 10 个家族。Wukong/Modeling Collaborator/MAGID 的处置按原榜题摘，不因 HF 收录而改变。

## 机构、项目及窗口核对

- OpenAI：首查 [Research/News](https://openai.com/news/research/)；按 `2024-03-04..07` 与 model, training, system, research 检索官方站回到 [03-05 OpenAI and Elon Musk](https://openai.com/index/openai-elon-musk/) 及 [Sora 技术原文](https://openai.com/index/video-generation-models-as-world-simulators/)。前者为公司往来说明，不含新技术机制；后者原日 02-15，不以 3 月检索日期重列。仅限可见官方公告及当天原榜成果。
- Anthropic：[Newsroom](https://www.anthropic.com/news?subjects=alignment) 2024 段及具名原页 [Claude 3 Family](https://www.anthropic.com/news/claude-3-family)（03-04）、[Haiku](https://www.anthropic.com/news/claude-3-haiku)（03-13）。不把后续卡片归到同一公告；本窗模型/系统切片未见独立新增。
- Google：[Research 2024-03 Blog](https://research.google/blog/2024/03/)、[Publications](https://research.google/pubs/) 与 [DeepMind Publications](https://deepmind.google/research/publications/)，模型/Agent/多模态的 03-04 至 03-07 题名切片，定点回 [03-07 Social learning](https://research.google/blog/social-learning-collaborative-learning-with-large-language-models/)、[03-13 SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/)；两者不是本窗博客。原榜单独认领 DeepMind/Stanford/Intrinsic 的 [RT-Sketch 项目页](https://rt-sketch.github.io/) 与同族论文，不重复计数，不从当前 publications 主页断言 2024 每篇论文均已索引。
- Meta：Research 首页后转 [Blog 第 8 页](https://ai.meta.com/blog/?page=8)，该页围住 02-15 V-JEPA 至 03-20 SceneScript 及 04-11 OpenEQA，未见窗内同类公告；Publications 页面不可用时只辅以官方站具名切片和当日原榜，不能把博客当全部出版物。
- Qwen：[旧 Blog](https://qwenlm.github.io/blog/)／[Publication](https://qwenlm.github.io/publication/) 与 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)；具名 GitHub `Qwen1.5/main`（现重定向 Qwen3）、`Qwen-VL/master` 用下述窗口法。`98f2d25b54b2716c11dce1b461974732b20f3cd6` 在 `2024-03-06 17:55:47+08:00`；实际 [patch](https://github.com/QwenLM/Qwen3/commit/98f2d25b54b2716c11dce1b461974732b20f3cd6.patch) 仅改 `docs/source/applications/LlamaIndex.rst`，既有多语/检索配置重排，另外实改示例 chat framing（不是发布新权重或引擎）。此差额按兼容性判断，不能笼统标纯排版。
- DeepSeek：[官网](https://www.deepseek.com/) 和早期具名实现 `DeepSeek-LLM/Coder/MoE/Math/VL` 的 `main` 均以目标窗查 commits（所有 HTTP 200、`commitGroups=[]`），加具名论文/官方发布公告对照；未见窗内新增。只保证具名模型切片。
- Moonshot：[当前平台 Blog](https://platform.kimi.com/blog)、[Kimi Latest 的官方回溯](https://platform.kimi.com/blog/posts/kimi-latest)（记载 2024-01-31 Moonshot-v1 公测），辅以 [MoonshotAI org](https://github.com/MoonshotAI) 和 2024-03-06 中英文长上下文/系统定点查询。当前目录未复原完整 2024-03 公告；找不到 `MoonshotAI/Moonshot` 不能当历史仓库为空。
- Z.ai：先查 [研究首查页](https://www.zhipuai.cn/zh/research)；网页正文可取得，但没有可限定到目标日的旧目录。随后检查 [发布记录](https://docs.z.ai/release-notes/new-released) 与 `zai-org/ChatGLM3,CogVLM,CogAgent` 的 `main`、`THUDM/LongAlign/main`。ChatGLM3 的 `f4dfe41` 合并及 `095eabe` OpenVINO 文档分别在 03-05 17:55:22/17:54:43+08:00，均窗外；其余窗口分组空。只对所见目录和具名仓库作判断。
- Seed：从 [Publications](https://seed.bytedance.com/en/public_papers) 的前端 bundle 确认论文请求主动写 `x-tt-locale: US`，调用 [2024 年刊页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)（同 query 更换 `page_token`）。`0→20→40`：total=52，三批有 19、18、10 个实际 `sub_article_list` 行，最后 `has_more=false`；末页实际日期从 04-30 到 01-18，窗两侧最近可见行 03-09 Painting with Words 至 03-01 SDXL-Lightning。仅记 47 行可见与返回总数差异，不把 52 写成已读记录，不使用跨年回填的日期作首公开。从 [Research/Blog](https://seed.bytedance.com/en/blog_list/frontier-research) 补看旧技术帖；仅随窗口/主题取证，已去重同族。
- ERNIE：[技术 Blog](https://ernie.baidu.com/blog/zh/) 与 [出版/成品发布替代](https://github.com/PaddlePaddle/ERNIE/releases)、ERNIE 仓库 `develop` 日期查询分组空；[百度原始 20-F](https://ir.baidu.com/static-files/6053f234-9dbd-4afb-b300-7fcba9cb6f570) 只作 3.5/4.0 历史背景，不是新论文窗口；当前官网未保留可证 2024 历史完整性的专条。
- MiMo：当前官方页面与 [MiMo 首代技术项目](https://github.com/XiaomiMiMo/MiMo) 自 2025 一代起，本窗该品牌研究入口尚不存在；不把别的团队在小米任职视为当时 MiMo 发布。
- MiniMax：[英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimax.cn/blog)、[Agent 技术 Blog](https://code.minimax.io/docs/techblog) 的公开切片均晚于窗口；具名 `MiniMax-AI/MiniMax-01/main` 日期分组空，官方 2024-03-06 abab/模型技术关键词补检只复核可见材料，不把较晚目录当公司的历史全表。
- 具名仓库复算：`https://github.com/<owner>/<repo>/commits/<branch>/?since=2024-03-05T16%3A00%3A00Z&until=2024-03-06T15%3A59%3A59Z`，HTML `react-app.embeddedData → payload.commitsRefRoute.commitGroups`；返回包含更早时段时，按 `committedDate` 原 offset 转 BJT，合并动作另为资料事件，不能以较早 author time 覆盖。无穷尽全 org PR、标签或旧库的断言。

## 事件与题摘处置

- 入选及证据位置由[本日 §3–4](../../07/README.md#3-候选与判断)维护，不在原始记录重复做候选表。Meta FAIR 的 DP-Cap [作者项目](https://github.com/facebookresearch/dpcap)证明作者机构，不将后续 repo 的权重或许可证倒称窗内技术稿内容。
- SD3 `2403.03206v1`：[02-22 产品预告](https://stability.ai/news-updates/stable-diffusion-3)只说明准备技术报告；[技术 Blog](https://stability.ai/news-updates/stable-diffusion-3-research-paper)当前 `datePublished=2024-03-05T05:54:26Z`，称 arXiv 稍后可读；[同题 landing](https://stability.ai/research/scaling-rectified-flow-transformers-for-high-resolution-image-synthesis)为 `2024-03-05T08:33:00Z`，有摘要及同 arXiv 链接、无另托管精确全文。两者均在 BJT 03-05；本窗首个有证的完整 v1 加入 Figure 2 数据流、Figure 4 同类架构比较、Fig. 3/Tab. 2 采样比较，不当成第二份产品发布，不把 03-05 的摘要倒作全文日期。核过章节支持才落书。
- RT-Sketch `2403.02709`：[作者项目原代码历史](https://github.com/rt-sketch/rt-sketch.github.io/commit/7e9a8cf) 的 `7e9a8cf` 于 2023-11-02 13:18:39 -0700 把 [同核心正文](https://rt-sketch.github.io/assets/rt_sketch.pdf) 接到项目，后 [5003bf8](https://github.com/rt-sketch/rt-sketch.github.io/commit/5003bf8) 更新 PDF；有早期 [ICLR 原稿入口](https://openreview.net/forum?id=YxvmODVWny)（网页返回 challenge，作者公开 PDF 已足以解决新旧重叠）。过去的日历归属不迁移；arXiv v1 §IV Fig. 4 相比作者旧稿 pp. 7–10 新增异人输入、独立评审的实际证据，旧稿明确尚未试不同画者。故为重要评估修订，H3/H4 不重复入选。
- VQ-BeT `2403.03181`：[作者索引](https://www.lerrelpinto.com/publication/vqbet/)的 `datePublished=2024-02-18T00:00:00Z`、`dateModified=2024-10-14`，明示 PDF 唯一出口为该 arXiv，同页无同核心正文。[2024-02-28 源码首提交](https://github.com/jayLEE0301/vq_bet_official/commit/09d4851)的 README 链项目，目录有模型和实验环境但无论文 PDF；[现项目页](https://sjlee.cc/vq-bet/)带后来的 ICML 和 LeRobot 信息，不能据现页回填早期正文。允许早期代码事件，完整研究稿归首次正式可证的本窗公告，正式会议不改日。
- `2403.03218` 防御代理的作者卡与文本日期尚不足以排除较早同核心材料，作为[本日报 §5](../../07/README.md#5-缺口与下一步)保留项；没有采用具体语料、操作路径或从代理得分推断安全。作者 release 与 arXiv 公告本身不自动互相替代。

### 代表性排除与范围边界

| 当日榜身份 | 处置和实际理由 |
| --- | --- |
| `2403.02545` Wukong；`2403.02523` S&P500 Transformer；`2403.02742` 麻醉学模型 | Wukong 是推荐交互结构的领域 scaling，未给本书模型或设施设计新增验证；另两项为专属金融/医疗应用，不借通用模型词绕开项目边界。 |
| `2403.02622` World Models for Autonomous Driving；`2403.03187` Reliable, Adaptable, and Attributable LMs with Retrieval | 前者是初步综述，后者是检索未来路线 position；完整摘要未提供新机制/测量反证或行为保证，非按领域或写作类型一律排除。 |
| `2403.02626` Modeling Collaborator；`2403.03194` MAGID | 前者的对话标注节约用于少量专属分类器形成；未新增模型训练主路径。后者在三份会话集把现成生成、匹配和质量过滤组成专用增广管线，比较主要验证产生的会话图文，不检下游 foundation 训练收益或可复用更一般的机制。 |
| `2403.02713` CoAT；`2403.03186` Cradle；`2403.03031` ConAgents | 核对题摘和可决定的实验设计。CoAT 利用上一动作及屏幕文字说明，离线 annotation/目标进度没有独立识别真正环境观测与推断状态；Cradle 以单游戏案例显示可用性，模块组合与私有技能不独立隔离扩展；ConAgents 的 grounding/执行/观察重排和结果报告不改变上线工具权限、失败恢复协议或状态一致性。OPEx 与 ETO 的实际组件/失败数据控制另纳入，不把所有 Agent 应用视为同一类。 |
| `2403.02513` Direct RLHF；`2403.02712` Breeze-7B；`2403.02969` AnyRef | Direct RLHF 使用一组 Mistral 流水线与既有同规模成品比较，没能隔离是否跳过 SFT 的影响；Breeze 公开传统中文继续训练/适配，但相关题摘和配置未显示原路线外的机制；AnyRef 的多输入转统一分割/引用头服务专用任务，注意力 refocusing 局部结果尚不支持改变通用 token 表示或听视融合设计。 |
| `2403.02567` xSTREET；`2403.02615` MCR；`2403.03167` PARADISE | 扩语言、任务实例或文本常识测验，不把新语料与真实执行能力等同。其所见语言/常识对照不足以重建外部规划测量，故不因项目相关和高分入选；反例能区分评审协议、信息支持或时间策略者照常入选。 |
| `2403.02574` ChatCite；`2403.02951` Text-to-SQL；`2403.03101` KnowAgent | ChatCite 是综述生成应用工作流；Text-to-SQL 的细切指标与 ICL 配方选择限本任务，未验证关键工具执行/权限的新边界；KnowAgent 通过文字行动知识约束规划，但未把可执行 action contract 的独立 gate 与文字提示分离验证。 |
| `2403.02460` MagicClay；`2403.02751` Splat-Nav；`2403.02735` OpenMC Offloading | 分别是特定网格编辑、导航规划与科学应用 offload；未提供可迁移的基础生成器、通用可执行 VLA 或 LLM/GPU runtime 数据面新增约束。 |
| `2403.02910` ImgTrojan；`2306.12105v2` 受控 VLM 失败 | 读题摘及不涉及操作细节的范围和观测性质；中心增量是攻击测试构造/自产失败，不把它变成可复现途径。未发现本日可单独采用的新增部署防御证据。InjecAgent 的无调用、有效调用和真实执行分责另作为防御评估边界，未读/传播操作附件。 |

### 替换版只比较影响判断的局部

在 Replacement 有限主题命中里，定点核对 v1/前版、当日版本及现行 Comments/历表。以下是对照中不重复纳入的版本示例：

- `2305.14342v4` Sophia：主文没有新增训练规模或比较臂，已有 Fig. 4 学习率/达到同 loss 步数的图说表述调整；`2309.04766v3` SeaEval、`2402.14818v2` PALO 增致谢，没有评估方法或数据改动。
- `2403.00579v2` NeuPIMs、`2403.00818v2` DenseMamba、`2401.06509v3` AntEval 近似同主文，无新的 benchmark/质量臂；`2403.02332v2` UniCtrl 主要正文在相邻版本一致，不拿以后 v4 正式稿回填；`2403.00835v2` CLLMs 补 Jacobi 轨迹示例与距离说明，未增本日可据以改 decoding 正确性或质量/延迟结论的实测。
- `2402.01831v2` Audio Flamingo 的 interleaved cross-attention 说明重述；`2402.06700v2` ETPO 的 PPO-KL 对照措辞和一致性调整，没有原实验取舍反转；`2403.01548v2` 的告警可视化/符号澄清未新增泛化证据。与确实明确低预算时原 SD 反胜的 `2402.14160v2` 分开处理。
- `2403.02164v2` Cognition is All You Need：精确 PDF 与 v1 首部均为 2024-03-04 draft 1.1、定位为 position；非新的可验证执行机制。
- 独立终审核对：`2310.14540v1` §3.2/Table 4 已有局部/全图、呈现顺序、坐标及人类基线；`2310.18794v1` §§2–3 已有概率与语义重排及相应验证；`2401.16650v1` Results 已区分有无共享结构、前向迁移与遗忘；`2403.01777v1` 已有三种视觉与文字支持设置及 Gemini 分组观察。四项本日新版本未找到足以改变所述判断的实测差额，不计入修订候选。`2312.09979v3` 只保留相对 v2 新增的 §4.3/Fig. 5 敏感性对照，而非既有路由架构；`2312.07533v3` 只保留 Appendix Table 9 的 rank 64 LoRA 对照。
- [A-SDM `2312.15516v3`](https://arxiv.org/abs/2312.15516v3)：官方历表的 v2 标为 withdrawn；虽有重发的 v3，现行 Comments 仍明确请求撤回，未见解除说明。不入选、不评分、不进入 Books；不作为材料访问缺口。
- 按需窗口触发是 RT-Sketch 的早期确切身份和 MaskDiT 的 [TMLR 同族正文](https://openreview.net/pdf/c33d819ac9f9c2d55c64d521f3858e53cdb1e724.pdf)；只核对其作者评估差额，未扩扫征稿或全站评审。 [MLCommons v4 目录](https://github.com/mlcommons/inference/blob/master/README.md) 的提交边界是 02-23，遇不到本窗新规则/结果；TensorRT-LLM、JAX、llama.cpp 的新版本/协议定点检索未见需要独立新入的具名重要机制；不把未触发变成全仓提交审查。

## 首批准入校准（非日级验收）

独立复核者：本接力主会话 `/root`（作者另为 `/root/mar07`）。首批 ATP、Compound Voting、fine-tuned judge、RT-Sketch、SD3 与 Transformer signal propagation 的必要证据范围获得校准。核对条件包括 ATP 的实际投影、PCA/重算和 prefill/decode 边界，投票的群体异质性而非普遍单调，judge 跨协议实际对照，SD3 正文 vs. 作者预告事件，机器人实测不外推真实通用控制。抽检 Wukong（推荐系统）、自动驾驶 world-model 综述、RAG position paper；不把命名相近或应用性榜分作准入。安全候选只保留可分离的防御性测量边界，绝不转述操作性内容。本条不是终审回执。
