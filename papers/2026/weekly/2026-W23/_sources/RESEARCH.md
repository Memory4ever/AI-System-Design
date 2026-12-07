# W23 补查的可复查证据

## 冻结旧档与去重

- 旧周档的完整原件是 `20407589620098ebaf209b5737a0510084907a63:papers/2026/weekly/2026-W23/README.md`（commit 属于当前 `main` 与 `origin/main`，`git branch -a --contains` 已验证；亦可用删除前 `28b20a54e4a226ca042c699f2f2899c2a9866656^:papers/2026/weekly/2026-W23/README.md`，相同 blob）。blob `f26ff42a2b31505ca2e1e873338391fa72b09081`；1440 行、144200 字节；SHA-256 `a02a12b4399ffffd3ef3a1c6b306935d5f28bd853a0ac8633737521e4487f571`。
- 原对象读回：`git cat-file -p f26ff42a2b31505ca2e1e873338391fa72b09081`。L51–90 给原 33 行身份和评分，L165–185 给原日期／去重口径，L232–1183 保可读证据与精确版差，L1184–1237 保归属、11 项外阻原表及 StreamMA 精确 v1/制品分界，L1306–1391 是原始出处，L1392–1440 是原处置记录。保原证与其冲突，不从其中复制旧 Gate、日期当作本轮资格或 33/33 当作本轮覆盖。已暂停的应用方向及不适宜采用的安全细节不在当前正文复述和扩查。
- 明确触及的同件：vLLM v0.22.1（本轮准确 tag），SGLang issue #27462（开放日与当前内容分开），LightGlue 官方防御披露（仅原范围），Datasets 5.0.0（原发行证据），均只复用；既有 05-31 Cosmos 3 正式发布与后出的 arXiv 不能按新窗改写旧记录。Dreaming、KVarN、Cosmos 3、CHERRL、StreamMA、Google Agentic RAG 及 DRIFT 的已验日报各保自己的独立版本/日期，见下表；不把同名字的架构、生态公告、论文修订或不同日期原口径加总。
- StreamMA 旧档只拿到 v2 与缺 runnable snapshot 的判断有其时间边界；[本周 06-05 Daily §3–4](../../../06/05/README.md#3-候选与判断) 已见 exact-v1 的独立证据与实际 Ch82，采用该既成层，不另开历史 v2 或运行证据，不改原 06-03 记录。

## 逐日复用

每行的最后一列只列要接回的具名缺口或确定重用，不转成没有查过的假想队列。已验证七份的状态及 §6 均为完成／通过；实际覆盖以 §2 的来源和停止点、§5 的局部限制为准。

| 自然日（北京） | 日报原来源与语义验收 | 与本周处置有关的精确限制 |
| --- | --- | --- |
| 05-31 | [06-01 §2](../../../06/01/README.md#2-来源覆盖)、[§5](../../../06/01/README.md#5-缺口与下一步)、[§6](../../../06/01/README.md#6-复核) | 复用原有 NVIDIA Cosmos 3 发布身份、机构切片／日级未证的缺口；不凭无当日 arXiv 公告推无作者稿。 |
| 06-01 | [06-02 §2](../../../06/02/README.md#2-来源覆盖)、[§5](../../../06/02/README.md#5-缺口与下一步)、[§6](../../../06/02/README.md#6-复核) | Google/Meta 历史段和 MiMo 无日期 Blog 保留；仅接受确切首发界／原始快照，不重查已闭合 Qwen。旧小时窗的 DateHold 不是本次待逐份全文。 |
| 06-02 | [06-03 §2](../../../06/03/README.md#2-来源覆盖)、[§5](../../../06/03/README.md#5-缺口与下一步)、[§6](../../../06/03/README.md#6-复核) | DRIFT 精确版本已有处理；`00130` 与所列 MODEL、Agent/Multi 日期、`02672`、早稿 `00334/02494` 按原具名恢复；不触达已停止 OpenReview。Google／Qwen／Meta／MiMo 旧目录限制保留。 |
| 06-03 | [06-04 §2](../../../06/04/README.md#2-来源覆盖)、[§5](../../../06/04/README.md#5-缺口与下一步)、[§6](../../../06/04/README.md#6-复核) | Cosmos 3、KVarN 精确事件有既成层；Moonshot／MiniMax 旧历史、官方 arXiv 日组和 ASymPO `03070`（v2 撤回、其他版本未闭证明）保留，不将更晚版本冲掉已知纠错。 |
| 06-04 | [06-05 §2](../../../06/05/README.md#2-来源覆盖)、[§5](../../../06/05/README.md#5-缺口与下一步)、[§6](../../../06/05/README.md#6-复核) | Dreaming、CHERRL／StreamMA 部分证据按当日报告；`05152` 中心争议、`04056/05241/04032` 联合界跨日、日级机构历史段与旧 SIRA/Google 日期疑点按各自原件保留。 |
| 06-05 | [06-06 §2](../../../06/06/README.md#2-来源覆盖)、[§5](../../../06/06/README.md#5-缺口与下一步)、[§6](../../../06/06/README.md#6-复核) | Google Agentic RAG 具名已验；`05254/06556` 缺公告界、`05558` 有中心争议，`05633` 正式撤回不恢复正面采用；Google Publications／Meta/Moonshot 历史缺口继续隔离，已读混元不授权续查。 |
| 06-06 | [06-07 §2](../../../06/07/README.md#2-来源覆盖)、[§5](../../../06/07/README.md#5-缺口与下一步)、[§6](../../../06/07/README.md#6-复核) | 日期级 Google Research Publications 历史缺口仍在；既有日期目录与有限补检不授资料全召回，不用本周 EverOS 的确定 tag 否定原 Daily 的来源边界。 |

## 代表性排除与定点线索

- [World Labs functional taxonomy](https://www.worldlabs.ai/blog/taxonomy-of-world-models)，页面显示 06-03。读 The Loop Beneath the Taxonomy、Three functions、Why simulation is the linchpin 与后续边界。将 observation/render、state/simulate、action/plan 置于旧 POMDP 交互回路，Marble 的 splat/碰撞网格为产品例，不新增训练目标、系统机制或可靠模拟对照。它呼应 Ch25 已区分可看图像与可计算状态，不据此写书。
- [BFL on-device FLUX.2 Klein](https://bfl.ai/blog/flux2-klein-on-device) `2026-06-04T00:06:00Z`，是现有 Klein 4B 产品部署，8GB/5 秒为目标，未披露有对照的端侧执行变化、输入尺寸精度/并发等实测。06-03 顾问新闻、Ai2 日界以外的 Olmo 与 Recursive 05-13/14 融资／人员材料各无本窗主线贡献。
- [Sakana RSI Lab](https://sakana.ai/rsi-lab/) 日英同一研究组公告（博客卡显示 06-05，`time` 机器字段为本地零点；两口径都落本窗，不补造公开时刻）。正文的已有工作回顾、研究愿景和后来 09 月人员更新都不是本窗新方法或实验；06-01 采访和 05-29 合作亦不构成系统机制结果。不把范围外应用或受限操作场景带回研究队列。
- [Prime 06-04 Nemotron on Lab](https://www.primeintellect.ai/blog/nemotron-3) 与 [同日 coalition](https://www.primeintellect.ai/blog/nemotron-coalition) 只支持伙伴集成与部署包装，不替 NVIDIA 的配置、机制与实验；模型锚点为 [NVIDIA 官方 Release](https://research.nvidia.com/labs/nemotron/Nemotron-3-Ultra/)。
- Transformers 5.10.1 原文此前的 v5.10.0 被 yank，不能把损坏分支当采用版本；5.10.1 的 Sapiens2 [原论文 2604.21681](https://arxiv.org/abs/2604.21681) 及 DeepSeek-OCR-2 是更早同模型或后来的框架接入。Mellum v2 在本轮 vLLM／Transformers 都有集成，不因重复接入重立模型候选。Gemma 4 12B 是确切新模型，定点取其作者首发，不从框架代推实现或模型日界。安全条目仅限版本纠错／防御责任，不保存操作细节或重放测试。

## Prime True Agents 同一原文的日期冲突

- [作者正文](https://www.primeintellect.ai/blog/true-agents-model-the-world) Header / Citation 使用 June 5；当前正文 HTML 的 `meta[property="article:published_time"]` 是 `2026-06-10`，且[当前 Blog 卡](https://www.primeintellect.ai/blog) 也是 June 10。另一份较早官方目录响应可见同题 June 5，说明不是把邻卡日期误配给文章。无独立可信首发收据，不以正文日期优先强行裁成入窗。
- 一次有限恢复：精确题名与两个日期搜索，复核同站正文、目录、版本口径；检索的月龄、搜索缓存及引用日期均不是额外独立证据。触发理由来自作者比较 RL-only 与真实工具输出联合监督在 Forth 与 Deepdive 的泛化反证；不是把共享 ECHO/PaW 的名称当新方法。日期未闭不评分、不续 Books，也不以这份候选支持论文结论。

## 技术补查范围与停止

- 官方响应：11-22 BJT 直接读 vLLM Releases 第2页（保 `2026-06-05T10:10:00Z`）、SGLang 第2页及 #27462（首次 issue 是 06-06；当前正文只为 roadmap）、Transformers 第3页与 `5.10.2` tag / #46406、NCCL 精确 tag / NVIDIA release notes / 原始 GIN header、verl 精确 tag / #5604 / #6056、EverOS tag 1.0.0 / exact README / architecture / tag 1.0.1（后出加固用于限制首版）。旧缓存仅调用原有分页/响应的邻接位置，其他已有表列入口均不把普通提交、外部展示窗口或宽目录当逐件审阅队列。
- NCCL 与 EverOS 的 `GET /repos/{对应仓库}/git/trees/{精确版本}?recursive=1` 各一次，HTTP 403，响应明确 API rate limit；不重试、不改入口取树。两者必要结论分别限此前并行返回的 exact header/官方发行材料、和 exact 版本架构文档；未核所有实际实现或运行。不把 API 缺失覆盖移交给无关相邻版本。
- NCCL Apps/Books 的原证精确定位：[GIN header L23–101](https://github.com/NVIDIA/nccl/blob/v2.30.7-1/src/include/nccl_device/gin.h#L23-L101)，Release 的 GIN Enhancements / Zero-SM Collectives / Known Issues。[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory) 写后读回 marker `SF-2026-NCCL-2-30-7-GIN-COMPLETION-SCOPE`（本周报告作者非该书稿作者）：正文与前一多段窗口、后一异构 EP 通知完整读回；三个完成对象清楚保留，无全局顺序、零 CPU 或净吞吐判断。
- 明确不再请求：腾讯混元整源、Physical Intelligence 整源、Reflection Newsroom（独立 Blog 依授权使用）、此前明确停止的 OpenReview 与 HF Papers #42894、W18 MCP #2672/#2669/#2668/#2652/#2650 commit history HTTP 403、W21 MLSys `/virtual/2026` robots。没有由本文转委派、重试或绕行。
