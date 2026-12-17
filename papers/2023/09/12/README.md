# Daily Research — 2023-09-12

**规范：** V3
**窗口：** 2023-09-11 ～ 2023-09-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T17:12:38+08:00

## 1. 结论

14 个家族通过独立复核，原有候选日期不动。三处 Books 改动分别明确目标权重装载空档的起草边界、视觉推理一致性共享分子和不同分母、以及从原动作轨迹造宏动作词表的条件。局部改善不掩盖 AntMaze Medium、ASR 的 SWB 切片或四概念生成反侧。phi-1.5 权重和 DeepMind 能量模型的独立机构公开时点不拿后发资料补签。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1,470 个 pubDate；9 月邻项为 09-06 DevDay 与 09-13 Dublin  | 已检查 | 限公开 RSS；预告/办公室新闻非机制 |
| SRC-ANTHROPIC | [官方历史 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 从 09-07 Claude Pro 直接到 09-14 BCG，无本窗标日；另看当年 [09-04 Research 回放](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research) 的窗前边界。 | 已检查 | 限已恢复的两份作者目录，不充当目标日 Research 快照。 |
| SRC-GOOGLE-AI | [Google Research 9 月归档](https://research.google/blog/2023/09/)无本窗行；[DeepMind 机构页](https://deepmind.google/research/publications/82491/)现标 09-11，而 [EBM arXiv v1](https://arxiv.org/abs/2309.05803v1)最早可能公告为 09-13 BJT。 | 受阻 | 现站标日不足以确认本窗全文：同期原 URL 精确 CDX 无捕获，晚出的公开正文不能替代当期官方原件。 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)，标日序列涵盖 09-12 至 09-03；第 24 页从 09-12 到 09-10 无 09-11 日期，限该目录 | 已检查 | 目录日期不是论文首次公开；仅作限域定位 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-04&until=2023-09-12) / [Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-04&until=2023-09-12) 主支日切片无下页；Qwen 三条含 #289 微调，Qwen-VL 两条含 DocVQA 说明与合并。 [DocVQA 补丁](https://github.com/QwenLM/Qwen-VL/commit/157074d4cac1f625118d7398ea35f8fa5546c5d6.patch)只改评测文档，调用旧入口。 | 已检查 | 两个具名主分支和工件，不外推全部权重或机构发布。 |
| SRC-DEEPSEEK | [DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)检索到较晚的发布材料，不能回填当期官网 | 受阻 | 需同期官方公开档或具名正文 |
| SRC-MOONSHOT | [默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-10T16%3A00%3A00Z&until=2023-09-11T16%3A00%3A00Z)有效 `currentOid=4501715…`，本窗提交分组空且无续页；另查现行 [Kimi Blog](https://platform.kimi.com/blog)作为来源边界 | 受阻 | 缺 2023 年同期站点发布档；有效分支空不证明没有部署 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 确版补丁](https://github.com/zai-org/ChatGLM2-6B/commit/3d0225f969d56c058f052f6800a21630d14a1184.patch)于 09-11 15:40:36 BJT 仅增加已有 Chuanhu UI 项目介绍，无模型或运行时变更。 | 受阻 | 已排除具名事件；项目主线不能代机构 Research。 |
| SRC-BYTEDANCE-SEED | [现行 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)英文切片 11/11 、无续页；09-09 AudioLDM 2 与其他日期条目不是本窗论文公告 | 受阻 | type 2 技术博客接口空，不推同期博客无发布 |
| SRC-BAIDU-ERNIE | [默认 release/v1.5 精确窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-10T16%3A00%3A00Z&until=2023-09-11T16%3A00%3A00Z)有效 `currentOid=c5d8c03…`，本窗提交分组空且无续页；[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)未恢复本窗记录 | 受阻 | 后来的开源工程不能代同期机构研究档 |
| SRC-XIAOMI-MIMO | [官方 MiMo 发版仓](https://github.com/XiaomiMiMo/MiMo)所指 2025 开始的系列 | 不适用 | 不外推此前小米研究 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog)可打开但可见返回为现代条目 | 受阻 | 待同期作者正文或官方快照 |
| SRC-ARXIV | [09-13 的 CS recent 存档](https://web.archive.org/web/20230913185629id_/https://arxiv.org/list/cs/recent)只显示 09-13 的首 25 条；本窗 DataCite 566 个全学科登记只用于具名主题和日期复算；六项及一项排除已核 exact v1 | 受阻 | 09-11 历史原榜和完整 Replacement 未恢复，需确含当批的历史页或同期邮件 |
| SRC-LLAMA-CPP | [Metal #3084](https://github.com/ggml-org/llama.cpp/pull/3084)、[#3116 Apple 构建](https://github.com/ggml-org/llama.cpp/pull/3116)已对日；#3110/#3127 的 merge 事件不在此北京日。 | 已检查 | 源收据限定具名事件，#3110 当窗 PR 预览不等确版落地主干。 |
| 表外：[Hugging Face Daily Papers](https://huggingface.co/papers?date=2023-09-11) | [日期 API](https://huggingface.co/api/daily_papers?date=2023-09-11)首批 3 条，跟随 [Link](https://huggingface.co/api/daily_papers?date=2023-09-11&p=1) 得 200 空数组、无续页；1 条确版入选，2 条范围排除。 | 已检查 | 只覆盖此聚合切片；上榜及其日期字段均不证明 arXiv 首公开或整榜覆盖。 |
| 表外：[phi-1.5](https://huggingface.co/microsoft/phi-1_5) | 技术报告最早公告及登记均落下一北京日；[HF 窗前树](https://huggingface.co/api/models/microsoft/phi-1_5/tree/6157c47c1f123fc38219fe0c7db5cc5fb60d41b9)与[窗内树](https://huggingface.co/api/models/microsoft/phi-1_5/tree/07a048efa7390c89ded2d818d1149b41ff623b8e)有同号权重。 | 受阻 | 需本窗的权重公开可见证据；仓内先存有权重或读到卡片不代表当时公网可见。 |

详见[当日本窗来源与日期停点](../_sources/daily-20230912/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LLMCad](https://arxiv.org/abs/2309.04255v1) | 2023-09-11 | 在目标模型受 I/O 约束时让小模型驻留并在装载空档继续生成，批量验证、错误回退与预取共同决定端侧代价；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#flash-resident-target-改写-draftverify-成本模型)仅补装载空档边界、互斥和拒绝后的回退，独立写后已通过。 |
| [SayNav](https://arxiv.org/abs/2309.04077v1) | 2023-09-11 | 以持续更新的场景图约束高层导航，再把局部目标交给已有控制器；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 的高低层分责](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#hierarchical-generative-planner-要把-subgoal-与低层轨迹分权)已分离高层目标、低层执行及 oracle 对照；本例为有感知反退的模拟证据。 |
| [CURE 视觉推理一致性](https://arxiv.org/abs/2309.04461v1) | 2023-09-11 | 从同一视觉证据派生中间问题与最终判断，双向条件得分不等于内部推理证据；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#联合成功与条件成功要回到同一个原始人口)仅补同一联合分子及两个支持集、空分母，独立写后已通过。 |
| [Qwen #289 微调制品](https://github.com/QwenLM/Qwen/pull/289) | 2023-09-11 | 同一项目明确全量与 adapter-only 交付，不把量化底座、回载身份和训练精度混作一种产物；1 + 2 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-LORA` Ch30；维护窗口的脚本与配置事实，非新训练方法；不同保存路径不签通用兼容。 |
| [llama.cpp #3084 Metal Prefill](https://github.com/ggml-org/llama.cpp/pull/3084) | 2023-09-11 | 多个 Metal 热路径共改，pp 512 提升并未带来同幅 tg 128 效益；2 + 1 + 2 = 5。同家族另收 [#3110 CUDA 公开预览 `54f041b`](https://github.com/ggml-org/llama.cpp/commit/54f041b66e372afbf10a98de3f66ce65d2d5c77a)：在适用路径把输入量化前移到跨卡传输之前，并按列分块；不重评分，不计最终合入。 | 标准完成 | 已有覆盖：`INFER-PREFILL` [Ch43 时间边界](../../../../books/part-05-inference-system/43-prefill.md#ttft-不等于-prefill-kernel-time)，已有执行阶段对客户端 TTFT 与 Decode 的边界。#3110 仅报告：静态数据路径及早期 PR 反侧，未证预览版或主干的净收益。 |
| [DeepEval v1](https://arxiv.org/html/2309.04369v1) | 2023-09-11 | 多主体互动下把位置/对手与评分口径绑定，不能由静态单模型榜代表；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；局部赛制与顺序对照，未给对手无关的通用模型排行。 |
| [From Text to Mask v1](https://arxiv.org/html/2309.04109v1) | 2023-09-11 | 从冻结生成主干得文本定位并以空间自注意力传播；用难例区分条件识别和掩码质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 密集空间读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)已有生成先验上的文字条件密集读出；仅保早期消融。 |
| [Mobile V-MoEs v1](https://arxiv.org/abs/2309.04354v1) | 2023-09-11 | 让整张图共用一次专家选择，并以粗类监督限制路由；分别比较等计算分类质量与每图激活参数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21 的稀疏预算与 dispatch 轴](../../../../books/part-02-model/21-moe.md#稀疏收益取决于-expert-branch-在整网中的-compute-leverage)及[路由监督](../../../../books/part-02-model/21-moe.md#路由条件与打分几何)已给决策轴；此处保留有限视觉对照，不以参数账替设备实测。 |
| [Subwords as Skills v1](https://arxiv.org/abs/2309.04459v1) | 2023-09-11 | 从同动作空间的已有轨迹构造可变长、可重组的动作词表，令稀疏奖励策略直接在词表上探索；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 Action chunk](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk)只补宏动作词表的制备与执行前缀的上限；已独立写后 |
| [EMMA v1](https://arxiv.org/abs/2309.04041v1) | 2023-09-11 | 用同一视觉素材里的细粒度属性和关系题拆分失败，分别观察指令适配后的改善与剩余弱项；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 的集合、关系与状态](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签)已分字段验收与总体分。 |
| [Manifold-based Verbalizer Space Re-embedding v1](https://arxiv.org/abs/2309.04174v1) | 2023-09-11 | 不更新骨干时，用带标签的同类近邻重建读出空间，让 few-shot 分类不依赖原词表中自然标签词的距离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch29 结构化读出](../../../../books/part-04-training-system/29-sft.md#结构化读出必须先声明输出语义)已有读出与骨干训练分责；实例库与求解费不能由 tuning-free 省去。 |
| [Multiple Representation Transfer for ASR v1](https://arxiv.org/abs/2309.04031v1) | 2023-09-11 | 将多个层或上下文教师表征接至同一转导器训练，显示更多教师信息的收益随数据量和测试切片变化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 Distillation](../../../../books/part-04-training-system/29-sft.md#distillation先定义目标与-prefix再比较-teacher)已有教师上下文、独立质量与总费用分账。 |
| [Create Your World: L2DM v1](https://arxiv.org/abs/2309.04430v1) | 2023-09-11 | 将旧个性化概念的持续保留，与一次采样时遗漏概念或绑错属性分开处理和验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch29 旧监督与读出分责](../../../../books/part-04-training-system/29-sft.md#无旧图像时保持监督与旧读出须保存不同参考)与 [Ch24 条件影响](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从修改范围走向条件影响的控制)已容纳两种失败，局部 CLIP 分数不授跨概念保证。 |
| [MaskDiffusion v1](https://arxiv.org/abs/2309.04399v1) | 2023-09-11 | 无须更新扩散骨干，从当前词—像素响应得局部掩码并回写 cross-attention，改变生成条件的逐步消费；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 条件影响的控制](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从修改范围走向条件影响的控制)已有局部条件不等硬语义隔离。 |

## 4. 证据与知识整合

本节记录作者确版审阅，独立校准另行执行。

### [LLMCad](https://arxiv.org/abs/2309.04255v1)

[v1 §§3.2–3.4](https://arxiv.org/html/2309.04255v1#S3)用分支累计置信度分配树预算、触发 target 批验证，拒绝后丢掉未验证的延伸；置信度只定何时验，不授提交权。无节制并行会抢计算和内存，流水线只给小模型用 target 装载且未触内存上界的窗口，不让两模型计算重叠。表 2–4 和 §4.5 将 Jetson 的 IoT 工作点与 CPU 运行的手机 INT4 工作点拆开，按同 target 比基线、质量和单 token 耗时；Orin 的 mT5 翻译与 BLD 持平，不是各档固定增益。任务精度比对不证明任意抽样精确；并发、热稳态与服务 SLO 不从论文推得。

### [SayNav](https://arxiv.org/abs/2309.04077v1)

[v1 的在线场景图与低层规划](https://arxiv.org/html/2309.04077v1#Sx3)把 RGB-D、语义分割和位姿变为位置化对象/房间，下游只给 LLM 看当前局部子图；执行失败或短计划耗尽时重新计划。表 1 用 GT/视觉图和 oracle/PointNav 分别换边：GT→视觉在同一 oracle 控制器中成功率下降，小目标和隔玻璃深度是明确失败。基线的路径效率反而最好，不能把成功率当行驶效率；原实验为模拟多对象导航，不能保证实体传感或控制安全。

### [CURE 视觉推理一致性](https://arxiv.org/abs/2309.04461v1)

[v1 §3.2](https://arxiv.org/html/2309.04461v1#S3.SS2)在同一图像上分别测最终选项、全部子题以及二者同时答对；前向的分母是全部子题答对样本，反向分母是最终答对样本，并非把正确子答案喂回模型。1622 项用 LLM 草拟、人工参与核对，固定选择题不是自动裁判的自由 CoT 验真。表 2/3 中 SFT/RLAIF 对最终选择和一致性有条件增益，但消融的子题预测不使用其生成 rationale、所以子题分不变；人评与模型差距仍在，文字线索、每模型不同条件人口和覆盖不足不能隐藏。

### [Qwen #289 微调制品](https://github.com/QwenLM/Qwen/pull/289)

[af22d5e0c 补丁](https://github.com/QwenLM/Qwen/commit/af22d5e0c.patch)把训练精度选择与 GPTQ 4-bit 底座分开；脚本 fp16 限制不泛化至算法。LoRA 配置含 `wte/lm_head` 声明；非 ZeRO3 默认 `none` 按参数名提取 LoRA，ZeRO3 另聚集 16-bit 状态，实际序列化还经过 Trainer/PEFT。非默认 `lora_only` 分支却直接遍历字典而按键值对解包，并沿用旧变量，不能概括成各种 bias 配置均正确提取；配置里的 `modules_to_save` 也不证明实际落盘字节。会话 mask 保留结构标记，不能断言所有非回答 token 完全不计损失。只做静态检查，未启动训练、跨基座回载或验证恢复。

### [llama.cpp #3084 Metal Prefill](https://github.com/ggml-org/llama.cpp/pull/3084)

[确切补丁](https://github.com/ggml-org/llama.cpp/commit/f31b6f4e2d6def3c0bd7c75f75c0c1e8698e0589.patch)同时改归约、掩码、低位路径与 dispatch。PR 正文主表是 **30 核 M2 Max** 的 LLaMA 7B 多精度与 Falcon 7B Mostly F16；pp 512 的 Falcon 提升小于 LLaMA、tg 128 普遍近原点。提交历史本身显示某版掩码对 PP 可行、对 TG 失败后重写，不等于最终实现已经独立数值验证。无单 kernel 因果消融、客户端 TTFT/并发 SLO 或本轮实机。

#### [llama.cpp #3110 CUDA 公开预览](https://github.com/ggml-org/llama.cpp/commit/54f041b66e372afbf10a98de3f66ce65d2d5c77a.patch)

[公开 PR 时间线](https://github.com/ggml-org/llama.cpp/pull/3110)在 09-11 12:44:32Z（北京 20:44:32）从 `c42b303` 强推至固定的 `54f041b`；这是该版当窗已公开的直接证据，不用补丁作者时钟代公开日。此版在 split 且输入是 GPU 上连续张量、选中 `convert_src1_to_q8_1` 的路径，先在主卡准备 Q8_1 再按列块复制给其它卡；未选量化的对应分支传浮点，多 GPU split 才用限定列块步长，不能写成单卡也按同样路径分块。与 Metal #3084 是同仓家族不同事件、不同后端。

[较早 PR 中的单 GPU 评测](https://github.com/ggml-org/llama.cpp/pull/3110#issuecomment-1713736408)（09-11 12:00:10Z，早于上述强推）在 WSL2、RTX 3090 Ti、LLaMA 7B Mostly Q4_0 比 master 与当时 PR：`pp512` 2244.27→2081.22、`tg128` 42.44→37.01 tok/s。该评测未绑 `54f041b`，只能作为**早期方案曾在单卡反退**的证据；不把反退归因于跨卡量化、分块或事件等待中的任何一个，也不签这版数值或多卡净提速。最终合入 `d54a402` 为 09-11 17:55:51Z（北京 09-12 01:55:51），不作为本窗证据。

### [DeepEval v1](https://arxiv.org/html/2309.04369v1)

§§3.2–3.7/4.2–4.3：裁判保存规则和交替轮次，参与者匿名，换对手与起始位置再分别算分；成语接龙表 1/2 按先后及对手给胜率和成功命中，不把被测者合成单一固定题分。公共品博弈的十次重复不是对所有任务收敛的证明；规则／人工与模型裁判的真实独立性、评审偏差与会话开销仍要保留，不能推出自然交互能力或通用模型排序。

### [From Text to Mask v1](https://arxiv.org/html/2309.04109v1)

[Attention Mechanism](https://arxiv.org/html/2309.04109v1#Sx3.SSx2)用词—像素 cross-attention 定候选位置，再依图像 self-attention 扩展对应，生成骨干的密集读出不等另训完整分割器。表 3 的 SelfCross 在 PASCAL VOC 训练集提取伪标签时优于直接 cross，继续叠加 Cross 反而不及；表 5 的 Mug19 干扰类型梯度不同，全部样本的 mIoU 未超过有不同监督的 Mask R-CNN。弱标注下的下游 DeepLab 另训练，个性化输入也有额外适配，不泛化为零额外训练、任意对象或部署可靠性。

### [Mobile V-MoEs v1](https://arxiv.org/abs/2309.04354v1)

[v1 §2.2、图 2](https://arxiv.org/html/2309.04354v1#S2.SS2)：共享 ViT 前段后，每张图只做一次稀疏路由，后续 MoE 层的各 patch 共用这份选择，层内替换的是 MLP，注意力仍共享。训练期用粗类交叉熵额外监督 router；ImageNet-1k 的粗类由稠密 ViT 的混淆图聚类得到，推理不提供真实粗类。它限制了每图访问的不同专家集合，但放弃逐 patch 的自由度，不能把少激活解释成所有权重少驻留。

[v1 §3、图 3](https://arxiv.org/html/2309.04354v1#S3)：ImageNet-1k 验证集，图 3(a) 的 ViT-Tiny/32 在标称 618M FLOPs 下 top-1 从 59.51% 到 62.90%。图 3(d) 的 DeiT-Tiny/16 消融用加宽稠密 MLP 匹配 FLOPs，`k=2` 有益，而 `k=5/10` 已略低于对应 dense；图 3(e) 的 `k=2` 对照中，语义粗类整图 74.42%、随机粗类整图 69.22%，逐 token 端到端路由 74.85%，但后者每图最多激活 11.05M 参数，而语义粗类整图方案为 6.31M。粗类选择质量和实际部署工作集应分别验收；无设备延迟、能耗或峰值驻留实测，换数据或需要细粒度定位时保留逐 token 与 dense 对照，不推广为移动端净提速。

### [Subwords as Skills v1](https://arxiv.org/abs/2309.04459v1)

[v1 §§3.2–3.4/Alg.1、§4.2/表 2–4](https://arxiv.org/pdf/2309.04459v1#page=5)：在同原始动作空间的轨迹上做 k-means 得单步符号，再按相邻片段的观测位移统计与当前词表的差异做合并、删除冗余；不是按频次直接运行 BPE。策略选一个词便展开对应的可变长动作串，不是每轮连续重预测的定长 chunk。表 2 的本法五种子末值：AntMaze Large-diverse 为 0.34±0.46、表中有结果的基线均为 0；Medium-diverse 为 0.40±0.55，反低于引用原论文的 OPAL 0.82±0.04。OPAL 有观察条件、非同实现复现，不能把两行拼作胜负。词长、轨迹支持、探索预算和准备/展开费用均须计，罕见但必需的动作可能被丢弃；没有实机反馈、安全或通用压缩保证。对 Ch26 的差额只提独立 PRE。

### [EMMA v1](https://arxiv.org/abs/2309.04041v1)

[v1 §§3.1–3.2、4.2–4.4/表 1–3](https://arxiv.org/pdf/2309.04041v1#page=7)：以图文标注和候选干扰生成对象、数目、颜色、材质、动作、空间等多选题，再用约 18 万条细粒度多模态训练样本做指令适配。LLaVA 在表 3 整体增加 13.96 个百分点，空间只增 2.47；表 2 有纯语言参照，空间标签还受画面视角与标注标准影响。人评为随机抽取的 500 题，不是整批逐题核实。分项能暴露总分掩盖的失败，不能把某一题型正确率签成真实空间定位、内部感知因果或临床构念。只读 v1；后来改标题的 v2 不回填当期。

### [Manifold-based Verbalizer Space Re-embedding v1](https://arxiv.org/abs/2309.04174v1)

[v1 Method/Eqs. (6)–(12)、Experiments/表 3–4](https://arxiv.org/pdf/2309.04174v1#page=4)：冻结骨干，从有标签示例取 `[MASK]` 读出；LLE-INC 的训练邻域限同类，用局部重建系数和谱求解建立新空间。待测样本标签未知，按原空间近邻的系数映射后再用新空间近邻投票。表 3 同一 tuning-free MNLI 的无重嵌入 / 普通 LLE / LLE-INC 为 42.4/51.9/58.1；表 4 加对比学习会更新骨干，不属同一无参数更新对照。需要有标签参考库、谱求解、近邻检索与跨域验证；「免调骨干」不等零数据、零计算或适用于自由文本生成。

### [Multiple Representation Transfer for ASR v1](https://arxiv.org/abs/2309.04031v1)

[v1 §§3.1–3.2、4.1–4.2/表 1–4](https://arxiv.org/pdf/2309.04031v1#page=3)：以原转导器训练得到的对齐概率，将声学状态和因果前缀预测状态投影到 BERT 教师层目标；教师可在训练时额外读前后话语，部署没有把未来上下文接到预测网络。300 小时表 2 的 Uniform 2L 加 10% mask 的上下文目标，SWB/CH WER 从 18.6/10.1 到 18.1/9.8；2000 小时表 4 比 Uniform 1L 与 2L+Context 时，SWB 10.1→10.3、CH 6.5→6.2，两设置同时改变层数和上下文，不能单独归因。额外教师制备、层选择和训练费用不由学生端无教师推理消除；不授端侧时延或跨语普适。

### [Create Your World: L2DM v1](https://arxiv.org/abs/2309.04430v1)

[v1 §3.3、§4.1–4.3/表 1–2、Fig.10/Limitations](https://arxiv.org/pdf/2309.04430v1#page=10)：训练端用生成记忆回放和旧概念蒸馏来维持历史概念，采样端才以概念注意力和正交约束减少某概念消失或属性串绑。五项顺序学习后的单概念生成表 1，平均 CLIP-L IA/TA 为 80.4/30.1；多概念另有表 2，不能用前者为组合画面签字。作者在限制段明确含四个及以上概念时仍有严重漏画，训练步数、适配参数与对照模块也未全面配平。分别验旧概念与同图组合，不能把视觉相似度当逐对象存在、属性正确或无遗忘。

### [MaskDiffusion v1](https://arxiv.org/abs/2309.04399v1)

[v1 §3.2/式 (2)–(5)、§4.2–4.6/表 1、§5](https://arxiv.org/pdf/2309.04399v1#page=5)：对选出的对象/属性 token 从当前 attention 估像素区域，对重叠作近似惩罚，跨去噪步做平滑并在 Softmax 前加局部掩码；这是回写生成条件，不同于 From Text to Mask 的掩码输出。Stable Diffusion 1.4、512×512 下表 1 的 CLIP score 26.16→26.82，只覆盖剔除极长和复杂多对象交互后的提示；另有 30 提示的人偏好协议，不继承该 CLIP 分母。表中两条运行时间同为 81s 仅限 50 个匹配提示/种子的切片，不是在线 SLO。文本 encoder 自身错配仍限制掩码；无训练不等没有额外算子或每个属性都被正确绑定。

## 5. 缺口与下一步

- 本窗终态保留项：09-11 arXiv 原始 New/Cross/Replacement、近期切片目标组及同期邮件没有恢复，DataCite 只证具名 v1。取得带当期日期和事件类型的原榜、邮件或具名通知才重开对应项。机构缺档需同期目录、明确公开时点的官方制品或作者正文才重开 §2 对应来源；不用于正面证据、不进入 Books、不支持无遗漏断言。混元按授权暂停。
- 本窗终态保留项：[DeepMind EBM](https://deepmind.google/research/publications/82491/) 与 [phi-1.5 权重](https://huggingface.co/microsoft/phi-1_5) 不能由现站标日、后出的精确文稿或模型页回填。仅在取得当窗可读正文或匿名权重分发的原始证据时各自重开，不记候选或知识增量。

## 6. 复核

复核者：Avicenna（原八项及 Ch48/Ch66 写后），Codex（#3110 公开预览），Euler（后六项首批准入），Leibniz（后六项实文与 Ch26 写后）；不复签各自的证据写入。

结论：通过

- 原八项核 LLMCad 目标权重装载和小模型计算不重叠的限定、CURE 条件分母、Qwen 不同制品分支、Metal M2 Max 的阶段口径、Mobile V-MoE 图 3 的不同对照。#3110 实查公开 PR 时间线的 SHA 与 12:44:32Z；静态 Q8_1 路径不绑定早期单卡跑分。三处 Books 核实际段落，Ch26 保留实际执行前缀的上限，不把宏动作词表当物理许可。
- 后六项核确版、正反两侧及实验人口；EMMA 用 v1 题名。排除抽核含 04428 的概率测度、HF 的两项任务范围、Qwen-VL 仅评测文档与窗口外合入；机构快照和历史榜未恢复不签零命中。V3 结构校验通过。
