# Daily Research — 2023-09-23

**规范：** V3
**窗口：** 2023-09-22 ～ 2023-09-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T14:47:12+08:00

## 1. 结论

同期 CS 原榜三栏 594/594，12 条候选完成逐项复核。LongLoRA 的 Ch22 与 EPTQ 的 Ch49 均已独立写后通过：前者仅采用训练与推理访问图分责；后者仅采用有条件的无标签敏感度近似与离线重构加权。DP-ICL 与 Document-grounded 已有 Books 正文承载。`LMSYS-Chat-1M` 论文日期不用于推断数据制品的首次放行时间，机构档案缺口仍按 §5 保留。

## 2. 来源覆盖

[查询、日期原字段和筛选记录](../_sources/daily-20230923/DISCOVERY.md)保留本窗实际停止位置。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [OpenAI RSS](https://openai.com/news/rss.xml) 1470 项按北京时间无命中；实取[窗内 Research index](https://web.archive.org/web/20230921183557id_/https://openai.com/research)，含较早 DALL·E 3 与旧论文选集。 | 已检查 | 仅限公开 RSS 与该索引；捕获时间不等论文公开日。 |
| SRC-ANTHROPIC | [历史 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)无目标日；实取[窗后 Research](https://web.archive.org/web/20230925092857id_/https://www.anthropic.com/research)，可读研究链接最近标 08-08。 | 已检查 | 仅限两个已恢复栏目；不是目标日全站发布记录。 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/09/)、[DeepMind 刊目](https://deepmind.google/research/publications/page/9/)和[本窗 Publications](https://web.archive.org/web/20230922124758id_/https://research.google/pubs/)；HTML 所指相同内容哈希的目录可读，存 15,017 行、2023 年 413 行，仅年份级。 | 受阻 | 需要日级目录资产或带公开日的正文；不能由可读索引推当日无发布。 |
| SRC-META-AI | [出版目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)未见 09-22 日标签；[窗内 Research 首页](https://web.archive.org/web/20230921191749id_/https://ai.meta.com/research/)正文列六项无日级标签的精选论文。 | 受阻 | 已核所列刊目和首页，仍缺能给相关类别确定日级范围的同期目录。 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen#news) main、[Qwen-VL](https://github.com/QwenLM/Qwen-VL#news) master 的有效日切片为零、无续页；四个 HF 主线模型历史也无当窗修订。 | 受阻 | 只关闭所列官方仓版本和公告时间线，不是完整历史博客。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/) 官网精确路径的当窗 CDX 无成功捕获。 | 受阻 | 需同期技术目录或具名官方制品。 |
| SRC-MOONSHOT | [Kimi](https://kimi.moonshot.cn/) 精确路径 CDX 空，官方旧首页仓 master 的有效日切片为空、无续页。 | 受阻 | 该分支不替代失档的技术发布目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 只由授权方恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 精确路径 CDX 空，ChatGLM2 main 有效日切片为空、无续页。 | 受阻 | 需可归属的同期研究目录或项目公告。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)官方 2023 API 返回 11 项、无续页，无 09-22；Research 精确路径 CDX 空。 | 受阻 | 论文目录分支已查，历史技术博客缺档。 |
| SRC-BAIDU-ERNIE | [ERNIE](https://ernie.baidu.com/blog/zh/) CDX 空；release/v1.5 有效日切片为空、无续页；原榜 #465 [v2](https://arxiv.org/html/2302.04456v2) 对 [v1](https://arxiv.org/html/2302.04456v1)仅保留有限修订记录。 | 受阻 | 具名项已筛，仍缺厂商同期研究目录。 |
| SRC-XIAOMI-MIMO | [厂商披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 于 2025-04 推出。 | 不适用 | 仅限此项目。 |
| SRC-MINIMAX | [MiniMax](https://www.minimax.io/blog) 英文技术博客精确路径当窗 CDX 空。 | 受阻 | 需同期技术目录或可定日发布原件。 |
| SRC-ARXIV | [arXiv Atom](https://export.arxiv.org/api/query)：[同期 cs 原榜](https://web.archive.org/web/20230923124230id_/https://arxiv.org/list/cs/new)页面写明 Fri, 22 Sep 23，New 350、Cross-lists 55、Replacements 189，实取 594/594；按技术主题筛。 | 已检查 | 所取整页是 cs 原榜，结论限定来源合同的相关 cs 主题，不宣称全学科。 |

## 3. 候选与判断

证据见 §4；两批独立回执及写后结论见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LongLoRA v1](https://arxiv.org/html/2309.12307v1) | 2023-09-22 | 减少已有模型长窗适配的训练注意力成本，保持可回到稠密推理；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 访问图](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)新增训练分组／稠密推理分责；实际 POST 通过。 |
| [The Reversal Curse v1](https://arxiv.org/html/2309.12288v1) | 2023-09-22 | 用双向同事实测试暴露单向训练导致的关系检索缺口；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 组合边界](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#记住两个事实不等于学会组合它们)；单事实方向与两跳组合不是一件事，本次保留配对诊断，不增普遍定律。 |
| [EPTQ v1](https://arxiv.org/html/2309.11531v1) | 2023-09-22 | 给各层重构按末端任务敏感度的无标签代理加权；2 + 2 + 2 = 6。 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 校准与重构目标](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)明确含输出曲率的定理近似与实际代理；更正段实际 POST 通过。 |
| [MetaMath v1](https://arxiv.org/html/2309.12284v1) | 2023-09-22 | 区分同题答案扩写、换问法与反推新题；外部合并可损伤而非单调提高；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；本窗的可复用边界强于局部排行榜，尚不能形成配比规则。 |
| [Privacy-Preserving In-Context Learning v1](https://arxiv.org/html/2309.11765v1) | 2023-09-22 | 把对私有库的访问移到一次有账本的示例合成，在线仅复用其输出；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 隐私会计与实现同构](../../../../books/part-06-ai-infrastructure/72-security.md#privacy-accountant-必须与真实实现同构)与同章固定 DP 产物复用；不作全服务保证。 |
| [LMSYS-Chat-1M v1](https://arxiv.org/html/2309.11998v1) | 2023-09-22 | 区分真实交互日志作为数据源与偏好标注、代表性或可外推评价；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；用作数据来源和污染边界实例，不进入书稿。 |
| [LLM Guided Inductive Inference v1](https://arxiv.org/html/2309.11688v1) | 2023-09-22 | 把线性外部查询变成按子问题有界评估的递归分解，并保留成本反侧；2 + 2 + 1 = 5。 | 标准完成 | 仅报告：`AGENT-PLANNING` Ch79；小样本验证不足以替代固定预算的现有规划判断。 |
| [Document-grounded Response Evaluation v1](https://arxiv.org/html/2309.11838v1) | 2023-09-22 | 在相同对话切片分别核回答适切性与文档支持，给出两者可分离的实例；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 分阶段诊断](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因)已拆回答依据与效用；v1 只作早期反例。 |
| [Sentence Attention Blocks v1](https://arxiv.org/html/2309.11593v1) | 2023-09-22 | 把 SE 的图像内通道门改为由问题表示条件化，核视觉定位质量；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；限定为冻结预训练表示上的定位接口实例。 |
| [AceGPT v1](https://arxiv.org/html/2309.12053v1) | 2023-09-22 | 本地原生指令、继续训练与反馈配合，揭示通用阿语评价和文化代理的证据不可交换；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`TRAIN-SFT` Ch29；多因素和评价人口同时变化，不推出可移植的配比或文化普适性。 |
| [LLMR v1](https://arxiv.org/html/2309.12276v1) | 2023-09-22 | 虚拟场景编译／运行检查与请求效果分账，分模块对照显示低报错率要付交互时间；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`AGENT-WORKFLOW` Ch81；受测 Unity 场景的代价反例，不增写通用执行门。 |
| [LLM-Grounder v1 评估差额](https://arxiv.org/html/2309.12311v1) | 2023-09-22 | 在同一 3D grounder 的候选上验证关系选择，定位精度与提案质量制约增量；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；只收论文的分项对照，不重报窗前框架或泛化到实体控制。 |

## 4. 证据与知识整合

### [LongLoRA v1](https://arxiv.org/html/2309.12307v1)

v1 §§3.2–3.3、Tables 1–4/6/8：训练中分别对部分 heads 采用原分组和半组错开分组，使局部稀疏图有跨组路径；单一不移组的对照在长窗退化。普通 LoRA 加大 rank 未完全弥补质量差额，训练 embedding 和 Norm 是作者额外放开的条件。推理可恢复稠密因果注意力；训练 FLOPs、目标长度、PPL 和检索试验是不同证据，不能推出等价的跨文档推理、推理缓存或 Serving 成本。

Books：已读实际 [Ch22 新段](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)及紧邻两段，单段独立 POST 通过。上段是运行期少读不等少驻留、下段是 GQA 共享组的未来读集；本段只说明完整长度输入在适配时用错位分组、推理可切回全因果 Attention，不影响相邻运行期论断，不授在线省算。

### [The Reversal Curse v1](https://arxiv.org/html/2309.12288v1)

§§2.1–2.2、Table 1、Fig. 4：虚构事实在两个方向分开作训练与留出测试；见过方向与反向的 exact match 不等，同时复查正确名比随机名的相对似然，而非仅用字符串匹配下结论。真实人物亲缘对照受语料频次、实体知名度与训练数据不可见约束，不能替受控实验建立因果。可将正反方向分别纳入知识回归，不推广到所有关系或所有训练目标。

### [EPTQ v1](https://arxiv.org/html/2309.11531v1)

§3 与 App. B/C 区分输出空间上可消去标签的损失曲率与中间激活的链式二阶项；以输出扰动代理敏感度并权重化蒸馏，不是恢复任意监督任务的精确 Hessian。不需要标签仍要用有代表性的校准样本，读 §4 Tables 1/3/5/6 不把视觉分类、分割、检测局部精度比较推为 LLM、硬件或全系统吞吐。

Books：[Ch49 更正段](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)实际 POST 通过。Eq. (3) 对中间激活 Hessian 的迹作近似，保留下游 Jacobian 与末端输出曲率；Eqs. (4)–(6) 的实际加权进一步省去输出曲率，使用校准集上的 Jacobian 平方范数迹代理并做对数归一化。正文没有将其写成定理等式，保留代表性输入、原模型、反向量估计和离线优化费用。与前一段的校准人口／重构目标、后一段 AWQ 的通道尺度方案相衔接，不授通用 LLM 精度、运行期精度分配或内核加速。

### [MetaMath v1](https://arxiv.org/html/2309.12284v1)

§§3.1–3.3、4.3/4.7，Table 3：从既有题出发产生多答案、题目重表达或反向条件；合并对照在受测 GSM8K/MATH 上显示增广类型存在差别。加 RFT 后也出现测试回退；样本数、来源质量和覆盖同时变，不能从该对照单独推出多样性因果或跨领域无污染。作为训练数据构造的局部反证而非 Math 能力承诺。

### [Privacy-Preserving In-Context Learning v1](https://arxiv.org/html/2309.11765v1)

§§3–5、Theorem 4.2、Table 1：只消费已满足 DP 的固定合成示例、推理不再访问私有库，才可作为后处理；再次从私有库合成仍须会计。[附录 A Remark A.6](https://arxiv.org/html/2309.11765v1#A1)的高斯证明采用 Poisson、邻接为增删一位用户；高斯实验对私有库用固定量无放回，不能直接继承前者的会计。附录另述 Report-Noisy-Max 的无放回、替换一位用户是另一机制与邻接，不相互代签；从标签集抽 4-shot 是另一抽样对象。保证不覆盖在线输入、基座预训或日志。与 [Ch72 既有固定工件/重读边界](../../../../books/part-06-ai-infrastructure/72-security.md#privacy-accountant-必须与真实实现同构)的实际对应见来源回执，不加书稿。

### [LMSYS-Chat-1M v1](https://arxiv.org/html/2309.11998v1)

§§2、4.3、5 与 Table 6：同一基础模型用两种对话子集训练，选取来源和回答质量标签不同，作者报告差异但训练样本数量/来源同时变，基准也可能出现在日志中。公开的是会话数据而非通用人偏好标注；站点用户自选择，重复和残余隐私限制不能用去标识流程抵消。这里只用治理和混杂反侧，不读攻击实例。

### [LLM Guided Inductive Inference v1](https://arxiv.org/html/2309.11688v1)

§§3–5、Tables 1–5：递归子问题归入局部状态，缺证再走外部查询；与 ReAct 对照限制到同类搜索工具，实际调用数和耗时非等预算。[§5 与 Table 5](https://arxiv.org/html/2309.11688v1#S5)只报 Compositional Celebrities 的每题平均耗时：裸 GPT-3 0.94 秒、REBEL 无／有工具 5.358／9.76 秒，不是 ReAct 的配平计时，也无可外推的单题费用。组合题只选五类，FEVER 去除信息不足标签，部分对照加工具也未更好。只保留分解的局部收益和成本边界，不从问答扩大到有副作用执行。

### [Document-grounded Response Evaluation v1](https://arxiv.org/html/2309.11838v1)

§§5.1–5.2、Tables 4–7：在 MultiDoc2Dial 上自动词重合分数和对同一对话切片的人工适切性排序可相反；人工另标回答是否超出参考片段。25 个对话、九名同实验室评者，评者含作者；参考片段之外的信息不一定错误，回答更长也混入评价。只采用必须分报适切性与出处支持的反例，不给机评或人评判定通用上界。

### [Sentence Attention Blocks v1](https://arxiv.org/html/2309.11593v1)

§§3.3、4.6、5.1 与 Table 7：将图像通道重标定从图像自条件改成问题文本条件，再用不同骨干和定位集验证；归一化、激活和维度变化为累加消融，不把单步变化当独立跨模型因果。局部视觉热图与数据集的定位分数不是答案忠实度或模型已实际使用该证据的证明。

### [AceGPT v1](https://arxiv.org/html/2309.12053v1)

New #243。§§2–4 中继续训练、原生阿语指令与再生成答案、阿语反馈各改变不同的样本或目标，沿用 Llama 2 tokenizer；不把“本地化”归给一个单步骤。Table 7 是用 ChatGPT 为分母的比率，不是正确率；Tables 9–10 的译版 MMLU 与文化题（全量／清洗子集）各有不同优劣，Table 11 人评另有平票且评者分歧。未匹配所有语料、基础模型与反馈预算；名字比例等代理不是习俗真值或人群代表性，也不把质量判断当安全声明。

### [LLMR v1](https://arxiv.org/html/2309.12276v1)

New #329。只核 v1 §8 的 Unity 场景评价：分开空场景和已有场景，每档 150 个由模型生成的题、多次重复，首要错误计数来自编译／运行是否报错，不读成语义目标已完成。Tables 2–3 对照下，Inspector 路径通常少报错但比原 GPT-4 慢；空场景上完整系统的错误均值又没有优于较简的 Scene Analyzer + Inspector。保留场景覆盖、额外检查/重试时间和验证权限，不推出“实时”交付、无副作用或所有开放编辑都更可用。

### [LLM-Grounder v1 评估差额](https://arxiv.org/html/2309.12311v1)

New #347。窗前已有 Chat-with-NeRF 实现和评估 notebook，只收论文发布的对照增量。v1 §IV、Tables I–II 固定提案模型后用语言关系在候选中分辨：OpenScene + GPT-4 在宽松的 IoU 0.25 档更好，但严格 0.5 的改善很小，换 GPT-3.5 甚至退化；视觉难度高的档位收益较低。保留提案召回限制、额外模型调用和不同监督的闭词表上界。不以 LERF 的正文／表格非一致读数作采用依据，不推出机器人闭环或任何生产定位能力。

## 5. 缺口与下一步

- **本窗终态保留项：** Google、Meta 缺可按日审计的同期目录或带日期正文；Qwen、DeepSeek、Moonshot、智谱、Seed、百度 ERNIE、MiniMax 缺各自具名的同期技术档或可定日原件，已核主分支、现存目录和所查 CDX 不替代它们。LMSYS 制品要同窗公开事务、能落日的可见性回放或可核验的发布版；仓创建、论文自述及窗外门控页都不替首次可见，不影响原榜 #216 论文日期。取得对应材料时只重开该源或制品。混元是授权暂停，不列普通待查或缺件。上述缺件不用于正面证据，不进入 Books，不支持无遗漏断言。

## 6. 复核

复核者：Codex 主线程（非日报原稿与补查作者）；Hegel（非两处 Books 写作者）

结论：通过

主线程复算原榜 SHA 与 New/Cross/Replacement 350/55/189，复核 12 项候选中的原九项证据与新增 #243/#329/#347；独立抽核 #3/#4 的应用范围、#283 的编译指标与真实计算分离、#465/#589/#593 的确版修订，以及 #347 两份窗前 Git 固定 notebook 不含拟采的全表。AceGPT v1 Tables 7/9–11 分量尺与评估集；LLMR v1 Tables 2–3 不用无报错签语义结果，虽误差接近，空场景完整系统点估计不是最优；LLM-Grounder Table I 的 OpenScene 从 13.0/5.1 到 17.1/5.3，GPT-3.5 的严格档为 4.7，均限定 ScanRefer 的 IoU。机构抽核 OpenAI/Meta/Anthropic 的三份可读回放、Google 内容哈希和 15,017/413 条年份目录、LMSYS 首条公开讨论和分页；捕获、刊目和首公开分开。其它 §2 切片只采查询指明的分支/目录，不作全网证明。独立写后回执见下。最终单报 V3 校验通过。

独立局部回执（Codex，非 Hegel 原稿作者）：以 09-22 显示日的原榜复点三栏和九项。LongLoRA 稀疏训练、稠密推理与 Table 8 的额外开放参数不混；Reversal Curse 的似然比较仅对应 NameToDescription 子集；EPTQ 不把末端损失曲率当任意完整 Hessian；MetaMath 的 RFT 回退不单独识别增广因果。LMSYS Table 6 的样本量/来源和污染限制、归纳问题分解的非等预算、25 个对话切片/九名同行评者的适切度与文档支持分账，以及 Sentence Attention Table 7 累加消融边界均成立。DP-ICL 旧稿的“不重读私有库”原则可留，附录 A 新增句另审；#465/#589/#593 不以重复机制再入选。此回执不代签新增 §2、§4、§5，不是整日验收。

独立续回执（Hegel 复核其他作者的原稿增量和实际书稿）：DP-ICL Remark A.6、REBEL §5/Table 5 与四份来源切片的范围见[独立证据](../_sources/daily-20230923/DISCOVERY.md#独立复核与实际-post)；Ch22 通过，Ch49 首轮指出的一处问题已更正，修后通过。新增来源与三条候选另由主线程复核，未复用不相干的旧回执。
