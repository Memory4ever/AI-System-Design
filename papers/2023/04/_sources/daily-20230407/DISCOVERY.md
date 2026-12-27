# 2023-04-07 Daily：北京 04-06 首批准入

- [当日官方榜 04-06 01:00:02Z](https://web.archive.org/web/20230406010002id_/https://arxiv.org/list/cs/new)正文 Thu 6 Apr，1–443 一页，New 1–225、Cross 226–258、Replace 259–443；缓存 `20230406.arxiv.20230406010002.html.gz` 解压 SHA-256 `3d3e44a20136633354c36f790eeed4123596f6a9f2e5d3d8056bebd10be22485`。记录北京 04-06 前一完整自然日对应的资料身份，不用提交字段作为公告时刻。New #225 [SAM](https://arxiv.org/abs/2304.02643v1)明确属本日 arXiv，若机构更早公开同件，只记适当的论文公告、模型/数据发布事件及重复边界，不跨日重列同一贡献。
- [DataCite 本窗辅助](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-04-05T16%3A00%3A00Z+TO+2023-04-06T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)核 629 条/3 页。精确 DOI 必要另取 client 关系；不会用 bulk 恢复 Replace。[Google 原 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-05T16%3A00%3A00Z&published-max=2023-04-06T16%3A00%3A00Z&max-results=50)无 entry；[OpenAI News](https://openai.com/news/rss.xml)在共用 1,492 项原件内按 pubDate 转北京当窗也未见命中，仅此切片。其他机构待核，不扩至周频或混元。

## 已读完整题摘的首批校准

只筛选训练宽深尺度、视觉/视频预训与生成、模型核心机制、具身控制/世界状态和搜索模型；不把学科宽榜变成逐项队列。下列为首次准入提案：

| 原件 | 贡献与核验 |
| --- | --- |
| New #7 [Effective Theory of Transformers at Initialization](https://arxiv.org/abs/2304.02034v1) | 拟入选，MODEL-TRANSFORMER-LAYER：初始化信号的宽深依赖限制超参可迁移性，待核近似假设、架构、前后向与实测校验。 |
| New #19 [Self-supervised Multimodal Representation without Aligned Video and Text](https://arxiv.org/abs/2304.02080v1) | 拟入选，MULTIMODAL-REPRESENTATION：以图像 caption teacher 替代同视频 ASR 伪对齐，分开真实视频观测与派生语言；比较 ASR 和联合图像/视频预训练，不把“不需要原生平行语料”变成无对齐监督。 |
| New #73 [Dynamic Attention Maintenance](https://arxiv.org/abs/2304.02207v1) | 拟入选，MODEL-SELF-ATTENTION：点更新 K/V、单元素 query 的动态问题给出更新与查询取舍；核假设和下界范围，不解释成追加整 token 的 KV cache 性能下界或 GPU 测量。 |
| New #88 [Ericson](https://arxiv.org/abs/2304.02233v1) | 待校准，AGENT-RAG：真实交互中查询改写、默认追问、主动推荐的失败边界可能有用；若原证据只是非受控满意相关及已有组件拼装，收为排除，不用人数推因果。 |
| New #95 [ERRA](https://arxiv.org/abs/2304.02251v1) | 拟入选，MULTIMODAL-EMBODIED-VLA：粗粒度推理消费执行观测再产生行动语言，细控制器只执行当前技能；核反馈和不馈回的对照、任务与语言 held-out，试验不能当真实安全许可。 |
| New #113 [Efficient Deduplication and Leakage Detection](https://arxiv.org/abs/2304.02296v1) | 待校准，TRAIN-DATA：领域是遥感而非本项目应用；仅在原文有可复用的泄漏反证或精确/近似去重条件时准入。感知近似匹配不等精确重复，需核训练与验证分母、方法偏差。 |
| New #193 [BESO](https://arxiv.org/abs/2304.02532v1) | 拟入选，MULTIMODAL-EMBODIED-VLA：目标条件动作生成把 score 训练与 sampler 分开，控制外层去噪预算；核相同策略/仿真设置的质量与步骤，不外推安全或实时闭环墙钟。 |
| New #212 [Generative Novel View Synthesis](https://arxiv.org/abs/2304.02602v1) | 拟入选，MULTIMODAL-GENERATIVE-PARADIGMS：二维去噪引入共享 3D latent 特征容量以约束视角，比较合理生成与真实可测三维；保持单图不可见面不确定。 |
| New #223 [ENTL](https://arxiv.org/abs/2304.02639v1) | 拟入选，MULTIMODAL-WORLD-MODELS：把条件未来预测、定位和模仿接给同一 encoder；同场景小数据结果不认证因果环境动力学或真实动作。 |
| New #225 [Segment Anything](https://arxiv.org/abs/2304.02643v1) | 该家族的公开实现先在北京 04-05 获证，本日只检查论文版新增可独立采用的差额，不重列首发。 |
| New #1 [Arithmetic tasks](https://arxiv.org/abs/2304.02015v1) | 代表性待排除：摘要只列 401 题及不同模型分析，没有已知结果改变算术/推理的解释；只有原文出现实质错误机制或比较盲点才改判。 |

恢复：对上表校准后投入精确 v1 证据。其他题摘、相关版本、机构原件尚未收口；明确范围外条目不写启用细节。

## 本窗机构与同家族材料

- 统一以 UTC `from=20230405160000&to=20230406155959&output=json&filter=statuscode:200&limit=6` 查询精确入口。OpenAI Research 有 04:49:27Z 和 09:38:12Z 两条同 CDX digest `7SZ5Q2JFUZDFPZAPHYCPGGX6BAEGGDY7`，实取前者解压读到 20 张卡、最新 03-17（03-14 GPT-4 次之）；当日 News RSS 转北京时间仍 0。其余共十一端点，Anthropic Research、Google Pubs、DeepMind Research、旧 FAIR Publications、Qwen、DeepSeek、Kimi、Z.ai、ERNIE 和中英 MiniMax 均 HTTP 200 `[]`。不能将同期索引读出推广到全站清单。[Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-05T00:00:00&before=2023-04-07T23:59:59&per_page=100&_fields=link,date_gmt,title)见 1 项选举政策资讯，UTC 04-05 08:06:47，早于本窗。Seed 四切片 11/0/0/0、均无续页，转北京时间本窗 0。混元暂停，不启替代源。
- **SAM 去重**：北京 04-05 已由 [13Z 公共推送](https://data.gharchive.org/2023-04-05-13.json.gz) `28222107583` 定到公开代码和 checkpoint/数据发布说明，见[上一窗原始记录](../daily-20230406/DISCOVERY.md#机构源实取与-sam-公开校准)。对读 [现存机构原文](https://ai.meta.com/blog/segment-anything-foundation-model-image-segmentation/)与 [exact v1 §§2–5、7.6](https://arxiv.org/html/2304.02643v1#S7.SS6)：图像缓存、提示编码、歧义输出以及三阶段数据引擎是同一设计。论文报告自动数据独用相比逐阶段混合在特定平均 mIoU 的成本–质量差，当前只能归 exact v1，不倒填此前 README；官方发布已指向该工作，未有证据表明这是独立于 04-05 公开的另一个新实验事件。保留论文供核比较条件，不重列发布。
- 当窗 `[1680710400,1680796800)` 的正式仓 Git 图实读 ChatGLM 20 项，ERNIE legacy 0。以下三项均以真正的 `public=true`、`THUDM/ChatGLM-6B`、`refs/heads/main` PushEvent 定窗；同一发布家族只拟一个候选，不重复评分。小时下载后半有截断，已解析到可识别的事件对象本身完整，不据后半做漏项/零匹配结论：
  - [07Z 原流](https://data.gharchive.org/2023-04-06-7.json.gz) `28241161681`，UTC 07:16:54 即北京 15:16:54，head [a9fc018](https://github.com/zai-org/ChatGLM-6B/commit/a9fc0184446fba7f4f27addf519fea0b371df83a)。同一逐字 `sentence_bleu` 入口加 `SmoothingFunction().method3`，改变有低阶重叠但缺少较高阶重叠时的度量；ROUGE 仍另作分词，不由 README 表改动认定模型/预测变好。分数跨 scorer 版本不能直接混报，Ch66 已有 scorer/version 绑定。
  - [12Z 原流](https://data.gharchive.org/2023-04-06-12.json.gz) `28248183137`，UTC 12:25:16 即北京 20:25:16，head `83ef59b146e36de6060583124f5ddfcbbcf85bdd`，载荷包含 [5865924](https://github.com/zai-org/ChatGLM-6B/commit/5865924cc61b780d4fdc6c8ec499b38ce87f9280) 和 [1cbe2d1](https://github.com/zai-org/ChatGLM-6B/commit/1cbe2d19814332a8a75b821f7ad4b58e21a4b115)。实际[公共终树](https://github.com/zai-org/ChatGLM-6B/blob/83ef59b146e36de6060583124f5ddfcbbcf85bdd/ptuning/main.py#L140-L205)已移除调试 `exit()`。指定 `history_column` 时旧轮次拼入当前提示，训练仍由当前 answer 产生监督；评测分支内层历史循环重绑外层 `i` 后再读取目标，因此非空历史时存在静态样本配对问题。不能把“能读历史字段”当作所有生成评测已正确或多轮能力提升。未运行真实样本。主 owner 拟 Ch29，需独核训练监督位置和评测分责。
  - [14Z 原流](https://data.gharchive.org/2023-04-06-14.json.gz) `28251775362`，UTC 14:43:21 即北京 22:43:21，head `fd3d40fa9f90194b2fa754d9e0c5ac66ce33b817`，载荷含 [ea682a6](https://github.com/zai-org/ChatGLM-6B/commit/ea682a6f51a43381578d08f0a4cea995c4135cec)。训练原先无条件拼特定 ID 序列，现在由 tokenizer 构造边界并读取 `bos_token_id`。同期 HF [具名参考 tokenizer](https://huggingface.co/THUDM/chatglm-6b/blob/6461061e82ba1556f5748ba530e0a33fcbece3ae/tokenization_chatglm.py#L294-L330)按已有 mask/EOP 条件追加，非无条件旧 ID 序列；倘若输入已含相关特殊标记，不能声明等价。脚本超参另变，未固定 HF revision 或实跑，不能证明泛兼容性或得分增量。

## 补充原榜题摘校准

完整读取以下题摘，只保独立可比较的增量。未看利用、保护绕过或人体高风险实例。

| 条目 | 最窄准入建议 |
| --- | --- |
| [#61 ViT 检测训练策略](https://arxiv.org/abs/2304.02186v1) | 拟核同回归精度下 FP16/FP32 TensorRT 实测边界；没有可比工作点就不把领域特定参数调优入选，不外推真实车载安全。 |
| [#67 CDD-ICM](https://arxiv.org/abs/2304.02192v1) | 拟准入；多轮重绘用上一画面加改动文本，单独评价组合匹配而非只见最终图 FID。查是否有同 CFG、同任务与真实人评，不把增添目标当任务内因果。 |
| [#69 AutoSD](https://arxiv.org/abs/2304.02195v1) | 只拟准入普通功能 bug 修复的“假设/调试观测/补丁”责任分离，需核 20 人、6 bug 的有限实际解释收益；不读、采用可用于漏洞复现、利用或自主进攻的部分。 |
| [#75 Document-level MT](https://arxiv.org/abs/2304.02210v1) 与 [#161 ParroT](https://arxiv.org/abs/2304.02426v1) | 分开拟准入：能解释篇章关系仍可能选择错误译文，比较同任务的解释与对比作答；人评错误标签可作为译文对比条件，检查同数据与 Alpaca 混入的反侧。 |
| [#174 句嵌入随机投影压缩](https://arxiv.org/abs/2304.02481v1) | 拟准入普通 ML 表征存储：随机超平面与二值编码在指定英语/德语分类上验证，需验相同头/任务与实际传输全费，不外推加密、不可逆性或一般语义检索。 |
| [Cross MMVC](https://arxiv.org/abs/2304.02273v1) / [Cross GP 自蒸馏](https://arxiv.org/abs/2304.02641v1) | 分开拟准入：视频残差的稠密/稀疏编码按块选择，显式支付地图开销；GP 传完整后验与重拟合点预测的区别限于文中指定 GP 推导及普通 ML 任务。 |

## 重点替换版本交接

以下以原榜 Replace 位号定窗，配对只看受影响命题。提交履历不作为公开时刻；旧窗口的候选和评分均不迁移。

| 原位、前后版 | 作者拟判断 |
| --- | --- |
| #264 [Undivided Attention v1](https://arxiv.org/html/2012.11881v1) → [v2 §4.4](https://arxiv.org/html/2012.11881v2#S4.SS4) | 拟重要评价修订。v1 已有 BERT 中间块预训保留／微调前删减两种训练差（同 `n=3` SQuAD F1 差 1.52 对 11.44，非本窗新）。v2 增以 EWT 做依存 probe 的 UAS 表，分开句法读出与 QA 分数；新 probe 不能证明中间块完全无因果作用或任一 LLM 可删。 |
| #268 [DSB v4](https://arxiv.org/html/2106.01357v4#S3.SS4) → [v5 §3.4](https://arxiv.org/html/2106.01357v5#S3.SS4) | 拟重要理论修订。v4 对联合迭代的 TV 收敛在对应命题中显式作为假设；v5 命题 5 列为 A1 后的结论，同时仍保正密度与一致性条件，用于把极限识别为目标桥。边缘 KL 渐近不是有误差的神经近似 DSB 的有限步收敛；不可拿连续理想 IPF 推训练算力或成像质量。 |
| #335 [XKD v3](https://arxiv.org/html/2211.13929v3) → [v4 §§4.3–4.4](https://arxiv.org/html/2211.13929v4) | 拟重要对照补充。旧版已有 share-backbone 方案及线性评估的退步，v4 单列 Kinetics-Sound 的音频、画面和联用三项；在同一表联用 XKD 81.2、共享学生 XKD-MAS 78.8，分项也各退，不能从统一模型推出无损。只核既定 K400 预训和线性读出，不给未测域或音乐应用结论。 |
| #343 [Optimus v1](https://arxiv.org/html/2212.01055v1) → [v2](https://arxiv.org/html/2212.01055v2)；#349 [VindLU v1](https://arxiv.org/html/2212.05051v1) → [v2](https://arxiv.org/html/2212.05051v2) | 暂不重列。Optimus 的逐步更新结构、no-state/no-structure 对照及训练需要大量 CPU rollout 仍旧，部分补表移除不能变成更优结果；VindLU 的时序注意与空间-only 同协议平均 +6.3 及任务消融已在 v1，v2 增重述、图表和引用。未宣称两版全部附件等价。 |
| #348 [PIVOT v1](https://arxiv.org/html/2212.04842v1) → [v2 §§3–4](https://arxiv.org/html/2212.04842v2) | 拟术语纠错，只留原始记录待核。v2 的 `PIVOT` 对应 v1 的有 task prompts 的 `PIVOT++`，`PIVOT w/o prompts` 对应旧 `PIVOT`。如 UCF101 10 tasks 两行仍报 93.36 / 94.80，不能只按名字拼成性能变化。原方法、replay 与有限任务反例不重列。 |
| #352 [MAGVIT v1](https://arxiv.org/html/2212.05199v1) → [v2 §3](https://arxiv.org/html/2212.05199v2) | 拟重要复现澄清。阶段二总述从 `visual` 改 `target`，COMMIT 还明确添加「选中位置按 supervoxel 是否含条件像素，填条件 token 或 [MASK]」，并把重建项文字中的 `input` 更正为 `target`。不冒称引入全新掩码方法或官方旧实验错把条件作监督；独核时只验旧数学式是否已固定同一目标，再决定正文是否只需纠正实现读法。 |
| #391 [ODISE v3](https://arxiv.org/html/2303.04803v3) → [v4](https://arxiv.org/html/2303.04803v4)；#420 [MPFER v1](https://arxiv.org/html/2303.18139v1) → [v2](https://arxiv.org/html/2303.18139v2) | 暂不重列。ODISE 确版将补充材料的任务入口写明，默认扩散特征 `t=0`、共享 mask 预测 checkpoint 岗位未变；补材若有独立数值差额才定点重开，不由一句提及充作已核新实证。MPFER 主平面特征合成与相机/噪声对照仍同，变更主要是正文解释与修订引用，不回写 04-04。 |
| #425 [AUDIT v1](https://arxiv.org/html/2304.00830v1) → [v2](https://arxiv.org/html/2304.00830v2)；#433 [X-TIME v1](https://arxiv.org/html/2304.01285v1) → [v2](https://arxiv.org/html/2304.01285v2)；#443 [Diffusion-Wavelet v1](https://arxiv.org/html/2304.01994v1) → [v2](https://arxiv.org/html/2304.01994v2) | 暂不重列。AUDIT 只核非音乐语音/环境声的现有条件和模型对照，v2 为引用与宽泛责任表述，没有新效果或保障。X-TIME、Diffusion-Wavelet 受查主段/表一致，原论文是否准入仍在各自原窗处理，不因残存更版重跑。 |

前述为分批准入与作者确版的历史记录。[整日独立复核](FINAL_INDEPENDENT.md)已核上述各组，Ch17 与 Ch27 判为已有覆盖，不改 Books；仅保留[日报 §5](../../07/README.md#5-缺口与下一步)的外部重开条件。
