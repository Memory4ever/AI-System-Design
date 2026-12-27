# Daily Research — 2023-03-28

**规范：** V3
**窗口：** 2023-03-27 ～ 2023-03-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:05:40+08:00

## 1. 结论

同期公告和登记补检已恢复；原榜 499 条与 672 个唯一登记 DOI 都不是候选数。31 个家族（25 项首发、5 项论文重要修订、1 项 ChatGLM 公开 PR 修订）均完成证据及 Books 判断，并通过独立终审。GPU 共置以在线尾延迟代价换容量；ChatGLM 的默认共置不代手工映射验收。#223、#308 已核为窗前同机制，#423 只澄清样本分母，不重复收录；未改 Books，来源限制保留在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同窗 Research](https://web.archive.org/web/20230327121411id_/https://openai.com/research)实际回放；官方 RSS 1492 项裁窗 0 | 受阻 | Research 只有可见选题，没有带日的完整目录 |
| SRC-ANTHROPIC | [Research 近邻](https://web.archive.org/web/20230327160930id_/https://www.anthropic.com/research/)在 UTC 03-27 16:09:30，晚于右端 | 受阻 | 需同窗可读目录或具名确版 |
| SRC-GOOGLE-AI | [旧 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-26T16%3A00%3A00Z&published-max=2023-03-27T16%3A00%3A00Z&max-results=50) 0；[DeepMind 同窗回放](https://web.archive.org/web/20230327020409id_/https://www.deepmind.com/blog/)有 Blog 但无可定日目录，Pubs 近邻窗外 | 受阻 | 需同期 Pubs/DeepMind 日期化题录 |
| SRC-META-AI | [Newsroom 当窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-26T16:00:00&before=2023-03-27T15:59:59&per_page=100&_fields=link,date_gmt,title)一条新闻业经济报道，范围外；FAIR 近邻不在窗 | 受阻 | 公开新闻不代 FAIR 论文与日期 |
| SRC-QWEN | [具名发布](https://home.alibabagroup.com/en-US/document-1582482069362049024) 04-11 | 不适用 | 仅此项目路线 |
| SRC-DEEPSEEK | [历史域名](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)只定位 02-01 | 受阻 | 无本窗同期原题录 |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)为 2023-04 成立 | 不适用 | 仅目标项目；不外推创办人早期工作 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅按用户明确解除恢复 |
| SRC-ZAI | [ChatGLM-6B 规范旧仓](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-03-26T16:00:00Z&until=2023-03-27T15:59:59Z&per_page=100)同窗仍 403；以[同期具名事件](../_sources/daily-20230328/DISCOVERY.md#chatglm-6b-241-当窗公开差额)恢复 #241 reopened 和源分支两个后续公开 push | 受阻 | 单一 PR 可独立判修订，不等默认支或 Research 日级题录已恢复 |
| SRC-BYTEDANCE-SEED | [2023 回填四类](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) US/CN × 1–4 为 11/0/0/0 与 0/0/0/0，均终页；本窗无标签 | 已检查 | 现行地区切片，不外推论文首发日或全部历史 |
| SRC-BAIDU-ERNIE | [官方旧仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-26T16:00:00Z&until=2023-03-27T15:59:59Z&per_page=100)当窗两取为 403 限额，旧 Blog 近邻在 2025 | 受阻 | 限额不是零；缺具名同期原件 |
| SRC-XIAOMI-MIMO | [具名官方项目](https://github.com/XiaomiMiMo/MiMo)在 2025 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)入口的回放近邻在 2026 | 受阻 | 需同期具名题录 |
| SRC-ARXIV | [Mon 27 Mar 实际榜](https://web.archive.org/web/20230327003122id_/https://arxiv.org/list/cs/new) New #1–304/Cross #305–336/Replace #337–499；[首发第一组](../_sources/daily-20230328/ADMISSION_FIRST_COORDINATOR.md)、[第二组](../_sources/daily-20230328/ADMISSION_SECOND_COORDINATOR.md)及[具名更版](../_sources/daily-20230328/ADMISSION_REPLACE_COORDINATOR.md)已校准 | 已检查 | 有界筛选不是全榜逐篇；Sparks v2 的安全范围版本证据隔离 |
| SRC-OPENREVIEW | [#223 同题原论坛的 01-23 回放](https://web.archive.org/web/20230123102200id_/https://openreview.net/forum?id=MhuFzFsrfvH)已公开核心 OT 对齐与奖励转换；只为 date de-dup 定点触发 | 已检查 | 未恢复当时的精确附件，不还原逐表历史；不扩大会议扫描 |
| 表外：[ELELIJ](https://wireilla.com/engg/eeeij/vol12.html) | #308 同题同作者 2 月号的[出版社正文](https://wireilla.com/engg/eeeij/papers/12123elelij01.pdf)，对应 v1 自注并含本案关键算子 | 已检查 | 期次只有月份，不造精确上线日；不扫描同卷其他研究 |
| 补检：[DataCite](https://api.datacite.org/dois) | 精确 UTC 窗三页 300/300/72，672 个唯一 DOI | 已检查 | 用作 v1 日期补证/查漏，不代替 Replace |

## 3. 候选与判断

首发已分组校准，具名更版只列对设计或评价有影响的差额；[发现记录](../_sources/daily-20230328/DISCOVERY.md)保存原榜、去重及改判依据。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Enhancing Unsupervised Speech Recognition with Diffusion GANs](https://arxiv.org/abs/2303.13559v1) | 2023-03-27 | 让判别器按噪声时钟比较识别候选和文本参考；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 ASR 对抗训练配方，不推广到其他识别器或推断速度 |
| [Efficient Symbolic Reasoning for Neural-Network Verification](https://arxiv.org/abs/2303.13588v1) | 2023-03-27 | 保存跨层二次关系并求松弛证书，区分不够紧的界与真实违例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：这个验证器的计算规模与界只适用于其假设，不作安全发布保证 |
| [Prompting Large Language Models to Generate Code-Mixed Texts](https://arxiv.org/abs/2303.13592v1) | 2023-03-27 | 分离借词、真正句内混语及内容/指令正确；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 多语与风格](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多语与风格评价要区分内容保持形式控制和迁移增益) |
| [Adaptive Similarity Bootstrapping for Self-Distillation](https://arxiv.org/abs/2303.13606v1) | 2023-03-27 | 按同输入双视图的相对相似度，决定能否引入跨样本邻居；2 + 1 + 2 = 5 | 标准完成 | 仅报告：自蒸馏与队列相关的有限实证，不认证真正同类 |
| [Is ChatGPT a Good Grammar Checker?](https://arxiv.org/abs/2303.13648v1) | 2023-03-27 | 参考匹配与难度不同的人工编辑错误统计有反例；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 诊断粒度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人审界面与诊断粒度属于测量路径) |
| [Temperature Schedules for Self-Supervised Contrastive Methods on Long-Tail Data](https://arxiv.org/abs/2303.13664v1) | 2023-03-27 | 以训练温度日程改变组别与实例的对比粒度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：长尾比例和读出改变最优选择，不固定一份日程 |
| [End-to-End Diffusion Latent Optimization Improves Classifier Guidance](https://arxiv.org/abs/2303.13703v1) | 2023-03-27 | 在最终输出算引导、可逆重算中间状态，并优化起始 latent；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 依赖和轨迹](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [Conditional Image-to-Video Generation with Latent Flow Diffusion Models](https://arxiv.org/abs/2303.13744v1) | 2023-03-27 | 先生成 latent flow 与遮挡状态，再复用首帧内容、独立渲染；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 局部对应](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态) |
| [EdgeTran](https://arxiv.org/abs/2303.13745v1) | 2023-03-27 | 对设备与 Transformer 配置联合搜索，分验质量、延迟、能量与峰值功率；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 条件化 kernel 成本](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从候选-kernel-到带条件的成本模型) |
| [Sparsifiner](https://arxiv.org/abs/2303.13755v1) | 2023-03-27 | 先以低秩打分产连接掩码，再消费稀疏预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 稀疏与执行身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [MuxFlow](https://arxiv.org/abs/2303.13803v1) | 2023-03-27 | 在线和离线共用设备时，以负载与设备的两级控制保护前台；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63 可回收共享保障](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#reclaimable-sharing-需要-entitlement-与-interference-的联合-assurance) |
| [Error Analysis Prompting Enables Human-Like Translation Evaluation](https://arxiv.org/abs/2303.13809v1) | 2023-03-27 | 先标出错误再按严重度评分，并分别验系统排行与片段相关；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 诊断粒度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人审界面与诊断粒度属于测量路径) |
| [ABLE-NeRF](https://arxiv.org/abs/2303.13817v1) | 2023-03-27 | 以射线样本的相互读取和学习嵌入补单点视角外观；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定合成场的指标方向不一，证据不支持物理测量或线上 FPS |
| [kNN Prompting: Beyond-Context Learning](https://arxiv.org/abs/2303.13824v1) | 2023-03-27 | 将已计算的完整输出分布写成带标签的邻居库，推断不扩上下文；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 检索资产](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [Hard Sample Matters a Lot in Zero-Shot Quantization](https://arxiv.org/abs/2303.13826v1) | 2023-03-27 | 合成校准人口与量化学习分别加难样本，使教师输出比较更接近真实困难切片；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化分布](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [Fantasia3D](https://arxiv.org/abs/2303.13873v1) | 2023-03-27 | 将显示几何与可换光照的材质分开优化，而不是联合拟合一套渲染颜色；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同提示定性消融，不校验真实材质或几何 |
| [QD-DETR](https://arxiv.org/abs/2303.13874v1) | 2023-03-27 | 用查询交叉注意力和不相关查询负对分别处理片段局部证据和忽略查询的问题；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 帧级目标](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围帧级目标与监督接入空间) |
| [Remind of the Past: Incremental Learning with Analogical Prompts](https://arxiv.org/abs/2303.13898v1) | 2023-03-27 | 不回放旧图，以冻结旧模型和新图学习漂移代理，再更新多原型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：旧模型与原型仍需访问，有限分类条件不支持一般免回放 |
| [Concurrent Composition of Successor Features](https://arxiv.org/abs/2303.13935v1) | 2023-03-27 | 固定一组奖励特征，对模拟任务的新权重重用价值估计并组合策略；2 + 1 + 2 = 5 | 标准完成 | 仅报告：收益限同一 PointMass 仿真和给定奖励基 |
| [LINe](https://arxiv.org/abs/2303.13995v1) | 2023-03-27 | 先按预测类别挑对 logit 有用的神经元，再剪截异常激活进行 OOD 检测；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准与放行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Accelerating Vision-Language Pretraining with Free Language Modeling](https://arxiv.org/abs/2303.14038v1) | 2023-03-27 | 每个目标单独封闭自身及泄漏路径，解开上下文破坏与实际监督位置；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 目标和计算路径](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径) |
| [Scaling Expert Language Models with Unsupervised Domain Discovery](https://arxiv.org/abs/2303.14177v1) | 2023-03-27 | 自动分簇独训完整语言模型，推断对可见前缀选少量专家并混合输出概率；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21 独立完整专家](../../../../books/part-02-model/21-moe.md#组合兼容-dense-experts-与同一-checkpoint-破对称是不同起点)；局部混合与同费数据留报告 |
| [Make-It-3D](https://arxiv.org/abs/2303.14184v1) | 2023-03-27 | 把参考图纹理搬到粗几何产生的点，再用扩散先验补未观测面；2 + 1 + 2 = 5 | 标准完成 | 仅报告：新视图评价未测不可见表面的真实几何 |
| [FastViT](https://arxiv.org/abs/2303.14189v1) | 2023-03-27 | 改成可折叠的线性混合支路，减少推断时独立残差和访存；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 条件化执行成本](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从候选-kernel-到带条件的成本模型)；实测限作者设备 |
| [Masked Scene Contrast](https://arxiv.org/abs/2303.14191v1) | 2023-03-27 | 用有点对应的合成场景视图替代帧对，再分验交叉遮盖重建；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 配对与目标](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围帧级目标与监督接入空间) |
| [The Sparse Abstract Machine v2](https://arxiv.org/abs/2208.14610v2) | 2023-03-27 | 重要修订：新增 ExTensor 固定非零数重放，把抽象流与有限 tile 的分段趋势联系；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 布局和运行条件](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [When and Why Vision-Language Models Behave like Bags-of-Words v3](https://arxiv.org/abs/2210.01936v3) | 2023-03-27 | 重要修订：关系子任务的原 CLIP 基线下修、微调数值未变，改变旧比较；不重复评分 | 深入完成 | 仅报告：确版评价数字纠正，不改既有表示原理 |
| [Task Residual for Tuning Vision-Language Models v2](https://arxiv.org/abs/2211.10277v2) | 2023-03-27 | 重要修订：新增逐例正确→错误与错误→正确的同分母比较；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 绑定完整评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)；新计数留报告 |
| [Misspecification in Inverse Reinforcement Learning v2](https://arxiv.org/abs/2212.03201v2) | 2023-03-27 | 重要修订：分别说明固定转移下的等价与跨转移均保序的反例；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 奖励不唯一](../../../../books/part-04-training-system/31-rlhf.md#从示范推测奖励不等于恢复唯一动机)；精确反例留报告 |
| [Diversity is Definitely Needed v3](https://arxiv.org/abs/2302.03298v3) | 2023-03-27 | 重要修订：新增两种潜特征采样的真实测试集对照；不重复评分 | 深入完成 | 仅报告：策略同时改变组合支持，不能确定单独多样性的因果或最佳比例 |
| [ChatGLM-6B 多卡装载提案 #241 公开修订](https://github.com/zai-org/ChatGLM-6B/pull/241) | 2023-03-27 | 重要修订：默认同卡放置、显式手工映射覆盖、成功回退后另存 tokenizer；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 目标布局与逻辑状态分开](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难)；接口变化仅留报告 |

## 4. 证据与知识整合

作者确版证据如下；[相邻版判断](../_sources/daily-20230328/DISCOVERY.md#已识别的-replace-队列)只作修订校准入口，不代每日独立复核。

### [Enhancing Unsupervised Speech Recognition with Diffusion GANs](https://arxiv.org/abs/2303.13559v1)

[#35 v1 §2–3、表 1–2](https://arxiv.org/pdf/2303.13559v1#page=4)：给生成的语音标签和真实文本端标签同时注入随时钟变化的噪声，再由读到时钟的判别器训练；这不是在转录输出逐步跑声学扩散。Librispeech 同 w2v-U-L、4-gram 下 test-clean/other WER 13.8/18.0→12.1/16.4；用额外 ST 或 Transformer LM 又是另一配方，TIMIT 测 PER。无配对训练仍需语音和文本、反复判别与噪声，不能从单次读数归因所有稳定收益或推断加速。仅报告有限训练对照，不访问声学媒体。

### [Efficient Symbolic Reasoning for Neural-Network Verification](https://arxiv.org/abs/2303.13588v1)

[#48 v1 §3.2–3.3、表 2](https://arxiv.org/html/2303.13588v1#S3.SS3)：把跨层激活的关系保存到二次约束再松弛，局部证书绑定指定输入和支持，数据无关版本量的是更宽条件下的界；松弛不够紧只表示不能证明，不产生真实违例。MNIST 小／中模型 ShenBao 的 CPU SDP 平均 102.4/426.2 秒为一次求解，一图有多个分类比较；GPU BCP 2.1/1.8 秒则是全 200 个输入，不能取比例当同计算成本。限论文防御性证明与性能边界，不读或给攻击步骤、不当通用安全放行方法。

### [Prompting Large Language Models to Generate Code-Mixed Texts](https://arxiv.org/abs/2303.13592v1)

[#50 v1 §2.2、Fig.3–4](https://arxiv.org/pdf/2303.13592v1#page=5)：母语评审把单语、借词、句内组分的混用按 0–3 标度判，并另标语义错误和指令失配。在受测五个英语—东南亚语言组合中，ChatGPT 的较深混用更常见，davinci-003 能混用但有语流不自然或词重复；BLOOMZ 这组提示几乎未混，不能归因于是否训练过该语言一项。比较是同批任务的输出诊断，未证明增加下游收益，母语复审和提示改写有成本。Ch66 已分开形式遵守、内容与迁移，本文不授权各方言自动生成可用。

### [Adaptive Similarity Bootstrapping for Self-Distillation](https://arxiv.org/abs/2303.13606v1)

[#53 v1 §3、表 2–3](https://arxiv.org/pdf/2303.13606v1#page=6)：按同图增强的表示距离相对队列邻居的名次决定是否换邻居监督，差时保原同图视图。ImageNet-1k 双裁剪、同 DINO-2 ResNet-50 100 epoch，常开邻居不收敛；自适应的 kNN/linear 50.7/60.1，仅比基线 50.2/60.0 微升。ViT-S/16 的提升来自 800 epoch 的另一模型预算，不能与前者合计。缓存及近邻需要额外计算，相似性是代理、同错近邻可保留，不能推普适无塌陷。仅报告自蒸馏邻居门在受测配方的效果。

### [Is ChatGPT a Good Grammar Checker?](https://arxiv.org/abs/2303.13648v1)

[#71 v1 §3.2、表 5–6](https://arxiv.org/html/2303.13648v1#S3.SS2)：从 100 句对照另抽 20 句由两人标欠改、误改、过改。ChatGPT 为 3/3/30，GECToR 13/4/0、Grammarly 14/0/1；这里是修改问题次数，可一条有多个，不是 20 条正确率。参考比对的 F0.5 和人工错误类型给不同答案；作者在修改中看到等义或可读性改进，也不能说过改全部正确，须分语义变化与任务要求。Ch66 已保留人审界面、诊断粒度和参考身份，范围不扩大成语法工具排行榜。

### [Temperature Schedules for Self-Supervised Contrastive Methods on Long-Tail Data](https://arxiv.org/abs/2303.13664v1)

[#80 v1 §4–6、表 1–3](https://arxiv.org/pdf/2303.13664v1#page=8)：改变对比温度会重新权重组内难负例，日程在组与实例分辨之间移动，不等重采样长尾。MoCo CIFAR100-LT 比例 150 时，few-shot 线性读出 22.73→22.78，kNN@10 25.36→26.75；表 3 CIFAR100-LT 的长尾线性头，SimCLR+TS 33.28 仍低于 SDCLR 34.23。温度搜索、同预算训练与多读者统计均计费，局部测试不证明余弦日程最优。只保留受测收益异质性。

### [End-to-End Diffusion Latent Optimization Improves Classifier Guidance](https://arxiv.org/abs/2303.13703v1)

[#94 v1 §3–5、表 2](https://arxiv.org/pdf/2303.13703v1#page=7)：用可逆采样轨迹重建反向状态，在最终图的评价器算梯度，改最初噪声，而传统局部 guidance 读的是临时去噪代理。CUB 的类内 FID 相对无引导生成变化为 -3.2%（本法）、+6.1%（作者局部对照）；不是同一到达解或任意评价器成立。轨迹可逆不免额外反向重建，内存不随缓存步数线性增长不等每次总调用少；也不从质量代理签性能。Ch24 已要求整轨迹费用及目标验收，不采图像素材。

### [Conditional Image-to-Video Generation with Latent Flow Diffusion Models](https://arxiv.org/abs/2303.13744v1)

[#111 v1 §3–4、表 2–3](https://arxiv.org/pdf/2303.13744v1#page=7)：将运动/可见性作为待生成 latent flow 和遮挡图，warp 首帧的图像特征再由单独训练的 decoder 预测各帧。MUG 128 下 LDM 的 train/test FVD 67.51/126.28，LFDM 14.17/32.09；同一 MUG 自重建 L1 .419→.418 几乎不动，所以 FVD 改善不能从重建精度一项解释。40 帧采样在 32×32 flow/遮挡表示中还要迭代与解码；首帧不可见或大运动处的外观来自先验。Ch24 已要求把对应、写入支持和非目标输出分验，不取媒体或个人数据。

### [EdgeTran](https://arxiv.org/abs/2303.13745v1)

[#112 v1 §III–IV、表 II/VI](https://arxiv.org/pdf/2303.13745v1#page=13)：先在多设备上用实测延迟、能量、峰值功率训练搜索代理，再按配置做 grow/prune 和实测回归。表 VI 的最低延迟为 M1 GPU 4.35 ms、A100 5.69 ms，按表约低 23.6%，与正文所称 22.0% 不一致，以表列原值为主。各设备选的是各自模型；表 II 所报采样 batch M1 为 32、A100 为 128，并非同模型同批硬件对照。最佳能量模型不与最低延迟同构；搜索、后训练、测功和输出任务均需留档，服务并发与 SLO 未披露。Ch49 已要求将候选与设备/工作负载身份一起验收。

### [Sparsifiner](https://arxiv.org/abs/2303.13755v1)

[#117 v1 §3、表 2–3](https://arxiv.org/pdf/2303.13755v1#page=6)：先下投影 K 作低成本连接预测，再按连接稀疏乘，不把头剪掉也不保证每个后续 kernel 真跳过零。DeiT-S 保留率 .9 时注意力 MFLOPs 396.8，反高于原 357.7；到 .3 才为 183.6、Top-1 79.83 对 79.82，.01 时跌到 73.03。384×384 的 DeiT-T 另见注意力 proxy 降 84% 而总 FLOPs 只降 36%。掩码、索引、调度与硬件峰值需真实结账，不能换算端时延。Ch49 已区分算法稀疏、执行身份与硬件实际工作。

### [MuxFlow](https://arxiv.org/abs/2303.13803v1)

[#147 v1 §5、§7.2 图 10](https://arxiv.org/pdf/2303.13803v1#page=10)：在 MPS 共置之上限制离线负载的资源用法，再由设备监测触发回撤/回收；在线延迟是独立保护目标。1,000 张 Tesla T4、125 台机器的 12 小时 testbed 中，online-only 是每个调度间隔停离线一分钟的参照；与该参照相比，共置时平均在线延迟 +16.0%、p99 +15.3%，全体 GPU 平均利用率 4.0×，另有 SM activity 4.7×、显存使用 1.5×，不是队列利用率。离线配置 PyTorch 1.8/CUDA 11.1，线上驱动/框架多样；testbed 与生产观察分开，不能签任意负载的保护或租户安全。Ch63 已把机会资源、回收/干扰和前台验收独立计费。

### [Error Analysis Prompting Enables Human-Like Translation Evaluation](https://arxiv.org/abs/2303.13809v1)

[#153 v1 表 1–3](https://arxiv.org/pdf/2303.13809v1#page=3)：提示让评价器先识别译文错误与严重度，再把结果用于系统排序。WMT20 两个方向各 40 句，系统分和人工 MQM 的句段分分开；中英 ChatGPT-EA 系统 pairwise 60.71、胜 COMET 50.00，句段 Kendall 36.73 却低于 38.97。提示、输入排列及同批评分可能影响读数，需独立人工核错误，不把生成解释或更高系统排名当逐句准确。Ch66 已把诊断粒度与实际判分责任分开。

### [ABLE-NeRF](https://arxiv.org/abs/2303.13817v1)

[#158 v1 §3–4、表 1–2](https://arxiv.org/pdf/2303.13817v1#page=6)：样本在射线上用 attention 相互读取，局部可学习嵌入供视角依赖外观估计；它不是多加一条测得的反射光。Blender 合成集合有/无 LE 35.02/34.05 PSNR；Shiny Blender 本法 33.88 低于 Ref-NeRF 35.96，而 SSIM .969 略高于 .967。射线采样、两级网络和注意力会改变计算，原表不认证实时 FPS 或物理辐射正确。仅报告图形表示边界，不推广到真实世界因果。

### [kNN Prompting: Beyond-Context Learning](https://arxiv.org/abs/2303.13824v1)

[#162 v1 §2–4、表 2/3](https://arxiv.org/pdf/2303.13824v1#page=5)：预先用同提示运行支持样本并存完整词表输出分布与标签，在线按 KL 找邻居，再按邻居标签投票；不是让请求读到更长 KV 前缀。少样本表 2 完整分布均值 79.64、仅标签词 72.41，对比若有截断另记；128 支持规模下表 3 的总体 85.38 高于 ICL ensemble 82.45，RTE 却 61.7 低于 65.1。建库、存储全分布、模型/提示版本变更和邻居查找均费。Ch76 已把表示、资产与 query 版本作为检索责任，不能把校准改善当免费去偏。

### [Hard Sample Matters a Lot in Zero-Shot Quantization](https://arxiv.org/abs/2303.13826v1)

[#164 v1 §3–4、表 1–3](https://arxiv.org/pdf/2303.13826v1#page=7)：先在合成校准图中提高相似特征/竞争类的困难度，再在量化训练里提高较难匹配的预测和中间特征的权重。ImageNet ResNet-18 W3A3，HAST 51.15±.27、IntraQ 45.51，真数据 51.95；MobileNetV2 W4A4 另有 65.60±.27 对真数据 67.90，不能把误差说成消除。合成 5120 图及再训练付费，困难度是冻结教师的代理，不验证运行 kernel 实速或生产域保证。Ch49 已按校准分布、量化配置和部署切片分别验收。

### [Fantasia3D](https://arxiv.org/abs/2303.13873v1)

[#189 v1 §3–5、图 6/10](https://arxiv.org/pdf/2303.13873v1#page=6)：用法线条件优化 DMTet 显式网格，再以材质分支建模 BRDF；渲染时可以换光照而不重建网格。同提示单例中，改为同网联合更新出现不可信形状，改为固定材质的着色输入出现扭曲，换成纯漫反射也削弱外观。重照是 Blender 中、对已生成材质的控制，不是实测反射或独立大量几何评估。8 张 RTX 3090 的两阶段报告约 25/20 分钟，不能充当推断帧率。仅报告此分工及局部消融。

### [QD-DETR](https://arxiv.org/abs/2303.13874v1)

[#190 v1 §3、表 4–5、图 4](https://arxiv.org/pdf/2303.13874v1#page=7)：用文字对片段做跨注意力，并对不匹配的视频—问题组合抑制所有片段显著性。QVHighlights 验证集五次均值，基线 MR 平均 mAP 30.73、只加跨注意 34.07、只加负对 35.40、全开 41.22；四项全开 HD mAP 39.13 却略低于去掉 DAM 的 39.21。替成同深度自注意另有对照；正对分布只取真片段，不能把负对分数或更好 hit 说成理解语言。与 Ch23 已有全局配对不能保证局部消费者得到对应监督相同，不写第二份通则。

### [Remind of the Past: Incremental Learning with Analogical Prompts](https://arxiv.org/abs/2303.13898v1)

[#195 v1 §3.2–3.4、表 1/5–8](https://arxiv.org/pdf/2303.13898v1#page=7)：让当前样本经像素提示后在冻结旧模型中接近旧类多原型，再以这些代理样本在新旧网络的差量纠正旧类表示。Split CIFAR-100 无旧图片缓存，与同为无缓存的 SDC-SNMP 比，最终平均准确率 82.31→87.87，遗忘 14.44→2.78；非增量上界 91.98。仍须旧骨干、类原型与新图，提示额外训练后丢弃；增原型会抬运行内存，不证明原型保留每个旧样本。仅报告这类有旧状态的漂移估计。

### [Concurrent Composition of Successor Features](https://arxiv.org/abs/2303.13935v1)

[#207 v1 §III、§V.B–C、图 4](https://arxiv.org/pdf/2303.13935v1#page=7)：在同一 PointMass 模拟状态与奖励特征基中，通过新奖励权重重算旧策略的价值，并比较直接选择、分布组合和价值引导组合。图 4b 改组合任务里的成功奖励权重，现成多任务策略较单任务 SAC 更少退化；并未生成新动力学或未见奖励特征。曲线是选过超参后的每个方法五次、均值及两标准差，100 次搜索/方法；共享特征、各基础策略和对照占训练预算，转移时免重训不等整次实验免费。仅报告仿真。

### [LINe](https://arxiv.org/abs/2303.13995v1)

[#231 v1 §3–4、表 1–2/6](https://arxiv.org/pdf/2303.13995v1#page=6)：在训练分布按类估计最后层神经元重要性，测试时按当前预测类裁权重/激活并限制激活值，仍以能量分数区分。CIFAR-100 在六个普通图像 OOD 集的平均 FPR95，DICE 49.72%、LINe 35.67%；CIFAR-10 是 20.83% 与 14.71%。这是各检测器达到相同 ID 真阳性率的工作点，不是共用一个数值阈值，也不等部署误报或原分类准确率；剪截比例及混入人口改变时重验。Ch66 正区分排名、校准和放行，不纳其他领域。

### [Accelerating Vision-Language Pretraining with Free Language Modeling](https://arxiv.org/abs/2303.14038v1)

[#245 v1 §3.2–3.3、表 1–3](https://arxiv.org/pdf/2303.14038v1#page=6)：先分别编码左右上下文，再按目标构建可见边界；目标自己的 token 总不能回到它的解码输入，即使其余破坏区间很短，依然可对所有位置计损失。CLIP-B/32 同表，FLM 默认每位置破坏率 1/L、预测率 100%，MLM 15%/15%；作者 GPU-days 22.7 对 58.7，VQA test-dev 73.85 对 73.52，Flickr30K 文本召回@1 87.40 对 88.40；AR 是 9.6 GPU-days 但多项质量更低。数字只绑定原多任务计算和预训练设定，不是相同实测 FLOPs 或普遍更快。Ch28 已分可见条件、监督位置和计算预算。

### [Scaling Expert Language Models with Unsupervised Domain Discovery](https://arxiv.org/abs/2303.14177v1)

[#297 v1 §2、§4.1–4.5、图 5/10/11](https://arxiv.org/pdf/2303.14177v1#page=10)：文档按自动聚类分给独立完整专家；推断由可见前缀定前几位并混合这些模型的词元概率，不是逐层 router/FFN 共享。等每专家大小时用累计训练 token 匹配训练 FLOPs，并另报告更新耗时。168B token、128 簇实验中，Top-4 用约 3.1% 总参数且近于全混合；这个百分比不是权重常驻量或 serving 时延，等效计算倍数也是由曲线插值得到。聚类、独立 checkpoint 和选中多个模型的前向均需计费。Ch21 已把完整专家独训、兼容接口及输出混合和层内 MoE 区分；此处不同分区与 Top-k 曲线只留版本证据。

### [Make-It-3D](https://arxiv.org/abs/2303.14184v1)

[#300 v1 §3、表 1–2](https://arxiv.org/pdf/2303.14184v1#page=6)：先由单图和冻结二维先验约束粗 NeRF，再将参考视点颜色投到表面点，用先验优化未观察的内容。DTU 粗到细参考视角 LPIPS 0.1427→0.0908，新视角 CLIP 相似度 87.50%→95.65%，比较跨的是两个阶段；Point-E 无定义的参考视图，不能把空白当零。额外点渲染和逐样本优化付费，CLIP 相似度不测真实遮挡区域的几何。仅报告分开验收参考与生成视点的局部结果。

### [FastViT](https://arxiv.org/abs/2303.14189v1)

[#302 v1 §3.2、表 1、图 1–2](https://arxiv.org/pdf/2303.14189v1#page=3)：先把 ConvMixer 中的非线性移除并改运算顺序，使已固定 BN 的线性分支和 identity 能代数折入 depthwise conv；这是该新训练图的推导，不是原非线性 block 无损折叠。作者 256 输入的消融，从 pooling 换到 RepMixer，移动时延 2.25→1.58 ms、Top-1 77.6→78.5；再加训练期过参数化，表中时延同为 1.26 ms、准确率 78.0→78.9（含上一行已完成的因式分解）。设备是 iPhone 12 Pro，另有 RTX 2080 Ti 的整模型曲线；不推出折叠后低比特舍入仍等价、任意后端受益。Ch49 已按实际图和运行代价验收。

### [Masked Scene Contrast](https://arxiv.org/abs/2303.14191v1)

[#304 v1 §3–4、表 1a–e](https://arxiv.org/pdf/2303.14191v1#page=7)：场景点云经空间/光度变换得到可追溯的点对，交叉遮盖后分别预测颜色和法线，另做对应点对比。同一场景视图、30k 次迭代，遮盖开关对 ScanNet 20 类 FT mIoU 74.4→75.0，报告时间 11→14 h；原帧匹配 74.0/48 h 的 100k 迭代与数据制备均不同，不能把所有墙钟收益给遮盖。两侧同混也低于只混 query（73.7 对 74.4）；Ch23 已要求按配对粒度和独立监督接口分测，不把分割表现写成场景运行保障。

### [The Sparse Abstract Machine v2](https://arxiv.org/abs/2208.14610v2)

[#379 v2 §6.4/Fig.15](https://arxiv.org/pdf/2208.14610v2#page=12)相对 [v1](https://arxiv.org/pdf/2208.14610v1#page=12)新增 ExTensor 对固定每矩阵非零数而改变维度的稀疏乘法重放；SAM 流图和 CUSTARD 本身旧版已有。128×128 PE tile、17 MB 末级缓冲、68.256 GB/s 模拟 DRAM；小维度随非空 tile 增多先变慢，再靠跳空变快并趋于饱和。非零数固定不固定访问代价。这里是特定模拟器的周期趋势，不是后端可部署性或实际模型、芯片吞吐。Ch49 已把稀疏模式、可执行布局和真实运行成本分开。

### [When and Why Vision-Language Models Behave like Bags-of-Words v3](https://arxiv.org/abs/2210.01936v3)

[#387 v3 Table 6](https://arxiv.org/pdf/2210.01936v3#page=20)对 [v2 Table 6](https://arxiv.org/pdf/2210.01936v2#page=18)：VG-Relation 上 CLIP .63→.59，CLIP-FT .63、NegCLIP .81 不变。于是该表的普通微调相对原模型由持平变成 +.04，不能沿旧版口径说两者相等；不更动其他表或用这列证明改变了训练样本或权重。文中也补充了句序扰动的三 seed 说明，不能把它当这一个关系指标的置信区间。仅报告显式基线更正。

### [Task Residual for Tuning Vision-Language Models v2](https://arxiv.org/abs/2211.10277v2)

[#397 v2 p.14](https://arxiv.org/pdf/2211.10277v2#page=14)相对 [v1 p.14](https://arxiv.org/pdf/2211.10277v1#page=14)，在 ImageNet 4-shot 后按同一 50k 测试集，相对原模型报告 W2R/R2W：TaskRes 3037/1702、CoOp 4161/4599、CLIP-Adapter 3542/2925。TaskRes 新错少但改对的原错也较少；净 1335 不是“纠正最多”，翻转数不能证明几何决策边界完全保留。残差机制和旧方差结果不重报；Ch66 的比较接口已要求同对象和分开报告错误迁移。

### [Misspecification in Inverse Reinforcement Learning v2](https://arxiv.org/abs/2212.03201v2)

[#414 v2 §2 定理 2.6 和 §4 末反例](https://arxiv.org/pdf/2212.03201v2#page=7)相对 [v1](https://arxiv.org/pdf/2212.03201v1#page=7)，显式重述固定 MDP 下策略保序的正缩放、势塑形和依赖当前转移核的后继奖励重分配；不能把固定核的判别直接量化到所有核。新增例在相同的状态—动作上交换两个后继的 1 与 .5，其他转移是零；原作者用它说明对所有核保持策略排序不必由一个共同的正缩放和势塑形给出。不把这两个奖励称为同一真实效用，也不把结论推广到任意折扣、奖励模型或部署。Ch31 已将行为可解释性、特定转移动力学和恢复真实动机分账。

### [Diversity is Definitely Needed v3](https://arxiv.org/abs/2302.03298v3)

[#446 v3 §4.2.2 p.5](https://arxiv.org/pdf/2302.03298v3#page=5)对 [v2](https://arxiv.org/pdf/2302.03298v2#page=5)：原文称从真实 CIFAR10 样本抽取「每类 60 张」取得特征，同段另写 1% 但未给足切分信息，不自行换算或推断划分独立。比较从每类特征全集的凸包采样，或每次只从随机三份特征采样；合成图训练 ResNet-50 后在真实 CIFAR10 测试 Top-1 为 35.01% 与 52.6%。新增这两组而非刷新主结果。采样支持、语义邻近与插值分布一起变，60 既非跨类总数也非合成集大小；不授单独多样性的因果或新域迁移。

### [ChatGLM-6B 多卡装载提案 #241 公开修订](https://github.com/zai-org/ChatGLM-6B/pull/241)

[原始公开事件和前版](../_sources/daily-20230328/DISCOVERY.md#chatglm-6b-241-当窗公开差额)及[独立准入](../_sources/daily-20230328/ADMISSION_CHATGLM241_INDEPENDENT.md)定位 `6a5267a` 和 `c313af` 在北京 03-27 已可见。只比较前一窗 `8101d75` 到[末版 utils.py](https://github.com/zai-org/ChatGLM-6B/blob/c313af0639b9d1c27a8d5e65f73b6ed683e63ee3/utils.py)：原先词嵌入在首卡、末 norm 和输出 head 在尾卡；自动图将三者共置首卡并调整首卡已用层计数。只有多卡且未传 `device_map` 才构造这幅默认图，手工 map 不受此共置约束，单卡路径没有变成分片。原有 `ValueError` 回退是加载后的重存/再派发，不是精确缺索引判断；新增加的 tokenizer 复制只在第二次派发成功且传入 tokenizer 时发生，复制本身可以失败。Ch35 既已分逻辑权重身份、目标所有权与保存布局，代码的版本参数保留在日报。不依据作者注释认证跨系统修复，不运行代码、无硬件延迟/峰值显存实测，也不是张量并行或本窗合并。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- OpenAI Research 旧页没有同窗带日期的目录；Anthropic 近邻越过窗尾；DeepMind 的同窗目录不能给公开日，Google Pubs 及 FAIR 仅有窗外近邻；普通 Blog/RSS/Newsroom 窄切片不能补足。DeepSeek 历史域名只得 2 月中间页；MiniMax 两地区近邻均为 2026。各仅以[对应原始路线](../_sources/daily-20230328/DISCOVERY.md#每日机构切片)回收窗内可读带日目录，或以该机构具名材料的同期确版和日期点补。
- Z.ai、ERNIE 官方旧仓按本窗定点复取仍为 403 限额；仅恢复同窗可读默认支记录及用以证明公开的 PR/发布/提交原件，不把仓内时间自动作首公开。Hunyuan 用户暂停，只有明确解除才恢复，未访问。
- [Sparks v2](https://arxiv.org/abs/2303.12712v2)只保留原榜版本身份：若以后有安全范围内的具名非操作性评价变更及直接前版，只定点重开该差额；不读或采用受限内容，不以 v3 推本窗，不改原先发日。

## 6. 复核

复核者：Pauli（非本日报、作者侧记及 Books 作者）

结论：通过

[独立终审](../_sources/daily-20230328/FINAL_INDEPENDENT.md)核实际 31 项证据和 Books 处置，读回 EdgeTran 表值、MuxFlow 利用率口径、Diversity 每类 60 张的三项修正，复用具名排除和 #241 确版准入，并核日期、来源及 §5 隔离。无书稿写入；终态 V3 校验通过，格式校验不替代独立语义复核。
