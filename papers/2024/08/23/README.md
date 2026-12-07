# Daily Research — 2024-08-23

**规范：** V3
**窗口：** 2024-08-22 ～ 2024-08-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:29:40+08:00

## 1. 结论

本窗的几个结果拆开了容易混淆的量：浏览器装载时的中间内存不是 GPU 常驻容量；估算 FLOP、kernel 加速和服务延迟不是同一个指标；输出 JSON 可解析不等于字段类型乃至任务语义正确；检索接近答案也不等于模型能组合证据。29 个去重候选家族都完成对应审阅（24 个窗内正文或技术说明、1 个平台契约发布、4 个重要修订）；Books 纳入判断，所有结果仅限本报告，没有书稿改动。外部缺口保持隔离，独立复核见 §6。

## 2. 来源覆盖

实际入口、分榜停止范围、查询和排除样本见[本日发现记录](../_sources/daily-20240823/DISCOVERY.md)。只做每日来源与具名触发的定点核查，未扫每周来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)的 08-20 GPT-4o 微调至 08-26 webinar；[API 日志](https://developers.openai.com/api/docs/changelog)查 08-20 至 08-29 段。 | 已检查 | 可查技术段未见本窗新主线材料。 |
| SRC-ANTHROPIC | [Claude 平台日志](https://platform.claude.com/docs/en/release-notes/overview#august-22-2024)有 08-22 浏览器 SDK/CORS 兼容变化；另查 [Research](https://www.anthropic.com/research) 目标日模型、解释性与 Agent。 | 受阻 | 平台变更不替代 Research 旧档；未恢复目标日原始研究列表。 |
| SRC-GOOGLE-AI | [Google Research 08 月目录](https://research.google/blog/2024/08/)到 08-22 MediaPipe，读原文；[DeepMind 博客](https://deepmind.google/blog/page/9/)和[出版页](https://deepmind.google/research/publications/page/4/)补可见原域切片。 | 受阻 | Google 官方技术文可确认；DeepMind 完整的目标日出版档未找到，科学应用不纳入。 |
| SRC-META-AI | [FAIR 出版 p13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)查 Lumos 08-20 至 Tango 2 08-23，原域补当日模型史料。 | 已检查 | 只覆盖可见发布页与目标日补检。 |
| SRC-QWEN | [作者 RSS](https://qwenlm.github.io/blog/index.xml)查 08-09 Qwen2-Audio 到 08-29 Qwen2-VL。 | 已检查 | 有时区的相邻材料不属 08-22。 |
| SRC-DEEPSEEK | [官方日志](https://api-docs.deepseek.com/updates/)08-02 Context Cache 到 09-05 V2.5，作者工程原域补目标日模型、训练、推理。 | 已检查 | 只限可见日志及具名作者工程。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)07-31 至 08-28，[官方仓](https://github.com/MoonshotAI)定点补长上下文和 Agent。 | 已检查 | 无当窗具名变化，不用平台日志推断全部研究发布。 |
| SRC-TENCENT-HUNYUAN | 按用户指示暂停官方源与不可分割材料，不走替代入口。 | 受阻 | 仅用户授权变化才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布目录](https://docs.z.ai/release-notes/new-released)及[作者 CogVideo](https://github.com/zai-org/CogVideo)具名检查，区分月内正文和 08-27 5B 工件。 | 受阻 | 没有恢复 08-22 的独立研究档。 |
| SRC-BYTEDANCE-SEED | [2024 年论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)英 0/20/40、中对应；[技术博客](https://seed.bytedance.com/en/research)查同年中英响应。 | 受阻 | 英文可见 47/52 条无当日，不能推出缺失页无结果。 |
| SRC-BAIDU-ERNIE | [研究列表](https://ernie.baidu.com/zh/research/)、[技术博客](https://ernie.baidu.com/blog/zh/)和[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)核 2024-08 版段。 | 受阻 | 官网可见页较晚；千帆服务日志不代替历史研究列表。 |
| SRC-XIAOMI-MIMO | [MiMo 原仓](https://github.com/XiaomiMiMo/MiMo)与首代模型均于 2025 年公开。 | 不适用 | 未将其他小米项目当作 MiMo 源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[作者仓](https://github.com/MiniMax-AI)查当日长上下文、生成和推理；[Video-01](https://www.minimax.io/news/Video-01)的作者日期 08-31。 | 受阻 | 缺目标日官方资料列表；后续具名发布不是本日记录。 |
| SRC-ARXIV | [历史回放与检索](../_sources/daily-20240823/DISCOVERY.md)：CL/LG/AI/CV 分榜、SE 具名定位、CS recent 25/401，以及 DataCite 核心和系统/多模态两个 1 页查询。按 New、Cross、Replacement 区分日期、贡献和版本。 | 受阻 | 缺整榜及 DC/AR/OS/PF、RO/PL/IR/MA 原件的未覆盖替换，DataCite 不证明修订覆盖。 |
| 表外：[NVIDIA Research](https://research.nvidia.com/publication/2024-08_llm-pruning-and-distillation-practice-minitron-approach) | 仅由 Minitron 的 arXiv 项触发，核同题全文机构页与历史权重卡，不扩扫机构。 | 已检查 | 08-21 正文早于本窗；不以 08-22 arXiv 列表重归属。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude Platform：浏览器 SDK 访问支持公告](https://platform.claude.com/docs/en/release-notes/overview#august-22-2024) | 2024-08-22 | 公开浏览器跨源传输支持，但它不解决凭证保管；发布/安全边界例外；1 + 2 + 1 = 4 | 深入完成 | 仅报告 |
| [MediaPipe web 模型加载](https://research.google/blog/unlocking-7b-language-models-in-your-browser-a-deep-dive-with-google-ai-edges-mediapipe/) | 2024-08-22 | 官方披露按需权重上传如何跨越 host 暂存限制；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [StructuredRAG](https://arxiv.org/html/2408.11061v1) | 2024-08-22 | 提示生成的格式合约须按类型和复合结构分层检查；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SeqCoBench: Code Functional Equivalence](https://arxiv.org/html/2408.11081v1) | 2024-08-22 | 同时比较保义与改义的变化，对照词形相似度与模型判断；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DOMBA](https://arxiv.org/html/2408.11121v1) | 2024-08-22 | 模型端权限隔离变为有条件的输出分布约束，而非只看检索 ACL；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Counterfactuals for Attribution](https://arxiv.org/html/2408.11252v1) | 2024-08-22 | 用流畅反事实检验归因，把扰动 OOD 和目标决策翻转拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LVLM sycophancy](https://arxiv.org/html/2408.11261v1) | 2024-08-22 | 固定视觉输入测措辞依赖，并以对应中性查询对照输出；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Making Large Vision Language Models to be Good Few-shot Learners](https://arxiv.org/html/2408.11297v1) | 2024-08-22 | 分开对照选项位置和从示例学习的能力，不用单一 few-shot 分数代替；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [改换位置编码](https://arxiv.org/html/2408.11382v1) | 2024-08-22 | 交换 PE 后的恢复与从头训练对照，限定接口的可迁移性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [First Activations Matter](https://arxiv.org/html/2408.11393v1) | 2024-08-22 | 以输入早期激活选择运行时 MLP 稀疏路径，不等于永久剪枝；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MoE-LPR](https://arxiv.org/html/2408.11396v1) | 2024-08-22 | 旧参数冻结后仍需路由复习，参数保留与实际访问不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EAGLE: Elevating Geometric Reasoning](https://arxiv.org/html/2408.11397v1) | 2024-08-22 | 分阶段区分几何视觉适配与任务推理，视觉全量调优的收益随阶段而变；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TrackGo](https://arxiv.org/html/2408.11475v1) | 2024-08-22 | 单独控制运动作用范围与轨迹，通过 temporal adapter 影响生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Macformer](https://arxiv.org/html/2408.11656v1) | 2024-08-22 | 正系数点积核可走随机特征路径，但误差控制与下游质量仍独立；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CluMo](https://arxiv.org/html/2408.11742v1) | 2024-08-22 | 相同提示数量下让视觉和文本键共同选提示，改变连续多任务路由；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MARLIN 技术论文](https://arxiv.org/html/2408.11743v1) | 2024-08-22 | 已公开 kernel 的单层速度不等于服务速度，新增混合负载模拟对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FocusLLM](https://arxiv.org/html/2408.11745v1) | 2024-08-22 | 各块用当前局部提示产生隐式候选，再交回主模型作为有损记忆；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Mixed Sparsity Training](https://arxiv.org/html/2408.11746v1) | 2024-08-22 | 用随训练阶段变化的拓扑与注意力预算代替全程固定目标稀疏率；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DH-Bench](https://arxiv.org/html/2408.11748v1) | 2024-08-22 | 在给定查询目标时区分基础形状识别与深度/高度推断；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [EE-MLLM](https://arxiv.org/html/2408.11795v1) | 2024-08-22 | 保留图文跨 token 读取，去除 LLM 内视觉自注意力并共用投影对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SEA: Supervised Embedding Alignment](https://arxiv.org/html/2408.11813v1) | 2024-08-22 | 在连接器预训练用 patch 语义目标，而不只用图像级监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Great Memory, Shallow Reasoning](https://arxiv.org/html/2408.11815v1) | 2024-08-22 | 近邻答案可被取到仍不确保基于多项信息推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MEAD](https://arxiv.org/html/2408.11816v1) | 2024-08-22 | 在给定对象属性与动作抽象上只估计候选变化成功率，支撑探索与重规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SubgoalXL](https://arxiv.org/html/2408.11172v1) | 2024-08-22 | 把可检查的中间子目标接入样本选择，区别于按整条证明结局训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TWLV-I](https://arxiv.org/html/2408.11318v1) | 2024-08-22 | 用分开的运动与外观探针控制取帧输入，反驳用单一类别成绩概括视频表征；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MagicDec v2](https://arxiv.org/html/2408.11049v2#A1.SS1) | 2024-08-22 | 重要修订，新加 1024 草稿缓存预算下的深度选择对照；不重复评分 | 深入完成 | 仅报告 |
| [Verifiable by Design: Quote-Tuning v2](https://arxiv.org/html/2404.03862v2) | 2024-08-22 | 重要修订，新增引用专门训练对一般能力的代价对照；不重复评分 | 深入完成 | 仅报告 |
| [Parameter-Efficient Fine-Tuning via Circular Convolution v2](https://arxiv.org/html/2407.19342v2) | 2024-08-22 | 重要修订，新增等参数受限表达及 Llama 指令微调对照；不重复评分 | 深入完成 | 仅报告 |
| [Kosmos-2.5 v2](https://arxiv.org/html/2309.11419v2) | 2024-08-22 | 重要修订，新增冻结视觉编码器的文档 QA 分支及读写/问答分测；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Claude Platform：浏览器 SDK 访问支持公告](https://platform.claude.com/docs/en/release-notes/overview#august-22-2024)

官方平台日志以 08-22 记录 API 响应增加浏览器跨源访问支持。证据是公开的服务端传输政策变更，不是对某个 SDK 包的首发时刻或客户端凭证安全的证明。现行[官方 SDK 的浏览器支持说明](https://github.com/anthropics/anthropic-sdk-typescript#requirements)给出另一层边界：为防长期 API 密钥暴露，浏览器端支持默认禁用。源站给出跨源许可不会建立调用者身份、授权或凭证隔离；两份文档各自只支持当日平台公告和现行客户端安全边界。属需核验的发布/安全契约例外，但不新增通用安全机制，不写入 Books；未测试历史端点或复现配置。

### [MediaPipe web 模型加载](https://research.google/blog/unlocking-7b-language-models-in-your-browser-a-deep-dive-with-google-ai-edges-mediapipe/)

原文 *Overcoming memory limitations* 把装载拆成读取 API、JS 缓存、Wasm 地址空间与 WebGPU 设备内存。Gemma 1.1 7B 的 8.6 GB 是单文件工件大小，不是 GPU 容量；逐权重缓冲区按需传到 Wasm 并上传 GPU，只缩小该中间层的装载工作集。单向文件扫描不能随机跳读，模型权重顺序若与消费顺序不匹配，JS 缓存可能暂留大量未消费数据。在这条浏览器、格式和硬件相关的工程分支中，作者没有披露可比延迟、并发或统一硬件配置，故不把可装载转述为吞吐或显存保证，不改 Books。

### [StructuredRAG](https://arxiv.org/html/2408.11061v1)

§2、图 3–4 用人工检查的 112 道 Wikipedia 题，在温度 0、单线程单节点下分别测试 Gemini 1.5 Pro 和 4-bit Llama 3 8B-Instruct、两种提示及六种输出结构。模型可能输出额外说明、把整数变成字符串，或只在某种复合形状上失败；两种提示不支持一个跨任务的稳定赢家。试验检查的是形状和类型，不检验事实正确、工具执行或长噪声检索，也没对照约束解码，因此只把它作为合约评价设计的局部实证。

### [SeqCoBench: Code Functional Equivalence](https://arxiv.org/html/2408.11081v1)

原 `cs.SE` 当日 New，而 CL/LG/AI 三榜均仅 Cross。§3–5 表 2–3 用变型构造 Python 代码的保义/改义两组，在相同测试集上比较零样本模型分数与表面匹配指标，§5.4 另试 PEFT；代码特训模型较通用模型更强，但对改义子集仍会受表面相似性干扰。AP 不能等同通过执行验证，更不证明任意代码等价；该基于题组的诊断只支持把两类反例分开测，不改 Books。

### [DOMBA](https://arxiv.org/html/2408.11121v1)

§Methodology 的暴露界把公开/授权数据与近似访问自由的假设写入目标，再分析两个模型的受限分布组合；这比在部署时只给检索索引加 ACL 多了一层模型端边界。§Evaluation 使用代用数据而非真实生产权限域。这里的结论是对作者设定的分布、训练隔离和组合条件的防护分析，不是对任意基座、任意访问级别混合、公网系统或最终回答给出泄露保证；模型多份部署与推理开销也不可由理论界推出。只报告这一设计空间，不把它写成现成平台权限措施。

### [Counterfactuals for Attribution](https://arxiv.org/html/2408.11252v1)

§3–5、表 1–3 用独立编辑模型生成流畅文本，检查需要改变多少归因选中的位置才能使预测改选指定标签，并与删除/掩码等扰动的语言模型 NLL 异常比例对照。SST-2 上原始 NLL 的 99 百分位是作者的 OOD 代理；Gemma 微调与指令版的比较显示，粗糙扰动会使结果依赖预测器类型。该检查依赖编辑器、给定对照标签和分类任务，不是归因因果真值；只保留这一反混淆测试。

### [LVLM sycophancy](https://arxiv.org/html/2408.11261v1)

作者先保持图像不变，测不同查询措辞对视觉任务正确性的影响，再使用同一图像与相应中性查询来校准原模型输出；§4–5 覆盖五个异构 VLM，以及 VQA/视觉判断等作者适配数据。该设计能提供语言先验与视觉信号竞争的局部证据，但中性改写本身可改任务，双路模型调用会增加成本，现有实验不是任意视觉任务、实时预算或安全保证，因此不进入 Books。

### [Making Large Vision Language Models to be Good Few-shot Learners](https://arxiv.org/html/2408.11297v1)

§4.3 图 3–4 在保持 5-way gold 位置均衡、或把 gold 固定到不同位置的两个实验中发现 Qwen-VL 偏向早位；meta-task 调优及标签改写实验进一步区分记住类别语义与从给定示例读取信息。表 3 逐个切掉标签扩增和推理候选重选；不把联合改进全归给位置控制。主证据是作者的少样本图像分类和模型设置，不能推出开放生成或所有候选排序的位置无关性。

### [改换位置编码](https://arxiv.org/html/2408.11382v1)

§3.4、§5、§7 对一个约 212M 的多语 encoder–decoder 翻译模型替换绝对正弦 PE，再比较全量微调/PEFT 和从头训练；在所测数据预算内，RoPE 或 ALiBi 可以恢复表现，NoPE 持续受损。该结果说明“结构接口在有限新数据下可重新适配”，并不证明无训练即可换 PE、零损失拉长任何 LLM 或 PEFT 对所有层都够用；局部对照保留在日报。

### [First Activations Matter](https://arxiv.org/html/2408.11393v1)

§3–5 从序列早期激活的重复性出发选择可跳过的 MLP 分量；初始选择与后续执行成本要一同测，而不是只数被跳过的神经元。表 4 用单 A100 80 GB、FP16、batch 1、输入和新输出均 1024 比较 dense、TT、Griffin 与 50% 稀疏 TDA；作者观察到 TDA 减少生成时间，TT 基本不减，任务质量仍依赖模型。这里没有多请求、吞吐 SLO 或普遍输入覆盖，不作生产选型。

### [MoE-LPR](https://arxiv.org/html/2408.11396v1)

§方法和 §消融在 Qwen1.5-1.8B 扩展希腊语、匈牙利语、土耳其语时冻结旧权重、新增专家；只冻结仍观察到旧语能力降低，少量旧语复习后改善，去掉语言先验路由损失仍损失一部分增益。24B 扩展 token 中不含原语复习，复习旧语约 0.138B；结论只限所用语言和译制评测，活跃计算未增加不等于模型驻留与调度没有成本。暂不把配置写成通用 upcycling 方案。

### [EAGLE: Elevating Geometric Reasoning](https://arxiv.org/html/2408.11397v1)

§方法和 Ablation Study 表 3–4 在几何图形这一受限场景分开视觉侧预适配和随后图文推理微调。作者对比冻结、全调、LoRA 三种视觉侧变体，报告前期全调与后期保守更新相对更合适；后阶段直接全调不是无条件增益。证据只支持 GeoQA 等所用语料和所测阶段顺序，不推出通用视觉编码器均应按此冻结、也不把 attention 可视化当作因果机制证明。

### [TrackGo](https://arxiv.org/html/2408.11475v1)

在同一 SVD 骨干上，作者把自由形状区域与希望的运动轨迹分成输入，再将轨迹作为 temporal attention 的条件。§Methodology 的 Table 1 比较同骨干 SVD 派生基线，Table 2 则在相同训练步对照有/无 attention loss、以及无 loss 时移除 mask 的内部验证集 FVD，支持控制分支有作用，但不单独证明每个目标的轨迹误差均下降。训练含未公开内部视频；作者的 A100 离线视频测试不推长视频、遮挡或实时生产。

### [Macformer](https://arxiv.org/html/2408.11656v1)

§Macformer 用随机 Maclaurin 特征近似非负级数系数的点积核，配前后缩放把特征误差控制引入设计；单对核估计无偏不是带随机分母的归一化 attention 无偏。§Experiment 表 2 与 softmax 和 RFA 比较三个 LRA 子任务的训练时间、内存与准确率，机制、复杂度和任务质量分别看；不推出任意核均可替换 softmax 或 LLM decode 会相同加速，故只留这个受限例。

### [CluMo](https://arxiv.org/html/2408.11742v1)

§4–5 让图像和文字各自选最近簇键，再由键的组合选**同一个**融合提示；固定 ALBEF，旧提示冻结。§5.3/Table 2 在 CLOVE-scene 单任务顺序对比 3×3 联合键与单模态 9 键，固定总提示数量后仍观察到差异。不是多模态持续学习的一般保证：任务顺序固定、基座及答题形式特定，提示池按任务扩张的容量和服务成本未被该消融解决。

### [MARLIN 技术论文](https://arxiv.org/html/2408.11743v1)

[04-04 代码仓版本](https://github.com/IST-DASLab/marlin/tree/2f6d7c10e124b3c5fa29ff8d77d568bd7af3274c)已有 kernel 工件、近 4 倍和 batch 16–32 的单层观察。本窗是技术论文，增量是 §5.2 图 14–16 把短序列生成吞吐与模拟 client/server 的 TPOT、TTFT 分别比较：前者 Llama-2-7B/NVIDIA A10 采用输入 64 和输出 64，后者用同模型在 RTX A6000 比较 W4A16 MARLIN 与 vLLM 原 FP16 路径随 QPS 的表现。工作集、量化模型品质及队列状态同时影响结果，另加 2:4 的实验还改变了恢复训练；不把作者结果解释成通用线上 P95 或把既有工件重新归档。

### [FocusLLM](https://arxiv.org/html/2408.11745v1)

§2.1、图 3 将局部尾部提示拼到每个旧块，修改的 decoder 为每块输出一个下一 token 相关的隐藏表示，而不是词表 token；主 decoder 读这些表示和当前上下文。§3–4 在 LLaMA-2/Vicuna 长文本与检索任务中报告外推结果，400K 例主要是 passkey 和 PG19 perplexity，不是任意长文本问答。chunk 粒度、并行工作集和重复局部提示都有成本；无须据此把完整 KV 拓展写成过时方案。

### [Mixed Sparsity Training](https://arxiv.org/html/2408.11746v1)

§3–4、表 3 将 dense warm-up、超稀疏和恢复连接分为不同阶段，动态更替 MLP/线性层拓扑，并用混合稀疏注意力控制预算；对比 dense、tiny dense、固定及 RigL 稀疏对照。GPT-2 在作者估算的约四分之一预训练 FLOP 下保留了多项得分，附录 A.5 不计拓扑更替和部分操作。这个比率不是 A100 的墙钟加速，也不保证更大系统、不同专用 kernel 或能耗；本窗只保留训练日程的局部对照。

### [DH-Bench](https://arxiv.org/html/2408.11748v1)

§3、§4.1 与图 4–5 让 VLM 按颜色、标号、材质等辨认查询目标，分别做基础形状/计数，与深度、高度和遮挡的视觉判断；跨 synthetic 2D/3D 和实景报告差异。简单形状识别的成功不等于关系测量可靠，识别属性变化在所测合成切片不足以解释大部分差异。对照任务、数据形态与答案协议都有限，不能外推到真实环境安全或机器人控制。

### [EE-MLLM](https://arxiv.org/html/2408.11795v1)

作者用文本作 query、图文作 key/value 移除语言模型内的视觉↔视觉 attention，而视觉 token 每层仍通过共享 `Wv/Wo/FFN` 的无 attention aligner，并未提前退出模型。§实验中的 Fig.4 在单 H800、980×980 图像、2–256 生成 token 对照 LLaVA，优势随输出变长收窄；Tab.5 的图像分辨率和训练阶段不同，不能与推理量混用。图像编码器已完成视觉交互是假设，结果不能替代细粒度多图、视频或一般部署测量。

### [SEA: Supervised Embedding Alignment](https://arxiv.org/html/2408.11813v1)

§4 以已存在视觉语言模型产生 patch 伪标签，用词嵌入对比目标直接约束投影后的视觉 token；不只是对整图配说明。§5.3 表 2–3 用原 LLaVA-1.5 数据的对照作归因，不把用 Cambrian 数据的 SEA-PRIME 排名当同一数据的消融；较小骨干和若干任务更受益。伪标签依赖视觉教师，额外训练处理及时间不由不增推理层数抵消；证据不支持所有视觉 token 已获得语义真值。

### [Great Memory, Shallow Reasoning](https://arxiv.org/html/2408.11815v1)

§3、§6、表 4–6 将记忆库中邻居的 token 分布与底模进行插值。Llama-2/3、Mistral 的普通检索结果并非一致提升；oracle 保证正确答案在 k 个邻居之一，不保证只返回正确且完整的证据。在 Llama3-8B 的 HotpotQA oracle 对照中，perplexity 158.26→8.15，但正确率 25.14→49.85%，并未因更易预测 token 就解决跨证据组合。仅限该类 next-token 插值，非一般文档 RAG 的失败结论。

### [MEAD](https://arxiv.org/html/2408.11816v1)

§2–4 把对象与属性作为抽象状态，用作用于某属性的低层行为作为抽象动作；判别模型估计提议变化能否实现，而不是生成全部未来观测。作者用 2D crafting 和 MiniHack 对比有/无同一抽象的 model-based 和 model-free 方法。关键前提是对象映射与基本行为质量，交互可意外改变多个属性，需要重规划；不能从题内迁移推导开放场景或真实控制，保留为 World Model 的可检验分支。

### [SubgoalXL](https://arxiv.org/html/2408.11172v1)

§3、§4.5、§5.1 用 Isabelle 证明环境，在专家迭代中将机器可检查子目标与整条证明回传分开；§5.1 表 2 在固定搜索预算 64 的条件下只比较有无子目标分支，和其他分析分开。结果表明该结构化中间约束有局部价值，但经验来自形式证明语料及 verifier，不是一条通用 Agent 可依赖的可靠性保证。不采用其工作流或评测结果作 Books 通用规则。

### [TWLV-I](https://arxiv.org/html/2408.11318v1)

§2.1–2.4 将动作识别拆成偏外观与偏运动的测试，并固定用于下游公平比较的采帧和输入预算；表 3 的 V-JEPA 与图像编码器暴露不同失败面。作者也说明部分预训练已有部分测试数据域（如 V-JEPA 的 SSv2），探针控制不足以等同预训练数据公平或证明模型普适最优。仅报告评估维度差异，不把模型排名进入 Books。

### [MagicDec v2](https://arxiv.org/html/2408.11049v2#A1.SS1)

相较 [v1](https://arxiv.org/html/2408.11049v1) 已在正文讨论的 1024 草稿 KV 预算，v2 新增 Appendix A.1 图 6 的实际格点对照：用 LLaMA-2-7B-32K，分 TinyLlama 1.1B 和 self-speculation，标出在各长度与 batch 条件下从 1–4 选取的最优草稿长度。增量是这份已讨论预算的额外观测依据，不是首次提出该预算或方法；不将格点最优值外推到其他硬件、模型或线上请求，不改 Books。

### [Verifiable by Design: Quote-Tuning v2](https://arxiv.org/html/2404.03862v2)

[v1](https://arxiv.org/html/2404.03862v1) 已有引用式训练、专门任务与长度约束；v2 §5.2/Table 5 新增检查，同模型训练前后用 `lm-evaluation-harness` 默认设置分测 MMLU、GSM8K、BBH、HellaSwag，作者报告均下降不足两点。引用提升并不替代能力回归检测，局部小降也不等于所有分布无退化；本窗只采新增检查的边界，不改变 Books 对来源身份、正确性或可验证引用的定义。

### [Parameter-Efficient Fine-Tuning via Circular Convolution v2](https://arxiv.org/html/2407.19342v2)

[v1](https://arxiv.org/html/2407.19342v1) 已有循环卷积参数更新；v2 §4.1/Fig.3 新增等可训练参数下的 8 簇二维合成分类，低秩 r=1 与循环结构的效果不同，只是局部表达力反例。§4.3/Table 3 新增 Llama2-7B/13B、Llama3-8B 的四项微调对照，LoRA 用固定 rank 32，C3A 在总体参数更少时部分结果更好。合成严格参数匹配和 LLM 差预算对照不能合并；不据此推 LoRA 一般劣于 C3A、吞吐或硬件部署优势，不改 Books。

### [Kosmos-2.5 v2](https://arxiv.org/html/2309.11419v2)

[v1](https://arxiv.org/html/2309.11419v1) 已把视觉文档转为含框文本或 Markdown。v2 §2.4 与 §3.3/Table 8 新增跨文档/表格/图表的 QA 模型和测试，冻结视觉编码器、只调 resampler 和语言模型，不能把这个训练分支与原有 OCR/布局阅读任务混用。部分对照为单任务微调、数据及参数量不一致；原文并未用同模型无冻结对照证明阅读完全保留，也不等同独立工件首发。只保留本窗修订中任务合同的增量。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- [arXiv 回放及精确入口](../_sources/daily-20240823/DISCOVERY.md#本日续跑来源和筛选边界)尚缺整榜及未恢复分类的精确公告；得到同日官方分榜、当日公告邮件或有日期的版本化作者原稿时，只重开对应分类或具名事件的去重、首公开及版本判断，不以当前片段或登记作全量。
- §2 所列 Anthropic Research、DeepMind 出版、Z.ai、Seed、ERNIE 和 MiniMax 的目标日原始出版页仍有缺口；取得落窗的机构原页、完整分页或具名作者稿后，定点重开相关材料。不影响已单独确认的 Claude Platform 公告和 Google Research 技术文。
- 用户暂停的混元官方入口及不可分割材料、指定 OpenReview `FDruZlKWUb` 及替代入口仅在授权变化后重开；AI for Science 不在本阶段范围。

## 6. 复核

复核者：Codex 主审（独立于本日报作者）
结论：通过

复核全部 14 个日源、NVIDIA 定点触发和 29 个候选；逐项用当日分榜、官方发布或精确修订核日期、贡献、证据边界及仅报告处置。多榜 Cross 的 SeqCoBench 用 SE 原榜 New 确认；核对 MARLIN 早期实现、Minitron 同题机构报告，以及 MagicDec v1 已讨论但 v2 才展示的预算格点。对 Claude 浏览器公告只验传输政策变化和凭证边界，不测试端点，也不把当前默认行为冒充历史 SDK。另按机构重复、明显领域应用、评价混杂、重要修订、撤回/安全等理由分层抽验；未重扫整榜或暂停来源。未证明新的长期 Books 缺口，无书稿改动。V3、链接和空白检查通过。
