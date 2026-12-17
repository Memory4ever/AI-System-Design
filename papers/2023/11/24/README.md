# Daily Research — 2023-11-24

**规范：** V3
**窗口：** 2023-11-23 ～ 2023-11-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:47:50+08:00

## 1. 结论

当窗证据显示：PEFT 产物压缩要按消费路径分别验收；长文档分级检索虽降低输入量，仍可能损失答案质量；同主干提案不免除验证和提交约束。现表有三十五个新稿/扩展稿、两项代码变更、七项实质修订和一项修订结果争议。ComPEFT 已整合 Ch30 并通过独立写后复核，PaSS 的长期规则为 Ch48 已有覆盖。新增材料的独立回核及外部保留见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗前](https://web.archive.org/web/20231122145424id_/https://openai.com/research)/[窗后](https://web.archive.org/web/20231123164526id_/https://openai.com/research) HTML 解压同哈希；当窗 [22 日 22:02:21Z](https://web.archive.org/web/20231122220221id_/https://openai.com/research/_payload.js)、[23 日 08:19:55Z](https://web.archive.org/web/20231123081955id_/https://openai.com/research/_payload.js) 两份载荷均 202,353 B、同 SHA-256。解得 `currentPage=1,lastPage=9,total=166`，两包各 20 条按日期降序（2023-10-03 至 2022-05-28），本窗未命中；11-21 产品语音不属本窗 | 受阻 | [存档脚本](https://web.archive.org/web/20231123195926id_/https://openai.com/_nuxt/useResourceIndexData.dc2ced4d.js)确认默认按发布日期降序和 `?page=`，11-22～24 [第 2 页精确 CDX](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fopenai.com%2Fresearch%3Fpage%3D2&matchType=exact&from=20231122&to=20231124&output=json)实空。只闭最新日期页与两包，不推出目录外或未回放页零。 |
| SRC-ANTHROPIC | [当窗 Research 原页](https://web.archive.org/web/20231123032642id_/https://www.anthropic.com/research)可见前列 10-24 至更早；[新闻索引](https://www.anthropic.com/news?subjects=alignment)相邻 11-21 Claude 2.1 与 12-06 长文档提示 | 受阻 | 研究页窗内一点，不证明抓取之后无新旧页；恢复需窗后相邻快照或对本窗有日期的官方研究发布。 |
| SRC-GOOGLE-AI | [Google Research 11 月博客](https://research.google/blog/2023/11/)及[当月保存的论文目录](https://web.archive.org/web/20231128054533id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json)，2023 年 522 条、主题限缩 72 条，只有年份字段；用官方时钟与 DataCite 定点排除 Debate 的 arXiv 日期 | 受阻 | 目录不能按本窗筛日；Debate 如有当时独立机构正文须另取，不把现代标签当原件。 |
| SRC-META-AI | [窗前研究导航](https://web.archive.org/web/20231122005240id_/https://ai.meta.com/research/)、[11-26 博客回放](https://web.archive.org/web/20231126113541id_/https://ai.meta.com/blog/)均实取；旧 FAIR 主机[窗内前点](https://web.archive.org/web/20231122200829id_/https://research.facebook.com/)及[近窗尾](https://web.archive.org/web/20231123154931id_/https://research.facebook.com/)仅有同六项旧精选 | 受阻 | 两主机分列核查；旧主页非全量、其 `/publications/` 和 `/blog/` 的精确 CDX 无可回放项。恢复条件为本窗可枚举目录/载荷或具名原件，不把缺档当零。 |
| SRC-QWEN | [模型发布表](https://github.com/QwenLM/Qwen#news-and-updates)窗内未列，[Qwen-Audio](https://github.com/QwenLM/Qwen-Audio#news-and-updates)论文和权重为不同窗外事件；官方网页 `commitsRoute` 回显原窗，Qwen/Qwen-VL/Qwen-Audio 默认支 `main/master/main` 均为空、无下一页（[三个确切入口](../_sources/daily-20231124/CALIBRATION.md#实际恢复回执)） | 受阻 | 默认分支窗口已经检查；仍缺同期正式研究目录或具名原件，不由三仓切片推出机构零发布。 |
| SRC-DEEPSEEK | [DeepSeek-Coder 当窗提交](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-11-22T16:00:00Z&until=2023-11-23T15:59:59Z)五条、核 #45/#46 差分；[11-26 旧官网](https://web.archive.org/web/20231126220121id_/https://www.deepseek.com/)为 Coder 动态壳 | 受阻 | 两项按贡献排除；缺具名当日的语言基座/模型技术原件或历史研究索引，旧壳不作全量证据。 |
| SRC-MOONSHOT | [Kimi 平台更新](https://platform.kimi.com/blog/posts/changelog)可见记录均晚于本窗；[机构历程](https://www.moonshot.cn/about)可证 2023 年已有机构，限定日期主题补检未定位本窗原帖 | 受阻 | 需要有日期的该窗长上下文、模型或 Agent 官方技术原件；不以现代 API 更新证明历史无发布。 |
| SRC-TENCENT-HUNYUAN | 按授权保持先前暂停 | 受阻 | 不恢复，不计为已检查。 |
| SRC-ZAI | [官方研究入口](https://www.zhipuai.cn/zh/research) CDX 11-22 至 11-26 未索引到回放；[ChatGLM3 当窗提交](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2023-11-22T16:00:00Z&until=2023-11-23T15:59:59Z) 14 条，四项合并差分止于 #430 | 受阻 | 仓库切片中 #417、#421 入表，#422/#430 排除；历史机构研究需同期目录或具名原件。 |
| SRC-BYTEDANCE-SEED | [Seed 论文目录的数据入口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 加 `x-tt-locale: US` 实取 11 条，按本窗时间戳无匹配；[飞书原发布](https://www.feishu.cn/content/wechat_post_6515) 确认 11-22 | 受阻 | 年度计数 12，明细 11；差额须可核身份、时间或可核计数解释。飞书不是该研究目录条目。 |
| SRC-BAIDU-ERNIE | [千帆官方 2023 年 11 月更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)实取，11-21 与 11-24 两组相邻、无 11-23 行；区分平台预置服务与研究稿 | 受阻 | 仅能关闭平台这张表的日切片；文心研究博客仍缺覆盖当窗主题的历史清单或正文。 |
| SRC-XIAOMI-MIMO | [官方发布历程](https://www.mi.com/global/about/) 与 [原项目](https://github.com/XiaomiMiMo/MiMo) | 不适用 | 指定 MiMo 研究线在 2025 首发，不影响 2023 年小米其他研究的事实。 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog) 与语音/语言/长上下文主题定点检索，[官方 Speech-01 回顾](https://www.minimax.io/news/served-over-2000-enterprise)仅有 2023 年 11 月口径 | 受阻 | 需要该声学模型的同期日级发布或版本说明；飞书集成另日，不证明 MiniMax 同日 release。 |
| SRC-ARXIV | [早窗完整原榜](https://web.archive.org/web/20231123051222id_/https://arxiv.org/list/cs/new)及[近右界原榜](https://web.archive.org/web/20231123155407id_/https://arxiv.org/list/cs/new) 同 567 个号位和 ID 顺序；New/Cross/Replace 三段按约定十二分类主题筛选 | 已检查 | 567 是原榜位数而非候选数；[发现](../_sources/daily-20231124/DISCOVERY.md)与[独立补检](../_sources/daily-20231124/CALIBRATION.md#代表排除与普通遗漏)列筛选范围，LLN 日期保留见 §5。 |
| SRC-OPENREVIEW | 按需定位 [CRATE-MAE](https://openreview.net/forum?id=PvyOYleymy) 与 [LLN](https://openreview.net/forum?id=5nM2AHzqUj) 历史论坛；现有页面访问显示挑战，CRATE 定点 API 403 | 受阻 | 需公开日期与对应精确历史正文，不使用 2024 会务版代替当时投稿。 |
| SRC-LLAMA-CPP | 按需复核 DeepSeek-Coder #45 所指 [#4070](https://github.com/ggml-org/llama.cpp/pull/4070)：PR 首案和回复均可见 11-14，支持早于本窗的预分词方案讨论；11-23 官方 README 并非上游合并 | 已检查 | 只核这个触发的历史 PR 与模型适配，不把其定位作运行时全面发布搜查。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LEO](https://arxiv.org/html/2311.12871v1) | 2023-11-23 | 共享模型分阶段承接三维观测、语言与行动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阶段配置和预算混合，仿真不支持独立执行保障。 |
| [Text-Guided Texturing by Synchronized Multi-View Diffusion](https://arxiv.org/pdf/2311.12891v1) | 2023-11-23 | 每步同步投影到同一已知表面，减少各视角独立去噪造成的纹理冲突；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知 mesh 上的纹理，不是形状或任意视角真实度证据。 |
| [Diffusion-DPO](https://arxiv.org/html/2311.12908v1) | 2023-11-23 | 将图像扩散的不可直接求似然变成可训练的成对目标；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-DPO` [Ch34 去噪 pair margin 与参考模型](../../../../books/part-04-training-system/34-dpo.md)，本次只保留 v1 的受限评价，不双写。 |
| [SPOT! Revisiting Video-Language Models for Event Understanding](https://arxiv.org/pdf/2311.12919v1) | 2023-11-23 | 用同源视频的局部事件差异审计检索，并检验细粒度负样本是否能补足训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定帧采样和场景标注下的评价反例。 |
| [PRAG](https://arxiv.org/html/2311.12955v1) | 2023-11-23 | 查询与私库两边的隐私目标约束向量检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非操作性的威胁模型、单机对照与授权边界。 |
| [How Capable Can a Transformer Become?](https://arxiv.org/pdf/2311.12997v1) | 2023-11-23 | 控制训练组合空间和中间监督，揭示知道原子函数仍不足以保证组合外推；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成函数实验证据，不改通用推理能力边界。 |
| [MultiAPI](https://arxiv.org/pdf/2311.13053v1) | 2023-11-23 | 把调用决策、域、功能和参数分别评估，表明加示例可降低所测功能选择；2 + 2 + 1 = 5 | 标准完成 | 仅报告：构造的文本任务与参数代理，不认证真实工具执行。 |
| [FusionFrames](https://arxiv.org/pdf/2311.13073v1) | 2023-11-23 | 在同管线分开比较时间块和插帧机制的开销及质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限帧率/硬件的分阶段对照，不合并为端到端优势。 |
| [Diffusion Dataset Limitation](https://arxiv.org/html/2311.13090v1) | 2023-11-23 | 沿真实至合成的条件变化隔离分类训练信号与表观质量的差距；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单数据/分类器反例，不全盘否定合成训练。 |
| [Detecting out-of-distribution text using topological features](https://arxiv.org/pdf/2311.13102v1) | 2023-11-23 | 固定 BERT 与评分器时，注意力拓扑和 CLS 的优势随分布距离反转；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据集对照不能推出与分布距离的普遍定律。 |
| [Perceptual Structure in the Absence of Grounding for LLMs](https://arxiv.org/pdf/2311.13105v1) | 2023-11-23 | 同来源分层发现绝对颜色读出与相对描述排序对语义变化不等敏感；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英文字词与匹配代理上的评价反例，不证感知或语言普遍规律。 |
| [White-Box Transformers via Sparse Rate Reduction: Compression Is All There Is?](https://arxiv.org/pdf/2311.13110v1) | 2023-11-23 | 已有 CRATE 同家族的扩展稿增加文本目标对照与解码数学约束；只采用当窗可定位的文本证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：无尺度和训练预算可比的全面语言竞争力，编码结构不重计。 |
| [LIMIT](https://arxiv.org/html/2311.13133v1) | 2023-11-23 | 用同研究的任务分数和开放式裁判检查指令数据子集，实际显示验收排序可反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个 MPT 尺寸与开发评价的反例，不认证固定样本上限。 |
| [ComPEFT](https://arxiv.org/html/2311.13171v1) | 2023-11-23 | 对参数高效更新进一步做发布产物压缩，不必重训原任务模块；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 训练产物压缩](../../../../books/part-04-training-system/30-lora.md#训练产物压缩与训练参数化不能互相追认)补同一三值适配器的发布和合并表示、分账及回退，已独立写后复核。 |
| [TGDoc](https://arxiv.org/pdf/2311.13194v1) | 2023-11-23 | 同训练数据加入定位监督，单独检验回答和定位字段的作用及失败；2 + 2 + 1 = 5 | 标准完成 | 仅报告：文档任务的局部对照，不将可定位等同于正确。 |
| [D3PO](https://arxiv.org/html/2311.13231v1) | 2023-11-23 | 把去噪当多步策略，对步骤建立偏好目标而非独立奖励模型；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md)已论证终局标签继承不能证明中间步骤价值；保留本论文的扩散特化对照。 |
| [Calibration and Alignment](https://arxiv.org/html/2311.13240v1) | 2023-11-23 | 对同一模型链跨训练阶段分任务测置信度质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：跨训练阶段的观测与独立验证目标，不得归因于对齐规则本身。 |
| [CoachLM](https://arxiv.org/pdf/2311.13246v1) | 2023-11-23 | 用人工编辑监督替代先删除低质指令的单一流程，并分开测人工产线与模型评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同批次与自动裁判不足以确立一般性净收益。 |
| [Hyft](https://arxiv.org/html/2311.13290v1) | 2023-11-23 | 用分阶段混合表示压低 Softmax 运算关键路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：FPGA 部件对照不推出 GPU 服务收益。 |
| [Knowledge Graph-based Retrofitting](https://arxiv.org/html/2311.13314v1) | 2023-11-23 | 事实检索从仅看问题改为覆盖初稿断言，所测复杂/简单问答结果可反向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定知识库及小样本的问答反例，不认证事实性或线上成本。 |
| [Large Language Model is a Good Policy Teacher](https://arxiv.org/pdf/2311.13373v1) | 2023-11-23 | 先以语言教师启动学生策略，再由环境反馈修正教师，展示无需把教师服务变成常驻决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小型任务和预制技能库支撑的有限证据。 |
| [LucidDreamer: Domain-free Generation of 3D Gaussian Splatting Scenes](https://arxiv.org/html/2311.13384v1) | 2023-11-23 | 用已有点云约束局部视角补全并初始化 3DGS，将新内容生成与已有几何继承分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：画面代理与初始化对照不证明几何准确或任意域。 |
| [Confidant](https://arxiv.org/pdf/2311.13381v1) | 2023-11-23 | 在跨终端流水和端内异构后端分别分摊内存与计算，且权重版本占用抵消部分按设备数分摊的收益；2 + 2 + 2 = 6 | 深入完成 | 仅报告：摘要与正文对最大加速的口径冲突，以 BERT 单批微调计时为限。 |
| [PG-Video-LLaVA](https://arxiv.org/pdf/2311.13435v1) | 2023-11-23 | 将视频语言输出转成实际可跟踪的对象定位，并把问答和定位分开测；2 + 2 + 1 = 5 | 标准完成 | 仅报告：所测组合效果，非原生音频能力或新追踪器。 |
| [Bitformer](https://arxiv.org/pdf/2311.13502v1) | 2023-11-23 | 用二值表示改变注意力计算资源，同时 FPGA 对照有 BRAM 反退与 DSP 百分比冲突；2 + 2 + 1 = 5 | 深入完成 | 仅报告：确定原图计数与反侧，不采用宣传百分比或普遍加速。 |
| [Naturalness of Attention](https://arxiv.org/pdf/2311.13508v1) | 2023-11-23 | 同 CodeBERT 的变换后范数代理能修正仅凭注意力权重的语法对齐解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部语法相关和层内最大值不是因果。 |
| [LM-Cocktail](https://arxiv.org/pdf/2311.13534v1) | 2023-11-23 | 以少量目标域样本给跨域专家加权，或用底座插值缓和专项/通用回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同构权重融合的局部对照，不改逐任务上线门槛。 |
| [ADriver-I](https://arxiv.org/html/2311.13549v1) | 2023-11-23 | 把生成的状态反馈给控制预测，显露自生成轨迹中的误差传播；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只验证近程生成和有限演示，不认证稳定闭环或实际驾驶。 |
| [D³: Drilling Down into the Discourse Structure](https://arxiv.org/html/2311.13565v1) | 2023-11-23 | 用篇章层级减少送给模型的段落，证据命中接近对照时答案仍可退步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受章节可用性及任务检索覆盖限制，不把 token 换成实际费用或墙钟。 |
| [WildFusion](https://arxiv.org/pdf/2311.13570v1) | 2023-11-23 | 不要求全局规范位姿，将单目深度先验和视点空间 latent 结合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视点和代理指标不能认证几何真值。 |
| [PaSS: Parallel Speculative Sampling](https://arxiv.org/html/2311.13581v1) | 2023-11-23 | 同一目标模型通过已学习的 look-ahead 提案并二次验证，省掉独立 draft，但不省验证或草稿成本；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#同一-ar-backbone-也可以承担-masked-multi-token-proposal) 已载同主干提案与核验分责，v1 伪码疑点仅报告。 |
| [Diffusion error bounds in the log-concave case](https://arxiv.org/pdf/2311.13584v1) | 2023-11-23 | 将初始化、score 偏差和离散步长放进同一非渐近误差界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：强对数凹假设的分析约束，不对应真实多模态数据。 |
| [User-guided Page Merging for Memory Deduplication in Serverless Systems](https://arxiv.org/pdf/2311.13588v1) | 2023-11-23 | 在温态图像推理函数的短生命周期中，改变共享匿名页的发现成本并测整机内存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定容器/CPU 内存，不认证跨租户共享或 GPU 模型内存。 |
| [Visual In-Context Prompting](https://arxiv.org/pdf/2311.13601v1) | 2023-11-23 | 以参考区域和不同查询形式实现开放集视觉提示，并复用参考表征到视频；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分割数据与参考条件依赖，不推通用 ICL。 |
| [Retrieval-Augmented Layout Transformer](https://arxiv.org/html/2311.13602v1) | 2023-11-23 | 在 GAN 与扩散版式生成器分别比较检索条件，出现分布指标提升和内容遮挡反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：版式任务下的外部模板证据，不推广到各域或等读入预算。 |
| [ChatGLM3 #417：非流式响应的空白裁剪](https://github.com/zai-org/ChatGLM3/pull/417) | 2023-11-23 | 服务端新增非流式输出裁剪，同时提高 FastAPI 声明下界；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本兼容与文本保真修订，不认定所有部署或两条输出路径等价。 |
| [ChatGLM3 #421：base 微调示例](https://github.com/zai-org/ChatGLM3/pull/421) | 2023-11-23 | 原入口传递显式 checkpoint 路径；合并后仍读取该值却不传给训练器，改变示例代码的恢复路径；2 + 2 + 1 = 5 | 深入完成 | 仅报告：`TRAIN-CHECKPOINT` 已要求验证实际训练状态；本项只反证示例参数能自动兑现恢复，不改训练系统一般契约。 |
| [FreshLLMs v2](https://arxiv.org/abs/2310.03214v2) | 2023-11-23 | 重要修订：已有 freshness 评估之外，增加针对严格与宽松口径的自动判分及与人工的一致性；不重复评分 | 深入完成 | 仅报告：100 份回答的一致性对照不能替代跨人口与时效验证。 |
| [On the Representational Capacity of Recurrent Neural Language Models v3](https://arxiv.org/abs/2310.12942v3) | 2023-11-23 | 重要修订：重写空输出 RNN 与自动机的强/弱等价和包含关系，并区分 EOS 与几乎必然停止；不重复评分 | 深入完成 | 仅报告：理论范围纠错，不推有限精度、固定计算预算或线上表现。 |
| [ProlificDreamer v2](https://arxiv.org/abs/2305.16213v2) | 2023-11-23 | 重要修订：为既有 VSD 增 3D 渲染与二维参考分布的有界量化比较，增加 mesh 几何阶段反例；不重复评分 | 深入完成 | 仅报告：新增代理指标及局部反侧，不改 3D 几何和生产验收要求。 |
| [DNA-TEQ v2](https://arxiv.org/pdf/2306.16430v2) | 2023-11-23 | 重要修订：增加相对 INT8 的 CPU 实测反侧和特定存储架构模拟；不重复评分 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` 已有同形状完整执行的口径，历史定制架构不验证现代设备。 |
| [Exploring and Characterizing LLMs for Embedded System Development and Debugging v2](https://arxiv.org/html/2307.03817v2) | 2023-11-23 | 重要修订：新增用户研究对无 GPT 和仅 GPT 的统计，后者不支持流程额外收益；不重复评分 | 深入完成 | 仅报告：任务评分不是独立受试者；无可靠的因果或运行安全结论。 |
| [BLIVA v2](https://arxiv.org/pdf/2308.09936v2) | 2023-11-23 | 重要修订：扩充文字密集任务，出现同基座局部提升与相对更强基线的反侧；不重复评分 | 深入完成 | 仅报告：仅有新版评价扩样，不重报视觉编码设计。 |
| [Faithful Explanations of Black-box NLP Models v2](https://arxiv.org/html/2310.00603v2) | 2023-11-23 | 重要修订：新增用模型预测概念取代人工概念标签的独立对照，并明确识别假设；不重复评分 | 深入完成 | 仅报告：受控 CEBaB 匹配结果，不认证无监督泛化或真实因果。 |
| [JARVIS-1 v2](https://arxiv.org/abs/2311.05997v2) | 2023-11-23 | 重要修订争议：铁镐任务的部分文本记忆消融数值及相对排序不同；不重复评分 | 争议 | 暂缓：缺表图差值的对应协议、修正说明或可对齐结果，不采用增益范围。 |

## 4. 证据与知识整合

### [LEO](https://arxiv.org/html/2311.12871v1)

v1 §2–3 将三维观测与语言先对齐，再用视觉、语言和动作指令调优同一模型。约 7B 参数中更新约 142M：点云编码器和 LLM 主权重保留，更新二维视觉侧、空间模块及语言侧 LoRA；生成的动作文本仍须解释成环境支持的预设动作。§4.4 Fig.4 去掉具身数据、去掉对齐阶段、减少指令数据的三组改变了训练人口或预算；加入具身数据对部分感知任务也有反侧，不能把差异全归空间模块。附录 A.2 的计数 0.5741→0.7802 是生成监督数据的正确率，非模型在线任务成功率；导航与操作结果不用于实物安全保证。

### [Text-Guided Texturing by Synchronized Multi-View Diffusion](https://arxiv.org/pdf/2311.12891v1)

v1 §4/5：给定 mesh 把各视角去噪结果同步回投到共享表面，减少先后作画的顺序冲突；Fig.8 同样以三维一致的初噪声起步，不做同步却仍出现重影，说明只共用种子不足。Fig.9 在视角重叠低时再比较跨视角注意力复用，不是全面反侧消除。表 1 的 61.6550 对 Text2Tex 74.9667 是渲染与 SD+ControlNet 样本的代理 FID，不是几何真值；最近的 TexFusion 只比较相似 mesh 的定性图，不可取同协议优势。深度不连续、物体底部的偏置仍可失败；只有已知几何的纹理协同证据。

### [Diffusion-DPO](https://arxiv.org/html/2311.12908v1)

v1 Eq.14：从成对数据采样同一扩散时间步，对已选和未选图像分别计算训练模型与固定参考去噪器的误差差，再比较两侧差值。这是基于变分近似的离线训练目标，不等于可直接计算的精确图像对数似然或 KL 保证。§5 的 851,293 个非平局 pair 来自 58,960 个 prompt 和特定图像生成器；不把过滤掉的平局看作人类一致性。训练 SDXL-1.0 base 时报告 16 张 A100 和每个全局 batch 2,048 对，不提供这里所需的部署吞吐/SLO。

图 3 对 SDXL-base 的总体偏好为 PartiPrompts 70.0%（1,632 个 prompt）、HPSv2 64.7%（3,200 个），每对五评审多数判定；图 4 加 refiner 是另一条多阶段基线，不与图 3 合并或解释成等成本。500 个验证 prompt 的 PickScore 中位数用于选 checkpoint，其评估器接触 Pick-a-Pic v1，不能替代最终人工比较。结果只覆盖这些标注人口和生成配置。`TRAIN-DPO` [Ch34 已有的扩散 pair 论证](../../../../books/part-04-training-system/34-dpo.md)直接说明 chosen/reference 与 rejected/reference 的差异、噪声/时间绑定及代理与人类评价的边界；本日没发现需改写该机制的增量，不在 Ch24 重新解释偏好训练。

### [SPOT! Revisiting Video-Language Models for Event Understanding](https://arxiv.org/pdf/2311.12919v1)

v1 §3 Fig.2/Table 8–9：ActivityNet 与 MovieGraphs 在同源视频内构造不同事件属性的描述差异，用 Recall@1/@5 的相对变化测检索敏感性。部分时间与邻接变化接近零或反向；相对差值不是事件理解的绝对正确率，也不能从当前采帧/描述器的失败定位到基础视觉编码器。§4 表 10：冻结经后训的视觉及文本编码器、另训练 QA decoder，在 AnetQA 选出的测试子集，以同类对比目标加 hard negatives，时间问题 29.18%→33.63%，反事实 3.80%→5.55%，整体 21.47%→22.34%。后训四帧、batch 64、2 张 A100；标签和场景图构建费高，差分不能自动清除文本线索，远不到一般视频事实能力或统计稳健性结论。

### [PRAG](https://arxiv.org/html/2311.12955v1)

威胁模型要求各方遵守协议及服务器诚实多数；库构建和离线准备并不在查询计时中。在同一台 2.2 GHz Xeon Silver 模拟多进程，作者报告对明文 IVF 近似输出的平均召回大于 99%，这不是对完整精确检索的召回，Fig.3 明示少检搜索空间可能损失结果。精确方案在十万条合成索引的 top-1/top-5 可达约 10 秒，但不是 WAN 或多租户 SLO。更快的版本有更弱的查询隐私，不能把它与严格分支合并成同等保证；计算和检索只处理一个问题，不取代授权或结果释放的访问控制。仅保留非操作性的防御判断。

### [How Capable Can a Transformer Become?](https://arxiv.org/pdf/2311.12997v1)

v1 §3–4 用长六 token 的合成输入及可枚举的置换/双射，为给定格式生成十万训练样本，每个组合用一千组输入、按末六 token 平均准确率评估。Fig.4 中五步同序组合同一设置下，单独原子函数的 21-base 不能外推，加入随机组合并监督中间输出后 100 个训练组合可覆盖受测 3,125 个组合；Fig.6 左无中间监督即使用 2,000 个组合仍未泛化，右侧两个正交函数较短时却能直接组合。Fig.5 乱序和更深组合出现退化。中间监督意味着不同目标 token 数及推理步骤；不要把差额全归某个提示词形式，或把封闭群的结果写成现实任务推理保证。

### [MultiAPI](https://arxiv.org/pdf/2311.13053v1)

v1 §3–4 表 2 用自然语言请求和构造的 API 目录，不向模型提交原始媒体。固定不启用 function calling 的 GPT-3.5，对调用与功能选择的正确率分别为 99.82%/52.94%；加 ICL 后是 99.47%/48.35%，域标签另计；启用 function calling 的基线为 99.11%/55.53%，不把不同模式混成单调结论。表 3 对文本参数采用 exact match、ROUGE 或相似度，不能替代参数绑定后的工具执行。该数据含合成任务且错误模式依赖具体例子，不能推“上下文通常有害”。

### [FusionFrames](https://arxiv.org/pdf/2311.13073v1)

v1 §6.1 表 1，均为 100K 步的预测方案，从时间层到 1D 时间块的 UCF-101 FVD 659.612→545.184、IS 19.663→23.063；220K 步的 433.054 不能当等训练预算的块收益。§6.3 在同一生成关键帧的 2,048 个视频做两段插帧对照，30 fps 时本文/实现的 masked baseline FVD 433.054/550.932；Fig.7 在 A100 80 GB 区分关键帧和两段插帧，较少时延只在该流水测得。6600 对、31 位标注者的偏好比较另计。不用不匹配的公开视频基线或现时权重日期重写 v1 的归属和贡献。

### [Diffusion Dataset Limitation](https://arxiv.org/html/2311.13090v1)

v1 §4.2 表 2 同为 ResNet-18/CIFAR-10 真测试集、训练 100 epochs。训练样本从完全真实经重建逐步到完全合成，89.52% 降到 84.15%，介于两端的三档也依次下降。去噪起点同时改变剩下的真实输入信息与生成分布，不能从分数独证所有代理或模型中存在同一机制；但为“拟真=可替换训练集”提供反侧。

### [Detecting out-of-distribution text using topological features](https://arxiv.org/pdf/2311.13102v1)

v1 §III–IV 表 I 将同一预训练或微调 BERT 的注意力图拓扑特征与 CLS 向量交给同类距离评分器；两路都按 ID 验证集特征标准化，FPR95 是门槛保留 95% ID 时误接收 OOD 的比例。微调 BERT/KNN：远分布 IMDB 的 FPR95，拓扑 8.4% vs CLS 91.6%；近分布 CNN/DailyMail 则是 90.9% vs 21.5%。这证明所测特征/语料的相反排序，不证明数据距离是唯一原因；长度、新闻文体或语法分布可同时变化。UMAP 投影不替代同阈值结果，例子数与硬件成本不用于部署承诺。

### [Perceptual Structure in the Absence of Grounding for LLMs](https://arxiv.org/pdf/2311.13105v1)

原榜 New #145。v1 §4 在同一众包 ColorNames 里分开测表示到色点的映射与两条描述之间比较词的排序。BERT-large 的描述含／不含颜色词时，线性映射的平均 R-score 为 0.401/0.381；表 4 在同一黄色簇，香蕉子组与合并三个子组的 alignment 为 0.737/0.453、比较词 MRR 为 0.881/0.681。两任务及量尺不同，不比较差值大小以证明某种感知机制；比较词标签还来自颜色距离匹配，FastText 是较强基线。专名、词数及标注主观性仍共变，旧 Munsell 与这里的众包命名也不等配。不由能排序推出能恢复感知空间，也不把映射退化当视觉缺失的因果证明。

### [White-Box Transformers via Sparse Rate Reduction: Compression Is All There Is?](https://arxiv.org/pdf/2311.13110v1)

同家族的[六月稿](https://arxiv.org/abs/2306.01129v1)已给编码器的压缩/稀疏交替及视觉结果，[八月稿](https://arxiv.org/abs/2308.16271v1)已有监督训练下的视觉分割证据。本窗正文自引 [CRATE-MAE 前稿](https://openreview.net/forum?id=PvyOYleymy)，解码器首公开存疑，不用作独立新贡献；即使只看本版 §3 Remark 7，也只近似逆、不绑定编码与解码权重。采用本版 §4.1 文本对照：Table 6 的四项测试交叉熵 GPT2-Base 平均 3.87、CRATE-GPT2-Base 4.61，且基线是既有 GPT2 再对 OWT 微调、CRATE 从 OWT 预训，非同语料与训练预算的替换实验。支持可迁移到文本目标，不支持从可解释推导推数值等效、普遍优越或精确可逆。

### [LIMIT](https://arxiv.org/html/2311.13133v1)

v1 §4–5 Fig.3–4：MPT-30B 的 Instruct-v3 1,000 样本子集在 Gauntlet 平均可接近 56,200 样本完整集，表 S4 的单项 MMLU 却为 0.481 vs 0.502；不写“所有任务等质”。反向对照是在 300 个 LIMA prompt 上的 GPT-4-0613 成对裁判（三次生成、排除平局、答案位置随机）：30B LIMA 相对完整 Instruct-v3 胜 60.7%，相对子集为 79.5%。同域偏好和回答风格不是人工评价；作者另在 300 条 Instruct-v3 prompt 上报告趋势仍在，不能直接推出其他裁判或生产负载同样排序。

附录 E 的训练为 8 张 A100；MPT-7B 与 30B 用的优化器/批大小不同，选点又以 Gauntlet 为据，30B 全量与子集选中点分别实际处理约 112,400 与 6,000 个样本（含重复），不是等 token/等算力消融。可保留的选择约束是针对验收目标检查数据成分与常规任务反退，不是缩到某个阈值后的通用保证。

### [ComPEFT](https://arxiv.org/html/2311.13171v1)

v1 §§3.2–3.3 将已训练 PEFT 增量按幅值保留部分坐标，以三值符号及缩放量编码；Golomb/熵估算的紧凑表示与供计算使用的正负位图（`2d+16` bits）是同一近似向量的两种表示，字节与解包成本不同。§4.1 表 1：同一 65B 基座与已有 QLoRA 产物，八行平均从 1.49 降至 0.058 GB（约 26 倍），MMLU 5-shot 均分 59.29→63.45；110 MB 是 FLANv2 单行，其分数是 62.72→64.61。需要验证集选择密度与缩放；A6000 48 GB 是 QLoRA 实验设备，表中没有网络、合并吞吐或部署时延实测。

反侧：7B Alpaca 40.72→39.95；表 2 T5-Base LoRA 6.19→0.35 MB、七项 GLUE 均分 79.2→78.1，T0-3B 33.75→2.60 MB、89.5 不变。§4.3 文字称 12 项中 9 项改善，表 3 按显示精度逐格对各自未压缩 TA/TIES 基线实为 **8 提升、1 持平、3 下降**；持平格为 T5-Base LoRA/TIES 49.2→49.2，只能说 9 项未降。`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#训练产物压缩与训练参数化不能互相追认) 已落同一近似适配器的两类消费表示、字节和解包/算子分账、原适配器回退；[写后复核](../_sources/daily-20231124/CALIBRATION.md#ch30-写后复核compeft-177)确认没有把它写成无损、训练峰存回收或实测合并提速。

### [TGDoc](https://arxiv.org/pdf/2311.13194v1)

原榜 New #186。v1 §§3、4.4–4.5 让模型在回答文字之外预测图中位置；表 4 同用两批新增预训练/微调数据，`Ours w/o box` 到 `Ours` 在 DocVQA 7.06→7.25、POIE 8.24→9.08（表列准确率）。这隔离的是加入定位监督的局部对照，不表示目标和算力预算相同；Fig.7 的框可偏离或只覆盖部分文字，多步推理也可能因错误定位变差。把位置作为可单独检验的字段，不作为答案正确证明。

### [D3PO](https://arxiv.org/html/2311.13231v1)

v1 §4 将每一步去噪表为 MDP 动作，以策略与参考的相对信号承接偏好。Proposition 2 的近似界依赖轨迹回报近似正态、Q 有界与方差；Eq.14–15 把最终图像的成对标签沿 20 步轨迹继承为各子段的偏好，不新增可信的中间标签。§5.2 部分数据反复重采并把上轮模型用于下一轮，不是 Diffusion-DPO 的固定数据和参考配置。§5.2.3 的训练每轮 4,000 个 prompt、16 位评审；Fig.7 最终对照另用 1,000 个 prompt 和七位评审、允许平局，Table 1 的 86.8% vs 8.4% 不与自动指标或 Diffusion-DPO 胜率合并。§5.1 既有目标给相对优劣，不能将“无单独训练 reward model”扩为无监督、无标注或更低系统成本。Ch34 已讨论终局偏好继承、跨状态对照及参考归一不自动成立，不需将相同约束重写进 Ch24。v2 的 11-23 提交发生在已恢复的 v1 原榜之后，缺当窗该版公告，只使用 v1。

### [Calibration and Alignment](https://arxiv.org/html/2311.13240v1)

§3–6 用 ECE 与可靠性图评估语言建模、事实生成、多任务理解，各任务的信心定义不同。§6.2/Fig.5 显示从 LLaMA 起点做 Alpaca 或 OpenAssistant 指令微调时，LoRA 多数配置比全参微调少退化；附录 A 表 2 的全局 batch 都是 128、训练三轮，但两种方案的学习率、调度器和更新参数不一致。Fig.6 的 t-SNE 只展示数据分布样貌，不能单独证明数据多样性是因果。§6.3 在该 Alpaca 三轮基线后再加 RLHF，观察到 ECE 未继续明显退化，不等 RLHF 改善所有校准；附 Fig.12 的准确率也不能替代 ECE。这是按训练阶段与评价任务分别核验的反例，不是普遍分类校准结论。

### [CoachLM](https://arxiv.org/pdf/2311.13246v1)

v1 §III–IV：小批人工示例监督编辑器，对现有指令对作修改而不是全部丢弃；约 1.3% 无效回填，另对训练见过的输入保留原版本；平均答复长度从 43.9 到 143.1 词，质量与详略存在混杂。Fig.5 的 17.7%→78.9% 分母为 ALPACA52K、指标为 ChatGPT 评定超过 4.5，并非人类正确率；表 VIII 是另一 PandaLM 裁判。§V 另有约 4 万条批次，1 张 A100、batch 32、编辑 1.19 条/秒；人工约 80→近 100 条/人日仍有人员熟练度影响，论文扣除后估 15–20%，非随机同批对照。保留人审验收不变这一约束，不把自动编辑视为真值或省掉人工。

### [Hyft](https://arxiv.org/html/2311.13290v1)

v1 §4.2 的性能对照在 Xilinx xc7z030/Vivado、输入向量长度 8 做算子级比较，资源计 LUT/FF 而不是 GPU 芯片面积或模型开销。训练证据是另一个 BERT/GLUE+SQuAD 3 epoch 微调、batch 32 的精度对照；原模型与 Hyft16/32 局部接近不等任意训练规模等质。不能把两组测试拼成 BERT 已端到端快 20 倍。

### [Knowledge Graph-based Retrofitting](https://arxiv.org/html/2311.13314v1)

原榜 New #233。v1 用初稿中的断言补充只由用户问题提供的检索线索，再查 Wikidata、核验并按证据修订。§5 表 1 的 QKR 使用相同实体检测和事实选择，但从原问题出发；ChatGPT/Mintaka 的 F1 54.6→60.8，而 text-davinci-003/Simple Question 62.0→57.6。三数据集各取 50 个样本，Mintaka 仅英语，EM 与 F1 不混用。增加生成与查询不是等预算对照，知识库覆盖不足时也不能用修订流量代替有效证据。保留按任务难度评估事后核验的条件，不授通用事实性。

### [Large Language Model is a Good Policy Teacher](https://arxiv.org/pdf/2311.13373v1)

v1 §4–5 先用 LLM 教师选择已有高层技能来启动 PPO 学生，再逐渐撤掉教师，只从环境反馈更新。Fig.3 的三类 MiniGrid 对照包含无教师同类 RL 与纯教师；ColoredDoorKey 平均回报约 0.52→0.77 是教师与最终学生之比，并非相同在线调用预算的等价成本。已有技能库、状态文字表示和环境回报也是先验；不能从“后期移除教师”推出启动标签免费、开放环境能力或现实安全。

### [LucidDreamer: Domain-free Generation of 3D Gaussian Splatting Scenes](https://arxiv.org/html/2311.13384v1)

原榜 New #262。v1 §3 用已有点云投影约束下一视角补全，再把新增点与旧点对齐后用作 3DGS 初始化；旧投影提供锚点，不等新区域有真实深度。表 1 RGBD2→本文 CLIP-Score 0.2035→0.2110，CLIP-IQA quality 0.1279→0.6161；分别是语义和画面代理，且分辨率不同。表 2 的初始化对照在同为 1,000 个优化步时，COLMAP→本文点云得到 PSNR 23.15→32.59；它换的是整套初始化，不是对齐算法的单因素测量。Fig.6 的有无遮罩只给局部视觉反例，不作为几何测量。作者 Pages [11-22 初始提交](https://github.com/luciddreamer-cvlab/luciddreamer-cvlab.github.io/commit/1aaa8abf754ca77df0e77536744d799fa4538217)只加 README，[11-23 05:42:10Z](https://github.com/luciddreamer-cvlab/luciddreamer-cvlab.github.io/commit/76c86abd26da00fe2ea297d76abf8d25336a0acd)才加 `index.html`；提交不单独证明可访问日，采用同窗原榜 v1，不把当窗 v2 提交或后来代码发布计为第二事件。

### [Confidant](https://arxiv.org/pdf/2311.13381v1)

v1 §3.3/§4：MNN 2.7.0 上端到端的跨端切分通过 HTTP 传递，端内分头依本地后端 profile；两者不是同层/同基线优化。Fig.5 的 batch 8 减 45.3% 是三台手机的平均内存对单机内存，1F1B 要保留权重版本及中间状态，非总内存减 45.3%。Fig.6 在 M1 MacBook Pro 只测单层 12 头 CPU+Metal 对单后端，不是下个图的实机分布式设置。§4.4 与 Fig.7d 的最大 8.03× 比单手机、2.09× 比三机单后端 pipeline，正文计的是 CoNLL-2003 BERT 微调单批前/反向，摘要把 8.03× 写作推理；不采用该标签，也不合并各图最大值，不推时变带宽、大模型或商用 SLA。

### [PG-Video-LLaVA](https://arxiv.org/pdf/2311.13435v1)

v1 §3、§4.2–4.3：把语言输出中的指称交给现有视觉定位及跟踪，音频通过转写文本加入。表 2 在作者从 VidSTG 与 HC-STVG 派生的测试上，7B→13B 分别为 34.2→35.1 与 28.3→27.3，规模排序不一致。表 1 的问答重评分是另一条证据，Vicuna-13B-v1.5 替换 GPT-3.5 便于固定版本，不认证人类一致性；定位提升也非单独隔离 tracker 或音频的因果。按项目作者、ID 和输出契约与同名 Video-LLaVA 分开。

### [Bitformer](https://arxiv.org/pdf/2311.13502v1)

v1 §V-F Fig.5 的 ZCU104 注意力比较，从常规数值乘法转入二值表示与按位相关，改变模型数值及硬件实现；不能把位级算子与完整模型 GOP/s 互换。图示周期 169.21→144.68（单位十万周期，约 14.5% 降低）、BRAM 236→244；DSP 是 46→27，按基线为约 41.3% 降低，不是正文声称的 70.4%。分类结果为另口径，不证明 FPGA 端到端同质量、实板功耗或服务收益。只使用图内计数，文字百分比需作者解释才重开。

### [Naturalness of Attention](https://arxiv.org/pdf/2311.13508v1)

v1 §3 Fig.4 对 Python/Java 样本用固定 CodeBERT，把仅权重的连接与计入 value 变换范数后的连接各自对齐 AST 边。Fig.4 Python 第 2 层按头取最大值为 54.8% vs 83.4%；其它层存在相反次序，且范数先归一再取高置信连接，不能解释为全体 token 影响或干预效应。不用于审计程序推理的正确性。

### [LM-Cocktail](https://arxiv.org/pdf/2311.13534v1)

v1 §2 的一般式用目标域留下的少量样本估专家 loss 再加权，同构、可直接混合的参数是前提；§2.3 只有单专家时反而采用默认 0.5 的基座插值，不应把该收益归功于五样本权重搜索。表 3 的专域不是都无损：AG News 微调 94.42、插值无 ICL 为 56.63、加了 ICL 为 90.86；同表将基座 46.60 与基座加 ICL 的 58.61 分开。报告从“保证保留”收缩为对候选权重和每项评估做回归，不能用平均谈所有任务，也不能忽略额外示例或模型可混合限制。

### [ADriver-I](https://arxiv.org/html/2311.13549v1)

v1 §3/§4.5 将控制预测与视频生成分成各自训练的模型，Fig.7 把所生成的下一帧反馈给预测器，是有限示例，不是长期在线闭环实测。表 6 的 nuScenes FID/FVD 5.5/97 是四帧输入、四帧输出；DriveGAN 与 DriveDreamer 的输入先验及 12 帧输出不同，不能从排行榜归因于控制机制。作者指出控制迅变时生成帧可能扰动下一时刻预测，未建模路线约束。只保留“可递归执行不等于稳定”的系统边界，不用于道路安全或部署。

### [D³: Drilling Down into the Discourse Structure](https://arxiv.org/html/2311.13565v1)

原榜 New #312。v1 §3.3 先按篇章结构选节，再读段落取证；早期漏节不能靠已裁窄的候选补回。QASPER 表 1 的优化 map-reduce→D³-Base，Evidence F1 50.11→49.92、平均 processed tokens 7491.97→1980.94、API calls 3.69→1.99，但 Answer F1 50.13→47.45。表 2 的 HotpotQA-Doc 中单用 D³ 的 Answer F1 是 23.55，另加 self-ask 才是 43.45，不能将后一行归给选节。token 和调用数不是实测延迟/费用；没有可靠章节或需要跨节证据时，保留更宽检索作为替代。

### [WildFusion](https://arxiv.org/pdf/2311.13570v1)

v1 §3 将输入与单目深度先验编码在视点空间，不要求跨对象规范位姿，但“无位姿标注”不是不需要几何信号。§4 表 1 在 1,000 张留出图的受限新视点测 nvFID；表 4 是低分辨率、较小模型的 SDIP Dogs 累积消融，增加新视点判别器 NFS 10.3→37.0、nvFID 53.2→61.1 反而变差，再增加 ViT 结构后为 33.9/48.3。不能将单个指标改进解释成几何准确。§4.2 还明示 ImageNet 上 FID 可落后于较缺多样性的基线，不把 FID 与覆盖等同；不外推大视角/任意物体或实际三维测量。

### [PaSS: Parallel Speculative Sampling](https://arxiv.org/html/2311.13581v1)

v1 §§2–3：同一个 backbone 先为当前前缀出正常下一 token 和一批 look-ahead embedding 提案，再用正常 token 及提案前缀核验，适配新增 `L * d_emb` 参数。接受分母须对应实际采样提案的原始上下文，拒绝时用目标减实际提案的归一化正部。算法 1 在接受循环写 `x[n+t]` 又递增 `n`，下一轮混用两种位置，拒绝分支不明示推进提交位置，全接收后的 bonus 也混用更新后的起点与整段偏移。伪码不能照录为 exact 实现；没有证据说未公开的实施也有错，HumanEval 接近也不能证明等分布。[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#同一-ar-backbone-也可以承担-masked-multi-token-proposal)已承载同主干提案、验证分责，以及实际提案、残差和原子提交的不变量；v1 特化只作报告，只有确版实现或作者勘误闭合这些路径才重开 exact 主张。

表 1 用复现的 LLaMA-7B、两个数据集各 200 个抽样、输入 32 token、最多输出 512、通常 top-k 10。The Stack 温度 0.8 的普通/固定 [UNK]/学习提案为 12.52/12.25/9.79 秒；深度从 6 到 8，9.66→9.94 秒反退。硬件、精度和并发未披露到可复现程度。两次调用各有正向输出不意味着额外 token 的 attention/KV 操作免费，不能采用 v1 的“保证不减速”，也不用后出的实现替代 v1。

### [Diffusion error bounds in the log-concave case](https://arxiv.org/pdf/2311.13584v1)

v1 §3：Gaussian 示例 Theorem 3.1 将 Wasserstein-2 上界拆为终止时间、SGLD 优化和 Euler 离散误差，显式界需要其可控的 score 参数化及优化条件。一般强对数凹情形 Theorem 3.11 的 Eq.22 分开初段截断、终端分布、score 误差和数值步长，但 `εSN` 是假设控制的逼近误差、有依赖时间的常数，不是对任意神经网络训练成功的定理。将各误差预算当成可分核验的理论例子，不据此给真实图像分布的采样步数。

### [User-guided Page Merging for Memory Deduplication in Serverless Systems](https://arxiv.org/pdf/2311.13588v1)

v1 §IV/VI 由应用告知内核候选范围，省掉常规后台扫描的等待，但去重验证、页表和管理结构仍计费。Fig.5–6 在同一台修改内核的 Linux 机器用 Docker 各做五次调用测温态，16 个同类 AlexNet 容器总内存可降 55%；ResNet 相同时是正文约 20%（图中 21%），容器 PSS 降 26.4% 而非同一个分母。由原基准估出的可额外容纳容量不是实际部署并发。只保留同函数和已有信任边界内的 CPU 证据，不能扩成跨租户安全保证，非 GPU 权重或 KV 复用证据。

### [Visual In-Context Prompting](https://arxiv.org/pdf/2311.13601v1)

v1 §2–3 将输入标记（点、框或笔划）对应的参考区域压入提示表征，通用与指称分割的查询分开；视频复用历史预测区域，默认保留八个位置的参考而非重新训练视频模型。表 1 在 COCO+SA-1B 训练后同一组权重 COCO 57.7 PQ、ADE20K 23.2 PQ，是不同数据域，不直接当同基准差分。表 3 的视频零样本仍需要首帧提示，且不能把有视频训练的基线当等训练预算；表 4–5 双查询及 CLIP 特征替换对照说明通用语义提示不直接等于精确几何引用。

### [Retrieval-Augmented Layout Transformer](https://arxiv.org/html/2311.13602v1)

原榜 New #332。v1 §3 将同类素材构图的检索布局交给生成器作额外条件，不直接照搬 top-1。表 3 在 PKU 将检索分别加入 CGL-GAN 和 LayoutDM：前者 FID 34.51→13.28，但内容遮挡指标 Occ 0.138→0.144 退步；后者 FID 27.09→10.03、Occ 0.150→0.123。[附录表 D](https://arxiv.org/html/2311.13602v1) 的 CGL 无约束设置中，真正的反例也是 CGL-GAN：FID 66.75→60.67，Occ 0.157→0.172、可读性惩罚 Rea 0.0237→0.0245 均退步；同设置 LayoutDM 的五项指标均改善（如 FID 2.36→1.97、Occ 0.127→0.126），不是该反例。两库对照说明 FID 改善不能保证单张构图不遮挡或更易读；检索库覆盖与读入成本仍需另计，不外推任意域或等预算收益。

### [ChatGLM3 #417：非流式响应的空白裁剪](https://github.com/zai-org/ChatGLM3/pull/417)

[合并第一父差分](https://github.com/zai-org/ChatGLM3/commit/0ae05196fd97ad85089a6b554805dd9ec570d18f.diff)，入主支 `2023-11-23T03:56:30Z`。`openai_api_demo/openai_api.py` 的流式分支提前返回；非流式生成后、既有解析和序列化前新增去首换行以及 `.strip()`。所以面向调用方的首尾空白并不保真，不是一次客户端展示调整，也不保证两路径一致。根 `requirements.txt` 同一合并把 `fastapi>=0.95.1` 提为 `>=0.104.1`，是声明下界，不是已实测的支持矩阵。未执行模型或重做服务兼容实验。

### [ChatGLM3 #421：base 微调示例](https://github.com/zai-org/ChatGLM3/pull/421)

合并记录 `2023-11-23T05:37:13Z`。对[第一父](https://github.com/zai-org/ChatGLM3/blob/0ae05196fd97ad85089a6b554805dd9ec570d18f/finetune_basemodel_demo/finetune.py#L152-L158)与[合并确版](https://github.com/zai-org/ChatGLM3/blob/94a67a8543c55dc5324d29ae42096fa5b24ebb40/finetune_basemodel_demo/finetune.py#L155-L161)做 AST 检查：活动 `trainer.train` 调用从在第 157 行传 `resume_from_checkpoint` 变为第 160 行无关键字，合并版有关键字的备份段为注释。两版 LoRATrainer 都继承 Trainer 且不覆写 `train`；静态差分只证明该示例丢失显式选择，不证明其它入口、外部包装或所有输出目录都无法恢复，未加载权重或运行训练。[Ch35](../../../../books/part-04-training-system/35-checkpoint.md)已要求验证实际载入状态而非由保存记录推出成功，本版本实例仅报告，不改书。

### [FreshLLMs v2](https://arxiv.org/abs/2310.03214v2)

原榜 #503，只比较 v1→v2。FreshQA 的严格/宽松人工判分不是本次首创；v2 加 FreshEval 的少样本自动判分规则/示范及人机比较。作者标注子集为 100 份回答；报告的宽松/严格人机平均一致性 96.5%/96% 与两位作者互评的 99%/96% 是不同对照，不能互换，也不是对开放流量、未来时点或检索器优劣的保证。对照数值和精确文本文件见[版本复查](../_sources/daily-20231124/REVISIONS.md)。

### [On the Representational Capacity of Recurrent Neural Language Models v3](https://arxiv.org/abs/2310.12942v3)

原榜 #511，仅看 v2→v3。旧图把字母确定的概率双栈自动机与允许空输出的 RNN-LM 联系画为等号；v3 改为包含，正向构造仍明确限字母确定性并给出强等价，反向补的是一般概率双栈自动机的弱等价上界。弱等价只对每个有限输出串的权重，强等价还需停机路径间保权重、保输出的双射。v3 将谈论对象明确为离散半测度，并指出引入 EOS 不保证有限串获得全部质量。仍依赖理论精度和不限内部计算时间的部分不能拼成实际 RNN 的有限延迟或模型上下文承诺。见[版本复查](../_sources/daily-20231124/REVISIONS.md)。

### [ProlificDreamer v2](https://arxiv.org/abs/2305.16213v2)

原榜 #445。v1 已有基于粒子的 VSD，v2 新增 Appendix 的量化结果和 mesh 几何对照。100 条 prompt，每个生成物取十个视角，与二维采样分布比较；512 分辨率用同类阶段训练配置，但 SDS/VSD 的 CFG 分别是 100/7.5。新报 3D-FID 118.92/107.02 只衡量这个二维渲染代理，11.90 的差距不能全归某个因素，也不能证明几何准确。四粒子比较降到 25 条 prompt、每条只随机取一个粒子渲染，不和 100 条大表混合。v2 还保留在 mesh 形状阶段的局部反侧，不由纹理选用 VSD 倒推出几何必然更优。见[版本复查](../_sources/daily-20231124/REVISIONS.md)。

### [DNA-TEQ v2](https://arxiv.org/pdf/2306.16430v2)

原榜 #462。v1 已有自适应指数编码和以综合单元/操作数估计能耗；v2 §IV Table III 才增加同一 Xeon W-2245 机器的 SIMD 矩阵对照：1,024×1,024 时 INT8/3-bit/4-bit 为 0.11/0.17/0.34 ms，4,096×4,096 时为 5.66/1.11/2.14 ms；小形状方向相反，位宽不决定路由。§V–VI 为新的 3D-stacked 架构模拟，三种模型含机器翻译 Transformer，平均 1.45× 性能、2.5× 能量比，每 PE 多 6 KB SRAM；不能和 CPU kernel 组成实测服务收益。按[现有 Ch49 执行边界](../../../../books/part-05-inference-system/49-tensorrt-llm.md)分开编码、执行、硬件与质量验收；具体版本只报告，见[父子复查](../_sources/daily-20231124/REVISIONS.md#第二组精确父子复查)。

### [Exploring and Characterizing LLMs for Embedded System Development and Debugging v2](https://arxiv.org/html/2307.03817v2)

原榜 Replacement #469。[v1](https://arxiv.org/html/2307.03817v1)已经报告 450 次 HIL 试验、15 人用户研究及同一任务 25% 对 100% 的结果。v2 §§7.1–7.2 新列有 GPT 和工作流对无 GPT 的总体任务均分 65.48 vs 34.21，以及与仅 GPT 的差异不显著。每人做四项计分任务，参与者与任务评分不能视为相同独立单位；不同条件有顺序约束（教程不先于仅 GPT），按受试者处理的方差及任务构成不足以从所报统计复算。只收对照分层后不支持“教程本身已显著增益”的纠正，不将任务评分当成 40 名受试者、新 HIL 机制、上线安全或可推广效果。

### [BLIVA v2](https://arxiv.org/pdf/2308.09936v2)

原榜 #479。比较的是 v1→v2，不提前取 12 月的 v3。原 OCR-VQA 及另外三列数字无关本次增量，且 OCR-VQA 的训练重叠在 v1 已披露。v2 表 1 新加六个数据集：同 Vicuna-7B 的 ChartQA 5.52→8.16，mPLUG-Owl 另有 9.52；同 FlanT5XXL 的 SROIE 为 0.50→0.50。只比较同主干点上的结果，跨框架训练集规模和协议不同时不归因于 patch 数或汇入方式；不将新增六列写成设计首发。见[父子复查](../_sources/daily-20231124/REVISIONS.md#第二组精确父子复查)。

### [Faithful Explanations of Black-box NLP Models v2](https://arxiv.org/html/2310.00603v2)

原榜 Replacement #499。精确对比 [v1](https://arxiv.org/html/2310.00603v1) 与 v2 §5.1 表 3：v1 已有骨干替换、失配过滤与目标项消融；v2 新 `w/o labels` 由零样本模型输出概念标签取代人工概念标注。CEBaB 原候选池的三项平均误差为 0.65/0.52/0.38→0.65/0.52/0.36；有真反事实扩充的列则同为 0.13/0.09/0.06。该实验平均 5 个被解释模型与 24 种干预，原文并不把小差称为显著。新增 §7 讨论假设和复杂图限制；支持在这一协议下单独测试人工概念标注依赖，不认证无监督泛化、干预事实或实际因果解释。

### [JARVIS-1 v2](https://arxiv.org/abs/2311.05997v2)

原榜 #529。v1 的记忆消融表在铁镐任务报告仅文本检索 5%、文本检索加推理 25%、多模态记忆加推理 34%；v2 Fig.8 在对应标签下为 20%、20%、34%。作者文本仍称检索前推理有效，但铁镐这一格在 v2 不再显示这条路相对文本-only 的收益。比较的是同名图表条件，不把它们冒称同样本重测；v2 未找到两处数值变动的原因。另一个 memory size 图改变版式但仍是按探索阶段累计记忆，不能与 retrieval ablation 的空记忆横线相互补数。只保留分组结果争议；有对应运行协议、分组分母或作者勘误再重开，不入 Books。

## 5. 缺口与下一步

- **本窗无待执行的已知复核项。** 证据修订、独立覆盖和书稿决定见 §6。
- **本窗终态保留项：** 不用于正面证据、Books 或无遗漏断言。各机构缺档和 Seed 差额按 §2 具名条件定点重开；[LLN 家族](https://arxiv.org/abs/2311.13541v1) 只可证 11-23 的 arXiv 版，不能排除同机制 OpenReview 稿先行公开，取得论坛历史首次公开记录及当时正文后只重对该家族。CRATE 的早期解码分支同样不作当日证据，本窗仅收已核的扩展文本对照。JARVIS-1 的修订争议仅以原实验协议、分组记录或作者勘误重开，不用其增益。
- DeepMind Debate 的 arXiv 版本已排除在当窗外；仍缺可定位本窗的机构独立正文，不用于候选或覆盖。取得明确标日的官方独立首发正文时只重开该家族。其他未恢复机构档案仅按 §2 各具体条件重开。
- 窗外恢复：飞书官方演讲确认 11-22，交 11-23 日期按主题与贡献判断；不算 11-24 漏项。

## 6. 复核

复核者：Ampere（非作者逐项证据、来源、书稿写后与改后复核），主会话非作者复核（验收汇总）

结论：通过

- 按同时期原榜三段、历史机构载荷及仓库快照核覆盖，两份 CS 榜各 567 位且顺序相同；复核 §3/4 的 45 个家族（原 36 项、第一批新增 5 项、最后 4 项），核重要修订的相邻版，并按理由、主题、来源抽核排除。详见[首批与覆盖回执](../_sources/daily-20231124/CALIBRATION.md)、[五项落稿](../_sources/daily-20231124/CALIBRATION.md#五项增量与来源的实际落稿回核)及[最后四项及修订回看](../_sources/daily-20231124/CALIBRATION.md#332-修订回看与日级签收交接)。不称所有低相关原榜题摘都逐篇复读，未恢复分页也不能记零。
- #332 的 CGL 反侧已改为符合附表 D 的同配置对照；#486/#519 只按影响可采命题的确版差异排除；对 #469 不将受试者与任务评分混为独立样本。JARVIS-1 数字矛盾仅保留、不采用，重开条件见 §5。
- 唯一 Books 实写为 ComPEFT 的消费格式与回退，[Ch30 写后复核](../_sources/daily-20231124/CALIBRATION.md#ch30-写后复核compeft-177)已过；PaSS 按 Ch48 已有覆盖。结构另用 `scripts/validate_research.py` 核验，不用机器校验替代独立证据审阅。
