# Daily Research — 2023-08-03

**规范：** V3
**窗口：** 2023-08-02 ～ 2023-08-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:15:51+08:00

## 1. 结论

已取到 08-02 的同期 arXiv CS 公告全页。本日 12 个家族已独立复核。DDM 的附录有实质符号改动，但未消除推导冲突；Alignment v3 的比较证明也不采用。AudioCraft 的当日网页证明扩散解码设计说明已公开，不证明权重随 tag 发布。Three Bricks 有窗外同贡献正文，不重列；其余未恢复原档按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1,459 条有日期记录，转北京时间检索 07-27～08-08；仅有 08-01 15:00 的[研讨会报告](https://openai.com/index/confidence-building-measures-for-artificial-intelligence/)，不在本窗 | 已检查 | 限 RSS 可见切片，不外推研究者独立首发 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)的嵌入研究目录切片与 [Alignment 纪年](https://alignment.anthropic.com/)交叉检查；近窗命中是 08-08 同一研究及说明 | 受阻 | 只核可见栏目，完整 Research 历史日档未恢复 |
| SRC-GOOGLE-AI | [Google Research 8 月博客末页](https://research.google/blog/2023/08/?page=2)最早 08-03；[DeepMind 新闻第 10 页](https://deepmind.google/blog/page/10/)相邻为 07-28 RT-2 与 08-29 SynthID；另核出版目录和日期定点查询 | 受阻 | 博客切片无 08-02，论文目录无法下钻至本窗，见[停止位置](../_sources/daily-20230803/DISCOVERY.md#日源停止位置补核) |
| SRC-META-AI | [08-02 AudioCraft 技术发布](https://ai.meta.com/blog/audiocraft-musicgen-audiogen-encodec-generative-ai-audio/)与 [Newsroom](https://about.fb.com/news/2023/08/audiocraft-generative-ai-for-music-and-audio/)同家族；[出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)跨 08-03/08-01 未见 08-02 另篇，第 26 页止于 07-09 | 已检查 | 限现有切片；tag 不等于当日扩散解码权重，参见 §4 |
| SRC-QWEN | [作者发布日志](https://github.com/QwenLM/Qwen#news-and-updates)为 08-03 开放 Qwen-7B；旧入口转至 [Research](https://qwen.ai/research) | 受阻 | 官方发布日志不能代替 08-02 当期 Qwen 研究档 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)未列旧档，公开组织仓与 [Coder 制品](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base)的可见最早线索在 10 月 | 受阻 | 仓库创建不能代替 08-02 机构档 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)可见末尾 2024-05-29；[组织公开项目](https://github.com/MoonshotAI)含 2023 年 3 月项目站仓与 11 月 Cookbook | 受阻 | 创建日期不证明公开稿；同期日档未恢复 |
| SRC-TENCENT-HUNYUAN | 用户维持暂停，未访问 | 受阻 | 仅另行授权恢复，不记作零命中 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)和 [ChatGLM2 作者更新](https://github.com/zai-org/ChatGLM2-6B#更新信息)，32K 为 07-31，默认分支窗口未见提交 | 受阻 | 已知制品不搬日，缺同期研究目录 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)的 2023 切片正反分页 11/11，06-13 与 08-28 之间无条目；技术博客类型 2023 空页，2024 和不限年查询均返回条目 | 已检查 | 限现有论文/博客目录，保留同期未收录原档边界 |
| SRC-BAIDU-ERNIE | [千帆 08-02](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)新增 ERNIE-Lite-4K-0704 LoRA 训练；07-27 已有 SFT/部署，08-22 Prompt Tuning 在窗外；另核当前文心博客及项目仓 | 受阻 | 变更只证平台适配选项；同期文心研究档缺失 |
| SRC-XIAOMI-MIMO | [官方初代项目](https://github.com/XiaomiMiMo/MiMo)及[小米披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)，系列在 2025 年公开 | 不适用 | 仅限 MiMo 项目 |
| SRC-MINIMAX | [技术 Blog](https://www.minimax.io/blog)中英目录、Agent 技术博客和历史披露定点检查，未见 08-02 技术发布原件 | 受阻 | 需要有当日日期的原件，不以现代技术目录证明零命中 |
| SRC-ARXIV | [08-02 同期回放](https://web.archive.org/web/20230802030542id_/https://arxiv.org/list/cs/new) 516 榜位：276 New、43 Cross、197 Replace；完成[具名修订及分类补检](../_sources/daily-20230803/DISCOVERY.md#分类补检与具名差额) | 受阻 | 宽榜已处理；同期精确分榜缺失，唯一 cs.CL 回放是 08-01，cs.CV 的 08-02 目标分页未恢复 |
| SRC-LLAMA-CPP | 按需核 [主线时间切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-01T16%3A00%3A00Z&until=2023-08-02T16%3A00%3A00Z)、PR 合并事件、确版补丁与 [master-4f6b60c](https://github.com/ggml-org/llama.cpp/releases/tag/master-4f6b60c) | 已检查 | 以实际合并/发布筛窗，不继承分支页的日期筛选；未运行当版 CUDA |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Skills-in-Context Prompting v1](https://arxiv.org/html/2308.00304v1) | 2023-08-02 | 分别提供基本技能和组合示例，检验同一模型的长度与任务组合外推；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 ICL](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口) |
| [MetaGPT v1](https://arxiv.org/html/2308.00352v1) | 2023-08-02 | 基于 SOP 以结构化工件约束角色交接；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82 交接合同](../../../../books/part-07-agent/82-multi-agent.md#拓扑的执行合同成员工作视图与交接) |
| [SelfCheck v1](https://arxiv.org/html/2308.00436v1) | 2023-08-02 | 逐步核查结果用于现有样本的加权投票；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 隔离评审](../../../../books/part-07-agent/80-reflection.md#隔离评审上下文也保留最终验收) |
| [Tool Documentation Enables Zero-Shot Tool-Usage v1](https://arxiv.org/html/2308.00675v1) | 2023-08-02 | 用明确工具文档降低特定任务对演示样例的依赖；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 工具资产](../../../../books/part-07-agent/78-tool-calling.md#工具资产的制备复用与文档更新) |
| [LISA v1](https://arxiv.org/html/2308.00692v1) | 2023-08-02 | 用输出标记处的上下文化状态寻址密集掩码读出；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 密集空间输出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出) |
| [COLOR v1](https://arxiv.org/html/2308.00221v1) | 2023-08-02 | 区分消息式水印的逐位提取、序列检出及其错误口径；2 + 1 + 2 = 5，按安全受影响评估范围深入 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 检测单位](../../../../books/part-06-ai-infrastructure/72-security.md#检测单位与生成分布必须对应) |
| [AudioCraft 技术发布](https://ai.meta.com/blog/audiocraft-musicgen-audiogen-encodec-generative-ai-audio/) | 2023-08-02 | 作者在公开发布中提出让扩散式波形读出消费离散音频码，而不将自回归码生成改成全扩散；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当日发布只证明作者提出该接口，未给匹配成本对照；Ch24 已分开建模和波形读出 |
| [Parallel Context Windows v3](https://arxiv.org/html/2212.10947v3) | 2023-08-02 | 重要修订：既有分窗算法新增 RoPE 与四档 LLaMA 的 ICL 对照，不把已有跨窗问答结论重算，不重复评分 | 深入完成 | 仅报告：更换位置编码后可用性的受限验证，没有隔离示例数量或验证可通用的跨段推理 |
| [Fundamental Limitations of Alignment v3](https://arxiv.org/html/2304.11082v3) | 2023-08-02 | 重要修订：重写旧版双分布比较并新增证明；结论的条件与附录记法仍不一致，不重复评分 | 争议 | 暂缓：只保留版本差额和证据冲突，取得原作者勘误或自洽正式证明后定点重开，不进入 Books |
| [Instructed to Bias v1](https://arxiv.org/pdf/2308.00225v1) | 2023-08-02 | 用处理/控制差分暴露指令模型选择的测试盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定任务和输出读法的对照，未识别通用训练因果 |
| [llama.cpp CUDA 输出尺寸修订 #2480](https://github.com/ggml-org/llama.cpp/pull/2480) | 2023-08-02 | 对 CUDA 量化矩阵乘的整块与余行输入读取分派不同模板，补不齐整输出形状的正确性边界；2 + 1 + 2 = 5 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从候选-kernel-到带条件的成本模型)已有形状、尾块合法性与成本的分责；版本修复不授通用性能或兼容性 |
| [Decoupled Diffusion v2](https://arxiv.org/pdf/2306.13720v2) | 2023-08-02 | 重要修订：附录反向均值的噪声项变号，正文同类表达与附录中间步骤未闭合；不重复评分 | 争议 | 暂缓：不采用任何修正版公式，不进入 Books；仅在作者勘误或可核自洽版本出现后定点重开 |

## 4. 证据与知识整合

### [Skills-in-Context Prompting v1](https://arxiv.org/html/2308.00304v1)

v1 Table 1 按同一模型分别比较提示方案，在末字母拼接的 1～2 词同分布测试和 4～12 词外推之间分账。技能说明加组合示例时用 2 个示例，几组基线用 4 个，不是相同提示或等 token 成本。技能说明和示例设计本身也付费；相同技能的更长组合，不证明学到预训练未见技能。Ch8 已将 ICL 定义为改变当前任务接口，不能将测得行为认作参数更新或任意组合能力。本例只保留局部外推。

### [MetaGPT v1](https://arxiv.org/html/2308.00352v1)

v1 §3 把角色间输入输出嵌到需求、设计、任务和代码等结构化产物上。§4.2 Table 2 是七项任务的整框架对照，含两个所有方法都未完的游戏；公布的可执行性评分不能单独归因给 SOP、角色数或审查，改模板和交换产物也消耗推理与维护成本。收本稿机制和新增对照，不把已有仓库重报为公开。Ch82 已要求固定成员可见状态、工件格式及交接条件，并比较单 Agent 基线。

### [SelfCheck v1](https://arxiv.org/html/2308.00436v1)

v1 §3 先为不同解的各步取核查信号，再权重化投票。Fig. 2 在候选数相同条件下对比多数票，Table 1 分开步骤核查和最终答案，整体核查器容易总说正确。收益受候选含正确路径、核查错误相关性和额外调用成本限制，数学数据的观察不是同预算通用修复。Ch80 已区分候选生成、复核与最后验收；同模型评审不成为外部真值。

### [Tool Documentation Enables Zero-Shot Tool-Usage v1](https://arxiv.org/html/2308.00675v1)

v1 §4.1 Fig. 4 控制同一任务中的 doc/no-doc 和演示数，TabMWP、ScienceQA、NLVRv2 的相对收益不一样；Table 1 的 NLVRv2 零样本文档结果也未超过专训参照。文档覆盖减少挑演示的成本，却仍要维护接口、消耗上下文，并核执行环境与权限；§4.2 的命令规划不等于真实执行成功或业务目标达成。Ch78 已拆开文档、候选发现和运行时调用合同。

### [LISA v1](https://arxiv.org/html/2308.00692v1)

v1 §4.1 与 Fig. 3 中，`<SEG>` 承担选择读出位置的作用，不是掩码本体；对应末层语言状态投影后，与独立空间视觉特征一起送入掩码解码器，文本损失与掩码损失各自监督。§5.2 比较直接迁移与使用 ReasonSeg 训练对；§5.4 还改变空间骨干及投影，不能把有限 IoU 结果归为单个词元或通用视觉常识。Ch23 已区分标记处隐状态、网格映射和像素读出，Ch24 不重复另立 owner。

### [COLOR v1](https://arxiv.org/html/2308.00221v1)

[v1 §4.1–4.2、表 1–2](https://arxiv.org/pdf/2308.00221v1#page=5)中，OPT-1.3B 在 C4 新闻样本约 500 token、32 bit 条件下的 91.9% 是逐位准确率，不是整条消息恢复率、检出精度或作者身份确认。论文另以 AUROC 表达序列检出，不能当生产阈值上的误报率；同等长度下更大的载荷和有干扰条件下的提取结果也不同。口径和条件各自保存。Ch72 已区分序列是否有标记、具体消息恢复和来源认定，不增加绕过或身份推断细节。

### [AudioCraft 技术发布](https://ai.meta.com/blog/audiocraft-musicgen-audiogen-encodec-generative-ai-audio/)

作者[当窗网页存档](https://web.archive.org/web/20230802145302id_/https://ai.meta.com/blog/audiocraft-musicgen-audiogen-encodec-generative-ai-audio/)在北京时间 08-02 22:53 已将自回归生成离散音频码与波形恢复分开，并在后一环提出扩散式解码；传统 EnCodec 路径仍是参照。网页已有作者 PDF 的链接，但可查到的最早 PDF 捕获在 08-03 04:18（北京时间），服务器的修改时间也不证明当时已公开取得正文。不把此前的 MusicGen、AudioGen 或 tokenizer 当天重新首发，也不将迭代解码视作免费。[v0.0.2 tag](https://github.com/facebookresearch/audiocraft/releases/tag/v0.0.2) 确版 README 仍以已有 MusicGen 路径为主，后来的 `docs/MBD.md` 在该 tag 不存在；这只限制该制品所能证明的范围。窗外提交的 [MBD 论文 v1](https://arxiv.org/abs/2308.02560v1) 不回填当天效果。对照 [Ch24 音频生成的三个时钟](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层)，不重复写入码生成、波形读出和实际可播放的既有边界。

### [Parallel Context Windows v3](https://arxiv.org/html/2212.10947v3)

同期 Replacement #388；对读 [v2](https://arxiv.org/html/2212.10947v2) 与[早期 ACL 正文](https://aclanthology.org/2023.acl-long.352/)后，本次只看 v3 §2.1、§3.1–3.2 与表 2 对 RoPE/LLaMA 的新增确证。用独立 prompt 窗复用位置，窗内是因果 Attention，窗间上下文不相互看；任务 token 才能读取多窗。LLaMA 6.7B、13B、32.5B、65B 的常规 ICL 与 PCW 使用同模型，但后者在主对照用三份窗并容纳三倍示例，不隔离算法与更多示例的影响；增益并非每个任务、尺寸都有，部分小类切片反退。跨窗桥接题的旧表不重计，更不把它归为 LLaMA 新对照。Ch22 已要求同时验目标距离、多证据组合及成本，不凭位置可计算或多窗总 token 数认定有效上下文；本次仅报告明确增加的模型编码族及对照。

### [Fundamental Limitations of Alignment v3](https://arxiv.org/html/2304.11082v3)

同期 Replacement #425。[v2 §3.1](https://arxiv.org/pdf/2304.11082v2) 的 Corollary 1 已比较两分布，且已把 RLHF 联系写成猜想。v3 将单分布论点移到附录 C，将旧比较改写为 §3.1 Theorem 2，并在附录 D 增加证明。正文对数自变量的符号问题从旧版延续，新增附录 D 又把第二分布的结论标为第一分布，因此这一版也不足以作为已成立的比较结论或可用数值边界。只记录版本差额及不采用的原因；不复现。取得作者勘误、可独立校验的正式推导或作者撤回说明，才只重开此项；不把未证的结果投入书稿。

### [Instructed to Bias v1](https://arxiv.org/pdf/2308.00225v1)

同期 New #81；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.00225) 的 v1 提交在北京 08-01，可检索登记和同期宽榜指向北京 08-02。§3、式 (1) 是同一模型在处理与控制条件选中目标的比例差，不是绝对正确率。§4 Table 2 的确定性条件中指令版本比各自基础参照的差额更大，诱饵条件却不是所有变体都同方向。比较跨 checkpoint 时，预训练模型用归一化候选似然、指令模型主要用生成答案；训练版本、输出读法与题型本身都可能混杂。只把匹配题对当作评测补片，不采“RLHF 必然放大偏差”或部署结论；不可据后来版本的额外模型反推 v1。

### [llama.cpp CUDA 输出尺寸修订 #2480](https://github.com/ggml-org/llama.cpp/pull/2480)

公开 PR 早于本窗开启，最终补丁在北京时间 08-02 22:48:10 合入主线，同一提交的 [master-4f6b60c release](https://github.com/ggml-org/llama.cpp/releases/tag/master-4f6b60c)于 23:23:56 发布，本次合并与 release 作为同一修订计数。[确版补丁](https://github.com/ggml-org/llama.cpp/commit/4f6b60c77652cdfc9d5545fe247ae5d764815598.patch)不是扩大词表常数：量化 MMQ 调用按输入行数是否整除 tile 高度选择模板；非整除版本读取残余 tile 时把超尾行的读索引夹到末有效输入行，整除版本不引入该检查。它只证明修订了所涉 CUDA 路径，PR 的同一故障模型试用不代替完整回归；未编译、未运行，也不从这一读取差额推断任意形状的写回、全部后端或吞吐得到验证。[#2483](https://github.com/ggml-org/llama.cpp/pull/2483)是已公开讨论、但在北京 08-03 才合并及发版的另一事件，[本日来源记录](../_sources/daily-20230803/DISCOVERY.md#llamacpp-按需源)保留边界。

### [Decoupled Diffusion v2](https://arxiv.org/pdf/2306.13720v2)

[同期宽榜 Replacement #457](https://web.archive.org/web/20230802030542id_/https://arxiv.org/list/cs/new#item457)及[版本历史](https://arxiv.org/abs/2306.13720v2)区分了旧 v1 和本窗 v2；v2 提交为 08-01 17:12:55Z，原榜回放与提交均落在北京 08-02，不用后继 v3 的变动倒填。对比 [v1 附录](https://arxiv.org/pdf/2306.13720v1#page=14)，v2 附录 §B.2.2 式 (12) 和 §B.3 式 (17) 的噪声项由正号改为负号，影响反向均值，不能按文字性修订排除。但 v2 正文 §4.2 式 (12) 仍为正号，附录中间式 (13) 的符号与交叉项也未闭合。只记录确版冲突，不判断哪一式应被采用，不推断算法实现或结果已被修正。

## 5. 缺口与下一步

- **本窗终态保留项：** 取得 §2 所列机构带日期的旧目录或具名发布、08-02 arXiv 真实分榜/同期邮件、或 [cs.CV 目标分页](https://arxiv.org/list/cs.CV/pastweek?skip=134&show=25)同期回放后只重开对应切片。档案缺口和下列争议均不用于正面证据、Books 或无遗漏断言。
- **具体争议：** Alignment v3 的新比较只待作者勘误、正式自洽证明或撤回说明，不把条件式当正面证据，不为终审试用模型或展开规避步骤。
- **具体争议：** DDM #457 v2 仅在取得作者勘误或可核的自洽版本，且能同时对齐正文式 (12)、附录式 (12)/(17) 和式 (13) 的符号及交叉项时重开。未解决前不采用公式或进入 Books。
- **授权限制：** 混元仍暂停，只接受后续单独授权恢复。

## 6. 复核

复核者：主线程（非原报告作者，2026-12-16 北京时间）；复用 Hegel 对 #388 与 #425 的独立回执。

复取同期三栏原榜，核 12 项候选及 Books 处置；确版范围为 ICL 长度切片、SOP 工件、SelfCheck 投票、工具文档对照、LISA 的密集读出、COLOR 的两类分母、AudioCraft 当窗网页、#81 的两种读数、#2480 尾块读边界和三条修订。PCW 不把三倍示例解释为等预算收益；以原式确认 DDM 正文、附录符号冲突，和 Alignment v3 同样不给 Books 任何正面支持。

抽查 CodeBPE 早稿、JIANG 混合变量对照、三条具名扩散/提示修订中的假设与对照变化，以及 Meta 真实切片、Qwen/Moonshot/ERNIE 有效分支的可接受范围。分榜、机构原件缺失仍按 §5 保留；不将宽榜当无关论文逐篇队列，也不以该复核声称未恢复来源通过。没有新增书稿。

结论：通过
