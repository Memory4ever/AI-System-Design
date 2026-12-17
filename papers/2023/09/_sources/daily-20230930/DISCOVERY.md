# 2023-09-30 Daily：2023-09-29 来源窗

北京时间 2023-09-29，UTC `[2023-09-28T16:00:00Z,2023-09-29T16:00:00Z)`。不使用 arXiv Catchup，不访问暂停来源。

## arXiv

- [同期 CS New 捕获](https://web.archive.org/web/20230930133330id_/https://arxiv.org/list/cs/new)实取 1,167,463 bytes，SHA-256 `e1c40fb2af4ef938401c9adc381392743ce0f7e271be9e29bbf59a2562699492`；捕获时钟是 09-30 13:33:30Z，但三栏本身都显示 `Fri, 29 Sep 23`。逐段的显示编号：New 1–327、Cross 328–379、Replacement 380–582。按实际标签及条目切分，名单捕获时间不代替公告栏日。
- 先按语言模型、推理、检索、量化、训练并行、多模态、Transformer 等主题定点；核共 49 条标题词命中及未包含关键词的 #298 Qwen Technical Report。只对相关或含糊题摘和有具体修订信号的条目继续。四条有具名 v1 登记兜底：#58 [16042](https://api.datacite.org/dois/10.48550/arXiv.2309.16042) 01:27:11Z、#91 [16119](https://api.datacite.org/dois/10.48550/arXiv.2309.16119) 01:29:01Z、#202 [16354](https://api.datacite.org/dois/10.48550/arXiv.2309.16354) 01:34:41Z、#298 [16609](https://api.datacite.org/dois/10.48550/arXiv.2309.16609) 01:40:39Z，均 09-29、findable；采用日期直接回原榜，不以 09-28 提交时钟入窗。
- 源内抽检：#4 只把现成 ChatGPT 用于机械工程考试，不证明模型或评估机制变化；#109 是疫苗不良事件提取的应用，按本项目范围排除；#245 是已有扩展路线综述，不以总结替新增系统证据；Cross #346 的分子发现属暂缓领域。独立复核需要覆盖有重要版本、设计反证和防御相关信号，明确不扩大到全量。
- 初筛的具名组：#21/#64/#75/#92/#177/#229/#237/#256/#269/#270/#284/#298/#301，分别在日报 §3–4 或下方筛选处置。Replacement 定点 #470/#471/#494/#511/#514/#517/#531 已逐对取得确版，不因接收、排版或递交版本而重评分。
- 当前 [Qwen 作者仓原文](https://raw.githubusercontent.com/QwenLM/Qwen/main/README.md)将 14B/Chat 模型和 Agent 等对外分发标 09-25。#298 的 [v1 §2.5](https://arxiv.org/html/2309.16609v1#S2.SS5)陈述动态 RoPE base 与分层窗口，已按下方精确窗口前版本对读，不用当前 README 回填。
- #64 [AnyMAL v1 §§3–4](https://arxiv.org/html/2309.16058v1)以 09-29 栏公告复原日期；[arXiv 历史](https://arxiv.org/abs/2309.16058v1)的 09-27 是提交，二手聚合页重复该标日不证明更早公开。[2024 正式会议稿](https://aclanthology.org/2024.emnlp-industry.98/)不作 v1 的实验证据。只按一家族记 FAIR 与 arXiv。

## 续跑：具名首发、早稿和修订

- 复取缓存的原榜 582 条并复算上方 SHA，按原锚点提取 New 与 Cross。#329 为无线传输场景的扩散恢复，#344/#346/#354 分别是专用医学、分子、天文应用，仅按范围排除；#351 的随机数来源替代不证明 Stable Diffusion 求解器或调度改变。New #75、#229、#237 的确版采用点在日报 §4；#64 的已有作者段由非原作者独立局部复核，不能给新写项代签。
- **#298 Qwen。** 8 月 [memo 的 9139fbd](https://github.com/QwenLM/Qwen/blob/9139fbdf99a425b97f37a728dcfe302c59d026d0/tech_memo.md) 已给 7B 三策略与 16,384 的 4.32 PPL；09-28 [旧 README 3e5ade9](https://github.com/QwenLM/Qwen/blob/3e5ade9352eff19e04ad816d74dc86095099f9bd/README.md) 也已给 14B 基线 3168.35 与组合 3.42。09-25 [14B 确版代码](https://huggingface.co/Qwen/Qwen-14B/blob/319ed0f2fbb53375d8d39ca4e72fb33e951988af/modeling_qwen.py) 已有 `get_ntk_alpha` 和推理 LogN；其中聊天截窗参数不证明实现论文所述逐层窗口。v1 §2.5 增加浅层短、深层长的方案解释，Table 3 是学术文档 PPL，已发表关键值不算新实验证据；不认长程任务、服务性能或实现的一致性。
- #298 早期实现补点：同一 [14B 确版配置](https://huggingface.co/Qwen/Qwen-14B/blob/319ed0f2fbb53375d8d39ca4e72fb33e951988af/config.json) 的 `seq_length=2048`、`max_position_embeddings=8192`，动态 NTK 和 LogN 开关均为 true。确版 `modeling_qwen.py` 517–525 在推理按长度片段缩放 query，767–771 与 866–884 计算/复用 NTK 系数；1177–1185 的 `max_window_size` 传给聊天 `make_context`，不是逐层 attention mask。报告 §2.5 对逐层长短窗的说明不能据这份早期代码认作发布默认；参数名和 PPL 都不能证明逐层窗口已经上线。
- **Qwen 日切片。** Qwen main 返回 6 项，无续页，两项 committedDate 为 09-28 晚间 BJT 不归本窗；窗内 4 项 `04b3959/c586c20/cd07624/534c29f` 的确版文件只有 README/README_CN/README_JA。Qwen-VL master 空，无续页；HF 14B、14B-Chat、7B 的本窗分别为 `f8d91cb/231cf87/d3f8e6a` 的 README，VL-Chat 50 条历史无窗内项；14B README 差异为增加论文链接等文档，不报权重重发。Moonshot 旧站 master、ChatGLM2 main、ERNIE release/v1.5 均为有效日切片空、无续页。CDX 09-28 至 30：DeepSeek 英文和根路径、Kimi Platform Blog 成功返回空；Kimi 旧页、Z.ai、百度、MiniMax、Google、OpenAI、Anthropic、Meta 的相关精确请求首轮 TLS 失败，不能算空。
- **#470 [LinguisticLens v2](https://arxiv.org/pdf/2305.11364v2) vs [v1](https://arxiv.org/pdf/2305.11364v1)。** 树编辑/语义等切片与可视化探索已在 v1；v2 压缩方法描述，旧正文的量尺相关性表不再列出。未见新受控证据，不再入选。
- **#471 [LLM-Pruner v3](https://arxiv.org/pdf/2305.11627v3) vs [v2](https://arxiv.org/pdf/2305.11627v2)。** v3 Table 2 新增 LLaMA-13B、20% 剪枝的通道/块及有无恢复对照。按 Block 同行组，未恢复→恢复时平均 61.79→64.02，WikiText2 16.01→15.18，未剪 64.97/11.58；62.12 是 L2 w/ tune。主线程已独立复核此更正。依赖分组与 LoRA 恢复不是新发明，13B 的结果不引用 Table 3 的 7B 时延作证。
- **#494 [SayPlan v2](https://arxiv.org/pdf/2307.06135v2) vs [v1](https://arxiv.org/pdf/2307.06135v1)。** 核心层级 3D 场景图、相关子图和模拟器验证已在 v1；v2 附录披露移动机械臂平台与实机演示，原 v1 已预告项目页演示，当前不能证明制品本日首次公开。受测因果规划表仍是正确/可执行评分，不等大规模实机成功率。只留确版补充，不重复入选。
- **#511 [VisIT-Bench v2](https://arxiv.org/pdf/2308.06595v2) vs [v1](https://arxiv.org/pdf/2308.06595v1)。** Table 4 从 07-19 更新为 09-25 的 31,735 场 GPT-4 评判，模型队列扩大；v1 已有人评和同类 Elo，扩表不是换验收协议。旧榜与新榜不可当固定对手池；不把 GPT-4 判断当生产事实度。
- **#514 [RGV v3](https://arxiv.org/pdf/2308.09267v3) vs [v2](https://arxiv.org/pdf/2308.09267v2)** 的 PDF 提取逐字 diff 只见版本行和作者邮箱更正；**#517 [Algorithm of Thoughts v2](https://arxiv.org/pdf/2308.10379v2) vs [v1](https://arxiv.org/pdf/2308.10379v1)** 只有作者、机构、致谢/贡献声明与页眉发生变化，主方法和表相同。不重复入选。
- **#531 [SignRound v2](https://arxiv.org/pdf/2309.05516v2) vs [v1](https://arxiv.org/pdf/2309.05516v1)。** 旧 [09-13 采用](../../13/README.md) 不动。新增 §4.2/Table 4 的 5-shot MMLU、512/2048 校准长度与大模型低位数据。LLaMA-7B-V2 W4G128 46.95→45.69，W3G128 40.82→39.34，W4G-1 42.10→43.00。主线程核对同表正反；两种长度不能假定使用等量校准 token，GPTQ 仍未开 act-order。不重报原舍入机制。

### 其余具名筛选

- [#92 TCoT v1](https://arxiv.org/pdf/2309.16120v1) Tables 1–3 有两组件和示例数量对照，但提供的测试样例参与生成/修订，代价和信息量并未与单次 zero-shot CoT 匹配；只作测试通过与规格正确分离的旁证，不立通用代码检验方法。这里只核常规测试，不研究可利用的错误。
- [#177 Code data v1](https://arxiv.org/pdf/2309.16298v1) §3.3/Tables 2–3 比较 2.6B/13B、不同预训数据和 SFT。相同 2.6B 的 NN→NC 伴随 ScienceQA 44.45→43.44、MBPP BLEU 0→5.61；不构成固定计算与语料配比的全因子设计，不能形成训练阶段优先级或通用推理的数据配比规则。
- [#284 GPT-Fathom v1](https://arxiv.org/pdf/2309.16583v1) §3/Table 1–2 与 appendix 的可比性核查：针对 Claude 2 使用配套设置另测 OpenAI，但 PaLM 2-L 无 API，重新匹配可见设置后引用对方数字；网页与 API 的隐藏系统配置不齐。只保留同一评测表不能替代相同配置的反例，不重报排行榜或闭源训练归因。
- [#301 CoT Stress v1](https://arxiv.org/pdf/2309.16621v1) §§3–4/Figs. 3–4，扰动示例中间解释而保留示例终答，只有 text-davinci-002；日期回答的格式违反也被计错，GSM 与较简单算数题下降幅度不同。不能隔离自然内部过程或证明普适的 CoT faithfulness，保留有限评测旁证，不入评分表。
- #21 多机器人协作只按论文摘要范围起筛：既有组织拓扑在封闭任务模拟中的沟通成本，不移作真实机器人执行保证。#256 的重点是视频编辑的应用式结构/外观组合，未据摘要与原有 ControlNet 接口判定新通用训练算子。#269 是专用交通场景轨迹联合预测，不把轨迹离散化归成通用 LLM 架构。#270 的定位一致性与因果控制拆账单列日报，未采用参数存储结论。

### 机构档案重试与边界

- 精确 CDX 的重试真正返回：Kimi 旧入口、智谱 Research、ERNIE Blog、MiniMax 英文 Blog 与 Anthropic News 都为空。OpenAI Research 的两项捕获为 09-30 22:33:02Z、23:50:27Z（均窗外），前者实取 164,804 bytes 的 Research index，无可辨别 09-29 日标；不是 09-29 检索结果。Anthropic 2024-01-17 News 历史页解压 202,505 bytes，按序列化 `publishedOn` 见 09-28 05:30 PDT、10-04 07:00 PDT 等邻点，无当窗字段。
- Google Publications 09-28 11:22:52Z 与 09-30 06:41:31Z 回放均实取 75,164 bytes（内容哈希不同），都在 UTC 半开窗之外，均无可辨别目标日结果。Meta Research 09-29 08:08:36Z 落窗，解压 249,242 bytes，题头为 Research - AI at Meta，页面可见指向各类 publication 结果页，但没有可负责的逐日结果或 AnyMAL；不由首页反推 FAIR 当日空。恢复只接同期结果列表或可定日原件。

### 09-29 北京日源停止点

- CDX 按秒精度取参数 `from=20230928160000&to=20230929155959`，只接受该区间内的 200 记录，并另查页面本身的发布日期。OpenAI Research 两路径、Anthropic News/Research、Google Publications、DeepMind 新/旧入口、DeepSeek 官网、Kimi Platform Blog、智谱 Research、Seed Research、ERNIE Blog 及 MiniMax 中英文博客路径返回空；不把索引空说成发布空。重新解析 [OpenAI RSS](https://openai.com/news/rss.xml) 1,470 项，GPT-4V 系统卡与 DALL·E 3 系统卡的确切 UTC 分别为 09-25 07:00、10-03 07:00，两者中间无 BJT 09-29。当前 [Anthropic Research](https://www.anthropic.com/research) 读取 131 个日期字段（去重 68 个日期），2023 的邻点为 08-08/10-24，不能代替同期目录。
- Meta CDX 的结果页分支含两个 person 列表和 [一个出版列表第 2 页](https://web.archive.org/web/20230928211412id_/https://ai.meta.com/results/?page=2&content_types%5B0%5D=publication)；后者实取 180,615 bytes，SHA-256 `0bb71fb2bcb12db67d776d431af18c8b1f5b89a6636ab9c81dcb900e510fd463`，12 个不同论文入口，实标 2023 年 5–6 月。当前出版列表第 23 页实际恢复，出现一个 09-29 日期级条目 [ZeroSeg](https://ai.meta.com/research/publications/exploring-open-vocabulary-semantic-segmentation-from-clip-vision-encoder-distillation-only/)。[作者页](https://guochengqian.github.io/publication/iccv2023zeroseg/) 明确连回 [2306.00450v1](https://arxiv.org/html/2306.00450v1)，[原 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.00450) 于 06-02 05:13:10Z 已登记。对读 [ICCV 正文](https://openaccess.thecvf.com/content/ICCV2023/papers/Chen_Exploring_Open-Vocabulary_Semantic_Segmentation_from_CLIP_Vision_Encoder_Distillation_Only_ICCV_2023_paper.pdf) 与 v1，冻结 CLIP、多尺度区域蒸馏到 segment token 已见于 v1 §3/Table 1，IN-1K 的核心三列也仍为 40.8/20.4/20.2；只记刊目再刊，不计本日新贡献。另核 [Meta Connect 产品稿](https://about.fb.com/news/2023/09/introducing-ai-powered-assistants-characters-and-creative-tools/) `article:published_time=2023-09-27T17:47:30Z`，为 BJT 09-28 01:47，不能借采集／更新日搬到本窗。AnyMAL 仍按本日原榜。
- DeepSeek 33B base 官方仓 `createdAt=2023-10-28T08:14:27Z`，仅排这条具名线索，不把仓时钟作首发。Seed 复取 EN 接口 type=1 的 11 项、无续，`ArticleMeta.PublishDate` 从毫秒转到 BJT 后，目标日夹在 09-09/10-20；type=2 返回空、无续，除 CDX 也无同期技术博客原件，不宣告厂商当天无发布。智谱的当前开发者发布说明和 MiniMax 中文旧入口（现重定向 minimax.cn）均取到实际页，但未覆盖目标日。GitHub REST 复核遇 403，原有日切片仍取先前成功的网页 JSON 回执；不把 REST 权限失败当同日零条。

### 原榜遗漏增量复核

再次结构解析原榜 582 项，三个栏头均标 09-29；针对基础模型、跨层算子和视觉表示做补查。Plato 独立按原榜定位 New [#56](https://arxiv.org/html/2309.16039v1) 和 [#287](https://arxiv.org/html/2309.16588v1)。#56 的 §§4.2/4.4、Tables 7/10/11 已见于 [09-27 Meta 同贡献机构稿](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models/)，现存原件同表但不倒推当日下载文件逐字一致。两组消融不混因果：80% 后切 4K→32K 时，等总 token、等每次更新 4M token，估算 FLOPs 下降但 Qasper F1 28.6→25.0，QuALITY EM 37.9→38.3；不作本窗新增，也不签全任务等质或墙钟收益。#287 通过确版与反例检查，入本日正文。另补查 #186 DeepPCR、#106 置信与能力、#149 RMT、#187 ReCAT 的具名贡献，不以未判作无命中。

### 定点核对与抽样边界

- **Qwen 具名停点已清。** 重取网页提交切片及分页字段：main 返回 6 项、无下一页，按 committedDate 转 BJT 后实际窗内的是 01:21:14、22:19:07、22:20:03、22:20:30 四项，确版文件表仅文档；其余两项 BJT 09-28。Qwen-VL master 为 0/无下一页。HF 四仓历史序列分别 30/34/30/50 条，窗内 14B、14B-Chat、7B 各一笔 README（UTC 14:25:04、14:24:40、14:23:35），VL-Chat 无。#298 按原榜日，精确早稿、模型代码和模型卡复点完成；不重复记窗前权重或数值，不把聊天参数认作逐层窗口。此结论限这些分支/工件。
- **FAIR 已完成现有目录与具名核对。** 当窗研究首页和当窗唯一出版列表回放均已解析；后者只有 5–6 月的 12 个论文入口。现存第 23 页按日期的前 12 个出版卡覆盖 09-27～10-12；贴目标日的四种日期标记为 09-27 Emu/Xiong、09-28 Among Us、09-29 ZeroSeg、09-30 Stable Signature。日期字段没有具体时间，不用抓取时刻补正文时点。ZeroSeg 已用独立 6 月稿去重；AnyMAL #64 走原榜；Xiong #56 的同贡献按 09-27 机构稿去重，见本文件“原榜遗漏增量复核”。其余需新到达的同期结果页或具名一手正文才重开；缺历史全刊不是继续遍历全站的待办。
- **原榜抽样与漏检。** 原件 SHA 不变，复解析 582 个锚点。这是可恢复的榜范围，不是逐篇全文的覆盖面。首批非作者抽样为 #58/#91/#202 三候选及四个具名排除 #4/#109/#245/#346；后续确版比较为七个重点 Replacement #470/#471/#494/#511/#514/#517/#531。复点 New 栏针对原先初筛漏过的六项做确版归属和贡献判断：#56 去重、#287 入选见上段及日报 §4；续跑者的四项处置如下。后续复核与各类抽检的范围见 [日报 §6](../../30/README.md#6-复核)，不以首批抽样替整体复核。

### 续跑者四项确版补筛

原榜 09-29 New 栏的四个 id 与确版匹配；DataCite 的 `registered` 分别是 09-29 01:29:39Z（[#106](https://api.datacite.org/dois/10.48550/arXiv.2309.16145)）、01:31:42Z（[#149](https://api.datacite.org/dois/10.48550/arXiv.2309.16231)）、01:33:50Z（[#186](https://api.datacite.org/dois/10.48550/arXiv.2309.16318)）、01:33:52Z（[#187](https://api.datacite.org/dois/10.48550/arXiv.2309.16319)），只作旁证，不作为精确公开时刻。条目顺序和已核的 arXiv 公开日以原榜为准，不以 v1 的 09-28 UTC 提交字段替换。

- **#106 [The Confidence-Competence Gap in Large Language Models v1](https://arxiv.org/pdf/2309.16145v1)，不纳入。** §§3.1–3.3、App. A.2 为四类各 10 题、九模型，经原生/POE 界面报答题前后的 1–10 绝对或相对能力评分；§4 Table 1 的 GPT-4 A1 在该批为同属高自信组的 25 对、15 错。`|A1−A2|≤1` 只测稳定，答错也可稳定；相对能力 R 又不是同一题的正确概率。CoT/ToT 还按模型表现调整。新增是配对问卷和分箱，未建立在留出人口上的风险—覆盖率或新校准判据，也不支持 Dunning–Kruger 因果；[5 月的校准研究](https://arxiv.org/abs/2305.14975v1)与[6 月的置信评测](https://arxiv.org/abs/2306.13063v1)已将自报信心与可验证的准确/校准分开。保留观测与排除理由，不新增 `PLATFORM-EVALUATION-SYSTEM` Ch66 书稿。
- **#149 [RMT v1](https://arxiv.org/pdf/2309.16231v1)，入选。** [ACL 2022 NRP](https://aclanthology.org/2022.acl-long.471/) 先有位置独立控制；本窗看冻结底座与另训控制记忆在输出侧组合的差额，不收“首次可中途控制”。[作者仓](https://github.com/littlehacker26/Residual_Memory_Transformer)现有内容和 [ACL 2024 刊目](https://aclanthology.org/2024.findings-acl.62/)不回填 2023 工件时点；论文主张以本窗确版为界，不声称代码复现或公开绝对首发。
- **#186 [DeepPCR v1](https://arxiv.org/pdf/2309.16318v1)，提名。** PCR 本身及求三对角系统早已存在，保留将相邻非线性网络步进改写为块双对角 Newton 更新的差额。[Apple Research 刊目](https://machinelearning.apple.com/research/deeppcr)标 12 月；[NeurIPS 2023 规则](https://nips.cc/Conferences/2023/CallForPapers)只保证审稿时不公开、接受稿在通知截止后公开，通知日不定正文公开日。[该稿 OpenReview forum](https://openreview.net/forum?id=RgD92idA32)及 note API 要求验证；forum/PDF 的 2023 精确 CDX 无 200。原榜证实本日 arXiv 公开，未证实更早同贡献正文；只在具名公开时间记录或同期公开快照出现时重查归属，不把当前 PDF 倒填。推算 latent diffusion 速度与前向、反向实测分列。
- **#187 [ReCAT v1](https://arxiv.org/pdf/2309.16319v1)，入选。** [Fast-R2D2](https://aclanthology.org/2022.emnlp-main.181/)已有树诱导与快路径；本窗保留 CIO 反馈及所选树的不同粒度节点共用 Attention。[ICLR 版](https://openreview.net/pdf?id=u859gX7ADC)属于同家族，forum 的 09–10 月精确 CDX 无 200，[会议的投稿截止](https://iclr.cc/Conferences/2024/CallForPapers)不是逐篇公开时间。最终文及当前代码入口不作窗前公开证据；未采用其修订数值。

以上三项入选的机制、正反对照和采用边界见 [日报 §4](../../30/README.md#4-证据与知识整合)，交叉复核以具体原件为准；#106 的源侧排除亦在交叉复核范围内。

### 再补五项确版具名筛选

逐条从同一快照 New 栏核锚点、题摘、exact v1 方法和决定准入的对照。#52/#78/#98/#232/#322 五项的 arXiv 榜日均为 BJT 09-29；DataCite 同 DOI 的 `registered` 依次为 01:26:56Z、01:28:19Z、01:29:23Z、01:36:23Z、01:41:56Z，仅旁证榜日，不是精确公开时刻或首发证明。这里不处理 #271/#292。

- **#52 [DynaCon v1](https://arxiv.org/html/2309.16031v1)，不纳入。** [NavCom v1](https://arxiv.org/abs/2306.09523v1) 已有 LLM 经中间接口将语义目标交给导航。DynaCon §§III–IV 的差额是随当前观察更新对象清单，再挑选目标线索，导航仍由现成组件负责。Table I 是两个提示场景，两组都收到更新清单，没隔离闭环观察的独立贡献；Tables II–III 是不同模拟任务（编号模式 8/8、语义分类 5/8），不是同任务有无动态反馈对照。Fig. 6 的恢复与失败个例说明可见线索重要，不支持新规划器、一般无图导航能力或安全效果。作者项目页的标日不据为完整论文首发。
- **#78 [TPE v1](https://arxiv.org/html/2309.16090v1)，窄收。** [ReWOO](https://arxiv.org/abs/2305.18323v1) 与 [ReAct](https://arxiv.org/abs/2210.03629v1) 已分别覆盖先规划后取证与交替观察；不以 persona 命名、同一模型分工或概念策略名本身计新增。只收 §5.3 Table 3 与 App. B.4 Table 12 对固定三条对话示范、额外增加工具定义旁示例的同任务反侧，两个设置都退，不冒充示例普遍有害或外部执行证据。
- **#98 [KPL v1](https://arxiv.org/html/2309.16134v1)，窗前同贡献，不重列。** [KAHAID v1](https://arxiv.org/html/2304.14163v1) 已用 API 图和多轮澄清；KPL §II-B–C 的实际差额是用初始问题和上轮回答从旧路径表取示范，由 LLM 提出下一澄清点，不是图对动作作硬约束。v1 §IV-C Table IV 的第一轮 MRR：完整 0.828、只按问题取 KG 示例 0.683、不用 KG 0.716；保留这个错用先验反例。核实 [ASE 官方日程](https://conf.researchr.org/details/ase-2023/ase-2023-papers/32/Let-s-Chat-to-Find-the-APIs-Connecting-Human-LLM-and-Knowledge-Graph-through-AI-Cha) 09-12 报告实际嵌入作者 Zhenyu Wan 的 [09-05 录像](https://www.youtube.com/watch?v=TTGRsd89Rt4)：3:59 提问路径表示与 v1 Table I 相同，[7:59](https://www.youtube.com/watch?v=TTGRsd89Rt4&t=479s) 消融页的三组 MRR 三轮均与 v1 Table IV 一致。故拟采用的机制和反例此前已公开，不因本日 arXiv 登记重收；不主张视频发布日期就是全文 PDF 首发，也不重开其他日。§III-B 两组各 60 条、不同构成；覆盖外仅指问题字面未见于图，不等所有真值 API 未见，也不等调用正确或获授权。
- **#232 [QwenGrasp v1](https://arxiv.org/html/2309.16426v1)，不纳入。** §§III-A–D 将 [已公开 Qwen-VL 定位](https://arxiv.org/abs/2308.12966v1) 与现有 REGNet 和候选几何筛选组合；§IV-E/F 展示无目标和无关请求下不交候选的定性现象，但未给独立安全门、成组误放/误拒率或等条件对照。不把模型不出目标框当安全联锁，也不把 12 月修订回填到 v1。复核限防御性拒执边界，不记录触发或执行操作。
- **#322 [HyperPPO v1](https://arxiv.org/html/2309.16663v1)，窄收。** [2022 Graph Hyper Policy](https://arxiv.org/html/2210.00140) 已用 off-policy 为多尺寸策略生成权重；本窗采用 §§III-A–C 指明的 on-policy 条件身份，以及 §IV-A/C 的模拟对照。只作训练证据，不采用实体平台实验或部署处方。[作者项目页](https://sites.google.com/usc.edu/hyperppo/home)现存版本含 ICRA 2024 报告与代码链接，不倒填为榜日前的具体工件。两项入选的证据见 [日报 §4](../../30/README.md#4-证据与知识整合)，五项的非作者复核见日报 §6。
