# 2023-04-06 Daily：北京 04-05 首批校准交接

- [当日 arXiv 官方 CS 日榜 01:00:43Z](https://web.archive.org/web/20230405010043id_/https://arxiv.org/list/cs/new)原页确写 Wed 5 Apr；1–598 一页，New 1–338、Cross 339–403、Replace 404–598，缓存 `20230405.arxiv.20230405010043.html.gz` 解压 SHA-256 `8913d57471a30cfa358465adcd23bb369f0f925a6e782feec4d03dbfe9931867`。北京本窗为 UTC 04-04 16:00 到 04-05 16:00（右端不含），不按投稿日期分配。主题限定在训练/执行、LLM 生成/对齐、评测、检索及多模态生成/表示；安全边界不展开。
- [DataCite 辅助查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-04-04T16%3A00%3A00Z+TO+2023-04-05T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)缓存 1,223 条/5 页；跨档身份线索，不代公告或修订范围。[Google Research Atom 日窗](https://blog.research.google/feeds/posts/default?published-min=2023-04-04T16%3A00%3A00Z&published-max=2023-04-05T16%3A00%3A00Z&max-results=50)本地原文零 entry，不代 Google Pubs/DeepMind。
- [OpenAI News RSS](https://openai.com/news/rss.xml)当窗 1 条：[Our approach to AI safety](https://openai.com/index/our-approach-to-ai-safety/)，原 pubDate 2023-04-05 07:00:00 GMT（北京 15:00）。官方主题是发布前测试、部署反馈、隐私和可靠性总体做法；当前未看出本窗新的可检验组件/评估或版本变更，不采用绝对安全主张，也不收集潜在有害案例。该来源的 Research 取数范围未闭。
- [Meta SAM 公告](https://ai.meta.com/blog/segment-anything-foundation-model-image-segmentation/)与 [SA-1B 卡](https://ai.meta.com/datasets/segment-anything/)均标日期 Apr 5，Meta 原文明确发布模型和数据；日期精度本身不足。已经另从公开 Git 原件锁定北京 04-05 发布的确切工件，见下节；不从下一期 arXiv 倒推。

## 首批完整题摘待独立校准

| 材料 | 建议与核验边界 |
| --- | --- |
| New #48 [Empirical Design in Reinforcement Learning](https://arxiv.org/abs/2304.01315v1) | 目前倾向拟入选，PLATFORM-EVALUATION-SYSTEM；不是因指南大而准入，需核其中是否有定量反证改变算法比较（多模型/多环境和调参机会），否则记综述。 |
| New #68 [Pythia](https://arxiv.org/abs/2304.01373v1) | 拟入选，TRAIN-PRETRAINING：固定训练数据顺序、多个规模、发布精确 dataloader/密集 checkpoints 作为可比控制；先核早期模型公开与本窗精确论文的新增分析，不能把先前已放出的 artifact 重算首发。 |
| New #117 [Blockwise Compression](https://arxiv.org/abs/2304.01483v1) | 拟入选，INFER-TENSORRT-LLM：把模型低比特校验从权重线性层扩到非线性、中间值和不同块；需核精度范围、完整执行是否实测及 GLUE 局部对照。 |
| New #135 [Text-Conditioned Sampling](https://arxiv.org/abs/2304.01515v1) | 拟入选，MULTIMODAL-GENERATIVE-PARADIGMS：并行 masked 解码分别改变待提交 token 的语义选择和空间组内路径；需照原模型配置区分新 selector 费和采样时长。 |
| New #168 [Unsupervised Improvement of Factual Knowledge](https://arxiv.org/abs/2304.01597v1) | 拟入选，TRAIN-PRETRAINING：按信息量改 MLM 监督位置，检验闭卷事实质量而非凭高频 token 平均 loss。需核预算、数据与目标的可比性，不能移植到所有 decoder。 |
| New #251 [Verifiable and Reproducible Human Evaluation for Text-to-Image](https://arxiv.org/abs/2304.01816v1) | 拟入选，PLATFORM-EVALUATION-SYSTEM：除查文档不全，主张自动代理与人类维度有直接分歧；核 pilot 的任务/评审人口、协议重现与有限外推。 |
| New #287 [REFINER](https://arxiv.org/abs/2304.01904v1) | 拟入选，AGENT-REFLECTION：由独立 critic 指出可局部修正的中间推理，需分别比较人工换 critic、固定同 reasoner 的无修正路径与额外迭代费；不能把步骤评分当忠实推理。 |
| New #297 [Strong Baselines for Parameter Efficient Few-Shot Fine-tuning](https://arxiv.org/abs/2304.01917v1) | 拟入选，TRAIN-LORA：同 ViT 预训、任务和微调条件下只动 LayerNorm 也是有竞争力的基线；待核容量/预算而非从 PEFT 框架名推胜负。 |
| New #322 [XTR](https://arxiv.org/abs/2304.01982v1) | 拟入选，AGENT-RAG：既学 first-stage 取回哪些文档 token，又尝试不读回原文档所有向量即可打分；核粗候选 recall、查索引和端到端成本，不把单阶段评分节省当总检索速度。 |
| New #262 [Summary of ChatGPT/GPT-4 Research](https://arxiv.org/abs/2304.01852v1) | 代表性排除：194 篇趋势、词云和应用分类不提供新增机制、已证失效条件或直接性能反证。 |
| New #303 [LLM-Adapters](https://arxiv.org/abs/2304.01933v1) | 代表性待排除：整合已有组件，摘要里的 7B 适配模型对比 175B zero-shot 混了微调权限/规模/推理条件；仅在原文有同条件 adapter 形态或开销的具体新反证时改判。 |

恢复：先独立校准此表，再读 exact 版必要实证；其余机构、相关 Replacement 与普通长文候选还在入口。禁止读取或采用可用于从安全限制之外实施进攻、复现攻击和其他受限路径的内容，不把范围外未读当证据审阅。

## 机构源实取与 SAM 公开校准

- **拟独立准入 Meta Segment Anything（官方公开工件，2023-04-05 BJT）**：实取 [GHArchive 04-05 13Z](https://data.gharchive.org/2023-04-05-13.json.gz)，`facebookresearch/segment-anything` 公共 `WatchEvent 28221824202` 已在 `13:03:10Z`，限定仓在本窗可见；可绑定代码和发行说明的 `PushEvent 28222107583` 是 `public=true`、`refs/heads/main`、`13:13:20Z`（北京 21:13:20）、head `b47d02d68c308672751be29742fcef02a86e2f02`。仓创建时间和前一 commit 时间都不当作公开。早于纸本 arXiv 次日批次，只把该事件当可证的当日公开工件，不声称全球第一秒或后续完整论文实验已公开。
- 在该推送的实际版本读 [README 原件](https://api.github.com/repos/facebookresearch/segment-anything/contents/README.md?ref=b47d02d68c308672751be29742fcef02a86e2f02)（GitHub API base64 解码原文）和 [predictor.py](https://github.com/facebookresearch/segment-anything/blob/b47d02d68c308672751be29742fcef02a86e2f02/segment_anything/predictor.py#L78)：说明公开点/框提示，列 checkpoint、SA-1B 入口和自动掩码；`set_torch_image` 缓存图像编码，`predict_torch` 用提示编码与 mask decoder 消费，歧义可返多个掩码而不是认定唯一真值。拟 `MULTIMODAL-REPRESENTATION`，采用固定图像资产复用与不同提示/掩码质量分责；须核实际 Ch23 已有 SAM 段，不因首发增加资料堆积。未运行或下载权重/数据，无任意对象、真实场景部署或放大 zero-shot 的承诺。下一日报 New #225 `2304.02643v1` 只检查是否有可独立区分的新披露，不重列本次公开工件。
- Ch23 预比对（未写书）：[从主干表示到密集空间输出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)已承载原图位置、任务条件、空间读出；后文同图多问也已有其他模型的缓存身份。具名拟议差额在于同一 predictor 的**换图失效与同图返回多个竞争掩码**，而不只是“主干与 dense head 分开”。拟放在该小节首段之后、`#### 网格读出与直接像素接口` 之前；若独立核明后续段已同证据承载这一组合，则改已有覆盖，不占写锁。

  > 若交互分割允许在一张图上反复点选或改框，可以先编码图像，再由每次的提示与轻量读出共同决定掩码。[SAM 的公开 predictor](https://github.com/facebookresearch/segment-anything/blob/b47d02d68c308672751be29742fcef02a86e2f02/segment_anything/predictor.py#L63)在设置新图时清掉旧表示并保存输入与原图尺寸；后续预测读取这份固定表示，并可把上一轮的低分辨率掩码作为一个新提示，而不是直接把上轮输出当作图像事实。单点歧义可返回多个候选及预测质量，分数不是真实 IoU，选出一个也不说明目标唯一。预处理、图像与模型版本、坐标映射及提示历史应与缓存绑定；换图后重编码，同图仍支付每次提示读出、候选选择与独立质量回归。 <!-- source-family:SF-2023-META-SEGMENT-ANYTHING -->
- OpenAI [05:45:55Z 同期 Research index](https://web.archive.org/web/20230405054555id_/https://openai.com/research)实读 20 张原始带日卡片，最新 03-17、GPT-4 03-14，没有北京 04-05 期题录。RSS 本日有 1 项，标准化日界与 Research 分开。Meta [06:55:23Z 同期旧 Publications](https://web.archive.org/web/20230405065523id_/https://research.facebook.com/publications/)实际首屏 7 个 `Paper` 卡，页面标的发表日为 05-05 至 06-19，晚于抓取，不能当真实当日发布也不能证明其他内容没有更早出现；以具体项目原件定日。[Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-04T00:00:00&before=2023-04-06T23:59:59&per_page=100&_fields=link,date_gmt,title)共两项，窗内仅 04-05 08:06:47Z 的选举政策说明，非训练/系统技术贡献。
- 精确 CDX 查询 `from=20230404160000&to=20230405155959&output=json&filter=statuscode:200&limit=6`：上两份官方 Research 档有实体回读；Anthropic Research、Google Pubs、DeepMind Research、Qwen、DeepSeek、Kimi、Z.ai、ERNIE 和 MiniMax 中英共十个入口实际重试后 HTTP 200 `[]`。Seed 年档四组 11/0/0/0 无续页，本窗 PublishDate 0。ChatGLM 与 ERNIE 捕获 Git 图以 committer epoch `[1680624000,1680710400)` 实查均 0；不是无对外发布证明。混元暂停且不访问替代。Google Atom 本窗 0，只覆盖博客。

## Pythia 同家族早期材料

[EleutherAI 2023-03-27 精确 README](https://github.com/EleutherAI/pythia/blob/ad7ae75c495be8b2ffdbe5dc5c9f1f5c700cf599/README.md)已记八种尺寸、两类语料、相同数据顺序、143 个 checkpoint 和数据索引映射；[HF 70M deduped 模型](https://huggingface.co/api/models/EleutherAI/pythia-70m-deduped)与[数据索引仓元数据](https://huggingface.co/api/datasets/EleutherAI/pythia_pile_idxmaps)的 createdAt 分别是 UTC 02-13 与 01-02，仅作早期工件线索，不改发布日期、不把已知套件冒作本次新增。拟把 04-05 原榜 v1 的新增证据限定到 [§3.3 跨尺度、跨训练阶段的词频关联对照](https://arxiv.org/html/2304.01373v1#S3.SS3)：同一顺序和曝光控制便于观察何时出现相关性，不由词频相关推出任意事实被记住或所有架构存在同尺度阈值。等非作者用精确版本核此实际贡献；已公开套件不另计首发。

- 日期与实际差额：[旧小时事件](https://data.gharchive.org/2023-03-27-19.json.gz)有 `PullRequestEvent 28011914188`（03-27 19:16:50Z）；[PR #80 原件](https://api.github.com/repos/EleutherAI/pythia/pulls/80)的 head 即上述精确版本，04-04 22:05:44Z 才合并，不把合并日当首次可见。当窗 [04-04 22Z 原包](https://data.gharchive.org/2023-04-04-22.json.gz)公共 `main` 三次更新：`28206579274`（22:02:18Z，删 README 中未交付的实验计划），`28206633861`（22:05:45Z，合并结果目录重排；查看 API 返回的代表性旧 JSON 重命名，不据截断的文件列表推断全量内容相同），`28206856309`（22:20:24Z，见 [5f553e7→04b0071](https://github.com/EleutherAI/pythia/compare/5f553e70d65fb600a21512a381ee267ad3c18858...04b0071969e750c1213fa1f75844be2de0d52d25)）：README 追记 **April 3** 的重训。实质变更有统一 2M token batch、补初始及早期 checkpoint、统一 LR 下限、切换 Flash Attention 与 1B 的 BF16；`10%` 是相对最高 LR，不是所有尺寸同一绝对 LR。[HF 1B main](https://huggingface.co/api/models/EleutherAI/pythia-1b/commits/main)和 [step143000](https://huggingface.co/api/models/EleutherAI/pythia-1b/commits/step143000)列 04-03 19:16Z 左右的上传提交，换日后在北京 04-04；提交仅近界，当前访问不替历史公共可用性证明。该记录足以确认**当天公开的版本说明**，不作权重当日首发，也不把多项同时变化当成精度变化的因果对照。拟将其并入原榜 Pythia 一项的版本身份边界，不单列公推为新算法。
- §3.3 原文分别是 deduplicated suite 的有界加法/乘法与 4-shot TriviaQA（对样本已见过的累积前缀计词频）。Figures 4–5 / Appendix C.2 Table 5 显示按 checkpoint 及规模分项会改变关联表现；小模型后期在所测算术仍很弱，乘法 top/bottom 频次差随训练变化。采用检查条件而非作者“所有混杂已消除”的强表述：LR、尺寸及任务并未随机化到能单独证明词频的全部因果。实际 Ch28 `即使固定任务族，也不应把所有行为当成同一条学习曲线` 已解释多 checkpoint 的分项行为；是否缺词频必须绑定真实曝光前缀，等证据独立通过再定，不持 Ch28 写锁。

## 界线补读与补充准入

- #48 [Empirical Design exact-v1](https://arxiv.org/html/2304.01315v1#S2)不只给出清单。§2.2–2.3 实际跑相同 ESARSA 网格迷宫的不同 trial 得到不同轨迹，§3.2 特意区分近最优超参和可实际获得的调参资源。拟采用基于真实有限实例的比较协议纠正，不把它作为新的 RL 算法、实机证据或所有建议均经定量验证。仅使用普通 toy 控制任务。
- #303 [LLM-Adapters exact-v1 §3.3–3.4](https://arxiv.org/html/2304.01933v1#S3.SS4)并非只有“7B 微调 vs 175B zero-shot”：同款 LLaMA-7B、BLOOM-7.1B 或 GPT-J-6B 的多个 adapter 有明确 bottleneck/rank、双 3090 与同任务对照。作者只说预算大致匹配，插入位置和容量仍有混杂。拟定点核同骨干是够改变 adapter 选择的实测边界，还是现有组合的排序；跨 175B 条目不作等权限或等预算证据。在非作者确认前未入表。
- #251 [人评 exact-v1 §5.1–5.3](https://arxiv.org/html/2304.01816v1#S5)实际有 COCO/DrawBench/PartiPrompts 不同标注人口及样本量。Table 3 同批输出上，FID 排名与人工 fidelity 反向，CLIPScore 更高不等人评 alignment 更好；在困难 prompts 人评一致性也明显下降（如 DrawBench fidelity α=0.13，对 COCO 0.41）。拟采用参照分维与样本支持，不推广成自动指标无用、固定 100 prompt 门槛或人类标签真值。

以下完整题摘取同一真实日榜。优先当前机制和可比较控制，不按摘要采 arXiv 号即计为候选：

| 条目 | 拟校准的最小命题 |
| --- | --- |
| [#22 Online Distillation with Cyclic Domain Shifts](https://arxiv.org/abs/2304.01239v1) | 拟入选，仅普通循环域适配：在缓慢教师/在线学生的设置中同时记录新域与再次出现的旧域，核真实计算与记忆开销、同课表对照，不采用监控或真实驾驶结论。 |
| [#34 X-TIME](https://arxiv.org/abs/2304.01285v1) | 拟入选，树模型的阈值映射到内容寻址存储与网络的实际可行约束；先判 16 nm 是设计评估还是实测，再对照相同模型与输入，不照录作者数量级。 |
| [#40 XSGD / Prompt alignment](https://arxiv.org/abs/2304.01295v1) | 拟入选，解耦对话 prompt 对齐与 NLI 形式标签分类；需看翻译语料、目标语验证及少样本预算，不把机器翻译语料当自然多语质量。 |
| [#106 AMG](https://arxiv.org/abs/2304.01452v1) | 拟入选范围只限普适模型计算：分别裁剪 head 参数和运行时 K/V token，核同模型对照和 FLOPs/实际硬件差异；个人身份追踪不作应用建议。 |
| [#107 Imbalanced VLM](https://arxiv.org/abs/2304.01457v1) / [#256 Learning to Name Classes](https://arxiv.org/abs/2304.01830v1) | 分开拟入选：前者以轻 decoder 解决类别 scale 的支持，并核多数/少数分项；后者用图像监督学习类词而冻结骨干，须分清调过的类别与真未见类。 |
| [#126 SLPerf](https://arxiv.org/abs/2304.01502v1) | 拟入选为比较设计：同预算下标签所在阶段、切分层/聚合路径是否改变时延或收敛。隐私风险不作为方案，材料若仅统一 API 即降为排除。 |
| [#150 GAP](https://arxiv.org/abs/2304.01552v1) / [Cross Feedback Alignment](https://arxiv.org/abs/2304.01406v1) | 分开拟入选：任务参数改变内循环预条件方向，限证明和常规 few-shot；另一篇把反馈的目标信息与主反传梯度分开，核理论理想范围和替代反向通道实证，不讨论生物工程。 |
| [#299 Slavic ICL](https://arxiv.org/abs/2304.01922v1) / [#313 AToMiC](https://arxiv.org/abs/2304.01961v1) | 分开拟入选：多语与单任务不同适配授权，优先核同语种的控制；图文检索候选从 caption 对扩到文章语境，核对其是否确实改变相关性测量，而非只介绍数据规模。 |
| [#315 PromptAid](https://arxiv.org/abs/2304.01964v1) | 代表性排除倾向：普通提示变体、多视图对照、选择示例有用，但摘要以可用性和界面效果为中心；只有新实验证明普通任务的可用性以外边界才回看。不开攻击、越权或自动化 fuzzing 内容。 |

## 本窗重点替换的原件差额

以下事件以同一 04-05 原榜 Replace 原位和相应确版锚定；版本史的提交时钟只筛选要比较的相邻版本。未审不相关主题全文，不把 195 条替换当逐项任务。

| 原位／两版 | 拟独立校准的差额与边界 |
| --- | --- |
| #410 [字典探针 v1](https://arxiv.org/html/2103.15949v1) → [v2](https://arxiv.org/html/2103.15949v2) | 暂不入选。两版 BERT 冻结下的共享非负稀疏字典、层间激活读出和 POS 可读性是同一结果（单 factor 96.5 F1、微调探针 96.3）。只核这一普通可读性比较，不从内容可读推因果，也不读不采用绕过类示例。 |
| #444 [ALBA v1](https://arxiv.org/html/2204.02352v1) → [v2 §5](https://arxiv.org/html/2204.02352v2#S5) | 拟重要修订。v1 已比较同步/异步的建模直觉并有稳定性、扩缩容与能耗优化；v2 明确加有限服务台的同步/异步模拟，含全冷启动的意外峰值反例。只支持在该到达、冷启动和请求可继续派发假设下比较延迟；不是 K8s、LLM 批调度、GPU 就绪或线上 SLO 的实测。 |
| #459 [MENLI v2](https://arxiv.org/html/2208.07316v2) → [v3](https://arxiv.org/html/2208.07316v3)；#520 [DIFFormer v2](https://arxiv.org/html/2301.09474v2) → [v3](https://arxiv.org/html/2301.09474v3)；#525 [Policy Expansion v1](https://arxiv.org/html/2302.00935v1) → [v2](https://arxiv.org/html/2302.00935v2) | 不重列。MENLI 核相同 NLI 评价用法与主表，改动集中在文字；DIFFormer 界内标题、主段与表无证据改变核；Policy Expansion 仍同 IQL/离线缓存、策略熵及受测仿真，基线解释措辞有变，未见新对照。保留源身份，不称所有附件逐字一致。 |
| #502 [MP-DocVQA v1](https://arxiv.org/html/2212.05935v1) → [v2 §§1–3](https://arxiv.org/html/2212.05935v2) | 拟重要纠错。v1 46K 问题、约 6K 文档但称 60K 页图，v2 报 48K 页图，并把「将公开」换为 [GitHub 公众入口](https://github.com/rubenpt91/MP-DocVQA-Framework)和 [DocVQA 门户](https://rrc.cvc.uab.es/?ch=17) 的代码/权重可用说明。修复资料身份与页图分母，不能仅据论文改字推断删除了哪些页、重划测试样本、性能改变或工件首发精确日。 |
| #511 [EMO v2](https://arxiv.org/html/2301.01146v2) → [v3 §2–3](https://arxiv.org/html/2301.01146v3) | 拟重要修订。窗口注意力与深度卷积组件消融两版同为 73.5/76.6/77.6/78.4 top-1；v3 新增把两种 operator 平行置于半通道的对照，约同参数 EMO-5M 得 78.1 对 78.4、964M 对 903M FLOPs，作者同时报较低吞吐。并联和串联不是只换执行顺序，宽度/配置也改变，不授普遍的并行劣势或端侧时延保证。 |
| #528 [Latent Diffusion Prior v1](https://arxiv.org/html/2302.08510v1) → [v2 §§4–5](https://arxiv.org/html/2302.08510v2) | 拟重要修订。v2 增逐应用固定 SD 版本、153 prompt 的 CLIP-R 代理及去成分对照；同 Latent NeRF 支路 CLIP-B/32 报告 29.8→35.1，B/16 从 37.7→39.4，不能由图文匹配认证多视图真实几何。最终只采对应实现上下文的对照，不拼合不同版本/渲染器或推全部质量。 |
| #564 [CXL v1](https://arxiv.org/html/2303.15375v1) → [v2 §4](https://arxiv.org/html/2303.15375v2) | 拟缩窄为测量口径纠错，待独核是否入表。不重复测试基础：v1 与 v2 已有本地 DDR5/CXL 比较；v2 把远端一通道加载对本地的区间上界 2.7 改为 2.5，并删除写入路径差一个 2.6× 的数字，保定性差别。文本删除不是新优势，只有明确引用受影响旧比例才采用这一纠正；不推所有 CXL 序列或端到端带宽。 |
| #577 [oBERTa v1](https://arxiv.org/html/2303.17612v1) → [v2 §§3–4](https://arxiv.org/html/2303.17612v2) | 不重列上一日报的首版。两种剪枝时点实际对照、上游 No-KD 的 GMP/OBS 88.34/87.72 F1 及冻结实验关键行均仍在，章节和局限文字重排。不因缩短摘要或移小节认定新的下游约束，也不把宣传倍率回填上一日。 |

作者恢复点：SAM 主线公开定日证据已闭；首批、补充首版及本表待独立校准。Baize #598 只留具名门槛：如要核 v2，先区分普通生成监督与 04-04 窗的正式文档，不能从版本号、仓创建日或不相关应用推新贡献。没有 Books 写入。

## 首批确版正文证据

此处是作者已读的方法、评价和反侧；候选资格与 Books 独立判断不随落盘自动通过。SAM 的代码证据与 Pythia 的训练前缀证据见上文，不重复注册家族。

| 原位与确版 | 可验证命题、受测条件和反证 |
| --- | --- |
| #48 [Empirical Design §§2.1–2.7、3.2–3.3](https://arxiv.org/html/2304.01315v1#S3.SS2) | 在给定 ESARSA 与迷宫、固定环境交互预算下，分种子查看轨迹分布，比把单条回报或均值当普遍结果多保一层证据。§3.2 说明调参后用新 seeds 复测，估计的是被选配置而非“所有配置真正的最大均值”，且没有复测调参选到哪一档的波动；必要时重复整个搜索，再单列部署可负担预算。没有证明通用的最小种子数或算法速度，不借其他研究的动物结果作本稿控制。Ch66 层面先比较现有评价人口与选择偏差段，未提写书。 |
| #117 [Blockwise Compression §§3.1–3.4、Tables 2–3](https://arxiv.org/html/2304.01483v1#S3.SS3.SSS3) | BERT-base 上嵌入、bias、中间张量与 Softmax/LayerNorm/GELU 可有不同位宽；只量化 embedding/FFN 的 INT8/FP32 行与 FQ-BERT 的全低位不能混比。MNLI-m FP32 83.61、INT8 82.14、INT4/8 80.08；FP8 在四个报表值与基线一致，不证明位级等价。**实现保留项：** §3.3.3 处理超表域的文字公式 `sqrt(x+y)=sqrt(x)*sqrt(y)` 对 `x=y=1` 即错；正文没有足以独立核该路径的版本实现或运行 trace。可采用不同算子分开验的配置/局部测量，不采用越界 recipe、LayerNorm 正确或服务提速。要恢复该主张需修订、确版实现和跨表边界的误差对照；不拟进 Ch49。 |
| #135 [TCTS §§3.1–3.2、Tables 5–6](https://arxiv.org/html/2304.01515v1#S4.SS5) | 随机撤销已填 token 使早期条件可调整；学习的匹配分选取更值得返工的位置，FAS 再按空间频率异质设置保持权重，不是单纯缩步。同底座 25 步相邻消融 TCTS→TCTS+FAS 的 FID-30K 16.69→15.39、MID-L 27.82→27.79，不是每个指标都改善。Table 6 的 16 步 TCTS+FAS 对 50 步 Uniform 报相对时间 0.45，选择器自身每步仍加计算；先读作同作者局部时延—质量工作点，硬件/并发及完整请求无统一结论。Ch24 不以缩步数字代生成准确性。 |
| #168 [Factual Knowledge §§3、4.1–4.4、Tables 1–2](https://arxiv.org/html/2304.01597v1#S4) | BERT 型 Wiki 预训分别控制改变 whole-word 遮盖与错误权重，用相同 corpus/tokenizer、4 V100、总 batch 128、十 epoch；共现统计约 2h/11 GB。LAMA TREx MRR 为均匀 `0.578`、只加权 `0.592`、只改遮盖 `0.616`、两者 `0.625`；CoLA 两者 `28.93` 低于均匀 `31.06`。可比较策略但平均可变遮盖 `19%`，不把监督位置效果写成排除了训练 target 人口/密度，也不推 decoder-only、无训练外记忆或发布事实准确。 |
| #251 [T2I 人评 §§4–5.3](https://arxiv.org/html/2304.01816v1#S5) | 勘正上文的 Table 3 引用：**印出的 COCO 表是 Table 2**（叙述交叉引用写 Table 3），DrawBench/PartiPrompts 人评才是 Table 3。COCO 同批模型 CogView2/SD 的 FID 是 `29.57/32.19`，人评 fidelity 却 `2.19/3.09`；LAFITE 的 CLIPScore `0.82` 高于 SD `0.78`，人评 alignment `3.73/4.35`。COCO `1,000` captions、15,000 annotations、148 人，DrawBench `200` prompts、2,400 annotations、40 人；fidelity α `0.41/0.13`。500 次重抽的样本量结论只限这批模型和 prompt，不作 100 条统一门槛或人评是真值的结论。 |
| #287 [REFINER §§3.1–3.2、5–6.1](https://arxiv.org/html/2304.01904v1#S5) | 用合成局部错误训练 critic 输出错误类型/提示，训练阶段 oracle 与部署模型分开。普通 MWP 方程 EM 中完整 base `47.2`、同 generator 推理不读 critic `39.8`；oracle 多 3 轮报 `66.0`，不能视作等预算。GPT-3.5+CoT 受同一 critic 的答案准确 `63.5→66.4`，但 §6.1 在 SVAMP 替换为高噪声反馈能损害结果。不能由中间文本匹配签发忠实推理；需计生成/反馈增量成本及任务限定。Ch80 的修订提案与独立验收分权已写，不将此局部证据宣称为新 authority。 |
| #297 [Strong Baselines §§5.1–5.2、6.2–6.5](https://arxiv.org/html/2304.01917v1#S6.SS5) | LN-Tune 只动归一仿射，AttnScale 则学习 softmax 前的可训练逐位置/头比例并保 eTT 的 DRA。Table 2 matched ViT-S(DINO) 的 full／LN-Tune／AttnScale `63.1/67.8/67.2`，DeiT `66.6/68.8/67.1`；不能与 Table 1 不同骨干域均合并。Fig. 7 大隔域只调尾部有约十点的受限反退；§6.5 各方法中仍穿过主干反传的墙钟仅约 `1.3–1.9×`，另支 Ladder `3.3×` 但质量不同。参数、激活、全部更新和固定预算的泛化是不同验收条件，不把“只动 LN”当通用默认。 |
| #303 [LLM-Adapters §§3.3–3.4、Table 1](https://arxiv.org/html/2304.01933v1#S3.SS3) | 有效的反向排序：平均 LLaMA-7B LoRA `59.0` 对 S-Adapterp `53.9`，BLOOM-7.1B 则 `26.5` 对 `38.1`，所以不能给跨骨干的统一 adapter 排位。参与训练参数并不配平（例如 LLaMA 4.2M 对 200M），主报告只说近似匹配算力，2×3090 的共同条件不证明同费用。建议独核这一窄评价证据是否入表；若收，也不取 7B 微调 vs 175B zero-shot 的规模结论、不新增方法。 |
| #322 [XTR §§3.1–3.3、5.1–5.3、Table 7](https://arxiv.org/html/2304.01982v1#S5.SS2) | 把首阶段 top-k token 选择写进训练，使文档可由已取回 token 评分；缺查询 token 时用该 query 列的第 k′ 名相似度估补，换这个 scorer 而不改训练并不等价。以相同替代 scorer、MS MARCO dev 比较，top-k′ 估补的 T5-ColBERT vs XTR 是 MRR@10 `27.7/37.4`、R@1000 `91.8/98.0`；XTR 不估补为 `22.6/88.7`。`4000×` 只来自 scoring FLOPs 估算，不含 query encoding、近邻搜索和向量搬运的实测。Ch76 已有普通多向量成本，后续独核是否保留「召回训练与缺失评分一起配」这个差额，当前无写权。 |

### XTR 的 Ch76 单段写前提案

**已保存，待 POST。** 非作者已通过两处窄 PRE，04-05 的 KALE POST 通过后才写 Ch76。已读回 [Ch23 实际段及前后](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)与 [Ch76 实际段及前后](../../../../../books/part-07-agent/76-rag.md#多向量检索的数据面要避免搬运高精度向量)。以下为写前历史记录；实际材料处置以[日报](../../06/README.md)为准。

唯一 owner `AGENT-RAG`。[多向量检索的数据面要避免搬运高精度向量](../../../../../books/part-07-agent/76-rag.md#多向量检索的数据面要避免搬运高精度向量)首段谈低精度筛候选、高精度 refine，后一段与 TileMaxSim 保持收到候选后的完整 token 归约。拟顺次插在两者之间，解释不回取全部文档向量时如何训练与补缺；随后回到「评分本身仍可避免物化矩阵」的完整评分分支。尚未写书，待分配与独立 PRE。

> 若高精度精排最贵的是回读每篇候选的全部 token 向量，也可先改变什么才算可打分的文档。[XTR v1](https://arxiv.org/html/2304.01982v1#S3)在训练时就让每个 query token 尝试取回最相似的文档 token；在线用实际取回的匹配打分，若某文档没有为对应 query token 返回匹配，就用这次检索的第 k′ 名相似度估补。欠缺的匹配既不是零也不是真实观察，该估计不会把完全没有入围的文档添回来。MS MARCO 同评分器下，重新训练的模型比直接换 scorer 的旧模型更能保住排序；去掉估补也会退。需绑定 token 编码器、候选预算、补分规则与实际索引，比对少数相关 token 被遗漏时的回退，并计全部查询编码、索引、向量访问、评分和原文回读。召回或总预算不合时保留整篇 token 精排，不把阶段运算量的减少当全服务时延、原排序或事实支持的保证。<!-- source-family:SF-2023-ARXIV-2304-01982 -->
