# 2023-07-05 Daily 非作者独立复核

复核者：Averroes（非续写作者）。**现稿 21 项独立回读完成；两处表列需纠正，两条强漏项需归并判定，整日未通过。** 对照 [日报](../../05/README.md)、[作者来源账](DISCOVERY.md) 与确版，以日窗内的证据为限，不改已有日期、报告或 Books。未使用 Catchup，未复现、未启用授权暂停来源。

## 窗口与来源

- 北京源窗为 `2023-07-04`，UTC `[2023-07-03T16:00:00Z, 2023-07-04T16:00:00Z)`。实际从三份同期回放以 `<dt>` 序号与首个 abs 链接重抽：00:58:35Z 为 Mon 3 Jul、423 条旧榜；02:57:52Z 与 15:33:37Z 均为 Tue 4 Jul、930 个唯一 ID、同序，`29af3a1c76a7b835d18b4c487bd771d4ab3884be712c4328228bf76600283c4c`。New 1–480、Cross 481–551、Replace 552–930，无下一页；实际换榜只由这些捕获夹界。十二个窄分类没有恢复各自同期实体榜，宽榜分类和公开搜索不充当等价来源，无逐条深审或全覆盖断言。
- **官方切片可闭。** OpenAI [两份 Research 回放](DISCOVERY.md#机构入口回读)重抽 20 个同序研究路径，[RSS](https://openai.com/news/rss.xml)解析 1,481 个 `pubDate`，归窗 0，近邻 UTC 06-29 07:00／07-06 07:00；不据此否定 RSS 外的网页。[Anthropic 旧目录](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)实际解压，62 个带时区日期字段、58 个不同时间，归窗 0，夹界 UTC 06-29 07:00／07-11 07:00。[Google 7 月博客档](https://research.google/blog/2023/07/)恢复 07-06／07 两条，旧 Atom 零条；DeepMind 两个 Publications 回放只有目录导航，Meta 官方论文端返回不可用内容（HTTP 200 不算有效目录）。这两处历史论文目录缺件与博客判断分开；#37 的 Meta 合作和新线索 #465 仍应各自看原件署名而非据机构目录推定。
- **制品与历史入口分账。** Qwen/Qwen-VL、DeepSeek-Coder/LLM、ERNIE 按同窗日期从官方 GitHub API 实收空数组，不能反证当时历史；复用 ERNIE 非作者首批判断，现官方版本表仍只为 0704 给日级 4K 及笼统优化、修复。Seed 同 `x-tt-locale: US` 重取论文 `11/11`、无下一页且北京时间日窗 0，博客 `0`，不认证同期档。Z.ai 逐字核了 [GH Archive 03 UTC](https://data.gharchive.org/2023-07-04-3.json.gz) 的 `PushEvent` `30175494538`：`repo.id=657895120`、`refs/heads/main`、`head=3be48aa44a023b622b3e9fefa3df3494acc99761`、`03:57:39Z`；不拿该 commit 的 `03:57:30Z` 或同日其他提交冒充公开时钟。`a33cb4f` 保留作者实查 12–15 UTC 的负结果和原恢复条件，本轮不新签补丁定日。现行 Moonshot、MiniMax 不跨窗，MiMo 的不适用只限该品牌；腾讯未访问。
- **OpenReview 与外部终态。** `api`/`api2` notes 定点复试仍为 403，不能当无记录或读到 `odate`。#143 ViT 的 [TMLR 2023-08-22 digest](https://groups.google.com/g/tmlr-announce-daily/c/V4f2Wry-2mQ)确有同题同论坛 ID，不能倒推出匿名稿的最早开放时间；v1 表 4 的 74.71／73.79 是真实量化分支反证，不是范围排除。#198 MissDiff 的通用缺失掩码信号不弱，未确认研讨会早稿公开钟与窄差额；保原隔离。已入选的 TinT 和 Squeezing 只签日报采用的明确定版差额，不以会务或早期演示定另一日期。机构原件与此类日期不确定按 §5 条件定点重开，不拿它们支持无遗漏、候选或 Books。

## 21 项实稿的证据回执

复用 Helmholtz 在续写前的三项具名独立回执，仅覆盖 LLM-Blender 纠错准入、ERNIE 窄排除、Conformer 日期隔离，其余作者文字仍由本轮非作者单独核。下表按 §3 顺序；除标「修正」处外，有界的来源、机制、对照及不写书决定可保留。对“已有覆盖”核对应章节的消费边界，不称其已收录论文或要求重写；无新 Books 写后。

| §3 行／实体 | 确版核对及决定 |
| --- | --- |
| 1 · #848 LLM-Blender v3 | 继承早先 v2→v3 §3.2 第二项系数的独立纠错；不继承训练曾采用旧式或重训。仅报告。 |
| 2 · #37 Meta-training with Demonstration Retrieval | v1 §3、表 3：BART/DPR 检索有标签演示；同 RAG-m 行，SQuAD F1 80.0→83.9，TriviaQA 66.6→62.9，oracle 可读测试例非生产。Ch76 示例适配与事实取证有实文覆盖。 |
| 3 · #105 InstructEval | v1 §5.1、表 5–6：空/通用在普通 few-shot 共赢 5/9、扰动 few-shot 共 6/9，PromptSource 在 zero-shot 赢 6/9；示例排列敏感度与 accuracy 分开。Ch74 的候选预算和独立回归足够。 |
| 4 · #174 ProbVLM | **修正 §4 的方向列。** [v1 Table 1](https://arxiv.org/html/2307.00398v1#S4.T1) BLIP/ProbVLM `-SR²`：COCO image→text 是 0.80，PFE/PCME/TTDA 0.58/0.62/0.29 正确；FLO 的 **image→text 是 0.50**，**0.14 属 FLO 的 text→image**（该方向同 COCO 0.22）。不可用 `0.80→0.14` 表示同方向迁移。保冻结读出和分桶代理，不授单例校准或更好的检索排序，仍只留报告。 |
| 5 · #223 TensorGPT | v1 §4.2／表 1，逐行 padding 分解及原嵌入、3.31×/38.40× 的短句重构损失 13.71、9.01、20.77；整表 23.64× 工作点 10.14。嵌入压缩率非全模型内存或线上速度。报告足够。 |
| 6 · #412 Polite Flamingo | v1 §3、表 3：两代重写器风格 -1.19→-0.68 与 CC-3M 图文代理 23.88→23.25 属不同人口；不是同题因果。Ch29 的原观察、监督重写与质量验收已有覆盖。 |
| 7 · #475 TinT | v1 §§2–3、表 2，将辅助状态编码到一次 simulator 前向而非改其参数；OPT-125M/WikiText-103、30% 前段用于更新时 PPL 29.6／29.0／29.3，不能把 simulator 成本记成辅助模型自身。Ch8 已分可构造程序和真实学得程序。 |
| 8 · #615 PromptRank v3 | v2 App 的成本表不能混作 v3 新数据；v3 App D.1 表 A2 确是 2WikiMQA，BM25 混合基线至 T5-XL 优选指令/温度 R@2 7.6→19.3、AR@2 20.7→33.9。表称 no ICL，但正文有 128 个样本用于选择，不是最终答案或免费推理。仅报告。 |
| 9 · #667 CAB v3 | v2/v3 表 3(b)：新增 FlashAttention 16.02、S4D 15.78 与同表 LongShort 15.52 的 PG-19 PPL；vanilla 无可用数字，不能算收益。表 2 按模式实现，不能与附表分类混作全支持；主任务训练与 dummy A100 性能条件分别验。仅报告。 |
| 10 · #723 Skill Localization v2 | v1 的原掩码/BitFit 不重收；v2 App B.3 表 6/7：约 0.05% 组 LoRA/graft 88.2/86.5、ECE 7.3/2.7，另作 OOD 的 64.9/78.9 不等同域内。事后裁 graft 与正常 PEFT 的训练代价不同。仅报告。 |
| 11 · ChatGLM2 3be48aa | 上述公开 push 回读；确版 `ptuning/main.py` 的 `pre_seq_len` 与 `transformer.prefix_encoder.` 过滤恢复，与全量路径及 `-100` 标签口径分开。Ch59 行为身份已有覆盖；不签加载、完整微调质量及其他 padding 提交。 |
| 12 · #142 DoReMi | v1 普通积木模拟 §§4.2–5.1、表 2：无扰动堆叠皆 100%／7.2 s；`n=2` Inner Monologue 对 DoReMi 为 88%/15.2 s 对 96%/10.2 s，4 seed × 12 episodes，堆叠失败按 60 s。不是全部由触发时点单变量造成。Ch79 状态机和独立检查足够。 |
| 13 · #146 Recursive Algorithmic Reasoning | v1 表 3 的 96 节点玩具 DFS 53.92／73.00／72.88／25.08、节点级栈 100、无 teacher forcing 43.88；不同位置的栈、提示和输出收集不可互作消融。Ch8 已分任务支持、可构造与是否实际学到。 |
| 14 · #376 CoPL | v1 表 3 保持 global attention，DTD unseen 39.9→50.0，Caltech101 94.1→94.9；不同语料提升并不齐，整验证集计时不当逐图 latency。Ch23 已分局部对齐和下游回归。 |
| 15 · #147 TACO | v1 §3／表 2–3：共享检索器任务前缀/后段敏感度更新，验证 73.74 对无更新 72.66、无前缀 72.12；NQ 62.81→61.86 反退。页级检索分数不代表答案事实或完整服务费用。仅报告。 |
| 16 · #335 TSKD | v1 §3 图 3、表 5/2：同输入学生历史特征增量和固定 teacher 差分；ResNet56→20 直接序列 71.19 对增量 71.76，而 ImageNet 72.22 低于 ReviewKD 72.56。算上快照与额外前向，不推训练加速或语言普适性。仅报告。 |
| 17 · #36 GRIF | v1 §4／App E 表 2，桌面评测蘑菇任务按 LLfP／GRIF／BC-Z 为 0.5／0.9／0.4，锅垫为 0.3／0.8／0.9；不是单一 encoder 或物理执行许可。图像前后变化对齐与有无语言标注是两份数据口。仅报告。 |
| 18 · #362 UniFine | **修正 §4 的列身份。** [v1 Table 3](https://arxiv.org/html/2307.00862v1#S4.T3) CLIP-Large/SNLI-VE：只加 Faster R-CNN 的总体 48.05→48.15、Neutral 25.17→20.97 正确；`All (Generation)` 总体 **50.16**，**52.84 为 `All (GT)`**，不可无条件说是生成端完整组合。Ch23 仍已有覆盖，保分组反例。 |
| 19 · #476 Squeezing | v1 §3 的 stock TFLite 图重写以及顺序驻留、§3 表 1 的 SD2.1/S23/GPU/512² `~7s`。12/15s 是不同引擎/机型或模型；旧 S22 演示不是同工作点。限设备实测点，不外推通用性能；仅报告。 |
| 20 · #668 Budget-Aware Pruning v2 | v1 共享机制不重收；v2 表 2 在共同 β=.50 下 BA²→作者共享配置 FLOPs 0.559→0.412、WikiArt 70.6→75.8，而 Cars 90.8→87.4、S-score 1012→909；实际预算不同，所见训练人口与域相容另验。仅报告。 |
| 21 · #901 Shikra v2 | v1/v2 表 6 的 VQAv2 旧单格 83.3 对 val/dev/std 75.33/77.36/77.51 不可当回归。OK-VQA 53.8→47.16 令相对 50.6 的表内排序翻转，缺同一运行身份，不推模型实际性能变化。仅报告纠错。 |

## 排除校准与漏项

- **先发／重复样本。** #118 SysNoise 的系统前后处理不一致本身与主线相关，但 [MLSys 同稿](https://proceedings.mlsys.org/paper_files/paper/2023/file/842bb98e13307da899490002bf2c693f-Paper-mlsys2023.pdf) 已公开核心三阶段与相同预处理条件，未见窗内可分离增量；建议在排除账具名，不为当窗漏收。#172 MobileViG 的 [CVPR Workshop 表 3](https://openaccess.thecvf.com/content/CVPR2023W/MobileAI/papers/Munir_MobileViG_Graph-Based_Sparse_Attention_for_Mobile_Vision_Applications_CVPRW_2023_paper.pdf#page=6) 确有同设备 CoreML 工作点；#430 Flex-V 的六月议程与 [slides](https://pulp-platform.org/docs/isvlsi2023/flex-v_isvlsi2023.pdf#page=40) 读回 8b4b 精度 69.3→66.0 和结尾 91.5 MAC/cycle，先证同工作点，不将报告日期当附件上传分钟。#211 DF-MPC 的现直链 404，但[作者期刊原件首页的公开索引](https://april.zju.edu.cn/wp-content/papercite-data/pdf/chen2023dfq.pdf#page=1)实读 Elsevier DOI 与 `Available online 26 June 2023`，arXiv 表 1 的 ResNet18 10.78→89.12 对照不重收；不声称本轮直取刊稿全文。#195 Conformer 直接复用原确版及首公开隔离，不补签作者早稿日期。
- **重要 Replace 抽核。** #606 VSA 两版表 17/12 的 A100/V100/显存 1557/679/15.8、1297/595/16.1 非新增；#617 NIPQ [CVPR 附件第 3 页表 6](https://openaccess.thecvf.com/content/CVPR2023/supplemental/Shin_NIPQ_Noise_Proxy-Based_CVPR_2023_supplemental.pdf#page=3)实有 0.284/0.235；#701 两版 Figure 4 重写解释未触动既有流行度/检索口；#830 v3 Fig.11/12 是既有学习率/稀疏方向上的阈值诊断，可记差额，不当新训练机制；#889 MME 核同图两问均对的旧协议不因补两模型改变；#906 表 3 同条件 BERT-Large generic sparse/AVX2 的 54.82/47.64 ms 两版同值；#929 Statler 的关键表无差额，#930 SPAE 的表 4 旧数再现。普通范围抽查 #1 的既有 MLM 增广、#221 的下游聚类三种接法、#458 的写作 UI 模板；不把领域/界面本身升级为训练或执行契约。受限材料仅承认范围隔离，不开原件、不保路径或签技术判断。
- **强漏项 #465 [Active Forgetting v1](https://arxiv.org/html/2307.01163v1#S3)**：确在 07-04 New 榜且未见原排除理由，NeurIPS 正式版在后。预训练时周期性清除 token embedding 并重置相应优化器/调度状态，测试的是之后用新语种词表接入的可适配性，而非遗忘现有语种或线上重置。v1 表 1 受限 5M-token 适配的 XNLI 非英语平均 53.3→62.7；越南语 65.8→62.8、英语原能力 86.1→85.1，另计重置后的完整预训账，不推 AR LLM/所有语种。建议作者在现窗优先复核准入，先比 Ch28 训练状态与 Ch12 词嵌入交接，不按标题占位写 Books。
- **强漏项 #445 [MVDiffusion v1](https://arxiv.org/html/2307.01097v1#S4)**：同榜 New，正式 NeurIPS 版本在后。已知几何下，用相应位置的跨视图注意力并行生成，和逐视图生成后修补不是同一机制。表 4 full system 关/开对应注意力时 panorama 对应像素 PSNR 28.3/31.0，GM-only 10.6/25.6，真图上限对照 37.7；只说明受测像素对应的一致性，不推任意几何或生成 3D 真值。建议作者补定点准入/更早同稿去重及 Ch24/Ch25 既有覆盖对读。
- **次级漏项 #242 [SSP v1](https://arxiv.org/html/2307.00569v1#S6.SS2)**：在窗 New；表 3 分别去主题切分、指代与重建，CAsT-20 NDCG@3 完整 0.526，对照 0.513／0.515／0.512。它改变对话检索训练监督，不同于同日跨任务演示检索；尚需与 Ch76 已有监督及 [ACL Findings 同稿](https://aclanthology.org/2023.findings-acl.837/) 的明确早期公开记录作窄去重（正式卡仅标 2023-07），不先改计数。

后续仅重开两处实稿表列及以上具名漏项，不重跑 21 条或整榜。若作者认为 #465/#445 不入，应拿同一原件的更早公开或可核不采理由闭合；不可把它们并入外部保留来跳过普通待办。§6 不可提前签整日；外部材料与暂停逐项保留。仅本 sidecar 落盘。

## 六处差额回读及非作者整日日签

复核者：Averroes，非报告作者。**整日通过。** 实际回读 [日报](../../05/README.md) 和 [独核差额处理](DISCOVERY.md#独核差额处理)，复用原 19 条不变的入表回执及既有来源/排除判断，不重读这些条目。

- **ProbVLM、UniFine：** 两处正文与来源账一致。ProbVLM 表 1 的 BLIP COCO／FLO image→text 为 0.80／0.50，text→image 为 0.22／0.14；UniFine 表 3 的 `All (Generation)` 是 50.16，`All (GT)` 是 52.84，区域支路的 Neutral 反侧仍保留。
- **#465 Active Forgetting、#242 SSP：** 两个新增原榜 v1 的 07-04 归属及仅报告处置通过。Active Forgetting §3 Algorithm 1／§4.1 的 `K=1000`、embedding 专属优化器与调度重置、骨干继续更新、换词表后冻结骨干且不再重置，与表 1 的低资源 5M-token 增益和英语／越南语反侧一致。SSP 实取五月 README 仅有题名；独立从 07-04 06 UTC 公共事件流确认 `30177089517` 在 `06:02:25Z` 推送主支 `411ff98`，与本窗论文同家族。v1 及 ACL PDF 第 7 页表 3 一致：CAsT-20 的 0.526／0.513／0.515／0.512 是 **MRR**，取代本 sidecar 上轮误称 NDCG@3 的口径；NDCG@3 实为 0.365／0.355／0.351／0.357，表 2 的 CAsT-19 ContQE 0.499 也确高于 SSP 0.480。
- **#445 MVDiffusion：** 独立从 06-29 18 UTC 公共事件流读到 `30099480757` 在 `18:14:50Z` 推送作者主支 `e197b4d`，另两条公开链接事件紧随其后。直接取该 SHA 的 [早稿 PDF](https://raw.githubusercontent.com/Tangshitao/MVDiffusion/e197b4d030abb05a2a090de1884952a538598534/MVDIffusion.pdf)，§4 的对应注意力与三阶段已经出现，第 9 页表 4 的 GM／完整系统 10.6→25.6、28.3→31.0 和 GT 37.7 与当日 v1 一致。关闭的是已证更早的同一采用命题，不宣称全球首次或全文逐字相同。
- **DeepMind：** 06-28 和 07-06 的两个可读回放各抽出 25 张 publication 卡，slug 顺序相同（无末尾换行的 SHA-256 同为 `c795eda7936cc6a67e443726d06b3b1bb7f4d89956237b828aa7c5203f217381`），日期为 05-29 至 01-25 降序，两页都有下一页入口。只确认恢复的首屏无 07-04，不称全目录或日级 RSS 已恢复；原有外部保留不因此获证。

当前 23 个家族（16 篇新论文、1 项独立制品、6 项重要修订）的证据和不写书处置均已覆盖，无 Books 实际写入或 POST 待办。外部缺件和授权暂停已按原条件隔离；本窗无剩余可执行项，日报 §6 与状态可据此同步关闭。
