# Daily Research — 2023-10-11

**规范：** V3
**窗口：** 2023-10-10 ～ 2023-10-10
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:48:24+08:00

## 1. 结论

本窗收 33 个家族：32 个 arXiv v1 与 1 个 CogVLM 制品家族，两次相关补丁不另计。ReLU 的非零 FLOPs 不是端到端时间；FREE 的深层 KV 需实际补算；IdleViT 则在视觉 encoder 保留原位置、允许后一层重选，两个机制不等价。MAGVIT-v2 将名义词表与预测头分开；重构与生成不能共用一条质量曲线。八个单点差额分别进入既有 Books 章节。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实读 1,481 个可转 BJT 的时间，无 10-10；[API 更新账](https://developers.openai.com/api/docs/changelog.md)的十月段只有 10-06、10-16。 | 受阻 | 这两条可读切片不代 Research 历史目录；主页和 index 查询未取同期研究账。 |
| SRC-ANTHROPIC | [10-05 模型分解](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)和 [10-17 Collective Constitutional AI](https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input)各有官方日期，均窗外。 | 受阻 | sitemap 给具名原件，不给夹窗时序目录；仍缺该窗口的研究目录或同期实体。 |
| SRC-GOOGLE-AI | [Google Research 10 月博客](https://research.google/blog/2023/10/)实读 12 条；SANPO 是采集/标注说明，无闭环增量。[DeepMind Publications](https://deepmind.google/research/publications/page/9/)跨窗，Step-Back 是具名日期反例；MAGVIT-v2 与 arXiv 合并。 | 受阻 | 独立 Step-Back 发布时钟未绑定；Google Research 论文目录的历史切片不以博客或 DeepMind 分页代替。 |
| SRC-META-AI | [FAIR 长上下文叶](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models)在 09-27；Blog 第 7 页未取得目标时段，主出版页机器载荷无可读清单。 | 受阻 | FAIR 模型和系统窗口需有日目录、同期技术叶或存档，非零结论。 |
| SRC-QWEN | Qwen/Qwen-VL 主支五条窗内补丁仅换早期论文链接与改尾逗号。[14B-Chat](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/commits/main)和 [VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)模型库主支无窗内对象。 | 受阻 | 已读分支和模型库不代早期官方技术发布账；无需复原无贡献文档的逐条 Push 钟。 |
| SRC-DEEPSEEK | [Coder 33B](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-base/commits/main)与 [LLM 67B](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-67b-base/commits/main)原厂模型库首次建档/上传为 10-28 与 11-29；Coder 定日主支无分组。 | 受阻 | 不从两具名库的后发工件推出机构无其它早期公开；现行 API /news 直取 404。 |
| SRC-MOONSHOT | [火山引擎历史内测说明](https://docs.volcengine.com/docs/information-dynamics/moon-shot-ai-large-model-service-kimi-chat-begins-internal-testing-volcano?lang=zh)10-16 发，回述 10-09 Kimi 发布；无模型长文机制对照。[Kimi Blog](https://platform.kimi.com/blog)最早展示 2024-05-29，Cookbook 主支无分组。 | 受阻 | 缺 Moonshot 同期长上下文技术原件或可用早期目录；内测容量不作证。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅用户解除暂停后恢复；非源故障。 |
| SRC-ZAI | CogVLM 三条精确补丁中 `d246b79` 与 `7302407` 各有同日公开 PushEvent；ChatGLM2/3 主支无分组，[发布账](https://docs.z.ai/release-notes/new-released)未跨 2023。 | 受阻 | 检查过的分支不代同期 GLM 研究档；后一个 patch 的运行时行为另受依赖版本限制。 |
| SRC-BYTEDANCE-SEED | [2023 论文、博客端点](../_sources/daily-20231011/DISCOVERY.md#第二轮机构回读)默认请求空；[独立复试](../_sources/daily-20231011/CALIBRATION.md#作者修订回读与-2-抽核)用明确英文 locale 请求得到 11 个唯一论文记录、无下一页、本窗为零；同口径博客仍空。 | 受阻 | 现行回填切片不能代同期公开目录或历史博客；只凭当窗可定日具名原件或完整同期档重开。 |
| SRC-BAIDU-ERNIE | [千帆 4.0 原厂稿](https://qianfan.cloud.baidu.com/qianfandev/topic/267629)网页日 10-16、正文发布日 10-17，均窗外；现行研究目录晚于本窗、ERNIE develop 定日无分组。 | 受阻 | 尚缺本日前后模型/训练/推理方面的原厂技术账或同期原件。 |
| SRC-XIAOMI-MIMO | [发行人一季报](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记首个 MiMo 开源推理模型为 2025-04。 | 不适用 | 不扩到小米其他 AI 项目。 |
| SRC-MINIMAX | 中英 Blog 及 Agent Tech Blog 未跨 2023；[招股书模型时间线](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=12)可分 abab 5.5 与 6.0，不给 5.5 窗口日。 | 受阻 | 具名技术稿或同期可读日期账才恢复，年图不作日级证据。 |
| SRC-ARXIV | [有界题名查询及日期链](../_sources/daily-20231011/DISCOVERY.md#arxiv-入口与日期)四组 Atom 195 次命中、归并 177；另恢复 [同期 cs.AI](https://web.archive.org/web/20231010060629/https://arxiv.org/list/cs.AI/new) 的 50 New、196 Cross、123 Replace，具名主题与版差续审见[来源账](../_sources/daily-20231011/DISCOVERY.md#replace-八组确版复点)。 | 受阻 | 已关闭 cs.AI 实际主题范围，04475 可定本窗。其它类别同期题名/修订分段未完整取回，cs/recent 只见 25/858；不外推整日无遗漏。 |
| SRC-OPENREVIEW | [六个具名公开会务时钟](../_sources/daily-20231011/DISCOVERY.md#具名早稿与复核)和恢复榜中候选的同题记录定点核对。 | 已检查 | 不把接收/提交流程的时钟当正文公开，不把具名比较外推为整届会议覆盖。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ReLU Strikes Back v1](https://arxiv.org/html/2310.04564v1) | 2023-10-10 | 改变零激活生成的位置并测任务损失，区分稀疏 FLOPs 与实际执行，2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定模型手术及估算，不扩展到通用 kernel 收益 |
| [LLM Accelerator Performance v1](https://arxiv.org/html/2310.04607v1) | 2023-10-10 | 在 GPT-2 XL 训练中测梯度累积对不同设备及 batch 的收益反侧，2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同软件与设备拓扑不拼统一排名 |
| [Copy Suppression v1](https://arxiv.org/html/2310.04625v1) | 2023-10-10 | 拆分压低错误复制与后备头追补，消融后读出不等原前向，2 + 2 + 2 = 6 | 标准完成 | 仅报告：单模型干预案例，未证明同类头跨模型继承 |
| [DxPU v1](https://arxiv.org/html/2310.04648v1) | 2023-10-10 | 把远端 GPU 访问开销拆成命令 RTT、读事务额度及方向性带宽，3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 的设备远置带宽预算](../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态) |
| [Block-based Quantisation v1](https://arxiv.org/html/2310.05079v1) | 2023-10-10 | 同一低位宽比较共享指数和格式变化，显示算术密度与质量分化，2 + 2 + 2 = 6 | 标准完成 | 仅报告：限 OPT 的 PTQ 比较，不把模型算术密度当芯片吞吐 |
| [UReader v1](https://arxiv.org/html/2310.05126v1) | 2023-10-10 | 用长宽比适配的局部视图配全图，冻结低分辨率编码器时验证输入侧工作点，2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照限该文档/图表设置，未测等预算线上效果 |
| [In-Context Convergence of Transformers v1](https://arxiv.org/html/2310.05249v1) | 2023-10-10 | 将训练期间的 softmax 注意力集中速度分解到高频与低频查询的条件损失，2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限正交线性任务，非自然语言 ICL 定律 |
| [NOPE v1](https://arxiv.org/html/2310.05338v1) | 2023-10-10 | 将不存在对象的开放回答从标准 VQA 中分账；答案精确匹配与规则否定给出不同失败率，2 + 2 + 2 = 6 | 标准完成 | 仅报告：保 benchmark 反例，不从词面规则认证 grounding |
| [FREE v1](https://arxiv.org/html/2310.05424v1) | 2023-10-10 | 将早退留下的深层 KV 缺口并入下一次深层前向补算，独立于置信门控，3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 的深层状态补算](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么) |
| [LLMLingua v1](https://arxiv.org/html/2310.05736v1) | 2023-10-10 | 先分配片段预算、再以压缩上下文重评 token，明确压缩预算和任务保真分离，2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch75 已有评分取舍和总成本门槛；本次只保历史版的小样本反侧 |
| [HyperAttention v1](https://arxiv.org/html/2310.05869v1) | 2023-10-10 | 分开估计归一化分母和整个 Attention–V 乘积，区分概率谱误差和近线性时间的条件，3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 的两段近似分支](../../../../books/part-02-model/22-long-context.md#无法重训-target-时draft-只能提供稀疏候选) |
| [CogVLM 224/490 artifact update](https://github.com/zai-org/CogVLM/commit/d246b79ebb4fe92a1bbd2b8ee8ef977ff5d7ba0f.patch) | 2023-10-10 | 分辨率进入保存路径与运行配置；合并目录与评测目录不能从名称互推，2 + 2 + 1 = 5 | 深入完成 | 仅报告：历史 demo 的工件与 flags，未跑模型或验证质量 |
| [OPTIMA v1](https://arxiv.org/pdf/2310.04550v1) | 2023-10-10 | 按近期学生损失变化调度蒸馏模块，而不固定所有模块同频，2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务适配的模组排序案例，固定预算下的平台收益未闭 |
| [SKR v1](https://arxiv.org/pdf/2310.05002v1) | 2023-10-10 | 用同题有/无检索的相对结果校准是否检索，2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-RAG` [Ch76 路由标签与双错验证人口](../../../../books/part-07-agent/76-rag.md#retrieval-router-选择的是检索系统而不只是文档) |
| [MemWalker v1](https://arxiv.org/pdf/2310.05029v1) | 2023-10-10 | 把查询无关的建树与运行时逐层回读分开，节点选错可退回而不重建全树，2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 层级导航](../../../../books/part-07-agent/76-rag.md#层级导航扩大的是可读范围不是单个命中的证据权威) |
| [Scaling Studies v1](https://arxiv.org/pdf/2310.05350v1) | 2023-10-10 | 固定有效 batch 的 mT5-XXL 逐步计时中加节点反退，2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-ZERO` [Ch39 Stage 越高不一定越快](../../../../books/part-04-training-system/39-zero.md#stage-越高为什么不一定越快) |
| [SFT Data Composition v1](https://arxiv.org/pdf/2310.05492v1) | 2023-10-10 | 把任务组合量与阶段先后拆开，后段小比例回放可保护专长，2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 遗忘与回退](../../../../books/part-04-training-system/29-sft.md#catastrophic-forgetting-与能力回退) |
| [BioKaLMA v1](https://arxiv.org/pdf/2310.05634v1) | 2023-10-10 | 用受控缺图三元组将答案正确、出处可归因与显式缺证拆开，2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 答案覆盖与引用支持](../../../../books/part-07-agent/76-rag.md#答案覆盖引用支持与来源信用分别验收) |
| [IdleViT v1](https://arxiv.org/pdf/2310.05654v1) | 2023-10-10 | 视觉 token 暂停更新但保留位置和后层重选资格，另验真实计算与吞吐，3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 视觉 encoder 内的可复选旁路](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1149)，写后通过 |
| [Automatic LLM Evaluation v1](https://arxiv.org/pdf/2310.05657v1) | 2023-10-10 | 将自动生成评分准则与 judge 输出形态分离测试，两种相关指标不总同向，2 + 2 + 2 = 6 | 标准完成 | 仅报告：旧模型、两个人评数据集的提示对照，不升格解释优先规则 |
| [MAGVIT-v2 v1](https://arxiv.org/pdf/2310.05737v1) | 2023-10-10 | 正负位组码替代最近邻码本搜索，大词表下分验重构与生成，3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 的名义词表与分组预测](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L480)，写后通过 |
| [DiffuSeq-v2 v1](https://arxiv.org/pdf/2310.05793v1) | 2023-10-10 | 文本扩散在连续表示中引入软吸收态兼顾训练和采样，但 headline 速度混合精度与求解器，2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的软吸收态与采样](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验)，写后通过 |
| [Talk Like a Graph v1](https://arxiv.org/pdf/2310.04560v1) | 2023-10-10 | 在相同图任务下换文本序列化/问法仍变准确率，2 + 1 + 2 = 5 | 标准完成 | 仅报告：小图合成对照，不把提示成功当一般图规划能力 |
| [Uncertainty-Aware ICL v1](https://arxiv.org/pdf/2310.04782v1) | 2023-10-10 | 将估计不确定性作为二次修正输入，分别测回答率与条件正确，2 + 2 + 2 = 6 | 标准完成 | 仅报告：SciQ 单域校准，拒答与修正不获跨域风险保证 |
| [CriticBench v1](https://arxiv.org/pdf/2310.04815v1) | 2023-10-10 | 在自一致性前过滤不确定答案，再与同候选数投票比较，2 + 1 + 2 = 5 | 标准完成 | 仅报告：同模型复检的条件收益与额外成本，不代独立终验 |
| [Lemur v1](https://arxiv.org/pdf/2310.04870v1) | 2023-10-10 | 以语言模型提中间不变量，以规则和独立程序验证器裁定，3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 独立性与可见信息](../../../../books/part-07-agent/80-reflection.md#先分清检查独立性与可见信息)；只采用功能验证 |
| [ITRG v1](https://arxiv.org/pdf/2310.05149v1) | 2023-10-10 | 让检索出来的信息改写下一轮生成，再做段落刷新/细化的配对检查，2 + 2 + 2 = 6 | 标准完成 | 仅报告：四组小样本的固定轮次工作点，未立新的停止合同 |
| [FOLK v1](https://arxiv.org/pdf/2310.05253v1) | 2023-10-10 | 子命题分解配外部检索后再做判定，局部支持不等形式证明，2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 按 Claim 保来源](../../../../books/part-07-agent/76-rag.md#长文输出仍需逐-claim-保留来源与校验责任) |
| [Progressive Neural Compression v1](https://arxiv.org/pdf/2310.05306v1) | 2023-10-10 | 截止前按优先顺序交部分已解码特征，而不等整图，2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 的链路限时和可解码前缀](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#有序前缀的覆盖与下游可预测性)，写后通过 |
| [MuggleMath v1](https://arxiv.org/pdf/2310.05506v1) | 2023-10-10 | 问题扩增与同题多解分账，域内曲线不搬到新题域，2 + 2 + 2 = 6 | 标准完成 | 仅报告：GSM8K/MATH 的域内外对照，不升格 scaling law |
| [Planning Tokens v1](https://arxiv.org/pdf/2310.05707v1) | 2023-10-10 | 用统一占位的控制组拆开额外 token 计算空间和下一步类别，2 + 2 + 2 = 6 | 标准完成 | 仅报告：算术步骤经聚类编码的局部证据，不给执行规划权限 |
| [Program Testing Ability v1](https://arxiv.org/pdf/2310.05727v1) | 2023-10-10 | 控制作为提示的参考/自生成程序，分验测试通过与覆盖，2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线功能测试的 oracle 暴露差额，不作 exploit 或部署结论 |
| [Meta-Learning Transformers v1](https://arxiv.org/pdf/2310.05884v1) | 2023-10-10 | 以层间代理损失和表示范数区分可观测趋势与优化解释，2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限解释模型和有筛选的观测，不作 Transformer 定律 |
| [Embedding Language Model v1](https://arxiv.org/html/2310.04475v1) | 2023-10-10 | 把既有域向量映射到可消费的连续输入，并将文本、语义相似与行为排序分开检查；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch12](../../../../books/part-02-model/12-embedding.md#固定模型也可以接收经过训练的连续输入)已有连续输入适配；单域度量不认证向量的通用解释或个人偏好 |
| [POMP v2](https://arxiv.org/pdf/2304.04704v2) | 2023-10-10 | 重要修订：同一开放词表前端的负类预算与 logit 修正强度对照；不重复评分 | 深入完成 | 仅报告：[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的视觉语言对齐不由该局部参数选择替代 |
| [Code Prompting v2](https://arxiv.org/pdf/2305.18507v2) | 2023-10-10 | 重要修订：加入 few-shot 的模型自行作答对照，区分代码表达与使用解释器；不重复评分 | 深入完成 | 仅报告：[Ch78](../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移)已有提案与环境执行分责，所测普通算术不授权代码侧效果 |
| [Shifting Attention to Relevance v2](https://arxiv.org/pdf/2307.01379v2) | 2023-10-10 | 重要修订：新增句相似度读出模型的敏感性，而非新不确定性机制；不重复评分 | 深入完成 | 仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有区分排序与概率校准；限受测 QA 读出 |
| [Skeleton-of-Thought v2](https://arxiv.org/pdf/2307.15337v2) | 2023-10-10 | 重要修订：新增按题选择串行或并行的路由对照及另一人口，区分路由费与整链效益；不重复评分 | 深入完成 | 仅报告：[Ch81](../../../../books/part-07-agent/81-workflow.md#workflow-可见性也会改变-serving-优化空间)已有关键路径、并行资格和总费；不定服务阈值 |
| [PlatoLM v3](https://arxiv.org/pdf/2308.11534v3) | 2023-10-10 | 重要修订：新增同模拟器的 ShareGPT 有种子与无种子对照，两套自动榜结果分向；不重复评分 | 深入完成 | 仅报告：[Ch27](../../../../books/part-04-training-system/27-data.md)已有生成训练人口与独立验收，不由两榜推出真人代表性 |
| [MetaMath v3](https://arxiv.org/pdf/2309.12284v3) | 2023-10-10 | 重要修订：新增反向问题评测，并上修正确轨迹组的已报告分数，不重收旧反例；不重复评分 | 深入完成 | 仅报告：[Ch29](../../../../books/part-04-training-system/29-sft.md)已分轨迹监督与独立结果；未识别的改值不作训练收益 |

## 4. 证据与知识整合

### [ReLU Strikes Back v1](https://arxiv.org/html/2310.04564v1)

§§3–4/Fig. 3 分开将 FFN 非线性换成 ReLU 与在归一化后新增 ReLU；后者把稀疏性引到 QKV/UpProj 的输入，而不是改变权重的持久剪枝掩码。Table 1 的 OPT 2.7B 原版→s2：QKV 激活稀疏 0→50%、估计 FLOPs 1.8→1.1G、九任务均值 54.5→53.1。转换仍需后续训练；普通 dense kernel 不会因乘零自动少搬权重。§3 的另一组 OPT 1.3B 从头训练用 100B RefinedWeb token，不能合成 s2 的因果对照。Ch49 已区分激活稀疏、地址合同与可消费 kernel；本项只保定量建模的局部例子，不添通用收益。

### [LLM Accelerator Performance v1](https://arxiv.org/html/2310.04607v1)

只采 §V-B/Fig. 6 的 GPT-2 XL，排除科学专用负载。64 张 A100 在 micro-batch 1、TP 1 时 GAS 1→4，吞吐约为原来的 1.74×，4 张 MI250 的对照约 1.2×；SambaNova SN30 在小本地 batch 获益，大 batch 则饱和。图中单位是 samples/s，不取相邻表的 tokens/s。软件、配置和设备数量不同，GAS 还改变每次参数更新所见样本；吞吐不等同训练到同质量的时间。独立 batch sweep 不拼入这一组，Ch36/Ch41 的全局 batch 与运行时工作点边界不变。

### [Copy Suppression v1](https://arxiv.org/html/2310.04625v1)

§§3–4 对 GPT-2 Small L10H7 做只保留复制抑制路径的干预：论文的 76.9% 是相对于 mean-ablation 的预测分布回收量，不是准确率或“解释了全模型 76.9%”。IOI 则以被消融组件后的下游 logit 差变化分摊，两负向头约占该分母 39%；后备头可借不同机制起作用，§4.2 的投影不能解释所有补偿。Ch5 已分开探针可读与独立干预权；这里只保特定回路与分母反例。作者长文 10-13 明确链接 arXiv，不是窗前首稿。

### [DxPU v1](https://arxiv.org/html/2310.04648v1)

§§3.4、4.2、4.4/Tables 5–7 区分 GPU 发起 DMA 读（完成数据走 host→GPU）与反向 posted 写入。在 V100 SXM2 16 GB、200 Gbit/s 单跳原型中，基线读回 RTT 分量为 1.2 μs，桥接额外 1.9+3.7 μs；host→GPU 11.2→2.7 GB/s，反向 12.5→11.6 GB/s。短 kernel 和多卡带宽依赖另算；单卡 API 模型不能外推 LLM 延迟/SLO。出版社 DOI 10-05 是记录创建，在线出版 12-14，不作更早正文。[Ch54 异构池化段](../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态)补以事务方向、在途额度与 RTT 分开验收，Ch63 仍拥有资源放置。

### [Block-based Quantisation v1](https://arxiv.org/html/2310.05079v1)

§§3–4/Tables 3–4 将 block 共享指数的质量/存储与理论算术密度分开；OPT 1.3B 在 Table 4 的五任务均值为 FP32 69.6、W6A6 BFP 67.8、W4A4 BFP 57.2，不把被排除的三项算入该表。W6A6 列 4.9× 内存密度和 19.2× 算术密度，后者不是运行计时；同为 block 的 Minifloat/Logarithm 在不重训时 PPL 可陡升。混精搜索和量化后训练另计，不拼成零校准 W4A4 保真。Ch49 的位宽、布局、kernel 与质量分开验收已足够，本项仅留格式排序反侧。

### [UReader v1](https://arxiv.org/html/2310.05126v1)

§§3.1–3.2 将长宽比适配的局部 crop 与低分辨率全图分别送入冻结视觉编码器，再携带 crop 位置进同一语言端。Table 2 两行的局部裁剪上限为 20；加入全图的 r10 比 r8 在 DocVQA 64.1→65.4、ChartQA 却 60.7→59.3；只调局部上限的 r7→r8 是另一对照。Table 4 的外置 OCR 流水线在 DocVQA 仍领先，不能由不调用外置 OCR 推训练无文本或全面替代。86M 是可训练数，不是总参数/运行开销；多 crop 增加编码与 token。Ch23 已要求分开物理图像尺寸和实际编码网格，此处只报告具体匹配反例。

### [In-Context Convergence of Transformers v1](https://arxiv.org/html/2310.05249v1)

§2 让一组正交特征按指定概率出现在 prompt，目标是零均值、单位协方差任务分布下的一维响应读出；分析单层、单头 softmax 及人口损失的 GD。Thm. 3.1–3.2 与 §4 的阶段分析在足够长的 prompt 和特定精度/概率条件下分别给均衡误差与条件误差的收敛，稀有查询的注意力集中晚于高频查询；训练外的线性任务可以变的是任务权重，输入特征分布仍相同。这不是 Adam 实测或一般语义长尾保证。Ch8 已把请求条件与训练时学得的算法分开，本项不改自然语言 ICL 解释。

### [NOPE v1](https://arxiv.org/html/2310.05338v1)

§§3–5 将不存在对象的开放回答与常规 VQA 分层；Table 3 还将精确答案和规则识别的否定词分报。例如 GIT-LARGE 在 NOPE 新测试子集精确准确率 4.00%，在汇总 NegP 人口是 9.51%，同一汇总的否定词规则准确率却为 17.92%。不能交换人口、口径或取补集称实测生产幻觉率。否定词也可能碰巧命中而非读图，生成提问、人工筛查和数据采样会改变分母。Ch66 已要求区分输出分布与视觉依赖；只留测量反侧。

### [FREE v1](https://arxiv.org/html/2310.05424v1)

§§5.2–5.3 的两出口不是把浅层 KV 复制到深层；下次确需计算到深层时，将当前位置连同已积压的浅出位置，以因果顺序在剩余层补算实际历史状态。浅深一致性样本只在两者实际同算时产生，不证明始终浅出的样本已自动校准。Table 5 固定浅深结构，SAMSum 阈值 0.5 由 state copying 43.92 ROUGE-L 到 SPD 48.65；Table 3 自适应 SQuAD 91.90→91.82、相对对应的完整 T5-large 为 2.16×。App. C 为 500 条、batch=1、greedy/beam=1/PyTorch compiled；GPU 原印 “RTX 3039”，不猜修型；精度、服务并发和 SLO 未披露。不是逐 token 与全深等价，不能倒改已提交 token。[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)区分深层从未执行与已有页未取回，Ch49 仍持有退出判断。

### [LLMLingua v1](https://arxiv.org/html/2310.05736v1)

§§4.1–4.2 将示例级预算与逐段重算分开，不用初始独立 token 分数替代删除后条件分布。Table 2 的 GSM8K 在 20× 压缩级别 2366→117 token、EM 78.85→77.33，同档 BBH 实得约 7×、70.07→56.85，不并称普遍近无损。§5/Table 6 的 V100-32G 历史评测列 8.6s 与 5× 压缩下 2.3s（压缩器 0.3s）；表中 3.3× 与两舍入墙钟直接相除不一致，保留秒数且不合入 Table 2 的质量或推生产倍率，精度/并发/SLO 未披露。Ch75 已有因果信息量的局限和压缩器+目标模型总预算；本文所测是早期迭代法，不写成 LLMLingua-2 的一次双向分类。

### [HyperAttention v1](https://arxiv.org/html/2310.05869v1)

§3 Algorithms 2–3/Thm. 1 对分母先精算大项再估计余下行和；第二次以 V 各行的平方 L2 范数为采样权重，近似整个加权 V 乘积。给定大项掩码，概率谱误差界依赖行归一化矩阵最大列的平方 L2 范数、掩码外未归一化行和的最大/最小比和误差参数；掩码非零数与获取成本另进入总运行时间，不是谱误差条件。谱误差不等 Value 完全相同，也不保每个任务得分。§4/Fig. 3 对 ChatGLM2-6B-32K 测累计 Attention 计算，单张 A100 40 GB、FlashAttention 2、固定 32,768 token；Table 1 替换末尾 0/14/28 层的 LongBench single-QA 为 80.63/71.32/27.07，不能推端到端时延；131k 单层为另一对照。[Ch22](../../../../books/part-02-model/22-long-context.md#无法重训-target-时draft-只能提供稀疏候选)分开两段采样近似与硬掩码，保留精确 Attention 回退。

### [CogVLM 224/490 artifact update](https://github.com/zai-org/CogVLM/commit/d246b79ebb4fe92a1bbd2b8ee8ef977ff5d7ba0f.patch)

[原公开 PushEvent](https://data.gharchive.org/2023-10-10-4.json.gz)在 04:09:50Z 将 `refs/heads/main` 指向补丁 head。两个保存点由同名改为带图像尺寸后缀，490 分支另有 BF16/ZeRO-2 配置和 LoRA flags，224 与 490 的评测入口分别指向 `merged_model_224`、`merged_lora_490`，不互换；224 的 max length 同时改变，不据此归因效果。“约 95%”只是 README 预期，未绑定实测表、数据分母或资源对照。Ch30 的 adapter merge 与工件身份、Ch59 的版本职责不改。未运行训练、合并或推理。

同家族 [7302407 后续补丁](https://github.com/zai-org/CogVLM/commit/73024077fba89cd3f5a8a2c0c6b00ef402cafcb7.patch)由另一个 [11Z 公开 PushEvent](https://data.gharchive.org/2023-10-10-11.json.gz)在 11:10:25Z 绑定；CLI 和 Web 两处都去掉传给工件加载器的本地模式参数。此版依赖只有最低 SAT 版本约束，不能替当时某个安装的默认路径或下载成功背书；仍仅报告。

### [OPTIMA v1](https://arxiv.org/pdf/2310.04550v1)

§3/Eq. 6、Fig. 3、§4.5/Table 1：训练若干步选中的模块后，计算全模型蒸馏损失相对原值的下降并截断，用近期反馈调整 Thompson 抽样；损失综合 logits 的 KL、隐藏表示和注意力，并非选中模块的独立任务 loss。共享学生参数使奖励非平稳。CoCa-Large→Tiny12、五 seed 中位数，相对 layerwise 的 NLVR2 加 0.9、COCO CIDEr 加 4.4；训练须先估计反馈，跨论文 baseline 也用了不同教师与数据，推理倍率的分母是教师而非调度本身。Ch29 已用层位/表示目标解释蒸馏自由度，不采用普遍教师选择或更低训练成本。

### [SKR v1](https://arxiv.org/pdf/2310.05002v1)

§3.1 Eq. 4 对同题两种路径做标签：本模型、不取证与给定 DPR/Wikipedia 检索，双错不参加；近邻分类预测这组条件下检索是否有边际价值，不是模型事实自知。以 Table 1 的实际单元格为准：text-davinci-003 的五任务 Avg. 是 kNN 68.15、全检索 Manual-CoT-IR 66.36、无检索 Manual-CoT 65.48，不倒推 §4.4 的相对百分数；检索模板效应、直接询问、ICL 与分类支路也并不稳。未测自适应总墙钟、跨检索器迁移或双错题拒答。[Ch76 Router](../../../../books/part-07-agent/76-rag.md#retrieval-router-选择的是检索系统而不只是文档)绑定标签产生条件与真实验证人口，不把“不检索”批准为足够证据。

### [MemWalker v1](https://arxiv.org/pdf/2310.05029v1)

§3、§4.2、Table 3/4 与 Fig. 3/4：摘要树先构，读者在内部选子节点或回退，在叶上消费原段并回答或回退，带路径工作记忆。Stable Beluga 2 (70B、4096 窗) 的 QuALITY 回退发生率 15.0%，其中 70.0% 最终答对；较弱 LLaMA 2 Chat 70B 的理由提示在 QuALITY 由不生成理由的 59.9 降到 52.0。读过的相对 token 数不是墙钟或预构树成本。Ch76 的标题/摘要仅提案、按预算展开回原文和记录实际消费已有同一边界；Ch77 的跨会话状态无须接管单文档导航。

### [Scaling Studies v1](https://arxiv.org/pdf/2310.05350v1)

p.2–3/Table 1 的 mT5-XXL 13B，用固定有效 batch、线性学习率和步数测最快观测到的 s/step。2/4/8 节点分别是 ZeRO-2 20.38/12.00/31.42，ZeRO-3 25.78/23.25/38.86；不是完成同目标损失的实测总时。网络和 dataloader 均是作者给出的可能原因，未做 interconnect 干预，具体测时精度、重复区间和完整负载未披露。Ch39 已明确高 stage 补容量而不保速度、要看通信/拓扑和实测；Ch41 保 runtime 接入而不新增推断。

### [SFT Data Composition v1](https://arxiv.org/pdf/2310.05492v1)

§2–3/Fig. 1–4/Table 1、§4.3：DMT 先练数学/代码专长，再在通用指令阶段重放小部分专长数据。表中 13B 对混合顺序训练，GSM8K 从 40.48 到 46.47（`k=1/256`）；33B 的数学从 44.24 到 56.36，但 33B 单训数学为 57.9，不能说所有维度超过专门路线。比较也改动了阶段分配与样本 exposure，比例不作通用默认。Ch29 已区分旧/新能力验收与静态或动态回放配比，不将两阶段结果当机制归因或无需旧域数据。

### [BioKaLMA v1](https://arxiv.org/pdf/2310.05634v1)

§2.1、§4.2–4.4、§5.2 Table 5/Fig. 4：生成句子带知识图来源，图不完备可显式标未找到支持。去掉三项所需知识时，表里的正确性 95.5→93.9，而引用召回 57.1→20.4，缺证标识的召回仅约 15%；这是文章构造的传记和图来源人口，不是开放网页引文评价，也无证据说明回忆自参数即可给正确引用。Ch76 已分 claim 覆盖、原件支持、来源信用和 Unknown；Ch66 通用测量原则不另写这个基准。

### [IdleViT v1](https://arxiv.org/pdf/2310.05654v1)

§3/Fig. 3、§4.1/Tables 1–4：视觉编码器的本层 idle 位置走原值旁路，再按原位置合并，下层仍能重选；不是一直删除。训练为 token cut loss 仍算全 MHSA，推理才对选中位置做 MHSA/FFN。ImageNet-1K、DeiT-S、30 epoch 微调，单 V100、batch 128 下基础 `k=0.7` 为 3361.3 对 2476.8 img/s、79.6 对 79.8 Top-1；它是阶段保留率的基数，不是每层都留 70%。`k=0.3` 的 77.3 保留为反侧。精度/并发与在线延迟未披露；Table 2 的 DynamicViT 更快而较低分，不作全部支配。[Ch23 实稿](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1149)与相邻语言主干算子跳过分责。

### [Automatic LLM Evaluation v1](https://arxiv.org/pdf/2310.05657v1)

§2.2–2.3、§3.1–3.4/Tables 1–2：固定描述和 rubric，分别消融自动 CoT 与数字限定/自由文本/给分前后解释。Topical-Chat grounding 上，无 auto-CoT 的仅分数与先分析后评分 Pearson r 为 0.358→0.725、Kendall τ 为 0.582→0.693；同一数据的其他属性和 SummEval relevance 不支持每种放宽都改善，自动准则也并非总增益。评价人群为这两个 dataset 的人分，主实验是 gpt3.5-turbo-0613；对新版 judge、解释真实性或代替人工均无保障。Ch66 的 agreement 需绑协议、人口、指标已有，不另定提示规则。

### [MAGVIT-v2 v1](https://arxiv.org/pdf/2310.05737v1)

§3.1 Eqs. 3–5/Fig. 1：正负位组合直接映射整数码，不用在可学习向量表逐候选作最近邻；熵正则、码的使用率和可预测性仍要验。Fig. 1 的 VQ 扩词表可让重构 FID 改善而生成 FID 退步；Table 5b 的 ImageNet 128²，MAGVIT 2.65→加 LFQ 2.48→扩表 1.34，是重构 FID。§3.2/§4.2 的两个 2⁹ 类输出头把生成消费者的预测空间和 2¹⁸ 名义词表分开，不证明码位独立或码流变短。不能把其它生成配方差额归给一个机制，也不能判语言模型普遍胜 diffusion。[Ch23 实稿](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L480)补该接口，Ch24 不接管视觉码语义。

### [DiffuSeq-v2 v1](https://arxiv.org/pdf/2310.05793v1)

§3/Fig. 1 在连续高斯嵌入路径加可学习软吸收态，训练和反向去噪输入用同类位置替换，不是完整离散逆核。QQP Table 2 的本模型 BLEU：保留 clamp 24.11、去 clamp 23.98、仍按软态训练但采样去掉同类扰动 20.50；不是对求解器无条件鲁棒。§4.3 两张 A100 80G，FP16 组 28 小时降到 11；§4.4 的约 800 倍是两步版本对原 DiffuSeq 的 MBR=1，混合 FP16/步数/求解器，非单组件因果，不换 MBR=10 或线上时延分母。[Ch24 实稿](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验)只采用软态条件，不采用混合速度倍率。

### [Talk Like a Graph v1](https://arxiv.org/pdf/2310.04560v1)

§2–4/Table 2 把图序列化与问题措辞分开；保图编码不变，PaLM 2 XXS 的 zero-shot 边存在从图术语 42.8 到社交场景 60.8，但同一表的数边反从 5.6 到 4.4；PaLM 62B 的 CoT 边存在也有反向。更自然的表述既改变提示，也可让模型调用不同先验，不意味着小图上的连通推理能泛化到真实规划。只报告受控编码反例。

### [Uncertainty-Aware ICL v1](https://arxiv.org/pdf/2310.04782v1)

§2.3、§3.1/Table 1：训练用五个采样答案中的正例确定修正或拒答标签，测试先答一次，再把答案与 token 概率聚合量放进第二次修正，不是免费或独立 oracle。SciQ 1,000 验证题，LLaMA Log-sum 的回答内正确 77.2%、回答率 88.1%、全题正确乘积 68.0%，直接 SFT 为 66.9%、100%、66.9%。结论不能只比 77.2 与 66.9，且用 ChatGPT 提取/查验，§3.1 的 AUROC 叙述对分数方向自相矛盾，不采用该方向为校准证据。

### [CriticBench v1](https://arxiv.org/pdf/2310.04815v1)

§3–5/Fig. 2/Table 1：错误候选审查较难，把额外 self-check 用于低一致性题后再投票；GSM8K、SC@64 对 SC2@64，ChatGPT 83.5→84.0、PaLM-2 91.3→92.7、GPT-4 95.8→96.2。在相同生成样本数上仍多了复检调用，阈值随模型，并非等端到端成本或同模型评价已独立。只报告数学功能评估及其失败边界，不采用安全敏感测试或把审查理由当真值。

### [Lemur v1](https://arxiv.org/pdf/2310.04870v1)

§3 Theorem 3.1、§4–5/Table 1a：模型只提出程序局部不变量，结论依赖目标性质/程序与符合演算的独立验证；单步超时是 UNKNOWN，不是失败程序的证书。Code2Inv 的 133 个 C 程序中，同 10 分钟上限的 ESBMC 单用解 68、配 Lemur 解 107；成功样本中均时 0.34 与 24.9 秒是不同成功人口。v1 的表/长尾与后版不同，不用后版 47 样本或 90 提案替换，亦不用于漏洞发现或攻击。Ch80 已将模型提案、形式翻译与独立 checker 的证明权限定在已编码命题，Ch79 保计划义务不重写。

### [ITRG v1](https://arxiv.org/pdf/2310.05149v1)

§2–4 Tables 1–4：一次 retrieve/read 与只生成段落均为对照；在按 500 题抽出的开放 QA 上，5-shot NQ EM 是 retrieve-then-read 29.8、五轮 refresh 38.0，TriviaQA 5-shot refine 80.6 则高于 refresh 79.4。生成段落的答案召回不算外部证据，更多轮次有生成和检索总费，未给相同成本的外部支持和停止回归。Ch76 将生成文本与检索事实分开，保在报告内的历史策略对照。

### [FOLK v1](https://arxiv.org/pdf/2310.05253v1)

§3/Fig. 1 先把 claim 拆成谓词再取问答证据，最后生成判词，不是对文本本身做可信逻辑证明。Tables 2–3 同一 text-davinci-003 下 HoVER 4-hop Macro-F1 60.35（限定 Wikipedia）、开放搜索 54.66；2-hop 66.26 反不及 ProgramFC 71.00。限定来源改动开放性与匹配人口；未从标签正确推出每条证据/解释支持。Ch76 已明确 claim 对应原件、未证不能提交，保此报告不新增推理真值定义。

### [Progressive Neural Compression v1](https://arxiv.org/pdf/2310.05306v1)

§V–VII/Figs. 3、6–10：随机裁通道尾部训练后，有序特征可各自熵编码。下一幅图的首项在发送端编码就绪时，发送端停止旧图并发停止信号；接收端只消费已经完整可解码的前缀、缺失补零后重建和分类。2,000 张 ImageNet 验证图、EfficientNet-B0、300/500/700 ms 到达周期、嵌入端单线程对照；宽裕时 progressive JPEG 接近，不把提前停当生产 SLO 或最优通道排序。字节和实际截止要从链路测，编码、传输、解码和分类分账。[Ch23 有序前缀](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#有序前缀的覆盖与下游可预测性)区分截尾训练和接收端真实状态。

### [MuggleMath v1](https://arxiv.org/pdf/2310.05506v1)

§3–4/Tables 4–5：新题分布的 query 扩增与同题 response 多样性分别控制。GSM8K 的大幅域内增量不能转述为 MATH 提升：加更多 AugGSM8K 到已经用 MATH 训练的支路并不单调，且某些混合/迁移支路仍能改善 LLaMA2，不能把标题的否定推广为所有数据扩增无用。Fig. 5 的表示图仅给分布差异线索，不作域外失效的唯一原因。只保任务族、teacher 数据制造和模型的局部结果。

### [Planning Tokens v1](https://arxiv.org/pdf/2310.05707v1)

§2–3 Tables 1–2：把推理步骤聚类后在下一步前预测离散类型；相同步骤间统一 token 的 General 对照用于区分额外序列计算空间。Llama2-13B 平均 31.0 无 token、32.8 General、34.3 SQ-VAE、手工 Arithmetic 27.4；这个结果不能从增加约 0.001% 可训练参数推出推理近零成本，额外输出长度/生成开销也要计入。它学的是算术步骤接口，不认证计划对真实外部环境可执行或完成。

### [Program Testing Ability v1](https://arxiv.org/pdf/2310.05727v1)

Fig. 1/§4/Tables 2–5 分开给模型自生成实现、空实现、参考程序或文档。HumanEval+ 中按参考程序验生成断言的 pass 和覆盖对象不同；Table 5 选同一模型能产出有对有错实现的题，但每模型可用题数不同。Table 3 的 GPT-3.5-turbo 在参考程序条件为 71.03%，同一模型自生成实现列是 72.45%，前者不是全表最大，也不代表测试可独立证明实现等价；实现与测试还会同错。仅用功能正确性与可信 oracle 边界，未执行代码或采用攻击用法。

### [Meta-Learning Transformers v1](https://arxiv.org/pdf/2310.05884v1)

§4 Conjecture 4.1/Prop. 1、§5.2–5.3 Table 1：线性化变换的范数结论要满足带输入的 Gram 二次型条件，不是原 softmax 模型逐层不缩的证明。Wikitext-103 的 GPT-2，成对非降 99.3%，整条 92.4%；LLaMA-13B 的 1BW 则为 99.0% 与 73.4%。算代理内损失的另一项实验只保留最终 loss 不高于 1、位置不早于第五的样本，绝不能从筛后走势推出全部 token 暗中优化同一目标，不改 Transformer 层的长期机制。

### [Embedding Language Model v1](https://arxiv.org/html/2310.04475v1)

Cross #76 的原榜恢复后可归北京 10-10。§2.2/Fig. 2 将领域向量用两层 MLP 接入 PaLM 2-XS，第一阶段只训 adapter，下一阶段继续适配模型；不是任意同维向量即插即用。§3.2、Table 1 区分同域重编码余弦、评分排序与人评：电影相似性任务前二者为 0.86/0.83，人工任务质量仅 0.38；数值各有口径，不能相减视为误差率。插值虚拟对象没有真实结果，给更高代理值也不批准偏好或事实。保所测领域的成对输入和真实下游行为边界，不替普通文本证据或部署验收。

### [POMP v2](https://arxiv.org/pdf/2304.04704v2)

Replacement #289，[v1](https://arxiv.org/pdf/2304.04704v1)已有类别采样、局部校正及去除对照；v2 §4.4/Table 9 用同一 CLIP ViT-B/16、ImageNet-21K 训练，在 10 个分类数据集比较负类数 K 与 margin。K=319 时 margin 1→1.5 的跨数据集均值 66.2→66.5%，K=1000 时却为 67.0→66.4%。只证两参数相互依赖，无统一最佳值、无新模型执行速度；额外样本、校正参数选择和持出任务要各算。

### [Code Prompting v2](https://arxiv.org/pdf/2305.18507v2)

Replacement #307，[v1](https://arxiv.org/pdf/2305.18507v1)已有 zero-shot 自行作答与 Python 求解，以及带解释器的 few-shot。v2 App. D/Table 26 新增五套 few-shot 算术的模型自行答复对照，GSM8K 77.62%、MultiArith 96.83%；同版 Table 2 带代码与自查为 80.59%、97.33%。提示条件不同，不能只归因给解释器开关，也不能从答案准确率推程序功能正确或生产执行资格。未运行论文代码。

### [Shifting Attention to Relevance v2](https://arxiv.org/pdf/2307.01379v2)

Replacement #318，[v1](https://arxiv.org/pdf/2307.01379v1)已有相关性重权、RoBERTa 及温度对照。v2 §5.4/Table 3 以 OPT-13B 生成、端点相关判定不变时，基线 SE 的 AUROC 0.725，句相似计算换为 RoBERTa、MiniLM、MPNet 或目标模型分别为 0.753、0.741、0.740、0.733。新增是替代读出对照，不是 RoBERTa 首测。只保错误排序区分度，不称概率校准、基座答对更多或可省生成与评分的完整费用。

### [Skeleton-of-Thought v2](https://arxiv.org/pdf/2307.15337v2)

Replacement #323，[v1](https://arxiv.org/pdf/2307.15337v1)已有骨架生成、展开和真实 batch。v2 §§3–4、Tables 3–4、App. G.2 加按题在并行展开与串行回答间分流的证据及 WizardLM 人口。Vicuna-80 的提示路由与训练路由平均耗时 0.65/0.04s，范围 0.39–1.37/0.008–1.55s；WizardLM 上较费的提示路由仍常有更高端到端倍率。分别计路由、等待、展开与汇总；既不签同质量的通用收益，也不把平均路由时间替服务长尾或关键路径。

### [PlatoLM v3](https://arxiv.org/pdf/2308.11534v3)

Replacement #330，[v2](https://arxiv.org/pdf/2308.11534v2)已有 free、WizardLM 和 Dolly 引导，不重收引入种子的机制。v3 §5.1/Table 3 新列 trainable Socratic 用 ShareGPT 种子及 static ChatGPT 用同源种子的行。相对同表 trainable free，ShareGPT seed 的 MT-Bench 5.3325→5.6494，Vicuna-Bench 8.4288→8.0963；标注的波动是重复 GPT-4 评价，不是独立重训练的方差。对照限制在不同对话生产支路，不推模拟用户代表真人或低成本增益。

### [MetaMath v3](https://arxiv.org/pdf/2309.12284v3)

Replacement #341，[v2 §4.4/Table 4](https://arxiv.org/pdf/2309.12284v2#page=8)已报 LLaMA-2-7B 的 GSM8K 41.6/43.6/47.3（原 SFT/错误/正确答案轨迹）；v3 §§4.6–4.7 新增 1,270 道题的反向改写测试，Table 4 的正确组上修为 52.2，另外两格不变。v3 删数量列，只明示错误组抽 7,473 与原数据等量，未说明正确组的改值原因、是否同次运行或等 token。保留勘误，不当新训练改进，也不由旧错误组结果批准普遍使用错误监督。

## 5. 缺口与下一步

- **待执行：** 独立复核各新增证据、代表排除和每个 Books 处置；如果独核发现同类错误，只扩查受影响材料，不回滚原 12 项。本轮具名 18 项、早稿 05644 和一次同义查漏均已处理到各自边界，不将剩余 177 条宽列表升级为任务队列。
- **修订交接：** [OAI 具名版差](../_sources/daily-20231011/DISCOVERY.md#replace-定点交接)有 QA-LoRA 勘误、LLM-Adapters / AttrScore 新对照等实质线索，未有该版本当窗的公告链，不加候选；同节单列已取得父子稿但仍可继续比的对象，不当外部终态。交接后作者转 11-08。
- **外部原榜限制：** 恢复 Wayback 的 `cs.AI/new` 正文或有同期日期标题的同类别公告，或能校验的同期邮件/快照，再回填受影响主题的 New/Cross/Replace；Common Crawl 备用网址未取正文。04475 的名义时钟和登记上界跨日，隔离待确版公告，不按序号/邻居定日。仅解决有原件的条目/组，不以 DOI Updated 或 DataCite 分页认作实质修订或整日覆盖。
- **机构与具名恢复：** §2 只承认可读子集。取得已记录的各源同期官方历史档或精确技术叶后只重开受影响来源；Step-Back 要求同窗的确版原件及公开钟，不能由出版目录午夜补推。CogVLM 后续 push 已确认；要扩大到实际加载行为，须同时取得当时环境 lock/镜像及对应 SAT 代码或运行回执。
- **续跑点：** FREE/Ch45 与本轮纠正后的 HyperAttention/Ch22 已取得单项写后回执。下一项检查恢复的 cs.AI Replace #318 SAR v2 是否已入表，核归属与有限差额后决定处置；其余已签单项可复用，未核候选、来源缺口和其余写后回执仍待处理。

## 6. 复核

首批准入及其余复核请求仍在；整日未通过。对照已有独核回执继续处理 ReLU、LLMLingua、CogVLM 的未结日期或证据点，以及第二批 UReader/ICL/NOPE 与 GEAR 早稿排除；DxPU 的 DOI 创建与真实出版务必分开。已有单项回执不覆盖尚未补齐的来源。

`daily20_system` 单项复核通过（仅 FREE v1）：独立按 [arXiv v1 提交记录](https://arxiv.org/abs/2310.05424v1)与 [同一 arXiv DOI 的公开登记](https://api.datacite.org/dois/10.48550/arXiv.2310.05424)复算公告日期界，两端均在北京 10-10，候选日期不动。复核 §§5.1–5.3、Figure 4、Tables 3/5 和 Appendix C，以及 Ch45 的实际正文与 Ch49 的退出决策分工；确认合批补算不等于复制、撤销已提交文本或逐 token 与全深等价。本次未改 Books，不签整日报。

`daily21_models` 单项写后复核通过（仅 HyperAttention v1）：用[提交](https://arxiv.org/abs/2310.05869v1)和官方排程求下界、[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2310.05869)定上界，公告区间全部在北京 10-10，不移动日期、不改分。按确版 §3 Algorithms 2–3、Lemma 2、Theorem 1 修正本日报及 Ch22：分母尾部估计不等于输出只估尾部；给定掩码的概率谱误差条件，不能用来替代掩码稀疏与获取所限制的总运行时间。复核改后的实验分母、两侧章节语义和精确 Attention 回退；未运行代码或复现实验，不签整日报。

补请独立核本轮十项：优先核 MAGVIT-v2 的重构/生成分母、IdleViT 暂停/重选与训练稠密性、SKR 双错样本排除、DiffuSeq-v2 采样反侧及实测速率口径，并校准 Step-Back 与 04573 代表排除；仅标实际读到的组，不能据此签整日。

续组再核十一项，重点是 Lemur 的 v1/后版样本差和防御用途界、PNC 的截止合同、04782 的条件准确与回答覆盖、05884 的筛选及假说边界，以及 05644 的 8 月正式稿排除、04475 的跨日保留。已有与将来的窄回执不替其它未查条目。

作者运行 V3 校验与 42 项窗口测试通过；两份当日新文件逐份做 Git whitespace 检查无错误。机器检查不代语义复核。
