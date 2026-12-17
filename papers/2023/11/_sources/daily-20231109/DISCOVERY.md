# 2023-11-09 Daily 来源发现与独立准入请求

北京时间来源窗 2023-11-08 全天，UTC [2023-11-07 16:00:00, 2023-11-08 16:00:00)。这是作者发现单，不代表 §6 或完成。2026-12-11 执行。

[同期 arXiv CS New 原榜](https://web.archive.org/web/20231108151700id_/https://arxiv.org/list/cs/new) 11-08 15:17:00Z HTTP 200，见 [CDX](raw/arxiv-cs-cdx.json)和[原榜 gzip](raw/arxiv-cs-20231108151700.html.gz)。解压 1,309,733 bytes，SHA-256 `4573ae48752c5e4277c8ea5da90650d2f381695920f2477052d634ce9d5764ac`。三个段标 Wed, 8 Nov 23，页首及页尾 677 项，New #1–367、Cross #368–410、Replace #411–677。[同期公告时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)周二 20:00 EST 在北京为周三 09:00，仅用作批次联合依据；题内日期凭真实榜位，不用 Catchup。

## 首批完整题摘与拟准入

实际主题是 Attention 结构与并行、GPU/编译、训练监督、模型表征、检索、可靠性评价和多模态，不逐篇判整榜。此表只判断原文值得核验的增量，未完成证据与日期冲突最终检查。

| New / 精确版本 | 原约束 → 候选增量 → 可改变的判断 |
| --- | --- |
| #44 [GQKVA v1](https://arxiv.org/abs/2311.03426v1) | 只共享 K/V 并非分组设计的唯一自由度，文章还对 Q 轴分组并比较不同组态对预训练规模/精度；拟 Ch15，核 ViT 的收益是否由分组本身而非配置或预训练预算造成，不从 ViT 外推 decode。 |
| #48 [Orion v1](https://arxiv.org/abs/2311.03470v1) | 加密推理的 packing 密度、旋转代价和一般算子形状相互牵制，作者将转换与代价权衡交给编译路径；拟 Ch49 作为受限执行计划候选。只讨论保护性加密推理。v1 的即将开源不能被当前代码或 2025 版倒灌，核 iso-accuracy 和 FHE 参数及实际成本边界。 |
| #58 [In-Context Exemplars v1](https://arxiv.org/abs/2311.03498v1) | 示例不是只凭表面相似度挑：以 Hopfield 联想检索形式解释示例影响，并落到主动挑样候选；拟 Ch74。模型假设和实际 Transformer ICL 不是同一结论；查推导条件及实际等预算。 |
| #70 [Quantifying Uncertainty v1](https://arxiv.org/abs/2311.03533v1) | 自报置信不能证明解释诚实，分别核 verbalized 与样本/模型扰动下的一致性，并对照解释忠实度；拟 Ch66。相关性不等校准，核忠实度的构造和干预能否识别。 |
| #133 [Linear Representation Hypothesis v1](https://arxiv.org/abs/2311.03658v1) | 直接对 embedding 取欧氏角度存在坐标依赖；分别给输入线性探针与输出干预方向的可检验定义，再构造更合语言语义的内积及 LLaMA-2 对比。拟 Ch12 或 Ch5 唯一 owner，先核 version/公开线索，再核成立假设及仅对所测概念的边界。 |
| #146 [Dissecting Runtime Performance v1](https://arxiv.org/abs/2311.03687v1) | 端到端耗时可同时被计算、通信和优化栈制约；作者同文扫 7/13/70B 等规模及多平台，再拆子模块，拟 Ch54/42 选实际能归因的一点。不是因覆盖广而准入；要求找出可比设定及明确反例，区分训练、微调和推理。 |
| #153 [Pipeline Parallelism for DNN Inference v1](https://arxiv.org/abs/2311.03703v1) | 阶段切分不是仅平衡参数，最慢 stage 加跨 stage communication 决定稳态；用 MIP 更紧下界给可核近似证书，拟 Ch38 的方法边界。下界相对改进不是真实模型加速，图/拓扑成本模型误差不被证书消除。 |
| #201 [Noisy Pair Corrector v1](https://arxiv.org/abs/2311.03798v1) | 自动正例可能错配；把错配风险检测与 EMA 软监督分责，而非硬丢所有难例。拟 Ch76，查自然噪声 proxy 是否只是从合成 noise 移植，核 clean-hard 副作用。 |
| #263 [Generative Negative Mining v1](https://arxiv.org/abs/2311.03964v1) | 在图像给定生成改文本之外再由文本生成对照图，检查双方向难例能否分别打掉组成关系捷径；拟 Ch23。需拆生成/筛选成本与难度混杂，不泛称新评测就是更好表示。 |
| #294 [RL Fine-tuning Extractability v1](https://arxiv.org/abs/2311.04046v1) | 分开了预训练特征的可提取性与训练数据对特征的支持度，定点检查二者能否预测 RL 后策略使用特征；拟 Ch31。主要是相关性和局部受控反例，不等所有 RLHF 都奖励代理投机。 |
| #361 [Rephrase and Respond v1](https://arxiv.org/abs/2311.04205v1) | 在回答前显式重表达用户问题，二阶段变体保原问与改写并可由不同模型回答；拟 Ch74。与 CoT 的正交性需要等调用/等 token 或报告额外开销，并查早稿。 |
| #367 [OtterHD v1](https://arxiv.org/abs/2311.04219v1) | 缩放到固定网格会丢细节，继承 Fuyu 的可变图像大小路径并用细粒度 MagnifierBench 作分辨率对照；拟 Ch23 只采固定分辨率失效和实验边界，不能将现成架构说成新机制。 |

## 代表排除、日期和恢复点

- #100、#324、#325 只记高信号材料身份与非操作性安全范围，不纳入任何绕过或漏洞利用细节；#377 只作疾病/蛋白质领域应用范围排除。
- [DeepMind 原页 Role Play](https://deepmind.google/research/publications/35223/)标 11-08；[2305.16367v1](https://arxiv.org/abs/2305.16367v1)五月同作者已公开相同非拟人框架。不能重收首发；[Nature](https://www.nature.com/articles/s41586-023-06647-8)如有能改项目判断的新实证，先校其确版时间和实质差异，不讨论其中可操作攻击实例。
- [Google/Anthropic 公告](https://www.googlecloudpresscorner.com/2023-11-08-Google-Announces-Expansion-of-AI-Partnership-with-Anthropic)确述 TPU v5e 用于 Claude 推理，名义当地 11-08 尚不能钉 BJT，且部署声明需要新增性能或预算证据才值得纳入。不将合作宣告当新性能 benchmark。
- #189、#328、#340、#346、#349 已过完整题摘，待后续贡献和去重。先处理 #633 LITE、#638 Atom、#654 AWEQ、#674 S-LoRA 的 Replace；到精确父子差异，不重认已出现的原机制。机构覆盖、Cross 和其它强信号 Replace 保持未完成；待回非作者的首批回执。

## 后批作者证据交接

当前可交非作者：[日报 §3、§4](../../09/README.md#4-证据与知识整合)已落 #44、#70、#201、#263、#328、#346 的确版证据，分别优先复核训练 TPS 的口径、代理忠实度、监测/纠正切片、COCO 微调对照、跨回路方向性和固定 reference 的扰动差异。这是追加作者包，不代首批准入或 §6；原首批已有八项仍保留。

本轮续查路线：#58 的 ICML 原件、#340 的同期项目证据、#349 的训练/测试口径、#367 的制品时钟见本文件后两节。#189 的 NeurIPS 确版可读，若找到更早公开稿，核同核心和日期再改归属。未经定点处置不能算清零。

## 机构实际切片

BJT 11-08 切片的 GitHub 替代 REST 入口为下列 `since=2023-11-07&until=2023-11-08` 网页，实际取 HTTP 200 的 `react-app.embeddedData.payload.commitGroups`（部分在 `commitsRefRoute`），前后分页均为 false，随后将已有时区的 `committedDate` 转成 BJT；分支时钟不是全网公开时钟。

| 源 | 读取结果与未决边界 |
| --- | --- |
| OpenAI | [RSS](https://openai.com/news/rss.xml) 1457 个可解析 `pubDate` 无当窗， [API 更新账](https://developers.openai.com/api/docs/changelog)十一月夹窗 6/30 两条。[部分事件](https://status.openai.com/incidents/01JMYB642Y8TKZRPBBGCGZRJ5Q)和[主要事件](https://status.openai.com/incidents/01JMYB63BJ47J3SXV6KSCT4D2A)页面原字段分别实见 11-08 `03:52:52.355Z` 与 `13:54:53.619Z` 的开始状态，均落窗；[后续事件](https://status.openai.com/incidents/21vl32gvx3hb) `20:03:21.439Z` 在 BJT 次日。前两条历史状态更新给症状、缓解和恢复，不给可用的新系统机制，后写 11-15 复盘与 11-08 状态分开，不将后来解释倒灌为当窗技术材料；只记非操作性运行范围。 |
| Anthropic / Google Cloud | Google Cloud 供稿 [PRNewswire 原文](https://www.prnewswire.com/news-releases/google-announces-expansion-of-ai-partnership-with-anthropic-301981815.html)带 `Nov 08, 2023, 12:00 ET`，按 EST 转 BJT 11-09 01:00。合作声明无部署配置/对照，不采性能；这条可关闭而不替历史 Research 搜索。 |
| Google Research | [十一月官方博客](https://research.google/blog/2023/11/)12 条，相关近邻只有 11-07 [AltUp](https://research.google/blog/alternating-updates-for-efficient-transformers/)，子块交替更新与 T5 速度/质量主张在[一月原稿](https://arxiv.org/abs/2301.13310v1)已有。无定日论文实体的部分另走 Publications，不用月博客代替。 |
| Qwen / DeepSeek / Moonshot / ERNIE | [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-11-07&until=2023-11-08)、[Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-11-07&until=2023-11-08)、[Cookbook master](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/master/?since=2023-11-07&until=2023-11-08)、[ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-11-07&until=2023-11-08)为零分组的**网页载荷**；[Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-07&until=2023-11-08)四条，BJT 11-07 的 `d31ad8e` 17:01:08、`c5313ce` 17:00:29、`9093d09` 15:30:29、`21aacd3` 14:41:21 全在窗前。只关闭这些分支切片，其他可执行发布检查见日报。 |
| GitHub Releases 补查 | 另实读 [Qwen](https://github.com/QwenLM/Qwen/releases)、[Qwen-VL](https://github.com/QwenLM/Qwen-VL/releases)、[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder/releases)、[Moonshot Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook/releases)现存发布账，四页均明确没有 release entries。这只关闭当前 GitHub Release 页面这一入口，不推及 tags、早期制品、历史已移除 release 或官方网站。下一步按具名模型卡历史与官方日期叶页恢复。 |
| Z.ai | [ChatGLM3 main](https://github.com/THUDM/ChatGLM3/commits/main/?since=2023-11-07&until=2023-11-08)5 个提交对象中 3 个落窗，其中两个对象同属 [#214](https://github.com/THUDM/ChatGLM3/pull/214)（开帖 `07:03:46Z`，合并 `07:04:36Z`），第三个是 [#176](https://github.com/THUDM/ChatGLM3/pull/176)合并（开帖 11-05，11-08 `07:43:29Z` 合并；文件只含英文 README 及示意图）。[CogVLM main](https://github.com/THUDM/CogVLM/commits/main/?since=2023-11-07&until=2023-11-08)两条 README 的 BJT 时钟分别在 11-07 17:28:41、16:06:18。 |

#214 可复查原件：[提案头客户端](https://raw.githubusercontent.com/zai-org/ChatGLM3/8cd72d13cae44387a6aa250e200191d450d3a632/composite_demo/client.py)与[合并树客户端](https://raw.githubusercontent.com/zai-org/ChatGLM3/0cfa9ab09e2711fa5c4deb0642c264d43fea6d78/composite_demo/client.py)各 7130 字节、SHA-256 同为 `d7add713f6f4374b563388efabc451166f871209ae2e7198a33e726974e8750e`。只从合并文件 AST 隔离两个判断，在 mock 上复算 `(生成,模型,输入)=(8,10,8/9/10/11)` 为生成路径/参数提示/参数提示/模型上限提示，`(10,10,10)` 为生成路径、`(12,10,11)` 为模型上限提示。原 client 在早止前已经 append history；返回是 message/history 的生成器形态，不等 HTTP 错误。未跑依赖、模型或 UI。窗前 [#93](https://github.com/zai-org/ChatGLM3/pull/93) 只改 `utils.py` 并有裸 raise，不据此把新分支重复或说成修了所有入口。

## 具名日期续查

- #58 已取得 [ICML TEACH 7 月 29 日组织者日程](https://sites.google.com/view/teach-icml-23/home)、[同期接收目录](https://sites.google.com/view/teach-icml-23/accepted-papers)和目录指向的 [13 页作者稿](https://drive.google.com/file/d/1YWlmXo1Zeqas9jf-eYjMKB_euqvUC0iI/view?usp=sharing)。作者稿 p.3 同定理、p.4 同 Active Exemplar Selection，p.6 仅对非医疗 PTB 的四行进行实际对比：随机 71.23/69.68、主动 73.92/73.61 与 [arXiv v1 Table 1](https://arxiv.org/html/2311.03498v1#S4.T1)相同。日期由活动及稿件链路联合，PDF 编制 07-07 只加次级定位；不把 11-08 重算为理论、选择器或 PTB 证据首现。若作者能指具体 arXiv 新增非领域证据，仅定点重开，不含医疗例。
- #340 v1 与 v2 的 30 节、70 段、111 表格/公式行、22 图注均一致；v2 来稿晚于本榜截止，先保留 v1 身份，不把 v2 标本窗。仍可核作者仓中的首公开事件和相同作者偏好提案条件。
- #349 [v1 §5.5–6](https://arxiv.org/html/2311.04177v1#S6)写 73.2% 源于 training 一次，而 §5.7 与分析把它当 held-out 对照；不能据此算跨方案增益。75.3→77.4 是两个检索变体，查询构建另需模型调用。作者仓的同核心早公开已取得确凿原件，处置见下方具名续查。
- #367 作者仓 [`1c056f1` 的 OtterHD 文档](https://github.com/EvolvingLMMs-Lab/Otter/blob/1c056f1e5c30beb3bf448916b1616209d642053d/docs/OtterHD.md)时钟 11-08 01:33:28Z、当时 Paper 链接是占位符，文档已说继承 Fuyu 并介绍 MagnifierBench。下一步绑定官方空间/模型或 dataset 的实际可见事件，避免误用同名其它 HF 仓；在此之前不声称当时权重可下载。

## 追加证据、排除与交接

**可交非作者：** [§3/§4](../../09/README.md#4-证据与知识整合)现有 33 个作者对象。除已列首批/后批，新增 New #17/#114/#127/#169/#177/#180/#189/#197/#213/#247/#305/#340/#367、Cross #410、重要修订 #470/#493/#534/#600，以及机构 [ChatGLM3 #214](#机构实际切片)。先按日期、正面与反侧独立核对；不是全日报终核，不代 §6。

- **#340 BPO 代码事件：** [11-07 18Z 原始事件档](https://data.gharchive.org/2023-11-07-18.json.gz)的 `33167025261` 是仓 `715133519` 的 `PublicEvent`，`18:33:43Z` 为 BJT 11-08 02:33:43；该事件未给 head。[11-08 04Z 原档](https://data.gharchive.org/2023-11-08-4.json.gz)的 `33178316962` 显式绑定 `04:09:11Z`、`refs/heads/main` 和 `2c34c4c6`，[当时 README](https://raw.githubusercontent.com/thu-coai/BPO/2c34c4c6461d19390585815a9656310feeace8bc/readme.md)实有同题论文和提示偏好优化器；不把该提交的下载链接作权重下载验证，也不从较早本地 commit 推仓早公开。两载体一技术家族。
- **#367 OtterHD 证据绑定：** [作者 PR #293](https://github.com/EvolvingLMMs-Lab/Otter/pull/293)开帖 11-06 `11:01:33Z`、合并 11-08 `01:33:29Z`；[PR Files 对应的 head 文件](https://github.com/EvolvingLMMs-Lab/Otter/blob/70a95bb3d518be83a7041b20b334d1ab03658b3b/docs/OtterHD.md)与合并树文档各 4827 字节、SHA-256 同为 `e5abd1d98b078e8722c1df4f6ad5255dc9604fe924d8bb07512ae54f3f0d1f52`。PR 初开帖不能证明此 head 当时已存在；确版文档已给 Fuyu/自适应大小和 benchmark 名，并没有绑定可下载权重；按原榜论文的确版实验入表，只剩历史制品可见性，不用历史文档作权重负证据。
- **#334 I2VGen-XL 时序与排除：** [ModelScope 官方空间履历](https://huggingface.co/api/spaces/modelscope/I2VGen-XL/commits/main)有 `3da52d68` 2023-08-24 10:07:37Z；同一不可变树的 [app.py](https://huggingface.co/spaces/modelscope/I2VGen-XL/resolve/3da52d68/app.py)已经分别接 `MS-Image2Video` 与 `MS-Vid2Vid-XL`，后段另读文本，说明文案已写 1280×720。本文 [v1 §§3–4](https://arxiv.org/html/2311.04145v1#S3) 细化了 448×256→1280×720 的训练分工与接口，但相对这套早期公开两段流程，精确内部权重/结构等价未证，且可取比较是受限定性材料、未隔离两段的成本与独立增量。当前排除「两级机制首次公开」与普适效果主张；仅在有新、可区分的内部机制或对照时重开该节，不要求下载旧权重。
- **代表范围/证据排除：** #77 [InterVLS v1](https://arxiv.org/html/2311.03547v1) 的十人任务是编辑线性替身，不能用该替身局部改善作原模型内部机制或普遍人机协作的验证；#31 的论文方法段抽取不等普适检索；#191 是领域推荐组合；Cross #383/#388/#389 分属专用物理、流体张量与量子表征，不迁入通用生成/分布式结论；#377 仍仅范围判断。New #100/#293/#324/#325/#357、Replace #555/#586 仅按非操作性防御/范围留痕，不写操作或载荷。
- **#197 / Cross #410 已推进：** [LRP2 原 PDF](https://arxiv.org/pdf/2311.03788v1) Table 1 的检索和英语言正确集合交并比分开；App. A.4 逐语言报选层最优，App. B.1 Table 3 的 X-FACTR ceb 两项反向。[ACL 最终版](https://aclanthology.org/2023.emnlp-main.226/)标十二月，未提供窗前早公开的日期。[重尾优化 v1](https://arxiv.org/html/2311.04161v1) §2/4/5 的必要分布结构与 §6 的 10 对 5 次 oracle/step 已入日报；图横轴是调用数而非迭代数。两项只留局部设计反证。
- **精确待续：** 其余原榜搜到的高信号材料只按项目主题有界补查，非整榜逐项。官方机构仍可从叶页、可读分页或有日期的 repo 快照推进；尚未执行的步骤不能归为外部终态。

## 具名 New 与模型仓续查

- **#349 ARM-RAG：排除当窗首公开，交非作者复核。** [11-03 19Z 原档](https://data.gharchive.org/2023-11-03-19.json.gz)的公开 `PushEvent 33082271121` 在 `19:49:46Z`（BJT 11-04 03:49:46）绑定作者仓主分支 `06496523c630`；[11-04 00Z 原档](https://data.gharchive.org/2023-11-04-0.json.gz)的公开 `PushEvent 33086119672` 在 `00:32:55Z`（BJT 11-04 08:32:55）绑定 `473cfbda6ea8`。两个 8 页固定 [首份 PDF](https://raw.githubusercontent.com/ericmelz/arm-rag/06496523c630df5fdbfb41b4f32c8eb96e5cccc6/paper/arm-rag.pdf)和[更新 PDF](https://raw.githubusercontent.com/ericmelz/arm-rag/473cfbda6ea8b336bc970ed6563cc9800d3bd4c4/paper/arm-rag.pdf)，SHA-256 分别 `ba8b4741e97dbf3425d19b0010bce26ed732edf84f5be9079ea88f79b669b1d5`、`58476159ca1043df523bd3602b2232866c64c306dbf979737c3f250a9f0b5055`，均在 p.6–7 有同一从正确例构建 rationale 索引、两类查询及 Table 2 的 73.2/75.3/77.4，且 73.2 的 train/test 冲突已在。仓内固定的 [Exp6 test CSV](https://raw.githubusercontent.com/ericmelz/arm-rag/473cfbda6ea8b336bc970ed6563cc9800d3bd4c4/data/results/exp6/test/accuracies.csv)和 [Exp7 test CSV](https://raw.githubusercontent.com/ericmelz/arm-rag/473cfbda6ea8b336bc970ed6563cc9800d3bd4c4/data/results/exp7/test/accuracies.csv)只属有检索的两项，不能替代同 held-out、同调用数的无检索基线。只在找到 arXiv v1 相对公开仓稿的新对照，或作者实际解决上述口径冲突时定点复开；不移写其它日期。
- **#189 Meta-Adapter：实取同核心，公开日期仍待定。** [NeurIPS 固定 PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/ad48f017e6c3d474caf511208e600459-Paper-Conference.pdf#page=6) p.6 与 [v1 Table 2](https://arxiv.org/html/2311.03774v1)同有 UCF101 base/novel (Tip-Adapter 85.17/40.09，Meta-Adapter 82.44/52.28)；核 PDF 的 CreationDate = `D:20231018024102Z`，只能证制稿。[具名 OpenReview PDF 索引](https://openreview.net/pdf?id=Ts0d8PvTeB#page=1)指向同题，直接打开 [forum](https://openreview.net/forum?id=Ts0d8PvTeB)触发浏览器验证，API 未返回可读 note；不绕过，不用搜索日期代替公开日。现有仓最早可见提交为 BJT 11-21 也不能排除 PDF 早公开；保持作者拟入选，若取到有公开时间且载有同门控和表的具名会议稿/快照，定点更正归属。
- **Qwen 两个官方模型仓。** [14B-Chat main API](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/commits/main)返回 34 条、无 next；当窗两侧邻接为 `fab8385c8f7e` 11-05 03:27:18Z 与 `7def5df3844e` 11-14 06:39:20Z。[VL-Chat main API](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)首 50 条已跨到八月，无需为这个日窗打开更旧页；夹窗为 `88d6dd3be1ce` 10-31 12:41:18Z 与 `37124e214e31` 12-05 08:06:21Z。两个现存 main 均无当窗提交；只关闭这两个模型仓时间片。
- **DeepSeek 两个官方模型仓。** Coder [33B-Instruct](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-instruct/commits/main)及 [6.7B-Instruct](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-instruct/commits/main)各 27 条、均无下一页。夹窗提交分别为 `83bb1ca9a208` 11-05 16:22:50Z / `623a105b1653` 11-28 13:03:18Z，及 `42c3b9743585` 11-05 16:22:22Z / `1fafe1f371ed` 11-28 13:02:39Z，转北京时间无当窗记录。仅核现存提交，不代所有档位、历史分支或官网发布。
