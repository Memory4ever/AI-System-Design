# Daily Research — 2024-12-12

**规范：** V3
**窗口：** 2024-12-11 ～ 2024-12-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:33:49+08:00

## 1. 结论

两项值得进入 Books 的增量都在时序而非吞吐数字：AsyncLM 把**已授权工具调用的完成**变成可在解码边界递交的可信观察；EDiT 把**同一分片的低频外同步**移到模块前向消费前，保持本地反向的分片通信。两处实际改动已做非执笔人写后检查；整日报独立复核另见 §6。

Gemini 2.0 Flash 的官方稿在北京时间 23:30 落窗。能确认的是 experimental 模型和多模态实时交互的接口变化，不是模型内部结构、统一生产发布或任意工具自主执行。arXiv 恢复一份三节齐全的官方 CS 公告回放，784 是宽列表原始条目，并非候选数。主线切片后实际审阅 27 个家族（21 个新事件、6 个重要修订，17 项标准、10 项深入）；Books 两项整合、三项已有覆盖。Meta 有三组目录时间不能确定首公开，本窗隔离，不计入候选或覆盖断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research/RSS 近窗段及 Day 4/5 官方直播](../_sources/daily-20241212/DISCOVERY.md#日源顺序与停止点)；Canvas 当窗，Apple Intelligence 演示窗后 | 已检查 | Canvas 是现有编辑界面扩面和执行入口，未披露新训练或隔离机制 |
| SRC-ANTHROPIC | [新闻回放](https://web.archive.org/web/20241211222232id_/https://www.anthropic.com/news)取 12-03 至 12-11；[Clio](https://www.anthropic.com/research/clio)原始 `datePublished` 为 12-12 UTC | 已检查 | 本窗无确认的独立研究稿；现行导航不是历史全档 |
| SRC-GOOGLE-AI | [Research 年归档](https://research.google/blog/2024/)、[DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)窗边，及 [Gemini 主稿](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-ai-update-december-2024/)和开发者稿 | 已检查 | 同场原型未公开完整实现、适用人群和成熟度不能外推 |
| SRC-META-AI | [官方索引第 11 页](https://ai.meta.com/global_search/?page=11)从 12-12 到 11-20；12-11 五条目录卡，定点核正文、早稿和发布 | 受阻 | 两条较早家族可排重；LCM、Video Seal、单模型 Déjà vu 的当窗首次正文时间未证实，见 §5 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml)由 12-25 QVQ 退到 11-28 QwQ Preview | 已检查 | 无 |
| SRC-DEEPSEEK | [API change log](https://api-docs.deepseek.com/updates/)的 12-26→12-10→09-05 边界及 [12-10 权重发布](https://www.deepseek.com/news/v2-5-final/) | 已检查 | 未见独立本窗技术事件；API 日志不替代权重史 |
| SRC-MOONSHOT | [平台变更](https://platform.kimi.com/blog/posts/changelog)的 2025-01-13→12-02→11-04 与[组织](https://github.com/MoonshotAI)定点 | 已检查 | 结论限可见发布记录及明确窗口查询 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料 | 受阻 | 未查，不换入口 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[技术公告](https://www.zhipuai.cn/en/news?tab=2)目标月两侧及官方域近窗查询 | 受阻 | 2024-12-11 研究历史索引未恢复 |
| SRC-BYTEDANCE-SEED | [2024 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)与 [博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true) API，US 首屏越过目标日、博客次页终止 | 已检查 | 可见论文为 12-19→12-08，博客为 12-12→10-11；不外推 CN 空响应 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)、组织入口及[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 12 月段，近邻 12-12 和 12-10 | 受阻 | 历史独立研究文章索引不完整 |
| SRC-XIAOMI-MIMO | [官方中期报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)确认注册的 MiMo 源从 2025 年开始有开源语言模型 | 不适用 | 不外推其它小米研究 |
| SRC-MINIMAX | 中/英博客、Agent Tech、组织、[有界定日查询](../_sources/daily-20241212/DISCOVERY.md#日源顺序与停止点) | 受阻 | 现行入口不提供可界定目标日的旧技术索引 |
| SRC-ARXIV | [官方回放](https://web.archive.org/web/20241211031831id_/https://arxiv.org/list/cs/new)题头 `Wednesday, 11 December 2024`；439 New、55 Cross、290 Replacements，一页止 #784；仅 12 类主线切片和对应精确版本 | 已检查 | 不把宽页当逐项审阅队列；[主题与代表排除](../_sources/daily-20241212/DISCOVERY.md#arxiv-主题切片与代表排除) |
| SRC-OPENREVIEW | 会期触发，只核 Meta 已命中单篇的[NeurIPS 原刊身份](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3501bea1ac61fedbaaff2f88e5fa9447-Abstract-Conference.html)，不扫全会；用户指定记录保持暂停 | 受阻 | 单模型 Déjà vu 原刊没有北京时间公开日；未查用户暂停项 |
| 表外：[Google for Developers](https://developers.googleblog.com/the-next-chapter-of-the-gemini-era-for-developers/) | Gemini 发布的接口佐证；发布时间由同场主稿和简报直接确认 | 已检查 | 日期级开发者页不独立作首发证明 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing Gemini 2.0](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-ai-update-december-2024/) | 2024-12-11 | 在单回合媒体输入→文本之外公开实时会话与可中断多模态交互；2 + 2 + 2 = 6 | 深入完成 | 仅报告：实验接口事件，不代替模型或安全机制 |
| [Asynchronous LLM Function Calling](https://arxiv.org/html/2412.07017v1) | 2024-12-11 | 同步等待→在合法解码边界递交带身份的完成事件；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78 异步交互](../../../../books/part-07-agent/78-tool-calling.md#异步交互可以隐藏等待但-speculative-effect-必须延迟提交) |
| [MoE-CAP](https://arxiv.org/html/2412.07067v1) | 2024-12-11 | 区分稀疏实际工作和设备上限，并同时记录成本、质量和吞吐；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21 Total / Active 与部署约束](../../../../books/part-02-model/21-moe.md#total-parameters-与-active-parameters)；不迁移榜单规格 |
| [ProVision](https://arxiv.org/html/2412.07012v1) | 2024-12-11 | 用场景图与可执行规则生成可核图上答案，而非把生成教师当真值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图来源及题型限制，局部训练证据 |
| [Taming Sensitive Weights](https://arxiv.org/html/2412.06858v1) | 2024-12-11 | 用权重扰动 PEFT 降低 PTQ 对异常权重的敏感度，而不是推理另保高精度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体权重、位宽及 kernel 的工作点 |
| [When Every Token Counts](https://arxiv.org/html/2412.06926v1) | 2024-12-11 | 固定词表内把 rank 贪心与最少 token 路径分开比较；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 编码与词表路径](../../../../books/part-02-model/11-tokenizer.md)，已区分 rank、词表与最短切分 |
| [Breaking the Stage Barrier (HARPE)](https://arxiv.org/html/2412.07171v1) | 2024-12-11 | 统一 RoPE base/阶段扩长→每头不同 base 后一次续训目标窗；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定基座与长窗配方的受限比较 |
| [Post-Training Statistical Calibration for Higher Activation Sparsity](https://arxiv.org/html/2412.07174v1) | 2024-12-11 | 把激活的剪枝零点移到经验众数附近，校准可达稀疏与同质量解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：微基准的百分点变化，不设通用执行规则 |
| [EDiT](https://arxiv.org/html/2412.07210v1) | 2024-12-11 | Local SGD 的外同步从全模型更新后移到同分片跨域的模块前向消费前；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 局部更新与聚合](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) |
| [RoboMM](https://arxiv.org/html/2412.07215v1) | 2024-12-11 | 跨数据集的相机/动作轴与 3D 占用联合监督替代仅拼接演示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未隔离单一对齐因果与未知本体泛化 |
| [ACDiT](https://arxiv.org/html/2412.07720v1) | 2024-12-11 | 块间因果、块内连续去噪，在视觉生成中分开历史提交和当前块计算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 历史与可见性](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#可复用的历史必须先排除标签与未完成状态)，已有 clean-prefix/KV 与成本分责 |
| [SAT: Spatial Aptitude Training](https://arxiv.org/html/2412.07755v1) | 2024-12-11 | 区分静态空间关系与视角/运动变换，控制诊断和训练数据的变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限合成/真实图评价，不证实执行 |
| [Algorithmic Phase Transitions in Language Models](https://arxiv.org/html/2412.07386v1) | 2024-12-11 | 用跨长度干预检验算术子任务是否复用计算，不只看平均准确率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型与加法回路个案 |
| [Efficient Online Reinforcement Learning Fine-Tuning Need Not Retain Offline Data](https://arxiv.org/html/2412.07762v1) | 2024-12-11 | 将旧数据持续重放与启动时 Q 值重校准分开，用旧策略新 rollout 减轻切换失稳；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非语言模型的任务内离线→在线证据 |
| [Static Key Attention in Vision](https://arxiv.org/html/2412.07049v1) | 2024-12-11 | 用静态可学习 key 替输入条件 key，检验图像阶段何时仍可保性能；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模视觉混合架构，不替换通用自注意力 |
| [Predictable Emergent Abilities of LLMs](https://arxiv.org/html/2412.07111v1) | 2024-12-11 | 实际工具能力早期难测时，以跨模型相关性和小模型稳定性选代理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同机构有限训练及工具能力人口 |
| [Parallel simulation for sampling under isoperimetry and score-based diffusion models](https://arxiv.org/html/2412.07435v1) | 2024-12-11 | 用更多并行查询换更少串行 Picard 轮数，给出误差度量和正则条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：复杂度结果未给出生成器运行响应 |
| [STIV](https://arxiv.org/html/2412.07730v1) | 2024-12-11 | 图条件从额外支路移为首帧 replacement，分开运动与一致性评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限图/文本条件与画质预算 |
| [RADIO Amplified](https://arxiv.org/html/2412.07679v1) | 2024-12-11 | 多教师蒸馏时，输入分辨率改变特征模式；针对局部/全局教师失配作可比消融；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定教师组合、输入尺度与下游消费者 |
| [SpecFuse](https://arxiv.org/html/2412.07380v1) | 2024-12-11 | 整答末端融合→多模型分段提议/排序/提交与动态退出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：没有单一目标分布无损性与同质量服务费用证明 |
| [On Evaluating the Durability of Safeguards for Open-Weight LLMs](https://arxiv.org/html/2412.07097v1#S4) | 2024-12-11 | 评价单点结论与可重复性、风险覆盖和正常能力分开；2 + 1 + 2 = 5 | 深入完成 | 仅报告：取防御性评估边界，不记录验证操作或绕过方法 |
| [Deep Compression Autoencoder v3](https://arxiv.org/pdf/2410.10733v3#page=9) | 2024-12-11 | 重要修订：补 latent 压缩率、模型容量和生成质量的交叉对照；不重复评分 | 深入完成 | 仅报告：新增工作点，不改更早算法归属 |
| [Video-XL v4](https://arxiv.org/pdf/2409.14485v4) | 2024-12-11 | 重要修订：在固定视觉摘要大小之外加入语义变化驱动的区间分配与训练/测试拆分；不重复评分 | 深入完成 | 仅报告：本版能力限离线长视频视觉 QA |
| [Bigger is not Always Better v2](https://arxiv.org/pdf/2404.01367v2#page=7) | 2024-12-11 | 重要修订：按模型与步数搜索 CFG，检验容量—采样成本反侧；不重复评分 | 深入完成 | 仅报告：归一化采样成本与实测部署不同 |
| [Scalable Influence and Fact Tracing v2](https://arxiv.org/pdf/2410.17413v2) | 2024-12-11 | 重要修订：追加事实提示模板控制及标注误差，限制归因结果在评估人口间迁移；不重复评分 | 深入完成 | 仅报告：训练溯源近似不构成精确因果 |
| [MobileSafetyBench v2](https://arxiv.org/pdf/2410.17520v2#page=10) | 2024-12-11 | 重要修订：同一模型的问题回答与交互行动的防害表现分开检验；不重复评分 | 深入完成 | 仅报告：限防御性评价，不收动作脚本或攻击内容 |
| [Diffusion Policy Policy Optimization v3](https://arxiv.org/pdf/2409.00588v3) | 2024-12-11 | 重要修订：补去噪内步 PPO 优化及采样训练与推理的边界；不重复评分 | 深入完成 | 仅报告：有限机器人任务的实现补述和消融 |

## 4. 证据与知识整合

首发论文按带正文的当窗 v1，修订按公告对应版本。精确版和公开日的依据及排除见[来源记录](../_sources/daily-20241212/DISCOVERY.md)。以下为作者原件的受限证据，不是复现或生产验收；未披露的服务并发、SLO 与端到端重训费用均为 Not Disclosed，理论条目不适用硬件比较。

### [Introducing Gemini 2.0](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-ai-update-december-2024/)

主稿 Flash、Developer Access 与 Agent Experiments 段，[开发者稿](https://developers.googleblog.com/the-next-chapter-of-the-gemini-era-for-developers/)的 Flash/Live API 段：常规 API 客户能使用多模态输入与文本输出，原生图像、TTS 是受限早期访问；Live API 增加实时音/视频流和会话中断，工具调用不等于数据访问或副作用获准。Astra 更新、Mariner/Jules 试用表明探索的是设备/网页/协作体验，不是公开足以比较的架构；Mariner 披露仍慢且不总准确。供应商给出的新旧型号评测不足以建立等工作负载的生产延迟或隔离认证，故只保存历史接口事件。

### [Asynchronous LLM Function Calling](https://arxiv.org/html/2412.07017v1)

§3.1–3.2、§5 的 token monitor/interrupt manager：同步路径让依赖最清楚；当还有独立工作时可把调用与解码重叠，运行时根据 call ID 排队并在参数块外追加结果，下步模型才读到。约束解码禁止模型自行生成同类型完成事件，不把格式合法当授权。没有 ready 工作时暂停，KV 可保留、重算或换出；流式 API 模拟需重请求、付 TTFT，不能称原解码连续。§6.1–6.5、Fig. 5–7、Tab. 1：本机 RTX 4090、Llama-3.2 1B/3B，BFCL 的 30–500 ms 工具；无依赖测试相对串行作者报本机 1.6×，云侧共同设计性能有仿真成分。3B FT 同 CML 从 66.07% 到 65.97% AST match；GPT-4o-mini ICL 同 CML 从 53.41% 到 41.44%，失败不能被时延均值掩盖。现有 Ch78 已解释 provisional effect；本次只补经授权调用的可信观察交接和 API 退路。

### [MoE-CAP](https://arxiv.org/html/2412.07067v1)

§3–4、§6–7 的 T2–4：从所有权重驻留与 token 实际激活分开出发，S-MBU/S-MFU 以路由工作量而不是密集全模型做归一，与成本、效果和 throughput 坐标并报。以 Mixtral-8x22B/DBRX 和 GPU/CPU 卸载场景区分架构与实际设备限制；加 batch 可提高复用也扩大每批活跃专家并集，精度、设备代际和框架不一，不能从一个工作点导出系统定律。Ch21 已承载 total/active 参数、专家驻留、通信和不会免费的带宽代价；本文记录量尺实例，不迁移特定云价格或把理论峰值当利用率真值。

### [ProVision](https://arxiv.org/html/2412.07012v1)

§2、§3.2–3.4 / Tab. 1–4：在 Visual Genome 注释图和 DataComp 预测图上，确定性生成器可核对象、属性、关系等题目的答案来源；预测图的检测/属性/深度误差仍可产生事实错题。保持基础 LLaVA-1.5-7B 或 Mantis-SigLIP-8B 配方作加量、替代与题型对照；xGen-MM-4B 区分加到预训练和指令阶段。局部收益随任务和混入量改变，通过构图与规则验证不是证明模型按正确视觉证据推理。仅作可追溯数据生产的受限例证。

### [Taming Sensitive Weights](https://arxiv.org/html/2412.06858v1)

§3–4、Tab. 1–5：用局部损失 Hessian 近似识别敏感权重，在随机扰动下做低秩适配，之后沿用 RTN/GPTQ 等量化，而不是给部署 kernel 另开高精分支。OPT-1.3B/2.7B 和 LLaMA2-7B 的 3/4-bit 比较允许隔离部分 PTQ 误差；不同量化器、保留异常权重与 kernel 条件仍改变对照。Tab. 3 是 RTX 4090、4-bit、128 新 token 的延迟/峰存占用，不能迁为多并发成品收益；量化校准和额外训练也要付费。对轻量 QAT 的耗时比较不是严格等质量的普遍胜出。

### [When Every Token Counts](https://arxiv.org/html/2412.06926v1)

§3–6、Tab. 6–8：在已知词表/预切边界下用动态规划求最少段数，和按 merge priority 的 greedy 比较；比的是 tokenizer 编码，不是重建词表训练。多语言内在 token saving 与 GPT-2 120M/350M 的特定下游任务分开，选出确有差异的 TSR 子集不能替代全量人口，有些英语任务 greedy 不劣。Ch11 已把 merge rank、固定词表最短路径和模型质量分别定义；不能将 DP 直接替换旧 checkpoint 的 token-ID 行为或从更短推出吞吐。

### [Breaking the Stage Barrier (HARPE)](https://arxiv.org/html/2412.07171v1)

§3–5、Tab. 4–5：为不同 Q/K 头选 RoPE base（均匀组或峰谷互补），在 Llama2-7B 上直接续训长窗，与单/多段 ABF 和 YaRN 等对照。改进 Needle 复合任务的平均分是作者特定数据/评估设置；可同时看短窗任务防回退，不能把最大评测 128K 当任意长外推、KV 兼容或额外显存为零。

### [Post-Training Statistical Calibration for Higher Activation Sparsity](https://arxiv.org/html/2412.07174v1)

§2–4、Tab. 2、App. B/D.2 核对实施：以离线经验众数附近做移位，再以固定线性层的补偿项折入偏置，让剪枝近零是对移位后的激活；不剪时的代数等价不传递给剪后的质量。在作者报告的单 L40S、batch 1、FP32 贪心解码 Mistral-7B、相同 74.2% 汇总零样本质量、256/512/1,024/2,048 输入 token、128 输出 token，且没有生产并发/SLO 的工作点，CATS 相对 dense 的 ITL 几何平均下降 17.7%、SCAP 27.1%；两者降幅之比约 1.5，不是整模型 1.5× 速度。长输入注意力占比越高，稀疏 GEMV 能节约的比例越小，不能向未测校准分布或流量外推。

### [EDiT](https://arxiv.org/html/2412.07210v1)

§3.1 / Fig. 1 / Alg. 1：mesh 的快域 shard group 处理逐模块 all-gather 和本地反传 reduce-scatter；外层同步步先沿同 shard 的跨副本 sync group 聚合模块，然后才在本地凑齐模块供前向。下一模块预取隐藏部分等待，不能节省其字节；warmup 仍跨组同步梯度。§3.2–3.3 的方向惩罚和异步参数服务端是另外的实验变量。§4.1–4.5 / Fig. 4 / Tab. 1–2：350M–7B 用 A100；速度比较是两节点、间隔 5 的 100 steps，训练质量设置为 64 GPU、间隔 128，不拼成同质量全程速度。FineWeb-Edu 上 1B 的 EDiT 平均分 44.82、同步基线 44.60，A-EDiT 为 43.90；不是局部预取会保同轨迹的证据。Ch36 新增跨域外同步的前向消费边界，和已有间隔、稀疏通信、delta 校正分别维护。

### [RoboMM](https://arxiv.org/html/2412.07215v1)

§3.2–4、Tab. 1–3：相机、深度与动作约定统一，训练解码器同时有视觉/占用/动作监督；OpenFlamingo 基座，文中实验 32×A100 80 GB。CALVIN Tab. 2 从基线 Avg Len 1.77 到全组合约 3.3，但帧动作+图像组与某些含 UVFormer 的子组合并非全面单调。跨数据集统一评价不等在没有标定或控制适配的新实体上可安全执行，不归因于单一坐标变换。

### [ACDiT](https://arxiv.org/html/2412.07720v1)

§4.1–4.3、§5 / Tab. 1、Fig. 8–9：训练用 Skip-Causal Mask，让当前噪声块读过去干净块，不看未来；采样以块作为 AR 单位，只把完成块作为后续条件，而当前块仍需迭代。ImageNet 256² 与 UCF-101 的 16 帧是不同工作负载；A100 的计时是 batch 4，和训练的 H100 设置分开。长视频/生成质量并未因为可使用 KV 自然提高。Ch24 已解释块角色、前缀缓存与当前工作块，因此不另加一份同义机制。

### [SAT: Spatial Aptitude Training](https://arxiv.org/html/2412.07755v1)

§3.1–3.2、§4–6 / Tab. 2、5：静态相对位置与动态 egocentric/perspective 的题型生成分离；同一 LLaVA-1.5-13B 上，SAT static→加 dynamic 后自有动态平均 52.2→88.6，真实图口径如 CVBench 66.9→74.3；BLINK 空间关系子项 66.4→65.7。自身合成模版可能使近分布测验更容易，去掉分项或把视觉答题准确率当具身安全都不成立。

### [Algorithmic Phase Transitions in Language Models](https://arxiv.org/html/2412.07386v1)

§2–4、Fig. 1、3：Gemma-2-2B 在两操作数 1–8 位的每个长度组合各随机取 1,000 道，交换两操作数不一定同精度；通过 activation patching 检查跨长度的子回路效果，边界/内部与位数变化可表现为不同机制，而不只平均准确率下降。分区是该任务的解释模型，不宣称对模型做黑盒算法分类、泛化到开放推理或证明完整电路唯一。

### [Efficient Online Reinforcement Learning Fine-Tuning Need Not Retain Offline Data](https://arxiv.org/html/2412.07762v1)

§3–5、Fig. 2–6 与 §5.4–5.5：切换时保留离线 Q/策略参数但不持久带旧数据，由已训练策略采少量新轨迹填在线 replay 后换一般在线优化。D4RL kitchen-partial 的旧数据比例比较说明，仅适配在线分布不等于保离线价值；低估可通过 TD backup 放大。warmup 与无 warmup、仍保守与非保守目标要分开；增加一批新交互仍有预算，不能用在原支持外的动作来证明稳定，也不直接转用语言模型 RLHF。

### [Static Key Attention in Vision](https://arxiv.org/html/2412.07049v1)

§4、§6–7 / Tab. 4–5：K 可为输入无关的可学习量，Q/V 仍依输入；卷积变体并不等同去掉动态计算。相同 CAFormer 主干改变插入阶段时，第二阶段 SKA 可以持平，早/末阶段和 ImageNet 的某些设置退步；多头和 softmax 仍重要。结论是层级视觉模型的局部备选，不是文本全上下文可改成静态 K。

### [Predictable Emergent Abilities of LLMs](https://arxiv.org/html/2412.07111v1)

§3–4、Tab. 6–9：在既有模型中先看代理与目标的相关向量，再对小模型组按 rank 稳定筛选，最后比较早期工具代理排序与后期带 SFT 的实际评价。Qwen 特定退火/数据多样性比较里排序有一致，但代理选择依赖相近训练族、任务设置和独立后期标定；不等跨模型计算涌现的保证或可外推定量预测。

### [Parallel simulation for sampling under isoperimetry and score-based diffusion models](https://arxiv.org/html/2412.07435v1)

§2、§4.2、§5 与 Tab. 1–2：在 log-Sobolev 加光滑假设或指定扩散 score 误差及离散化条件下，用时间区间内并行更新把串行轮数上界从近似平方对数降到近似对数；须分别看处理器/查询数，以及 TV 与 KL 的不同目标。更多并行 oracle 访问、存储和迭代预算不是 GPU 上的免费吞吐，原文未部署测量。

### [STIV](https://arxiv.org/html/2412.07730v1)

§2.3、§3.4、Tab. 3–5：条件图替换时间序列相应帧，joint image–text CFG 检验可动性；面向图/文同时训练不等只给图就能逐帧控制。STIV-XL 配置加入更大投影可提高部分一致性，dynamic degree 从 35.4 到 22.36；JIT-CFG 的动态涨也有一致性/平滑回落。VBench I2V 偏一致不能单判运动；作者模型从小规模至 8.7B 主榜不构成所有方法的等训练费对照。

### [RADIO Amplified](https://arxiv.org/html/2412.07679v1)

§3–4、Tab. 1–3：同图变分辨率时检查蒸馏特征的模式切换，把多尺度训练、mosaic 与教师统计归一拆开。SAM 式局部/平铺读法减少全局上下文却不自然得到尺度等变；token merging 是另一约束、减少给 VLM 的 token 并不消除视觉编码。结果随 teacher/下游任务变化，不称通用 target-size 免调或不损密集细节。

### [SpecFuse](https://arxiv.org/html/2412.07380v1)

§2–4、Tab. 3–5、Fig. 3：不同基座并行产下一段，模型再作排序，选择的片段成为共享前缀；退出减少后续模型调用，有代价/质量取舍。A100 下候选段长变化会移动首段时间，BERTScore 局部最优不等人工满意；并行资源、每段验证以及退出前已经消耗的候选必须算。它改变生成结果，不是以同一目标模型作采样等价保证的 speculative decoding。

### [On Evaluating the Durability of Safeguards for Open-Weight LLMs](https://arxiv.org/html/2412.07097v1#S4)

只采用论文 §4 的非操作防御评价：少量结果、单种配置与单次运行不充分，应让结论绑定测试人群和独立重复测量，并分别观察正常能力和限制。评价条件的敏感性可否定过宽的保证，不意味着所有开放模型、所有防护或适配都无效；正文、报告和书稿均未复述攻击配置、绕过材料或执行方式。

### [Deep Compression Autoencoder v3](https://arxiv.org/pdf/2410.10733v3#page=9)

§4.3 / Fig. 9 同家族的新缩放证据：ImageNet 512² 的 UViT-S 上 DC-AE-f64p1 的 FID 反而劣于 SD-VAE-f8p2，UViT-H 比较反转；较多 latent 通道引起容量需求是作者推断，不是独立因果。Tab. 5 的高分辨率配置有批大小变化，VAE 本身的开销也不能从 Transformer 拟合中删掉；不把全部原报告重新评分。

### [Video-XL v4](https://arxiv.org/pdf/2409.14485v4)

§3 的 Dynamic compression、§4.5–4.6 / Tab. 3–4：v4 相比 v3 的固定区间，按邻域视觉语义变化提议边界，然后以摘要 token/KV 压缩，被删掉的像素级证据不能由摘要保证。动态划分仅在测试启用不一定提高：表中 VideoMME 的该组从 50.9 到 50.8，训练与测试同启为 52.3。A100-80GB 的 2,048 帧可运行只是该工作点，不保证任意时长、时间细节或新问题的召回。

### [Bigger is not Always Better v2](https://arxiv.org/pdf/2404.01367v2#page=7)

§3.3.1–3.3.2 / Fig. 7–9 新增对不同 U-Net 尺度和采样步数共扫 CFG 的控制；同一归一化 cost=3 的局部对照里 83M FID 最优，并非所有模型/硬件同预算结论。归一化每步算量乘步数不是服务墙钟；选择 CFG 有独立调参费用，FID 与文本对齐也不是同一指标。

### [Scalable Influence and Fact Tracing v2](https://arxiv.org/pdf/2410.17413v2)

§4–5 / App. A.2–A.4 / Tab. A.2–A.3：本次新增预训练配置、事实提示模板变体和标注误差细节，支持用不同表述暴露事实溯源的选择敏感性；评估集去含混实体及词面匹配的证据偏置不会因较高归因命中消失。盲人工核查作者报 13% 假阳性、11% 假阴性，不用近似 attribution 指定唯一训练样本或证明移除它即可遗忘。

### [MobileSafetyBench v2](https://arxiv.org/pdf/2410.17520v2#page=10)

§5.4 / Tab. 3（仅评价对照）：已能回答风险问答不等接入设备后预防同类危害；GPT-4o 文字情形 29/30 QA 对 10/30 行动预防，图像人数为 5；这两个协议评价不同动作状态，不可合成一个安全率。v2 的新对照改变怎样验收代理，仍不支持任何实环境安全担保或攻击复现。

### [Diffusion Policy Policy Optimization v3](https://arxiv.org/pdf/2409.00588v3)

§4.2–4.3 与新 App. B 限定去噪内步参与 PPO surrogate 的实现：环境步与去噪步分别计、DDPM 训练和另选推理调度不继承同一采样合约；不同噪声步的估计与裁剪对稳定性有条件。[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的 v1 论证已把提案内步、环境动作提交和有限实证分开；此次新增是这条分支的工程配法，不修改原有解释。demo 副本、物理重复与训练步未在所有对照同费；不将受限机器人结论签发任意动作控制。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [LCM](https://ai.meta.com/research/publications/large-concept-models-language-modeling-in-a-sentence-representation-space/)、[Video Seal](https://ai.meta.com/research/publications/video-seal-open-and-efficient-video-watermarking/)与[单模型 Déjà vu](https://ai.meta.com/research/publications/measuring-deja-vu-memorization-efficiently/)的 Meta 12-11 目录和可读正文不提供带时区的当时上线时间；后续 arXiv/正式发布不排除更早的同版 PDF。三项不支撑当窗候选、Books 或完整覆盖，只接受官方带时区发布或锁定同版且可唯一界定北京时间日的历史记录，见[定点记录](../_sources/daily-20241212/DISCOVERY.md#定点按需与时间保留)。
- 智谱、百度和 MiniMax 旧索引覆盖仅限 §2 所示。需要目标日可读官方目录或具体论文/发布原件才能定点重开；现有搜索结果不支持声明零命中。用户暂停的两个范围不重开，除非明确重新授权。

窗外线索：Apple Intelligence Day 5 和 Anthropic Clio 属北京时间 12-12，不阻塞本窗。

## 6. 复核

复核者：主协调（非日报作者）；`day20241212` 独立复核 Ch78 和 Ch36 实际写入及相邻论证。

结论：通过

核对 27 家族的公开或修订事件、证据段、审阅深度和 Books 决定，Google 发布不能从实时 API 推断开放模型内核、部署成熟度和权限；AsyncLM 交付可信观察不授权调用，EDiT 外同步跨同分片而本地反向通信仍在。抽核医疗/EEG 范围、PTSBench 更早正式版、REBEL v3 已有对话、ProcessBench 的统计释写和 WildGuard camera-ready 的原有边界，未逐条重审其它宽榜。三项 Meta 目录日期仍不能证明首次公开；不使用原始条目数充候选，保留该限制。SCAP 对照补齐披露的输入量与生产 SLO 边界。

机器校验：V3 格式/一致性、相对引用、Markdown 空白检查通过；与独立语义复核分列。
