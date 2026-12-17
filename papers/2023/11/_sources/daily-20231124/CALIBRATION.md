# 2023-11-24｜非作者独立校准

复核者：本对话独立复核（作者为 Boyle）。对象：[11-24 正文](../../24/README.md)、[发现记录](DISCOVERY.md)、[父子版本](REVISIONS.md)。仅本回执；未签 §6，未改正文、Books 或 Learning State。窗口为北京时间 11-23，UTC `[2023-11-22T16:00Z, 2023-11-23T16:00Z)`。仍有常规工作，未授日级通过。

## ComPEFT 与 Books 写前判断

- 原榜 New #177，[v1 §§3.2–3.3、§§4.1–4.3/Table 1–3](https://arxiv.org/html/2311.13171v1)。7 分深入准入有据：已有训练所得的 PEFT 参数并不需要按原精度发布；剪小坐标、剩余只留符号和一项尺度、用验证集选密度和尺度，不另重训原模块。紧凑间距码及其分布假设与同一三值向量的两张正负位图是不同消费路径；后者 `2d+16` bits，前者表值是作者按编码/熵口径的估算，不是网传、打包实测、merge 吞吐或线上延迟。机制定位补 §3.2，§3.3 是存储。A6000 48 GB 是该 QLoRA 实验设备，不是传输硬件。
- Table 1 的 LLaMA-65B 八行平均是 1.49→0.058 GB、MMLU 59.29→63.45；110 MB 单指 FLANv2 62.72→64.61。7B Alpaca 40.72→39.95、Table 2 T5-Base LoRA 79.2→78.1，均为真实反侧。**请更正合并“9/12 改善”**：§4.3 文字这样写，但 Table 3 相对于各自未压缩的 TA/TIES 逐格为 **8 升、1 平、3 退**（T5-Base LoRA/TIES 为 49.2→49.2；未展示更多精度），表内可说 9/12 未下降；不替作者解释不一致。另见 T5-Base `(IA)^3`/TA 60.0→59.7。
- `TRAIN-LORA` 唯一 owner。实读 [Ch30「训练产物压缩与训练参数化不能互相追认」](../../../../../books/part-04-training-system/30-lora.md#训练产物压缩与训练参数化不能互相追认) 与前置「Merge 与动态 Adapter」、后继 delta 编辑/部署格式，及 Ch29→LoRA、Ch31 偏好学习的交接。已有覆盖的是 dense FullFT delta 的离线压缩、原训练费用、字节与时延分账、base schema；**未覆盖的窄差**是已训练 PEFT 资产本身也可进一步压缩，且同一三值更新可按发布或合并读端采用不同表示。建议允许主对话仅在现有 FullFT 压缩段后补一短段，而不另起小节、不重讲编码。若不采用此消费差，现有原则可判已有覆盖，把数字留正文。写前边界：同 base/更新坐标、尺度、schema 和消费者一致，密度/尺度选择、编码/重建、合并回归全计，质量不合保原适配器；只谈两种表示的字节及可执行操作差，不预授零额外成本、无损或实测合并/ serving 加速。未写，未 POST。

## PaSS 与 Books 写前判断

- 原榜 New #320，[v1 §2.1–2.2.1、Algorithm 1、§3/Tables 1–2](https://arxiv.org/html/2311.13581v1)。机制准入保留：同一主干的第一遍产生一个正常 AR token 与 L 个由位置专属 look-ahead embedding 提议的 token（后者不条件于本轮刚采出的正常 token），第二遍读取正常 token 和拟议前缀准备目标条件分布。增加 `L × d_emb` 个 embedding 参数，不等无驻留/验证成本。接受分母要用**原始提案时前缀**与实际采样分布，包括其 top-k/温度约定，目标分子对应已确认的真实前缀与之前接受的候选；拒绝用目标减提案的归一化正部，不能直接重采目标代替。
- 对论文伪码的反证成立且不止残差：若正常 token 提交后本轮固定起点为 `b`，在 `t=1` 接受后代码已令 `n=b+1`，下一圈 `t=2` 读/写的前缀/位置偏移 `b+3` 而应提交 `b+2`；同一 `n-1` 也不再指原提案上下文。拒绝分支没有增加正式提交边界，全接收后的 bonus 同样混用了已更新 `n` 和整段偏移。结论限论文写法不构成可照录的 exact 实现，**不是证明作者未公开实现一定有 bug**。同家族 [ENLSP 稿](https://neurips2023-enlsp.github.io/papers/paper_83.pdf) 不以会务年倒推精确更早公开日。Table 1 的 Stack 12.52/12.25/9.79 秒与 6→8 步反向 9.66→9.94 可保留：重实现 LLaMA-7B、两语料各 200、32 token prompt、长度 512、这组温度 0.8/top-k 10。硬件、精度、并发不足以复现。Table 2 的 HumanEval 不是等分布检验；拒绝“保证不慢”。
- `INFER-SPECULATIVE-DECODING` 唯一 owner。[Ch48「同一 AR Backbone 也可以承担 Masked Multi-token Proposal」](../../../../../books/part-05-inference-system/48-speculative-decoding.md#同一-ar-backbone-也可以承担-masked-multi-token-proposal) 已覆盖同主干多位置提案与 verifier 分责，也有同主干二次因果核验/greedy correction 的近邻分支；[Exact Acceptance](../../../../../books/part-05-inference-system/48-speculative-decoding.md#exact-acceptance-机制) 和 [拒绝后的原子提交](../../../../../books/part-05-inference-system/48-speculative-decoding.md#拒绝之后从-kv-截断到跨状态原子提交) 实际覆盖实际提案概率、残差和输出/KV 的提交边界。Ch47 的连续批处理与 Ch49 的执行计划只接成本，不另立 owner。建议**已有覆盖**（长期规则），v1 学习 embedding 与伪码冲突仅报告，**不提新增书段**。如坚持把 PaSS 当经过验证的随机 exact 特化，须先有作者勘误或当时精确实现闭合提案前缀、拒绝和 bonus 的提交，独立核过才重开；不为这项可隔离的未证主张阻塞别项。

## 来源覆盖的优先纠错

- 同期原榜已经独立重取：HTTP 200，解包 1,166,804 bytes，SHA-256 `0562ef8e4959725d3b953020b8b7de572be3db7e42312ba5d719f87a89af5ab2` 与作者相同。#1–332 New、#333–392 Cross、#393–567 Replace；本日只核十二类主题、现表及具名高信号排除，不把 567 项都作全文队列，不用 Catchup。
- **OpenAI 普通可执行遗漏**：[精确 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F_payload.js&matchType=exact&from=20231122&to=20231124&output=json&filter=statuscode%3A200) 恢复了两份当窗载荷 `20231122220221Z`、`20231123081955Z`；CDX digest 不同，故两侧 HTML 同哈希并不足以完成此切片。需实际取两包并分别解析列表/日期/可见分页；不能作终态保留或用 HTML 差分替代。窗后另有 `20231124080854Z` 仅用于对照。回放与解析续下节。
- **Qwen 可执行恢复**：三个官方 Commits 页面替代 403 REST 已 HTTP 200 并回显原窗 `since/until`、`commitGroups=[]`；仍核每项目实际默认分支和分页。不能由项目默认分支推出机构零研究发布。

### 实际恢复回执

- OpenAI [22 日 22:02:21Z](https://web.archive.org/web/20231122220221id_/https://openai.com/research/_payload.js)、[23 日 08:19:55Z](https://web.archive.org/web/20231123081955id_/https://openai.com/research/_payload.js) 均 HTTP 200，实际解压均为 202,353 B，SHA-256 `a480a72a22c9edcedfbb9523f89cd252dff0c0869edecdb2c813ef898db60e18`，窗后对照同哈希。不同 CDX digest 未变成有效载荷差异。两包各 20 个 `publicationDate`，顺序同为 2023-10-03 至 2022-05-28，无窗内研究稿；局部恢复，应入 §2。不要外推到未回放分页、独立发布或内部项目。
- GitHub 官方 [Qwen](https://github.com/QwenLM/Qwen/commits/?since=2023-11-22T16%3A00%3A00Z&until=2023-11-23T15%3A59%3A59Z)、[Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/?since=2023-11-22T16%3A00%3A00Z&until=2023-11-23T15%3A59%3A59Z)、[Qwen-Audio](https://github.com/QwenLM/Qwen-Audio/commits/?since=2023-11-22T16%3A00%3A00Z&until=2023-11-23T15%3A59%3A59Z) 的 `commitsRoute` 同时证明回显窗口、默认分支分别 `main/master/main`、`commitGroups=[]` 且 `hasNextPage=false`。仅该范围可关；正式研究目录另留。
- Meta FAIR 在旧主机同窗有独立入口：[22 日 20:08:29Z](https://web.archive.org/web/20231122200829id_/https://research.facebook.com/)、[23 日 15:49:31Z](https://web.archive.org/web/20231123154931id_/https://research.facebook.com/) HTTP 200、82,268/82,280 B，哈希分别 `279ba75591d860740a19295041c181ad64c13270feb3a496fce99e494953888f` 与 `70bca5b2e279a6afdaca48cf1feec1e94c8c07426febbaaacc95db6242e17d55`。同六个旧精选出版物（含 LLaMA、BoTorch），不是全量目录，`/publications/`、`/blog/` exact CDX 查询实空。与 `ai.meta.com` 研究/博客分列；有同期可枚举归档再开全目录，缺档不是无发文。
- [23 日 15:54:07Z 近右界原榜](https://web.archive.org/web/20231123155407id_/https://arxiv.org/list/cs/new) HTTP 200、解包 1,166,866 B、SHA-256 `af75935775ef6b26ea1bcecc7103d0e65d754733b7c9a780d25f54e2bc44d88e`。三栏日期相同，567 个序号与 ID 串与早榜完全一致；#202 仍 New，不见单列 D3PO v2。Seed 原 API 同头独立重取 12/11、`has_more=false`、空 token，不能闭差额；LLN 两代 OpenReview API 403、forum challenge、历史 forum exact CDX 空，仍待有可验证公开日期及同版本正文，不借 2024 稿或当前字段填。DeepMind Debate 精确 DOI 的登记界确为 `2023-11-27T02:51:48Z`（`arxiv.content/findable`），本窗 arXiv 排除不否定尚缺的同期机构独立正文。已暂停混元不访问；无 Weekly、Catchup 或其他日报补写。

## 现有 36 族证据回核

下列 34 行加前面的 ComPEFT/PaSS 共复核现表 36 家族。29 个新稿/扩展稿逐个对到原榜 New，6 项版本事件对 Replacement（含 1 项争议），1 项代码以合并第一父锁定。审阅是各项的必要确版证据，不等同逐页附件、代码运行或实验复现。

| 项 | 独立定点与判断 |
| --- | --- |
| #56 LEO | v1 §2.3、Fig.4、App. A.2/Table 5：约 7B/142M 更新可保；0.5741/0.7802 是生成监督数据检查，不能变成机器人成功率。阶段/数据量共变，仅报告。 |
| #65 Synchronized Multi-View Diffusion | v1 §4–5、Table 1、Figs. 8–9：相同一致初噪仍需逐步同步闭合，61.6550/74.9667 是渲染代理 FID；TexFusion 对照不提供相同协议下的量化归因。可保已知表面纹理边界。 |
| #73 Diffusion-DPO | v1 Eq.14、§5/Figs. 3–4：偏好对的去噪 margin 是变分代理；851,293 非平局/58,960 prompt、70.0%/64.7% 是两批人评条件；带 refiner 另算。[Ch34 代理定责](../../../../../books/part-04-training-system/34-dpo.md#生成器没有直接-sequence-likelihood-时代理需要重新定责) 实际已有此规则。 |
| #77 SPOT! | v1 §3、Table 10：编码器冻结后另训 QA decoder，比较 4 帧条件下的 hard negatives；AnetQA 测试子集 21.47→22.34，不能把检索相对变化当事件绝对正确率。 |
| #84 PRAG | v1 系统威胁模型/实验、Fig.3：诚实多数、查询侧时延排除离线准备，超 99% 是相对明文近似 IVF 的吻合而非对精确检索。授权、结果释放、WAN 不被认证，只保非操作性防御。 |
| #104 Transformer 组合外推 | v1 Figs. 4–6：合成、分位置组合空间；§4.1 报 30–100 个训练组合可外推 3,125 个受测同序组合，直接训练 2,000 仍可能失败；两类互补函数、长度 2 是另一张图，不能把所有组合效果归于中间监督本身。 |
| #125 MultiAPI | v1 Tables 2–3：99.82/52.94→99.47/48.35 是固定无 function calling 的调用/功能两列；参数评分代理、构造问题不等实际调用，更不能将有 function calling 横并。 |
| #132 FusionFrames | v1 Tables 1–2、Fig.7：100K 行 Layers→1D Blocks 确为 659.612→545.184，等训练步不表示总 FLOPs 等；表中也是 IS 19.663→23.063。插帧 FVD 与前段 220K 结果数相同不等两种证据可混。用表行而不继承相邻叙述的模块名称混用。 |
| #139 Diffusion Dataset Limitation | v1 §4/Table 2：CIFAR-10/ResNet-18、100 epochs 的真实 89.52、生成端点 84.15；重建强度也改变输入信息，证实这套训练信号失配，不证明所有生成数据无法替代。 |
| #143 Topological OOD | v1 Table I：fine-tuned BERT + KNN，IMDB TDA/CLS `0.084/0.916`，CNN/DM 则 `0.909/0.215`；反向阈值关系有据，分布距离不是隔离因素。 |
| #147 CRATE 扩展 | v1 Table 6 中平均交叉熵 GPT2 3.87、CRATE 4.61，旧 GPT2 再微调与新模型从 OWT 训练不同；六月/八月同族已有视觉和稀疏编码，解码先后缺早稿才隔离，不以图像架构重收。 |
| #159 LIMIT | v1 Fig.4/Supplement：30B 在 300 LIMA prompts 的 GPT-4 裁判 60.7/79.5，不用来替代 Gauntlet/MMLU 和人评；选中检查点的重复曝光和选优标准保留。 |
| #202 D3PO | v1 Prop. 2/Eqs.14–15/Table 1：依赖近似轨迹回报；末端偏好转作步骤标签无真实中间奖励。每 epoch 4,000 prompts/16 评审与最终评价分开。[Ch34 同一代理小节](../../../../../books/part-04-training-system/34-dpo.md#生成器没有直接-sequence-likelihood-时代理需要重新定责) 有限采纳不需再写新章；后提交 v2 不替 v1。 |
| #205 Calibration and Alignment | v1 Fig.5/App. A：相同总 batch 128 仍有各方案优化器条件变化；三任务的置信与 ECE 不同，三轮 Alpaca 起点后 RLHF 未进一步明显退化不是普遍改善。 |
| #210 CoachLM | v1 Fig.5/§V：17.7→78.9 是一个自动阈值的通过率且输出长度变；另一场约 40k 编辑有 1.19 条/s 及人日观察，不并成人类真值或净因果。 |
| #226 Hyft | v1 §4.2 的 `xc7z030/Vivado` 小向量算子，与 BERT 3 epochs 的 GLUE/SQuAD 精度是两套实验；不据此推 GPU 或整模 20×。 |
| #256 LLM Policy Teacher | v1 Fig.3/§4–5：教师、无教师学生与撤去教师后的学习曲线按同玩具环境考察；不把环境回报、预制技能和教师调用费用算作等资源。 |
| #260 Confidant | v1 §4/Figs. 5–7：45.3% 是三端平均相对单端，8.03× 单端与 2.09× 三端流水都是正文的受限微调批次，摘要标推理的矛盾不得采用；端内 M1 实验独立。 |
| #276 PG-Video-LLaVA | v1 Figure 3、Tables 1–2：转写文本不是原生音频；定位与问答裁判分开，同代大小在所测两定位集可以反向。另家族 Video-LLaVA 不去重。 |
| #296 Bitformer | v1 Fig.5：169.21→144.68 周期单位、236→244 BRAM、46→27 DSP；据图相对基线 DSP 下降约 41.3%，不取正文 70.4% 或跨质量服务结论。 |
| #298 Naturalness of Attention | v1 §3 的 54.8/83.4 是 Python 层 2 按头取最大的一类语法对齐，非全分布、因果或所有层的改善。 |
| #304 LM-Cocktail | v1 §2.3/Table 3：单专家 base 0.5 插值不是小样本搜索，AG News 94.42→56.63（无 ICL），90.86 另启 ICL；反侧支持验收，不以加权术语作创新。 |
| #309 ADriver-I | v1 Table 6 的 5.5/97 是四入四出、与不同先验及帧数不配平；Fig.7 只作受限反馈演示，不证闭环安全、实物执行或无限稳定，不复述操作方案。 |
| #315 WildFusion | v1 Tables 1/4：3D latent 仍读单目深度，判别器的 NFS 10.3→37.0 与 nvFID 53.2→61.1 方向相反；加 ViT 是累计修改，非单因素几何真值。 |
| #322 Diffusion error bounds | v1 Thms. 3.1/3.11 与 Eq.22：Gaussian 切片与强对数凹一般界分开；终止/逼近/离散项依赖各自假设，不授真实图像扩散或部署步数。 |
| #325 User-guided Page Merging | v1 §VI/Figs. 5–6：同应用温态 16 AlexNet 容器总内存与 ResNet 的 PSS 不是同一口径；样本外容器容量只是推算。只核同信任域的 CPU 内存收益和边界，不取跨租户攻击或复现实验步骤。 |
| #331 Visual In-Context Prompting | v1 §2–3/Tables 1–5：同一权重 COCO 57.7、ADE20K 23.2 不是同榜差；视频零样本依赖首帧参考和已有图像训练，通用语义与像素引用仍分开。 |
| ChatGLM3 #421 | 本窗 05:37:13Z 合并。第一父/子版 AST 读法重核：活动 `trainer.train(resume_from_checkpoint=checkpoint)` → `trainer.train()`，注释不算执行；两份 `LoRATrainer` 无同名 override。默认样例配置一起改变，不归因于一个 flag 的运行测量；真实后续恢复仍须查实际载入状态，Ch35 已有原则。 |
| #503 FreshLLMs v1→v2 | `sections/freshqa.tex`＋`tables/inter_rater_agreement.tex`：两种口径 v1 已有；v2 新自动判分及 100 答案人机对照，人机 96.5/96 与人互评 99/96 分开，保持重要修订。 |
| #511 Recurrent LM v2→v3 | `main.tex` 等号变包含，`prop:epsrnn-twopda` 补弱等价上界，字母确定性正向不变；定义差异与 EOS 不保证几乎必然停机，不当有限资源证明。 |
| #445 ProlificDreamer v1→v2 | `appendix.tex` 新 `quana/quanb/quanc`；118.92/107.02 是 100 prompts 的渲染代理，CFG 异，25 prompt 粒子比较另试，mesh 反侧有增量。 |
| #462 DNA-TEQ v1→v2 | v2 Table III 新 Xeon 测最小矩阵 INT8 0.11 vs 3-bit 0.17 ms、大矩阵 5.66 vs 1.11；约 1.45×/2.5× 是另一个内存架构模拟/综合，不合并为实测。 |
| #479 BLIVA v1→v2 | v2 Table 1 六列新增；Vicuna-7B ChartQA 5.52→8.16，跨体系强基线 9.52，SROIE 的相等切片需保；OCR 老四列不算新。 |
| #529 JARVIS-1 v1→v2 | 独立读 v1 源表及 v2 构图：铁镐文字/文字带推理/多模态带推理 5/25/34% →20/20/34%，未披露重跑协议，保留争议，不让其它四组或记忆体量图替换。 |

## 代表排除与普通遗漏

- **应改判的代码事件。** ChatGLM3 [#417 的真实合并第一父差分](https://github.com/zai-org/ChatGLM3/commit/0ae05196fd97ad85089a6b554805dd9ec570d18f.diff) 03:56:30Z：`openai_api_demo/openai_api.py` 的流式先返回；非流式新增首换行处理和 `.strip()` 位于真实序列化与既有解析之前，改变对外文本保真而不只是客户端演示。根 `requirements.txt` 同时由 `fastapi>=0.95.1` 到 `>=0.104.1`，这项依赖下界原记录漏了。建议窄兼容候选 `2+2+1=5`、纠错深入、仅报告；不论安全绕过、不作真实兼容矩阵。#422 三 README，#430 cookbook 边界如原判。DeepSeek #45 是用户交付指引（上游 llama.cpp #4070 首案早于本窗且未因 README 完成合并），#46 是 MBPP 指令入口和公共测试口径接线，未新增可比结果，也不执行所生成代码；两项保留排除。
- **应收的漏项。** 原榜 New #312 [D³ v1 Tables 1–2](https://arxiv.org/html/2311.13565v1)：QASPER 与优化 map-reduce 相比 Evidence F1 **50.11→49.92**、所处理 token **7491.97→1980.94**、API calls 3.69→1.99，Answer F1 `50.13→47.45` 仍退；HotpotQA-Doc 单独 D³ Answer F1 23.55，不能用另外加 self-ask 的 43.45 掩盖。建议 `2+2+2=6`，按利用篇章结构分级路由减输入预算窄准入；token 不是实测墙钟/费用，保全级检索退路。#186 [TGDoc v1 Table 4](https://arxiv.org/html/2311.13194v1)：相同两批加数据配置 Ours w/o box→Ours，DocVQA 7.06→7.25、POIE 8.24→9.08；只保定位字段的局部对照，训练目标/监督不是“同预算”，不认证可定位即正确。#233 [KGR v1 Table 1](https://arxiv.org/html/2311.13314v1)：同事实选择的 QKR 与初稿后复核 KGR 在 ChatGPT/Mintaka 为 F1 54.6→60.8，text-davinci-003 的 Simple Question 为 62.0→57.6 反退；条件按问题复杂度、知识库覆盖、额外生成/查询分账，值得独立准入而非把拼装本身当贡献。
- **不能略过的相邻版。** #499 [v1](https://arxiv.org/html/2310.00603v1)→[v2](https://arxiv.org/html/2310.00603v2) 的 CEBaB Table 3 原本已有换 backbone/过滤/目标消融；v2 确新加 `w/o labels`，用模型预测概念代人工标注，原候选集三误差 `0.65/0.52/0.38`→`0.65/0.52/0.36`，但不认证无监督泛化或真实因果；§7 的限制也扩展。建议收为重要评价修订、仅报告。#469 [v1](https://arxiv.org/html/2307.03817v1)→[v2](https://arxiv.org/html/2307.03817v2) 的 HIL 450 次、15 用户、复杂例 25→100% 早有；v2 §7.2 新列有工作流 vs 无 GPT 的任务平均分与统计，而对 GPT-only **不显著**。请作者核实验单元与独立性，决定是否作为受限纠正而非新 HIL；不能按标题/版本号排除，也不按人次错误归因。#486 两版 §III/Fig.4 已有方块/球条件及相同反侧，暂不重收；#519 v2 新代码链接和边际式说明，不凭形式扩展把 Bayesian PPL 定义为本日基础模型训练。
- **还应定点处置的 New。** #332 [RALF v1 Tables 3/4/6](https://arxiv.org/html/2311.13602v1) 在 PKU 隔开 CGL-GAN 与 LayoutDM 的有无检索、且有跨库检查；GAN 的 FID 34.51→13.28 同时遮挡 0.138→0.144 退，给出可报告的跨生成器效用-反侧候选，不只是在平面排版换任务。#145 [语义颜色定位](https://arxiv.org/html/2311.13105v1) 建议只核同语料分层的代理对照与专名/词数偏差（旧 Munsell 与众包 ColorNames 并不等配）。#262 [LucidDreamer v1 Table 1](https://arxiv.org/html/2311.13384v1) 同图源条件与新视角回投机制可进入窄筛；现有定量是 CLIP-Score/CLIP-IQA，不能证明几何或单一对齐机制，先定点核对齐反例与项目先公开。三者均非已关闭的外部缺口。
- **保留排除。** #53 TorchSparse++ 的 MIT MICRO 早版（2023-10-28）已含同稀疏卷积数据路和 A100 对照，不重复算 arXiv 初稿。#162 Diffusion360 的周期拼接限投影与场景示例；#199 NeutronOrch 的热节点有效期和调度绑定采样 GNN；#318 COAT 静态符号问答加代理偏好不测试执行；#21 在受限视频对话充分读题摘，不把全/局部图与多 pointer 叠加当独立普适边界。#60 LLVM 静态复用分析、#340 通用云 CPU autoscale 均无有代表性的本项目模型/部署；#181 是将 LLM 作离线代码特征给已有算法选择，#324 是 serverless serving 分类综述，当前没有新执行对照。#27/#33/#59/#130/#155/#164/#173 分层只核题摘 / 范围，不称实验全检；明确危险 #49/#66/#75/#93/#113/#253/#280/#382 等只按范围简记，不收可操作方法、样例或复现。
- **原据可保的修订排除。** #442 两版 Fig.8 已有虚线，v2 新明列意义，不是首次多数投票对照。#443 逐行差分确认动的是正文结果表 Comparative QG 的两标签由 QA 改 QG，更早的任务说明/另一表已正确且同一 BLEU/R-L、数值不变；留标签纠错，不认新实验。#538 两版稳定性数据不变；#542 仅本窗精确 v1→v2，v3 提交越常规截止不提前取；#544 检正文入口所列同一训练机制，不以 v2 权重链接重计；#563 定点正文/结果/附录非实质。上述只对比实际重要区段，不推图像全像素或附件全部不变。

## Ch30 写后复核：ComPEFT #177

**通过，限实际书稿。** 独立读 [Ch30 已落正文](../../../../../books/part-04-training-system/30-lora.md#训练产物压缩与训练参数化不能互相追认) `1056` 及前后 `1046–1064`，在 `git diff` 确见 `SF-2023-ARXIV-2311-13171` 的新增短段，没有替换前段 dense FullFT delta 或后段 Gold-Switch。对回 v1 §3.2–3.3/Tables 1–3：三值的间距码/正负位图是同一近似资产的两个表示，字节、解包与可用算子分开，原 adapter 回退、任务及合并反退都实存；未承诺位图带来实测加速、训练峰存回收或 rank 保持。正文源链接是 exact v1；未把 §4.4 对因子组合偷换成物化 `BA` 的等价量化。Books 现在可同步 `整合 TRAIN-LORA`；此 POST 不掩盖课题正文 Table 3 的 8 胜/1 平/3 退纠错和来源/漏项待办，不授日报 §6。

**当前结论：不能整日验收。** 现有 36 族的必要证据已按行复核，#177 已过实际 POST，PaSS 可按已覆盖/仅报告边界定稿。下一步由作者先同步 ComPEFT 表值/Books、恢复 §2 三个已取回的机构切片、重判 #417 及处理上列具名 New/Replace；回核只看新增与改动，仍有可执行工作，不可写成外部终态。只有 LLN、CRATE 解码优先权、Debate 独立原稿、Seed 缺项和未恢复的完整机构档案等按相应确版/日期重开。状态与 §6 未动。

## 五项增量与来源的实际落稿回核

本节回核实际 §3–5 的五项变更，不重审原 36 族：

| 条目 | 实际证据与边界 |
| --- | --- |
| #417 ChatGLM3 | 重取[固定合并差分](https://github.com/zai-org/ChatGLM3/commit/0ae05196fd97ad85089a6b554805dd9ec570d18f.diff)。流式先返回，非流式在解析前裁剪；根依赖下界确为 `0.95.1→0.104.1`。已作为文本兼容行为而非流式对等或运行验证。 |
| #186 TGDoc | 重取[v1 PDF 表 4](https://arxiv.org/pdf/2311.13194v1#page=8)。两行均含两批新增数据，DocVQA `7.06→7.25`、POIE `8.24→9.08` 为回答准确率口径，不是框准确率或等算力；定位仍可能失误。 |
| #233 KGR | [v1 表 1](https://arxiv.org/html/2311.13314v1) 的 QKR 保持实体检测和事实选择，ChatGPT/Mintaka 与 text-davinci-003/Simple Question 的 F1 上下反向均正确，不据小样本授普遍事实性或等查询预算。 |
| #312 D³ | [v1 表 1–2](https://arxiv.org/html/2311.13565v1) 的答案 F1、证据 F1、处理 token、调用次数分别核对；HotpotQA-Doc `23.55` 和叠加 self-ask 的 `43.45` 没混，token/调用不替代墙钟或费用。 |
| #499 Faithful Explanations | [v2 §5.1 表 3](https://arxiv.org/html/2310.00603v2#S5.SS1) 第 1/4 行中原候选池第三项 `0.38→0.36`，真反事实扩充三项不变；确指人工概念标注替换，新增行不宣称显著收益或真实因果。 |

§2 的 OpenAI 两份载荷只闭最新页，旧 FAIR 六精选卡和 Qwen 三仓空默认支均与机构全量缺档分列；两份 567 位 CS 落同序，未把它说成逐条全量题摘。本轮反查 #417 的分类改变，没有把 #422/#430 或 DeepSeek #45/#46 晋升为候选。ComPEFT §4 已用[v1 表 3](https://arxiv.org/html/2311.13171v1#S4.T3) 的显示精度 `8 升/1 平/3 降`，与原文“9 改善”分开，§3/5 已接 Ch30 POST；PaSS 只认 Ch48 已有覆盖和原版 exact 疑点。

这五项和上述落稿切片回核通过。写此回执时，另四个具名项 #145/#262/#332/#469 已进入 §3，但还不能沿用这五项回执：等作者 §4 与 §5 同步后按实际证据另核。外部保留和整日 §6 未改。

## #145、#262、#332、#469 最后四项落稿回核

- **#145 通过。** 重取 [v1 §4、表 4](https://arxiv.org/pdf/2311.13105v1#page=5)：同源 ColorNames 的带／不带颜色词映射 `0.401/0.381`，黄色簇香蕉子组与所选三组总体的 alignment `0.737/0.453`、比较词 MRR `0.881/0.681` 均与 §4 一致。不是同量尺的降幅对照；未将旧 Munsell 作为配平实验或将颜色距离代理当作视觉能力。
- **#262 通过。** [v1 表 1–2、图 6](https://arxiv.org/html/2311.13384v1) 的画面代理、固定 1,000 步时整套点云初始化对照及遮罩定性图已分开。重取 Pages 仓两份固定差分：[初始提交](https://github.com/luciddreamer-cvlab/luciddreamer-cvlab.github.io/commit/1aaa8abf754ca77df0e77536744d799fa4538217.diff)只加 README，[后一提交](https://github.com/luciddreamer-cvlab/luciddreamer-cvlab.github.io/commit/76c86abd26da00fe2ea297d76abf8d25336a0acd.diff)才有 `index.html`；提交不等部署或页面可访问时钟。本窗按 CS New #262 的 v1，不把当窗 v2 提交另计，也不把较高像素/感知分数当成新区域几何准确证明。
- **#332 窄准入成立，CGL 的反例措辞待改。** [v1 表 3 与附录表 D](https://arxiv.org/html/2311.13602v1) 的 PKU 两组同生成器有／无检索数字正确。CGL 的 LayoutDM 不只是 FID `2.36→1.97` 和 Occ `0.127→0.126` 都改善，其余三个表列也同向，不能用这两数证明“不是多指标全胜”。若保留跨库反例，请换同一附表 CGL 的 CGL-GAN 无约束行：FID `66.75→60.67`、Occ `0.157→0.172`、Rea `0.0237→0.0245`，后二者退；与 PKU 一样不能从 FID 推出不遮挡。或仅写 LayoutDM 仍改善但幅度不同，不称该组指标有反向。
- **#469 通过，限重要评价修订。** [v1](https://arxiv.org/html/2307.03817v1) 的 450 次 HIL、15 人与 `25%/100%` 单任务例证早已有；[v2 §§7.1–7.2](https://arxiv.org/html/2307.03817v2#S7) 新报有 GPT 与工作流对无 GPT 的得分 `65.48 / 34.21`，但对仅 GPT 不显著。每人四个计分任务，教程不先于仅 GPT；未用 `t(38)` 反推 40 个独立受试者，也未把缺参与者级方差与任务构成的比较解释成教程因果收益或无效证明。

上述为四项增量的实际正文回核。当前 #332 需要作者定点更正及回看；不认这四项已全闭，不签 §6。

## #332 修订回看与日级签收交接

- **#332 落稿通过。** 实读修订的 §4，[v1 附录表 D](https://arxiv.org/html/2311.13602v1) CGL 无约束的 CGL-GAN 确由 FID `66.75→60.67`、Occ `0.157→0.172`、Rea `0.0237→0.0245` 形成反向；LayoutDM 五列改善另分，不用于举反例。PKU 同生成器的有／无检索仍在，未取 top-1 或另一约束设置作此反例。
- 重取[当窗 15:54:07Z 原榜](https://web.archive.org/web/20231123155407id_/https://arxiv.org/list/cs/new)，核四项号位，并定点复核 #486/#519 排除。#486 [v1](https://arxiv.org/html/2309.00904v1) 和 [v2](https://arxiv.org/html/2309.00904v2) 都已有 §III-C/D 的同环境随机与引导对照、加入球后均高变差及既有 GPT-4 定性观察；不作为新可供性测量。#519 [v1](https://arxiv.org/pdf/2311.00474v1) 和 [v2](https://arxiv.org/pdf/2311.00474v2) 同为 12 页，§3 的两重变分边际下界和 §4 三个合成模型的主要对照已有；v2 的复现代码入口、附录变换公式与 `evidence` 示例澄清无新的基础模型证据，不重复计。
- §3 的 45 个唯一标题逐一对应 §4：原 36 族、先前五项增量和本节四项均有独立回执；不重审其余 44 族。§2 的机构恢复切片、代表排除与 Ch30 ComPEFT POST 见上，PaSS 已有覆盖。LLN 日期、CRATE 解码优先权、Debate 同窗独立首发、JARVIS-1 铁镐争议、Seed 差额与未恢复机构档案各自隔离，只有相应确版、时间、分组协议或枚举原件才重开；不填作正面证据、Books 或无遗漏。已知送审项内未见另一个可执行阻点，V3 结构通过，可交主会话据回执签收；本处不写 §6 或状态。

## 签收后追加：差异化台账抽核

这是签收后另查的 13 个具名 Replace 号位和两个仓库切片。上节交接仍说明 45 个已送审家族逐项有回执；它不覆盖下列新发现。#332 用 [v1 附录表 D](https://arxiv.org/html/2311.13602v1#S4.T4a) 再核：正文修正后的 CGL-GAN 无约束反例确为 FID 降、Occ/Rea 退，不混 LayoutDM。未编辑已签报告；下列可执行点不记为外部保留。

| 原榜 Replace | 确版差异与建议 |
| --- | --- |
| #403 REPINA [v2](https://arxiv.org/html/2205.11603v2)→[v3](https://arxiv.org/html/2205.11603v3) | **实质增量。** v3 §§5.3–5.4 表 4–5 新增 PEFT 基线和跨情感语料对照。表 4 是 LoRA 与全量微调加 REPINA-MLP 并列，不是 LoRA 叠加该正则，也不配平可训练量；表 5 的 200 例/类 IMDb→SST2，IID 92.1→92.1、OOD 87.8→88.9，属于另一组比较。只建议收新增评价，不重收原正则。 |
| #425 CCN [v2](https://arxiv.org/html/2302.05326v2)→[v3](https://arxiv.org/html/2302.05326v3) | **实质增量。** v3 附录 A.3–A.4 图 12–14 新增归一化、冻结时点的消融。Atari 10M、4 特征/阶段、2.5M 步/阶段、15 次重复；未归一化组有发散游戏被排除，不能把汇总当全任务均值。另一对照中 0.5M 即冻结早期增长更快但最终较低。旧图 6/10 的截断与步数设置也改变，不做跨版同设置重复。 |
| #440 SCN [v1](https://arxiv.org/html/2305.13536v1)→[v2](https://arxiv.org/html/2305.13536v2) | **实质增量。** v2 §§2.4、3.5 加配置搜索与 I-SCN；§4/图 9 真新增 nRF52840 与 ESP32-S3-EYE 实物测试。100 次计时分配置网络前向、权重构造和推理；前两段在配置变化时付费，不能不报刷新频率就推出稳态优势。旧子空间条件权重不重收。 |
| #508 MEO [v2](https://arxiv.org/html/2310.09832v2)→[v3](https://arxiv.org/html/2310.09832v3) | **可影响结论的计量更正。** 表 2 MEO 总 FLOPs 28.6→28.9G，基线 72.0G、两行 GLUE 82.3/83.0 不变；v3 摘要仍写 28.6G。表 1 也有 7.4→7.5G 与 74.0→74.1。核明表/摘要矛盾，不称新门控或新墙钟测量。 |
| #546 LucidDreamer-ISM [v1](https://arxiv.org/html/2311.11284v1)→[v2](https://arxiv.org/html/2311.11284v2) | **公式索引勘误。** 附录 DDIM 迭代相邻两处去噪项把时间参数从游离的 j 改为与输入对应的 iδ_S；主文 §3 式 9 的时间对应已有。不推断更改运行或结果；与 New #262 不是同一 arXiv 家族。 |
| #504 Grokking [v1](https://arxiv.org/html/2310.03789v1)→[v2](https://arxiv.org/html/2310.03789v2) | **不以重排作新增。** v1 已有 modular 数值交点 σ²≈0.227、相图和 teacher–student 算例；v2 表 1 是新增汇总，§3.2.1 重排原数值求解。若拟准入，仍须定点说明哪个标度预测或验证在 v1 无等价证据，不能把相变、交点或整套实验重收。 |
| #510 IPO [v1](https://arxiv.org/html/2310.12036v1)→[v2](https://arxiv.org/html/2310.12036v2) | v1 附录 A.2 已有缺支持导致多解和同一个单状态三动作反例，平方间距目标也已有；v2 Algorithm 1 显式归纳 Sampled IPO，未在此引入新目标、理论限定或对照。不重新准入。 |
| 其余六条 | #395 RRU、#432 AutoDroid-0shot、#509 MoE、#558 PhysGaussian 的确版主要命题及定点表/图没有新证据；#562 是图 5e→5f 的指向勘误及致谢；#539 医疗影像工作流互操作不能支撑本项目通用模型服务教学。本轮并非逐篇审过 175 个 Replace。 |

- **百度 ERNIE 局部可补。** [明确 release/v1.5 的窗口 API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=release%2Fv1.5&since=2023-11-22T16%3A00%3A00Z&until=2023-11-23T15%3A59%3A59Z&per_page=100) HTTP 200 空数组，[提交页](https://github.com/PaddlePaddle/ERNIE/commits/?since=2023-11-22T16%3A00%3A00Z&until=2023-11-23T15%3A59%3A59Z) 也明确该默认分支、空组；可回填 §2 的仓库切片，不关闭历史研究博客。
- **智谱 CogVLM 局部可补。** [明确 main 的窗口 API](https://api.github.com/repos/zai-org/CogVLM/commits?sha=main&since=2023-11-22T16%3A00%3A00Z&until=2023-11-23T15%3A59%3A59Z&per_page=100) HTTP 200 空数组。GitHub 网页显示的 [fa82d755](https://github.com/zai-org/CogVLM/commit/fa82d7550b318815e4f05ddd1b5c0cb70bc69b02) 提交实际为 11-22 13:48:03 +08:00，是窗前文档变更。只记 main 切片，不当作机构无发布。

若重新打开已签日期，先由作者处置 #403/#425/#440 的确版增量，再判断 #508/#546 勘误是否应单列并同步两个仓库切片；不为这些现成原件改写真正的外部缺口。不建议基于本轮抽核直接改 Books。
