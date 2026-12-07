# Daily Research — 2024-05-21

**规范：** V3
**窗口：** 2024-05-20 ～ 2024-05-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:09:53+08:00

## 1. 结论

- 同一 Decode 输出的历史可以按 KV tile 并行处理后归并。Lean Attention 的 CTA 调度改变的是负载与归并成本；LCKV 改变的是哪些层生产、保存和读状态，连带 Prompt 和训练的时钟。两者的吞吐、训练与质量各按已有工作负载计。
- CogVLM2 公开图像模型与接口。公开仓、固定英文本配置、许可，以及随后可直接复查的 HF 主卡各有证据角色；不按后来的权重上传或技术论文替代本日原始仓证。
- 原榜 475 个唯一 ID。留下 46 个家族，21 项深入、25 项标准，重要修订 9 项不重复评分。书稿整合 Ch45 一处，其余条目留报告。整日独立复核通过，终态保留见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)／[RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog)、[PyPI](https://pypi.org/pypi/openai/json)。查具名 Sky 原档与相邻新闻回放，1.30.1→1.30.2 首包间覆盖本窗。 | 已检查 | Sky 本日原话解释声音选择及暂停，限产品政策，无新增模型/训练实现。当前 RSS 与原站时钟各留角色。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[新闻原目录近档](https://web.archive.org/web/20240517014920id_/https://www.anthropic.com/news)、[API 条](https://platform.claude.com/docs/en/release-notes/overview)、[Python 0.26.0→0.26.1](https://pypi.org/pypi/anthropic/json)。 | 已检查 | 只有实际可恢复目录和官方版本。News 的 CDX 未返回精确本日原目录，未据当前入口断未归档材料为零。 |
| SRC-GOOGLE-AI | [DeepMind 研究近页](https://deepmind.google/research/publications/page/4/)、[Blog 第9页](https://deepmind.google/blog/page/9/)、[Google Research 年筛](https://research.google/pubs/?category=2024)及 Blog、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 和 Python 包日期。 | 已检查 | DeepMind 月索引与 Google 年索引只支持可见段。未使用已明确停止的 Google OpenReview。SDK 0.5.4 窗前。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog 13/14](https://ai.meta.com/blog/?page=13)、[工程五月](https://engineering.fb.com/2024/05/)、Llama3/Cookbook 当日主线与近历史原页。 | 已检查 | 原博客最邻可读回放在窗口后，月索引仅分界。Chameleon 原 v1 前窗，不从相似后续日期重计。 |
| SRC-QWEN | [主博客第7–8页](https://qwenlm.github.io/page/7/) 和 Qwen1.5 / Qwen-VL 官方分支日期切。 | 已检查 | 博客只覆盖实际列表段；当日文件对象的时间单独验证。 |
| SRC-DEEPSEEK | [站点](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、V2/Coder/MoE 官仓主支。 | 已检查 | 具体 API 窗前首先为 05-17 版本；仅按实际历史段。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog) 04-30 调用到 05-29 Blog，[组织](https://github.com/MoonshotAI) 与带分支的 Cookbook / 站点日期切。 | 已检查 | 可见日志、组织与指定仓库范围，缺当期原文不擅增。 |
| SRC-TENCENT-HUNYUAN | 用户暂停全部混元来源及同一身份。 | 受阻 | 本次未访问，复开仅待明确恢复授权或授权原件。 |
| SRC-ZAI | [Research 首查](https://www.zhipuai.cn/zh/research)、[新闻4页](https://www.zhipuai.cn/zh/news?page=4)、[发布条](https://docs.z.ai/release-notes/new-released) 与四条模型主支。CogVLM2 作者原 #480 与新仓公开事件。 | 已检查 | GLM3 #1223 只合 RAGFlow 介绍，无执行差额。CogVLM2 权重公开上界和后到视频各自留界。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文官方目录](https://seed.bytedance.com/en/public_papers) 的 2024 主体和类型分页；decoupleQ 主支日期。 | 受阻 | 论文 19/18/10，博客 2/0，低于总数 52/31；只保查到的 47/2。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)／[2024-05 文档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[开发仓](https://github.com/PaddlePaddle/ERNIE) 版本及 [包记录](https://pypi.org/pypi/qianfan/json)。 | 已检查 | API 所见 05-14/16 邻条与 0.3.12、0.3.13 的上架边界属各自角色。 |
| SRC-XIAOMI-MIMO | [首方站点](https://mimo.xiaomi.com/) 和 [早期首方技术稿](https://arxiv.org/abs/2505.07608v1) 对证 2025 项目。 | 不适用 | 此窗早于 MiMo 已证公开世代。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI) 和双语 News API 页8–10／原历史近档。 | 受阻 | 实际中文新闻下界为 2024-10-23，英文为 2025-02-09。当前可见网页与邻档无法确定目标窗技术发布。 |
| SRC-ARXIV | [Monday 原榜](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new) 两端同一内容复算，主题相关分类及 DOI/OAI 仅查漏。 | 已检查 | 225 New、47 Cross、203 Replacement。475 个唯一 ID 为原榜总数，不作逐篇全文数。 |

[原始来源与停点](../_sources/daily-20240521/SOURCE_EVIDENCE.md) · [精确论文版本与处置](../_sources/daily-20240521/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVLM2 双语图像工件与模型接口](https://github.com/zai-org/CogVLM/pull/480) | 2024-05-20 | 作者公开图像检查点及本地接口，分开语言基座、视觉 token 预算和模型许可。 2+3+2=7 | 深入完成 | 仅报告 |
| [3D 语言模型的显式指称 token](https://arxiv.org/html/2405.10370v1) | 2024-05-20 | 把自然语言中的短语和可单独验收的三维点掩码用同一输出位点连接。 2+2+2=6 | 标准完成 | 仅报告 |
| [先选择迁移样本再减少重训练路径](https://arxiv.org/html/2405.10425v1) | 2024-05-20 | 将可删样本用于选替代数据但不进梯度，明确冻结选择与重新选择的删除边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [电源中断时的分段模型执行](https://arxiv.org/html/2405.10426v1) | 2024-05-20 | 在可间歇运行的设备分别验证压缩规模、恢复状态和选模型开销。 2+2+2=6 | 标准完成 | 仅报告 |
| [位置编码与历史长度的消融](https://arxiv.org/html/2405.10436v1) | 2024-05-20 | 把相同历史中位置表达的差异与实际读入更多上下文拆开。 2+1+2=5 | 标准完成 | 仅报告 |
| [Simultaneous Masking 限制翻译训练可见前缀](https://arxiv.org/html/2405.10443v1) | 2024-05-20 | 用逐位置因果 mask 代替为每个前缀构造独立提示，避免训练可见集合超前。 2+3+2=7 | 深入完成 | 仅报告 |
| [Lean Attention 的变长 tiles 分发与归并](https://arxiv.org/html/2405.10480v1) | 2024-05-20 | 固定 split 的 CTA 波尾换成按 tile 总量切区间，仅跨归属的输出需要归并。 3+3+2=8 | 深入完成 | 仅报告 |
| [ProbDiff 将改写稳定性用作评价传感器](https://arxiv.org/html/2405.10516v1) | 2024-05-20 | 同题再生成的概率分歧可用来诊断评价稳定性，需与外部判断分开。 2+2+2=6 | 深入完成 | 仅报告 |
| [隐式表示的错误驱动选点](https://arxiv.org/html/2405.10531v1) | 2024-05-20 | 用实测空间误差调监督采样，分开 teacher 读信号和 student 学表示的成本。 2+2+2=6 | 标准完成 | 仅报告 |
| [跨任务一个示例的提示对照](https://arxiv.org/html/2405.10548v1) | 2024-05-20 | 在稀标注时把源任务例子、目标说明及猜测标签三种输入职责拆开。 2+2+2=6 | 标准完成 | 仅报告 |
| [物体槽的反向层级修正](https://arxiv.org/html/2405.10598v1) | 2024-05-20 | 增加从全局对象预测返送局部证据的闭环，再用去各条路径的对照判断槽遗漏。 2+2+2=6 | 标准完成 | 仅报告 |
| [神经网络证明检查器区分证书与求解](https://arxiv.org/html/2405.10611v1) | 2024-05-20 | 用独立受控 checker 复查一类证书，明确可信计算基和获证性质的范围。 2+2+2=6 | 标准完成 | 仅报告 |
| [Bolaco 在层间分配压缩维度](https://arxiv.org/html/2405.10616v1) | 2024-05-20 | 将激活误差校准和全模型 rank 分配拆为两个待验预算。 2+3+2=7 | 深入完成 | 仅报告 |
| [CMDP 的目标误差和约束违反分账](https://arxiv.org/html/2405.10624v1) | 2024-05-20 | 对受约束策略的目标和超界量给独立误差预算，而非把高回报视为约束成立。 2+2+2=6 | 深入完成 | 仅报告 |
| [ChatFlow 用定时采样配比做跨语迁移](https://arxiv.org/html/2405.10626v1) | 2024-05-20 | 迁移阶段按不同标签人口逐步改混合比例，报告组别成本与模型回归。 2+2+2=6 | 标准完成 | 仅报告 |
| [人机评估的三种风险分母](https://arxiv.org/html/2405.10632v1) | 2024-05-20 | 原模型、无 AI 人类与施加保护的人机系统须各有参考人口。 2+2+2=6 | 标准完成 | 仅报告 |
| [Layer-Condensed KV 改变缓存的生产次序](https://arxiv.org/html/2405.10637v1) | 2024-05-20 | 将共享 KV 的生产层放到读取层以上会改变 Prompt 和训练的因果图。 3+3+2=8 | 深入完成 | 整合 `INFER-KV-CACHE` · [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) |
| [串行联邦训练分开保留与更新](https://arxiv.org/html/2405.10647v1) | 2024-05-20 | 按异质节点序列比较保留与新学，测串行传递不同于并行 FedAvg。 2+2+2=6 | 标准完成 | 仅报告 |
| [SPOR 将数据到文本的组合泛化拆题](https://arxiv.org/html/2405.10650v1) | 2024-05-20 | 同一任务把原子熟悉度、重组规律和表现分开检查。 2+2+2=6 | 标准完成 | 仅报告 |
| [CoLeaF 控制跨模态误传](https://arxiv.org/html/2405.10690v1) | 2024-05-20 | 基于跨模态事件身份决定是否吸收另一模态作为训练监督。 2+2+2=6 | 标准完成 | 仅报告 |
| [SignLLM 的时间对齐与运动表示](https://arxiv.org/html/2405.10718v1) | 2024-05-20 | 将文本对齐、运动编码和生成质量作为独立接口。 2+2+2=6 | 标准完成 | 仅报告 |
| [StackOverflowVQA 把图像相关与回答必需分开](https://arxiv.org/html/2405.10736v1) | 2024-05-20 | 视觉材料出现与答案依赖是两种口径，按人标分开采样。 2+2+2=6 | 标准完成 | 仅报告 |
| [FADS-ICL 学示例表示并限制上下文](https://arxiv.org/html/2405.10738v1) | 2024-05-20 | 把训练可检索的样本规模和一次推理需要放进模型的示例规模拆开。 2+2+2=6 | 标准完成 | 仅报告 |
| [字幕的文本与时间戳分别优化](https://arxiv.org/html/2405.10741v1) | 2024-05-20 | 同一次译文的质量和字幕能否放到正确时间段分指标验收。 2+2+2=6 | 标准完成 | 仅报告 |
| [用人体样本评价显著性词的可解读性](https://arxiv.org/html/2405.10767v1) | 2024-05-20 | 同一预测结果的高亮可读性和网络实际依赖不能共用分数。 2+2+2=6 | 标准完成 | 仅报告 |
| [ActiveLLM 的冷启动挑选样本](https://arxiv.org/html/2405.10808v1) | 2024-05-20 | 把标注节省与为启动样本筛选额外付出的生成预算拆开。 2+2+2=6 | 标准完成 | 仅报告 |
| [KernelSHAP-IQ 分阶估计相互作用](https://arxiv.org/html/2405.10852v1) | 2024-05-20 | 将单特征归因和高阶相互作用估计按阶分权和分预算。 2+2+3=7 | 深入完成 | 仅报告 |
| [ECR-Chain 分拆情绪题的中间监督](https://arxiv.org/html/2405.10860v1) | 2024-05-20 | 把中间原因的语言监督和终点话轮归类分别检验。 2+2+2=6 | 标准完成 | 仅报告 |
| [图像条件生成中的合成字幕对照](https://arxiv.org/html/2405.10864v1) | 2024-05-20 | 控制照片描述是否覆盖目标属性，再独立验证文本条件有无被执行。 2+2+2=6 | 标准完成 | 仅报告 |
| [行为损失决定局部有效方向](https://arxiv.org/html/2405.10927v1) | 2024-05-20 | 可识别自由度依行为人口和邻域而变，不能直接充当可移除参数规模。 2+2+3=7 | 深入完成 | 仅报告 |
| [LIB 的局部等效读出和模块反例](https://arxiv.org/html/2405.10928v1) | 2024-05-20 | 把节点可压、边可压、功能模块度分开验，允许同一换基对三者方向不同。 3+2+2=7 | 深入完成 | 仅报告 |
| [以公开模型的能力坐标做观测缩放](https://arxiv.org/html/2405.10938v1) | 2024-05-20 | 从已测多维能力提取观测尺度，按模型家族验证替代尺度的外推而非等同训练算力。 3+2+2=7 | 深入完成 | 仅报告 |
| [DINO 的方向分量和归一常数](https://arxiv.org/html/2405.10939v1) | 2024-05-20 | 把原型方向、集中强度和类间归一分成独立可验的训练量。 2+2+3=7 | 深入完成 | 仅报告 |
| [Attention Pruning 增加 Llama2 的驻留测量](https://arxiv.org/html/2012.02030v3) | 2024-05-20 | 分出模型常驻与 forward 临时峰值，实测收益不能用稀疏率代替。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Schrödinger’s FP 增加指数自适应与对照](https://arxiv.org/html/2204.13666v2) | 2024-05-20 | 将指数裁剪范围、尾数位长、无损指数编码与物理加速分开计账。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FOLIO 缩减 NL 到逻辑的计分协议](https://arxiv.org/html/2209.00840v2) | 2024-05-20 | 同一中间形式的语法有效性、语义和终点执行需要不同评估。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SignRound 增补量程和舍入联动消融](https://arxiv.org/html/2309.05516v3) | 2024-05-20 | 在固定 bit/group 预算中分别验证舍入与额外幅度裁剪，保会退化的组合。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MultiCSR 增加批内负例质量控制](https://arxiv.org/html/2310.10962v2) | 2024-05-20 | 生成数据的 pair 内部质量和 batch 内其他样本被当负例的误差分验。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [RAGTruth 增加可重判的例外标签](https://arxiv.org/html/2401.00396v2) | 2024-05-20 | 给评估可单独计数的真实但缺证与缺值误读标签，避免混成单一事实率。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DRND 增加奖励形状的分项测量](https://arxiv.org/html/2401.09750v3) | 2024-05-20 | 把训练前的均匀奖金和训练后计数形状分开测，检查混合权重的阶段依据。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GeoEval 增外部常数这一评价切片](https://arxiv.org/html/2402.10104v2) | 2024-05-20 | 把语料已有常数与几何推导的表现拆开作为局部基准诊断。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Counting-Stars 分离长文提取与排序](https://arxiv.org/html/2403.11802v3) | 2024-05-20 | 在同一长文任务拆模型找到多条证据与按要求处理这些证据的成绩。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [用分别定义的 OOD 人口调监控器并留 ID 门](https://arxiv.org/html/2405.10350v1) | 2024-05-20 | 用分别定义的 OOD 人口调监控器并留 ID 门。2+2+2=6 | 标准完成 | 仅报告 |
| [导航拓扑记忆和示例检索有不同状态职责](https://arxiv.org/html/2405.10620v1) | 2024-05-20 | 导航拓扑记忆和示例检索有不同状态职责。2+2+2=6 | 标准完成 | 仅报告 |
| [扩散去噪预测与待学习的数据一致性残差分开](https://arxiv.org/html/2405.10748v1) | 2024-05-20 | 扩散去噪预测与待学习的数据一致性残差分开。2+2+2=6 | 标准完成 | 仅报告 |
| [共享 actor/critic 并行消费两类教师与学生观测](https://arxiv.org/html/2405.10830v1) | 2024-05-20 | 共享 actor/critic 并行消费两类教师与学生观测。2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [CogVLM2 双语图像工件与模型接口](https://github.com/zai-org/CogVLM/pull/480)

官方 [旧 CogVLM PR #480](https://github.com/zai-org/CogVLM/pull/480) 明示 05-20 公开 CogVLM2 及原仓。10:34:35Z 开、10:34:52Z 合，[原事件](https://data.gharchive.org/2024-05-20-10.json.gz) 记录新库 public main push 10:34:26Z `38527829055`，`53d5d5e…→972e101…`，紧邻旧仓发布。固定的 [新仓 README](https://github.com/zai-org/CogVLM2/blob/972e1015ae63db61300494a965cc71bd8a577969/README.md) 与 [作者 HF 配置](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B/blob/9f600cfc163c089d188722a615a6150a3340f6ca/config.json) 分开 19B 模型总规模与 Llama3-8B 语言底座、8192 配置位置和 1344×1344 图像输入。该 HF 固定实现按 token 类型引入视觉/语言投影与 FFN，图像 token 也消费位置预算。协议需分别看 [CogVLM 权重许可](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B/blob/9f600cfc163c089d188722a615a6150a3340f6ca/LICENSE) 的商用登记与 Llama 基座条款。作者基准为有限自报；不得从仓链接或静态配置推权重下载已实测、全长度响应或性能等同 GPT-4V。后到视频工件、论文和 HF 公开上界单独记。

### [3D 语言模型的显式指称 token](https://arxiv.org/html/2405.10370v1)

[原榜 New #5](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item5)，精确 `2405.10370v1`。§§3.1–3.3/Fig.1 用短语对点集合的 CLASP 学习，再把可解码为点掩码的 referent token 接进语言输出。语言答对、点 mask 命中与遮挡泛化分开；§§4.1–4.3/Tables 1–3 是特定三维扫描与下游任务，指称词不会自动建立实际操作许可。 本日留报告。

### [先选择迁移样本再减少重训练路径](https://arxiv.org/html/2405.10425v1)

[原榜 New #23](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item23)，精确 `2405.10425v1`。§§4.1–4.4/Figs.1–2。先用冻结上游嵌入读取目标中的可删除样本，为每类挑相近的辅助样本，再仅对固定数据与所选辅助样本微调。原文 exact 是对已固定辅助选择的相对定义，保留了可删除样本对选择的影响，若去掉样本后重新选择就不是同一比较。§5 指定图像分类中与同量随机、原目标集或只训练静态集对照。仅保该删除口径；不以其作为上游训练遗忘、合规或授权证明，选择与回归开销均计。 本日留报告。

### [电源中断时的分段模型执行](https://arxiv.org/html/2405.10426v1)

[原榜 New #24](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item24)，精确 `2405.10426v1`。FreeML 的 Compression／Energy Adaptation 和 Evaluation 把固定压缩、能量自适应选择与间歇 checkpoint 分开；作者用 tiny/micro DNN 及真实端点取能设置，Table 2 仅列网络，后文分别量模型误差、执行和断电恢复。授权为普通感测；NVM 写、恢复点和余能测量不能省，也不能从电池外工作推 GPU 边缘部署。 本日留报告。

### [位置编码与历史长度的消融](https://arxiv.org/html/2405.10436v1)

[原榜 New #28](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item28)，精确 `2405.10436v1`。§§3–5/Fig.1/Table 1–2 在序列推荐对比绝对、相对、学习值和注入位置，与输入历史长度、学习率及稳定门槛联读。低标准差筛选本身改变汇总人口，两项数据中的工作点不能推出整个 LLM 的长文能力；只保同历史设置的比较设计。

### [Simultaneous Masking 限制翻译训练可见前缀](https://arxiv.org/html/2405.10443v1)

[原榜 New #32](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item32)，精确 `2405.10443v1`。§§4–6/Figs.1–2, 5–7 在同一串源/目标上按 wait-k 给目标位置单独限源前缀，源端也不能经上一层读入未来源位置；同一可见性合同在训练图和流式策略对照。Table 1 是 Falcon 固定 wait-3、1000 个 En–Fr IWSLT 样本，比较输入长度/目标长度和提示重构成本；§5.3 重排 ALiBi 的位置距离，§6 区分 LAAL 与 BLEU，在不同等待策略、语言对与实现下不能用单表外推。 本日留报告。

### [Lean Attention 的变长 tiles 分发与归并](https://arxiv.org/html/2405.10480v1)

[原榜 New #48](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item48)，精确 `2405.10480v1`。§§IV-A–IV-D，Algorithms 2–4/Fig.6。在线 softmax 的局部 max、exp-sum 和加权向量可重缩放合并，实数等价不授浮点逐位；将多个输出的 KV tile 迭代串联后分连续区间给 CTA，输出首 CTA 仅在跨 CTA 时等待 peers 的 global-memory partials 并做归并，同 CTA 覆盖直接写。§§V–VI/Figs.7–10 的 A100 内核结果与 OPT-1.3B/6.7B 固定 50K 输入的整次运行分开；相对 Flash-Decoding 的小配置最低 0.99×，还须计 scratch、写入/信号和 grid 工作量。已用 Ch45 的稳定 softmax 汇合及 Ch46 的阶段约束作 owner 对照，具体旧 kernel 保报告。 本日留报告。

### [ProbDiff 将改写稳定性用作评价传感器](https://arxiv.org/html/2405.10516v1)

[原榜 New #66](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item66)，精确 `2405.10516v1`。§§3.1–3.2/Figs.1–2 使用本模型反复应答和概率偏差，考察回答变化能否与外部评分相关；§4 的任务排序与 §5 的 confidence 对比保数据和模型可取得 token log-probs 的条件。不错把高稳定性当准确率、校准或事实安全，重复生成和选择预算需计费；本日只取受测代理。 本日留报告。

### [隐式表示的错误驱动选点](https://arxiv.org/html/2405.10531v1)

[原榜 New #74](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item74)，精确 `2405.10531v1`。§§4.1–4.3/Figs.1–2 以当前 MLP 和连续信号的差异选监督点，RKHS/谱推导限定线性化；§5/Table 1 与普通扫描、不同采样比例和更新间隔对比。选择器要先知道待拟合信号，额外全域估计和排序需计费，不能推出实际数据会免费自排序。 本日留报告。

### [跨任务一个示例的提示对照](https://arxiv.org/html/2405.10548v1)

[原榜 New #82](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item82)，精确 `2405.10548v1`。§§2–4/Table 1 固定 one-shot，示例来自另一任务并附显式源/目标描述；后文分开同任务、零示例、跨任务和伪标签对照。只保非医疗的语言理解切片，源/目标标签意义、近邻选择会改输出，有的配对无改善；不把通用任务 transfer 当保证。 本日留报告。

### [物体槽的反向层级修正](https://arxiv.org/html/2405.10598v1)

[原榜 New #103](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item103)，精确 `2405.10598v1`。§§3.1–3.2 从底向上取得槽，随后把更深层的全局预测回馈局部低层，按重建和对象对齐检查遗漏小物体。§§4.2–4.5/Tables 1–2 的 CLEVR/CLEVRTex 与 MOVi-C 分开，遮挡和真实图像与 toy 限制不被背景 ARI 掩盖；仅覆盖模型受测表示。 本日留报告。

### [神经网络证明检查器区分证书与求解](https://arxiv.org/html/2405.10611v1)

[原榜 New #106](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item106)，精确 `2405.10611v1`。正文 Soundness、Proof Checking 与实验把求解器产生的证明和受限 checker 验证分开；Fig.2 区分已经形式化或只手证的 Farkas 变体和使用规则。仅记录防守性证明接口、所支持激活/数值语义和原始重现命题，证书接受不会证明训练安全、部署规格、任意网络或任意求解器正确。 本日留报告。

### [Bolaco 在层间分配压缩维度](https://arxiv.org/html/2405.10616v1)

[原榜 New #108](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item108)，精确 `2405.10616v1`。§§2.1–3.2/Figs.1–2 用输入和压缩后 activation 误差作低秩重建准则，再用 Gaussian-process 搜索层间 rank，取每个压缩预算下的质量点。§4/Table 1/Figs.3/6 比不同训练状态、PPL 和零样本，校准数据、候选搜索及 post-training 的总费需计入；没有同设备 kernel 对照，压缩参数不能折算 token 延迟。 本日留报告。

### [CMDP 的目标误差和约束违反分账](https://arxiv.org/html/2405.10624v1)

[原榜 New #114](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item114)，精确 `2405.10624v1`。§§2–4/Algorithm 1/Theorem 1 使用动量辅助的 natural policy gradient 和对偶更新，单独给折扣回报缺口与约束违反的界；保可行/严格可行性、策略参数化、局部 Fisher 与轨迹采样假设。Table 1 的 rate 比较不能推出每次在线动作满足限制，也没有任意部署的 RL 训练测量。 本日留报告。

### [ChatFlow 用定时采样配比做跨语迁移](https://arxiv.org/html/2405.10626v1)

[原榜 New #116](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item116)，精确 `2405.10626v1`。§§2.1–2.3/Tables 1–2 用公开 LLaMA2 基座改变各语言和任务数据的混合权重，拆阶段保持训练 token 与任务曲线的口径。§3/Fig.1 只支持实测 mixture 的 training loss 与有限能力对照，有来源质量／数据量混杂；不保证普适课程，未采用停源模型证据。 本日留报告。

### [人机评估的三种风险分母](https://arxiv.org/html/2405.10632v1)

[原榜 New #119](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item119)，精确 `2405.10632v1`。§§3.1–3.3/Table 1 将绝对、相对无 AI 的边际、对既有保护条件下的剩余风险分开；有限先前研究的设计综述用于识别缺人类比较的诊断。只保良性/防护的评估设计、权限与作用域，不复制越界测试步骤。说明人群、无工具控制及退出规则，不能据风险命名认证上线。 本日留报告。

### [Layer-Condensed KV 改变缓存的生产次序](https://arxiv.org/html/2405.10637v1)

[原榜 New #122](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item122)，精确 `2405.10637v1`。§§2.1–2.3/Figs.1–3/Theorem 1/Appendix A。共享层只读前序 token 的顶层 KV，mask 对角避免当前 token 的生产循环，首位用零，栈首尾 warmup 保普通注意力。精确迭代图每轮只读旧版且仍需 n 轮；实际短前向和梯度截止分开，保至少两轮可达共享投影，Prompt 也需要迭代。§3/Tables 1–3 的 3090/A100 最大 batch/生成速度与 1.1B 同 100B 数据的质量测试分开，受测预训练约三倍耗时，部分测吞吐长度超训练窗。早 README 对顶层共享用语已存在，今日确证论文给训练依赖与测量，Git 仅加原文链接。现书稿新段只补高层 KV 生产者引入的时钟，不复写既有 MixAttention 或运行时按层压缩。

### [串行联邦训练分开保留与更新](https://arxiv.org/html/2405.10647v1)

[原榜 New #126](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item126)，精确 `2405.10647v1`。§3/Figs.1–2 从节点顺序更新中维护权重重要性，以 consolidation 约束后节点抹去旧知识。§4.1/Fig.3/Table 1 仅 MNIST/CIFAR10 等分布偏移设置，通信轮次最大值与实际终态要区分；不采用医疗任务，方法不天然提供隐私预算、节点权限或无遗忘。 本日留报告。

### [SPOR 将数据到文本的组合泛化拆题](https://arxiv.org/html/2405.10650v1)

[原榜 New #128](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item128)，精确 `2405.10650v1`。§§3–6/Figs.1–3/Tables 1–2 比较保持原子但重组搭配的系统性、长度变化及插入操作的受控划分。几种划分同时改变样本难度与训练覆盖，固定格式中的信息完整性不证明模型得到普遍组合能力；保单项质量与人口。 本日留报告。

### [CoLeaF 控制跨模态误传](https://arxiv.org/html/2405.10690v1)

[原榜 New #138](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item138)，精确 `2405.10690v1`。§§3.1–3.2、§4、§5.1/Table 2 将纯可听或纯可见事件的 Anchor 与消费跨模态的 Reference 分开，比较去掉事件感知对照后声音、画面及共同事件的指标。不同模态的缺失是有边界的弱监督假设，媒体切片和计分协议不可与通用音视频理解混用。 本日留报告。

### [SignLLM 的时间对齐与运动表示](https://arxiv.org/html/2405.10718v1)

[原榜 New #149](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item149)，精确 `2405.10718v1`。§§3–5/Tables 1–2 将多语手语视频按文字与时间对齐，抽关键点，随后用 text-to-pose 表示训练。数据来源、拍摄条件、身体关键点识别先影响训练目标，局部 pose 可复现不证明所有语义或用户可用性。只采数据/表示的接口与受测对照，保人工校验。 本日留报告。

### [StackOverflowVQA 把图像相关与回答必需分开](https://arxiv.org/html/2405.10736v1)

[原榜 New #153](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item153)，精确 `2405.10736v1`。§§2–5/Table 2/Figs.1–2 分图像仅相关、被回答实际需要和无关三类，使用受限普通软件问答。Table 1 测图像模型和短样本输出但 BLEU/ROUGE 不证修复、事实或安全；仅保提示证据可用性诊断，排除任何攻击、复现与执行。 本日留报告。

### [FADS-ICL 学示例表示并限制上下文](https://arxiv.org/html/2405.10738v1)

[原榜 New #154](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item154)，精确 `2405.10738v1`。§§3.1–3.2/Fig.2 先在 task-level 监督下改表示，再用检索与有权重的估计结合已固定模型。§§4–5/Table 2 分训练例池与同时入 prompt 的长度。任务标签、近邻索引、标注和在线概率估计均计费，没有外部分布或任意上下文长度保证。 本日留报告。

### [字幕的文本与时间戳分别优化](https://arxiv.org/html/2405.10741v1)

[原榜 New #156](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item156)，精确 `2405.10741v1`。§§2–4/Fig.1 给自动字幕独立的块边界与 timing 路径，比较 subtitle-level CTC 和注意力对齐，Table 1 的 SubER/subSONAR 与 Table 2 文本 AS-BLEU 分开。SubSONAR 1.0 的 PyPI 首包在窗前，本日为技术测量角色。无原始转录输入仍依语音/字幕监督，现时处理不能推实时延迟或受众理解。 本日留报告。

### [用人体样本评价显著性词的可解读性](https://arxiv.org/html/2405.10767v1)

[原榜 New #166](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item166)，精确 `2405.10767v1`。§§3–5/Table 1 针对同模型各解释法分可理解、高亮对预测的作用及人群差别，词重叠小是诊断，不能当忠实性真值。普通电影评论、被试任务和长度约束决定结果；只保良性的人评与自动度量分账。 本日留报告。

### [ActiveLLM 的冷启动挑选样本](https://arxiv.org/html/2405.10808v1)

[原榜 New #177](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item177)，精确 `2405.10808v1`。§3/Fig.1/Table 2 在少或无已有训练反馈时让较强模型选择样本，再标注训练小模型，以随机和普通不确定度协议做受控比较。样本预算与搜索用的重复调用须拆记，提示变体对不同文本任务的表现不是通用样本价值或真实数据质量。 本日留报告。

### [KernelSHAP-IQ 分阶估计相互作用](https://arxiv.org/html/2405.10852v1)

[原榜 New #191](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item191)，精确 `2405.10852v1`。§§2–4/Theorems 与 Fig.1 在有限特征的集合函数上由加权最小二乘估计高阶 Shapley interactions，区分逐阶接口与 KernelSHAP 单特征。用实测模型的 coalition budget 和近似排序对照，掩码或替代值决定任务本身；有限采样与解释稳定性须另验，高阶归因不是内部因果证明。 本日留报告。

### [ECR-Chain 分拆情绪题的中间监督](https://arxiv.org/html/2405.10860v1)

[原榜 New #194](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item194)，精确 `2405.10860v1`。§§3.1–3.4/Figs.1–2，§4/Table 1 先定义目标话语、角色反应和可被证据支持的原因话轮，再分生成中间文本与分类输出。人工/合成 rationale 的判定与答案 F1 不同，且只在作者对话任务中测；不由解释流畅证明真实人类的因果或情绪。 本日留报告。

### [图像条件生成中的合成字幕对照](https://arxiv.org/html/2405.10864v1)

[原榜 New #196](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item196)，精确 `2405.10864v1`。§§2.1–2.2 的多属性描述先抽取可见条件、再融合为文本，§§3.2–3.4 分质量与跟随提示。只评价公开有限视觉域和良性表示，不采用身份复刻、个人属性或不受控的部署。合成 caption 含误差，不能从样本观感授真实语义可控，生成/标注成本另计。 本日留报告。

### [行为损失决定局部有效方向](https://arxiv.org/html/2405.10927v1)

[原榜 New #219](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item219)，精确 `2405.10927v1`。§§2.1–2.2、3–5/Fig.1 用局部 learning coefficient 而非裸参数个数描述所选行为损失的可变方向，区分参数扰动和损失不变集；不同模块是否共享退化方向看局部耦合。理论/解析例限定光滑/有限数据及邻域，未证明一般 Transformer 的可裁参数数、强交互或全局分解。 本日留报告。

### [LIB 的局部等效读出和模块反例](https://arxiv.org/html/2405.10928v1)

[原榜 New #220](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item220)，精确 `2405.10928v1`。§§2.1–2.3/Figs.1–2 先在激活坐标换局部相互作用基，再按积分梯度估计边，§3/Figs.5–9 比 PCA、分类/模加与边删除后质量。模加五个种子中节点更稀与边更稀并不一致，社区不稳定；条件于所选层、基及路径，不能称为模型内部唯一真因果。 本日留报告。

### [以公开模型的能力坐标做观测缩放](https://arxiv.org/html/2405.10938v1)

[原榜 New #224](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item224)，精确 `2405.10938v1`。§§3.1–3.4/Figs.2–3 从固定标准任务构建模型×题得分矩阵，用少数 PC 作规模代理，不知道真实 training FLOPs 时再拟目标任务；§4/Figs.4–6 分持出的更强模型/后训练选择，§5/Fig.7/Table 1 比模型评估购置预算。所测分布与 benchmark 污染可改坐标，近似计算相关不授改变数据/预算的因果效果或未来模型可预测性。 本日留报告。

### [DINO 的方向分量和归一常数](https://arxiv.org/html/2405.10939v1)

[原榜 New #225](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item225)，精确 `2405.10939v1`。§§3.1–3.4 把 L2 归一后的表征与 prototype 方向解释成 vMF 混合似然，归一项依 concentration，配合 teacher 的稳定项检验 collapse。§5.1/Tables 1–2 把 vMF normalization、prototype weight norm 与 centering 分离，结果限 ImageNet 和少数运行；方差/收敛并无通用保证。 本日留报告。

### [Attention Pruning 增加 Llama2 的驻留测量](https://arxiv.org/html/2012.02030v3)

[原榜 Replacement #273](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item273)，精确 `2012.02030v3`，对读[前版](https://arxiv.org/html/2012.02030v2)。§§8–9/Tables 10–11。v2 已有 SQuAD 的 Triton 证明样例与实际稀疏读写；v3 新增 half-precision Llama2-7B，19.51→16.88 GB 是一次 forward 总显存，载入参数占 13.92 GB，新增 forward 份额下降 5.58→3.07 GB、伴少量 PPL 上升。没有同框架真实生成 SLO、并发或低精工件对照；保原负例中 cross-attention 比 self-attention 更怕剪。具体 v3 资源切片仅报告。

### [Schrödinger’s FP 增加指数自适应与对照](https://arxiv.org/html/2204.13666v2)

[原榜 Replacement #276](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item276)，精确 `2204.13666v2`，对读[前版](https://arxiv.org/html/2204.13666v1)。§§III-A–C、IV-A–C、V-A–B。v1 已有尾数 Quantum Mantissa/BitChop 和无损指数 Gecko，v2 新增可训的指数范围 QE、由训练损失追踪的 BWE，并对比量化前后的指数编码、定点备选与更广任务。只采配方的存储合同，NVIDIA 3090 软件模仿精度可证数值与局部收敛，吞吐／能耗来自模拟/分析，不是新器件实测，部分 FP8 设置失败不可概括全网。重要修订仅报告。

### [FOLIO 缩减 NL 到逻辑的计分协议](https://arxiv.org/html/2209.00840v2)

[原榜 Replacement #279](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item279)，精确 `2209.00840v2`，对读[前版](https://arxiv.org/html/2209.00840v1)。§§4.2、5.1–5.3/Tables 4–6。v1 已有文本到 FOL 及语法、AST/谓词和执行多个指标；v2 主表聚焦语法有效与执行标签、使用 GPT-3.5/4 新模型。约 93% 可解析与更低的推理执行是两条信号，执行只看推出的标签，不能保证转换逐式等价。旧模型、任务人口与判分证据不能按一个 v1→v2 差分处理。仅报告。

### [SignRound 增补量程和舍入联动消融](https://arxiv.org/html/2309.05516v3)

[原榜 Replacement #304](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item304)，精确 `2309.05516v3`，对读[前版](https://arxiv.org/html/2309.05516v2)。§§3、4.2–4.5/Tables 3–7。v2 已有 signed rounding、逐块调参与较大 LLaMA/OPT，v3 新增显式合并 rounding 与 clip 的对照、校准长度样本数/步数和多模型调参。Table 5 在部分 W2G128 组合的 clip 加入反而降低准确，Table 4 的 SignSGD 与 Adam 受本文调参预算约束。位宽、校准、布局和重跑成本单列，不能外推普适最优配置或推理吞吐。仅报告。

### [MultiCSR 增加批内负例质量控制](https://arxiv.org/html/2310.10962v2)

[原榜 Replacement #316](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item316)，精确 `2310.10962v2`，对读[前版](https://arxiv.org/html/2310.10962v1)。§§3.1–3.3、5.1–5.2/Table 3/Fig.4/Table 5。v1 SemCSR 已有生成语义正负例、对成对文本做过滤。v2 增加多阶段后半的 batch 内疑似重复负例掩码，报告去掉阶段后的重复率与 STS-B dev 反证；Tagalog TED2020 小语料、LASER 1000 pairs 另立，判断器/训练成本、语料多样性和语言迁移都不能由单轮 Spearman 代替。仅报告。

### [RAGTruth 增加可重判的例外标签](https://arxiv.org/html/2401.00396v2)

[原榜 Replacement #337](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item337)，精确 `2401.00396v2`，对读[前版](https://arxiv.org/html/2401.00396v1)。§3.4、§4.1/App.C/Table 10。v1 已讨论空信息误读，也已有幻觉 span、错误拒答的区别、来源/response heatmap 和 sample-two 对照。v2 新显式标注 implicit_true 与 due_to_null，拆开“源证没有支持”“世界已有事实”“null 被当 false”，保按实际评估目标重计与局部统计。源表未知值和真假布尔不能互换，模型标注/人工流程及新实验分母不授一般事实正确或 100% RAG 去幻觉。仅报告。

### [DRND 增加奖励形状的分项测量](https://arxiv.org/html/2401.09750v3)

[原榜 Replacement #344](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item344)，精确 `2401.09750v3`，对读[前版](https://arxiv.org/html/2401.09750v2)。§§4.2–4.5/5.1 Tables 1–2。v2 已有目标网络分布、早期熵和 pseudo-count 两项。v3 增 KL 对 uniform 与访问计数的 1/√n 参照，分别测早期 b1 与训练后 b2 的偏差，不由热图单断奖励更准。仅普通模拟和已给访问分布；模拟环境回报、估计成本、分布外偏离均另验，保版本 v4 不回填。仅报告。

### [GeoEval 增外部常数这一评价切片](https://arxiv.org/html/2402.10104v2)

[原榜 Replacement #359](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item359)，精确 `2402.10104v2`，对读[前版](https://arxiv.org/html/2402.10104v1)。§4.3/Fig.3。v1 已有图像文字备份同 300 样本有图说明对照。v2 新将需用外部数学常数与不需常数的人口按启发式分组，报告不同模型差异，包括 WizardMath-7B-V1.1 的局部相近表现；没有在相同几何问题中只开关常数，知识/题难和判分仍混杂，不能反推训练因果。仅报告。

### [Counting-Stars 分离长文提取与排序](https://arxiv.org/html/2403.11802v3)

[原榜 Replacement #377](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item377)，精确 `2403.11802v3`，对读[前版](https://arxiv.org/html/2403.11802v2)。§§2.1–2.3、3.1–3.3/Tables 1–6。v2 已按多个位置散布 evidence，在英文/中文使用两个模型的长窗口。v3 明确分 list acquisition／排序 reasoning 与单条跨度、扩展新模型和一些长度/位置切片，挖出较短上下文变差的局部反例。排序和复述条件及模型窗口各异，不能用长文平均通过率或榜位推超窗可靠，也不增加任何暂停来源材料。仅报告。

### [用分别定义的 OOD 人口调监控器并留 ID 门](https://arxiv.org/html/2405.10350v1)

[原榜 New #3](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item3)，精确 `2405.10350v1`。§§3.1/3.3–3.5/4、Fig.2/Table 1。固定网络与 in-distribution 数据，对选定 OOD 类别调模板参数和适用的判定阈值；一个示例用 ID 接受下界限制模糊 OOD 检出，默认 AUROC 不经过优化，Box 无单阈值不可并入同指标。有限模型和合成变换揭示不同监控器优势切片，不能推向未见 OOD、生产 SLO 或更弱用户保障。评估人口、调参分割及网络规模绑定，仅报告。

### [导航拓扑记忆和示例检索有不同状态职责](https://arxiv.org/html/2405.10620v1)

[原榜 New #110](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item110)，精确 `2405.10620v1`。§§3.3–3.4/5.2、Figs.3–4、Tables 2–3。地图显式含访问过及当前可达相邻节点，节点记录观察信息；另一接口从已见经验挑决策示例。原始100条 REVERIE Validation Unseen 的提示/地图消融及 R2R 模拟按环境分开，地图标注错误、caption、检索额外成本均需计，不授真机控制或外部权限。仅报告。

### [扩散去噪预测与待学习的数据一致性残差分开](https://arxiv.org/html/2405.10748v1)

[原榜 New #160](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item160)，精确 `2405.10748v1`。§§3.1–3.2/4–5、Algs.1–2/Tables 1–3。固定扩散噪声预测器，另训残差网络以观测试样、当前干净图像估计与时步修正后再生成前一步，任务算子和噪声设定隐含于受控训练分布。图像超分、去模糊和 JPEG 恢复按作者各自的输入与评价条件分开，复原真实性与观测满足是两个对象，也不能把 learned residual 当精确约束投影或任意分辨率的五步可达。仅报告。

### [共享 actor/critic 并行消费两类教师与学生观测](https://arxiv.org/html/2405.10830v1)

[原榜 New #184](https://web.archive.org/web/20240520012439id_/https://arxiv.org/list/cs/new#item184)，精确 `2405.10830v1`。§§II-B/C/III/V、Fig.2/Alg.1/Tables V–VI。并行的两组同用 actor/critic，教师的 privileged encoder 与学生 proprioceptive generator 分别提供 latent，训练另校对估计、策略和状态预测。分报两阶段/estimator 比较、IsaacGym 受控量测与作者实体展示，原文有限良性 locomotion 不授实机安全、迁移或自然环境普适。仅报告。

## 5. 缺口与下一步

本窗终态保留项如下。它们不用于正面证据、Books 或无遗漏断言。出现各项指定材料时只定点重开相应范围。

- 腾讯混元全源及已明确停止的身份、会议入口继续停用。只接受具体恢复授权或具名授权原件，不对已停的 Google OpenReview 换路。
- Seed 可读取研究 47/52、博客 2/31，目录未返回的切片需要带日期的同期官方可读页或精确作者原件。只重开缺失切片。MiniMax 的双语新闻与技术入口未提供目标期正文和日期，需要同期官方技术页、发布事件或可绑定版本，只重开具名材料。
- OpenAI 与 Anthropic 的新闻原目录缺本日精确快照，已按可读相邻回放、官方包和具名原件处理。Google Research 年目录、Meta 当前年/月页可见范围有限；具体历史原件到达时只重查其角色。没有以这些范围支持无其它材料的保证。
- Microsoft Copilot+ PC 官方 JSON-LD 2024-05-20T18:00:37Z 已到北京时间 05-21（报告日 05-22）。CogVLM2 的 HF 公开讨论／卡回放最早可证片段也在北京时间 05-21。两项移交相邻日报，记录见[来源证据](../_sources/daily-20240521/SOURCE_EVIDENCE.md)。

## 6. 复核

复核者：/root/weekly_projects（非作者）

结论：通过

- 独立回读三份当期原榜和窗前 Friday 原榜，复算 New 225、Cross 47、Replacement 203 共 475 个唯一 ID。复核时间窗口、14 个日源实际停点、41 个初始论文事件及4个作者后补论文事件，并逐项核精确版本、原榜编号与正文证据。另用实际团队 README、配置与公开事件校对 CogVLM2。已明确的混元整源和 Google/OpenReview 停止身份保持不访问。
- 对读全部九组入选替换与前版。抽查排除样本包括 N9/N107（只核停止身份）、N26 的固定模型提示/指标、N171 仅 IoT 运维一般路由、C241/C259（范围外）、R291/R401/R405/R418（原版已有 AOT 测量，归属修订，加呈既有搜索／指标曲线或同过滤分析），不将目录全量视为逐篇证据。发现的 Monitizer、MC-GPT、Deep Data Consistency、并行师生四项有实质测试差额，已由独立于本复核的 /root 补入并实际回读；处置仅报告。仍缺的原件限定在 §5，对完成态不作额外覆盖。
- Ch45 已按 /root PRE 对精确 2405.10637v1 §2.1–2.3、Theorem 1/Fig.2 与相邻书稿通过。实际只新增一段 SF-2024-ARXIV-2405-10637，原 4bd83ae3309e… 至 384d5803f1cb…，暂存对象 bc8b61d6cc2aa49b42e8bc162303fe19cd09c763 未变。/root 独立回读实际 L1192 和前后差分，POST 通过。Mixed KV 和 MixAttention 邻段保全，额外的跨 token 迭代与训练近似边界都在。
- 同日指定 Git API 普通配额恢复后实际回读 14 个入口，原榜 ID/角色复算、V3、本地 Markdown 链接及目标 Git 工作树与暂存区空白检查通过。
