# 2023-03-23 Daily：发现、首批准入与排除样本

本窗：北京时间 2023-03-22，UTC 2023-03-21 16:00 至 2023-03-22 16:00（右开）。本页为作者初筛凭据；候选校准、精确版本审阅和独立验收尚未完成。

## arXiv 原始入口

- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230322010000&to=20230322155959&output=json&filter=statuscode:200&fl=timestamp,length,original&limit=20) 返回 20 条捕获；[2023-03-22 01:31:04 UTC 原榜回放](https://web.archive.org/web/20230322013104id_/https://arxiv.org/list/cs/new)正文明确写 `announced Wed, 22 Mar 23`。以公告头而非回放时刻确定公告日。原榜一页覆盖 1–590，New #1–316、Cross #317–375、Replace #376–590；这是原榜体量，不是相关候选数。
- 对 `cs.CL/LG/DC/AI` 以语言模型、训练目标、工具/上下文、量化、并行/GPU 执行为主题；对 `cs.CV/RO` 补查跨模态、生成、世界模型、表征到实体动作；对 `cs.AR/PL/OS/PF/IR/MA` 补查执行计划、kernel、资源管理、检索/协作。对 New/Cross/Replace 看相关标题和可能变更核心结论的事件，按 arXiv ID 归并，只对涉及主线的题摘或修订记录定点继续。宽榜不作逐项关完的队列；安全范围外不读取正文、不转交。
- [DataCite 补检](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-21T16%3A00%3A00Z+TO+2023-03-22T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 实读 1–3 页 300/300/149，749 个不同 DOI。按标题检索语言模型、基础模型、生成、kernel、并行、量化、多模态、检索与点云后，与主榜差集为 math.PR [随机分数阶扩散方程](https://api.datacite.org/dois/10.48550/arxiv.2303.11939)，是概率方程而非生成模型，不扩池。作 v1 线索与具名日期交叉证据，不从登记时刻反填公告时刻，不用来否定修订事件。原榜正文 SHA-256 `124fe92353b42362a00f0a8cc0d6d29645e8465f98bf14987326470d6b60a157`。

## 首批拟入选（待独立准入校准）

均读原榜完整题摘；New/Cross 的日归属先由原榜支持，已知更早作者原文、当日事件具体版次、撤回/重要纠错仍定点核对。

| 原榜及原文 | 限制 → 具体增量 → 需核验的设计判断 |
| --- | --- |
| #13 [MM-REACT](https://arxiv.org/abs/2303.11381v1) | 模型没有视觉输入 → 外部视觉专家经带坐标与文件引用的文本契约返回感知结果 → 分开验证工具组合可行性和端到端准确率，不能把示例当可靠性评测。 |
| #18 [Text2Tex](https://arxiv.org/abs/2303.11396v1) | 逐视角调用 2D 生成器会在同一表面重复写入不同纹理 → 明确区分未生成、重绘和保留的 texel，并按状态选择下一视角 → 多视角生成的状态归属放在表面而非独立图像。 |
| #19 [eP-ALM](https://arxiv.org/abs/2303.11403v1) | 多模态适配常跟随更贵的图文预训练与额外推理结构 → 冻结单模态主干，用共享投影和少量可训练条件注入比较跨图像、视频与音频任务 → 核对参数、前向开销与能力的边界，三者不等价。 |
| #95 [LayoutDiffusion](https://arxiv.org/abs/2303.11589v1) | 离散布局的类型、坐标不可同质扰动 → 用保合法性且保近邻的分块转移核 → 离散去噪设计需利用 token 类型和序关系，而非统一替换。 |
| #143 [DiffuMask](https://arxiv.org/abs/2303.11681v1) | 生成图像不自带像素真值 → 合成时复用词—图交叉注意力构造伪标签，检验能否训练独立分割器 → 核对可替代的标注范围与合成到真实的偏移。 |
| #247 [PTQ 模块震荡](https://arxiv.org/abs/2303.11906v1) | 独立逐块校准可能忽略相邻模块敏感度变化 → 基于容量差选择少数相邻块共同量化 → 检查有限视觉 CNN 下是否值得用更大的校准优化单元，不外推到 LLM。 |
| #262 [3D-CLFusion](https://arxiv.org/abs/2303.11938v1) | 每个新文本重新优化三维表示代价高 → 预训练 latent-NeRF 前接对比学习约束的扩散先验 → 核对速度换来的是何种类别覆盖和前置训练依赖。 |
| #284 [ViC-MAE](https://arxiv.org/abs/2303.12001v1) | 重建与跨帧不变性的监督目标不同 → 局部重建与池化表征跨帧对比训练 → 核对相对 MAE 单损失及替代对比损失的实际迁移变化。 |
| #312 [T-Dex](https://arxiv.org/abs/2303.12076v1) | 纯视觉策略无法充分感知遮挡和接触 → 无标签交互预训练触觉表征，用少量任务演示驱动近邻式视触策略 → 核对触觉增量、预训练增量及跨硬件/任务边界。 |
| #330 [InDI](https://arxiv.org/abs/2303.11435v1) | 损坏输入上一步回归会均化可行细节，从噪声起步又未直接利用受损输入 → 用成对数据学习从观测起步的渐进修复 → 核对训练所需信息与感知质量/失真取舍。 |
| #349 [Universal Smoothed Score Functions](https://arxiv.org/abs/2303.11669v1) | 多观测平滑会扩大 score 状态维度 → 等方差独立通道的置换对称性给出结构化 score，并在高斯条件下检查采样几何 → 核对理论范围及小规模实证能否支持通用生成设计判断。 |

## 分层排除校准样本

| 分层 | 具名条目和排除理由 |
| --- | --- |
| 明确范围外（标题） | New #4 [2303.11340](https://arxiv.org/abs/2303.11340)：血管信号疾病检测任务，不代表多模态基础模型或通用推理机制。 |
| 领域使用既有模型（完整题摘） | New #304 [2303.12057](https://arxiv.org/abs/2303.12057)：用现有模型成对比较估计政治学变量，主贡献是领域测量而非模型评价机制或可靠性纠错。 |
| 主线相关但无设计改变（完整题摘） | New #30 [2303.11436](https://arxiv.org/abs/2303.11436)：已有 CommonsenseQA 上比较模型准确率，无新增对照机制；#53 [2303.11504](https://arxiv.org/abs/2303.11504)：组织既有模型行为结果，摘要未提出能改变设计判断的新证据。 |
| 局部任务改进（完整题摘，复核边界） | New #169 [2303.11732](https://arxiv.org/abs/2303.11732)：动作定位中补 optical flow 与动作描述，贡献仍是任务特定分类器/提案；#293 [2303.12024](https://arxiv.org/abs/2303.12024)：固定表格对话数据上用稠密表检索 + 文本生成，未提出足以改变检索/生成接口的证据。 |
| 候选与排除的近邻（完整题摘，待校准） | New #251 [CompoDiff](https://arxiv.org/abs/2303.11916v1)：在既有 CLIP 嵌入上训练组合图像检索与负向/掩码条件，有潜在条件表示价值；先核实是否主要由专门数据和任务指标支持，不把局部证据本身当排除理由。 |
| 重要修订信号（尚未关闭） | Replace #390 [DeBERTaV3](https://arxiv.org/abs/2111.09543)、#391 [Sharpness-aware Quantization](https://arxiv.org/abs/2111.12273)、#394 [Dense Retrieval reproducibility](https://arxiv.org/abs/2112.06400)、#423 [Merak](https://arxiv.org/abs/2206.04959)、#429 [Denoised MDPs](https://arxiv.org/abs/2206.15477)、#566 [ElasticViT](https://arxiv.org/abs/2303.09730)：按本窗修订版次与具体改动恢复，不凭版本号判重要或不重要。 |

## 首批复核后的增量

[Zeno 的独立准入](ADMISSION_INDEPENDENT.md)确认首批 11 项，保持 5 条明确排除，重开 #169 与 #251。#169 v1 Table 4 的三模态对照分开用真值类别的提案和最终定位；相同 I3D RGB 编码器下，加光流的 oracle mAP 40.4→48.9，最终 mAP 30.1→39.2，两项增量不是同一指标。#251 v1 §4–5 在固定 CLIP 目标空间测试组合条件；Table 4 把同一合成库也用于 CLIP4Cir 的对照，§5.2 的负文本与掩码主要是示例。两项作为窄候选保留，不从局部证据推出通用光流收益或服务免迁移。

New/Cross 的日期采用公告/精确 v1。DataCite 登记方均为 `arxiv.content`、状态 `findable`；12 项在首次补取的 DOI 集合中，#169 [原 DOI](https://api.datacite.org/dois/10.48550/arxiv.2303.11732)用于同一入口定点复算。Cross 两项的 v1 及原字段已由独立回执另核。

## 有实际含义的 Replace 和抽查结论

本段按原榜记录替换事件的公告归属，按精确版本页核提交记录。提交字段不是发布时间；旧版仅用于判读相邻版本具体增量。

| 原榜 | 版本与人工复核的变化 |
| --- | --- |
| #390 [DeBERTaV3 v3](https://arxiv.org/pdf/2111.09543v3#page=15) | 03-21 05:17:08Z 提交。v2 已有 GDES；v3 新增 Appendix A.3 Table 9，在同一 ELECTRA 复现实验分别比较 ES/NES/GDES，实质收窄“是否依赖 DeBERTa 主干”的结论。入候选，不重评分。 |
| #391 [SAQ v5](https://arxiv.org/pdf/2111.12273v5#page=5) | 03-21 10:31:46Z 提交。与 v4 的固定量化损失平滑相比，新增 LookSAM 式跨步复用垂直梯度方向及 Table 6 的匹配吞吐对照。入候选，不重评分。 |
| #394 [Dense retrieval v2](https://arxiv.org/pdf/2112.06400v2) | 03-21 10:32:23Z 提交。比 v1 的正文结果、结论及引文差异主要为书目/表述调整，原复现实证不是本窗新增；未见改变伪相关反馈采用边界的控制。不入。 |
| #423 [Merak v4](https://arxiv.org/pdf/2206.04959v4) | 03-21 06:05:16Z 提交。v3/v4 两份 13 页，抽取文字按词对齐仅页首 arXiv 版次与日期不同；并行策略和评价段未变。不入。 |
| #429 [Denoised MDPs v5](https://arxiv.org/pdf/2206.15477v5#page=19) | 03-20 18:46:14Z 提交。v4 B.5 概称比较 Fig.2b/2c；v5 纠正 Fig.15 顶行的另一支是去掉 z prior 对 y 的直接条件输入的 2c 改型，并明确主文全为 2b。入候选，作为归因纠错而非新实验。 |
| #467 [PromptCap v2](https://arxiv.org/pdf/2211.09699v2#page=7) | 03-21 12:10:18Z 提交。最初比较新版 Tables 1–3 和 v1 Tables 1–2，只见指标漂移和已有 caption 对照。非作者定点查出 §5.3.2/Table 4 的 Flan-T5-XXL vs GPT-3 固定 caption 读者对照在 v1 无，改变了不同 VQA 任务的读者敏感度判断；作者核回 PDF 后重开入候选，不重复评分，并保留示例预算及模型共变。WebQA oracle 增益不是本日新增。 |
| #488 [Policy Adaptation v4](https://arxiv.org/pdf/2212.07398v4) | 03-21 16:16:41Z 提交。v3/v4 定点查策略/结果/结论，新增以相关工作和引文为主，未见改变反馈机制或结果适用边界。不入。 |
| #515 [PRedItOR v2](https://arxiv.org/pdf/2302.07979v2#page=17) | 03-20 22:00:42Z 提交。v1 主用定性例子；v2 加 Appendix F/Table 2 的 20 底图 × 5 指令、调节概念/结构强度的定量对照，实质给出编辑合规与结构保留的权衡，但不能用于开放世界真实保真保证。入候选，不重评分。 |
| #528 [Vid2Seq v2](https://arxiv.org/pdf/2302.14115v2#page=8) | 03-21 11:01:09Z 提交。作者初看 Tables 1–3/时间编码未变；非作者复核发现 Table 8 补两个同为 314M 的预训练数据对照组，且注明同工具复算外部结果。作者核回 v1/v2 Table 8 后重开入候选，不重复评分。Google [03-17 作者博客](https://research.google/blog/vid2seq-a-pretrained-visual-language-model-for-describing-multi-event-videos/)同家族且窗外，不补证 Table 8 的后续对照。 |
| #566 [ElasticViT v2](https://arxiv.org/pdf/2303.09730v2) | 03-21 10:11:01Z 提交。v1/v2 11 页提取正文差仅版本/日期，Table 2 设备延迟和 Table 3 消融未见变化。不入。 |
| #575 [Instruction Learning survey v2](https://arxiv.org/pdf/2303.10475v2) | 03-21 01:27:16Z 提交。新增统一范式图、分类与例证，未产生新的对照实验或改变学习机制的设计结论。不入。 |

## 机构源：可见切片及恢复限制

- OpenAI：同窗 [Research 原件](https://web.archive.org/web/20230322150954/https://openai.com/research) HTTP 200 读专题内容；[公开 RSS](https://openai.com/news/rss.xml) 共 1492 条有 pubDate，按 UTC 半开窗过滤 0，邻近 [GPTs are GPTs](https://openai.com/index/gpts-are-gpts/)原文日期 03-17。专题卡不等历史全量。
- Anthropic：[最接近原 Research](https://web.archive.org/web/20230322211146id_/https://www.anthropic.com/research) 位于北京时间 03-23 05:11，只能作边界切片；同期 [Claude](https://www.anthropic.com/news/introducing-claude) 03-14 窗外。需同期带日期的目录或具名原发。
- Google：[Research 2023 年 3 月 Blog](https://research.google/blog/2023/03)可见 12 条且无下一页，日标 03-07～03-31，无 03-22，最近相关 [Visual language maps](https://research.google/blog/visual-language-maps-for-robot-navigation/)标 03-23。[3 月 22 日 Pubs 重放](https://web.archive.org/web/20230322153631id_/https://research.google/pubs/) 确定目录身份，[精确 gzip 载荷](https://web.archive.org/web/20230322153631id_/https://research.google/static/data/publications-d2c4a1fce8462d682129c13a076a59d7897e448e3945fc53298aadd6fb63e2be.json) HTTP 200，解压 SHA-256 与文件名哈希 `d2c4a1fce8462d682129c13a076a59d7897e448e3945fc53298aadd6fb63e2be` 相同。15090 条中 128 条 year=2023；没有日级日期字段，只对语言模型/多模态/GPU/生成主题做交叉，一些具名早稿如 [Multiple Exiting](https://arxiv.org/abs/2211.11152)、[Attribution and Fluency](https://arxiv.org/abs/2302.05578)不由该目录改归属。[同期 DeepMind Research 邻回放](https://web.archive.org/web/20230319201853id_/https://www.deepmind.com/research)可见切片，不能填当窗题录。当前实际缺日期源，不是目录载荷取回失败。
- Meta：同窗 [Newsroom JSON](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-21T16:00:00&before=2023-03-22T15:59:59&per_page=100&_fields=link,date_gmt,title) 0；[FAIR 原 Research](https://web.archive.org/web/20230323044146id_/https://ai.facebook.com/research/) 为次日边界的 HTML 目录，Newsroom 空不能代替 FAIR 同期日期。
- 智谱：[ChatGLM-6B 窗内 Git 主支图](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-21T16:00:00Z&until=2023-03-22T15:59:59Z&per_page=100) 4 条。具名 [stream chat 变更](https://api.github.com/repos/zai-org/ChatGLM-6B/commits/ef6b3ff35eab946ce99479ada2154a1fa2318ace)的唯一文件是 `web_demo2.py`：从既有 `chat` 换为既有 `stream_chat` 的界面显示、演示本地目录。不是新增解码或服务协议；Git 图不代表全 Research。Research 精确 URL 可用性回落至 2026，缺同期题录。
- Seed：[2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)同形 `article_type=1,2,3,4` 四调用各 success/total 0/has_more false。只限本次入口可见回填，不外推其他语言/地区或团队。
- 百度：[旧 ERNIE 仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-21T16:00:00Z&until=2023-03-22T15:59:59Z&per_page=100)同窗空响应数组，技术博客精确 URL 最近捕获在 2025；不能据空仓节点宣称没有发布。
- Qwen [具名路线 2023-04-11 官宣](https://home.alibabagroup.com/en-US/document-1582482069362049024)、[Moonshot 发行人定年](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2) 2023 年 4 月成立、[MiMo 官仓](https://github.com/XiaomiMiMo/MiMo)2025 年项目只关闭各自这一路。DeepSeek 官网精确入口可用性无快照，不拿后建 GitHub 组织推断绝无历史研究。MiniMax 英文和中文近邻缓存均 2026；可见门牌不覆盖 2023。
- Hunyuan 用户暂停，未访问、未查 CDX。执行时刻 2026-12-26 09:14～09:29 +08:00；不把缺失题录或检索切片外推为无遗漏。
