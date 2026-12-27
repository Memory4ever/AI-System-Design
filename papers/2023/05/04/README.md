# Daily Research — 2023-05-04

**规范：** V3
**窗口：** 2023-05-03 ～ 2023-05-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:29:08+08:00

## 1. 结论

05-03 arXiv 综合公告 502 条：286 New、37 Cross、179 Replace，非 502 篇新论文。本窗完成 24 个家族的审阅（22 个首版、2 项重要修订）：2 项已有覆盖、21 项仅报告、1 项整合。Unlimiformer 的共享 encoder-state 索引已写入 Ch22，通过实际独立 POST；MTrainS 的前稿已含带宽与能耗反例，不重复列为候选。ChatGLM Mac 部署说明未给出新模型或同机性能证明，不列候选。整日独立复核通过，仅限已核的窗口和主题。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 实体](https://web.archive.org/web/20230502233128id_/https://openai.com/research)读到 1–20/160，研究条目首项 03-17、页末 2022-01-27；[News RSS](https://openai.com/news/rss.xml) 1492 记录按 BJT 筛当窗为 0。 | 已检查 | 同期资料首屏与留存 RSS 不是当天完整历史发布。 |
| SRC-ANTHROPIC | [旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)的相邻研究 [Composition & Superposition](https://www.anthropic.com/research/distributed-representations-composition-superposition)页面标 05-04；当窗精确旧 Research CDX 未命中。 | 受阻 | 需本窗历史目录或具名可定日原件；05-04 线索留给真实日期，不代当窗。 |
| SRC-GOOGLE-AI | [定日 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-02T16%3A00%3A00Z&published-max=2023-05-03T16%3A00%3A00Z&max-results=50)实际 0 条。实读 [DeepMind Research 01:33:05Z 首页](https://web.archive.org/web/20230503013305id_/https://www.deepmind.com/research)，只有重点内容；它链接的实际 Publications 路径与 Google Publications 的页面、已知数据 URL 均无本窗精确捕获。[来源停点](../_sources/daily-20230504/TAIL_SCREEN.md#研究机构同期替代入口)。 | 受阻 | 两机构缺按该日验证的实际论文目录或具名原文。 |
| SRC-META-AI | [旧 FAIR Publications](https://ai.facebook.com/research/publications/)精确当窗 CDX 空；实读另一个官方域的 [首页](https://web.archive.org/web/20230503154614id_/https://research.facebook.com/)、[论文首屏](https://web.archive.org/web/20230503091510id_/https://research.facebook.com/publications/)和 [Blog](https://web.archive.org/web/20230503092030id_/https://research.facebook.com/blog/)，限实际显示范围，下一页与主题入口查询为空。MTrainS 未归作网站收录。 | 受阻 | 缺同期后续页、定日发布或具名原件，不从首屏证明源级当日覆盖。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)精确当窗 CDX 空；[04-11 官方模型公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)说明项目早于此窗。 | 受阻 | 需同期技术发布或目录，后来的开源日期不代。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)精确当窗 CDX 空。 | 受阻 | 需同期研究原件或目录。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)精确当窗 CDX 空。 | 受阻 | 需历史博客/仓官方首发，不能据空 CDX 推早期不存在。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问原入口与镜像。 | 受阻 | 只在用户解除暂停后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确当窗 CDX 空；[ChatGLM #899](https://github.com/zai-org/ChatGLM-6B/pull/899)精确合并和 README 实读，05-03 19:44:17 BJT。 | 受阻 | 这组可达提交是旧部署兼容说明，不代表当日技术目录。 |
| SRC-BYTEDANCE-SEED | [2023 官方年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客 × US/CN 结果 11/0/0/0，均终页；逐条 `ArticleMeta.PublishDate` 无窗内。 | 已检查 | 仅官方当前留存历史年筛。 |
| SRC-BAIDU-ERNIE | [旧 ERNIE 分支](https://github.com/PaddlePaddle/ERNIE/branches/all?query=legacy)可达 512 提交按 BJT committer 为 0；[历史技术博客](https://ernie.baidu.com/blog/zh/)精确当窗 CDX 空。 | 受阻 | 可达分支不是完整历史研究发布。 |
| SRC-XIAOMI-MIMO | [小米原始业绩公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记 Xiaomi MiMo 首个开源推理 LLM 于 2025-04 推出。 | 不适用 | 仅 MiMo 公开项目。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)精确当窗 CDX 空；[公司档案](https://ir.minimax.io/en/corporate-information/company-profile)不支持“不适用”。 | 受阻 | 需要同期模型、训练或推理原件。 |
| SRC-ARXIV | [05-03 榜单](https://web.archive.org/web/20230503045112id_/https://arxiv.org/list/cs/new)实际 286/37/179，四个后续实体交叉核对；同期 DataCite 宽记录 679，五页。[范围、原始定位和精确记录](../_sources/daily-20230504/ADMISSION_HANDOFF.md#公告实体与筛选边界)及[独立准入](../_sources/daily-20230504/ADMISSION_INDEPENDENT.md)均已落实。 | 已检查 | 范围仅约定主题；单项早稿的外部证据界线在 §5，证据独核未代整日验收。 |
| SRC-OPENREVIEW | 实读 ICLR 的 VMG、Automata 3 月公开 PDF，旧核心不再计；[PMLR 的 2305.01481 活动](https://proceedings.mlr.press/v202/deng23f.html)在 7 月。[2305.01547 workshop](https://sites.google.com/view/me-fomo2023)官方日程 05-04，精确 [OpenReview PDF](https://openreview.net/pdf?id=SDwUYcyOCyP) 403，窗前 PDF CDX 无实体。 | 受阻 | 缺 01547 正文的公开日期及可比旧稿；不能由会议日期替 PDF 时间，也不全扫会议。 |

## 3. 候选与判断

首批题摘、拟证据命题和有界排除见[作者准入交接](../_sources/daily-20230504/ADMISSION_HANDOFF.md)及[非作者回执](../_sources/daily-20230504/ADMISSION_INDEPENDENT.md)；下表为目前已录入确版证据的条目，不是最终候选数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anatomy of High-Performance GEMM with Online Fault Tolerance on GPUs](https://arxiv.org/pdf/2305.01024v1) | 2023-05-03 | 在线算术容错的开销依形状而变，能与普通 GEMM 主体融合分摊；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限作者 T4/A100 的普通 SGEMM 性能对照。 |
| [Evaluating statistical language models as pragmatic reasoners](https://arxiv.org/pdf/2305.01020v1) | 2023-05-03 | 在受控比较类中测语言概率及否定组合反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限语言行为评测，不等人类式语用机制。 |
| [IndoorSim-to-OutdoorReal: Learning to Navigate Outdoors without any Outdoor Experience](https://arxiv.org/pdf/2305.01098v1) | 2023-05-03 | 让粗地图条件改善室内模拟路由，分开路径与感知；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限指定普通室内模拟条件，不以该结果批准室外可靠性。 |
| [In-Context Learning Unlocked for Diffusion Models](https://arxiv.org/pdf/2305.01115v1) | 2023-05-03 | 训练时让视觉示例对和文本共同指定变换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练六任务、三类留出与实际演示一并限定。 |
| [Complex Logical Reasoning over Knowledge Graphs using Large Language Models](https://arxiv.org/pdf/2305.01157v1) | 2023-05-03 | 把授权图召回、模型解释和逻辑执行分开并核复杂查询分桶；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限的普通图和查询任务，外推仍看召回成本。 |
| [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/pdf/2305.01210v1) | 2023-05-03 | 对同一批程序增密功能测试并纠正参考解，区分覆盖和 oracle；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#测试意图实际执行与缺陷判决分层取证)。 |
| [On Uni-Modal Feature Learning in Supervised Multi-Modal Learning](https://arxiv.org/pdf/2305.01233v1) | 2023-05-03 | 多路联合训练中单路学到的特征不能由融合准确率担保；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 late fusion、监督假设与线性探针。 |
| [DRPT: Disentangled and Recurrent Prompt Tuning for Compositional Zero-Shot Learning](https://arxiv.org/pdf/2305.01239v1) | 2023-05-03 | 属性提示与对象提示的阶段次序能改变组合评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定两个数据集、分割和训练次序。 |
| [Get Back Here: Robust Imitation by Return-to-Distribution Planning](https://arxiv.org/pdf/2305.01400v1) | 2023-05-03 | 在有限偏移下先恢复演示支持域，比较直接继续模仿的边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通仿真和额外交互，非可靠真机方案。 |
| [Multimodal Neural Databases](https://arxiv.org/pdf/2305.01447v1) | 2023-05-03 | 区分检索遗漏与误纳对 COUNT 的非对称影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者固定的多模态记录与问句，非通用数据库语义正确。 |
| [Great Models Think Alike: Improving Model Reliability via Inter-Model Latent Agreement](https://arxiv.org/pdf/2305.01481v1) | 2023-05-03 | 跨模型用邻域关系一致度补强失效排序而不直接对齐坐标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限分类下的预测正确性代理，还需实际标签和参考模型预算。 |
| [FIREBALL: A Dataset of Dungeons and Dragons Actual-Play with Structured Game State Information](https://arxiv.org/pdf/2305.01528v1) | 2023-05-03 | 游戏真实状态的可见性可改善一项人评而非始终改善全部维度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只采用抽象状态与对话的证据分工，不外推自主动作。 |
| [Pick-a-Pic: An Open Dataset of User Preferences for Text-to-Image Generation](https://arxiv.org/pdf/2305.01569v1) | 2023-05-03 | 同时保存真实请求和成对偏好，并验证评价和选择两个用途；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评量和生成器自选不是质量真值，重排需独立人评与生成费。 |
| [From Words to Code: Harnessing Data for Program Synthesis from Natural Language](https://arxiv.org/pdf/2305.01598v1) | 2023-05-03 | 普通表处理候选按执行输出归并并重排；2 + 2 + 2 = 6 | 标准完成 | 仅报告：授权数据上的有限集合，执行结果不等查询意图。 |
| [Finding Neurons in a Haystack: Case Studies with Sparse Probing](https://arxiv.org/pdf/2305.01610v1) | 2023-05-03 | 扫描稀疏度和模型大小，检验探针稀疏与可解释性是否一致；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)。 |
| [Unlimiformer: Long-Range Transformers with Unlimited Length Input](https://arxiv.org/pdf/2305.01625v1) | 2023-05-03 | 重排 cross-attention 投影，从头／层私有索引转为共享底层表示索引；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 单段](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)，[独立 PRE](../_sources/daily-20230504/PRE_AND_DUPLICATE_INDEPENDENT.md)和[实际独立 POST](../_sources/daily-20230504/UNLIMIFORMER_POST_INDEPENDENT.md)均通过。 |
| [The Benefits of Bad Advice: Autocontrastive Decoding across Model Layers](https://arxiv.org/pdf/2305.01628v1) | 2023-05-03 | 用同模型早层读出作为末层解码的反参照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限开放生成和语言建模，非事实判别。 |
| [Sequence Modeling with Multiresolution Convolutional Memory](https://arxiv.org/pdf/2305.01638v1) | 2023-05-03 | 以多尺度卷积和共享滤波器建大范围因果历史；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限序列任务与长度，不用于任意注意力替代。 |
| [Key-Locked Rank One Editing for Text-to-Image Personalization](https://arxiv.org/pdf/2305.01644v1) | 2023-05-03 | 锁共享对象键并在推理动态控制单对象的低秩更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限对象和组合评价，不证明生产通用编辑或小型底模。 |
| [Distill or Annotate? Cost-Efficient Fine-Tuning of Compact Models](https://arxiv.org/pdf/2305.01645v1) | 2023-05-03 | 同一小模型的边际预算可用于额外标签或教师计算，分任务比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：绑定原数据、成本假设与教师差距。 |
| [Generalizing Dataset Distillation via Deep Generative Prior](https://arxiv.org/pdf/2305.01649v1) | 2023-05-03 | 将同一合成集交给不同学生架构分辨跨架构复用性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者生成器、合成 IPC 与学生预算，非通用数据压缩。 |
| [Can LMs Learn New Entities from Descriptions? Challenges in Propagating Injected Knowledge](https://arxiv.org/pdf/2305.01651v1) | 2023-05-03 | 分开记住定义、传播后果和保留无关背景；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定实体类别及评测不等真实知识传播保证。 |
| [Generating Executable Action Plans with Environmentally-Aware Language Models v2](https://arxiv.org/pdf/2210.04964v2) | 2023-05-03 | 重要修订：添同名对象消歧的受限模拟对照，分别计可执行和任务成功；不重复评分 | 深入完成 | 仅报告：作者挑出的 23 个计划子集。 |
| [3DShape2VecSet: A 3D Shape Representation for Neural Fields and Generative Diffusion Models v3](https://arxiv.org/pdf/2301.11445v3) | 2023-05-03 | 重要修订：增加条件生成的覆盖度及精度对照；不重复评分 | 深入完成 | 仅报告：受测类别和生成评价，不判记忆、泛化或等预算。 |

## 4. 证据与知识整合

### [Anatomy of High-Performance GEMM with Online Fault Tolerance on GPUs](https://arxiv.org/pdf/2305.01024v1)
只读普通可靠性性能对照。v1 §5 将在线容错辅助计算与主 SGEMM 融合，在 T4 同核开关对照中报告方阵约 14.85% 开销，而特定 `M=N,K=1024` 切片约 8.55%。关功能对照、不同 vendor 路径和非融合容错实现不是同一基线；不把作者的 T4/A100 SGEMM 数据推广到其他精度、吞吐或系统级故障保证。

### [Evaluating statistical language models as pragmatic reasoners](https://arxiv.org/pdf/2305.01020v1)
§§2–4/Figs.3–4 把语言模型的阈值分布和人评分开，并在相同上下文用置换 JSD 观测比较类和否定组合。主条件下近似人评与否定组合时分布失配可同时成立；不把匹配行为当作内部人类式推理，也不从有限语义协议推出普遍否定能力。

### [IndoorSim-to-OutdoorReal: Learning to Navigate Outdoors without any Outdoor Experience](https://arxiv.org/pdf/2305.01098v1)
§4/Table 2 的室内模拟、1,200 episodes、三 seed，同设定下 No-Context 与 Context-Map 成功率 78.7%±8.2 和 95.4%±0.2。地图先验是粗路由条件，不是外部真值；路径质量与实际感知控制仍分别验。室外路线展示与模拟不共用统计，未作为现实道路或机械部署结论。

### [In-Context Learning Unlocked for Diffusion Models](https://arxiv.org/pdf/2305.01115v1)
§§3–4：训练时从六种映射取样，以示例图像对、查询图和文字调节同一个条件生成器。§4.2/Fig.5 的留出检验是 scribble、edge、normal 三种相关条件到图像，不是任意未见任务；文字及视觉条件消融与零样本展示也不是同一问题。所有输入表示、条件分支、训练和采样计费；只保留在这组表示下复用一个模型的选择，不授权对新任务的广泛可靠性。

### [Complex Logical Reasoning over Knowledge Graphs using Large Language Models](https://arxiv.org/pdf/2305.01157v1)
§§3–4/Tables 1–2 将普通图事实检索、语言转换与执行分开；FB15k 的部分查询 CQD 仍强，不能说越复杂收益越稳定。旧划分的重叠是作者解释而非本次再测的泄漏。授权图的事实质量、召回和执行预算要各验，不从逻辑执行成功推出事实正确。

### [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/pdf/2305.01210v1)
仅核正常软件功能评估。§4/Table 2 的 164 个相同任务，均值从 9.6 到 774.8 测试；§4.2 Incorrect Ground-truth 的缺陷说明对应 PDF 第 9 页 Table 5，另审出 18 个原始参考解问题（边界、逻辑和性能合计）。比较同一生成结果时，扩大输入集合仍可能揭露原来未见的错误，而原参考实现也不能自动成为真值。前者是覆盖，后者是判决资格；都不证明穷尽正确性，不能将旧、新榜分数混用。Ch66 现有「测试意图、执行、缺陷判决」确已隔离覆盖、真值及独立 owner，无需再添重复原则。

### [On Uni-Modal Feature Learning in Supervised Multi-Modal Learning](https://arxiv.org/pdf/2305.01233v1)
§2/Table 1 用独立线性评估读取 VGG-Sound/UCF101 各路 encoder；§3/Theorem 3.4 的少学单模态特征是特征频率和模型假设下的结论，不是所有监督多模态训练的定理。§4/Table 3 复用单模态训练的编码器后，VGG-Sound 的联合分类器为 51.0、直接平均预测为 46.1，说明「先学单路」并不排斥使用配对联合决策；分阶段训练和额外单路验证仍要承担成本。

### [DRPT: Disentangled and Recurrent Prompt Tuning for Compositional Zero-Shot Learning](https://arxiv.org/pdf/2305.01239v1)
§4.3/Table 4：对象→属性→联合的 UT-Zappos、C-GQA AUC 为 38.5、6.5，逆次序为 35.0、5.8；Table 3 的重加权等因素另算。额外轮次和组合分割是成立条件，两组 AUC 不推出任一属性／对象都更准，也无权主张相同部署成本。

### [Get Back Here: Robust Imitation by Return-to-Distribution Planning](https://arxiv.org/pdf/2305.01400v1)
§§3–4/Fig.3 比较原行为克隆与通过普通仿真规划回到演示分布。近无初态偏移时，两条路线在一项模拟任务近似；特定初态扰动下，恢复演示分布的路线表现更好。另有 500,000 环境步的在线适配实验，不能把其改善归给纯离线方法。近似动力学与额外规划、互动都计费，没有实际道路或真机安全验证。

### [Multimodal Neural Databases](https://arxiv.org/pdf/2305.01447v1)
§4/Table 2 对同一普通 COUNT 任务引入噪声，特别是会被当作有效记录的假阳性，使计数偏高；PerfectIR 是理想检索上界。不能把候选召回提高等同于执行准确率，实体去重、误纳、空集合和额外检查须单独处理；该合成协议不代业务数据库。

### [Great Models Think Alike: Improving Model Reliability via Inter-Model Latent Agreement](https://arxiv.org/pdf/2305.01481v1)
§§3–4/Tables 1–2 先比较同一输入在不同表示模型的邻域是否一致，再与原置信度融合；按六次受测设置分别报域内和分布偏移 AUROC，不能当预测正确率或跨域置信度已校准。所选参考模型可能和目标共同错，额外编码、参考邻域和校准都计费。正式 [ICML 条目](https://proceedings.mlr.press/v202/deng23f.html)不早于实际当窗 arXiv 公告。

### [FIREBALL: A Dataset of Dungeons and Dragons Actual-Play with Structured Game State Information](https://arxiv.org/pdf/2305.01528v1)
§§5–6/Tables 3–4：普通游戏对话有无状态条件时，人评 Sense 从 0.36／0.41 到 0.52／0.55，Interest 不单调。采用的是可见状态与生成质量的分离，不把游戏日志当开放环境真值，也不从通顺率放行实际工具执行。

### [Pick-a-Pic: An Open Dataset of User Preferences for Text-to-Image Generation](https://arxiv.org/pdf/2305.01569v1)
§§3–5/Table 1：同一偏好测试集允许平手并有指定计分，PickScore 70.2、HPS 66.7，比较的是对给定人口偏好的预测。偏好原始收集、模型排序和生成时多次采样选择是三笔费用；用同一个评分器选又测不足以验生成质量。当前采用实际 arXiv v1 的评分与比较，不把已有收集 app 当此日新发布。

### [From Words to Code: Harnessing Data for Program Synthesis from Natural Language](https://arxiv.org/pdf/2305.01598v1)
§§4–6/Table 3 的同任务语义过滤对照，普通 Spider Top-1 执行匹配 76.0（相对基线 +2.8 点），KaggleDBQA 63.2（+0.5 点）。相同表上的输出可能碰巧一致，不能批准对新表的语义等价；多个候选运行、执行环境、过滤与回读皆付费。只采用授权普通表的排序信号，不扩到恶意程序或数据访问。

### [Finding Neurons in a Haystack: Case Studies with Sparse Probing](https://arxiv.org/pdf/2305.01610v1)
§§3–5/Figs.3–4 变探针稀疏度，对不同层模型的普通语言特征有不同的稀疏与性能曲线；某些单 neuron 可读出特征，不能归纳为内部只使用该 neuron。相关特征、数据频率及候选选择改变计数；保留干预与真实消费的区别，Ch5 已有明确机制证据层级。

### [Unlimiformer: Long-Range Transformers with Unlimited Length Input](https://arxiv.org/pdf/2305.01625v1)
§§2.2–2.3/Eq.2：固定 encoder 状态，将线性 key 投影挪到 query 侧，并用每层／头自己的组合投影，查询同一 encoder 状态库；只为选中项投影 value。重排相同内积不等 ANN Top-k 完全召回、也不等全量 softmax。§§5–6/Tables 3、5–6 有摘要任务收益，且 WikiSum 的 TF-IDF 重排后 1,024 token 对照可以更好；完整输入编码、索引构建、增量检索与状态驻留不可省。非 decoder-only 的因果 KV，也非无限低成本。窄段写在 `MODEL-LONG-CONTEXT` Ch22 的 hash selector 和层次索引之间，[实际独立 POST 通过](../_sources/daily-20230504/UNLIMIFORMER_POST_INDEPENDENT.md)。

### [The Benefits of Bad Advice: Autocontrastive Decoding across Model Layers](https://arxiv.org/pdf/2305.01628v1)
§§3–5/Table 1 对比同一 GPT-2 的末层分布和以早层为负参照的解码读出；开放生成的 n-gram 多样性、主题一致性与下游困惑度不是同一指标。Table 3 在作者的 WikiText-103 设置中 GPT2-Medium 加对比的多样性 0.22→0.75、一致性 0.63→0.63；基线规模对照另算。新增层输出投影及重打分有成本；早层不是事实错误标签，不能按此校准事实性或真值。

### [Sequence Modeling with Multiresolution Convolutional Memory](https://arxiv.org/pdf/2305.01638v1)
§§2–4/Tables 1–2 把因果卷积的感受野拆成多尺度、跨尺度复用滤波器，控制逐尺度独立权重的成本。sCIFAR 与 ListOps 反映不同输入规律，后者的结果不能证明任意可寻址历史被保留；部分表格基线取自先前论文，不是匹配的计算或硬件速度试验。

### [Key-Locked Rank One Editing for Text-to-Image Personalization](https://arxiv.org/pdf/2305.01644v1)
§§3–5/Figs.6、9 把概念的 cross-attention key 锁到上位对象类别，再用受控 rank-one 分支改变生成；Fig.9 对锁与训练 key 做消融。作者每概念约 100 KB 是附加参数量，文本／视觉保真随推理阈值变化；不轻抹底模、训练与多概念组合的资源。原 [NVIDIA 研究条目](https://research.nvidia.com/index.php/publication/2023-08_key-locked-rank-one-editing-text-image-personalization)为 SIGGRAPH 正式节点，不把正式发表时间倒填到 v1。

### [Distill or Annotate? Cost-Efficient Fine-Tuning of Compact Models](https://arxiv.org/pdf/2305.01645v1)
§4/Tables 1–4 与 Fig.5 在各任务起始标注下，把额外标签价格与蒸馏的实际 GPU 小时作预算，分别比较固定学生或教师变化；标签成本来自文献/估算并非同一家统一报价。固定预算时教师质量和无标签池规模可改变该买标签还是做蒸馏；不签统一价格拐点、同环境成本或部署质量。

### [Generalizing Dataset Distillation via Deep Generative Prior](https://arxiv.org/pdf/2305.01649v1)
§§3–4/Tables 1–2 以深生成先验优化合成数据，同一组小 IPC 样本再交给没用于产生该组的学生架构。不同学生的改变量不相同，分类器训练和预训练生成器仍计成本。真实数据覆盖、相同算力或替代原数据的安全资格没有由该评价获得。

### [Can LMs Learn New Entities from Descriptions? Challenges in Propagating Injected Knowledge](https://arxiv.org/pdf/2305.01651v1)
§§3–5/Table 3 与 Fig.4：合成 Entity Inferences 的微调和 ROME 有益，MEND 不同；在更难的 ECBD 上，给定义做输入增强表明信息相关，但受测参数更新未降低困惑度。词面重叠切片和 specificity 另报；背诵或释义输入输出不是逻辑后果的传播。只保留有限评测分工，不保证线上更新正确或普遍迁移。

### [Generating Executable Action Plans with Environmentally-Aware Language Models v2](https://arxiv.org/pdf/2210.04964v2)
[v1](https://arxiv.org/pdf/2210.04964v1)已有普通 VirtualHome 的场景、对象评分和空计划反例；v2 p.6 Table III 新增定点对照。无消歧时会重复绑定的 23 个计划中，可执行率 42.578%→58.570%，任务正确率 59.718%→61.462%。子集是按先验失败选择，不能套用总体分母；分开环境模拟可执行与任务判定，不采用实际操作步骤。

### [3DShape2VecSet: A 3D Shape Representation for Neural Fields and Generative Diffusion Models v3](https://arxiv.org/pdf/2301.11445v3)
[v2](https://arxiv.org/pdf/2301.11445v2#page=13)已有 latent set、条件生成及表面／渲染，且 §8.7 已用 Chamfer 距离做最近邻新颖度分析。仅取 v3 Table 9 新增的 precision／recall、MMD／COV 度量及增补方法对照，不重新采用旧近邻方法。Chair 的 0.86/0.86 对 NeuralWavelet 0.89/0.57 表明单看 precision 会得到不同排序；仅限受测两类、度量和配置，不保证泛化、不记忆或资源相同。

## 5. 缺口与下一步

本窗无可执行待办。下列为本窗终态保留项，不用于正面证据、不进入 Books、不支持无遗漏断言或性能保证。

- [2305.01547](https://arxiv.org/pdf/2305.01547v1) 当窗公开仓回放已读，不能决定 workshop 同核心正文的首次公开。缺必要的 OpenReview 公开时间和可比正文；只有取得带公开时间戳的同版 PDF 或等价同期作者原件，才按[恢复条件](../_sources/daily-20230504/TAIL_SCREEN.md#暂不新增入选)定点重开。
- 机构历史档仅在具有 BJT 05-03 日期的 §2 具名入口、可访问历史后续页或第一方原件恢复时重开相关切片。混元继续按用户授权暂停，仅在明确解除后重开。

## 6. 复核

复核者：主协调（非报告及实际书稿作者）

结论：通过

[整日独立回执](../_sources/daily-20230504/FINAL_INDEPENDENT.md)核了原始窗口、24 个家族及重要修订、Books 与隔离边界。作者已同步回执要求的两个修正：EvalPlus §4.2/Table 5 定位及 3DShape2VecSet v2 已有 Chamfer 新颖度分析。MTrainS 旧稿由[独立前窗复核](../_sources/daily-20230504/PRE_AND_DUPLICATE_INDEPENDENT.md)确认；Ch22 [实际写后](../_sources/daily-20230504/UNLIMIFORMER_POST_INDEPENDENT.md)通过。V3 结构与一致性校验通过，不代语义验收。
