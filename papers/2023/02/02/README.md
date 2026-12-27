# Daily Research — 2023-02-02

**规范：** V3
**窗口：** 2023-02-01 ～ 2023-02-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:24:27+08:00

## 1. 结论

本窗 25 个材料家族逐项完成证据审阅并通过 Laplace 的日级独立复核：19 个首次公开、6 个重要修订。表示宽度与每层执行宽度可以分开，但 AltUp 的训练吞吐没有保持；Flan 的提示协议混合与来源配比是两个不同决定；Difformer v2 的受控对照表明，有益的训练加噪倍率不能直接抄到采样。Ch23 的外部图像引用由 Laplace 实物写后通过；Ch29 的提示协议和 Ch49 的可执行产物证明边界由总协调实物写后通过。未恢复机构档案按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,492 条逐项过滤本窗，发现 [ChatGPT Plus](https://openai.com/index/chatgpt-plus/) 一项；技术筛选排除，未披露调度或服务实现 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 精确或相邻 CDX 空；当前 News 不能还原同期研究目录 | 受阻 | 缺本窗可核时的原始研究公告/索引，见 §5 |
| SRC-GOOGLE-AI | Google Research Blog [本窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-01-31T16%3A00%3A00Z&published-max=2023-02-01T16%3A00%3A00Z&max-results=50) 原响应 0 项；Flan 博客是北京次日。旧 DeepMind 02-02 Research、02-04 Blog 实物及 Google Publications 本窗精确 CDX 已查 | 受阻 | 已检查 Blog Atom；同期 Publications 和旧 DeepMind 当窗研究目录未获完整时间边界 |
| SRC-META-AI | [FAIR 旧研究入口](https://ai.facebook.com/research/) 精确 CDX 空；[Newsroom 官网](https://about.fb.com/news/) 本窗一项非研究动态；导航论文有更早原件 | 受阻 | Newsroom 与一篇早稿不能替代同期 FAIR 技术目录，见 §5 |
| SRC-QWEN | [阿里云首发公告](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024) 为 2023-04-11，公开 Qwen-7B 许可及仓库在 8 月 | 不适用 | 所列研究来源在目标窗尚无该公开项目 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/) 当前页无本窗可核原件；公开研究仓创建线索晚于本窗，目录 API 未得原件 | 受阻 | 缺同期官方公开时间边界或本窗技术原件 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 和 [MoonshotAI](https://github.com/MoonshotAI) 现入口未给本窗研究目录，较晚仓库不是首发证明 | 受阻 | 缺官方可核的历史上线边界或本窗技术原件 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停；本次不访问或恢复 | 受阻 | 仅在用户明确解除暂停后恢复本窗原目录 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 当前页、[GLM-130B 旧库](https://web.archive.org/web/20230127171140id_/https://github.com/THUDM/GLM-130B) 和 [本窗提交](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-01-31T16:00:00Z&until=2023-02-01T15:59:59Z&per_page=100) 空响应 | 受阻 | 已检查旧库有限边界；缺当时官方研究/发布目录，不以仓库零提交替代 |
| SRC-BYTEDANCE-SEED | [官方目录](https://seed.bytedance.com/en/public_papers) 的 2023 年 US/CN × 论文/博客四份原响应共 11/0/0/0，均到末页，精确北京时间本窗四份均无条目 | 已检查 | 只指当前官方日期目录切片，不外推同期所有机构研究 |
| SRC-BAIDU-ERNIE | [PaddlePaddle/ERNIE 旧库](https://web.archive.org/web/20230209131137id_/https://github.com/PaddlePaddle/ERNIE)、[本窗提交](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-01-31T16:00:00Z&until=2023-02-01T15:59:59Z&per_page=100) 空响应，旧技术博客精确 CDX 空 | 受阻 | 缺文心同期技术博客/论文发布时间轴 |
| SRC-XIAOMI-MIMO | [小米官方文件](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 首款开源推理模型为 2025-04，官方仓同月创建 | 不适用 | 所列来源在目标窗尚无该公开项目 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog) 现入口和旧站主页/博客精确或相邻 CDX 未返回可用本窗目录 | 受阻 | 缺可核时间的本窗技术博客或机构目录 |
| SRC-ARXIV | [同期 CS 公告](https://web.archive.org/web/20230201032139id_/https://arxiv.org/list/cs/new)，页头 announced Wed, 1 Feb 23，单页 New 1–271 / Cross 272–317 / Replace 318–511；[主题、抽检与有影响的更版](../_sources/daily-20230202/DISCOVERY.md) | 已检查 | 511 是宽榜唯一 ID，不是项目逐项筛选数；只完成有界主题与具名更版检查 |
| 补检：[DataCite](https://api.datacite.org/dois) | 精确 UTC 注册窗的五组标题组合返回一页 4 项，四项均与同期原榜同 ID；Flan 精确 DOI 数据另核 | 已检查 | 辅助检索不证明公告覆盖；仅用于查漏、身份和登记上界 |
| SRC-OPENREVIEW | 仅从 Meta 导航论文触发；[2022-11-06 公开论坛实物](https://web.archive.org/web/20221106024032id_/https://openreview.net/forum?id=lTt4KjHSsyl)和[同期 PDF 首页](https://web.archive.org/web/20221106031534/https://openreview.net/pdf?id=lTt4KjHSsyl)同核心正文 | 已检查 | 只支持具名去重，不是 OpenReview 当窗全量覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AltUp v1](https://arxiv.org/html/2301.13310v1) | 2023-02-01 | 以窄活跃子块加线性预测/修正承载更宽状态；2+2+2=6 | 标准完成 | 仅报告：受测 T5 深度和吞吐的局部取舍，尚不作为通用执行设计 |
| [Quantized Neural Networks for Low-Precision Accumulation with Guaranteed Overflow Avoidance v1](https://arxiv.org/html/2301.13376v1) | 2023-02-01 | A2Q 同机制早期稿：把整数累加范围转为训练时每输出通道的约束；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 静态整数产物](../../../../books/part-05-inference-system/49-tensorrt-llm.md#npu-static-quantization-需要把-integer-only-boundary-编进-artifact)仅补证明范围，已独立写后 |
| [Faithful CoT v1](https://arxiv.org/html/2301.13379v1) | 2023-02-01 | 用可执行的形式中间态绑定答案生产链，分离翻译错误；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) 的形式输入、solver、返回映射与权限分离 |
| [Visual ICL Example Retrieval v1](https://arxiv.org/html/2301.13670v1) | 2023-02-01 | 使用冻结消费模型的实际下游效果而不是视觉相似度标定示例；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) 已分开特征相似和示例任务效用 |
| [Flan Collection v1](https://arxiv.org/html/2301.13688v1) | 2023-02-01 | 混合提示协议与任务来源配比分别做消融，不只扩语料；2+2+2=6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 多模板与反馈段](../../../../books/part-04-training-system/29-sft.md#同一目标的多模板梯度与反馈条件)，已独立写后 |
| [UPop v1](https://arxiv.org/html/2301.13741v1) | 2023-02-01 | 跨模态联合分配裁剪预算并逐步提交结构；2+2+2=6 | 标准完成 | 仅报告：具体已有图文模型上的预算/恢复证据，未证明服务执行效益 |
| [FROMAGe v1](https://arxiv.org/html/2301.13823v1) | 2023-02-01 | 冻结主干后分开图像输入投影与触发图库检索的输出接口；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 输出语义](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一像素载体不统一输出语义)补图库对象引用，已独立写后 |
| [Attend-and-Excite v1](https://arxiv.org/html/2301.13826v1) | 2023-02-01 | 修正最弱对象 token 的激活以减少两对象提示漏生成；2+2+2=6 | 标准完成 | 仅报告：局部推理干预和对象代理证据，无关系绑定保证 |
| [EAGL/ALPS v1](https://arxiv.org/html/2301.13330v1) | 2023-02-01 | 比较权重分布代理和短恢复训练作为混合位宽选择信号；2+2+2=6 | 标准完成 | 仅报告：CNN 的搜索成本反侧，不是实测推理能效 |
| [Scaling Laws for Single-Agent RL v1](https://arxiv.org/html/2301.13442v1) | 2023-02-01 | 用达到回报所需最小计算统一拟合尺度而不直接拟合回报；2+2+2=6 | 标准完成 | 仅报告：本对照的预算前沿与环境异质性，不写成语言 RL 的尺度律 |
| [ASET v1](https://arxiv.org/html/2301.13618v1) | 2023-02-01 | 将模型变体、近边缘排队与传输纳入同一流式推理放置；2+2+2=6 | 标准完成 | 仅报告：受测检测模型和分层 ISP 模拟，非 LLM 调度收益 |
| [Joint Diffusion Models v1](https://arxiv.org/html/2301.13622v1) | 2023-02-01 | 共享扩散编码并显式联合判别目标，检验冻结表示读出不如直接联合训练的边界；2+2+2=6 | 标准完成 | 仅报告：图像分类的有限联合收益，不外推生成质量或普遍表征 |
| [Iterative Smoothing Bridge v1](https://arxiv.org/html/2301.13636v1) | 2023-02-01 | 将稀疏中途观测进入前后向估计，而非只约束端点；2+2+2=6 | 标准完成 | 仅报告：有限粒子平滑的观测支持，非通用可识别性 |
| [DisDiff v1](https://arxiv.org/html/2301.13721v1) | 2023-02-01 | 对共享去噪场做按因素条件的增量读出，区分要变与应不变的量；2+1+2=5 | 标准完成 | 仅报告：合成因子的独立性/可辨识性不由评分认证 |
| [DySI v1](https://arxiv.org/html/2301.13753v1) | 2023-02-01 | 用训练准确率驱动自产输入课程，同时匹配 teacher-forced 输出；2+2+2=6 | 标准完成 | 仅报告：受测序列生成的局部控制方案，不授通用稳健性 |
| [FLAME v1](https://arxiv.org/html/2301.13779v1) | 2023-02-01 | 对齐 tokenizer、去重粒度与专域故障模式，改变小模型取舍；2+2+2=6 | 标准完成 | 仅报告：同域数据与任务协议，多项联动不能归因于一个设计 |
| [PAC-ML v1](https://arxiv.org/html/2301.13799v1) | 2023-02-01 | 单作业最大并行可损队列目标；以应用级截止界分配作业规模；2+2+2=6 | 标准完成 | 仅报告：仿真系统，指标文字冲突不作生产 SLO |
| [Dater v1](https://arxiv.org/html/2301.13808v1) | 2023-02-01 | 并行验证表格证据与问题分解是不同错误来源；2+2+2=6 | 标准完成 | 仅报告：有限表问答的接口证据，非新通用规划协议 |
| [News Summarization Benchmarks v1](https://arxiv.org/html/2301.13848v1) | 2023-02-01 | 同输出更换参照改变其与人评的相关性；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 相关性代理](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口) 已将参照与有效人口写入量尺合同 |
| [Forgetful CLM v2](https://arxiv.org/html/2210.13432v2) | 2023-02-01 | 重要修订：新增双遍掩码训练及微调／零样本取舍；不重复评分 | 深入完成 | 仅报告：训练实现、任务与预算限定，未证实普适新预训练默认 |
| [InstructRL v3](https://arxiv.org/html/2210.13431v3) | 2023-02-01 | 重要修订：删除 10 项多任务基线直接对照，收窄所支持的比较；不重复评分 | 深入完成 | 仅报告：纠正旧对照适用性，不增导航或操控机制 |
| [Difformer v2](https://arxiv.org/html/2212.09412v2) | 2023-02-01 | 重要修订：同一训练倍率下分别调整采样倍率，修正推理采用边界；不重复评分 | 深入完成 | 仅报告：嵌入空间翻译的受限噪声对照，不是采样倍率通则 |
| [Unifying Generative Models with GFlowNets and Beyond v2](https://arxiv.org/html/2209.02606v2) | 2023-02-01 | 重要修订：新增反向路径一致性目标及 DDPM 训练对照；不重复评分 | 深入完成 | 仅报告：受限参数化和预算的噪声日程学习，不能替换通用 DDPM 方案 |
| [FP-Diffusion v3](https://arxiv.org/html/2210.04296v3) | 2023-02-01 | 重要修订：新增有训练成本的复杂图像密度估计与残差检验；不重复评分 | 深入完成 | 仅报告：新证据绑定特定 ODE 评价和加训，非新方程、不外推采样 |
| [Meta-Learning via Classifier(-free) Diffusion Guidance v2](https://arxiv.org/html/2210.08942v2) | 2023-02-01 | 重要修订：新增仅部分训练任务提供文字描述的对照；不重复评分 | 深入完成 | 仅报告：受测 Meta-VQA 下的任务描述消融，不推广为无条件预训练规则 |

## 4. 证据与知识整合

### [AltUp v1](https://arxiv.org/html/2301.13310v1)

§3.1–3.3/Alg. 2 构造宽度 `K*d` 的状态；每层只让原宽度 Transformer 更新一个块，块级标量混合预测整体，用已算块的残差修正其他块，按层切换活跃块，不是内容路由 MoE 或完全不更新其余块。§5.1–5.3/Tables 1–3 的 C4/T5X 同步数批量对照，T5-base GLUE 84.25→85.32、SuperGLUE 73.56→75.80，但 embedding 49.3M→98.7M、训练每核每秒样本 52.4→42.3；小模型 SameUp 在多项强于 AltUp，base K=4 的 GLUE 和 SQuAD 低于 K=2。学到的是额外状态容量与执行宽度可分，主层算量不等训练吞吐、服务 SLO 或任意宽度不变的内存代价。未使用未核实的在线时延。

### [Quantized Neural Networks for Low-Precision Accumulation with Guaranteed Overflow Avoidance v1](https://arxiv.org/html/2301.13376v1)

§5.2–6.2 将实际量化整数权重的每通道 L1 界和限定激活整数范围结合，以共用的累加宽度反推许可；QAT 对每通道做归一化约束，乘法两侧格式、取整方向和导出产物属于同一保证，不是仅靠训练 penalty 小或用较低位宽权重。§7.3–7.6/Figs. 5–7 在 5–8 bit 图像分类/超分模型、首末层 8 bit、每配置 3 次的搜索中，多数 16-bit 累加点接近浮点质量；FINN 主要用 LUT 的资源估计与有限综合对照，不是 FPGA 全板速度、更不是 LLM/GPU 内核。Ch49 已借同三位作者的[后续 A2Q](https://arxiv.org/html/2308.13504v1#S3)解释 `X * sum(abs(w))` 的部分和条件，以及实际算术需重验的情形；不作第二个机制。静态 integer-only 图仅补可执行产物应声明操作数、零点校正位置和证明范围，不声称现成 NPU 执行路径；修订后的两句已通过[总协调独立实物写后](../_sources/daily-20230202/BOOKS_REVIEW_COORDINATOR.md)。

### [Faithful CoT v1](https://arxiv.org/html/2301.13379v1)

§3/§4.3–4.4 将形式链由 code-davinci-002 在少样本条件下提出，答案由对应确定性 solver 生成。§6.1/Fig. 5 去 solver 在 GSM8K、Date Understanding 和 CLUTRR 的 accuracy 分别少 50.8、22.9、19.4 个百分点，SayCan 却高 2.9；§6.3 的 GSM8K 人工误差样本仍有错误子问题和错误代码。求解器保证的是答案确由这份程序得到，不证明原问题已正确翻译、符号环境是现实状态或能安全自主执行；去 solver 同时改变回答接口，不是等工具费单因素。自一致配置另用 40 次生成，不能合入贪心成本。Ch78 已明确分解/类型、输入映射、符号求解和结果验证不互代。

### [Visual ICL Example Retrieval v1](https://arxiv.org/html/2301.13670v1)

§2.1–2.2 把视觉 ICL 写成冻结图像修补器消费成对示范，随机、无监督视觉特征近邻与由下游有标签效果构造正负样本的检索器分开。§3.1–3.2 / Tables 1–2 的 Pascal 前景分割 mIoU，Random/UnsupPR/SupPR 为 27.56/33.56/35.56，移到共享类别的 MSCOCO 协议后是 16.78/18.02/19.95；仍正向但幅度收窄。颜色化收益较弱，监督检索需要有标注的效用预计算和检索模型训练，不是通用 embedding 相似性或免费增益。Ch75 已承载按下游效用选择示例并与相似度代理分开验收的机制。

### [Flan Collection v1](https://arxiv.org/html/2301.13688v1)

§3.1–3.5/Table 1/Fig. 3 的同底座 T5-XL 受测协议区分任务族配比、input inversion、CoT 任务和向训练模板加入 few-shot。全量与去 few-shot 模板的 MMLU zero/few-shot 是 50.3/52.4 对 47.3/38.7，但 BBH zero-shot 是 26.2 对 27.6，CoT zero-shot 35.8 对 38.9，不支持任何任务全胜；单一固定模板对比和不同任务按等比例配比也不是同一变量。Fig. 3 的协议间互益是受测跨提示分布证据，不定义通用混合比例，也未以真实 serving token/延迟衡量。Ch29 的同一任务变模板是否同向与该研究「有无示范的部署协议」相邻但不等价；已在 Ch29 先区分输入上下文示范协议，再接逐模板梯度；[独立实物写后通过](../_sources/daily-20230202/BOOKS_REVIEW_COORDINATOR.md)。Google 博客发布时间位于北京时间 02-02，属窗外同家族补证，不改变 v1 归属。

### [UPop v1](https://arxiv.org/html/2301.13741v1)

§3.2/§4.2–4.3/Tables 3–4/5，把可剪子结构门放入共享裁剪目标，并逐步冻结已确定的删除决定，避免搜索和重新训练的模型切换过陡。VQA 表中 nominal 2× 下 mask-baseline vs Unified vs UPop 的 test-dev 为 71.6/75.2/76.3，但 FLOPs 是 96.4/118.7/109.4G，不是等实际 FLOPs 的单因素比较；未剪模型 77.4。App. A.2 同层各头采用相同保留尺寸以便抽取实际结构，形状可执行不等后端时延更快；搜索、恢复训练、真实路径与任务回归未省。

### [FROMAGe v1](https://arxiv.org/html/2301.13823v1)

§3.1–3.4 把冻结视觉 encoder 的特征投影为 LLM 可读的多个 embedding；在冻结的文本 LM 词表学习 `[RET]` 接口，并用其隐藏状态投影做外部图库近邻。§4.1/Table 1 单描述 VIST R@1 9.0 对 CLIP 11.9，五段描述 10.4 对 5.9；在排除故事内重见图像的同一输入人口中，加入四张图由 11.6→15.6，不与不排除集合混算。§5.1 去 `[RET]` 的对应消融 11.3 对 15.6。这里产生的是文本与检索图像的交错序列，不是生成新像素；需要配对训练数据、图库及编码搜索，仍不代表检索结果真实、全任务泛化或无额外推理成本。Ch23 在 Vision Banana 生成/解析证据之后补一段外部图像引用与输出像素的区别，保留 VIST 单描述不及 CLIP、五描述反转的条件；[独立写前](../_sources/daily-20230202/FROMAGE_PRE_INDEPENDENT.md)和[实际写后](../_sources/daily-20230202/FROMAGE_POST_INDEPENDENT.md)均通过。

### [Attend-and-Excite v1](https://arxiv.org/html/2301.13826v1)

§4/Alg. 1 在冻结 Stable Diffusion 中平滑 cross-attention 图，对各对象 token 的空间最大激活取最弱作为损失，梯度只改当前 latent，再重新求值去噪；早段少数时刻还要多轮更新。§5.2 将整句 CLIP 和弱对象代理分开，BLIP 描述再以 CLIP 文本比对；三组各 10 个 prompt、同四 seed 的 65 人偏好实验是受限交叉证据，不是对象准确率或普遍属性绑定。§6 的不自然组合与复杂关系仍失败；注意力阈值不是物体已生成的证明，额外反传/求值必须计费，未采用时延倍率。

### [EAGL/ALPS v1](https://arxiv.org/html/2301.13330v1)

§3–4/Figs. 3–4/Table 2 将层的候选位宽 4→2 的代价分别用权重分布熵近似和一轮恢复训练估计，再在代理计算预算下分配。ResNet-50 受测八预算、最终每配置训练 90 epochs、五 seed；PSPNet 与复做 HAWQ-v3 的 IoU 无显著差异。ResNet-50 的 3.15 CPU 秒/166 GPU 小时是层代价估计，不含公用预训练和最终恢复，跨设备不可作为公平全流程倍率；名义预算不是 GPU 的真实吞吐曲线。

### [Scaling Laws for Single-Agent RL v1](https://arxiv.org/html/2301.13442v1)

§2–4/§5.3/Figs. 4/6/7 先用跨模型的最少计算给定回报作重参数化，随后拟合参数与环境交互的关系；不是回报本身服从同一幂律。Procgen 的拟合最优模型大小指数约 0.40–0.65，玩具 MNIST 约 0.66–0.80；Fig. 4 拟合线经过拟合生成的点，不证明拟合好。长 horizon 下最大模型晚期亦可能未达到前沿，估计受训练区间、控制折扣和独立时步假设影响；不外推现代 RLHF 的最佳模型、样本量或指数。

### [ASET v1](https://arxiv.org/html/2301.13618v1)

§IV–V/Fig. 4 的变体目录由真实原型对 MobileNet-SSD/YOLO 等采样，放置对照则由模拟 worker 抛空响应：结合流的模型质量要求、网络时延与目标地点等待动态派发。三类 ISP 拓扑与 Poisson 流下，动态策略可优于固定放置；这不包含真实模型完成路径、token decode 或多租生产流量，必须计入 agent 决策和非平稳负载重评。保留真实后端 profile 与静态方案作为回退，不把模拟达标率当运行验收。

### [Joint Diffusion Models v1](https://arxiv.org/html/2301.13622v1)

§5.2/§6.1/Table 2 把去噪编码与监督分类共享，而不是只给预训去噪器冻结特征加 MLP；可选噪声中间态分类监督只用于训练。受测同架构分类器／冻结扩散读出／联合在 CIFAR-10 为 81/80.9/89.9，CIFAR-100 为 60.8/43.8/63.6。共享因素、目标与训练费用仍共变，不应从单任务分类数值推导生成质量或任何消费任务能复用该表示。

### [Iterative Smoothing Bridge v1](https://arxiv.org/html/2301.13636v1)

§3/Alg. 1/Fig. 2 经双向漂移拟合，在有中途观测时用条件粒子加权与匹配重采样，其他时间沿当前漂移推进；它约束的是观测支持，不是初末边缘推不出的精确整条路径。二维双端对照的单轮与多轮显示中途和终端约束须共同处理。有限粒子、观测噪声、近邻、轨迹缓存和反复拟合均影响偏差与成本；不以观测数无限极限推出给定稀疏观测真实轨迹已识别。

### [DisDiff v1](https://arxiv.org/html/2301.13721v1)

§4/§5.2/§5.4/Table 2 在已训练扩散模型上引入因子条件读出，按选定因子保持自己的对齐而限制其它因子的表征漂移。Shapes3D 消融中解耦 loss 同时回传到编码器会破坏重建，同样的损失换 gradient 入口并不等价；VQ latent 与图像空间效果亦不同。只支持所测因子控制和背景／形状交换的局部证据；不将可独立控制当作已统计独立、真实因果或任意生成无干扰。

### [DySI v1](https://arxiv.org/html/2301.13753v1)

§3–4.3/Tables 1–2 用训练准确率调节 decoder 所见自产 token，再对 operative decoder 加 teacher-forced 读出的软一致性约束，与硬答案 CE 并存。WMT14 En→De 自家基线 29.2 BLEU，固定 scheduled sampling 29.5，dynamic 29.6，联合 30.1；去 imitation 或关掉采样比例都会退步，不能将联合增益全归任一组件。附加前向和只见有限混合前缀仍要付费，不证明长期 free-running 分布已对齐或线上省 token。

### [FLAME v1](https://arxiv.org/html/2301.13779v1)

§3/§5.2/Table 5 的 60M T5 同时改变公式 sketch 去重、tokenizer 与任务相关去噪；全局 sketch 去重留下 591K，少于 workbook 级口径，Forum last-mile repair 的零样本/微调下降 14/18 点，不能按等语料规模归因去重策略。通用 tokenizer 与通用预训练目标在消融中一起替换，不能把合成数值全部归给分词。大小、语料、语法验证及领域回归分开，不外推普通代码模型。

### [PAC-ML v1](https://arxiv.org/html/2301.13799v1)

§4/§6–7 在 32 个模拟 A100、五个 PipeDream 图 profile、三种子和四类 deadline 分布中，按目标时间相对串行耗时动态选 partition degree，反证每作业只追最高并行度会伤全簇接纳；§6 假设切分线性加速、光互连用模拟参数。Table 1 的最优不在所有分布都大幅领先；§6 文字曾将 blocking 写成达标 fraction，§4 的最小化目标按未达标解释，故不采统一倍率或把它当实测 deadline SLO。排队、图压力、部署互连和硬质量门另验。

### [Dater v1](https://arxiv.org/html/2301.13808v1)

§4–5/Table 4 把表格子证据与子问题各自构造，再按解析、执行、回填分责。TabFact 总体 85.6，去证据或问题分解分别 81.8/81.9；WikiTableQuestion 是 65.9→63.9/61.4，困难切片对问题分解更敏感。联合路径可以减少噪声和计算幻觉，但子表可能漏必要行列，确定性计算不能替解析与宏观事实核验；额外调用/求解费用未换算为完整 RAG 延迟。

### [News Summarization Benchmarks v1](https://arxiv.org/html/2301.13848v1)

§3–4/Table 3/Fig. 6 在 CNN/DM 和 XSUM 各抽 100 验证样本、每条模型摘要三名标注者，把一致性、相关性和忠实性分开。以 XSUM 原参照算 ROUGE-L 对系统级忠实人评的 Kendall tau 为 −0.27；改用另请作者写的摘要后图示相关改善。Instruct Davinci 的 XSUM 忠实评分在加入原参照作五样本后由 .97 到 .77。人工参照不是普遍 oracle，API 系列和预训数据无法完整匹配；不采「指令训练单因素决定胜负」或通用齐平人类结论。这里只用评估数字，不引用新闻或提交的摘要文本。

### [Forgetful CLM v2](https://arxiv.org/html/2210.13432v2)

原榜 Replace #432 对应 v2。§2.1/Fig. 2 新增两遍：复制序列，以专门可见性让第二遍从第一遍取得某些未来位置，同时屏蔽目标位置；`[copy]` 不能用来监督预测不可靠的 `[bos]`。不是运行时开放因果读口。8B、C4 180B-token 条件下 Table 3 SuperGLUE 微调 FCM/T-FCM 83.1/87.8，而 Table 4 零样本 64.0/63.9；§2 报相同尺寸训练墙钟约 100→140 h（原文概称约 50%，不采用概数），不是同计算量比较。只采用该确定的更版差异，不重新评价 v1 的基础掩码或由标准解码接口推出同设备吞吐。

### [InstructRL v3](https://arxiv.org/html/2210.13431v3)

原榜 Replace #431。v2 §6/Fig. 6 和 §7/Table 1 的 10-task HiveFormer/Auto-λ 直接基线比较在 v3 §5–6 已删除；v3 Fig. 6 是 74-task 的另一比较，不能保留旧图号或将删除的结论继续归给本版。较长指令比较在 v2 已有，不当 v3 新增。现版仅按保留的仿真对照解释受测任务，不声称现实可靠性、普遍对齐或更换训练策略，Books 不沿用删除的性能证据。

### [Difformer v2](https://arxiv.org/html/2212.09412v2)

原榜 Replace #450；v1 §4.3 与 v2 §4.3/App. B.1–B.2 并读。两版均有训练前向噪声倍率，v2 新增区分采样倍率的结果：IWSLT De→En 在训练倍率 4 时，采样倍率 1/2/4 的 BLEU 为 34.05/33.50/32.51。不把 v1 的先验读法直接当 v2 最佳部署配置；采用的是训练增强与采样时刻参数需分别验证。§5.3 的消融口径也已变，不能把跨版数值拼成同一对照。增量只证局部翻译质量反侧，不证任何尺度/求解器的普适设置。

### [Unifying Generative Models with GFlowNets and Beyond v2](https://arxiv.org/html/2209.02606v2)

v1 已将若干生成模型解释为路径上的前后向分解；v2 §5.1/Eqs. 29–33 和 Alg. 1 才增加分开优化生成路径的似然下界与反向策略的一致性目标，反向更新比较同一终点的两条轨迹，不要求该数据点已有外部奖励值。§5.3/Table 2 和 App. C.2 的 CIFAR-10、100 步轨迹、200k 训练迭代、单 V100 对照中，受测 baseline→MLE-GFN 的 FID 为 10.616→10.062，NLL 为 4.276→4.157 bpd；iDDPM 的 NLL 4.198、FID 10.823，不是所有指标天然同步。该分支将噪声参数化后另做反向优化，单个小预算对照没有固定两路总计算，不支持一般性稳定、同计算提升或替换标准日程。作为新增目标和有限验证保留，不把 v1 的统一解释重复当贡献。

### [FP-Diffusion v3](https://arxiv.org/html/2210.04296v3)

v2 §6 只有合成密度与 MNIST 核验；v3 §3.1/Fig. 1 增加有限预训练 score 的跨时间残差对照，较低 denoising loss 不等残差小，尤其靠近小噪声时。§7.3/Table 2 的 VE 概率流 ODE、额外 0.1M 迭代、五次测试重复中，CIFAR-10 VE 的 NLL 为 3.36 对 vanilla 3.61、三阶 DSM 3.38；VE-deep 上 3.32 反而略差于三阶 DSM 3.31。附录 E.4/Table 5 将实际代价显性化：四卡 A100 40 GiB、batch 48、NCSN++ VE 的单次训练迭代为 2.08 对 0.17 秒，显存 49.01 对 23.48 GiB（原表口径）。这里是同评价协议下的新适用证据，非降低采样时延，不能由残差改善推得密度、生成质量与所有 SDE 等价。

### [Meta-Learning via Classifier(-free) Diffusion Guidance v2](https://arxiv.org/html/2210.08942v2)

v1 已有 HyperCLIP/HyperLDM 和全描述零样本；v2 §6.2/Fig. 5B/Table 1 切开训练任务描述的供给，未带描述的训练任务仍用于无条件阶段，测试零样本给新任务描述而不开放该任务带标签支持集。Meta-VQA 且仅 50% 训练描述时，HVAE+HyperLDM (`γ=1.5`) 54.84±0.24、无条件多任务 53.75±0.36、有条件多任务 51.68±0.33；描述齐全时前者 55.10±0.08，后者 54.12±0.80。少样本结果主要移至 App. A.7，不重复计算。结果说明训练支持的权限改变比较，不证明无条件数据越多越好或可去掉测试任务描述；超网络、扩散权重生成及适配开销仍要计。

## 5. 缺口与下一步

- 无待执行的本窗工作。具名更版的采用、纠错和排除见 [发现记录](../_sources/daily-20230202/DISCOVERY.md)；#505 精确 v2 已撤回，不补后版。
- 本窗外部缺口的终态保留项，不用于正面证据、Books 或无遗漏断言：Anthropic、Google Publications/旧 DeepMind、FAIR、Z.ai、百度 ERNIE 和 MiniMax 各需本窗可读的同期官方目录原件、日期可核的官方公告或带时间边界的可复查历史 API。Anthropic 的 Research/News CDX 无回放；Google 的 Blog Atom 已查，邻近 DeepMind 页面不能界定其全部当窗研究发布；Meta Newsroom、GLM-130B 及 ERNIE 的有限仓库边界不能代替这三家技术目录；MiniMax 现官网及 CDX 未还原旧目录。仅拿到相应官方入口或本窗具名原件时重开 §2 对应行和受影响的材料，不扩扫。
- DeepSeek 与 Moonshot 现运营入口及较晚仓库不能排除当时早期团队活动，也不能证明窗内发布；需可核时的官方产品/研究目录首次上线说明，或本窗具名技术原件，才重开各自 §2。既不列窗内候选，也不从两家的缺口推断为零。
- 腾讯混元用户暂停：不取得官网、镜像或替代渠道原件；本窗不以此支持证据、Books 或完整性断言。仅获用户明确恢复授权后定点重开。
- 窗外同家族：Flan Collection 官方博客的原始 Atom `published=2023-02-01T10:16:00.003-08:00`（北京时间 02-02），只在真实归属窗口处理其事件身份；不重列本窗论文。

## 6. 复核

复核者：Laplace（非本日报作者）

结论：通过

[日级独立回执](../_sources/daily-20230202/FINAL_INDEPENDENT.md)覆盖正确公告日、主题范围与停止点、25 个家族及影响处置的更版和分层排除。复核纠正 Flan 博客归属、FROMAGe v1 输出接口、FP-Diffusion 原表训练时长及 MOAT v2 新增的单模型硬件 profile；未把外部保留项当作完整覆盖。三处实物整合的独立写后分别见 [FROMAGe](../_sources/daily-20230202/FROMAGE_POST_INDEPENDENT.md)及 [Flan 与 A2Q](../_sources/daily-20230202/BOOKS_REVIEW_COORDINATOR.md)。V3 字段和一致性校验通过，不替代上述语义验收。
