# Daily Research — 2024-01-23

**规范：** V3
**窗口：** 2024-01-22 ～ 2024-01-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T10:22:36+08:00

## 1. 结论

收录的是 01-22 北京时间公开事件，不是 01-19 的 arXiv 提交，也不是 01-23 期的公告。首要判断有三条：量化位宽不能替代累加器的正确性约束；图级激活切分降低临时峰值不等于减少持久 KV；同一 speculative decoding 名称之下，冻结与联合训练保的是不同 target，贪心等价也不能签发非零温采样等价。

本窗 28 个唯一候选家族已通过独立复核（深入 10、标准 18）。Seed 目录、作者发布记录与 N291 指向同一 Depth Anything 家族；CivRealm 的 arXiv 公告日不变，早稿与技术增量留 §5，不计候选。原榜 519 个条目是三个栏目的发现背景，不是论文审阅数量。Ch49 两处已整合并通过独立写后复核；另有 3 项已有覆盖、23 项仅报告。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 解析北京时间 2024-01 切片，01-16 [Democratic Inputs](https://openai.com/index/democratic-inputs-to-ai-grant-program-update/) 与 01-25 [Embeddings/API](https://openai.com/index/new-embedding-models-and-api-updates/) 两条在 RSS 中相邻，原页日期一致；本窗无可见条目 | 已检查 | 仅覆盖 RSS 可见的官方目录，不以 01-21 Research 快照或 API 日志证明全站无遗漏 |
| SRC-ANTHROPIC | [Research 01-19](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)，[News 窗前](https://web.archive.org/web/20240120053220id_/https://www.anthropic.com/news)及[窗后](https://web.archive.org/web/20240123004341id_/https://www.anthropic.com/news)实际渲染卡片，首页自 Sleeper Agents 往前至 Claude 2.1；未发现本窗相关新条目 | 已检查 | 结论限原站快照目录可见部分，不以占位提示作零 |
| SRC-GOOGLE-AI | [Google Research Publications 窗前](https://web.archive.org/web/20240121034215id_/https://research.google/pubs/)及[窗后](https://web.archive.org/web/20240124020413id_/https://research.google/pubs/)、[官方博客 2024](https://research.google/blog/2024/)一月可见卡片至 01-23；[DeepMind P6](https://deepmind.google/research/publications/page/6/) 可见日期 01-26 → 01-20 → 01-17，[P7](https://deepmind.google/research/publications/page/7/)确认更早 | 受阻 | DeepMind 目录已跨界，Google Publications 档案仍欠逐日出版日期映射 |
| SRC-META-AI | [Meta Publications P20](https://ai.meta.com/global_search/?page=20) 缓存页在 01-25 → 01-18 → 01-09，W4A16 SplitK 卡片为 01-09，未改归属 | 已检查 | 只支持该出版目录的可见跨度，不等同全站原档 |
| SRC-QWEN | [官方 Blog P8](https://qwenlm.github.io/blog/page/8/) 至 01-25 Qwen-VL；[末页 P9](https://qwenlm.github.io/blog/page/9/) 由 01-23 [Introducing Qwen](https://qwenlm.github.io/zh/blog/qwen/) 跳至 2022 旧帖；本窗无可见发布 | 已检查 | 只作官方 Blog 及具名原件的有界判断，不以空提交推断机构无论文 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/) 同期快照查询无记录；定点 [LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[MoE](https://github.com/deepseek-ai/DeepSeek-MoE)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 本窗查询缓存无提交 | 受阻 | 需同期站点发布记录；不以 Git 默认分支或空档案覆盖发布 |
| SRC-MOONSHOT | [Kimi](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/) 只恢复 01-18 网页壳；官方 GitHub 窄查缓存无提交 | 受阻 | 壳没有历史研究目录，需同期官方可读公告或直接原件 |
| SRC-TENCENT-HUNYUAN | 用户授权维持暂停；未访问注册表的混元入口 | 受阻 | 用户授权恢复后再处理；不记无命中 |
| SRC-ZAI | [Z.ai/智谱研究](https://www.zhipuai.cn/zh/research) 同期快照查询无记录；[官方 GitHub](https://github.com/zai-org) 定点查询未恢复当日记录 | 受阻 | 需同期 GLM 发布页；从 arXiv 获得 OrchMoE 不证明官方目录覆盖 |
| SRC-BYTEDANCE-SEED | [官方 2024 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，US/CN 论文、博客均沿真实游标至终页。返回实体无当窗日期字段命中；论文目录 ID 28 与原榜 N291、作者 01-22 发布为同一 Depth Anything 家族，已归并 | 受阻 | US 论文仅 47/52 实体，CN 论文无实体、博客仅各 2 项，不能覆盖未返回部分；见[续查口径](../_sources/daily-20240123/BOUNDARIES.md#定点补查seedqwen-与-openai) |
| SRC-BAIDU-ERNIE | [千帆旧更新档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88)的 01-22 记录有预置模型详情、流量限制说明和计算 ERNIE token 长度的 SDK 接口；不支持新模型机制。[ERNIE 博客](https://ernie.baidu.com/blog/zh/)同期快照查询无记录；[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)的本窗空查询只作补检 | 受阻 | 已核当窗更新档，不替代同期 ERNIE 研究与首发目录；取得带日期的官方目录或具名原件后仅复查相应线索 |
| SRC-XIAOMI-MIMO | [小米官方开源索引](https://tech.mi.com/opensource)列 MiMo 为首个开源推理大模型；[公司时间线](https://www.mi.com/global/about/)列 MiMo 发布在 2025；[仓元数据](https://api.github.com/repos/XiaomiMiMo/MiMo)创建字段为 2025-04-26T09:31:17Z | 不适用 | 该项目入口晚于本窗；不是对小米全部历史研究作判断 |
| SRC-MINIMAX | [MiniMax Blog](https://www.minimax.io/blog) 同期快照查询无记录；缓存的 GitHub 组织数据只见后期公开活动 | 受阻 | 需同期公司模型/技术发布原件 |
| SRC-ARXIV | [官方原榜的存档重放](https://web.archive.org/web/20240122050251id_/https://arxiv.org/list/cs/new)，Mon, 22 Jan 24，New 1–291、Cross 292–337、Replace 338–519，无后页；见[首批](../_sources/daily-20240123/CALIBRATION.md)与[边界及分流](../_sources/daily-20240123/BOUNDARIES.md) | 已检查 | 榜内按主题筛检；不证明其他科目全榜或论文全网首次公开 |
| SRC-LLAMA-CPP | [#5060 合并](https://github.com/ggml-org/llama.cpp/pull/5060#event-11554908240)已定位到窗内，#5041/#5047/#5050/#5051/#5054 和 #5063 讨论首帖在窗外；[分流](../_sources/daily-20240123/BOUNDARIES.md) | 已检查 | 只检查改变量化/评估语义的具名事件，不列普通 PR，也不把历史 API 空结果当覆盖 |
| SRC-OPENREVIEW | 只定点 [Zero Bubble](https://openreview.net/forum?id=tuzTN0eIO5) 与 [CivRealm](https://openreview.net/forum?id=UBVNwD3hPN)；论坛出现验证页，ICLR 可读正式 PDF 不是历史公开记录 | 受阻 | 需可正常访问的精确历史版与公开时间；不绕过验证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Resolution Chromatography v1](https://arxiv.org/html/2401.10247v1) | 2024-01-22 | 以跨分辨率 SNR 对齐解释去噪次序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：解析条件窄，演示不足以签发调度处方 |
| [SSR v1](https://arxiv.org/html/2401.10417v1) | 2024-01-22 | 混合复用与空间并行，并为真实通信成本搜索 Pareto；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [融合范围与调度粒度](../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束) |
| [A2Q+ v1](https://arxiv.org/html/2401.10432v1) | 2024-01-22 | 在零和浮点约束及量化充分条件下放宽整数累加预算并投影初始化；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [PTQ/QAT](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)，独立写后通过 |
| [DeepEdit v1](https://arxiv.org/html/2401.10471v1) | 2024-01-22 | 无 logits 时用文本推理步做约束与回退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：封闭编辑问答的约束不构成通用规划正确性 |
| [Generative Dense Retrieval v1](https://arxiv.org/html/2401.10487v1) | 2024-01-22 | 生成只路由簇，细粒度排名留给显式索引；2 + 2 + 2 = 6 | 标准完成 | 仅报告：NQ 把可维护性动机变成证据，但尚不证明动态索引工作负载收益 |
| [FuseLLM v1](https://arxiv.org/html/2401.10491v1) | 2024-01-22 | 异 tokenizer 的分布对齐与教师融合代替异构 weight merge；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留跨教师补偿及代价，不据单一工作负载追加普遍融合规则 |
| [Mementos v1](https://arxiv.org/html/2401.10529v1) | 2024-01-22 | 把序列图像的对象命中与行为错误拆开诊断；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [视频评估先确认模态与时间信息是否必要](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要) |
| [OrchMoE v1](https://arxiv.org/html/2401.10559v1) | 2024-01-22 | 不依赖推理时外部 task ID 的两段 adapter 选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不把 SuperNI 任务簇归纳为可迁移技能标签 |
| [AutoChunk v1](https://arxiv.org/html/2401.10652v1) | 2024-01-22 | 按 activation liveness 在内存硬预算下选择子图和 chunk 维；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [图级执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期)，独立写后通过 |
| [Knowledge Consistent Alignment v1](https://arxiv.org/html/2401.10768v1) | 2024-01-22 | 将训练样本按基座知识测验分流，显式对照开卷、丢弃和拒答；2 + 1 + 2 = 5 | 标准完成 | 仅报告：测验是代理变量，不能当作参数知识真值 |
| [Medusa 技术报告 v1](https://arxiv.org/html/2401.10774v1) | 2024-01-22 | 相对早期项目的联合训练、自蒸馏与质量边界；重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [草稿变体与 target 身份](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)、[分布变化](../../../../books/part-05-inference-system/48-speculative-decoding.md#允许改变分布之后质量仲裁不是透明加速) |
| [TransNormerLLM v2](https://arxiv.org/html/2307.14995v2) | 2024-01-22 | 相对 v1，位置编码选择变化及稳定递推的证明和比较证据；重要修订，不重复评分 | 深入完成 | 仅报告：受限代数等价和位置消融不改通用长上下文分支 |
| [SFT Data Composition v3](https://arxiv.org/html/2310.05492v3) | 2024-01-22 | 相对 v2，新增相同数据量对照、跨域/OOD 与随机种子结果；重要修订，不重复评分 | 深入完成 | 仅报告：增补验证而非新的 SFT 默认配比 |
| [E5-Mistral v2](https://arxiv.org/html/2401.00368v2) | 2024-01-22 | 相对 v1，新增 MTEB 直接重合审计及不可见上游污染边界；重要修订，不重复评分 | 深入完成 | 仅报告：方法未换，新增核查不能认证 GPT-4/Mistral 预训练无污染 |
| [Inflation with Diffusion v1](https://arxiv.org/html/2401.10404v1) | 2024-01-22 | 固定空间 SR 先验与可训练时间模块，按数据预算比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：私有空间预训练成本与视频适配分开算 |
| [x-elm v1](https://arxiv.org/html/2401.10440v1) | 2024-01-22 | 按语言簇独立继续预训练，以异步拓展换运行期选择成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能从训练 token 匹配外推 serving 等预算 |
| [Critical Data Size v1](https://arxiv.org/html/2401.10463v1) | 2024-01-22 | 用训练动态的延迟峰分离样本不足和慢泛化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：grokking 配置特定，非预训练 scaling law |
| [Cross-lingual Editing v1](https://arxiv.org/html/2401.10521v1) | 2024-01-22 | 编辑准确率不等跨语脚本一致性，给出反例切片；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未隔离语言、数据及模型架构差异 |
| [MuMo v1](https://arxiv.org/html/2401.10660v1) | 2024-01-22 | 用单语较长词元作候选，基座词元链验证，显式权衡验证成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把较快采样解释为分布保持 |
| [Structured Code Representations v1](https://arxiv.org/html/2401.10716v1) | 2024-01-22 | 固定模型架构，以序列化 CST 作为继续预训练目标的输入输出表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限低数据实验不决定所有代码模型的表示 |
| [Tool-LMM v1](https://arxiv.org/html/2401.10727v1) | 2024-01-22 | 同义工具使正确标签变成集合，区分多模态判别与真正执行；2 + 1 + 2 = 5 | 标准完成 | 仅报告：匹配的结果不是工具调用安全或成功率 |
| [ActAnywhere v1](https://arxiv.org/html/2401.10822v1) | 2024-01-22 | 区分外观场景条件与逐帧前景运动约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受分割与固定镜头样本条件限制 |
| [VTCD v1](https://arxiv.org/html/2401.10831v1) | 2024-01-22 | 用组合干预缓解视频 attention 单头遮蔽低估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务和干预相关，非通用可解释性认证 |
| [Depth Anything v1](https://arxiv.org/html/2401.10891v1) | 2024-01-22 | 分开扩充无标注视觉数据与保留预训练语义，验证稠密表示迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单目、固定训练协议和迁移对照不能作为世界状态或闭环控制证据 |
| [Editing Language Models v1](https://arxiv.org/html/2401.10647v1) | 2024-01-22 | 编辑后需单验不相关输入的安全回归，不以编辑准确率代签；2 + 2 + 2 = 6 | 深入完成 | 仅报告：采用防御性评价结论，不复述攻击内容 |
| [Ensembler v1](https://arxiv.org/html/2401.10859v1) | 2024-01-22 | 拆分推理下，推理端多模型架构使固定威胁协议的观察结果与任务效用分开；2 + 2 + 2 = 6 | 深入完成 | 仅报告：固定视觉对照不提供差分隐私或通用保密保证 |
| [Pruning for Protection v1](https://arxiv.org/html/2401.10862v1) | 2024-01-22 | 安全、长上下文与普通基准随剪枝强度不共同排序；2 + 1 + 2 = 5 | 深入完成 | 仅报告：区分评判口径和防御效应，不采用攻击输入或部署阈值 |
| [llama.cpp #5060 合并](https://github.com/ggml-org/llama.cpp/pull/5060#event-11554908240) | 2024-01-22 | 为既有低位配置补尺寸/困惑度工作点，并区分格式与架构支持；2 + 1 + 2 = 5 | 深入完成 | 仅报告：历史兼容性事件，修复不倒灌到合并版本 |

## 4. 证据与知识整合

### [Resolution Chromatography v1](https://arxiv.org/html/2401.10247v1)

§3.1–3.3 把降采样后的 signal/noise 比重映射至原噪声日程，按分辨率拆各阶段的相对贡献；粗细变化不是统一的离散切换。图 4 是分辨率谱分解，图 5 是级联残差流程；§4.3 [图 7](https://arxiv.org/html/2401.10247v1#S4.F7) 才是定时切换 prompt 的直接证据。附录 A 给理论假设。图 7 是机制示例，不是固定质量目标下的速度对照；换缩放核、噪声调度或 guidance 时不把图中的峰值直接变成生产阈值。

### [SSR v1](https://arxiv.org/html/2401.10417v1)

§4.2–4.5 分配 AIE/PL 并局部转发，联合选资源、跨单元通信与 pipeline；§5.2.2 表 6 同时列出 A10G/TensorRT，这里只采用 VCK190 上 SSR-sequential/spatial/hybrid 子列在同 latency budget 下的吞吐比较，不取 GPU 跨板倍率。§5.2.6 逐项启用转发、空间化与细粒度流水，给出同板对照。§5.1、表 3–5 的对象是 INT8 视觉 Transformer、batch 1/3/6，输入为图像、输出为分类，token 长度/在线并发不适用。Ch49 已将融合边界、重叠、layout/通信和真实资源共同纳入执行计划。

### [A2Q+ v1](https://arxiv.org/html/2401.10432v1)

§3.1 命题 3.1、附录 A.1：原 A2Q 按激活最大绝对值乘权重 L1 设界；概念证明中零和的整数权重使正、负权重的总幅值相同，可用输入范围宽度乘正权重和得更紧界。§3.3 命题 3.2、附录 A.2 的实际做法改约束零和浮点权重及 scale 折算后的 L1 预算，以对称、向零舍入的量化保持符号方向且不增幅；不要求导出整数码也零和。§3.2 的连续欧氏投影是初始化，不是离散格点全局最优。§4.1–4.2 与附录 B.2–B.3 分开比较界、初始化和组合收益；depthwise 小点积受零和约束可能反退，CIFAR/ImageNet 仿真不证 kernel 提速。实际 bias、非零初态、zero-point、不同精度的 partial-sum 必须另验。窄命题写入 Ch49 PTQ/QAT 段后，失败仍保原累加或既有训练路径。

### [DeepEdit v1](https://arxiv.org/html/2401.10471v1)

§3.1–3.6 以文本步骤而非 token logits 做验证：局部检查连贯、事实编辑可由检索提出修正，全局失败可回退分支，不需要修改权重。表 1–3 的 MQuAKE 对照区分约束与检索贡献，比较的是已给编辑集合下的答案正确率；DFS 与 verifier 都增加调用，没证明等预算端到端延迟或正确性，局部可判约束也不能替代全局事实验证。

### [Generative Dense Retrieval v1](https://arxiv.org/html/2401.10487v1)

§3.1–3.4 把“生成完整文档 ID”的记忆压力改成“生成少量簇 ID，再在显式文档向量中做排序”。§4.1–4.4 及表 1–4 分别看多位置 ID 误差、训练/候选语料大小与簇适配负样本；NQ 检索比较报告 4 个随机 seed 的均值。分类错的簇仍会丢召回，此法也没有消除 document encoding、索引刷新或后段扫描成本，不宜把固定语料实验当在线更新能力。

### [FuseLLM v1](https://arxiv.org/html/2401.10491v1)

§3.2–3.3：在相同训练文本上提取各教师分布，以动态时间规整对齐 token 序列，再映射词表。MinCE 用同一监督文本的交叉熵选教师分布，并和原语言建模损失混合；不是把异构 weights 取均值，也不是对每个预测无误的认证。§4.1–4.5 比较 Llama-2/MPT/OpenLLaMA 的 7B 设定、MiniPile 上同 target 的 CLM/单教师与多教师、不同对齐法，见表 1–4；附录 I 换最强代码模型 OpenLLaMA 作 target 后，FuseLLM 的 MultiPL-E 平均仍低于该原 target，支持“缓解失配”而非“总胜最强”。控制 student 训练设置不能抹去多个 teacher forward 和分布存储。

### [Mementos v1](https://arxiv.org/html/2401.10529v1)

§2.1–2.2、表 2–3：对有序图像描述分开抽对象和行为词，对同义词归并后分别计 precision/recall；不同模态入口按实验中 single/multi-image 设置处理。观察到行为错误及弱相关，不能据相关性认定对象误认必致时序失败。附录 B 的 200 段/四模型人工抽取对照未覆盖全部模型；GPT-4 抽取通常偏高，不是事实真值。Ch66 已把时间线索的必要性与模型表现分开验收，且不把高级判分器当实际信号，纳入为有界对例而不改书。

### [OrchMoE v1](https://arxiv.org/html/2401.10559v1)

§3.1–3.3 对输入推断任务分布，再由任务到技能分配表混合 adapter，部署不需提供 task ID 不意味着训练脱离任务划分。§4.1–4.3、表 1–3、图 2 比较 T5-XXL 和 GLM、SuperNI 任务切分与可训练参数量，另测 10 个未见任务；Rouge 对比和任务簇图不是技能可解释性的因果证明，作者未给生产 router 失误/成本校准，不以同参数宣称同 latency。

### [AutoChunk v1](https://arxiv.org/html/2401.10652v1)

§3.1–3.4、式 (8)–(11)：根据 DAG 依赖验证 chunk 维传播与重组，生命周期估峰，按 FLOPs、节点数、stride 等 proxy 经 DP/beam search 找预算内方案；没有语义上可分的维、chunk 后并行度大幅下滑或重组输入/输出常驻，都会限制收益。§4.1 图 5–6 和表 1 在 PyTorch/A100 80GB 的 GPT prefill、ViT 和 Stable Diffusion U-Net 等固定负载上比较未切分及融合注意力；吞吐代价与 activation 峰值一同报告，非在线 decode、KV 占用或并发尾延迟，未披露的精度/负载细节不补猜。Ch54 区分临时 activation 与持久 state；图级搜索和计算/拼接代价只有 Ch49 拥有，不建议在显存章另开重复实现。

### [Knowledge Consistent Alignment v1](https://arxiv.org/html/2401.10768v1)

§3.2–3.3 用模型作知识多选测验，把被判需外部信息的样本改成带参考的开卷训练，另测删样本和拒答；表 1–3 对多个 backbone 比 GPT-4 判定幻觉/帮助性与 ROUGE。拒答降低可观测错误但也改变作答集合，附录 C 的拒答率需和条件化指标同读。来源知识真伪、探测能力与参数中是否已有事实是不同变量；保留这一对照，不把测验阈值推广为数据入库法规。

### [Medusa 技术报告 v1](https://arxiv.org/html/2401.10774v1)

[Together 原项目文章](https://www.together.ai/blog/medusa)公开日期 2023-09-11 已有多头和树验证；现页有后期更新，01-22 差异还以论文 §3.2–3.3 与作者仓 [release 提交 4c291e4](https://github.com/FasterDecoding/Medusa/commit/4c291e4555fc733a728811ba28a78ff89d8dc67c)作边界。冻结的 Medusa-1 与 joint Medusa-2 的实质差别是后者将目标 next-token loss 与 heads loss 一起训练主干；改了 checkpoint，质量近似不是原 checkpoint token 等价。自蒸馏生成训练输出而不是“免数据”。§4 的 Vicuna/Zephyr 作者实验比较生成与 MT-Bench；greedy 和 typical acceptance 必须分开，typical 是质量折中，不是 exact rejection 采样。Ch48 已分别说明冻结主干仍需验证、重训后 target 身份改变，以及允许改变分布是独立质量验收；不新增书稿，不把作者吞吐比例传播到完整服务。

### [TransNormerLLM v2](https://arxiv.org/html/2307.14995v2)

R409。旧 [v1](https://arxiv.org/html/2307.14995v1) 已有线性 attention、gating、Lightning Attention 和稳定递推算法，故不重记。v2 §3.3/附录 C 的归纳是原状态与缩放状态之间的代数等价，覆盖两种推理递推在给定前提的同输出，不覆盖任意浮点/低精度实现稳定。§4.1 表 3 不应只读 caption：LRPE-d 质量较好，正文实际为速度选择首层 LRPE-d、其余层纯指数衰减的 Mix。§4.2 是另加的质量证据；附录 E 表 12 的 7B、A100 NVLink、batch 2/2048 是另一个训练比较，不能把它与 175B 扩容配置拼成速度和质量同时胜出的结论。

### [SFT Data Composition v3](https://arxiv.org/html/2310.05492v3)

R436；相对 [v2](https://arxiv.org/html/2310.05492v2)，附录 H 表 6 把 GSM8K 派生样本量作为锚点，对照 Code Alpaca/ShareGPT 的等量和等各自子集比例；只在 LLaMA-7B 及三个给定采样比例内结果接近，不等 token 量或信息量。附录 F 用 GSM8K/Code Alpaca 训练后补测 MATH/MBPP，仍见低资源混合获益、高资源可能冲突；D 和 J.1 分别报 A100 80GB 估算 FLOPs/实用 GPU hours 和不同子集抽样 seed，不是完整训练随机性的置信区间。两阶段 DMT 已见于 v2，不从 v4 倒灌，也不从这一对照提炼通用最优采样率。

### [E5-Mistral v2](https://arxiv.org/html/2401.00368v2)

R482；[v1 日报](../03/README.md)保留 01-02 首发。v2 附录 B 在 MTEB test 和可见训练数据之间做不区分大小写等规则的字符串查重，分别解释低熵文本、跨集合问题和共享检索语料；附录 C 和表 15 增加 prompt 和分数据集透明度。正文仍为同一 Mistral-7B + 合成/真实监督做对比学习。字符串审计不覆盖语义改写，也不能访问 Mistral 和 GPT-4 上游训练数据，不能背书“无污染”；仅报告这次评价限缩。

### [Inflation with Diffusion v1](https://arxiv.org/html/2401.10404v1)

§3–4、表 1、图 8–9。把已有 Imagen 空间 SR 去噪器扩入视频网络，帧间注意力分开适配；冻结空间分支、联合更新与随机初始化都参与比较。Shutterstock 视频子集上的质量与数据量对照支持复用空间先验的局部优势，预训练的私有输入和算力不计作零，PSNR/SSIM 也不能单签时间一致性。

### [x-elm v1](https://arxiv.org/html/2401.10440v1)

§3–4、§5–7、表 1–3。以 XGLM-1.7B 分支，在 mC4 不同簇独立训练，推理可用语言选择一个专家也可用 TF-IDF ensemble；16 个已见语言的 10.5B/21B token 对比把 dense continue-training 作为参照。§6.4 单专家会遗忘部分语言，保留旧权重不等于任意语言组合输出不变；全 ensemble 会用更多推理参数，不能把训练匹配称作端到端成本相同。

### [Critical Data Size v1](https://arxiv.org/html/2401.10463v1)

§2–5、图 1–3：修改初始化和 weight decay 后，沿数据子集看达到同一测试准确率所需步数；模加更像尖锐转换，IMDB/Yelp 更平滑，大区间还能使记忆和泛化同步。小模型/分类任务下的迟发泛化不能定量给多语言自回归预训练设 token 下限。

### [Cross-lingual Editing v1](https://arxiv.org/html/2401.10521v1)

§4–5、表 1–2：同一事实在一个语言编辑后，跨脚本测试其传递，分开 BLOOM、mBERT、XLM-R 与编辑方法。跨脚本更弱是这六语和翻译问句的观察，层别结果也不是知识的唯一物理位置；不推广成已证实的跨语言故障率。

### [MuMo v1](https://arxiv.org/html/2401.10660v1)

§3.1–3.3、§4、表 4/7：单语 head 用较长 token 提议，转回原多语词元由基座验证，省轮次需扣掉 verifier；日本语/韩语采样对照中去验证更快但 BLEU/ROUGE 变差。§4.2 与附录 A 的 top-k 描述口径不完全一致，不合并更细数字，不把质量对照当 exact sampling 或在线吞吐。

### [Structured Code Representations v1](https://arxiv.org/html/2401.10716v1)

§3–6、图 2、表 1：序列化保留具体语法树，再以结构掩码或树/文本转换做继续预训练；在相同 base 的代码翻译、生成和摘要上与表面文本对照。三 seed 的翻译报告和低数据消融支持局部提升，但 parse、序列长度和任务训练数据一起变动；EM 不等执行正确，论文的完整代码任务也不可与给函数签名的 MBPP 横比。

### [Tool-LMM v1](https://arxiv.org/html/2401.10727v1)

§3、§5–6、表 2–4：把同一图像或音频指令可能指向多个同功能工具显式标注，测试不强制唯一字符串答案。多模态融合的分类对照限该 Hugging Face tools 集合，未证明真实工作流在参数错误、权限拒绝和副作用下可靠。

### [ActAnywhere v1](https://arxiv.org/html/2401.10822v1)

§3.2–3.4、§4.2、附录 C：用前景 mask 序列给时间条件、单场景图给外观，区分条件保持和前景/背景交互的一致性。训练是人类场景视频，评估限 DAVIS 抽取和 HiC+ 留出，论文 50 步采样不当速度胜出；新物体示例不能认证普遍 OOD 或相机运动稳定。

### [VTCD v1](https://arxiv.org/html/2401.10831v1)

§3.1–3.2、§5.1/5.4 与图 4：先聚合时空 tubelet，再用随机组合遮蔽估重要性，和单概念遮蔽、随机次序及梯度归因分开比较。在 TCOW/Kubric 的 IoU 和 VideoMAE/SSv2 的类别准确率上按移除曲线验证；表 1 的剪枝只是六个相关类别的设计点，FLOPs 非实测延迟。组遮蔽也会改变分布，并不支持普遍共享概念或模型具有人类同构因果结构。

### [Depth Anything v1](https://arxiv.org/html/2401.10891v1)

N291 与 [作者发布记录](https://github.com/LiheYoung/Depth-Anything#news)都支持 01-22；合并同日论文、代码、模型和 demo 证据，不重复计家族。§3.1–3.3 将标注深度交给教师扩展到无标图，再以强增强和预训练特征对齐分别约束深度预测与语义迁移；§4.2/4.5 和表 13 分开观察未见数据上的相对深度与辅助特征消融，表 5 更换的是 ZoeDepth encoder，而非零训练获得米制深度。保留有标签微调、教师误差与单目尺度歧义，不能从固定感知任务推得真实环境状态或控制安全；未核代码运行或后续社区后端速度。

### [Editing Language Models v1](https://arxiv.org/html/2401.10647v1)

防御性结论限定于 §5.1、§6.1–6.3 及表 3 的固定模型/评价：同类和跨题材都可能发生安全回归，因此编辑正确性、原能力和安全应在编辑前后分开验。对已选题集的判定协议和样本不是未知部署输入的保证，也不能由相关性还原攻击或证明原因；不保留攻击步骤、提示或示例。

### [Ensembler v1](https://arxiv.org/html/2401.10859v1)

§2.2–2.3 的固定威胁假设、§4.4 成本及 §5 CIFAR/CelebA-HQ 表 1–3 联读：受评观察下的输入重建质量变差不等不能推断属性，也不是可组合保密证明。分别看任务效用、可见信息和计算代价；本稿不采用攻击流程、模型反演方式或泛用隐私保证。

### [Pruning for Protection v1](https://arxiv.org/html/2401.10862v1)

§3.3 的分类含拒绝/不完整/合规性分层；§4.3–4.4 和补充表 3–5 比较固定 backbone 的稀疏候选、常规任务和长上下文，不以拒答等同正确安全判断，也不以平均 QA 持平保证能力和安全一起保持。不同初始对齐强度的现象不能推广成硬阈值；不转述攻击材料。

### [llama.cpp #5060 合并](https://github.com/ggml-org/llama.cpp/pull/5060#event-11554908240)

提案为 01-21，合并 `66d575c` 为 01-22 10:43:33Z（北京时间 18:43:33），本日只收后者。Q3_K_XS 是 Q2_K 与 Q3_K_S 之间的混合量化工作点；讨论中的 Llama-2-70B、wiki.test.raw、n_ctx=512 是作者局部 PPL，辅助重要性数据和旧 Q2_K 配置后来还有对照修正。不从 PPL 日志推出推理速度/架构兼容。PR 下游报告了 Mixtral 生成异常，并指向窗外 [#5113](https://github.com/ggml-org/llama.cpp/pull/5113)；不能把该修复当合并时已经包含。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不支持正面证据、Books 或无遗漏断言。已证 arXiv 日期和其他候选不因此移动。
- **日期外部保留：** [CivRealm v1](https://arxiv.org/html/2401.10568v1) 的 N155 arXiv 公告仍为北京时间 01-22；这不是论文首次公开的证明，也未证明是相对 ICLR 早稿的重要修订。其原有技术笔记保存在[来源记录](../_sources/daily-20240123/BOUNDARIES.md#civrealm-隔离记录)而不计正面候选或 Books。只有取得正常可访问、有公开日期的较早精确正文或等效版本档，才能核增量并定点重开。Zero Bubble 不改判，仍须可比较的 2023 公开正文。
- **来源外部保留：** OpenAI 与 Qwen 已补实际官方可见目录；Seed 已补尽现有公开游标与具名原件，未返回实体仅在取得同期可列举目录、可读的剩余实体或具名原始发布时重开，不再反复拉同一响应。其余按 §2 恢复同期官方日期索引、能夹住窗口的官方快照或具名同期原件。已限额/拒绝的访问不绕行；混元待用户明确取消暂停。窗外线索见[分流](../_sources/daily-20240123/BOUNDARIES.md)，不扩大本窗。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

复算原榜的 291 New、46 Cross、182 Replace，核定主题停止范围；核查 Seed 的实际分页与同源事件、Qwen、OpenAI 与千帆的可见历史边界。沿首批校准、补批、新增 Depth Anything 和重要修订对齐 28 项各自的精确版本、必要证据与 Books 处置。修正了扩散图例位置、SSR 同板对照范围和 A2Q+ 两个命题的区别；Medusa 比较当前报告与更早项目说明，未把多头和树验证重记为新机制。

按理由抽查综述/范围 N27、N120、N206、C297、C307，安全边界 N53、N62（不提取攻击或双用操作），早稿 N3、N155，以及 R429/R499/R501/R505/R509 具名差额。Counterfactual DPO v2 调整变量记号，不把仍不一致的说明文字当成新算法。核看 llama.cpp #5060 合并的官方时间和有条件的兼容性证据，未把后来修复回填。本次不逐篇复读宽榜，也未执行或复现论文。

已独立检查 Ch49 两份实际新增段及各自前后完整段落；A2Q+ 仍须验真实累加路径，AutoChunk 的临时峰值不改运行时 KV 合同。两处写后均通过，见[位置与邻接](../_sources/daily-20240123/BOUNDARIES.md#ch49-写后交接)。V3 校验通过。
