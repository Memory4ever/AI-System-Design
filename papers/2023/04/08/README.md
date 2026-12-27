# Daily Research — 2023-04-08

**规范：** V3
**窗口：** 2023-04-07 ～ 2023-04-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:52:57+08:00

## 1. 结论

北京 04-07 的官方 arXiv 榜有 489 个原始条目，14 个首版与 4 个重要修订均完成证据、Books 处置和整日独立复核。PACT 已有 2022 年赛事报告，本窗不重列。Cerebras-GPT 分计预训练与预期推理费用，不重算较早权重发布；两阶段推理的远端调用率、接受率和错误率是不同测量。RPTQ v2 更正配置名而不更改结果，各项处置均无需新写 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)当窗筛出 0；Research 精确 CDX `[]`。 | 受阻 | RSS 不代历史 Research。 |
| SRC-ANTHROPIC | [当窗 Research 原页](https://web.archive.org/web/20230407014716id_/https://www.anthropic.com/research)读 1 精选、15 张带日卡片，最新 03-16。 | 已检查 | 仅限同期可见 Research 索引。 |
| SRC-GOOGLE-AI | [Atom 当窗](https://blog.research.google/feeds/posts/default?published-min=2023-04-06T16%3A00%3A00Z&published-max=2023-04-07T16%3A00%3A00Z&max-results=50)实读 Starline 和 HyperBO 两项；[当日 Google Pubs 载荷](https://web.archive.org/web/20230407140527id_/https://research.google/static/data/publications-baaf3d823d29bbd536f4d0f0c7d8dc8d76c6b1329d89cb37b093815ee6bcd59c.json)15,042 项，其中 2023 年 152 项，但没有可用于裁窗的单列日字段；DeepMind Research 精确 CDX `[]`。 | 受阻 | 博客已查，论文题录不可按日裁切，不当零论文。 |
| SRC-META-AI | [旧 FAIR 本窗快照](https://web.archive.org/web/20230406182715id_/https://research.facebook.com/publications/)首屏 10 张 Paper 卡的标签均晚于捕获日；[Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-06T00:00:00&before=2023-04-08T23:59:59&per_page=100&_fields=link,date_gmt,title)查回空数组。 | 受阻 | 不用后期标签或 Newsroom 断言 FAIR 当日无新技术。 |
| SRC-QWEN | 博客精确 CDX `[]`；[阿里云 04-11 原通知](https://startup.aliyun.com/city/sh/notice/1645704943035387906.html)明示 04-07 开始定向企业邀测。 | 受阻 | 邀测不证明公开权重、技术机制或 04-11 的集成已对外。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)精确 CDX `[]`。 | 受阻 | 缺本窗可解析技术入口。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)精确 CDX `[]`。 | 受阻 | 缺同期第一方发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问此源或替代入口。 | 受阻 | 仅用户恢复后重开。 |
| SRC-ZAI | 机构 Research 精确 CDX `[]`，捕获的 Git 图 12 项。两个[实际公开主线树](../_sources/daily-20230408/DISCOVERY.md#机构源终态与实质排除)的 Demo 文件一致，分支曾改默认值不代表发布树采用；其他具名变更仅文档或依赖声明。 | 受阻 | 只核受影响版本边界，不代研究目录或实际部署。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四路 11/0/0/0、均无续页，按 PublishDate 本窗 0。 | 已检查 | 限可见切片。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)精确 CDX `[]`；捕获的旧 Git 图本窗 0。 | 受阻 | 不能由 Git 图推断完整机构发布。 |
| SRC-XIAOMI-MIMO | [正式披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)的 MiMo 技术线始自 2025-04。 | 不适用 | 只限 MiMo。 |
| SRC-MINIMAX | 中、英文官方 Blog 精确 CDX `[]`。 | 受阻 | 缺同期可裁技术正文。 |
| SRC-ARXIV | [04-07 官方日榜](https://web.archive.org/web/20230407024813id_/https://arxiv.org/list/cs/new)259 New／46 Cross／184 Replace，[已保存原件](../_sources/daily-20230408/20230407.arxiv.20230407024813.html.gz)；DataCite 643 条、3 页作辅助，不覆盖 Replace。 | 已检查 | 18 个家族入表，限[独立准入](../_sources/daily-20230408/ADMISSION_INDEPENDENT.md)所述主线主题，不主张全学科召回。 |
| 表外：[DCASE 2022](https://dcase.community/challenge2022/task-automatic-audio-captioning-results) | 只定点核 #109 同作者官方文本原件 §2、§4/Table 1；保留[去重依据](../_sources/daily-20230408/DISCOVERY.md#作者证据收口与新增排除)。 | 已检查 | 更早正式挑战报告已支持相同命题；不扩扫赛事或取媒体。 |

未触发额外按需来源，未扫周频来源。

## 3. 候选与判断

14 个首版与 4 个更版家族；[逐项命题与代表性排除](../_sources/daily-20230408/DISCOVERY.md)保留原榜、材料及主题边界。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BiSupervised](https://arxiv.org/html/2304.02654v1) | 2023-04-07 | 本地升级与远端拒答分开定阈值和核算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受任务和设备约束的比较，不批准统一线上成本或阈值 |
| [Behavioral estimates of conceptual structure](https://arxiv.org/html/2304.02754v1) | 2023-04-07 | 同一概念集的不同提问方式可给出不一致的表示估计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小概念集与具体 elicitation，不推模型内部机制 |
| [Can Large Language Models Play Text Games Well?](https://arxiv.org/html/2304.02868v1) | 2023-04-07 | 拆开已知单步、逆向／多步及有外部提示的游戏行为；2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史 ChatGPT、给定攻略文字及人工 relay 的切片，不推世界状态一定不存在 |
| [Dense Retrieval with Unanswerable Counterfactuals](https://arxiv.org/html/2304.03031v1) | 2023-04-07 | 保持话题相关而删答案依据，用成对反例训练检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限给定反事实构造及解答者，不新设一般检索正确性契约 |
| [ETPNav](https://arxiv.org/html/2304.03047v1) | 2023-04-07 | 拓扑图规划与连续控制分责，验证候选空间与障碍反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通导航模拟与已给深度条件，不授权真实安全 |
| [CoT-MAE v2](https://arxiv.org/html/2304.03158v1) | 2023-04-07 | 密／疏表示与重建／自回归监督分别消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限检索维度和训练协议，不把双载荷当通用收益 |
| [Cerebras-GPT](https://arxiv.org/html/2304.03208v1) | 2023-04-07 | 给固定生命周期估计提供训练与按 token 推理的两项预算，以及尺度配方比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限规模、loss、推理量假设，未证系统实付账单 |
| [When do you need Chain-of-Thought Prompting for ChatGPT?](https://arxiv.org/html/2304.03262v1) | 2023-04-07 | 同题按标准提示、触发词、显式流程比较，任务反侧不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一历史模型协议，不下统一提示或泄漏结论 |
| [Instruction Tuning with GPT-4](https://arxiv.org/html/2304.03277v1) | 2023-04-07 | 同源教师及评委与另设人评不是同一独立证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工样本与自动评价各保分母，不据联合变化改单变量教程 |
| [Diffusion Models as Masked Autoencoders](https://arxiv.org/html/2304.03283v1) | 2023-04-07 | 保留可见片作为条件，以加噪隐藏目标作扩散式重建；2 + 2 + 2 = 6 | 标准完成 | 仅报告：表示与生成读出各验，固定图像配方未证通用替换 |
| [TagGPT](https://arxiv.org/html/2304.03022v1) | 2023-04-07 | 自由生成再映射与先缩小可选标签不是同一流程；2 + 1 + 2 = 5 | 标准完成 | 仅报告：上游文本线索与词表约束限定适用，人评不签全任务正确 |
| [CL-DETR](https://arxiv.org/html/2304.03110v1) | 2023-04-07 | 从教师去冗余背景，将可信旧类与真实新类统一匹配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定增量检测标签、存储与匹配协议，不推广到一般增量预训练 |
| [Literary Paragraph Translation](https://arxiv.org/html/2304.03245v1) | 2023-04-07 | 同模型区分段落上下文权限与段落作为输出单位；2 + 1 + 2 = 5 | 标准完成 | 仅报告：文学段落切片与人评非译文完备验收 |
| [DependencyViT](https://arxiv.org/html/2304.03282v1) | 2023-04-07 | 转置消息方向，按条件剪低贡献叶节点，区分层级读出和删减收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：层级来自后处理及限定视觉骨干，不能替几何事实或服务加速 |
| [RPTQ v2](https://arxiv.org/html/2304.01089v2#S5.SS2) | 2023-04-07 | 重要修订：更正 W4A4/W4A8 文字身份；不重复评分 | 深入完成 | 仅报告：当窗更正标签；上窗已采 Ch49 布局，不重复写书 |
| [EfficientViT v3](https://arxiv.org/html/2205.14756v3#S3.T6) | 2023-04-07 | 重要修订：新增配置内指定端 CPU 的分割质量与延迟工作点；不重复评分 | 深入完成 | 仅报告：特定模型、框架、输入及设备，不能单独归因某个算子 |
| [Not Just Pretty Pictures v2](https://arxiv.org/html/2212.11237v2#S4.SS1) | 2023-04-07 | 重要修订：新增 NICO++ 的两骨干对照；不重复评分 | 深入完成 | 仅报告：具名数据域及标签，外观改变不是物理或因果证据 |
| [Zero-Shot Cross-Lingual Summarization v2](https://arxiv.org/html/2302.14229v2) | 2023-04-07 | 重要修订：新增 GPT-4 同任务交互对照，显式保留截断和入口差；不重复评分 | 深入完成 | 仅报告：自动指标和输出长度不代表语义保真，不能跨权限排模型 |

## 4. 证据与知识整合

### [BiSupervised](https://arxiv.org/html/2304.02654v1)

v1 §6/Fig. 5、Tables 2–6：本地门决定升级给远端，远端门再作接收判断。SQuADv2 仅有效输入时，峰值 EM `.722` 对远端单独 `.695`，此点 59% 走远端；约 38% 是同 EM 的另一点。纳入不可答后两模型都不能正确的占 63%，分母变化。两门各自的错接、拒答和服务成本须单独核，不能读成统一降本。

### [Behavioral estimates of conceptual structure](https://arxiv.org/html/2304.02754v1)

v1 Studies 1–2/Figs. 2–3：同为 30 个概念，特征枚举和三元选择分别得到行为表示。以经人核验的 GPT-3 特征枚举估计距离，与人类枚举／三元判断相比解释约 82%／74% 的距离变异；原始枚举、直接三元和隐藏向量是不同估计，不可互相替代。只采用提问与核验方式影响结论，不声称读取内部概念结构。

### [Can Large Language Models Play Text Games Well?](https://arxiv.org/html/2304.02868v1)

v1 Tables 1–2：文本游戏的见过关系、逆向及多步问法不是同一难度；导航探针总体 39.4%，两步 22.8%，且有 seen/unseen 普查切片。给攻略的互动结果还经过人工转发及重提示；只能说在这些可见权限下仍有误判，不从失败推出没有状态表征或训练时必然见过题。

### [Dense Retrieval with Unanswerable Counterfactuals](https://arxiv.org/html/2304.03031v1)

v1 §§3–4/Fig. 4/Tables 3–4：移除答案支持来造话题相关但不可答的配对，再比较让反例参与目标和普通硬负样本。固定 127 训练的抽取 reader、NQ 取 20 段时，只换 DPR→DPR+PiCL，EM 36.87→38.86；同一 FiD 比较 39.11→41.47。反例构法与标准负样本仍影响结果，不能代替判断真实网页的证据完备性。

### [ETPNav](https://arxiv.org/html/2304.03047v1)

v1 Tables IV/VI/IX：高层所见拓扑候选来自当前观测与历史，低层另尝试连续到达。R2R-CE 未见 split 同 GASA 下全局候选与局部候选 SR 57.21/53.92；深度和仅 RGB 的候选开放率 82.87/65.34 是另一组比较。Teleportation 是有权限的参考，不代表控制器或 real-world 安全。

### [CoT-MAE v2](https://arxiv.org/html/2304.03158v1)

v1 §§3、5/Tables 4–5：上下文 masked autoencoding 同时用 dense/lexical sparse 及重建、生成目标，不是 chain-of-thought。双视图 768 各维的 MS MARCO MRR@10 为 41.4，仅 dense 或 sparse 微调为 39.4/40.2；双视图减到各 384 为 40.9。负例、索引载荷和教师蒸馏另算，不把主表经蒸馏结果替代本消融。

### [Cerebras-GPT](https://arxiv.org/html/2304.03208v1)

v1 §§3.3–4/Figs. 4–6：Fig. 6 用预训练 FLOPs 加单位 token 推理 FLOPs 乘预计 token 量研究生命周期，而实际流量未测。Figs. 4–5 的 111M–2.7B 选定尺寸 μP 比较中，平均 Pile loss 相对拟合改善 0.43%，下游平均相对改善 1.7%，条件不是统一的全部收益。与 03-28 开放七个权重的新闻分开；本窗既不测 CS-2 服务账单，也不替代其他训练与推理负载的成本曲线。

### [When do you need Chain-of-Thought Prompting for ChatGPT?](https://arxiv.org/html/2304.03262v1)

v1 Fig. 3/Table 3：用相同题比较普通请求、触发词及显式零样本推理流程。Table 3 的 ChatGPT CSQA standard 73.2、触发词 74.0、CoT 68.3；另一符号任务 Letter 是 2.6、1.0、70.4。用例和提示不产生等 token 成本，训练集重合只是推测，不能借结果证明模型见过具体题。

### [Instruction Tuning with GPT-4](https://arxiv.org/html/2304.03277v1)

v1 §§2–4.2/Fig. 3：用 GPT-4 生成 52K 指令响应训练 LLaMA-7B，另有人评、GPT-4 评委与自动指令测试三条。§4.2 列出 252 条面向用户的待评指令，不把题数当成独立标注总数；模型评委及部分奖励监督来自同一模型源，不是第二个独立标签体系。语言种类、数据及预算未逐项配平，不将三个尺度或结果全归给教师替换。

### [Diffusion Models as Masked Autoencoders](https://arxiv.org/html/2304.03283v1)

v1 §§3–6/Fig. 6：保留可见块给 encoder，以加噪隐藏块及可见条件重建。默认 ViT-L 约 75% mask，消融中 45–85% 较稳，而 100% 隐藏相当于不保可见条件，top-1 83.4%。§5 的 400 epoch 消融不与 §6 的 1,600 epoch 主结果当等预算；生成补全漂亮不证明判别表征或像素真值。

### [TagGPT](https://arxiv.org/html/2304.03022v1)

v1 Fig. 3/Tab. 3：用同一任务中的 OCR/ASR 等派生文字描述内容，先生成自由标签再匹配现有词表，或先召回相关词表子集再选择。从数据中留出共 100 条不参与词表构造的样本供人评，标签多或同义冗余少不是正确率。长输入会截断；不能把读派生文字当模型已看到源媒体或把有限人评外推到其他标签政策。

### [CL-DETR](https://arxiv.org/html/2304.03110v1)

v1 §§3.2–3.4、Table 2：旧教师的背景预测会与真值新类冲突；先筛可信旧类前景，再与新标签作联合二分匹配。传统 KD 对加联合匹配的全类 AP 为 24.5→30.3；同表后续仍换伪标签选择、回放与校准，不能累积归因给首项。新旧标签不可见与每阶段不重复见同图，均限定该 COCO 协议。

### [Literary Paragraph Translation](https://arxiv.org/html/2304.03245v1)

v1 段落生成协议与人评：固定 `text-davinci-003`，比较孤立逐句、看整段仍逐句、以及整段输入整段输出。18 种语言对各抽 20 段，由人拆差错及整体偏好；整段译文的连贯与风格改善仍可伴有整段遗漏。上下文权限和输出单元须分别看，不按一次整体偏好给完整性保证。

### [DependencyViT](https://arxiv.org/html/2304.03282v1)

v1 §3/Fig. 2 与 Table 4：转置注意矩阵，改变由子块向父块发送的方向，Lite 再逐层删低消息叶；树形可视化另经最大生成树与分割匹配，非已观测的真实结构。Tiny 原／Lite 所报 75.4/73.7 top-1、1.3/0.8 GFLOPs，不能把剪枝的质量损失藏在不同基线或称真实墙钟。

### [RPTQ v2](https://arxiv.org/html/2304.01089v2#S5.SS2)

[v1](https://arxiv.org/html/2304.01089v1#S5.SS2)的文字把两侧 4-bit 解释挂到 W4A8；v2 改成 W4A4，Table 1–3 配置与数值已分开。没有新性能实测，不重写已采用的布局机制。

### [EfficientViT v3](https://arxiv.org/html/2205.14756v3#S3.T6)

[v2](https://arxiv.org/html/2205.14756v2)已有 ReLU 线性注意与多尺度分支。v3 ADE20K Table 6 新 B 系列，Snapdragon 8Gen1 CPU/TFLite FP32/batch 1 的 r480 B1 为 42.7 mIoU/0.10 s、SegFormer-B1 为 42.2/0.65 s；模型、分辨率与执行计划均不同，不隔离某算子或验出尾延迟。

### [Not Just Pretty Pictures v2](https://arxiv.org/html/2212.11237v2#S4.SS1)

[v1](https://arxiv.org/html/2212.11237v1)已有提示生成与非定向背景对照；v2 §4.1 新增 NICO++ 和两骨干的环境分布验证。已知与持出环境描述、标签和生成质量须分验，不能以外观变化认证物理干预、普遍稳健或真实因果。

### [Zero-Shot Cross-Lingual Summarization v2](https://arxiv.org/html/2302.14229v2)

[v1](https://arxiv.org/html/2302.14229v1)已给 ChatGPT 的多阶段及追加交互。v2 Tables 2–3 新 GPT-4 CrossSum 直接／直接加交互的平均输出为 227.1/102.2 token，R-1 为 13.7/20.3；Vicuna demo 的长输入被截断，只在 XSAMSum 评价。不是同内容权限、同预算或事实完整性对照。

## 5. 缺口与下一步

**本窗终态保留项。** 对 §2 的档案边界，不用于正面证据、Books 或无遗漏断言。若取得 UTC 04-06 16:00 至 04-07 16:00（右端不含）的第一方日目录、具名技术发布，或 Google Pubs 带可核逐日字段的原件，定点重开对应来源；混元仅用户恢复后重开。P2M 仅在新增同任务、同质量和相当部署输入输出的比较，或可分离的实际芯片测量时定点重开模型级命题；现有估算不支持净加速或 Books。

## 6. 复核

复核者：主协调，非本日报作者

结论：通过

[整日独立复核](../_sources/daily-20230408/FINAL_INDEPENDENT.md)核查 18 项确版与处置、原榜和机构实取范围，并复查 PACT 旧正式报告、P2M 前端估算、HyperBO 重复、Qwen 邀测和 ChatGLM 公共终树。表图定位已按回执更正；其他排除按理由分层抽查，不代表全榜逐项审阅。
