# 2023-02-22 Daily：有界发现与准入校准

**窗口：** 北京时间 2023-02-21，UTC `[2023-02-20T16:00:00Z, 2023-02-21T16:00:00Z)`。作者归属为 02-21～03-02 切片。尚未接受独立校准，不是正文或验收。

## 公告恢复与证据边界

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230221&to=20230223&output=json&filter=statuscode%3A200) HTTP 200 `[]`；更精确时段 `20230221010000`～`20230223005959` 的同页查询同样为空。同窗 `cs.CL/new`、`cs.DC/new`、`cs.RO/new`，以及限定近日的原始 `cs/recent`、`cs.CL/recent`、`cs.CV/recent`、`cs.LG/recent` 索引均无响应条目。对 `cs/new*`、若干分类/邮件镜像的扩展尝试有 TLS 错误；未读到含 02-21 页内公告日期的同期重放，不采用前一窗页头或 Catchup。必要缺的是包含当日 New/Cross/Replace 的原始列表、明确日期的 arXiv 邮件或同等当时原件。
- [Availability 02-21 09:00Z 探针](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230221090000) 指向 [02-20 21:38:01Z 旧榜回放](https://web.archive.org/web/20230220213801/https://arxiv.org/list/cs/new)；实读 `/tmp/asd-20230219/cs-replay.raw`，SHA-256 `9d5fbccfe067443c55566f3907ffcc5ff09ede009e11b3c56108ad57418b63c2`。抓取是北京时间 02-21 05:38，但页内实际为 `Thu 16 Feb 23 to Fri 17 Feb 23, announced Mon, 20 Feb 23`、New #1–211、Cross #212–260、Replace #261–445；它是北京 02-20 的上一公告批次，不是本窗新批。下列八个拟核 ID 均未出现在这份旧榜，不据此证明本日首公开或 Replace 为零；只关近邻版头核验。
- [DataCite 日窗查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-20T16%3A00%3A00Z+TO+2023-02-21T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) `meta.total=1112`，取齐 1～4 页，唯一 DOI 1112。仅用作发现和日期上界，不能补 Replace 或宣称完整原榜。缓存 `/tmp/asd-0222.UEsvRQu0/dois{,2,3,4}`。从主要 CS 分类与语言模型、训练配方、端侧 Transformer、多模态接口、扩散生成及普通 Agent 评价主题开始，检索标题及相邻命名；题摘开放前先排除明显出范围条目。主题不是配额，也未对 1112 条逐读题摘。
- 逐项核对官方精确 v1、唯一 `Submitted`、exact DOI 判断 `arxiv.content`、`findable`、`registered`。[同期公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)所列 02-20 美东非延期，02-17 截止后至 02-20 截止前的通常公告最早为 UTC 02-21 01:00（北京时间 09:00）；同日登记作为最晚界，单篇不外推其他 DOI。脚本 `scripts/arxiv_publication_date.py` 仅复算；上、下界均不是实际公布时刻，不能证明全球首次公开。
- [Google Research Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-02-20T16%3A00%3A00Z&published-max=2023-02-21T16%3A00%3A00Z&max-results=50) 本窗无 entry。机构目录、补检和触发来源另作本窗处理；Hunyuan 用户暂停、未查询。

## 首批拟纳入与代表样本

| 原始材料 | v1 提交；DOI 登记上界（UTC） | 贡献判断 |
| --- | --- | --- |
| [ViTA v1](https://arxiv.org/abs/2302.09108v1) | 02-17 19:35:36；02-21 02:08:21 | 拟 `INFER-TENSORRT-LLM` 计算映射。重复 off-chip 读写压过边缘 ViT 计算；跨 head/MLP 的流水与留存改变数据重用边界，核对哪些数是综合/架构估计、哪些是真实测量，不把它当 TensorRT 实现。 |
| [KILM v1](https://arxiv.org/abs/2302.09170v1) | 02-17 22:48:07；02-21 02:09:53 | 拟 `TRAIN-PRETRAINING`。保模型形状，以实体连带描述的生成式填空继续预训练，从只记提及到明确学习实体知识；区分知识可提取、非知识任务回归和事实正确性。Amazon [作者目录](https://www.amazon.science/publications/kilm-knowledge-injection-into-encoder-decoder-language-models)只署年，已知 [ACL 正式版](https://aclanthology.org/2023.acl-long.275/)为后发不同记录，另查作者关联工件日期。 |
| [Bounding Capabilities with Prompt Constraints v1](https://arxiv.org/abs/2302.09185v1) | 02-17 23:30:28；02-21 02:10:15 | 拟 `PLATFORM-EVALUATION-SYSTEM`。把开放文本约束拆成结构和风格并定点设计 prompts，能区分某项约束失败与整题主观失败，需核对评价来源、对照、词面依赖和有限模型版本。只处理普通文本质量，不作攻击或规避流程。 |
| [Scalable Prompt Generation for SSL v1](https://arxiv.org/abs/2302.09236v1) | 02-18 05:06:28；02-21 02:11:28 | 拟 `AGENT-PROMPT`/训练侧接口，唯一 owner 证据后确定。原人写多个 label/readout 提示费工；软提示以示例或长度产生受监督多样性，readout 用 prototype verbalizer；需要区分未标注训练、生成提示和同后端的读出收益。 |
| [Infinite-Dimensional Diffusion Models v1](https://arxiv.org/abs/2302.10130v1) | 02-20 18:00:38；02-21 02:33:19 | 拟 `MULTIMODAL-GENERATIVE-PARADIGMS`。先定义函数空间扩散、再离散，改写分辨率和采样误差依赖；核查维数无关界的度量、正则假设与实验成本，不当作任意网格质量保证。 |
| [Cross-domain Compositing v1](https://arxiv.org/abs/2302.10167v1) | 02-20 18:54:04；02-21 02:34:12 | 拟 `MULTIMODAL-GENERATIVE-PARADIGMS`。已有模型只靠单次混合易丢前景或读不到背景；局部迭代用背景条件修复交界，需控制多次计算及前景保持，不能从合成个例推产品保证。 |
| [UTP v1](https://arxiv.org/abs/2302.09302v1) | 02-16 15:16:55；02-21 02:13:05 | **日期缺口**。单表、单文和表文三种部署接口的混合 MLM/对比对齐有候选潜力；最早界为 UTC 02-17 01:00，跨北京日期。须同期 arXiv 02-21 名录或带日期精确作者正文，不硬填本窗。 |
| [MAIE 扩展稿](https://arxiv.org/abs/2302.09318v1) | 02-18 12:35:42；02-21 02:13:29 | [独立核验](ADMISSION_COORDINATOR.md)确认是 AAMAS **2022** 三页前稿已有 alignment、importance 与 Mining；本窗只采用 §V-D/Fig. 9 新增普通 Audio-Visual Navigation 仿真的三个分拆消融，不重复家族评分，不重报旧机制。 |
| [Bag of Tricks GLUE](https://arxiv.org/abs/2302.09268v1) | 02-18 09:26:35；02-21 02:12:16 | 代表排除/边界。作者题摘自己将排行榜结果归 2022-01；本版本体是已有 recipe 组合。再定点看能否拆出独立有界消融，不能再报 2022 的榜单为新结果。 |
| [Foundation Models Survey](https://arxiv.org/abs/2302.09419v1) | 仅范围与题摘，不另判日期 | 代表排除。目录结构和研究展望虽相关，没有新可比较机制；不打开题摘提及的无关受限细节。 |

## 来源恢复与日期边界

- [总协调首批独核](ADMISSION_COORDINATOR.md)已通过六条准入与 MAIE 修订的日期证据；UTP 区间跨日未采用。之后出现 KILM 确切早工件：同一 [官方仓 main 历史](https://github.com/alexa/kilm/commits/main/) 显示创建于 02-17 22:10:57Z，主要文件提交于 22:29:22Z，均为北京时间 02-18。用 [具名 commit 源档](https://codeload.github.com/alexa/kilm/tar.gz/0c1f1e170d4a2bc2fe846f47400d073c41b269b1) 验得 README 与续训/推理脚本；README 有同一实体知识填空核心和待连接论文占位，没有论文 PDF。后续 Add citation 提交是 02-21 17:08:16Z（北京 02-22）。仓创建与 commit 日期不证明何时切公开，前窗 CDX 空、仓 API 403；目前可定位本窗 arXiv v1，但不能靠当前仓可见性推更早发布，也不先把新日期线索当已排除。另核 [Amazon Science](https://www.amazon.science/publications/kilm-knowledge-injection-into-encoder-decoder-language-models)只到年级、ACL 为后发。
- OpenAI News RSS 复取 1,492 项，日窗裁零。Anthropic Research 同窗精确 CDX 空；[03-09 最近原回放](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research) HTTP 200 但不在窗，同时 [Claude 官宣](https://www.anthropic.com/news/introducing-claude)为 03-14。不能作为本窗覆盖。
- Google Atom 为空；[02-22 近邻 Pubs 原件](https://web.archive.org/web/20230222165349id_/https://research.google/pubs/) 指向 [可读 JSON](https://web.archive.org/web/20230222165357id_/https://research.google/static/data/publications-95dd7ba9d499c1ad903245d241eb1871a9ec30959f7755c46ea2866cf61c36b7.json)，抓取在窗外，15053 项、2023 年 90 条且无日字段，不拿全年主题条目替代本窗；DeepMind 精确 CDX 实返空、Availability JSON 仍为 5 秒超时。
- [FAIR 同窗 02-21 08:26:06Z 首页](https://web.archive.org/web/20230221082606id_/https://research.facebook.com/publications/)重取 200，实读十卡卷会标签，无 02-21 标签，原件 SHA-256 `c678291a7b25357327b49512ab02e63b59f98c336e923e3c3be33b67bbdd3301`；[下一页回放](https://web.archive.org/web/20230221082606id_/https://research.facebook.com/publications/page/1/?s) 302 到 02-06 11:52:15Z。标题切片中 [ADTG](https://arxiv.org/abs/2302.05330)、[MultiAct](https://arxiv.org/abs/2212.05897)、[Multiple-Object Rearrangement](https://arxiv.org/abs/2301.09854) 都已有窗前原稿；不把收录当作实质修订。Avatars Grow Legs 的 [02-04 21:27:30Z 同题详情](https://web.archive.org/web/20230204212730id_/https://research.facebook.com/publications/avatars-grow-legs-generating-smooth-human-motion-from-sparse-tracking-inputs-with-diffusion-model/)已实际回放 200，包含 AGRoL 条件扩散正文摘要与同一官方 PDF 路径，证明该卡与核心说明早于本窗；PDF 的同期 CDX 空，早版全文时间不据此精定。02-21 卡片无独立发布/实质新内容，后来的 06-17 卷会标签、04 月 arXiv 均不变成 02-21 事件。Newsroom 单条是社群宣传，不是模型、训练或系统机制；与 FAIR 分开。
- GLM-130B 与 ERNIE develop 窗口 API 返回 403，ERNIE Blog、Z.ai Research 等本窗精确 CDX 为空；不称这些线路已覆盖。Seed 英语 API 2023 回填 11 项且无下一页，窗在 02-20 与 05-25 目录标签之间，不拿标签判首发。DeepSeek、Kimi、MiniMax 精确索引无匹配；只接受带确切时间的具名技术发布或可读同期目录，不把当前入口存在当历史覆盖。Hunyuan 用户暂停，未访问。

后续补证：[独立事件回执](KILM_PUBLIC_HISTORY.md)核到北京时间 02-18 07:51:13 的 GitHub PublicEvent，确认此前怀疑的精确早仓属于早公开工件；02-21 北京日的 arXiv 正文仍是独立事件，只采用没有见于早仓的 BART+Merge 对照和一般任务回归证据。不存在剩余 KILM 首公开不确定性，不由本日修改 02-19。

当前：确版 [EVIDENCE](EVIDENCE.md) 已准备；独立首批已签，KILM 与 FAIR 日期线索已按实际证据裁决，UTP 仍隔离。不等待完整宽榜才能继续，无 Books 写入，待整日独立复核。
