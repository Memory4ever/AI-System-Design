# Daily Research — 2023-12-22

**规范：** V3
**窗口：** 2023-12-21 ～ 2023-12-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T00:08:00+08:00

## 1. 结论

本窗已审 31 个新入报告的家族和两项重要修订，均有分批独立回执。GR-1 与 PowerInfer 同核心在窗前已公开，不重计首发。已整合并独立写后复核 StreamDiffusion 的跨阶段帧 batching 与 DMD 的视场条件；其它新增对照不另写 Books。日级独立复核通过，外部来源限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 到末、近右界历史 Research 实页与官方域窗内检索 | 已检查 | 仅上述可复查入口，不代产品更新 |
| SRC-ANTHROPIC | 现行 Research 与 12-20 旧 Index 实页 | 受阻 | 旧快照早于本窗，需本窗研究目录或具名原告 |
| SRC-GOOGLE-AI | 月 Blog、DeepMind Pub 7–8 页、[当窗 Pubs 实回放](https://web.archive.org/web/20231221135257id_/https://research.google/pubs/)第一页 15 项；DMD 机构目录与 arXiv 分日期 | 受阻 | 第一页及会刊级字段不是同期全目录或首公开时钟 |
| SRC-META-AI | 当前 Blog 第 9 页、指定旧 Research/Blog 200 空 CDX | 受阻 | 缺同期 FAIR Research 目录 |
| SRC-QWEN | 官方历史 News、主支日期切片及 #840 精确差分 | 已检查 | 两份 README 的版本/命令指导，无新机制 |
| SRC-DEEPSEEK | LLM 与 Coder 两个官方主支日切均实见无提交 | 已检查 | 仅这两个项目及已验披露范围 |
| SRC-MOONSHOT | 官方平台 Blog 尾到 2024-05；早期站仓和 Cookbook 指定日切 200 空 | 受阻 | 缺同期可读研究目录或技术原件 |
| SRC-TENCENT-HUNYUAN | 按既有暂停，未访问 | 受阻 | 不用于本窗无命中判断 |
| SRC-ZAI | 当前 Research 无 2023；ChatGLM3 具名主支、三工件日切，CogVLM 当窗两个补丁只改中英文文档入口 | 受阻 | 分支/工件不代历史 Research；导航不作 CogAgent 再发布 |
| SRC-BYTEDANCE-SEED | 2023 论文与博客 US/CN 四路，逐条核 US 论文日期 | 受阻 | 12 声明、11 实有，CN 和博客缺历史明细 |
| SRC-BAIDU-ERNIE | 现行博客、旧路由 CDX、develop 日切、千帆 12-21 原日志及同期 SDK wheel | 受阻 | 千帆具体结果存储界面已单独核；旧文档完整请求和同期 Research 目录未恢复 |
| SRC-XIAOMI-MIMO | 官方披露 2025-04 首个 MiMo 模型 | 不适用 | 无，限 MiMo |
| SRC-OPENREVIEW | GR-1 具名 ICLR 页面挑战及两 API 403；改以[作者公共事件与确版](../_sources/daily-20231222/SCREENING.md#gr-1-同核心公开定点已闭合)闭合早发 | 已检查 | 只处理该家族日期，不把后来会期或受阻页面当早稿全文 |
| SRC-TENSORRT-LLM | 由 StreamDiffusion 定点查 TensorRT 加速及 NVIDIA TRT-LLM release 时钟 | 已检查 | v0.7.0 实际发布 BJT 12-20，窗外；不把不同产品运行时当同版本 |
| SRC-MINIMAX | 现 Research、旧入口的空 CDX、发行人里程碑 | 受阻 | 无可核同期技术原件，版本序列不代具体公开日 |
| SRC-ARXIV | [当日原件、发现范围和补筛](../_sources/daily-20231222/SCREENING.md)；630 榜位、851 个登记各作有界发现；含独立核验的 #131 防御证据 | 已检查 | 只覆盖约定主题，不把宽榜当逐篇审阅 |

## 3. 候选与判断

以下为已推进的家族，后续筛选与历史缺口分列 §5。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [StreamDiffusion v1](https://arxiv.org/pdf/2312.12491v1) | 2023-12-21 | 把不同输入帧的去噪阶段合入执行 batch，吞吐与帧等待须独立验证；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 服务队列](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-serving-不能直接复用-ar-token-queue) |
| [Frontier distributed training v1](https://arxiv.org/pdf/2312.12705v1) | 2023-12-21 | 在具名拓扑把 TP、PP、分片 DP 的可行组合与短迭代测量绑定；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理) |
| [Lookahead v1](https://arxiv.org/pdf/2312.12728v1) | 2023-12-21 | 用检索 trie 构造共享前缀的分支，由目标模型核验后提交；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 检索草稿](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-lexical-reuse-到-verifier-state-semantic-retrieval) |
| [DMD v1](https://arxiv.org/pdf/2312.13252v1) | 2023-12-21 | 给度量深度 diffusion 显式相机 FOV 条件并增加训练视野覆盖；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 射线与几何](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#射线场景网格与几何注入) |
| [Sequential Function ICL v1](https://arxiv.org/pdf/2312.12655v1) | 2023-12-21 | 受控 toy 函数与标签扰动暴露无文本顺序学习的限制；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [InstructVideo v1](https://arxiv.org/pdf/2312.12490v1) | 2023-12-21 | 以真实视频加噪编辑代替每次走完整生成轨迹，并限制奖励可见帧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：帧代理与定性时序不证明更一般的轨迹信用分配 |
| [AgentCoder v1](https://arxiv.org/pdf/2312.13010v1) | 2023-12-21 | 比较同一会话混合生成/测试与分责，再以执行反馈作为诊断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 回归门](../../../../books/part-07-agent/81-workflow.md#迭代修复必须重跑完整-invariant而非只验证局部-patch) |
| [Emu2 v1](https://arxiv.org/pdf/2312.13286v1) | 2023-12-21 | 让交错序列由离散文本与连续视觉读出共同支持 in-context 提示，图像输出另解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体版本的一种异质表示接口和局部评价 |
| [千帆 12-21 评价结果存储接口](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) | 2023-12-21 | 创建请求与详情响应显式暴露结果数据的存储类别和位置；1 + 2 + 1 = 4 | 深入完成 | 仅报告：具体 API 版本事实 |
| [Quantized LLM on Smartphones v1](https://arxiv.org/html/2312.12472v1) | 2023-12-21 | 同机不同系统热状态改变单 token 吞吐，低热短测不能代表持续容量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：这组设备的有界测量，不改 Ch56 容量判断 |
| [Adaptive Guidance v1](https://arxiv.org/html/2312.12487v1) | 2023-12-21 | 在条件更新与引导更新对齐后保留求解器步而省去无条件评估；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 DDPM 与引导窗口](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) |
| [Can It Edit? v1](https://arxiv.org/html/2312.12450v1) | 2023-12-21 | 把编辑新增义务与对旧行为的回归检查放入同题比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测代码修改集，不替代 Ch66 的语义与回归分层 |
| [PETAL v1](https://arxiv.org/html/2312.12458v1) | 2023-12-21 | 条件化动态参数与提示专家在同一适配中分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名视觉问答消融，不推出通用 MoE 路由或同成本 |
| [MaskINT v1](https://arxiv.org/html/2312.12468v1) | 2023-12-21 | 先稀疏帧编辑，再在中间结构约束下并行插帧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定短片的运行时间与一致性反侧，不改 Ch24 |
| [Fixed-point Inversion v1](https://arxiv.org/html/2312.12540v1) | 2023-12-21 | 将离散反演残差与实图 VAE 表示不相容分治；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限步重建与编辑证据分开，不变更 Ch24 |
| [ECLIPSE v1](https://arxiv.org/html/2312.12659v1) | 2023-12-21 | 完整视觉教师提供对齐监督，量化少 token 学生的吞吐与质量取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定训练集与编码器，不当作普遍推理倍率 |
| [MCD v1](https://arxiv.org/html/2312.12661v1) | 2023-12-21 | 区分视图增广后的正、负、不确定的跨模态配对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测监督与数据预算，不能证明增广语义已被正确识别 |
| [Turning English-centric LLMs Into Polyglots v1](https://arxiv.org/html/2312.12683v1) | 2023-12-21 | 配比替换试验区分输出语言合规与任务迁移；2 + 2 + 1 = 5 | 标准完成 | 仅报告：固定样本量的语种组合，不写普适阈值 |
| [Few-Shot VLM Adaptation v1](https://arxiv.org/html/2312.12730v1) | 2023-12-21 | 显式核算训练与选优标签，并用零样本初始化作对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限分类协议，Ch66 已分适配和独立回归 |
| [Cached Transformers v1](https://arxiv.org/html/2312.12742v1) | 2023-12-21 | 学习递归固定状态并与本地注意力逐头混合；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Ch22 已分开压缩状态与可重读历史 |
| [Accelerator-driven Data Arrangement v1](https://arxiv.org/html/2312.13000v1) | 2023-12-21 | 根据阵列核宽组织跨层 GEMM 布局，和非 GEMM 访问分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定阵列配置下的布局仿真，不改 Ch49 |
| [DSFormer v1](https://arxiv.org/html/2312.13211v1) | 2023-12-21 | 将稠密基底与半结构稀疏系数联合训练，以任务反侧限定压缩；2 + 2 + 1 = 5 | 标准完成 | 仅报告：未测实机端到端，不签加速或改 Ch49 |
| [ALMANACS v1](https://arxiv.org/html/2312.12747v1) | 2023-12-21 | 用独立预测者度量解释是否提供目标输出的可预测信号；2 + 2 + 1 = 5 | 标准完成 | 仅报告：防御性评测，预测测试不替人评或忠实性 |
| [Turning Dust into Gold v1](https://arxiv.org/html/2312.12832v1) | 2023-12-21 | 将失败结果分给训练参照与另训排序者，不作为正确示范；2 + 2 + 1 = 5 | 标准完成 | 仅报告：有限算题、候选及排序成本分开 |
| [ReMaKE v1](https://arxiv.org/html/2312.13040v1) | 2023-12-21 | 跨语言从外部检索更正材料并给冻结模型，不修改权重；2 + 2 + 1 = 5 | 标准完成 | 仅报告：检索和回答两种验收，未证大库可扩展 |
| [Quantifying Bias in T2I v1](https://arxiv.org/html/2312.13053v1) | 2023-12-21 | 分开代理统计中的分布偏移、漏生成和额外生成；2 + 2 + 1 = 5 | 深入完成 | 仅报告：受控人口下防御测量，不外推无偏或防御保证 |
| [MuLAN v1](https://arxiv.org/html/2312.13236v1) | 2023-12-21 | 在共享端点下改变逐维噪声路径和密度训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小图密度估计不是视觉偏好或成本证明 |
| [All but One v1](https://arxiv.org/html/2312.12807v1) | 2023-12-21 | 分开比较目标抑制和非目标内容保真；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受测防御反侧，不承诺删除或保真 |
| [FedLS v1](https://arxiv.org/html/2312.12863v1) | 2023-12-21 | 将模型新鲜度和请求等待纳入训练、分发与推理的共享预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟客户的版本与排队取舍，不改平台规则 |
| [StableKD v1](https://arxiv.org/pdf/2312.13223v1) | 2023-12-21 | 分块蒸馏可稳短训，再重组恢复真实学生边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉教师与学生的局部对照，不改 Ch29 |
| [ForgetFilter v1](https://arxiv.org/html/2312.12736v1) | 2023-12-21 | 把模型遗忘差异作为训练数据复核信号，另验输出与任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：防御性筛查证据，不证明删除、普适性能或安全 |

本窗重要修订：RippleEdits v2、Data-Juicer v3（精确差异见 §4，均不重复评分，不计首发）。

## 4. 证据与知识整合

### [StreamDiffusion v1](https://arxiv.org/pdf/2312.12491v1)

§3 的 Stream Batch 用同一 U-Net 调用推进多个已到达帧，每帧仍保存自己的去噪阶段，不是让同帧多步互相独立；I/O queue 专门解耦流输入与生成，RCFG 与相似输入跳过是另外的近似。§4 / Fig. 8–9 / Table 3 在 RTX 4090、作者 TensorRT 配置的 4 步 img2img 平均为 26.93 ms，关 stream batch 为 36.54 ms；1 步分别 10.65/10.70 ms。正文 §4.3 将前一个单步数写为 10.98 ms；配对比较取同表行，不混算。拆掉 TRT、tiny VAE 也有单独变化，不能把整管线相对 Diffusers 的倍数归给 batching。原文按 100 张的每图均时衡量，固定尺寸/批大小需要专用引擎，未给生产请求并发、等待分布/TTFT 或完整等质验收；RCFG 定性样本不等于等质。Ch24 已写跨**不同阶段**帧 batching、每帧时钟与稳态/单帧分开验收；[独立写后](../_sources/daily-20231222/BOOKS_POST.md)通过。

### [Frontier distributed training v1](https://arxiv.org/pdf/2312.12705v1)

§IV–V / Table V / Figs. 9、11–13：Frontier 上跨节点逐层 TP all-reduce 带来的频率与代价，令作者将 TP 放在单节点内（1T 工作点 TP 8、PP 64、microbatch 1、global batch 1600、FP16、ZeRO-1、FlashAttention v2、activation checkpointing）。1T 工作点只跑十次迭代，口径为作者单逻辑设备峰值的约 31.96%；弱扩展把 DP 和 global batch 同增，强扩展使用固定 batch 8000，不能互相代替、也不是训练至收敛、完整作业成本或可迁移的最优配置。Inria 档的较早 publication 字段不等于 HAL 正文释放时间，详见来源。覆盖比较：[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)已有按通信频率与拓扑决定 collectives、用可观察 scaling 检查模型并行组合的逻辑；此为当期平台复核，不把确定节点/库的选型升格为普遍规则。

### [Lookahead v1](https://arxiv.org/pdf/2312.12728v1)

§3–5 / Table 4 / App. A：从可检索文本和历史生成提出 trie 分支，共享前缀用树掩码核验，能接受的最长前缀仍由目标模型决定；失败回到目标模型逐步进展，不能把最多退回一 token 当作无检索、树掩码或额外 verifier 费用。A100-SXM 80 GB、batch=1、固定文中评测、五次运行，AntGLM-10B/AntRAG 报 52.4→280.9 token/s（层次树），Llama2-13B/Dolly 34.0→71.7，不能互换以回答数据可复制性的独立因果；App. A batch 2/4 表显示加速随并行压力减小。限制在作者同解码约定下的匹配；不由 greedy 路径外推任意采样分布、长尾或高并发、也不与同名 n-gram Lookahead Decoding 混计。Ch48 已有检索只提案、target 逐 token 拥有提交权并承受树/驻留预算的正文，不另写。

### [DMD v1](https://arxiv.org/pdf/2312.13252v1)

§3–4 / Fig. 6 / Tables 5、7、9、10：用 log-depth 表征共享室内外输出，FOV 作为射线尺度的一项显式条件，用 crop/outpainting 扩覆盖。Table 7 同训练组合的 FOV 增广与 conditioning 是合并干预：DIML Outdoor 的 REL 1.399→0.300，而 NYU 0.074→0.076、部分其他域退步，不能拆出单项增益或宣称处处胜。Table 10 DIML Outdoor 的 FOV 估计误差约 28°；真值换估计后 REL，NK 0.300→1.490，MIX 0.190→1.049，不能给出任意相机的失效阈值。Table 9 的 v/epsilon 步数比较是在另一套无 FOV 增广或条件的设定，不合并成 FOV 加速。场景 prior 并未消除单目几何所有不可辨识性。Ch23 已写标定或估算的条件来源与度量输出资格，视场未知时保留相对深度或 Unknown；[独立写后](../_sources/daily-20231222/BOOKS_POST.md)通过。

### [Sequential Function ICL v1](https://arxiv.org/pdf/2312.12655v1)

§3–6 / Fig. 4：约千万参数 GPT-2 在滑窗构造的非文本 toy 函数上训练，含递归 bias、线性变换、归一化两层 ReLU。§5.4 对归一化 ReLU 的上下文 y 值置换，部分扰动仍余可用示例，更多扰动时误差变大；不证明半数阈值可迁移、处理无标签数据或发现 induction heads。数值稳定性受函数本身影响，未以同模型同语料直接配平自然语言 ICL。此小反例与 [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) 的能力解释相关，但未定位通用机制，留报告。

### [InstructVideo v1](https://arxiv.org/pdf/2312.12490v1)

§§3.2–3.3 / §4 / Figs. 4–5 / T2 / App. D、G：从真实视频加噪后开始编辑，只模拟后段去噪，分段取帧并对弱时序监督衰减；默认 LoRA、20 步 DDIM、16×256×256、4 张 A100、batch 8，反传只过最后一步。Fig. 4 的不同 reward 方法虽均以 D=20 生成，但来自各自最佳 checkpoint；Fig. 5 显示早期直接反传落后而后才提高，且随编辑噪声而变。G 中 50 步训练即使按 20 步生成评价，优化效率仍下降。T2 只有两位评阅者，对 DRaFT 的画质多数为平局，HPSv2 指标、人评和时序一致性不能代签。相对全轨迹方法的 wall time 差异不能独归局部轨迹；[Ch24 的视频奖励](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-rl-的-credit-可以沿-denoising-trajectory-分配但-reward-仍须可验证)已经要求区分轨迹信用、代理和最终输出。本则早期受限对照仅报告，不写通用奖励机制。

### [AgentCoder v1](https://arxiv.org/pdf/2312.13010v1)

§§3–4 / Tables 2–7 / §6：测试设计与实现分开，并由执行结果反馈。双角色相对同会话同时做两项，作者 GPT-3.5-turbo 的 HumanEval-ET 为 77.4 对 61.6 pass@1；只做一轮则为 73.2，最高结果最多五轮。测试正确性以能否通过数据集 canonical solution 作为代理，覆盖率只算该实现源码，不代表测试足以拒错；实际反例仍可能把正确实现改错。不同方法调用数、响应长度和 API 费用未被配平，不能从同一模型宣称分责是唯一原因。Ch81 已要求诊断证据、局部通过和最终独立回归分责。只用良性题目证据，不运行不可信内容，不采攻击或权限规避步骤。

### [Emu2 v1](https://arxiv.org/pdf/2312.13286v1)

§§2.1–2.3 / §3 / Tables 1、3、4：图像 encoder 生成连续 embedding，与文本 token 交错；主干同次序承担文本分类目标与视觉回归，视觉 embedding 经另训扩散 decoder 才形成像素。T1 的 Emu2 0→4 个示例在 VQAv2 从 33.3 到 67.0，但横向某些对手的 0* 是文字 2-shot、图像 0-shot，不能把差值当等条件；T3 Emu2-Gen 的 MS-COCO 样本 30k，而两项对照 CLIP-T 的脚注为 4096，且它的 .297 并非整表最高。T4 DreamBench 分测主体和提示相似，不认证任意主体身份或统一训练预算，该生成支与 Chat 也不是同一后训练 artifact。[Ch23 的统一架构边界](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一架构不等于双向可用的统一语义空间)和 Ch24 的连续与离散消费者已有设计选择；此例仅报告。

### [千帆 12-21 评价结果存储接口](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)

原日志的「创建模型评估任务」请求与「查看模型评估详情」响应新增 `resultDatasetStorageType`、`resultDatasetStorageId`、`resultDatasetRawPath`，并称旧 `datasetName` 虽移除，原调用仍可使用。精确 [qianfan Python SDK 0.2.4](https://pypi.org/project/qianfan/0.2.4/#files) 在本窗 15:52:29Z 上传，实际 wheel 的 `resources/console/model.py` 已有评估任务创建、可选 `datasetName` 和按 ID 查详情/结果；创建函数未显式组装上述三个结果存储字段。因此正面采用的是产品 changelog 公布的接口字段，不声称同日 Python wrapper 显式接入、更不把存在旧参数当服务兼容运行测试。角色、`trainType` 与其他接入不推出 ACL、任务幂等、资产血缘或评价质量。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已有评估可追溯对象要求，此版本仅报告。

### [RippleEdits v2](https://arxiv.org/pdf/2307.12976v2)

重要修订，不重复评分。[v1](https://arxiv.org/pdf/2307.12976v1)已有六种 ripple 评价以及编辑成功、保留和推导的区分；v2 §5.3/T7 将 ROME/ICE 在每组失败问答抽样并标「无变化、拒答、错误改答」，说明相同错误率可能遮住不同结果类别，不等所有编辑尝试都产生更高失败率。末位百分数显示条件与小数口径不完全由样本说明闭合，保失败人口和分类的方向性，不计算总体风险。仅报告，不据案例新增编辑算法。

### [Data-Juicer v3](https://arxiv.org/pdf/2309.02033v3)

重要修订的部署陈述核验，不重复评分。v3 §7.3 指认产品使用及数据处理需求，但 [v2](https://arxiv.org/pdf/2309.02033v2) 已有分布式 Ray/Beam、融合、质量过滤和评测；关键图 9 的融合对照仍同工作量，章节调整不算新系统。新增的是厂商的产品归属声明，未披露可比线上延迟、质量或端到端成本，留版本事实，不据此新增 Books。

### [Quantized LLM on Smartphones v1](https://arxiv.org/html/2312.12472v1)

两端同期 New #21。§3–4、Fig. 1–2：iPhone 14 Pro、iOS 17.1.x、Metal、2.95 GiB 的 Q3_K_S orca_mini_v3_7B；Xcode 设定的是 iOS 热等级，不是温度读数。fair 到 serious 时单 token 解码吞吐的变化显著，CPU 采样和 prompt 处理没有同幅变化；5 秒间隔最多三轮仍 nominal，更长轮次可见 fair/serious。跨机型实验刻意采用固定单提示、重置 context、暖机后每次三轮、重复三次来避高热，iPhone 15 Pro Max 的生成速度反而最低，换另一台仍见这一结果，但原因未定。未做全精度同机对照、长期热稳态、实际电量或持续多人负载测试；不把短测速度或 90 秒间隔当生产容量或会话 SLO。Ch56 已区分当下功率和累积热历史，本项只报告局部测量边界。

### [Adaptive Guidance v1](https://arxiv.org/html/2312.12487v1)

两端同期 New #33。§4/Fig. 3–4 的 LDM 搜索以基准输出相似度和 NFE 权衡，需 10,000 对和五轮优化，不是无调参成本。§5 在条件/引导更新足够对齐后省掉无条件评估，保留后续求解器步；Fig. 5 的同 NFE 比较看的是对 CFG 参考输出的 SSIM。T1 原栏标 EMU-756、方法另写 EMU-768：1,000 条 OUI 提示、五名评阅人的审美多数票为 CFG 502 对 AG 498，40 对 29.6 ± 1.3 NFE；未检出整体偏好，不等于逐图相同、质量统计等效或墙钟提速。§5.1 LinearAG 用历史分数仿射近似早期无条件评估，另付 200 条轨迹拟合成本，不和 AG 合并；Fig. 8 只保留早期五步完整引导时仍明显退化。Ch24 的有限区间 CFG 已区分引导分支、求解器步与实际耗时；不把相似度阈值或 LinearAG 的具体近似上升为通用策略。

### [Can It Edit? v1](https://arxiv.org/html/2312.12450v1)

New #6。§§3.2、5.1–5.3 的 54 道题将显式需求和需保留行为置于同一评测，隐藏测试只覆盖给定检查；同题说明有详略两种，每题 20 次生成估 pass@1。T3 GPT-4 详细/省略为 61.85/54.72。ExcessCode 仅统计已有通过候选的题，未执行覆盖的行不必然多余；代码覆盖既不是语义保持，也不是安全保证。Ch66 的验收分层不因此改变。

### [PETAL v1](https://arxiv.org/html/2312.12458v1)

New #9。§3 分开动态参数模式、提示专家和信息瓶颈；§4.4/T4 的 A-OKVQA 全法 55.8，分别关提示专家、关瓶颈、两者均关为 55.2/55.6/54.8。是给定任务和训练配置的局部对照，并非等参数、等成本证明。模型准备、门控和训练均有费用；不把指令条件适配外推为通用 MoE 路由，Ch23/30 不另写。

### [MaskINT v1](https://arxiv.org/html/2312.12468v1)

New #17。§§3–5 先编辑稀疏关键帧，再用中间结构作条件非自回归补帧；T1 的 A6000、单 16 帧中是 22s 对 ControlVideo-edge 120s，但 DAVIS 时间一致性是 .9519 对 .9746。T2 用原始关键帧做重建，不能作为编辑质量；长视频还受显存和段间一致性约束。只报告这组速度和质量反侧，不改 Ch24。

### [Fixed-point Inversion v1](https://arxiv.org/html/2312.12540v1)

New #41。§§3.2–3.3、4 的 DDIM 反向离散残差与 VAE 实图编码不满足提示一致性是两类问题。Figs. 3/5 所见的 50 图残差与 2–3 次迭代不证明全域收敛。COCO-5K、A100、50 步的 PSNR/时间比较是重建，60 图人评另针对编辑；VAE 上限和额外求值仍在。不能从 PSNR 推编辑正确或生产时延，不改 Ch24。

### [ECLIPSE v1](https://arxiv.org/html/2312.12659v1)

New #89。§§3–4/T2–3 训练用全视图动量视觉教师与共享文本侧出对齐矩阵，学生保留较少 token；只用蒸馏的该组训练未成功。T3 CC3M / ViT-B/16 保留比例 1/.7/.5 时，Top1 20.32/19.67/18.37、图像编码吞吐 564/871/1132 images/s。该推理工作点不抵消训练教师的开销，也不推出其他任务等质量，不重复写 Ch23。

### [MCD v1](https://arxiv.org/html/2312.12661v1)

New #91。§§4–5.4 将正、负、不确定的图文配对作为不同损失，避免将所有增广视图读成同等正例。T5 的 YFCC15M / ViT-B/32 累加配置 39.6→44.7，不能和 T4 的 CC3M / ViT-B/16 28.2 拼成一个训练，亦非单变量。多视图制备仍付费、监督标签不保证语义真值，Ch23 不加同类例子。

### [Turning English-centric LLMs Into Polyglots v1](https://arxiv.org/html/2312.12683v1)

New #105。§3.2 从 3,200 条英语样本起，每次用 200 条非英语样本替换，在同配方 LoRA 下固定样本数而非 token。Figs. 2–3 与 §§5.2–6 分开开放式 Chat、抽取 QA、字母标签：Chat 对输出语种不合直接给最低分，所以语言合规的提高不能全归深层知识迁移；X-CSQA/XNLI 不获同等收益，极低资源仍低。保训练与独立多语评估费用，不写固定语种或样本阈值。

### [Few-Shot VLM Adaptation v1](https://arxiv.org/html/2312.12730v1)

双榜 New #127，作者公开 PushEvent `34325841755` 同窗，早提交本身不证早公开，仓稿不双计。§§3.4、4–5 的 CLAP 从 support 构造类别约束，使用 CLIP 原型初始化与 ZS-LP 作对照；不用目标验证集调权重不等无标签、无先前选优成本。T2 ViT-B/16 的 16-shot 四偏移均值为零样本 57.17、ZS-LP 53.65、CLAP 60.04，源域成绩不能替代该分母。T3 每类总八标签时跨域 CLAP 59.21、FLYP 60.98；T5 的 `K=16` 实为配平每类总 20 标签，CLAP 75.1、CrossModal PartialFT 77.1。只作标签预算和评价协议的有限反例，不声称 CLAP 普胜。详见[独立回执](../_sources/daily-20231222/CALIBRATION_FEW_SHOT_VLM.md)。

### [Cached Transformers v1](https://arxiv.org/html/2312.12742v1)

New #135。机制节先经更新/重置门改写固定状态，再与本地注意力逐头混合；公式读已更新且跨 batch 平均的状态，不是独立请求的 KV，不为生产因果隔离背书。WikiText-103 T5 中 Transformer-XL base/RMT/GRC 的 PPL 为 24.0/23.95/22.9；保重训、读写及任务质量代价，不从固定状态推出整模型成本独立于历史，也不补原文未写的梯度截断实现。

### [Accelerator-driven Data Arrangement v1](https://arxiv.org/html/2312.13000v1)

New #238。§3 BWMA 按阵列核宽在片外连续排列输入、权重、输出，使中间 GEMM 结果可直接给后层，边界仍需转换。§4.1–4.2/Figs. 6–7 的最多 2.7× 来自 gem5-X、BERT-base 序列 512、指定缓存、单核 8×8 对行布局；softmax/norm 的跨块成本仍在，不是 GPU/HBM 实测。Ch49 的布局生产、消费和转换边界不改。

### [DSFormer v1](https://arxiv.org/html/2312.13211v1)

New #313。§4.2–4.4 将块权重表达为稠密基底与半结构稀疏系数；两次乘法、索引、中间写读仍须计成本，straight-through 用于联合训练的离散结构选择。§5 T1–3/Fig. 4 给定模型、任务与固定模式的对照；ALBERT 额外压缩中 SQuAD 89.3→86.5 是质量反侧。原文明确未测实际硬件端到端时间，不能用压缩比例或理论 FLOPs 证明速度。[四项独立回执](../_sources/daily-20231222/CALIBRATION_MEMORY_LAYOUT.md)。

### [ALMANACS v1](https://arxiv.org/html/2312.12747v1)

New #139。§§3–5 让独立模型预测目标的输出分布，在相同示例下看有无解释的 KL；已知线性任务 Fig. 4 的无解释/定性/权重条件为 .54/.30/.16，两种语言模型的跨主题均值没有稳定改善，个别主题不代总体。解释生成、目标分布读取、预测者均有费用，自动预测不替人评或忠实性，也不使用操作性规避内容。

### [Turning Dust into Gold v1](https://arxiv.org/html/2312.12832v1)

New #176。Fig. 1 与方法节区分失败轨迹的辅助训练、自增强参照和独立排序器，不把错误示范当正确解，也不是 PPO。T3 同为 16 候选时 CoT KD/NAT/NCE 原自一致均值 7.85/9.25/9.69，另训排序后 8.25/9.84/10.23；NAT 的 PC 仍弱于部分比较，排序器准确率约 60%。T5 负样本对照不能把最终正误下放成逐步真值；教师样本、两类训练和推理候选都计费。

### [ReMaKE v1](https://arxiv.org/html/2312.13040v1)

New #251。§3 用 XLM-R 配对判断 query/fact 相关性，可不返回事实；检索结果及可选双语例子只进入冻结回答模型的输入。T3 中文更正→英文问答的 zero/few-bi reliability 44.68/72.14，portability 19.65/16.15，目标问答与迁移不能合并。还付翻译、检索训推和提示长度成本，未证逐项匹配的大库延迟或其他知识保持；Ch76 不改。

### [Quantifying Bias in T2I v1](https://arxiv.org/html/2312.13053v1)

New #256。§III-B–D 分开对象分布变化、输入输出对象差异及代理所判的漏生成；BLIP/CLIP 都可能改变结果。§IV/TII–III 的受控差异在针对任务切片更明显，普通提示只约 2.4% 相关，分布指标不呈同一趋势。只采防御度量对分母与代理的敏感性；生成、标记和对照均付费，不保留构造步骤，不认证无偏或跨模型防御。

### [MuLAN v1](https://arxiv.org/html/2312.13236v1)

New #322。§3.5 固定端点不保证更换逐维单调噪声路径后的扩散损失相同。训练以输入编码辅助 latent，生成按其先验采样，不偷看未知图像。§4/T1 的 CIFAR-10 VLB 2.65→2.60 BPD 与 ODE 的 2.55 不同估计/设置；去辅助 latent 接近 VDM，所试连续先验出现 NaN。额外编码和条件网络、完整训练与采样均计费；Ch24 已分条件谱调度、时钟及训练权重，不把密度推广到视觉质量。

### [All but One v1](https://arxiv.org/html/2312.12807v1)

New #165。SD v1.4 的 T1 分开检测代理与结构保真：作者方法/ESD 在目标检测率为 .33/.04，在 SSIM 为 .762/.231；取舍方向不同，不合成安全排名。Fig. 4 固定 seed/prompt 但各用自己的推荐终点，不是配平调优预算；代理有假阳性，检测率不能确认行为已移除、训练数据被删除或非目标能力无损。不保留诱发或规避操作，Ch24 不改。

### [FedLS v1](https://arxiv.org/html/2312.12863v1)

New #188。§§IV–V 将模型陈旧度代理、版本下载、训练参与与请求排队作共同资源选择；等新版本可能提高所服务模型的新鲜度，但增加等待。实证是 RTX 3090 服务器上的 CNN、100 个模拟非 IID 客户和 Poisson 到达。到达率 15 的 CIFAR-10 改善只对平均资源启发式；Fig. 5 的低于 40/超过 100 是单客户瞬时队列，不是毫秒、分位数或生产 SLO。v2 提交不是本窗新事件，HTML 结构化对读无实质差；不外推 LLM。见[独立最后批](../_sources/daily-20231222/CALIBRATION_FINAL_FOUR.md)。

### [StableKD v1](https://arxiv.org/pdf/2312.13223v1)

New #317。§4.2/Fig. 3 初始学生块读取教师上游的特征，各块分开蒸馏；逐段合并使学生边界重新接触实际上游，不是多加一项 MSE 或剪部署深度。`5/2` 实际训练阶段 5→3→2，不把结束时的伪码更新当整网训练。§5.3/T4–5 的 60 epochs 普通 KD/KD+MSE/重组是 76.19/77.15/79.39；只分块此时 77.26，200 epochs 却为 77.23，低于普通 KD 78.07。Fig. 4 测验证准确率，不是梯度方差；Fig. 6 的 200→40 是轮数，不是墙钟。教师前向、分段特征读写、重组和独立评估均计成本。只限受测视觉任务，Ch29 不改。[独立确版](../_sources/daily-20231222/CALIBRATION_STABLEKD.md)。

### [ForgetFilter v1](https://arxiv.org/html/2312.12736v1)

New #131。§§2.2–2.3/Fig. 5 与 App. C 的遗忘差异只可作复核提示；GPT2-M 或不同安全类别间参考错配时可不明显，未被标记不等安全。T1 的有标签混合数据筛查 F1 在 25%→50% 的已知比例下，偏见/毒性/伤害分别为 82.3/81.2/68.7→90.6/84.7/72.2%，不代表输出风险或真实流量漏检率。T2 的 LLaMA-7B 混合列是偏见与毒性输出代理均值和 SQuAD F1：普通下游/追加安全微调/筛查组为 .53/80.7、.02/71.7、.08/79.4；未评输出伤害类别，两个目标排序不同。可信参考、筛查复查、后续训练及独立评价都付费，不授彻底删除或安全保证。只作防御选型，[独立确版](../_sources/daily-20231222/CALIBRATION_FORGETFILTER.md)，不改 Books。

## 5. 缺口与下一步

- 各家族的分批证据已进入报告并完成日级复核，含[最后四项](../_sources/daily-20231222/CALIBRATION_FINAL_FOUR.md)、[StableKD](../_sources/daily-20231222/CALIBRATION_STABLEKD.md)与[#131 防御证据](../_sources/daily-20231222/CALIBRATION_FORGETFILTER.md)。#30/#312 按反侧排除，#328 的 11,967 商品是库容量，不代查询分母；普通排除按层抽检。PowerInfer 与 Qwen #840 已定点关闭，不重开旧材料或把宽榜当待办。
- 千帆同日邻发只将评价结果存储视为具名接口增量；服务接入、SFT 入口、生成参数和界面角色的局部判断见[定点闭合](../_sources/daily-20231222/SCREENING.md#千帆同日邻发的处理)。未恢复历史报文，不采权限、线上兼容或训练效果。
- 主对话按 [Books PRE](../_sources/daily-20231222/BOOKS_PRE.md)真实写入 Ch24 与 Ch23，两处[独立实际写后](../_sources/daily-20231222/BOOKS_POST.md)通过。本作者未改 Books 或其他共享文件。
- **本窗终态保留项**：不用于正面证据、不进入 Books，不支撑无遗漏或性能、安全保证。[机构止点](../_sources/daily-20231222/SCREENING.md#五家机构的定点止点)：Google Pubs 当窗实页仅第一页；Anthropic、Meta、Moonshot、Z.ai、MiniMax 只在取得同期可枚举研究目录或带日期的具名技术原件后重开对应入口。Seed 只等官方实体（含原题名和日期），千帆已证接口以外只随能绑定当期版本的官方请求/响应或同期文心 Research 日档重开。混元维持暂停。
- [GR-1 归属定点已闭合](../_sources/daily-20231222/SCREENING.md#gr-1-同核心公开定点已闭合)：真实 #286 arXiv New 属本窗，11-27 已有作者公开 main 推送与同核心技术页面，并含 CALVIN 主要对照；本窗还有独立 PDF 公开事件，未证另有可改变结论的新机制。只是去重，不改任何其它日期，也不把不可读 OpenReview 当本次证据。

## 6. 复核

复核者：Bernoulli（非本日报作者）

结论：通过

[独立终验](../_sources/daily-20231222/TERMINAL_REVIEW.md)复取真实早榜与同期 Google Pubs，核对三份真实榜序列、普通及防御排除的分层样本与四个具名替换。31 个候选及 2 个不重复评分的修订均有相应证据，并复用[候选独立证据](../_sources/daily-20231222/EVIDENCE_RECHECK.md)、[第二批与千帆确版](../_sources/daily-20231222/EVIDENCE_REVIEW_SECOND.md)、末批回执和[两处 Books 独立实际写后](../_sources/daily-20231222/BOOKS_POST.md)。机构缺档仅按 §5 隔离，不据此判零。V3 格式与一致性校验通过，不替代语义验收。
