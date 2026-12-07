# Daily Research — 2024-05-08

**规范：** V3
**窗口：** 2024-05-07 ～ 2024-05-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:29:00+08:00

## 1. 结论

FlashAttention 在实数算术下的运算目标和有限精度训练轨迹需要分别核验。Lory 让连续上下文段决定后续计算分支，训练的段级更新和作者所测的解码路由有不同边界。OpenAI SDK 1.26.0 的流式用量是终端块，消费者需要单独接收结束标记和用量。

原榜 1–1195 用于限定范围，共有 55 个候选家族完成证据审阅。Ch21 已补段级路由的参数融合、首段前向依赖和推理边界。机构历史目录的保留项见 §5，整份报告已通过独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 1,436 条按日定位，1.26.0 首包与图像来源申请的当日原回放均保留。 | 已检查 | 数据合作说明无研究机制变化，发现日期与公开日期分开。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API Changelog](https://platform.claude.com/docs/en/release-notes/overview)、[SDK 包历史](https://pypi.org/pypi/anthropic/json) 本窗无上传。 | 受阻 | 研究早期目录只覆盖实际可见片段。 |
| SRC-GOOGLE-AI | [DeepMind p4–5](https://deepmind.google/research/publications/page/5/)、[Google Research 5 月](https://research.google/blog/2024/05/)及 Gemini/Vertex 更新。 | 受阻 | 可见档无具名技术变更，缺同期日目录，已停身份继续停止。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/global_search/?page=17)、[工程归档](https://engineering.fb.com/2024/05/)、Llama3 与 Cookbook 主线日期切片和补丁。 | 受阻 | 本日可证 #488 主支兼容变化，记录早期 PR 日期；FAIR 原日档缺。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 跨 04-25 到 05-11，Qwen1.5 迁移后的仓库 ID 正常配额复查无窗内记录。 | 已检查 | 可见入口无候选。 |
| SRC-DEEPSEEK | [主仓上的技术报告二次提交](https://github.com/deepseek-ai/DeepSeek-V2/commit/8db5218e29442294b5ab5b64c3f466bfa07418fe)及主支公开事件。Coder 和 MoE 日期切片已复查。 | 已检查 | 精确对照显示图、公式排版及表序变化，无独立机制事件；早期报告日期保留。 |
| SRC-MOONSHOT | [官方 Changelog](https://platform.kimi.com/blog/posts/changelog) 04-30 至 05-29 日界内无 05-07；查组织历史入口。 | 受阻 | 原始研究历史目录只到现存片段。 |
| SRC-TENCENT-HUNYUAN | 继承用户暂停，整源及同身份均未访问。 | 受阻 | 仅在暂停解除时定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和[Release Notes](https://docs.z.ai/release-notes/new-released)当前档远晚于本窗，ChatGLM3 与 CogVLM 的同窗主线已复查。 | 受阻 | 工程切片无记录，缺研究原日档。 |
| SRC-BYTEDANCE-SEED | [2024 目录数据](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)实际论文 19/18/10/0 页，Blog 2/0。 | 受阻 | 论文 47/52、Blog 2/31，未见段不证明零命中。 |
| SRC-BAIDU-ERNIE | [2024 年 5 月千帆历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)明确 05-07 SDK 支持既有模型。 | 受阻 | 服务名路由可证，实际日级研究目录缺。 |
| SRC-XIAOMI-MIMO | [首代 MiMo 报告](https://arxiv.org/abs/2505.07608v1)及项目站为 2025 年发布。 | 不适用 | 该研究源当时未成立。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)逐尾及组织入口。 | 受阻 | 当前见英文最早 2025-02 和中文 2024-10，缺 05-07 历史档。 |
| SRC-ARXIV | [02:47Z 原榜](https://web.archive.org/web/20240507024738id_/https://arxiv.org/list/cs/new)、[15:03Z 原榜](https://web.archive.org/web/20240507150321id_/https://arxiv.org/list/cs/new)，三栏 680/63/452，1–1195；按主题和精确修订筛选。 | 已检查 | 日期靠原榜，抽筛范围与撤回排除见旁证。 |

[当窗原件与继续位置](../_sources/daily-20240508/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Random Masking for PEFT v1](https://arxiv.org/html/2405.02596v1) | 2024-05-07 | 在等稀疏更新维度下比较随机参数掩码、低秩参数化与学习率宽度。2+2+2=6 | 标准完成 | 仅报告 · 特定语言底座与线性谱诊断 |
| [Sub-goal Distillation v1](https://arxiv.org/html/2405.02749v1) | 2024-05-07 | 把子目标标注、学生上下文与最终环境可执行性分成独立评价。2+2+2=6 | 标准完成 | 仅报告 · 有限文本环境及监督成本 |
| [Is Flash Attention Stable? v1](https://arxiv.org/html/2405.02803v1) | 2024-05-07 | 把同归约目标下的 BF16 逐块偏差与模型权重轨迹对照。2+2+3=7 | 深入完成 | 已有覆盖 · MODEL-SELF-ATTENTION · [Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [Verbalized Uncertainty v1](https://arxiv.org/html/2405.02917v1) | 2024-05-07 | 把模型自报区间和准确率、校准方向及提示条件逐项比较。2+2+2=6 | 标准完成 | 仅报告 · 自报与多模态评价的有限条件 |
| [FourierFT v1](https://arxiv.org/html/2405.03003v1) | 2024-05-07 | 将可训练增量写在稀疏频域系数，计算时仍重构稠密更新。2+2+2=6 | 标准完成 | 仅报告 · 具体更新参数化与资源登记 |
| [Lory v1](https://arxiv.org/html/2405.03133v1) | 2024-05-07 | 按前段表征融合专家权重，摊薄逐 token 调用但更改更新时钟。2+2+3=7 | 深入完成 | 整合 · MODEL-MOE · [Ch21](../../../../books/part-02-model/21-moe.md) |
| [Second-Tier Memory for Vector Search v1](https://arxiv.org/html/2405.03267v1) | 2024-05-07 | 分离索引访问与精排访存，对二级内存和查询叠加的盈亏做对照。2+3+2=7 | 深入完成 | 已有覆盖 · AGENT-RAG · [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Sparse Foundational Llama v1](https://arxiv.org/html/2405.03594v1) | 2024-05-07 | 联合观察稀疏训练、恢复与不同部署后端的独立资源条件。2+2+3=7 | 深入完成 | 仅报告 · 稀疏训练及 CPU、GPU 读取工作点 |
| [OpenAI SDK 1.26.0](https://github.com/openai/openai-python/releases/tag/v1.26.0) | 2024-05-07 | 新流式用量选项和终端 usage 块改变客户端消费合同。2+2+1=5 | 深入完成 | 仅报告 · 该版本接口与消费者边界 |
| [LLM as Dataset Analyst v1](https://arxiv.org/html/2405.02363v1) | 2024-05-07 | 将图像的细粒度切片从标题信息变成可验证的候选分组。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [CogDPM v1](https://arxiv.org/html/2405.02384v1) | 2024-05-07 | 对有时序的扩散生成，用多步状态预测残差以及按精度调信号强度。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Persona In-Context Learning v1](https://arxiv.org/html/2405.02501v1) | 2024-05-07 | 通过 persona 条件构造与一致性测试把行为多样性从平均帮助度剥离。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [R4 v1](https://arxiv.org/html/2405.02659v1) | 2024-05-07 | 给检索、排序与回答组合增加下游反馈，分别验证证据消费和最终正确率。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [U-DiT v1](https://arxiv.org/html/2405.02730v1) | 2024-05-07 | 在 U 形 diffusion Transformer 内变更各阶段 token 分辨率与局部计算。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Recall Them All v1](https://arxiv.org/html/2405.02732v1) | 2024-05-07 | 在长文全量列表抽取中按证据块批处理候选，并测漏项而非单答案命中。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Quantifying Label Bias v1](https://arxiv.org/html/2405.02743v1) | 2024-05-07 | 把 label 偏好导致的错误与输入呈现下的任务分数单独计量。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Multi-Input Contrastive Decoding v1](https://arxiv.org/html/2405.02750v1) | 2024-05-07 | 在解码时对照多份条件上下文各自的输出，而不是先拼接后只取一种。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Detecting Edited Knowledge v1](https://arxiv.org/html/2405.02765v1) | 2024-05-07 | 用独立样本上的检测器检验被外部编辑的事实是否留下可测信号。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Data Selection for Warming Up Fine-Tuning v1](https://arxiv.org/html/2405.02774v1) | 2024-05-07 | 用基于目标样本的传输距离选择较早训练人口，拆掉按域名硬筛的假设。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Octopi v1](https://arxiv.org/html/2405.02794v1) | 2024-05-07 | 把可见表观证据和接触测量给触觉语言表示不同权限。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Relay Decoding v1](https://arxiv.org/html/2405.02933v1) | 2024-05-07 | 共享一个输出过程中的模型分工，使分段生成依赖切换时保存的上下文。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Matten v1](https://arxiv.org/html/2405.03025v1) | 2024-05-07 | 把跨时间的长依赖和局部图像关联分配到 SSM 与注意力。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Selective Memorized-Data Unlearning v1](https://arxiv.org/html/2405.03097v1) | 2024-05-07 | 按样本可测记忆水平选择去学习强度，在保留任务上对照影响。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Student-t Quantization Formats v1](https://arxiv.org/html/2405.03103v1) | 2024-05-07 | 从权重尾部分布拟合得到低位宽码本，与既有 float、整数和 normal-float 比较。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [PTQ4SAM v1](https://arxiv.org/html/2405.03144v1) | 2024-05-07 | 处理特定 attention 输入的双峰和变化量化粒度，分开量化误差与分割任务。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Scale and Precision Evaluation v1](https://arxiv.org/html/2405.03146v1) | 2024-05-07 | 在测试任务中交叉比较模型尺度和精度，记录不同能力切片的排序改变。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Oracle-Checker Evaluation v1](https://arxiv.org/html/2405.03170v1) | 2024-05-07 | 把任务的期望属性写成可复判的 oracle 条件与重复采样检查。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Paraphrased Vision-language Retrieval v1](https://arxiv.org/html/2405.03190v1) | 2024-05-07 | 以受控语义改写做视觉双塔的检索训练与对照，检验字面依赖。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Mind the Synthetic–Real Gap v1](https://arxiv.org/html/2405.03243v1) | 2024-05-07 | 调换代表性层与训练样本人口，检验合成训练的数据缺口实际出现在哪个阶段。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Lifelong Prompt-based Knowledge Editing v1](https://arxiv.org/html/2405.03279v1) | 2024-05-07 | 把持续编辑变为有版本的检索与软提示读口，区别原参数全量改写。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Bayesian Low-rank Adaptation v1](https://arxiv.org/html/2405.03425v1) | 2024-05-07 | 用训练路径上的低秩参数采样比较后验代理与单低秩点估计。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [AnchorGT v1](https://arxiv.org/html/2405.03481v1) | 2024-05-07 | 将图注意力改为同时读局部节点及支配集 anchor，保稀疏远程通路。 2+2+2=6 | 标准完成 | 仅报告 · 特定机制和验证条件见 §4 |
| [Wanda pruning v3](https://arxiv.org/html/2306.11695v3) | 2024-05-07 | 在原多种子与稀疏率控制上增加 50% 稀疏下的校准条数扫描。 重要修订，不重复评分 | 深入完成 | 仅报告 · 定位到相应的新证据 |
| [Circuit Component Reuse v3](https://arxiv.org/html/2310.08744v3) | 2024-05-07 | 新增 IOI 路径干预和局部失败的可观察对照。 重要修订，不重复评分 | 深入完成 | 仅报告 · 定位到相应的新证据 |
| [Entity Binding v2](https://arxiv.org/html/2310.17191v2) | 2024-05-07 | 用三项绑定与多关系任务补双项绑定的适用条件。 重要修订，不重复评分 | 深入完成 | 仅报告 · 定位到相应的新证据 |
| [Linear Alignment v2](https://arxiv.org/html/2401.11458v2) | 2024-05-07 | 新增两种底座同卡的 token/s 与实际显存对照。 重要修订，不重复评分 | 深入完成 | 仅报告 · 定位到相应的新证据 |
| [MetaAligner v2](https://arxiv.org/html/2403.17141v2) | 2024-05-07 | 把声明的目标重组与加入更多未见偏好分支的局部评价连起来。 重要修订，不重复评分 | 深入完成 | 仅报告 · 定位到相应的新证据 |
| [OpenAI 图像来源研究访问](https://web.archive.org/web/20240507103645id_/https://openai.com/index/understanding-the-source-of-what-we-see-and-hear-online) | 2024-05-07 | 同一来源架构下把可验证凭证和无凭证内容的检测器识别职责分开。2+2+2=6 | 深入完成 | 仅报告 · 授权测试招募及原厂有限测量 |
| [Libra v2](https://arxiv.org/html/2109.11762v2) | 2024-05-07 | 原单工作负载带宽分配增加网络报价目标、混合工作负载和新仿真对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 拓扑和估价模型的有限设计点 |
| [LLM-grounded Video Diffusion v3](https://arxiv.org/html/2309.17444v3) | 2024-05-07 | 在原布局引导加质心损失，区分布局准确与生成跟随的误差。重要修订，不重复评分 | 深入完成 | 仅报告 · 局部注意力引导与检测评价 |
| [Compressibility of Quantized LLMs v2](https://arxiv.org/html/2403.01384v2) | 2024-05-07 | 把精度与可压缩性的关系限定在矩阵元素同等重要的理想假设。重要修订，不重复评分 | 深入完成 | 仅报告 · 假设限制与压缩率口径 |
| [Llama Cookbook #488 主支合入](https://github.com/meta-llama/llama-cookbook/pull/488) | 2024-05-07 | 本窗主支开始用 TaskManager 显式传评估任务目录并调整调用入口。2+1+2=5 | 深入完成 | 仅报告 · 依赖版本的评估任务发现契约 |
| [Early Transformer 侦测可提前冻结的稀疏掩码](https://arxiv.org/html/2405.02353v1) | 2024-05-07 | Early Transformer 侦测可提前冻结的稀疏掩码。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [状态空间模型的界独立约束初始化和正则](https://arxiv.org/html/2405.02670v1) | 2024-05-07 | 状态空间模型的界独立约束初始化和正则。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [多轮 SQL 用 AST 编辑链保留前序状态](https://arxiv.org/html/2405.02712v1) | 2024-05-07 | 多轮 SQL 用 AST 编辑链保留前序状态。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [NeuronaBox 保留真实训练栈而模拟缺席 ranks](https://arxiv.org/html/2405.02969v1) | 2024-05-07 | NeuronaBox 保留真实训练栈而模拟缺席 ranks。2+3+2=7 | 深入完成 | 仅报告 · 原件的对照范围见 §4 |
| [检索后把 passage 压成语义图概念](https://arxiv.org/html/2405.03085v1) | 2024-05-07 | 检索后把 passage 压成语义图概念。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [LoRITa 训练时用因子化，推理时再压缩](https://arxiv.org/html/2405.03089v1) | 2024-05-07 | LoRITa 训练时用因子化，推理时再压缩。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [无线 MoE 的局部专家选择付通信尾部](https://arxiv.org/html/2405.03131v1) | 2024-05-07 | 无线 MoE 的局部专家选择付通信尾部。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [动态训练样本剪枝验证遗漏代价](https://arxiv.org/html/2405.03228v1) | 2024-05-07 | 动态训练样本剪枝验证遗漏代价。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [跨模态对比蒸馏先核对齐人口](https://arxiv.org/html/2405.03355v1) | 2024-05-07 | 跨模态对比蒸馏先核对齐人口。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [WebInstruct 挖取自然问答并保数据变更分母](https://arxiv.org/html/2405.03548v1) | 2024-05-07 | WebInstruct 挖取自然问答并保数据变更分母。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [Collage 让 BF16 主值和舍入余量分担更新状态](https://arxiv.org/html/2405.03637v1) | 2024-05-07 | Collage 让 BF16 主值和舍入余量分担更新状态。3+2+3=8 | 深入完成 | 仅报告 · 原件的对照范围见 §4 |
| [Cross-encoder 的离线打分近似与检索花费](https://arxiv.org/html/2405.03651v1) | 2024-05-07 | Cross-encoder 的离线打分近似与检索花费。2+2+2=6 | 标准完成 | 仅报告 · 原件的对照范围见 §4 |
| [IceFormer v1](https://arxiv.org/html/2405.02842v1) | 2024-05-07 | 用非等范数映射保内积排序，检索后重建受限注意力计算。3+2+2=7 | 深入完成 | 仅报告 · 有限 CPU 长上下文对照 |

## 4. 证据与知识整合

### [Random Masking for PEFT v1](https://arxiv.org/html/2405.02596v1)

原榜 #145。§§3–4/T1–4 在同训练参数设置下用固定掩码选择可更新位置，并比低秩和其它子集。§5 的谱解释受线性条件约束，超参搜索、有效可训练参数、optimizer 状态及完整输出矩阵仍应分开计费。随机支持集合不等于学到了唯一能泛化的参数。

### [Sub-goal Distillation v1](https://arxiv.org/html/2405.02749v1)

原榜 #225。§§3–5/Fig.5/T3 用教师建立子目标标注，学生在运行时只用可得状态和自己的输出。比较目标完成率与子目标质量，小基座有子目标反退。任务中可验证的执行结果与解释文本各算，标注、纠错与回合预算不可省略。

### [Is Flash Attention Stable? v1](https://arxiv.org/html/2405.02803v1)

原榜 #257。§3/Figs.3–6 以 FP64 原始 attention 作读数基准，固定块和 SRAM 时对比长度、BF16 与逐块重缩放，改变 tile 会改变误差工作点。§4/Figs.7–8 的最大差与 Wasserstein 来自作者文生图重新训练，相对低精度不含证明与任意 LLM loss spike 计数。Ch14 已有分块与在线 softmax 的有限精度语义，对于不同运算核应保损失及整体训练对照。

### [Verbalized Uncertainty v1](https://arxiv.org/html/2405.02917v1)

原榜 #309。§3.4/App.D 分别评自报置信、任务正确与方向性误差。带符号的 NCE 会在分箱之间正负抵消，需和 ECE、样本率及 task slice 一起读。提示和报告格式、新旧模型或拒答处理会改变实际人口，本版是确定任务集合中的评价差额。

### [FourierFT v1](https://arxiv.org/html/2405.03003v1)

原榜 #354。§§2–3/Eqs.2–4 训练指定稀疏频率的实系数，散布到稠密频域后做逆变换并取实部生成更新。参数数目无须等同于张量驻留、训练更新耗时或部署 kernel。§4 对照计算预算及任务，不能从系数少推出任意形状吞吐更高。

### [Lory v1](https://arxiv.org/html/2405.03133v1)

原榜 #414。§3.1 Eq.3/Fig.1、附录 A 算法 1 从第二段起用上一完整段隐状态均值决定融合参数，计算单一 FFN，区别于混合多份 FFN 输出。首段用自身整段均值再 `stop_grad`，前向仍可能读到未来位置。§G.3/Table 9 比较完整给定 prompt 每层一次路由与训练式逐段更新，仅支持所测任务。已写入 Ch21 的「Router 连续性必须与 Expert Residency 共同设计」，把首段可见性、主题漂移和实际参数读写成本写入同一取舍。

### [Second-Tier Memory for Vector Search v1](https://arxiv.org/html/2405.03267v1)

原榜 #480。§§4–5/Fig.4/Table 5 分开 HDD/SSD I/O 与二级内存的访问粒度，对固定召回比较内存容量、I/O 与并发。按图跳交错查询隐藏部分延迟，叠加需要工作量与带宽，不能靠排长队给单个请求保证。Ch76 的检索索引、内存与近似召回契约覆盖该机制的工程原则。

### [Sparse Foundational Llama v1](https://arxiv.org/html/2405.03594v1)

原榜 #634。§§2.3–3 把稀疏训练和结构恢复、CPU DeepSparse 与 GPU nm-vLLM、不同精度/量化路径分别列出。稀疏度及量化可叠加但仍依赖具体 kernel 和内存工作点，不能互换芯片指标。报告保原作者 CS-3 训练及各后端对照的边界，不复制宣传倍率。

### [OpenAI SDK 1.26.0](https://github.com/openai/openai-python/releases/tag/v1.26.0)

[精确差异](https://github.com/openai/openai-python/compare/v1.25.2...v1.26.0.patch) #1395 给 Chat Completions 和 Completions 增加 `stream_options.include_usage`。Chat 流正常结束时以空 choices 的额外块携带整个请求用量，普通块用量为 null。消费者应从内容读取和终态处理分开消费；连接早断没有该终块的行为不能从类型得到保证。PyPI 时钟确认 BJT 日界，不推客户端已经执行计费或服务端内部测量实现。

### [LLM as Dataset Analyst v1](https://arxiv.org/html/2405.02363v1)

原榜 #55。§§3–4 从自动 caption 提议分组、去重和评价，再以已知属性及下游分类表现作有限对照。caption 漏判和层次构造可使少数切片缺失，机器标签和可见图像人口仍必须独立校验。

### [CogDPM v1](https://arxiv.org/html/2405.02384v1)

原榜 #65。§3/Fig.1 分开预测误差与由误差估计的不确定性。§4/T1 的合成序列和视频例只支持特定摄取/生成条件，预测下帧的误差和多步累积质量必须分开。

### [Persona In-Context Learning v1](https://arxiv.org/html/2405.02501v1)

原榜 #101。§§3–5 对角色一致性和回答多样性分别评分，讨论 persona 独立持久性与提示来源。对受测人口的行为差异不能转化为身份判断或偏好训练普遍改进。

### [R4 v1](https://arxiv.org/html/2405.02659v1)

原榜 #178。§3.2–3.5 给直接检索、位置重排和回答各自的输入，训练可用回答结果影响检索与选择。§4 不同检索库和对照不保证独立的顺序或一定优于交叉重排。

### [U-DiT v1](https://arxiv.org/html/2405.02730v1)

原榜 #218。§3 的按空间保留不同相位子序列，使各块内部注意力用较少 token，再按照原位置恢复；这不同于仅靠破坏性丢弃像素。§4.1–4.2 比不同缩放和下采样消融，需同时看采样成本、精度与模型变更。

### [Recall Them All v1](https://arxiv.org/html/2405.02732v1)

原榜 #220。§3.1–3.4 将 passage retrieval/重排与多批对象生成分开，§4 对照证据检索与末端列表召回。批间重合、去重和不可见证据决定完整性，单篇问答正确不支持穷举。

### [Quantifying Label Bias v1](https://arxiv.org/html/2405.02743v1)

原榜 #223。§§2–3 为 label 先验、缓解和评价定义各自读口，再以受测分类任务/模型对比。重新映射标签或更换 prompt 可改分母，校准不能据类别总体均分判所有子群。

### [Multi-Input Contrastive Decoding v1](https://arxiv.org/html/2405.02750v1)

原榜 #226。§3.2 将附有检索上下文的预测和其它条件的 logits 作对比。§§4–5 对照检索与尺度，选择错误证据会给同样的运算带来错误偏置信号，不能把得分差当事实验收。

### [Detecting Edited Knowledge v1](https://arxiv.org/html/2405.02765v1)

原榜 #235。§§4.1–4.3/5.1 将编辑产生、检测数据和性能比较分开。仅采用编辑完整性审计与错报边界，检测到差异不证明攻击发生、变化是恶意或模型状态可被恢复。

### [Data Selection for Warming Up Fine-Tuning v1](https://arxiv.org/html/2405.02774v1)

原榜 #241。§2.2–2.3 比较运输距离与实际选样代价，§3 分目标域明确或未预先固定的工作点。数据选择的任务改善受表示代理和候选索引约束，估计相似不证明没有训练冲突。

### [Octopi v1](https://arxiv.org/html/2405.02794v1)

原榜 #251。原 v1 比较预训练/适配的触觉 token 输入，不同物体属性与常识基准分别给分。只有结构化观测下的性能，不能把短对话标签当实时接触力、行动安全或随意更换传感器的证据。

### [Relay Decoding v1](https://arxiv.org/html/2405.02933v1)

原榜 #317。§§2.1–2.3 说明怎样分配生成阶段和训练适配，§§3.2–3.3 的机器翻译比较检查目标语言与提示组织。基础模型配对、余 token 的反馈以及推理预算另算，不能代目标模型逐 token 等价。

### [Matten v1](https://arxiv.org/html/2405.03025v1)

原榜 #364。§3.2–3.4 比变体、扫描和时序条件，主要实证是固定视频生成分布和受测分辨率。后续重编号的计算表不能倒填至 v1，画质、时间一致性和全训练算量分别保留。

### [Selective Memorized-Data Unlearning v1](https://arxiv.org/html/2405.03097v1)

原榜 #396。§§4.1–4.2分离原可复述程度与适配目标，§5 比选择阈值、整体遗忘和正常任务对照。生成是否重复以及代理 logit 改变不保证语料不可恢复，仅用于授权防御审计。

### [Student-t Quantization Formats v1](https://arxiv.org/html/2405.03103v1)

原榜 #400。§3 和原表比较用 t 分布拟合、格点配置及受测 checkpoint 的质量。较好的拟合不证明任意张量或激活分布，码本表示、scale、packing 与目标硬件计算单位均需独立验证。

### [PTQ4SAM v1](https://arxiv.org/html/2405.03144v1)

原榜 #420。§§3.2–3.3 把双峰归并和激活分配当不同操作。§4 比模型、校准与精度配置，不能按一个分割分数迁入任意视觉模型，更不能将理论比特数等同执行加速。

### [Scale and Precision Evaluation v1](https://arxiv.org/html/2405.03146v1)

原榜 #422。§§2–3 固定受测模型编组、量化后端和任务版本，比较推理与生成类别的误差和若干负例。参数量、实际显存与吞吐不是同一分母；不同底座其训练目标也会共变。

### [Oracle-Checker Evaluation v1](https://arxiv.org/html/2405.03170v1)

原榜 #434。§§2–4 分别构造实体提取和语义等价的辅助测试。合成关系和选定字符串人口内的失败是对任务行为的观察，不证明模型真正运行给定算法或可泛化到所有开放问法。

### [Paraphrased Vision-language Retrieval v1](https://arxiv.org/html/2405.03190v1)

原榜 #442。§§3–5/T3 分别对照普通配对、查询扩写和不同训练库，语义名称/关系改变可能不是等价改写。局部 recall 的差分不能当图中事实或任意语言迁移证据。

### [Mind the Synthetic–Real Gap v1](https://arxiv.org/html/2405.03243v1)

原榜 #467。§§4.2–4.4 用冻结/迁移对照读层重要性与减量，受测设定仍同时依赖合成生成器和域分布。哪层有差额不证明所有下游任务、生成器或数据修改共享因果解释。

### [Lifelong Prompt-based Knowledge Editing v1](https://arxiv.org/html/2405.03279v1)

原榜 #484。§§4.1–4.4 分开存储、重检及调度，检索判别未达阈值时不能将编辑无差别施加。评价需分新事实成功、旧命令误激活与外部记录过期。

### [Bayesian Low-rank Adaptation v1](https://arxiv.org/html/2405.03425v1)

原榜 #560。§§2.1–2.2/3 在选定的 LoRA 参数与训练节点上拟合近似均值/协方差，分开预测校准、准确和采样花费。低秩参数子空间及划分固定，不能自动代全模型不确定性。

### [AnchorGT v1](https://arxiv.org/html/2405.03481v1)

原榜 #583。§3.1–3.2 与 §5 比 anchor 选择、邻域以及有限图的成本质量。图结构改变时选集和读口都要重验；达到所测完整注意力分数不等两运算相同，也不给语言 token 流的吞吐结论。

### [Wanda pruning v3](https://arxiv.org/html/2306.11695v3)

原榜 Replacement #851。v2 Tables 17–20 已有五种子、60%／80% 稀疏和 5-shot MMLU。v3 App.D.1/Table 17 新增在共用校准集和 50% 稀疏下比较校准条数。困惑度与部署路径实测分开。校准人口改变后，小样本读数不提供质量或延迟上界。

### [Circuit Component Reuse v3](https://arxiv.org/html/2310.08744v3)

原榜 Replacement #914。旧版已提出可复用组件模式，v3 正文/Appendix Figs.4/6/7/15 扩展拆读路径、注意力归因和替换后的匹配变化。按当前人工颜色和名字输入测试，互换影响局部输出不识别唯一电路。

### [Entity Binding v2](https://arxiv.org/html/2310.17191v2)

原榜 Replacement #925。核新增 Appendix I/Table 4 的三项实体属性与同模型位置、关系变化对照。已有双项 activation intervention 控件不重记；受控新输入可改变可观测读口，不能给任意复杂关系计算或基座通用保证。

### [Linear Alignment v2](https://arxiv.org/html/2401.11458v2)

原榜 Replacement #992。v1 Fig.5 已有 Mistral 混合系数扫描。v2 §4.3/Table 1 新增 Vicuna 与 Mistral 在单 A800 上对照普通推理、偏好提示和逐 token 线性调节 logits 的 token/s 与平均显存。实际 Eq.10 和算法 C 处理有、无偏好条件的向量，读数受固定模型、标签和提示影响。

### [MetaAligner v2](https://arxiv.org/html/2403.17141v2)

原榜 Replacement #1076。v1 §4.4/Fig.3 使用 2,700 条 IMHI 响应和 3 个监督、3 个未见目标。v2 Fig.3 使用 2,700 个 UltraFeedback 查询、Llama2-Chat-70B 的输出和 4 个监督、6 个未见目标。保留新版拓宽范围后的本设置对照，跨版本结果不能归因于任一变量。

### [OpenAI 图像来源研究访问](https://web.archive.org/web/20240507103645id_/https://openai.com/index/understanding-the-source-of-what-we-see-and-hear-online)

北京时间本窗的原文章实际于 UTC 10:36:45 可读。已经使用的 DALL·E 3 C2PA 数据声明、以后计划给 Sora 的凭证与本日向科研人员开放申请的图像来源分类器分开。签名的可核元数据提供生产方声明，分类器只是对输入产生检测分数。作者内部对照主要是 DALL·E 3 与若干非生成样本，跨生成器与处理输入的表现改变，不能作为确证来源或判断授权的凭据。此处采用防御验证条件，没有推断未公开分类方法或公开运行时。

### [Libra v2](https://arxiv.org/html/2109.11762v2)

原榜 Replacement #754。v1 已有按模型通信重分配各维带宽的核心。v2 §§IV-D–F、VI-B–C/Figs.17–18 将估价参数和按工作负载加权的步时放进设计目标。对照使用 ASTRA-sim、给定 TP/ZeRO-2 与网络参数，分开等带宽资源和等价格的比较。组网形状、工作负载权重及供应商价格会改变选择，模拟估价不给生产采购和端到端倍率承诺。

### [LLM-grounded Video Diffusion v3](https://arxiv.org/html/2309.17444v3)

原榜 Replacement #896。v2 已有语言布局到视频扩散的两层结构，v3 §4、§5 Table 3 在相同 GPT-4 布局上增加 attention 与版面 mask 的质心对齐项并消融，对顺序运动帮助更明显。Table 1 的计划准确和 Table 2 的最终视频检测读数各有误差，附录 A.5 的遮挡/运动失败仍存在。未由基座复用推出任意画风或长视频能力。

### [Compressibility of Quantized LLMs v2](https://arxiv.org/html/2403.01384v2)

原榜 Replacement #1044，先前 [v1 PDF](https://arxiv.org/pdf/2403.01384v1) §3.1.2 的推断在 v2 §III-A 加上矩阵内信息均匀重要的理想前提。量化决定离散值分布，Zstandard 再单独无损编码。tensor-wise/channel-wise 的指定模型读数仅验证该工作点，码长受实际符号及存储粒度影响，推理获益还要付解码与搬运费用。由熵不能独立认证任务精度。

### [Llama Cookbook #488 主支合入](https://github.com/meta-llama/llama-cookbook/pull/488)

PR 首公开 UTC 05-06 12:38:35，属 BJT 05-06。UTC 05-06 18:07:07 主支合入属本窗，厂家 [精确补丁](https://patch-diff.githubusercontent.com/raw/meta-llama/llama-cookbook/pull/488.patch) 用 `tasks.TaskManager(include_path=...)` 取代旧全局正向路径注册并注入 `simple_evaluate`。此处只记版本兼容的执行边界，补丁不证明任何任务的前后结果等价，也不改变首公开归属。

### [Early Transformer 侦测可提前冻结的稀疏掩码](https://arxiv.org/html/2405.02353v1)

原榜 New #47。§§3–4/Fig.3/Table1。先比较连续 epoch 的权重掩码距离，停在趋近稳定的位置重训练稀疏子图。仅验证固定视觉 Transformer、数据及训练范式，重训开销和显存各算，不以早收敛判 Transformer 通用吞吐。

### [状态空间模型的界独立约束初始化和正则](https://arxiv.org/html/2405.02670v1)

原榜 New #183。§§4.1–4.3 以固定线性时不变模型的序列泛化界提参数规模/谱初始化，以模型动态块的范数提出不同于权重衰减的惩罚。理论限制带稳定和数据条件，训练对照不证明非线性大模型或任意长 Context 保证。

### [多轮 SQL 用 AST 编辑链保留前序状态](https://arxiv.org/html/2405.02712v1)

原榜 New #209。§§3.1–3.4/Fig1/Table2 与 §4。对前序和当前 SQL 的语法树构造有限 edit 序列，按同一解析/提示环境比整段重写。上轮错误会传递，限普通分析查询和所测文本数据；未连接数据库。

### [NeuronaBox 保留真实训练栈而模拟缺席 ranks](https://arxiv.org/html/2405.02969v1)

原榜 New #336。§§2.1–2.4/3.1–3.2/Figs2–3。真实子集在同脚本、DNN 框架和 NCCL 上跑，仿真其余节点在 collective 消息 DAG 上的交换，计拓扑和测试延迟。等质/代表节点覆盖及当前有限 POC 决定是否可推扩展，模拟结果不代表真实加速集群。

### [检索后把 passage 压成语义图概念](https://arxiv.org/html/2405.03085v1)

原榜 New #391。§§3.1–3.2/Fig2、§4。AMR 解析放在检索段与生成之间，通过概念裁减 input 而不重训练检索。原选中过滤的 QA 配对和开放域题目标清，解析缺边、丢失上下文和额外运算须实算，图的简洁不能保证答案依据仍在。

### [LoRITa 训练时用因子化，推理时再压缩](https://arxiv.org/html/2405.03089v1)

原榜 New #392。§§4.1–4.2/Figs1–2/Tables1–2。训练以多个线性因子构成过参数化权重，再合成和按谱截断。训练增量计算与压缩后的稠密/低秩运行分开；MNIST、CIFAR 和有限网络下对照，不由此推广到任意结构。

### [无线 MoE 的局部专家选择付通信尾部](https://arxiv.org/html/2405.03131v1)

原榜 New #412。§§II-B–E/III/IV。终端执行一部分受路由 FFN，按上下载、GPU 计算和最慢活跃专家估计时延，再用有成本的选择规则；控制变量依链路和小实证/时延模型。实地部署证据限原测试。与后来的 2411.06681 同族扩展保持不同原件。

### [动态训练样本剪枝验证遗漏代价](https://arxiv.org/html/2405.03228v1)

原榜 New #461。§§3.1–3.4/Figs1–3。动态变更被用样本集、用被裁样本观测内部泛化及损失，保独立测试学习的不同角色。固定 CIFAR、ResNet/VGG、剪枝周期和训练步，不把样本短期 loss 当跨域泛化。

### [跨模态对比蒸馏先核对齐人口](https://arxiv.org/html/2405.03355v1)

原榜 New #525。§§3.1–3.2、4/Tables1–3。用对比目标消费不同模态配对，分析分布差距导致的课外迁移误差，再比同家族视觉教师和学生。差距估计与任务精度不同，成对小视觉数据和有限模型下才有证据。

### [WebInstruct 挖取自然问答并保数据变更分母](https://arxiv.org/html/2405.03548v1)

原榜 New #618。§§2.1–2.4、3–5/Tables2–4。先定 Common Crawl 页面召回，再抽取已存在问题答案并按作者模型精洗；MAmmoTH2-Plus 另常用公开监督数据，不把 Plus 的收益归给初始 web corpus。数据域、过滤偏差和训练/评估污染仍限受测检查。交付不据早 raw Git 对象。

### [Collage 让 BF16 主值和舍入余量分担更新状态](https://arxiv.org/html/2405.03637v1)

原榜 New #650。§§2.2、3.2、4.1–4.2/Algs1–2、§5/Tables2–5。两份低精度分量表示主值与舍入剩余，Fast2Sum 需舍入和输入尺度条件，EDQ 投影读实际更新是否接近意图。参数更新、优化器 moment、前反向精度分开；限定 BERT、RoBERTa 和 GPT/OpenLLaMA 的设置，不许诺任意 FP8、所有算子无损或全链路加速。

### [Cross-encoder 的离线打分近似与检索花费](https://arxiv.org/html/2405.03651v1)

原榜 New #658。§§2.1–2.2/3.1/Figs.2–5。离线为可组合索引学习低秩代理，再按检索调用预算逐步重排，分别测固定目标表与新语料的可迁移代理。固定 recall@k、索引时长、cross-encoder 调用次数和任务。Ch76 已覆盖检索和精排需要分开验收的条件。

### [IceFormer v1](https://arxiv.org/html/2405.02842v1)

原榜 New #282 与 [BJT 05-07 当日作者页](https://web.archive.org/web/20240507015131id_/https://yuzhenmao.github.io/IceFormer/) 同家族。§§4.1–4.3/5 将不等范数的键映射后，按近邻索引寻找可能有高内积的候选，随后仅在候选上归一化。保原分数排序的映射本身不能让稀疏输出等价，索引近似、因果可见范围与未取集合的权重都影响结果。CPU 对照分开索引成本、实际长上下文耗时和 LongEval/Qasper 质量，Ch45 已覆盖先选支集再验精度的责任。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。

- Anthropic、Google/DeepMind、FAIR、Kimi、Z.ai、百度及 MiniMax 的同期日级研究档未恢复。取得本窗可读原目录或能绑定当日的具名官方技术原件时，重开 §2 对应行。Seed 的 5 个目录条目、29 个 Blog 条目未返回，需可取得的同期原目录或原件重开。
- 腾讯混元与其他用户明确暂停的身份本次无请求。仅在用户明确恢复该范围或提供获准原件后重开。

## 6. 复核

复核者：`/root/weekly_projects`

结论：通过

独立核查了 05-07 北京自然日原榜、每日来源及具名工程停点。02:47Z、15:03Z 原榜的 1,195 个顺序 ID 一致，New 680、Cross 63、Replacement 452。对账最终 55 个候选的表证、精确版本、源日期和职责。保留先公开后合入的两个时钟角色，抽看前后原稿、机构渠道、受限科技范围以及安全排除。只用可见原件给证据。

最初 42 个家族在源证据中核对，另复核作者对 13 个实际遗漏的补入。对照 R851 原校准人口、R992 逐步 logits 及单 A800 资源比较、R1076 两版不同数据人口和新增目标；未重评原机制。IceFormer 01:51Z 原作者完整网页和同日 New #282 属一个材料家族；一月 Git 仅有 README 身份，对早期公开保留具体边界。N650 数值分量、N336 虚拟 collective 与 N658 索引分层均限作者实证。

`/root/weekly_org` 已通过 Ch21 写前与写后的实际复核。本次回读 Lory v1、整文件差分和暂存索引，实际 Ch21 只增加一段及空行，写前 ad9b51b2、实际 8eaa499b、索引 23f2d2d1；首段前向依赖、后续分段上游条件与推理 Table 9 角色分清。其他 Books 处置以各行限制为准。

V3、55 个表证配对、Markdown 本地链接与标题锚点、工作树及索引空白通过。§5 的归属和不可用原件保持终态隔离。
