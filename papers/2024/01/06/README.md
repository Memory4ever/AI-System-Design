# Daily Research — 2024-01-06

**规范：** V3
**窗口：** 2024-01-05 ～ 2024-01-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T19:28:37+08:00

## 1. 结论

本窗 27 家族通过独立验收：21 个 v1、四项重要修订、两项 llama.cpp 合入；标准 20 项、深入 7 项。TinyLlama 只收技术报告新增比较，不重计早期权重。BPipe 的复核显示，换 attention 实现后应重建不搬运激活的微批基线，不沿用旧排序；Ch38 的窄整合已获独立写后复核。其余为 1 项已有覆盖、25 项仅报告。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)解析 1441 日期，按北京日 01-05 无命中，邻接 01-04/01-08 | 已检查 | 限 RSS 可见发布 |
| SRC-ANTHROPIC | [Research 01-19Z 回放](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)最近可见项 01-14；[News 01-17Z 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)只作邻档 | 受阻 | 缺本日可定日 Research/News 目录或技术原文 |
| SRC-GOOGLE-AI | [一月博客](https://research.google/blog/2024/01/)可见最近邻为 01-08；[01-06Z Pubs](https://web.archive.org/web/20240106094606id_/https://research.google/pubs/)不能枚举本日；CALM 具名定点见 §5 | 受阻 | Google Pubs 及 DeepMind 缺同期日级档；未将具名定点代替目录 |
| SRC-META-AI | [FAIR 01-02Z](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)回放只得精选入口 | 受阻 | 需同期可归日的研究目录或具名原文 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml)44 个日期，窗内无，邻接 2022-12-28 OFASys 与 2024-01-23 Qwen | 已检查 | 限 RSS 可见发布 |
| SRC-DEEPSEEK | [DeepSeek-LLM main](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-01-04&until=2024-01-06)日期切片空且无下页；[01-13Z 近档](https://web.archive.org/web/20240113134135id_/https://www.deepseek.com/)无技术正文 | 受阻 | 指定仓及外壳不代机构资料；需同期具名原件 |
| SRC-MOONSHOT | [Kimi 12-28Z 近档](https://web.archive.org/web/20231228091019id_/https://kimi.moonshot.cn/)只有产品壳 | 受阻 | 缺同期技术稿或可定日目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问 | 受阻 | 用户明确恢复后才查 |
| SRC-ZAI | [ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-04&until=2024-01-06)11 条跨窗、窗内 7 个提交对象；#694/#701 精确合入各为一件，经独立复核排除；[Research](https://www.zhipuai.cn/zh/research)最近捕获为 2026-06 | 受阻 | 需同期 Research 或具名技术稿，不以示例代机构 |
| SRC-BYTEDANCE-SEED | [2024 官方列表](https://seed.bytedance.com/en/public_papers)按 token 翻至尾，US 论文实返 47/52、CN 0/52，博客两 locale 各返 2，按毫秒字段复算本日无可见项 | 受阻 | 实返少于声明，需缺失实体身份和同期正文，不作零命中证明 |
| SRC-BAIDU-ERNIE | [ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-01-04&until=2024-01-06)日期切片空且无下页；[中文技术博客](https://ernie.baidu.com/blog/zh/)最近捕获为 2025-06 | 受阻 | 指定仓不代更新文档或研究入口，需同期技术稿或发布目录 |
| SRC-XIAOMI-MIMO | [公司公告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)认定首个公开 MiMo 推理模型为 2025-04 | 不适用 | 限指定模型线 |
| SRC-MINIMAX | [中文目录末页](https://www.minimaxi.com/api/news?page=9&locale=zh)五项，无下一页，最早 2024-10-23；中文 Blog 近档为 2026-06 | 受阻 | 缺同期技术目录或定日原件 |
| SRC-ARXIV | [Fri 5 Jan 24 官榜回放](https://web.archive.org/web/20240105050243id_/https://arxiv.org/list/cs/new)，206/27/168，终 #401；登记主题检查与定点差分见[独立覆盖回执](../_sources/daily-20240106/INDEPENDENT_COVERAGE.md) | 已检查 | 只覆盖登记主题，抽检增补与外部早稿条件见 §5 |
| 表外：[MMDetection](https://github.com/open-mmlab/mmdetection/releases/tag/v3.3.0) | v3.3.0 Release 公开时间为 01-05 06:24:15Z；对比[12-26 固定 README](https://github.com/open-mmlab/mmdetection/blob/e5f9f3538fe8f33966befba196fd1c4fab710a6f/configs/mm_grounding_dino/README.md)与 N182 | 已检查 | 当窗 release 是真实工件事件，早稿已有机制和主要取舍；在所核相关范围不重记 |
| SRC-LLAMA-CPP | [master 日期切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-04&until=2024-01-06)16 条跨窗、窗内 4 条，无下页；[独立回执](../_sources/daily-20240106/INDEPENDENT_REVISIONS_RELEASES.md#工程公开合入)凭 PR 公开合入与确版处理两入两排 | 已检查 | 仅静态行为和合入，不证明构建、运行或性能 |
| SRC-OPENREVIEW | CALM [原论坛](https://openreview.net/forum?id=jjA4O1vJRz)具名触发，题摘和早评审结构记录可核 | 受阻 | 精确公开早稿遇站点验证，未绕过；仅此具名范围 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Instruct-Imagen v1](https://arxiv.org/html/2401.01952v1) | 2024-01-05 | 将多种条件表示成同一指令，再分阶段学习外部参考与任务路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练阶段整体有无的局部结果，旧章节已有条件读口，不凭此改变像素一致的验证门槛 |
| [FMGS v1](https://arxiv.org/html/2401.01970v1) | 2024-01-05 | 把二维语义教师变成可随视角读取的冻结几何上的 3D 特征场；2 + 2 + 2 = 6 | 标准完成 | 仅报告：方法、渲染和识别限制，仅对受测场景有用 |
| [LLMs as Programmers v1](https://arxiv.org/html/2401.01974v1) | 2024-01-05 | 使用时空视觉工具例程和自动生成示例各自降低程序生成负担；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测正常视觉工具，额外标注和候选费用未配平 |
| [Summarization Position Bias v1](https://arxiv.org/html/2401.01989v1) | 2024-01-05 | 用人工摘要的分布作参照，从头部命中推广到整段位置偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观察式代理，不承担位置干预或架构因果 |
| [ConPreDiff v1](https://arxiv.org/html/2401.02015v1) | 2024-01-05 | 以训练期邻域监督补逐点去噪，且让新 decoder 不进入采样图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该文训练目标和局部消融不能定义通用效率 |
| [Diffusion Initializations v1](https://arxiv.org/html/2401.02097v1) | 2024-01-05 | 分开验证采样初值替换与训练联合分布适配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#条件不仅能注入网络也能改变源分布与增广状态)区分初态、源分布和训练/反向消费者匹配；服装实验留报告 |
| [DCR-Consistency v1](https://arxiv.org/html/2401.02132v1) | 2024-01-05 | 把句到段评判、数值汇总和基于理由的修订分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：摘要一致性不代内容真值，评估器与修订成本需另计 |
| [Spoken Dialogue Robustness v1](https://arxiv.org/html/2401.02297v1) | 2024-01-05 | 用 ASR 错误统计引出配对训练条件与真实转录测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅 DSTC11 任务型对话的模型与人评条件 |
| [MacCap v1](https://arxiv.org/html/2401.02347v1) | 2024-01-05 | 用局部视觉聚合修正整图/字幕语义范围，再以文字训练条件读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部表示、重排与文字训练不可归为同一能力保证 |
| [ChartAssistant v1](https://arxiv.org/html/2401.02384v1) | 2024-01-05 | 感知对齐和指令任务分别监督，给阶段消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专项训练池消融，不能宣称新采集图表总体泛化 |
| [TinyLlama v1](https://arxiv.org/html/2401.02385v1) | 2024-01-05 | 开放早期制品之上增加小模型配方及非同训练条件的结果比较；1 + 2 + 2 = 5 | 标准完成 | 仅报告：模型制品更早公开，无统一配比反事实，旧速度不重计 |
| [Cas-DM v1](https://arxiv.org/html/2401.02414v1) | 2024-01-05 | 将噪声目标与干净图感知度量分给两个模块，并加入旧双模块对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标定义和两次网络求值都重要，不以一个指标宣布采样更好 |
| [ProText v1](https://arxiv.org/html/2401.02418v1) | 2024-01-05 | 从逐类依赖的描述拼接转向能复用的文字监督 prompts；2 + 1 + 2 = 5 | 标准完成 | 仅报告：适配可只用文字，底座与运行时仍使用视觉 |
| [外观和结构条件分路 v1](https://arxiv.org/html/2401.02126v1) | 2024-01-05 | 两路编辑条件有独立输入职责，再在生成轨迹合流；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部定性消融与文字、人群、费用限制，尚不足改变通用控制机制 |
| [InternVid v2](https://arxiv.org/html/2307.06942v2) | 2024-01-05 | 重要修订：加入固定视频池的字幕来源对照，以及其它评价任务；不重复评分 | 深入完成 | 仅报告：同池对照未分离生成成本或标签差异，原方法不重报 |
| [llama.cpp #4714](https://github.com/ggml-org/llama.cpp/commit/012cf349aec8ffb47c9def5dc018240fa3721e8b.patch) | 2024-01-05 | 最终响应不再用流式发送游标截断概率列表的通用分支；2 + 2 + 2 = 6，接口纠错深入 | 深入完成 | 仅报告：该版停止串和流式最终响应的静态契约，不改生成算法 |
| [llama.cpp #4761](https://github.com/ggml-org/llama.cpp/commit/c1d7cb28d3fed97fbc95fc3c43f0c5e2113e546c.patch) | 2024-01-05 | 等待策略改为受图结点约束，和真正 backend 分工分开；2 + 2 + 1 = 5，调度变化深入 | 深入完成 | 仅报告：明确此版本与线程条件，无普适延迟、调度优先级或硬件保障 |
| [BPipe 复核 v1](https://arxiv.org/html/2401.02088v1) | 2024-01-05 | 改变 attention 实现后的激活驻留和可行微批约束可使旧迁移取舍反转；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)已[独立写后通过](../_sources/daily-20240106/INDEPENDENT_BOOKS_POST.md) |
| [BA-SAM v1](https://arxiv.org/html/2401.02317v1) | 2024-01-05 | 保 patch 粒度，分别改长度相关 softmax 缩放和空间距离 bias；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定框提示下的普通图像分割，零样本和充分适配不同，不外推文本 token |
| [AEL-GLS v1](https://arxiv.org/html/2401.02051v1) | 2024-01-05 | 以已知算法搜索框架选择局部搜索规则，分开设计与选定规则的求解预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模普通 TSP 比较不认证一般算法发现或无人工验证 |
| [ICE-GRT v1](https://arxiv.org/html/2401.02072v1) | 2024-01-05 | 对比训练 reward、反馈来源和脱离 reward 的普通问答切片；2 + 1 + 2 = 5 | 标准完成 | 仅报告：旧基座与局部归一化对照，不推普遍保留、奖励缩放或单因素效应 |
| [DiaLight v1](https://arxiv.org/html/2401.02208v1) | 2024-01-05 | 在同一评估框架分别替换状态和回复的参考值，区分端到端增益来源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窄语种、数据和人评设置，不替代逐层隔离和实流量验收 |
| [SyCoCa v1](https://arxiv.org/html/2401.02137v1) | 2024-01-05 | 用文本引导图像掩码和重建，区分双向训练监督的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限组内检索/分类消融，不把训练分支当推理要求 |
| [Time-Indexing v1](https://arxiv.org/html/2401.01993v1) | 2024-01-05 | 比较固定流程中按时间选动作头与只输入时间的归纳偏置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仿真短任务，不当可变流程、真实执行或安全保证 |
| [Open-vocabulary certification v2](https://arxiv.org/html/2311.09024v2) | 2024-01-05 | 重要修订：补同输入多提示的认证复用资源和多骨干对照；不重复评分 | 深入完成 | 仅报告：新资料限防御性聚合成本，不将近似或缓存提速当新认证保证 |
| [InjectFusion v2](https://arxiv.org/html/2303.15403v2) | 2024-01-05 | 重要修订：澄清校准的状态记号，补换编辑路径的定性对照；不重复评分 | 深入完成 | 仅报告：非另一个采样算法，无可迁移的端到端取舍证据 |
| [SPP v3](https://arxiv.org/html/2307.05300v3) | 2024-01-05 | 重要修订：补自我反馈的反向结果以及固定 API 配置下的重复试验；不重复评分 | 深入完成 | 仅报告：调用量不同、模型和人口有限，不能直接据结果选择 Agent 工作流 |

## 4. 证据与知识整合

### [Instruct-Imagen v1](https://arxiv.org/html/2401.01952v1)

§3.2 前阶段在外部参考可用/不可用的配对语境下适配生成器，后阶段统一多个单任务的多模态指令格式。§5.3 T3 的消融不做 retrieval-augmented 的域内/零样本平均为 0.55/0.53，完整配置为 0.79/0.59；按表显示值转述，不把两人口混成一条收益，也不说线上访问永远需要检索。图 7–8 与 §6 列超分辨率细节漂移、漏服从单条件和零样本编辑的失败。参考检索或提供、两个训练阶段及额外条件的生成成本，都不由最终人工偏好抵消。

### [FMGS v1](https://arxiv.org/html/2401.01970v1)

§4 先冻结 Gaussian 几何，再从共享空间哈希取特征，按视角渲染并由 CLIP/DINO 监督，对像素邻域增加语义边界损失。§5 T1 五场景点落入真值框的平均为 FMGS 93.2%、LERF 83.0%，茶具场景 FMGS 93.8% 低于 LERF 96.9%；不是实例分割总效用。T3 多尺度监督消融比点积损失消融影响更大，但系统成本包括校准图、预建几何、监督特征提取、查询渲染；不引用非端到端推广的速度倍数，不将语义定位等同几何恢复或控制。

### [LLMs as Programmers v1](https://arxiv.org/html/2401.01974v1)

§2.2–2.3 一支提供较高层的视觉时空例程，一支在已标注的视觉训练样本上生成和筛选上下文示例。§3 T2 的 code-bison NExT-QA 条件由原 API 的 11.5 到 Abstract API 的 57.6，再加 ACE 到 60.7；这三个是逐步配置，不是同一成本。默认 16 条标注由人工挑选；自动生成的是程序示例而非所有标签，另测随机 100 条再选 16 条的费用不同。视觉工具调用、自纠轮数、检测失败和错误类型仍要验收。

### [Summarization Position Bias v1](https://arxiv.org/html/2401.01989v1)

按原文句子数分成 10 段，使用相似度将生成摘要及人工摘要分别映到来源句，比较两个位置分布的 Wasserstein 距离。§4 Figures 2–3 的 CNN/DM、News 人工摘要本就偏前，而 XSum/Reddit 分布更散；XSum 的受测模型即使有较好的摘要分数，也更偏取前部。分段、匹配函数与人工参考都是额外测量，不能用位置差代替正确性或把观测差归因于架构；同内容的受控重排仍是另一种实验。

### [ConPreDiff v1](https://arxiv.org/html/2401.02015v1)

§4 在逐点重建之外训练相邻位置的分布预测，借此给去噪表示提供邻域结构监督；采样移除预测头，不等训练不付这份成本。§5.3 在 LDM 的 Fig. 5 中不同 stride 支持本例邻域贡献，最近一档贡献最大；T1 的 COCO 256 FID 6.21 属连续扩散版本，外部基线并不同时匹配训练人口、模型大小和采样。T2 的 ImageNet 切片不是每个指标胜（例如 LPIPS 0.285 对 LaMa 0.254），不以单一图像分布指标代下游质量或端到端速度。

### [Diffusion Initializations v1](https://arxiv.org/html/2401.02097v1)

§3.2–3.4 用照片低频模式对纯噪声初值作偏移，让推理输入更接近有条件训练末态；只换初值仍没让文本和噪声的联合分布相同，所以还比较以偏移分布训练。§4 T1 的定制服装集，DDIM 训推 0.2542，改初值 0.2761，再改训练 0.2812（图文 CLIP 相似度）。估计偏移、重训练、样式约束和额外质量核对均另付费；表读数不支持通用配方、图像几何或所有条件保真。

### [DCR-Consistency v1](https://arxiv.org/html/2401.02132v1)

§3 用目标句与参考段的匹配证据评价一致性，再做评分转换，最后才把理由交给修订模型，不能用修订后评分反证事实已正确。§4 T3 的同模型层级 SummEval 比较报告 DCE-AMC-4 的相关 0.700/0.668、G-Eval-4 的 0.507/0.425（Spearman/Kendall，非准确率）。分拆提示、评判和多轮改写增加成本，修订和评价可能共享评分偏好；与源文相符也不确认源文事实或敏感领域安全。

### [Spoken Dialogue Robustness v1](https://arxiv.org/html/2401.02297v1)

§3 用实际 ASR 开发切片归纳普通误识，再构造 MultiWOZ 训练变体；§4 将 T5 状态追踪的联合目标准确率和 GPT-2 回复的自动/人工评价分开。T2 的 Human-Verbatim 人口从清洁训练 21.19 降到噪声训练 19.07，在两档额外槽位误识条件下为 19.72/20.09，仍低于清洁训练；不是恢复槽位。T4 中 GPT-2 Medium 在改述集的 Appropriateness 0.80→0.95，逐字集 Correctness 却从 1.00 降到 0.95。合成/真实噪声、转录和标注费用、两模型/两量尺不互换。

### [MacCap v1](https://arxiv.org/html/2401.02347v1)

§3 表 1 普通图文对的全局与区域混合余弦均值 0.330/0.352；原文把字幕省略细节与模态表示差分开。§4–5 训练时以文字重构和噪声模拟过渡；推理仍要抽取子区域、使用冻结 CLIP、采样并重排。Flickr30K 跨域表和消融只在所报来源及组件下成立，余弦与任务分数、额外区域开销、端到端图像理解不等价。

### [ChartAssistant v1](https://arxiv.org/html/2401.02384v1)

§4 先训练图表到表的感知对齐，再对读数、数值/指代 QA 与总结做多任务 SFT。§6 的 Ours-D 对去对齐，Human ChartQA 45.3 对 40.4，MathQA 72.1 对 52.4；Pew 总结只为 16.2 对 15.8。任务、图种、来源及合成比例不能合并为统一难度，布局外、图表到表失败与算术验证另计，不能把某一个榜的增幅归成一般 VLM 推理增长。

### [TinyLlama v1](https://arxiv.org/html/2401.02385v1)

准确事件边界见[早制品和报告回执](../_sources/daily-20240106/INDEPENDENT_FIRST.md#tinyllama-早制品与报告)：模型权重、部分速度和测试在更早已公开，本窗只采用 §§2–3 的报告比较。报告 T3 的评测均值 19.87 对 Pythia-1.4B 17.72，并非项项领先，也不配平 token、语料、架构和硬件。记录 1.1B 与上下文 2048 的受测配置，不把估计的 GPU 小时或融合算子当成本受控的单因素结果。

### [Cas-DM v1](https://arxiv.org/html/2401.02414v1)

第一模块预测噪声，第二模块输出可同干净目标比较的估计，再测试能否在这个量尺上加入 LPIPS。T2 LSUN Bedroom 的 Cas-DM 5.29，加入后 5.17；Dual Diffusion 5.49 加入后变为 7.72，方法与样本条件不可混作同一可改善方向。还有网络求值、训练及指标匹配成本；消融不证一切差额来自 perceptual loss，也不支持实测服务时延结论。

### [ProText v1](https://arxiv.org/html/2401.02418v1)

§3 使用合成的上下文文字匹配来训练共享 prompt，尝试在未见类别复用，而不是为每个类别独立生成全部文本。§4 T2 给同文字池的一组 CLIP 准确率 69.62（CuPL）对 70.22（ProText-CuPL）；T4 十个目标集均值 67.23 对 65.15，Aircraft 反退为 24.72 对 24.90，DTD 则提高。T4 的目标集上 CuPL 与 CLIP 基线同值，不能串接表内外条件。文本生成和可训练 prompt 增加准备成本，CLIP 原有视觉预训练及线上图像编码仍在，不推出图像完全不必要。

### [外观和结构条件分路 v1](https://arxiv.org/html/2401.02126v1)

§III–IV 分开提供外观与结构信号，再在共享去噪轨迹的注意力合并，Fig. 5 对分路、对齐和归一化给了不同的定性消融。表 I 的混合编辑人口里 PSNR 24.74 低于 P2P 27.22；表 II 的外观迁移不报告 LPIPS，只报结构和外观距离，Churches 的外观距离 4.58 不如 Cross-Image 4.30。多路条件输入、轨迹求值和失配检查另付预算，不能推广为所有语义边界或实际执行均更稳。

### [InternVid v2](https://arxiv.org/html/2307.06942v2)

v1 已有零样本动作识别和检索对照。本次新增 T4 微调动作识别、T8 图文评价和 App. F.1/T11 字幕制备对比；在同 10M FLT clips、同 ViCLIP-B 下，替换整套字幕生成方案使所报 MSR-VTT 零样本 T2V R@1 从 33.9 到 38.6、K400 top-1 从 54.68 到 58.52。T6 正文对其中一处切换方向和表格不一致，按表五个微调 T2V 读数增加、MSVD V2T 则从 81.2 到 80.0。内容范围、字幕长短、生成与清洗成本都未单独配平，不作训练配方或生产收益保证。

### [llama.cpp #4714](https://github.com/ggml-org/llama.cpp/commit/012cf349aec8ffb47c9def5dc018240fa3721e8b.patch)

精确合入是北京时间 01:56:33，见 [#4714](https://github.com/ggml-org/llama.cpp/pull/4714)。用户开启 token 概率返回时，最终响应的共用分支改用生成概率缓存的末尾；旧分支由流式已发索引截断。非流式命中停止串时仍另行去掉对应 token，流式增量消息未改变语义。这里是归还完整元数据的制品约定，不调整概率、采样或停止机制；未运行服务或验证既有客户端。

### [llama.cpp #4761](https://github.com/ggml-org/llama.cpp/commit/c1d7cb28d3fed97fbc95fc3c43f0c5e2113e546c.patch)

精确合入是北京时间 21:18:21，见 [#4761](https://github.com/ggml-org/llama.cpp/pull/4761)。等待图结点推进的分支从仅在 Accelerate/OpenBLAS 构建中无条件 yield，改为未进入节点或当前结点为矩阵乘时 yield；同时移除旧若干后端的单任务提示，BLAS 实际计算分支仍会让非首 worker 返回。改变图等待条件不等改变内核并行度；未测 OS、负载、线程数、后端及同步行为下的具体收益。

### [BPipe 复核 v1](https://arxiv.org/html/2401.02088v1)

[BPipe 原稿](https://proceedings.mlr.press/v202/kim23l/kim23l.pdf)用较空的后置 stage 暂存激活，原 stage 仍负责前后向，收益依赖回取能与计算重叠。v1 §3/T3 的 Megatron-LM 是四节点各 8×A100 80 GiB、节点内 NVLink、TP4/PP8、global batch 128、序列 2048、sequence parallel、mixed precision/Adam。GPT-3 96B 在重算 attention 时由 34.0% 到 45.8% MFU，微批 1 到 2 且触发不同融合路径；换 FlashAttention 2 后对应 52.0% 到 51.7%，微批仍不同。LLaMA 65B 的 FA2 比较由微批 2 的 49.2% 到微批 4 的 44.0%，不从这个工作点断言全部 LLaMA 都反退。

§4 单 stage 计时估算略去了普通流水通信、优化器和额外迁移，不当严格界或端到端归因；核部署应同时保固定可运行微批和不同方案各自最佳可运行微批。按[独立写前核定](../_sources/daily-20240106/INDEPENDENT_INCREMENT.md#n75bpipe-复核与-ch38-pre)已在 Ch38 实际融合“换 attention 实现就重建本地基线、重测驻留和能掩盖传输的时窗”，并获[独立写后通过](../_sources/daily-20240106/INDEPENDENT_BOOKS_POST.md)；不引入旧倍率、普遍训练加速或收敛判断。

### [BA-SAM v1](https://arxiv.org/html/2401.02317v1)

§§4–5 保持 patch 粒度，在 softmax 刻度上处理序列长度差，再用距离偏置调整远位置的可用信息；没有借此变成稀疏 attention。T3 的 COCO 示例沿用 Deformable-DETR 框提示，SAM 42.5→43.0 AP；T4 DUTS 零样本的两组件合用反使 `Δdiff` 6.5→7.9（低好），微调 1024 那列方向相反。框提示、分辨率、适配存算和允许远距离信息的代价依实际条件核，不外推其他视觉或文本长上下文。

### [AEL-GLS v1](https://arxiv.org/html/2401.02051v1)

[旧 AEL](https://arxiv.org/html/2311.15249v1)已有规则生成和 TSP 的构造式启发；本窗 §§3–4 新增 GLS 引导规则搜索与固定规则求解的分账。T1 的 TSP100，同 1,000 次迭代上限下 AEL-GLS 的 gap/时间为 0.032%/7.150s，KGLS 为 0.035%/7.468s，Concorde 为 0%/0.224s；T2 的另一人口有反侧。求解上限不等时间，规则筛选另付约两日以及模型调用和适应度评估成本。不将题集最好结果当通用算法自动设计。

### [ICE-GRT v1](https://arxiv.org/html/2401.02072v1)

§5.2 的 reward size 是评分模型容量，不是把标量 reward 乘常数。只取普通 NQ 问答：Fig.4 首轮近同，第 4 轮使用/不使用 advantage normalization 的读图约 25.81/25.24，未见重复区间或独立控制所有设置。Fig.2 两组反馈导致相近 reward 趋势却有不同 QA 变化，标注来源与制备方案同时变，不能单归人评或普遍无遗忘。分账 RM、标注和训练/评价成本，Ch32 的经验不因此扩成一条配方。

### [DiaLight v1](https://arxiv.org/html/2401.02208v1)

§5 的 FT-mT5-small 分别换入参考答复或参考状态，Inform/Success 分别读到 85.1/66.1 和 72.1/43.3；不是组合之后的系统结果。GPT-3.5 评价为随机 100 段，跨人口不要直接拼总体。另一英文人评每个系统 20 段，整段 FT 3.8±0.9、ICL 1.6±0.9，却不在所有评价维度同向。工具支持逐句和整段评价不等试验证明两层指标可以互换；生成、翻译和人工成本另计。

### [SyCoCa v1](https://arxiv.org/html/2401.02137v1)

New #98。§3 在图生文训练以外增加文本引导的掩码图块重建，用另一个训练读口补看对齐；不能把重建目标说成推理时用文字恢复原图。[§4/T5](https://arxiv.org/html/2401.02137v1#S4.T5)在 CC3M、同 TG-MIM 的随机→注意掩码下，Flickr30K/COCO 的文本检索 mTR 37.7→42.6、15.2→18.3；ImageNet 零样本两者均 11.6，普通 MIM 的注意掩码行有 11.9。mTR 是多种 Recall@K 的均值，不是单次精确率。另计图像 decoder、多任务训练及图文依赖，不由一组升高宣称所有任务获益、可免回归或推理延时改进；只报告此历史消融。

### [Time-Indexing v1](https://arxiv.org/html/2401.01993v1)

New #31。§IV 把普通固定时长动作流程的当前时间用于选一组时间头，而不是只作为观测特征。[Fig. 5](https://arxiv.org/html/2401.01993v1#S6.F5)明确对照把时间装入输入，Fig. 3 是四个 MetaWorld 仿真任务与 PPO 的累计回报曲线。分头容量、采样和共同扰动并非已完全配平；只有时间大致对应进度的所测短流程支持这个偏置。检查提前完成、动作失效或不同阶段随机延长时，是否仍应依赖时间，而不是观测反馈先于命令。仅报告仿真读数，不外推真实执行、VLA 或停止权限。

### [Open-vocabulary certification v2](https://arxiv.org/html/2311.09024v2)

Replace #341。[v1](https://arxiv.org/html/2311.09024v1)已有同输入图像换提示的两条复用路径和近似可高估保护范围的边界；母事件首次审阅按 2+2+2=6，不搬日期。[v2 §IV-E/TIII](https://arxiv.org/html/2311.09024v2#S4.T3)以 CLIP-RN50、每输入十万样本，对受测两种复用方案报告 204.8/8.4 MB 每图与约 46×/137×；读取的是重复遇到新提示的认证侧开销，不含完整建库，不保证同强度、同精度或通用部署节约。App. D/TIV 再给模型选择、存储和批处理成本，不能拿换骨干后的倍率和旧稿上的任务质量拼成一条性能结论。只采用防御聚合；估计代价与保护概率分别核，不使用攻击步骤、复现或权限推断。

### [InjectFusion v2](https://arxiv.org/html/2303.15403v2)

Replace #276。[母事件 v1 §3](https://arxiv.org/html/2303.15403v1#S3.SS3)已有多个 U-Net 路径的状态失配、逐步插值和 latent 校准，首次审阅按设计、触达、持久各 2 分；不把母事件移到本窗。[v2 §3.3 式 (8)–(12)](https://arxiv.org/html/2303.15403v2#S3.SS3)明确这些式子在编辑中的状态上取值，保留原近似，不推实现修复或实验重跑。[App. C/Fig. S5](https://arxiv.org/html/2303.15403v2#A3)用两种既有编辑路径作定性迁移对照；近似校准仍需实际的输入、任务和输出一致性验证，未测等质量成本，也不由属性评价确认语义因果。保留受影响读法及新对照，不推广阈值或重写通用扩散机制。

### [SPP v3](https://arxiv.org/html/2307.05300v3)

Replace #299。[母事件 v2](https://arxiv.org/html/2307.05300v2)已经在一次请求产出的文本里分配角色并迭代，三个任务的 SPP 主结果均已存在；该母事件首次审阅按设计、触达、持久各 2 分，不搬到本日。[v3 T2](https://arxiv.org/html/2307.05300v3#S2.T2)新列 GPT-4 Self-Refine 0→1 轮：Codenames 75.2→64.6，Logic Grid 58.8→60.0，额外反馈有反向，不等普遍改进。同稿称一次完整反馈用三次推理而 SPP 一次；不等预算配平，也不能用调用次数推 token 成本或墙钟。[App. C/T3](https://arxiv.org/html/2307.05300v3#A3.T3)固定 Azure API 与采样参数跑三次，仅 Trivia Creative Writing 五题条件的 SPP 80.2±0.5，对照不证明其它任务、模型或服务可复现；排除被 API 拦截的结果也限制评价人口。只作为一组评价控制，不把单模型生成的角色说成独立 Agent 的状态或工具闭环。

## 5. 缺口与下一步

**本窗终态保留项。** 以下事项只在取得具体原件后定点重开；不用于正面证据、Books 或无遗漏断言。不调整原登记日期。

机构档案按 §2 对应行保留，只有恢复同期可定日的官方研究目录、技术原文或 Seed 缺失发布实体后才定点重开。已读邻档与名单只是对应切片的证据，不用于正面候选、Books 或无遗漏断言。

CALM 定点保留：较早评审索引和同期题摘已见同核心披露；确切 pre-01-05 公开匿名正文缺失，遇站点验证未绕过。只有取得可定日早稿原件、当时可公开的同稿快照或等价作者记录并证实新版本实质机制/反证差额，才按[独立日级停点](../_sources/daily-20240106/INDEPENDENT_FIRST.md#calm-原公开与重开条件)定点重开当窗修订。不用于正面证据、Books 或无遗漏断言。混元按用户暂停，未访问。

## 6. 复核

复核者：Lorentz（非日报作者），复用 Hume 的独立 Books 写后回执及前序分批证据。

结论：通过

[27 家族修订版日级回执](../_sources/daily-20240106/INDEPENDENT_COVERAGE.md#修订版日级结论)实际核准入、证据、Books、登记来源与重要排除及其余抽样。独立抽检补 N98/N31/R341，移 N173 为具名不准入，不混 N182 当窗工件发布与旧机制。BPipe 仅复用[实际书稿独立写后](../_sources/daily-20240106/INDEPENDENT_BOOKS_POST.md)，不由书稿作者代签。V3 格式与一致性校验通过，不代语义验收。
