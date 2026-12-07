# Daily Research — 2025-08-16

**规范：** V3
**窗口：** 2025-08-15 ～ 2025-08-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T18:34:58+08:00

## 1. 结论

恢复 08-15 BJT 的官方 arXiv 原公告，实际 794 个唯一 ID，分 458 New、47 Cross、289 Replacement。16 个家族：11 个新论文事件、3 个重要修订、1 个会话状态试验、1 个离线转换工具。首十项和后六项必要证据均已独核。Books 为 5 项已有覆盖、10 项仅报告、1 项 Ch20 整合并通过实际 POST。日频来源已处理到可证范围或本窗终态保留，arXiv 有界补查已落盘；日级独立复核通过，结论不延伸至不可恢复的历史子流。

## 2. 来源覆盖

[机构原件、窗边界及代码查询](../_sources/daily-20250816/SOURCE_PASS.md)分别留证，搜索入口不计正式命中。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 08-10 BJT](https://web.archive.org/web/20250809205136id_/https://openai.com/research/index/)和[08-18 BJT](https://web.archive.org/web/20250818015346id_/https://openai.com/research/index/)九个文章标题/日期对一致，最新标 08-07；[08-15 日内 Research 根页](https://web.archive.org/web/20250815043721id_/https://openai.com/research/)不是同一索引 | 已检查 | 限两侧同入口可见切片及 08-15 产品说明，不签其它目录；日内根页不冒充完整 Index |
| SRC-ANTHROPIC | 08-15 [会话终止试验](https://www.anthropic.com/research/end-subset-conversations)官方原件；两次日内及一次后侧 Research 真实回放 | 已检查 | 限官方切片和具名原件，首页未列不否定实际文章 |
| SRC-GOOGLE-AI | Research Blog 八月数据 08-14/20 夹窗；[DeepMind Publications 08-21 回放](https://web.archive.org/web/20250821122417id_/https://deepmind.google/research/publications/)首屏 20 个日期卡，最新仍为 08-01 同家族视觉意图稿；Google Research 前探针返回 08-20 Publications | 受阻 | Blog 和所见日期卡已核，缺可定界 08-15 的学术列表或具名公开原件 |
| SRC-META-AI | [工程 AI Research 08-11](https://web.archive.org/web/20250811055428id_/https://engineering.fb.com/category/ai-research/)与[08-24 BJT](https://web.archive.org/web/20250823225400id_/https://engineering.fb.com/category/ai-research/)所见主列表日期相同，最新 08-04；FAIR Publications 回放最近结果指向 2026 | 受阻 | 工程切片已核，仍缺 FAIR 同期正式日期目录或具名研究原件 |
| SRC-QWEN | 官方博客首面 08-04 Qwen-Image 与 08-19 Qwen-Image-Edit 前后夹窗 | 已检查 | 限当前官网博客切片，不推其它制品 |
| SRC-DEEPSEEK | 官方 Research/API News，08-21 V3.1 窗外；R1 与 V3 默认分支定界提交无记录 | 已检查 | 限所查编辑流与两具名仓，不推未列渠道 |
| SRC-MOONSHOT | Kimi Platform Blog 08-22/08-01 夹窗；Kimi-K2 默认分支当窗无记录；OpenCUA 当版本单列 | 已检查 | 限博客和具名代码入口，OpenCUA 实际差额另处理 |
| SRC-TENCENT-HUNYUAN | 用户指定所有渠道停止，不访问 | 受阻 | 仅用户明确解除后重开 |
| SRC-ZAI | 中文 Research、发布说明、GLM-V 默认分支和官方模型卡；08-11 模型与本档 v4 修订分开。补英文同站 Research/Blog 两处归档探针，分别为空和 2024-01 | 受阻 | 已核的本日 v4 独立保留；其余需可定日的 Research 列表或技术原帖 |
| SRC-BYTEDANCE-SEED | 英文论文/博客流各实取 18 条并跨日期边界；VeOmni 同窗两项 doc 标题 | 受阻 | 两个具体 diff 的 API 明示限额，不从标题冒称已核变更 |
| SRC-BAIDU-ERNIE | 官方 Blog/Research 跨窗条目与 ERNIE 默认分支 12 行；#1142 以已核离线资产转换为限，另见 #1141 合入与 NF4 标题 | 受阻 | #1141 缺可独立核的具体适配差额，NF4 精确 commit API 限额，均不作正证 |
| SRC-XIAOMI-MIMO | 官网论文 MiMo-VL 06-04 / MiMo-Audio 09-19 夹窗，MiMo 当前默认分支无当窗记录 | 已检查 | 限具名官方论文和仓库查询 |
| SRC-MINIMAX | 英文 [News p6](https://www.minimax.io/nezha/en/news?page=6) 跨 08-11→22；[中文 News p6](https://www.minimax.io/nezha/zh/news?page=6) 跨 08-07→30，均为 BJT 日期切片。M1 默认分支同窗查询无记录；技术 Blog 和 Agent Tech 历史探针未得同窗原件 | 受阻 | News 只签这两个实际日期切片；技术 Blog/Agent Tech 须 08-15 历史目录或具名技术稿 |
| SRC-ARXIV | 当期原公告及双侧正控；[三栏有界收口](../_sources/daily-20250816/SOURCE_PASS.md#arxiv-有界收口)复核普通代表、期刊撤稿措辞、两对非技术版本差和三项重要修订 | 已检查 | 限合同主题与已列有界补检，不声称全学科逐篇或全版本比较；辅助 Advanced Search 400 不作零命中 |

## 3. 候选与判断

首批按[独立准入回执](../_sources/daily-20250816/INDEPENDENT_ENTRY_20261123.md)采用；#613/#748 只收本档新增证据。后六项按[独立后批准入](../_sources/daily-20250816/INDEPENDENT_EVIDENCE_20261123.md#同日五项后批准入)采用。独立证据、写后复核及整日验收见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CFG 约束的乱序填空](https://arxiv.org/html/2508.10111v1#S3) | 2025-08-15 | 用多个固定片段和缺口构造补全空间，与目标 CFG 交集判可行；不等固定 token 预算内可完成；2+2+2=6 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20 实段](../../../../books/part-02-model/20-sampling.md#L788) 已过[独立 POST](../_sources/daily-20250816/INDEPENDENT_EVIDENCE_20261123.md#cfg-实际-post-与三处点修通过) |
| [Nested-ReFT](https://arxiv.org/html/2508.10123v1) | 2025-08-15 | 从旧策略随机跳层产生训练 rollout，分别处理架构引入的离策略偏移与采样成本；2+2+2=6 | 标准完成 | 仅报告：Ch31 已约束行为策略支持、状态和校正；本项不授实际训练无偏或速度保证 |
| [FMwork](https://arxiv.org/html/2508.10251v1#S4) | 2025-08-15 | 把扫描配置的实验成本与对密网格的近似误差分开估计；2+2+2=6 | 标准完成 | 仅报告：Ch66 保留测量人口与运行配置；有限的插值对照不立默认取点或误差规格 |
| [XQuant](https://arxiv.org/html/2508.10395v1#S3) | 2025-08-15 | 量化持久化投影前状态而非直接量化 K/V，按需重建并区分 MHA/GQA 边界；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) 已分投影前状态、重建、消费和回退 |
| [Video-BLADE](https://arxiv.org/html/2508.10774v1#S3.SS4) | 2025-08-15 | 将动态稀疏前向纳入少步学生的轨迹蒸馏，分开同少步与全步基线；2+2+2=6 | 标准完成 | 仅报告：Ch24 保每步工作与生成步数分账；实验未独立隔离同一种稀疏配置的联训作用 |
| [GLM-4.5V 评测 v4](https://arxiv.org/html/2507.01006v4#S6.SS1) | 2025-08-15 | 重要修订：补视频后端、输入预算和部分评价标记/协议，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-还必须覆盖测量路径工作负载与规范目标) 负责版本和评价口径；不移写旧 Ch33 |
| [Anthropic 会话终止试验](https://www.anthropic.com/research/end-subset-conversations) | 2025-08-15 | 明确消费者 UI 的终止作用域与从早消息另开分支，不等全账号停止；2+1+2=5 | 标准完成 | 仅报告：保消费者产品边界，不拟通用运行权限、触发策略或安全有效性 |
| [ERNIE #1142](https://github.com/PaddlePaddle/ERNIE/pull/1142) | 2025-08-15 | 合入读取源并行分片并重组离线权重产物的脚本，目标 MP 选择不等任意拓扑恢复；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#格式转换与在线交接让目标消费者接收到同一候选) 已分转换、装载验收和完整恢复 |
| [BitDecoding v2](https://arxiv.org/html/2503.18773v2) | 2025-08-15 | 重要修订：新增同 4 warp 的正确性与局部开销对照，不重复评分 | 深入完成 | 仅报告：实现特定正确性反证，非新协作机制或通用内核开销 |
| [OpenCUA v2](https://arxiv.org/html/2508.09123v2) | 2025-08-15 | 重要修订：纠正 Table 9 平台接收的标注上传人口（最终质量核验前），不重复评分 | 深入完成 | 仅报告：人口纠正不推实际最终训练样本量、重跑或效果变化 |
| [For-Value](https://arxiv.org/html/2508.10180v1#S4) | 2025-08-15 | 前向末层表征与误差对齐替代逐样本反向估值；2+1+2=5 | 标准完成 | 仅报告：[Ch27](../../../../books/part-04-training-system/27-data.md#L533) 的候选打分与训练效用分离不变，初版只实测代理标签 |
| [ReconVLA](https://arxiv.org/html/2508.10333v1#S3.SS2) | 2025-08-15 | 动作监督并列目标区域重建，改变视觉辅助目标；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L486) 已分注视先验、训练辅助与部署观察 |
| [LeanRAG](https://arxiv.org/html/2508.10391v1#Sx4) | 2025-08-15 | 从细粒度实体向共同祖先收路径并补高层关系，最后仍交原块；2+2+2=6 | 标准完成 | 仅报告：[Ch76](../../../../books/part-07-agent/76-rag.md#L1952) 不把合成关系当证据；局部评价不支撑固定跨簇路径为默认 |
| [CorrectNav](https://arxiv.org/html/2508.10416v1#Sx3.SSx4) | 2025-08-15 | 用训练集自身偏离轨迹造纠偏动作及感知监督，保留旧示教；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L110) 已分离线特权纠偏监督和部署观察 |
| [Pass@k Training](https://arxiv.org/html/2508.10751v1#S4.SS2.SSS3) | 2025-08-15 | 按题的受测采样熵分配两种优势信号，不重记既有目标；2+1+2=5 | 标准完成 | 仅报告：[Ch33](../../../../books/part-04-training-system/33-grpo.md#L1107) 保单答与固定预算覆盖分账，不立熵分位默认值 |
| [MS-GRPO](https://arxiv.org/html/2508.10839v1#Sx3) | 2025-08-15 | 逐步消费回合共享优势，并另挑大绝对优势回合更新；2+1+2=5 | 标准完成 | 仅报告：[Ch33](../../../../books/part-04-training-system/33-grpo.md#L1047) 已区分整回合广播与逐步信用，良性游戏对照不证明二者因果 |

## 4. 证据与知识整合

### [CFG 约束的乱序填空](https://arxiv.org/html/2508.10111v1#S3)

New #67。v1 §3/Fig. 1–2 对每个位置的插入提案检查：固定片段与多个自由缺口的补全语言可由正则自动机表示，再与目标 CFG 取交集。采用的是保持可扩展性而非对生成文本事后打分；附 A 说明实现用任意长填充作超集，剩余 mask 或总 token 不足仍会失败，另用语法找补全也不保模型采样。§4.3 Table 2 的 Dream 7B JSON 三臂（原始／仅约束／另补全），语法通过 22.4/44.9/100.0%，内容正确却是 7.4/11.4/14.3%；受测均 32 步、窗口 256 token，报告中位完成开销约 30%，提前放弃不能算成功样本更快。只取通用语法约束与 JSON 对照。Ch20 原有前缀可行和预算完成论点不变；新增多个固定片段同时约束的[实际段落](../../../../books/part-02-model/20-sampling.md#L788)及唯一精确版本标记，经[独立逐字 PRE 和实际 POST](../_sources/daily-20250816/INDEPENDENT_EVIDENCE_20261123.md)均通过。

### [Nested-ReFT](https://arxiv.org/html/2508.10123v1)

New #72。v1 框架与分析节从旧策略按梯度步构造跳层 rollout policy，目标更新仍使用完整模型；基础重要性权重、权重设为 1 和截断的 Retrace 变体不是同一个估计量。论文的有界权重/探索假设及集合推导不自动覆盖固定长输出、任意前缀状态分布或实际近似；跳层数量公式印作 `min(1, ceil(...))`，与 Table 1 的 1/3/4 层冲突，只以实测表配置解释。实验是 Qwen2.5-Math 1.5B/7B、固定 256 token rollout 和 99 梯度步；报告实测训练 token/s 和运行时间趋势，不能折成等质量收敛成本。Table 2 7B/SVAMP 最差差值为 −0.070、即 7 个百分点，与正文“最多 ±2.6 点”冲突；Retrace 较稳不等无偏。Ch31 的行为策略、状态和支持资格已写明，保本算例反侧，不采用精确新公式或生产训练加速保证。

### [FMwork](https://arxiv.org/html/2508.10251v1#S4)

New #133。v1 §§III/IV-B 与 Fig. 2 对的是已实际扫过的参考网格：Llama 3.1 8B BF16、单 H100、vLLM 0.7.2 eager，batch 1–128 每档实测，再取子集插补，不代表未扫的系统空间。固定输入 1024 和 batch 八个 2 的幂时，输出 128 的 ITL 平均差为 3.4%；过短输出仍需另核，配置误差分位不是请求尾延迟或最大差。全部输入档同八点子集，对比输出 1024→128 的扫描耗时 3483→1301 秒（约 2.7 倍），短档误差 4.5%，不与单输入的 3.4% 拼为一个工况。原 §III 的差额式还有符号/汇总口径，不能把图格当严格全网格误差上界；以实测保留点、额外边界对照和真实流量成本验收。Ch66 已要求分开配置、分项测量和对照人口，本项仅报告。

### [XQuant](https://arxiv.org/html/2508.10395v1#S3)

New #211。v1 §§3.1–3.4 以归一化后的层输入为状态，按该层投影重物化 K/V；CL 变体量化相对上层已重建输入的差分，依赖首层和累计状态。MHA 的投影前宽度小于合计 K/V，不可直接推广 GQA；GQA 的基本变体用 K、V 各自的投影子空间，CL 用联合投影的差分，仍须正确恢复其消费对象，不能称复原全部原激活。Tables 1–2：Llama-2-7B-Chat，XQuant-4bit 的估算缓存预算 0.13、LongBench 均分 37.5，对 KIVI*-4bit 的 0.27/37.1；XQuant-3bit 则为 0.10/32.8。同表 GQA 的 Llama-3.1-8B-Instruct 在 4bit 两方案都是 0.27，并非省一半。Table 4 的 CL 更低位另保首三层较高精度，不和同位宽全层情况混算。§3.4 的 H100 分析是峰值和重叠假设，不是服务台架；重投影、位置旋转、还原临时量和累加器读写都要结算。Ch45 已有 residual stream 重建、状态身份与 exact fallback，保本例不重复写。

### [Video-BLADE](https://arxiv.org/html/2508.10774v1#S3.SS4)

New #404。v1 §§3.3–3.4 让稀疏学生用实际内容相关块掩码产生蒸馏轨迹，教师供目标；ASA_GT 另有池化 K/V 支路，不和无训练 ASA 合算。§4 Table 2 在 Wan2.1-1.3B/H20，同为 8 步时 FA2 与本文是 36.11 对 24.00 秒全流程（约 1.50 倍），73.25 对 22.21 ms 是 attention 核；14.10 倍对 50 步基线。Table 1 同 8 步 Wan 总质量 0.580→0.570（CogVideoX 则提高）；Table 3 的无训练 ASA 是另一支路，前两步保 FA2，不隔离同一种 ASA_GT 的联训因果。训练用了 10,000 个增强文本条件、教师及 8×A800（80GB），并非无训练成本。Ch24 的迭代步数、每步代价、实际生成及质量分项不变，具体联训和反侧留报告。

### [GLM-4.5V 评测 v4](https://arxiv.org/html/2507.01006v4#S6.SS1)

Replacement #672。对读[v3 §6.1/表 2](https://arxiv.org/html/2507.01006v3#S6.SS1)和 v4 同段：v3 写 vLLM 及视频输入 30,000，v4 写大部分 vLLM、视频用 SGLang 及 48,000；图像 6,144 与输出 8,192 未改。表 2 VideoMME 无字幕的已列 68.2/74.3/74.6 两版本一样；GeoBench 的 72.9 在 v4 增了作者复测标记。成功请求门槛 95% 与生成/API 失败样本丢出得分分母是两版已写，不冒充新变化，也不把条件分数当全请求成功率。附 B 只采新增评分协议是否明确，不取 GUI 执行指令或例子。显式后端/预算变化值得按重要评测修订留档；没有逐行运行证据，不认重跑、backend 因果或 08-15 权重首发。Ch66 已有评价工作负载与执行版本身份，不改旧 Ch33。

### [Anthropic 会话终止试验](https://www.anthropic.com/research/end-subset-conversations)

SRC-ANTHROPIC，08-15 官方披露，只取消费者 UI 对 Opus 4/4.1 的操作结果。结束的聊天不能追加新消息，其它同一账号聊天不受影响，可以开新聊天，也可以编辑历史消息另开分支；后者不等原聊天恢复追加，也没有为恢复工具和外部状态承诺。只核这些明确边界，不核触发策略、例子、实施方法、API 或模型能力，不给有效性因果。Ch81 的持久状态、分支及外部提交合同不由此产品试验改写。

### [ERNIE #1142](https://github.com/PaddlePaddle/ERNIE/pull/1142)

SRC-BAIDU-ERNIE。官方 PR 08-15 03:31:54 UTC 创建、06:56:03 UTC 合入；[合入制品 `e0cc64c`](https://github.com/PaddlePaddle/ERNIE/commit/e0cc64c07126e7deb85b5d51bc42cc4eea98dafd)新增 `merge_sharding_ep.py`，将受支持的 sharding 与 EP 分片重组为供后续装载的离线模型资产；PR 披露目标 MP 配置。只认该版本转换工具，不认任意并行拓扑、优化器状态或完整续训，不把合入当发行版。未运行转换或装载测试，未验证目标资产的数值等价。Ch35 已覆盖权重格式转换、目标消费者验收和训练状态恢复分离。

### [BitDecoding v2](https://arxiv.org/html/2503.18773v2)

Replacement #613。[v1](https://arxiv.org/html/2503.18773v1)已有 Multi-warps Cooperative Softmax（Alg. 3），本档新增的是 v2 Table III 可比反侧。4 个 warp 不协同为 0.610 ms、判无效，协同为 0.613 ms、判有效；1 warp、无协同为 3.746 ms 且有效，是另一执行宽度。局部 `0.003 ms` 是同 4 warp 对照的差，不把无效快臂当速度基线，也不外推其它 GPU、形状和分块；核理论与对照，不复现。v2 的叙述改写不足以认全新协同机制，Ch14/49 不由单表改写算子/内核合同。仅报告。

### [OpenCUA v2](https://arxiv.org/html/2508.09123v2)

Replacement #748。[v1](https://arxiv.org/html/2508.09123v1)→v2 Table 9 实际修的是 `Accepted Uploads`，即平台已接收的标注上传，表注所说的是后期核验之前：Company4 3,000→5,000，合计 22,095→24,095，标注者仍 634（Company4 仍 30）。这改变平台接收人口的来源比例，不等后期质量核验通过、有效轨迹、训练投入或测评结论重跑；邻段的约 22K 成本叙述仍在，不拿新总量回算单位成本。只留本档人口纠正，不采用任务操作步骤，也不从一个表项改写 Ch27 的数据验收合同。仅报告。

### [For-Value](https://arxiv.org/html/2508.10180v1#S4)

New #101。v1 §§4.1–4.2/Eq. 1 把末层隐藏表征的匹配和词表预测误差的匹配合成评分，批内词表截取另是近似；理论用无约束特征且训练输入不同于估值输入，不能给任意同输入/标签或实际优化器的删点重训签真实影响。§5 与附录的主检索任务以同类为伪正例，错标为受控 50% 翻标；Table 2 同 Qwen2.5-VL-3B 的错标 AUC 为 For-Value 0.885、HyperINF 0.770，而 Llama-3.2-11B 视觉版是 0.995 对约 1.000。未给按筛选结果重训的配平下游效用；复杂度与实测分开，32B/72B 前向用了四张 A100，部分梯度基线只取十分之一验证集外推，不能当同算力整链实测。Ch27 的已验梯度代理与独立训练回归保留；仅报告这份低成本前向提案。

### [ReconVLA](https://arxiv.org/html/2508.10333v1#S3.SS2)

New #175。v1 §§3.2–3.3 是动作损失之外的重建监督：目标区域来自离线图像/动作数据的标注和检测代理，不代表部署观测了人眼视线，也不从热图读出认证动作因果。CALVIN ABC→D [Table 2](https://arxiv.org/html/2508.10333v1#S4.T2) 不另预训的三臂：无重建、全图重建、目标区域重建，五连成功分别为 49.0/46.5/58.2%，平均连续完成 3.36/3.42/3.85；全图重建有反退，预训另把目标区域臂推至 64.1%/3.95，不能全归辅助目标。预训用超 10 万轨迹、200 万样本，标注、解码和联合优化计费，未测配平训练总费。Ch26 已区分训练注视代理和在线观察，保 action-only 基线；本项不采用真机操作或安全结论。

### [LeanRAG](https://arxiv.org/html/2508.10391v1#Sx4)

New #209。v1 §§4–5 从实体向共享祖先回收路径，并把真正有下层跨簇关系的聚合节点补成高层边；同时回传原证据块，路径不是事实认证。Table 2 去掉返回的关系路径，完整方案的 CS Overall 判胜 58.5 对 41.5，Mix 为 53.8 对 46.2；这不是独立测边的构造质量、固定证据 token 的因果或人评正确率。作者用 Qwen3-14B-Instruct 复做基线，以返回 token 数估冗余，图 3 平均少 46% 不是整链少 46%；层级建索引、生成聚合边、域别检索设定和原块都计费。Table 3 去原块的 Legal Overall 数字反向且下箭头与数字冲突，不采该格作统一降幅。Ch76 保索引导航、预算与原证据真值分责；此处只报告限定的检索/评价差额。

### [CorrectNav](https://arxiv.org/html/2508.10416v1#Sx3.SSx4)

New #223。v1 §§3–4 用训练 split 的位置与参考轨迹辨别偏离，回采失败分布并形成纠偏动作及感知目标；偏离前历史提供条件，监督只落修正段，再混原有示教，非部署新增 oracle；只取训练证据和模拟评价。首轮 [Table 2](https://arxiv.org/html/2508.10416v1#Sx4.T2) 的 R2R-CE Val-Unseen 成功率 63.0%，移除纠偏轨迹、关键帧感知或采样策略分别是 59.2/60.1/60.0%；评的是整条导航结果，不是已偏航子集的条件恢复率。移除改变可用监督及其分布，缺配平样本/总预算来认证单因果；重采轨迹、参考信息生成标签和每轮训练都付费。Ch26 已明确训练特权监督与部署分离，不改章，不取真机控制或安全。

### [Pass@k Training](https://arxiv.org/html/2508.10751v1#S4.SS2.SSS3)

New #397。采用差额只在 §4.2.3：按每道题已采响应的平均策略熵排行，上半用 Pass@1 侧优势、下半用 Pass@K 侧优势，不是将熵直接作增益；既有 [Tang et al.](https://arxiv.org/abs/2503.19595v1) 和 [RSPO](https://arxiv.org/abs/2508.01174v1) 的训练目标不重复收。实读 Fig. 13 两个图例均只有自适应和固定 Pass@K，后段 Enigmata Pass@1 与 Pass@K 各自曲线较高；不能把正文所称也胜固定 Pass@1 记作同图证据，图没有随机等配混合来分离熵路由收益。相同训练步不等 token/端到端成本，熵也不是可验证难度、真实探索或多样性。保持 Ch33 固定生成预算下的正确率/覆盖分账，只留此分组对照。

### [MS-GRPO](https://arxiv.org/html/2508.10839v1#Sx3)

New #430。v1 §3/Eqs. 1–5 先由全回合复合回报（环境奖励加 shaping）在组内标准化，再向这个回合的各步生成 token 广播同一优势；另一路按绝对优势改变哪些回合参与更新，选后用子组再标准化。作用在不同环节，不宣称逐步信用已识别。在良性模拟小游戏，§5 Table 1/Fig. 1 是 8 次训练、各评同一组 50 回合，原版 Snake 环境奖励均值 −2.607→−1.487，但另一规则切片 −3.298→−3.508；不是独立测试机制。Fig. 3 固定生成 100 比更新 25/100 的约 3.5 倍墙钟差只在作者训练台架，混着是否筛选、更新量和归一人口，并无同样本量的等概率控制签绝对值偏置。Ch33 的整体广播、过程信用和训练分布不混用；仅报告这组良性模拟估计，不取游戏执行或复现。

## 5. 缺口与下一步

**本窗无尚可继续的具名待办。** 来源停点与三栏抽样已作独立日级复核。

**本窗终态保留项。** 下列证据出现后按各条定点重开条件处理。它们不用于正面证据、不进入 Books、不支持无遗漏断言；已独核的 GLM v4、ERNIE #1142 等窄命题仍各自成立。

- Google Research 和 DeepMind：需要能界定 08-15 BJT 的学术目录或具名可定日的技术披露；博客、08-20/21 近档和当前目录不能替代。
- Meta FAIR、Z.ai、MiniMax：分别需要 FAIR 学术目录或当日具名技术稿、Z.ai Research 同窗切片或具名原帖、MiniMax 中英技术 Blog/Agent Tech 当窗目录或原帖。工程或 News 的已查切片不能跨入口补签。
- Seed VeOmni `f5fe025349` / `635464c606`：需要可正常读取的固定文档改动；摘要标题不证内容，同一限额入口不重试。
- ERNIE #1141、NF4 `4198e38829`：需可核固定 patch 或官方变更说明才判断适配/精度语义；不同于已通过的 #1142 窄证据，不据标题、合入戳推训练支持。
- 腾讯混元：所有入口未访问；仅用户明确解除停查才重开。

## 6. 复核

复核者：主会话（非作者；独立准入、逐项 Evidence/Books、Ch20 实际 POST、抽样及日级）
结论：通过

[独立准入](../_sources/daily-20250816/INDEPENDENT_ENTRY_20261123.md)、[逐项证据与实际 POST](../_sources/daily-20250816/INDEPENDENT_EVIDENCE_20261123.md)及[整日复核](../_sources/daily-20250816/INDEPENDENT_DAY_20261123.md)分别保存实际范围。保留三处局部点修、仅条件成立的收益，以及上述外部缺口；结构与一致性校验通过。
