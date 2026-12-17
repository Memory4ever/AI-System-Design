# Daily Research — 2023-09-27

**规范：** V3
**窗口：** 2023-09-26 ～ 2023-09-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T14:47:12+08:00

## 1. 结论

本日 31 个家族的确版证据及 Books 处置已通过独立复核。Qwen-14B 的可选缓存扩展回退不等 FlashAttention 的 unpadding 合同；AdamW 分母与参数更新诊断已整合进 Ch28，独立写后通过。同期原榜及机构档案缺口按 §5 隔离，不以登记或当前目录宣称覆盖全部公开和修订事件。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)对读 09-25 系统卡/产品双条目及同日原文；9 月 26 日 RSS 无命中 | 已检查 | 限实际 RSS 和具名作者文档；不借前日系统卡当新事件 |
| SRC-ANTHROPIC | [Newsroom](https://www.anthropic.com/news?subjects=alignment)夹于 09-25 Amazon、09-28 Bedrock 正式可用报道；核作者新闻近邻 | 已检查 | 已恢复作者近邻，不把合作方传播或现代筛选器当新研究 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2023/09/)的 09-26 公告为范围外科学应用；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)在 09-23 和 10-02 两条之间没有 09-26 行 | 受阻 | 两个入口的目标区段已读；[Google Publications](https://research.google/pubs/)以年份排序，不以当前索引推断 2023-09-26 上线；同期目录另待恢复 |
| SRC-META-AI | 出版路径带日期快照三条：Code Llama 原发布为 08-24，长上下文与 Emu 机构页为 09-27；[MoDem-V2 机构页](https://ai.meta.com/research/publications/modem-v2-visuo-motor-world-models-for-real-world-robot-manipulation/)是 2024 正式收录，v1 已按本窗 arXiv 收录一次 | 受阻 | 核原件与可见快照身份，缺当窗完整同期发布目录；近邻和后续发表不充当当日公告 |
| SRC-QWEN | Qwen main 当前页显示 35、窗内 3；VL master 显示 8、窗内 1，逐补丁排除只改文档资产；三套 14B Hub 仓各 2 次执行代码修订、VL-Chat 50 条中当窗无变化 | 已检查 | 限两主线和四模型仓；按固定代码判断，未编译运行 |
| SRC-DEEPSEEK | [机构入口](https://www.deepseek.com/en/)与 [Coder 6.7B 作者入口](https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-base)；机构根路径 09-25～27 exact CDX 无 200 记录 | 受阻 | 缺本窗作者原件或同期目录，不用后发 Coder 或精确路径空结果推断零 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)和项目站 master 当窗结构化结果：有效 ref、提交组空 | 受阻 | 项目分支不能替代当窗公开站点；需同期技术原件 |
| SRC-TENCENT-HUNYUAN | 按既有授权暂停，不访问 | 受阻 | 用户授权才重开，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与 ChatGLM2 main 当窗结构化结果：有效 ref、提交组空 | 受阻 | 项目切片已核；机构 Research 尚需同期原件 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) EN 2023 论文返回 11/11、无下一页，无 09-26 标日；EN 技术博客接口空 | 受阻 | 需同期技术博客可读索引或具名原件；不只凭现代目录判定零发表 |
| SRC-BAIDU-ERNIE | [千帆历史更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2023 年 09-26 记创建任务运行新增 maxSeqLen、新知识库和天气插件接口、错误码列表；ERNIE release/v1.5 当窗有效 ref、提交组空 | 受阻 | 已对读后发接口，不回填 2023 年字段约束或 packing；重开需同期 API 合约或 SDK 固定版 |
| SRC-XIAOMI-MIMO | [MiMo 官方系列](https://github.com/XiaomiMiMo/MiMo#updates)早期发布在 2025 | 不适用 | 限已注册 MiMo 系列 |
| SRC-MINIMAX | [作者博客入口](https://www.minimax.io/blog)目前条目不能回到本窗，09-25～27 exact CDX 无 200 记录 | 受阻 | 需当窗作者原件或能定日的历史官方目录，不以空档案推断无发布 |
| SRC-ARXIV | [同期公告、归属和查询](../_sources/daily-20230927/DISCOVERY.md#arxiv)：52 条模型主题命中和 31 条工程/评估主题命中一页读止，有重叠；另据同日两页登记和 stat.ML 交集按主题查漏 | 受阻 | 已处理当前具名日期、准入及修订线索；缺 09-26 原始 New/Cross/Replacement 和编号，换公开原榜或同期公告邮件才恢复该部分 |
| 补检：[Hugging Face](https://huggingface.co/) | Llemma 34B 和 PLaMo-13B 的模型历史、最早公开讨论及作者原稿 | 已检查 | 只查两条具名的日期传闻，不据 Hub 当前可见性回溯首发 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Small-scale proxies v1](https://arxiv.org/html/2309.14322v1) | 2023-09-26 | 用尺度与学习率的联合压力试验区分两类 logit 漂移和更新过弱；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 逐层观测](../../../../books/part-04-training-system/28-pretraining.md#哪些情况下值得引入-m_ls)加入 AdamW 分母与实测参数更新诊断，独立 POST 通过 |
| [Embers of Autoregression v1](https://arxiv.org/html/2309.13638v1) | 2023-09-26 | 确定性任务也受目标输出分布影响，需把输入、输出及任务熟悉程度分开；2 + 1 + 3 = 6 | 标准完成 | 仅报告：特定模型和探针的受限解释，不把序列概率当训练频率真值 |
| [DeepSpeed-VisualChat v1](https://arxiv.org/pdf/2309.14327v1) | 2023-09-26 | 交错图文的可见性与模态内归一分责，不增独立 cross-attention 模块；2 + 2 + 2 = 6 | 标准完成 | 仅报告：v1 无统一指标，保留局部实验和数据反侧 |
| [EvalLM v1](https://arxiv.org/html/2309.13633v1) | 2023-09-26 | 允许开发者修订标准并以同题输出作探索反馈，与冻结独立验收分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 评估对象身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment) |
| [Top-K Sparse Softmax Gating v1](https://arxiv.org/html/2309.13850v1) | 2023-09-26 | 在受限 MoE 中，密度估计可靠不等能识别专家参数，过拟合专家数改变入选条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是神经 MoE 的负载或 expert-routing 配方 |
| [Computational Benefit of Multimodal Learning v1](https://arxiv.org/html/2309.13782v1) | 2023-09-26 | 构造冗余模态不增样本信息却降低学习计算难度的存在性反例；2 + 1 + 3 = 6 | 标准完成 | 仅报告：proper PAC 学习下的分离，不授真实训练加速 |
| [Mutex v1](https://arxiv.org/html/2309.14320v1) | 2023-09-26 | 同一操作策略可从多种任务描述学习，相对单模态部署分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测任务和有限真机人口，不推出未知任务或安全迁移 |
| [Lasformer v1](https://arxiv.org/html/2309.14174v1) | 2023-09-26 | 轻量注意力提出支集后跨层共享，训练中的稠密教师和实际推理费用仍要分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION`，[Ch14 选择器与读取](../../../../books/part-02-model/14-self-attention.md#路由权重不等于独立的知识贡献) |
| [Probabilistic Weight Fixing v1](https://arxiv.org/html/2309.13575v1) | 2023-09-26 | 以学习到的参数尺度区分可优先聚类固定的权重，再重训剩余权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定视觉模型训练与权重表示，不批准通用量化速度 |
| [ALLURE v1](https://arxiv.org/pdf/2309.13701v1) | 2023-09-26 | 使独立标签与评委分歧成为定向上下文修正样本，并观测不相干示例反效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：内部评委修正的局部评估，不当最终独立质量闸 |
| [CLIP-DIY v1](https://arxiv.org/html/2309.14289v1) | 2023-09-26 | 用不重训的多尺度局部读取和独立前景定位分别提供词语匹配与边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限分割设定，不能由冻结直接推出零成本 |
| [Qwen-14B 执行代码修订](https://huggingface.co/Qwen/Qwen-14B-Chat/commits/main) | 2023-09-26 | 重要修订，不重复评分：缺少可选缓存 CUDA 扩展时走替代读路；另改 FlashAttention 的 query unpadding 条件，不是同一路径 | 深入完成 | 仅报告：固定版本加载与位置元数据的约束，Ch42/45 以回退和运行时身份解释；不写实现兼容矩阵或通用 recipe |
| [BAMBOO v1](https://arxiv.org/html/2309.13345v1) | 2023-09-26 | 对长文本做任务内长度分层并测跨段证据、排序与会话，保留平均性能的反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限长度段与自动评价的对应结果；分组非同题等长干预，不改变 Ch22 的有效长度合同 |
| [State-space Models with Layer-wise Nonlinearity v1](https://arxiv.org/html/2309.13414v1) | 2023-09-26 | 分离有限序列通用近似与冲激响应长期衰减，注明单位根反例；2 + 1 + 3 = 6 | 深入完成 | 仅报告：Ch22 已区分表示容量、状态读写与实际留存；不采用原文的宽松稳定表述 |
| [Fantastic Generalization Measures v1](https://arxiv.org/html/2309.13658v1) | 2023-09-26 | 在过参数化分类中构造仅观察训练集与学习假设时的人口误差估计下界；2 + 1 + 3 = 6 | 标准完成 | 仅报告：数学上的许可信号和估计约束，不是实用代理总失败或留出样本无效 |
| [GreenTrainer v1](https://arxiv.org/html/2309.13192v1) | 2023-09-26 | 在选择更新张量时同时计入为上游可训练路径必须传播的 activation 梯度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：按计算预算和 ROUGE 分项结算，Ch30 已区分参数与输入梯度，不重写 LoRA-FA |
| [Physics of Language Models Part 3.1 v1](https://arxiv.org/html/2309.14316v1) | 2023-09-26 | 同一组事实可被续写背诵，却未必能在实体留出的问答中取出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch07 已给出受控事实提取的配比边界；此例的重复量与表述变化未独立配平，不写成普适造数策略 |
| [MoDem-V2 v1](https://arxiv.org/html/2309.14236v1) | 2023-09-26 | 让示范策略参与在线探索的过渡，并分别衡量试错成本与任务成功；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已区分示范、真实闭环和安全层；受测接触任务不提供普遍安全合同 |
| [Q-Bench v1](https://arxiv.org/html/2309.14181v1) | 2023-09-26 | 区分看出图像瑕疵、准确描述及与人评一致的评分，发现各读出排序不一致；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 构念、参照与信息通道](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)；不把二词归一化升格为通用评价规则 |
| [Connecting Speech Encoder and LLM for ASR v1](https://arxiv.org/html/2309.13963v1) | 2023-09-26 | 用分段连接器跨越声学编码器窗口，并把输入可接收与整段转写正确分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已区分表示和实际消费者；无流式提交协议或端到端延迟足以新增部署合同 |
| [GraphAdapter v1](https://arxiv.org/html/2309.13625v1) | 2023-09-26 | 用类间结构调节冻结视觉语言模型的类原型，实证比较单侧和双侧适配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 已覆盖冻结表示与任务读出的差别；小样本分类不证明图约束可迁移给开放生成 |
| [Beyond Grids v1](https://arxiv.org/pdf/2309.13353v1) | 2023-09-26 | 将图像采样的覆盖、位置和尺度分开测，检验固定格外输入的退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的表示合同已经要求保留位置和覆盖；不以分类测试选定通用采样器 |
| [Masked Image Residual Learning v1](https://arxiv.org/html/2309.14136v1) | 2023-09-26 | 让深层重建浅层未解释的像素成分，而非各层做同一个重建任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的重建目标有现成位置，特定 ViT 对照未证明通用深度扩展或固定训练节省 |
| [Quantized Efficient Networks Calibration v1](https://arxiv.org/html/2309.13866v1) | 2023-09-26 | 量化后的分类正确率与置信度须重验，单一温度不能修回所有低位偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限图像分类反例，不给 LLM 或真实应用的低比特校准保证 |
| [Causal-DFQ v1](https://arxiv.org/html/2309.13682v1) | 2023-09-26 | 无原始数据时按合成内容/风格分工约束 teacher/student 差异，权重过强会反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅限有受测统计和视觉模型条件的替代训练路径，不改 Ch49 量化消费者合同 |
| [GHN-QAT v1](https://arxiv.org/html/2309.13773v1) | 2023-09-26 | 为未见网络预测权重时让参数生产者消费目标精度训练约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部 CNN 搜索信号，不授低位普适或导出执行性能 |
| [Table-based Reasoning Distillation v1](https://arxiv.org/html/2309.13182v1) | 2023-09-26 | 比较有教师中间信息的表到文本读出与传统微调，区分文面相似和表内支持；2 + 1 + 2 = 5 | 标准完成 | 仅报告：教师推理的输入角色和自动判分资格不够证明无教师推理的学生交付 |
| [LogiCoT v1](https://arxiv.org/html/2309.13339v1) | 2023-09-26 | 比较单侧生成反对理由与双侧解释仲裁，量出纠正和破坏的同现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限自我修订，不是形式证明或外部验证器 |
| [MDP 防御评估 v1](https://arxiv.org/html/2309.13256v1#S5) | 2023-09-26 | 在少样本分类中按干净/应拦截人口分别检验误拒与漏放，原文字概括有表内反例；2 + 1 + 2 = 5 | 深入完成 | 仅报告：防御评价的操作点与分母反例，不采攻防操作或通用保证 |
| [From Text to Source v1](https://arxiv.org/html/2309.13322v1#S5) | 2023-09-26 | 把自动生成内容检测、具体模型归属与家族归属分成不同标签空间并给出弱归属证据；2 + 1 + 2 = 5 | 深入完成 | 仅报告：§4/§5 的标签总数口径不一致，不把分类输出用于责任认定或处置 |
| [BenLLMEval v1](https://arxiv.org/pdf/2309.13173v1) | 2023-09-26 | 孟加拉语任务的严格输出、语义近似与域内基线会改变结论，观察到越标签集和输出换语言；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限语言和提示/基线身份，不改变 Ch66 的分项验收合同 |

## 4. 证据与知识整合

### [Small-scale proxies v1](https://arxiv.org/html/2309.14322v1)

§3.1 图 2–4：小 decoder 在较高学习率下出现早期 attention logit 增长，Q/K normalization 对这一现象有对应对照；没有 weight decay 的晚期输出 logits 过负是另一现象，作者用 log-normalizer 的平方 penalty 缓解。不要把两种归一化替代，也不由压力试验证常态收敛。[§3.4 图 11–13](https://arxiv.org/html/2309.14322v1#S3.SS4)：AdamW 比较的是分母的 `sqrt(u)` 与 `epsilon`，文中 `u` 为二阶矩 EMA，不直接与 `u` 比。图 11–12 的末 500 步汇总只把 grad RMS 当代理；图 13 另画训练过程中的 grad/update RMS。在作者 4.8B、LR 0.3 的局部试验中，减小 epsilon 分支改善 loss，增大 epsilon 分支发散停止；都不是默认值或阈值建议。Ch07 末参考文献已有此条，未承载这个具体判断。

经独立 PRE 后，已在 [Ch28 逐层观测](../../../../books/part-04-training-system/28-pretraining.md#哪些情况下值得引入-m_ls)代码块之后、「动态逐层控制带来的新状态」之前整合一段，标记 `SF-2023-ARXIV-2309-14322`。新增的是按坐标检查 epsilon 的分母占比、对照实际更新并单独记录 weight decay，以及从同一 checkpoint 与 optimizer state 出发仅改 epsilon 的配对验证。初始条件匹配不保证后续训练轨迹不变；更新乏力也不单凭 grad RMS 归因。此段不涉及 §3.1 的 logits 修复。非作者独立 POST 通过，见 §6。

### [Embers of Autoregression v1](https://arxiv.org/html/2309.13638v1)

§3.5、§6.1 和 §7.3 将任务流行度、输入句子概率和目标输出概率分开；在作者的确定性符号变换一组中 GPT-4 对高概率目标正确率约 0.51、低概率目标约 0.13。原稿另有输入效应较弱、GPT-3.5 一组未显著的结果；§6.4 指出输入输出共享字符串时存在共线性，未能用该组直接分离两者。统计目标是受测行为，不是内部因果、预训练频次测量或一般推理能力上界。建议评测做语义任务不变且输出频率分层的控制，不在书中强制一种测试形式。

### [DeepSpeed-VisualChat v1](https://arxiv.org/pdf/2309.14327v1)

确版 PDF §4.1 图 4：视觉 token 不反向读取文本；文本 token 按因果前缀分别给历史文字、视觉 token 归一化读权。改变的是归一化竞争域，不是加一份 cross-attention 参数或让先前文本看未来图像。§4.2 的 LLaMA-2-7B + Qwen-VL 视觉 encoder 对照为 5 epochs、batch 128、FP16，主要是单图选取示例；§5 数据混合尝试中插图后有引用错乱，作者明确 §6 无系统基准且 70B 结果不理想。原稿支持结构差别，不批量测评效果、长对话引用正确率或规模收益；10 月产品博客不倒填。

### [EvalLM v1](https://arxiv.org/html/2309.13633v1)

§5/§7 将面向用户需求的评价标准与生成 prompt 分开，保留按标准配对及解释，并允许先改标准再看输出。12 位有经验参与者、两任务、交叉设计每任务 35 分钟，助理/人工条件平均看 20.42/10.08 个不同输出，却是 5.00/8.42 个测试 prompt，目标匹配主观分差未显著。人工条件的部分标准也被计为已评样本；次数不等覆盖同质、评委正确或最终生产验收。Ch66 已明确不能把更换 rubric/harness 后的分数视为同一评估对象，保留此受限工作流证据。

### [Top-K Sparse Softmax Gating v1](https://arxiv.org/html/2309.13850v1)

§1–3 假设数据来自可实现的 Gaussian MoE、紧参数空间、有限输入域与不同专家；先按线性得分选 K，再带对应偏置归一化。真实专家数已知时，Hellinger 密度和所选参数度量可达到近参数阶；估过多时，一个真专家可能对应多个拟合成分，所需选择量涉及一组参数 Voronoi cells 的总大小，密度可仍近参数阶而参数慢。没有把公式里的范围写为生产 top-k 选型：不适用于负载均衡、神经优化轨迹或上线吞吐。

### [Computational Benefit of Multimodal Learning v1](https://arxiv.org/html/2309.13782v1)

§2.2、§3 Theorem 4 按半空间交的 proper PAC 构造双射相关的两种观测：它们携带同样信息，单用任一侧仍为该构造下的难问题，联合观测提供可计算的两侧表示使联合学习多项式可解。硬度前提依归约与 NP/RP 假设，不是任意训练数据、人群或任意假设类的开销结论，也不同于上一窗另一论文的样本复杂度差额。仅作统计信息与计算表示可分的理论反例。

### [Mutex v1](https://arxiv.org/html/2309.14320v1)

§3 先随机遮罩并跨模态预测，联合行为学习；再用不接受该损失梯度的视频表征作训练锚，推理可只给单项任务规范。式 (1) 印式重复 speech goal，正文与图称含 image goal；只采视频锚的设计，不据印式重建每一项损失。Table 2 真机 Text Goal 52→64、Speech Goal 32→50，以作者模态专用模型为基线；Table 1 有不加第二阶段时某些语音条件反而更好，不能把统一策略收益全归视频锚。任务/示范与特定机器人、真实环境另计费；部署模态缺失的任务成功不证明任意动作安全。

### [Lasformer v1](https://arxiv.org/html/2309.14174v1)

§3 的低维 dot-product selector 先算分数、选 top-k，高维读取只消费选中的支集；训练用完整注意力做 KL 目标、仍付稠密成本。编组时可共享选址，不是共享 K/V 或注意力输出；轻量打分仍有二次项。§4 表 2 PDC 一致性综合 44.1→44.0，时态 56.3→54.4、代词 40.2→41.9；“5%”非所有层固定比例，原文另以计算占比估算注意力，不移给总推理。Ch14 已明确低维 indexer 和实际读取、看漏与执行费用分账；这是文档翻译上的历史对照，不需新段。

### [Probabilistic Weight Fixing v1](https://arxiv.org/html/2309.13575v1)

§3 式 (4)–(8)：从 pretrained 权重开始，为权重学均值和尺度，用距候选离散中心的尺度化距离决定本阶段固定哪些位置，继续重训未固定位置；中心由若干 2 的幂之和构成，不等硬件固定 bit-width。§4–5 ImageNet、4 张 RTX8000、batch 128、9 轮各 3 epochs；Table 1 DeiT-Small 单次 78.1、20 次权重采样后分别评测所得平均 top-1 为 78.5（原表称 Ensemble，不是集成预测），原模型 79.9；ResNet-50 单次 77.5 对 76.1，不能概括全架构均有收益。表中 Params 是独特取值数、entropy 是权重空间熵，不是部署文件量或真实端到端 kernel。

### [ALLURE v1](https://arxiv.org/pdf/2309.13701v1)

§3/§4 让 GPT-4 judge 对照可判标签，按错误类型把已核反例作为 ICL，并以误报/漏报切片判断；第二个实验对照摘要标注。相关错误示例支持局部纠偏，但不相关的例子和增加例数并不对各类误差稳定改善，不能据同一批纠错样本回归就放行模型评委。自动匹配只适用于原任务可判子集；更新规则、提示资产和标注费用应与独立 holdout 分开，不能外推到现实高风险评审。

### [CLIP-DIY v1](https://arxiv.org/html/2309.14289v1)

§3 式 (1)–(2)先用冻结 CLIP 各尺度局部 [CLS] 特征和文本匹配，拼回空间相似图，再另取自监督前景评分修边界。§4 表 1 以包含背景类的 mIoU，ViT-B/32 的 VOC 59.9 对 TCL+PAMR 55.0，同表 COCO 31.0 低于 31.6，部分基线 backbone 不同。归因不能只给 CLIP patch 数或宣称无成本，保留多尺度前向和前景代理的失败边界，不为特定分割指标重写通用表示机制。

### [Qwen-14B 执行代码修订](https://huggingface.co/Qwen/Qwen-14B-Chat/commits/main)

三仓的 `modeling_qwen.py` 按前版、首改、末改逐代相同 SHA-256。先在 [14B-Chat `ce2da0f`](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/ce2da0f67e98e106c646f97ce0ffba28e7eb19ff/modeling_qwen.py) 对前版固定原始文件：可选扩展 `ImportError` 置空，两处量化 K、V 路径均同时检查配置和扩展存在，否则反量化后计算，并非因此关闭量化或启用 FlashAttention。随后 [`a5c7dd6`](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/a5c7dd6d8c5175bd573f6a0bb516ab3d56b2a79e/modeling_qwen.py) 改的是另一条 FlashAttention 有 mask 的路径：K/V 解填充后，分支由前置序列长比较改为 training 或当时张量首维相等，并在复用 K 的索引和累计偏移时同步 `seqlen_q`。这不是所有不对称 mask 或 decode 形状正确的保证；没运行扩展、模型或设备，也不报收益。早一窗已披露的缓存针对此后具体回退和 unpadding 修订核，不重报权重首发。

### [BAMBOO v1](https://arxiv.org/html/2309.13345v1)

§3/Tables 2–3 在任务内按完整输入切成 ≤4K 与 4K–16K 两组，不是每题只改长度的配对实验。GPT-3.5-turbo-16k 的 MeetingPred 在 4K/16K 是 73/57，ShowsPred 却为 53/55；Concordance Index 与 accuracy、P/R/F1 也不能直接混均值。作者限新文本、改部分答案减少已见内容影响，未知训练语料仍可能重叠。先验任务、证据位置与真正有效窗，不能以配置或综合榜单替代实际可读性。

### [State-space Models with Layer-wise Nonlinearity v1](https://arxiv.org/html/2309.13414v1)

Prop. 3.6 的构造依赖紧集连续性与给定长度，宽度可以随长度增长；Prop. 3.9 的 Volterra 分支还付阶数与低秩核近似代价，不证任意序列固定小状态。Thm. 3.13 的论证借 Prop. 3.11 的连续核 `C exp(Wt) U` 与可积性，不能用含边界的模长条件直接保证衰减。式 (4) 对单维 `W=0, U=C=1, D=0` 得连续常数核；离散式 (2) 的独立例子是 `W=U=C=1, D=0` 得 `CW^kU=1`。只保严格稳定及适用 Lipschitz 假设下的判断；Fig.5–6 的随机有限模型不证明所有训练后或输入选择型 SSM 的行为。理论存在性不是可学性或服务预算。

### [Fantastic Generalization Measures v1](https://arxiv.org/html/2309.13658v1)

§2–4 的 Theorem 1 限 VC 维 `d`、样本量不超 `d/2`、由类可实现的分布以及估计器只见训练集和已学假设、要求跨算法/人口统一估计的设定；约 `1/8` 是这种均匀保证的误差下界，不是某模型真实误差。论文自己举固定输出假设的算法说明带算法约束可以不同；另外的信息、分布假设和独立留出评价不由这条定理排除。采用的是代理证据权限的边界。

### [GreenTrainer v1](https://arxiv.org/html/2309.13192v1)

§3 分列更新权重梯度和中间 activation 梯度，前向仍全跑；按计算预算选择张量仍要把更前层依赖的反传计入。Table 5 的 OPT-2.7B/DialogSum，`GT-0.6` 为 156.6 PFLOPs/3.3h、ROUGE-1 24.0；LoRA 是 174.7/3.6h、23.8；`GT-0.4` 虽为 103.4/2.2h，却只 17.9。重要度估计及刷新不是免费的，紧预算在 SciTLDR 也有明显失败。不能用论文整体收益替指定任务质量，亦不能把省反传张量与只省参数状态合并记账。

### [Physics of Language Models Part 3.1 v1](https://arxiv.org/html/2309.14316v1)

§4.1–4.3/Figs. 2–4 把有预训练传记的实体分成有 QA 微调样本和无 QA 微调样本两组，在后者测从姓名问答读取属性而不是复述传记前缀。Fig. 3 的 bioS 实验中，固定格式到每人五份多写法多顺序文本，QA 准确率 9.7%→96.6%；只打散单份传记反而退步，五份同时增加暴露次数与表达变化。§5 的位置 probe 只说明受限读出器能从指定位置取信息，不能认证内部唯一存储位置、真实语料的因果机制或事实真实性。书稿不采固定增强倍数或必须提前加入 QA 的普适结论，不把内部审阅日或 2024 v3 增补当本窗首发证据。

### [MoDem-V2 v1](https://arxiv.org/html/2309.14236v1)

§III–IV/VI 用示范启动真实任务，再逐步将动作决策交给模型驱动的策略，单独计训练中的安全限制事件与成功率；外部约束和停止机制不是 learned policy 自证安全。Fig. 5 的分量消融在模拟 bin picking 存在单项改动增加违规的反例。Fig. 6 是从十条示范初始化的 BC 对作者最佳在线策略、四个受控真机任务，约两小时或更少指在线数据，不含示范、恢复与全部风险成本；原 MoDem 未完成匹配真机对照。保留独立控制与接管，不给开放场景外推安全或无人工成本。

### [Q-Bench v1](https://arxiv.org/html/2309.14181v1)

§2.2–2.4 与 §§3.2–3.4 区分瑕疵辨识、描述的完整性/精确性/相关性，以及质量与人评一致性；描述用文字评委，评分从 `good`、`poor` 两个 logits 相对归一取得，不是全词表概率或校准置信度。v1 测 9 个模型的 10 个变体；Table 5 的 mPLUG-Owl 对 CLIP 在 AGIQA-3K 的 SRCC 为 0.687/0.436，换 CGIQA-6K 则 0.148/0.285，不连接成一个免校准质量分。要部署须锁定读出的词、图像域和独立人评，总体视觉问答分不能替代目标切片；端到端成本未测。

### [Connecting Speech Encoder and LLM for ASR v1](https://arxiv.org/html/2309.13963v1)

§4/§5.2/§6.6：固定 Whisper large-v2 与 Vicuna-13B，分段编码后用带段位置信息的 Q-Former 读每段，再把顺序保留到语言读出；区分单段 30 秒可见范围和连接后可输入的总长度。Table 6 的拼接 LibriSpeech test-other，120 秒档的 QF/Seg-QF WER 为 32.24%/22.25%，而原分段为 5.40%/5.37%；比较有分段微调，最佳 `Seg-QF*` 另用不同初始化，不混作同配额消融。Fig. 3 成功解码子集的收益不能覆盖长输入重复输出或大段删除，故按全人口报告，不从可接收长度推出流式延迟或连续正确性。

### [GraphAdapter v1](https://arxiv.org/html/2309.13625v1)

§3.2/§4.3 Tables 2–3：以冻结 CLIP 的文本类原型和少量图像支持的类原型建立两侧关系，再调节分类读出；图边是表示相似度，不是外部知识事实。11 个分类数据集上文本侧适配与双侧适配均值 76.22/76.25，双侧在 Food101 78.40 低于文本侧 78.63；ImageNet 的固定权重消融也非单调，不能把叠加适配当跨模态通用收益。构图和维护类支持有成本，换开放词表、目标域或生成消费者需独立对照。

### [Beyond Grids v1](https://arxiv.org/pdf/2309.13353v1)

§§3–5 把采样坐标和区域尺度交给位置表示，训练允许更改图块样式。§5.2 的随机删除超过一半时 ElasticViT 才超过对照，不是所有输入预算普遍领先；§5.3 的平移还产生未覆盖和重叠，不能单独归因给位置；§5.5 Fig. 11 为相同低图块预算下的中心/边缘/网格分类对照，采样器和分散取块成本未折算到端到端推理。要求同预算分验原图质量、位置依赖任务和实际执行时间，不把分类结果转移到密集下游。

### [Masked Image Residual Learning v1](https://arxiv.org/html/2309.14136v1)

§3.1 Eq. (6) 给浅段和深段各一个解码器，以两路之和重建掩码像素，深段学习相对于浅段输出的差，不是预先切成固定频带或普通残差层。§4.2 的独立多解码器对照中，部分深段替换为随机参数不损害测得性能，名义深度不能替代实际贡献。Table 3 的 ImageNet-1K、同 ViT-B、800 epoch 为 MAE 83.1% 对 MIRL 84.1%；更深实例同时改变宽度、架构或 FLOPs，不作同成本规模结论，不用局部 gradient norm 为稳定性因果签字。

### [Quantized Efficient Networks Calibration v1](https://arxiv.org/html/2309.13866v1)

§2–3/Figs. 1–5 同时报 CIFAR-100 等三种 CNN 的 top-1 与按置信度分箱的 ECE，另测温度缩放；FP32 表现较好的 MobileOne 在低位设置下仍有明显未修复的 gap。训练后量化（PTQ）的目标配置和作者另报的 8-bit 推理不是同一量；未核物理实现，不给 INT4 kernel 性能或服务校准阈值。可采用的只有模型、量化配置、任务人口改变后重做校准验收；不引入医学数据结论。

### [Causal-DFQ v1](https://arxiv.org/html/2309.13682v1)

§3.2–3.4/§4.2–4.3 假定合成生成器可把内容和风格分路，用风格扰动下的输出对齐作为无原始数据条件的补充；合成干预成立不等真实因果结构已被发现。Table 2 的 ImageNet ResNet-50 W4A4 为 72.49±0.22，仍低于有真实数据的 FT 72.89；Fig. 5 增大新损失过头也退步。保留合成训练成本与对可用 teacher/统计的依赖，不推出所有无数据部署更快或全部质量不降。

### [GHN-QAT v1](https://arxiv.org/html/2309.13773v1)

§2–3/T1 让超网络按 CNN 架构图预测权重，在训练中用目标精度模拟量化；与先用 FP32 训练的既有参数生产者比较，未见同一架构分布或异分布的收益必然相同。CIFAR-10 W4/A4 的未见同分布架构均值 37.2→52.5，BN-free 异分布只有 21.5→24.8，W2/A2 的 BN-free 10.6 接近机会水平。没有迁移到 transformer、实际低位执行或计入超网络训练后的节省证据。

### [Table-based Reasoning Distillation v1](https://arxiv.org/html/2309.13182v1)

§3.2–3.3 Eq. (3) 明确训练 `P(Y|T,R)`，`R` 是生成并筛过的推理片段，不能把条件有中间信息的结果读成学生仅凭表输入也已掌握。SciGen 测试 1,038 条，Table 2 的 T5-large 常规大集/CoT 的 TAPEX-Acc 56.32/81.97，METEOR 反为 0.18/0.07；两项不测同一构念。TAPEX 是另一个训练过的评判器而非人工证据或程序证明，teacher 生成与筛选也需计费；只支持条件信息与判分的受限区分。

### [LogiCoT v1](https://arxiv.org/html/2309.13339v1)

§3.2–3.3 把单侧寻找矛盾改成让同一模型提出两侧解释再仲裁，回退到可疑步骤重新生成后缀。§4 Tables 1–3 对 GPT-3.5-turbo 的 GSM8K 为普通 CoT 78.75%、单侧 77.67%、双侧 80.15%，Objects 却从 60.75% 降至 58.25%。生成和裁决并不独立；长度上限不等总调用/生成预算配平，受限增益不能归结为逻辑完备或普遍纠错。保留独立可判条件与简单生成回退。

### [MDP 防御评估 v1](https://arxiv.org/html/2309.13256v1#S5)

仅采用 §5.1–5.3/Tables 1–2 的防御证据：五个句子分类任务，RoBERTa-large 少样本协议，每类训练/验证各采 16 条，结果为五份训练划分均值。误拒的分母是干净样本，漏放的分母是应拦截样本，AUC 跨操作点，不能代替固定点的人口损失。Table 2 的一个 SUBJ 切片中方法漏放 10.90%，对照 7.40%，反驳正文所称每项都最低；不解释该切片的攻击名字、构造或规避条件。上线前另验正常流量误拒和未知分布，非检测保证或部署默认值。

### [From Text to Source v1](https://arxiv.org/html/2309.13322v1#S5)

只采用 §4.3.2 和 §5.2 中来源标签的被动评价：家族任务为 12 类（含人类），每类 400 验证样本，作者报 F1 37%；具体来源任务则在 §4.3.2 写 51 类，在 §5.2 的 F1 17.7% 写 44 标签。保留该不一致，不自行补齐筛选分母，也不把不同任务的 F1 解释为同任务更换粒度的收益。对闭集归属不能推未知来源、高置信事实或真实群体误报率；只作分项评估的边界，不采用任何规避结果或构造。

### [BenLLMEval v1](https://arxiv.org/pdf/2309.13173v1)

§§2–3/Table 2 在六类孟加拉语任务上比零样本生成与既有监督基线。QA 的 ChatGPT 与 BanglaBERT 在 EM/F1 分别为 44.85/78.67 和 72.63/79.34，严格命中劣势和部分匹配差距不是同一量。§3.1.6 另见输出超标签集，论文的「12」是额外类名种数而非错误率；部分摘要换成英语，亦不能只解读为内容质量不足。两类训练预算、数据可见性和 prompt 不同，不推通用能力顺序；固定目标语言、标签合同、解析失败分母及独立语义验收。

## 5. 缺口与下一步

- **本窗终态保留项：** 无本日 New/Cross/Replacement 原榜；以同期完整存档或原始公告邮件恢复条目与版更，不能由登记排除修订。`2309.13063v1` 的最早/最晚公开界跨日；`v1 Updated` 是窗内元数据线索，未能证明首次公开落入本窗，不入选。§2 中原件不可得的机构只按相应历史目录或带日期作者原件重开。这些缺口不用于正面证据，不进入 Books，不支持无遗漏断言。暂停来源仅经用户授权恢复。
- **单篇首发边界：** `2309.13256v1` 本日 arXiv 公告已核；[会议规则](https://nips.cc/Conferences/2023/CallForPapers)给通知之后公开的条件，没有该稿的实际公开日。[该稿论坛](https://openreview.net/forum?id=GqXbfVmEPW)返回验证页面、两版公共 note 接口未给可用记录，[论文集条目](https://proceedings.neurips.cc/paper_files/paper/2023/hash/677c8dc72c99482507323f313faf4738-Abstract-Conference.html)只有会议年。保留现有 arXiv 公告日期，只在取得该稿公开正文的可信日期记录时重核更早的家族归属；不采用全球首发主张。
- 千帆仅保当日日志明示字段，待同期请求/响应合约或固定版本 SDK 才重开其语义。

## 6. 复核

复核者：Archimedes（非报告作者）

结论：通过

两批逐项复核覆盖 30 篇 v1 和 Qwen 两代确版的一个家族；实读最终 §2、§5 和评测试验的抽样均值、离散/连续稳定反例、PTQ 术语及两处日期边界的落盘修订。按同期目录、精确仓分支、第三方线索和研究范围分层抽核排除。不把 1,299 条登记逐篇计审阅，不把没有原榜的类别写为已覆盖；Ch28 实际写后沿用独立回执。最终单报 V3 校验通过。

- **独立确版复核（Archimedes）：** [后收 15 项逐篇回执](../_sources/daily-20230927/DISCOVERY.md#新增十五项的独立复核archimedes)和[原 15 项、Qwen 及来源回执](../_sources/daily-20230927/DISCOVERY.md#原十五项qwen-与来源停止的独立复核archimedes)。被动归属的 51/44 标签不一致与 MDP 误拒/漏放反例仅报告，不进入 Books。

- **独立 Books 写后复核（Codex 主线程，非写作者）：通过，无需修改。** 实读 [Ch28 逐层观测](../../../../books/part-04-training-system/28-pretraining.md#哪些情况下值得引入-m_ls)当时第 1701–1718 行，完整新增段、两侧与唯一 `SF-2023-ARXIV-2309-14322` 标记均与 PRE 一致。确认比较 `sqrt(u)` 与 epsilon、按坐标分布观察并分记实际参数更新与 decay，保留压力试验两个方向和更新乏力的其他可能原因；配对从同一状态出发不暗示后续轨迹相同。诊断段转入动态控制状态的衔接成立。此回执仅覆盖该整合，不替代日级来源与候选复核。
