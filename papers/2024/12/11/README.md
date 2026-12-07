# Daily Research — 2024-12-11

**规范：** V3
**窗口：** 2024-12-10 ～ 2024-12-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:51:47+08:00

## 1. 结论

对本窗已确认的 33 个独立材料家族完成证据审阅，其中 28 项标准、5 项深入（含两项重要修订，不重复评分）。可从同日工作拆开看三种取舍：

- **把峰值容量让给批量，会改变可见历史。** Batch-Max 在相邻 prefill 块间先淘汰再写，不是保持等价的精确 chunking；只有在长输入、显存受限并达到质量要求时，较大的 batch 才有价值。例证已进入 Ch43。
- **减少可见文字，会把工作移进连续状态。** Coconut 不经词表而直接回灌隐藏态，但保留串行依赖，也没有统一支配显式 CoT 或同类压缩方法；机制与代价已进入 Ch18。
- **评估相似不等于对象相同。** ACT-Bench 分开测画面与动作执行；MaskBit v2 分开测新域重建和生成图像近邻。两者都不能用局部通过证明真实世界行为或排除记忆。

固定目录覆盖、暂停限制、日期判定与代表性排除见[来源原始记录](../_sources/daily-20241211/DISCOVERY.md)。本日独立语义复核已完成；书稿实际写入的两项已由日报作者做写后核验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research/RSS](https://openai.com/news/rss.xml) 的 12/09–13 相邻条目；[Day 4](https://openai.com/12-days/#day-4)、[产品日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 和官方视频时戳；Canvas Day 4 直播属北京 12/11；本窗无独立技术首公开命中 | 已检查 | 书面日志只有本地日期标签；不据此提前归档 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 的 `site:` 限日主题查询，定点核 12 月邻接公开内容；目标切片未见当窗事件；12/19 的 Agent 文章不纳入 | 已检查 | 当前目录与窄检不等完整历史网站快照 |
| SRC-GOOGLE-AI | [DeepMind 目录](https://deepmind.google/blog/page/8/) 与 [Google Research 2024](https://research.google/blog/2024/) 的 12/09–12 年内条目；同期大会公告/榜单；Google Research 12/10 AMIE 专科医疗应用排除；保留 arXiv 多模态与交互环境候选 | 已检查 | 不由参会议程推新论文首次公开 |
| SRC-META-AI | [FAIR 目录](https://ai.meta.com/global_search/?page=11) 12/09–12；对照 Llama Guard 3 Vision 首稿及 arXiv 同家族；Flow Matching Guide/代码教程非当日新机制；Llama Guard 3 Vision 原始发布早于本窗；Coconut 与 arXiv 合并 | 已检查 | 不把机构索引发布日期作首次正文日期 |
| SRC-QWEN | [Qwen 归档页](https://qwenlm.github.io/page/5/) 与 [RSS](https://qwenlm.github.io/blog/index.xml)，从 QVQ 12/25 到 QwQ 11/28；无当窗技术发布 | 已检查 | 无 |
| SRC-DEEPSEEK | [12/10 官方发布](https://api-docs.deepseek.com/news/news1210/)、[中文日志](https://api-docs.deepseek.com/zh-cn/updates/) 9/05 V2.5→12/10 V2.5-1210→12/26 V3；模型 alias 新检查点与厂商评分、产品能力变化，未披露可归因训练/执行机制 | 已检查 | 不使用未披露评价条件或推测版本架构 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 及同页官方 changelog 的 12/02→01/13 日期断点，结合 [MoonshotAI](https://github.com/MoonshotAI) 模型/长上下文主题窄检；未发现当窗相关机制发布 | 已检查 | 博客历史公开材料按现存入口；不主张所有渠道无遗漏 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源及不可分材料；未访问或替代搜索；授权暂停 | 受阻 | 恢复授权后仅重开本窗该来源 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research) 限日；[GLM-4 Activity](https://github.com/zai-org/GLM-4/activity) 与 [Ascend patch](https://github.com/zai-org/GLM-4/commit/52cd14ce8ce0e87e021b90d62fa18272bd5689f2.patch) 均已核；Ascend 源码北京 12/09，Does RLHF Scale? 10/04 已公开早稿 | 受阻 | 当前 Research 目录和在库原件没有恢复 2024-12-10 的完整官方历史目录；具名材料日期判断保留，不作源级零命中 |
| SRC-BYTEDANCE-SEED | [研究栏目](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 的 2024 年 US/英文 year-filter，Blogs skip 0/20；Papers skip 0/20；定点复查 MaskBit 公告；保留 arXiv MaskBit v2 的附录增量，不用 Seed 页日期迁移事件 | 已检查 | 目录日期不是 arXiv 版本日；TMLR 刊行没有据本窗得证 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE GitHub Releases](https://github.com/PaddlePaddle/ERNIE/releases)；[千帆功能日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年12月) 12/12→12/10 两行→12/09；DPO 模型兼容与 API/SDK 字段更新属本窗；无新增训练机制，不入池 | 已检查 | 不能由 per-device 字段反推 global batch、训练拓扑或效率 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [小米 2025 半年报第 11 页](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11) 核首个开源推理模型公开于 2025-04，清单定义的公开源晚于 2024 年 | 不适用 | 无 |
| SRC-MINIMAX | [MiniMax News/Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog) 与官仓库限 2024-12-09/10/11 模型主题，核到较早 Video-01 | 受阻 | 现存目录与仓库没有恢复本日官方历史技术目录；不能据无相关结果关闭来源覆盖 |
| SRC-ARXIV | [官方 CS/new 同期页](https://web.archive.org/web/20241210035622id_/https://arxiv.org/list/cs/new)，北京时间 12/10，同一次公开公告；主题查 New/Cross/Replacement，读完分页边界；33 个 arXiv 唯一家族（29 项 New、2 项首次 Cross 公告与 2 项实质修订）；较早同机制/安全/纠错另查记录 | 已检查 | 1322 为宽页条目数，不是当窗相关新论文数；只报告主题切片 |
| SRC-OPENREVIEW | 12 月 NeurIPS 正式议程与卷入口作为实际会议触发；定点核 S²FT、Does RLHF Scale?、MaskBit 的公开早稿/版本；两条较早首公开证据；会议/刊行标签不构成本窗新增正文 | 已检查 | 用户暂停的指定稿件完全隔离，未走替代入口；卷页未给出本窗首次上线证据 |

## 3. 候选与判断

公开日期来自同期公告的北京时间归属，不采用单篇记录的 UTC 提交日；家族、榜序号和版本依据见[来源原始记录](../_sources/daily-20241211/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [StackEval / StackUnseen](https://arxiv.org/html/2412.05288v1) | 2024-12-10 | 把代码评委的自偏好与有/无参考答案的评价协议分开检验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄样本的阴性/边缘结果，不认证自动代码评委 |
| [ACT-Bench](https://arxiv.org/html/2412.05337v1) | 2024-12-10 | 把驾驶世界模型的动作执行与画面逼真度分开评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前证据限于前视相机与给定自车轨迹 |
| [Hypervolume Maximization（HaM）](https://arxiv.org/html/2412.05469v1) | 2024-12-10 | 偏好权重还未知时，优化一组策略的目标覆盖而非预先固定单一权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限奖励模型上的多策略选择 |
| [Polar Probe](https://arxiv.org/html/2412.05571v1) | 2024-12-10 | 区分依存结构距离和关系类型/方向的可读坐标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：监督探针是一种读出，不是生成机制 |
| [Mixture of Hidden Dimensions（MoHD）](https://arxiv.org/html/2412.05644v1) | 2024-12-10 | 按 token 激活共享与专用的 hidden 子维度，不把整个 FFN 当成专家；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期结构与有限激活预算对照 |
| [Batch-Max](https://arxiv.org/html/2412.05693v1) | 2024-12-10 | 从 prefill 块间淘汰旧 KV，降低构建峰值并把容量换成批量；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#chunked-prefill) |
| [BudgetFusion](https://arxiv.org/html/2412.05780v1) | 2024-12-10 | 由提示估计接近长程参考的感知质量曲线，在生成前分配去噪预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测生成器与感知代理的条件策略 |
| [TexTok](https://arxiv.org/html/2412.05796v1) | 2024-12-10 | caption 在图像 tokenizer 两端作为共享侧信息，降低 visual latent 承载的语义压力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压缩收益依赖训练/解码均可得到语义侧信息 |
| [SILMM](https://arxiv.org/html/2412.05818v1) | 2024-12-10 | 针对没有离散生成似然的视觉特征，用核代理建立局部偏好对比；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成偏好代理与自评分闭环的实验 |
| [XKV](https://arxiv.org/html/2412.05896v1) | 2024-12-10 | 按输入或任务切片的 attention 分布分配各层 KV 容量，替代固定层间比例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理最优和 mini-prefill 代价仍依服务环境 |
| [Accelerating Video Diffusion via Distribution Matching](https://arxiv.org/html/2412.05899v1) | 2024-12-10 | 把视频级分布约束与帧级图像 score 教师拆开进少步蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 AnimateDiff 少步生成的双约束与局限 |
| [BiDM](https://arxiv.org/html/2412.05926v1) | 2024-12-10 | 给 W1A1 扩散加入去噪时步相关的激活和跨步特征修复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测量化方案，不认领端到端速度 |
| [Language hooks](https://arxiv.org/html/2412.05967v1) | 2024-12-10 | 将生成中的工具触发、专用程序及文本回填放到可替换的外部控制层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测数学和 QA 的触发接口，不是权限设计 |
| [Nested Diffusion](https://arxiv.org/html/2412.05984v1) | 2024-12-10 | 先生成抽象语义 latent，把它作为下一层扩散的条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限层级/视觉教师与采样开销的取舍 |
| [Track4Gen](https://arxiv.org/html/2412.06016v1) | 2024-12-10 | 用点对应监督生成特征，再反馈给视频扩散主干；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视频的身份一致性，不是长期世界状态证明 |
| [FlexDiT](https://arxiv.org/html/2412.06028v1) | 2024-12-10 | 沿网络深度及去噪时步联合改变空间 token 密度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 DiT 的适配，不是动态稀疏免费迁移 |
| [Mixture-of-PageRanks（MixPR）](https://arxiv.org/html/2412.06078v1) | 2024-12-10 | 按查询局部性混合个性化 PageRank，稀疏 CPU 图检索替部分长上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索子系统与任务类别的有限结果 |
| [Mamba and SSM Circuit Limits](https://arxiv.org/html/2412.06148v1) | 2024-12-10 | 给特定精度及深度假设下的 selective SSM/Mamba 推导阈值电路上界；2 + 1 + 3 = 6 | 标准完成 | 仅报告：模型前向的有条件上界，不等普遍能力等价 |
| [Query-Efficient Planning](https://arxiv.org/html/2412.06162v1) | 2024-12-10 | 在同一世界模型查询记账下对比整段提案再反馈与逐节点启发式搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可验证规划环境中的查询–token 取舍 |
| [SparseAccelerate](https://arxiv.org/html/2412.06198v1) | 2024-12-10 | 量化动态稀疏 pattern 搜索在何处才可能摊销；2 + 1 + 2 = 5 | 深入完成 | 仅报告：用实际工作点核对摘要的延迟主张 |
| [iLLaVA](https://arxiv.org/html/2412.06263v1) | 2024-12-10 | 在 VLM 的视觉编码和 LLM 两段都合并 token，不仅减少后段输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分段合并的位置、速度与细节反退 |
| [BatchTopK SAE](https://arxiv.org/html/2412.06410v1) | 2024-12-10 | 训练按 batch 配总激活数、推理用独立阈值，分离跨样本竞争与在线读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两模型的 SAE 重建与下游扰动对照 |
| [Active Information Gathering](https://arxiv.org/html/2412.06438v1) | 2024-12-10 | 区分读历史得结论与主动选择能消除假设的新观察；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控环境的诊断，未建立通用探索策略 |
| [Sloth](https://arxiv.org/html/2412.06540v1) | 2024-12-10 | 用跨 benchmark 的低维技能结构预测不同模型家族的规模效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观察型榜单拟合，不证明训练规模因果 |
| [Bridging Softmax and Linear Attention](https://arxiv.org/html/2412.06590v1) | 2024-12-10 | 把特定线性归一式的 query 非单射性与视觉局部建模弱点分开检查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证明前提和视觉消融不能泛化到所有注意力 |
| [The Narrow Gate](https://arxiv.org/html/2412.06646v1) | 2024-12-10 | 用定点断边检验视觉信息经单一边界位置还是分布式视觉 token 传给文本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型族/路由观测，不证明输出模态是唯一成因 |
| [Coconut](https://arxiv.org/html/2412.06769v1) | 2024-12-10 | 在连续区间直接回灌上一位置顶层 hidden，以逐阶去掉显式 CoT 训练；2 + 3 + 2 = 7 | 深入完成 | 整合：`MODEL-DECODER-ONLY` [Ch18](../../../../books/part-02-model/18-decoder-only.md#连续状态的更新修订与回灌) |
| [Visual Contrastive Decoding Analysis](https://arxiv.org/html/2412.06775v1) | 2024-12-10 | 对比不同改图方式修正/破坏的输出，区分净指标改善与个例回退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：输入干预条件和模型差异，不作通用校准 |
| [CARP](https://arxiv.org/html/2412.06782v1) | 2024-12-10 | 先量化整段动作的多尺度，再对尺度自回归，而非每一时刻逐点生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测机器人任务，不证明一般控制或安全边界 |
| [Ranking of LLMs with Nonparametric Prompts](https://arxiv.org/pdf/2412.05506v1) | 2024-12-10 | 以 prompt 条件得分和联合置信带区分总榜名次与可证稳定优势；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限比较图、表示和统计假设 |
| [Training-Free Bayesianization（TFB）](https://arxiv.org/html/2412.05723v1) | 2024-12-10 | 将固定 LoRA 转成带不确定性的适配器，改用锚样本容忍度筛局部权重方差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小任务校准与多次预测成本 |
| [Improved Sample Complexity Bounds for Diffusion Model Training](https://arxiv.org/html/2311.13745v3) | 2024-12-10 | 对罕见例外事件中的残差二阶矩补上条件尾部控制；重要修订，不重复评分（定理证明纠错） | 深入完成 | 仅报告：不重复采用旧结论，只限定应引的证明版本 |
| [MaskBit](https://arxiv.org/html/2409.16211v2) | 2024-12-10 | 将 COCO 零样本重建与图像近邻的两种距离分开验证；重要修订，不重复评分（新增实质实验） | 深入完成 | 仅报告：位码机制并非此次新增，附录只收窄实验边界 |

## 4. 证据与知识整合

### [StackEval / StackUnseen](https://arxiv.org/html/2412.05288v1)

§3.1–3.2、§4、§5.3／表 4、§6.2。Stack Overflow 构造固定与较新的样本切片，另用配对的自答与他答测评委。带参考答案的协议未拒绝自偏好为零的原假设；无参考答案的六模型中仅两个边缘显著，且比较同时改变提示方式，不能归因参考答案已消灭偏差。没有等价区间/检验功效保证，固定单 seed、one-shot、非可执行真值的代码评语，也不等自动执行安全评估。归口 `PLATFORM-EVALUATION-SYSTEM`。

### [ACT-Bench](https://arxiv.org/html/2412.05337v1)

§3.1–3.4、§5、表 3–4。nuScenes 验证切片最终为 2,286 个视频上下文–候选轨迹配对；ACT-Estimator 从生成帧估动作类别和轨迹，分别验 IEC 与 ADE/FDE，再比较 Vista（按生成轮输入）和 Terra（可逐帧输入）。Terra 多数类别的轨迹误差较小，但训练数据和条件接口均不同，不能把差值全归给逐帧控制。图 9 有自车减速指令错误影响另一交通参与者的反例；前视代理评价不证明多车因果动力学、闭环仿真可靠性或真实道路安全。归口 `MULTIMODAL-WORLD-MODELS`。

### [Hypervolume Maximization（HaM）](https://arxiv.org/html/2412.05469v1)

§3.3–3.6、§4.1–4.3／图 3–5。基于各目标的偏好样本调整同一 Transformer 主干上的多个词表头，最大化各策略在目标空间内支配的体积；目标权重不须在训练前冻结成唯一偏好，但如何选头仍是下游决定。OPT-350M/6.7B 的离线与小模型追加在线实验并非同一工作点，harmless/helpful 一组并不全面支配 RiC；各分量来自奖励模型而非用户独立评价。精确 inclusion–exclusion 随策略数指数增长，随机近似只提案、未执行。归口 `TRAIN-DPO`，不外推开放多目标 RL。

### [Polar Probe](https://arxiv.org/html/2412.05571v1)

§2.2–2.7、§3。对词对使用差向量；范数读树距离、绝对余弦匹配类别原型，符号读关系朝向，再以同一低维线性投影联合拟合。自然与受控语料的层级对照说明中层表示中这种结构可读；受控制的句法关系探针不证明模型有显式语法树、依靠该方向生成或跨语言不变。归口 `WORLDVIEW-REPRESENTATION`。

### [Mixture of Hidden Dimensions（MoHD）](https://arxiv.org/html/2412.05644v1)

§4.1–4.5、§5.1–5.2。将权重沿 hidden 维分块，token gate 多选而非路由整个 FFN；共享部分常开，激活放大和组融合缓解信号丢失，另需平衡负载。作者的 RedPajama 50B token、A100-80GB×8 对照区分固定 activated parameters 与固定总参数；在扩大总容量时的质量收益不是同模型规模省时，更不等于改造任意已训练 checkpoint 或在任意 kernel/并发下兑现节省。公式 (7) 的印式 Top-k 参数与上下文的定义有出入，不据此宣称逐字可执行。归口 `MODEL-TRANSFORMER-LAYER`。

### [Batch-Max](https://arxiv.org/html/2412.05693v1)

§3.1 算法 1、§3.2、§4.1–4.2／表 1–2。首块最多填到每样本、每 head 的上限；接下来的块之前用已经出现的 query 的平均注意力裁去历史位置，随后 prefill 与 decode 读削减后的历史。这不是精确 chunking。作者用 960 个相同任务样本测，吞吐固定 512 个生成 token、忽略 EOS，最长输入 3,584。Llama-2-13B-chat、4×V100-32GB 的 CNN/DM 中，BM 的 batch 32／KV 上限 1,024 为 73.8 tok/s、ROUGE-2 .146；完整 KV 的 batch 4 为 30.3 tok/s、.145；ED 的 batch 4 为 42.0 tok/s、0，不能充当等质量对照。GSM8K 还有更高 batch 下准确率由 .340 降至 .327 的配置。精度 `Not Disclosed`，这里的 batch 不是线上请求并发/SLO；没有宣称同 batch、同输出长度分布或生产加速。旧章是时序切块不改可见历史；新增块间淘汰的语义、容量与便宜退路，已写入并独立核对相邻精确 chunk 与层轴后选。

### [BudgetFusion](https://arxiv.org/html/2412.05780v1)

§3.1–3.3、§4.2。文本特征和步数经预测器估像素、感知、语义代理，对比同级总计算的均匀分配、长迭代参考和几种加速方案。预测的是指定生成器、采样设置下相对于高步数样本的增益，不是任务真实性或任意人群感知保证；需要付合成曲线、预测和迁移重校准成本。归口 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [TexTok](https://arxiv.org/html/2412.05796v1)

§3.2 图 2、§4.1–4.2、表 1。ViT tokenizer 和 detokenizer 都读冻结 T5 的文本向量，图像 latent 仍需保留图像细节；ImageNet 类条件生成时从该类预生成 caption 取语义条件，不能用测试图真 caption 来描述生成路径。无文本对照和多个 token budget 支持有文本时的重建—生成取舍；离线 VLM caption、两端条件一致性、DiT 与 detokenizer 都有成本，不把极端 token budget 的模型倍率当同配置端到端加速。归口 `MULTIMODAL-REPRESENTATION`。

### [SILMM](https://arxiv.org/html/2412.05818v1)

§3.1–3.2、§4.1–4.3／图 3–4。模型对自身出图问答评分，构造优劣 pair；离散 SEED-LLaMA 直接做 DPO，连续 DreamLLM 以特征矩阵相对参考策略的核相似度改写优化。组合图文任务实验证明该闭环在选定评价上有收益；生成、采样和自评分成本未消失，特征距离不是经过校准的图像输出概率，也不能用自评分替独立偏好。归口 `TRAIN-DPO`。

### [XKV](https://arxiv.org/html/2412.05896v1)

§III–V／图 6、10、表 I–II。先做 mini-prefill 取各层 attention 向量，再求各层保留数量；紧延迟场景可用同类请求抽样均值冻结配置，不能当逐请求无开销最优。Llama-3-8B-Instruct 的 14 个 LongBench 子集与 FullKV、PyramidKV 等对照支持局部内存—效果比较；各任务指标不同，压缩对少数切片并非无损。优化只针对所设代理和预算，mini-prefill 计算、注意力物化/近似、校准漂移与缓存写入都要计费，不采用摘要吞吐倍数为通用线上收益。归口 `INFER-KV-CACHE`。

### [Accelerating Video Diffusion via Distribution Matching](https://arxiv.org/html/2412.05899v1)

§4.1–4.2、§5.1–5.2、§6。真实视频的对抗式视频分布项约束整段，预训练图像扩散 score 在子帧上承担画质/文字一致性；受测 AnimateDiff/Realistic Vision 教师、OpenVid-1M 训练、WebVid 验证抽样，与 AnimateLCM 等少步对照。4 步结果支持实测设置下的质量—步数取舍，见视频级、帧级指标各自变化；100 个验证提示和 2D 正则不认证长时物理一致性，蒸馏教师、判别器和样本成本也仍在。归口 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [BiDM](https://arxiv.org/html/2412.05926v1)

§3.2–3.3、§4.1／§4.3 表 4。可学习激活二值化、少量浮点缩放与跨步连接借历史改激活方向，再做局部 patch 蒸馏；LSUN-Bedrooms 256² LDM-4 的 W1A1 与原浮点及通用二值方法的 FID 不同。表 4 的存储与 OP 节省不是硬件及 kernel 实测秒数，不能绑定为线上加速；跨步状态、浮点残余和 QAT 重训仍非免费。归口 `INFER-TENSORRT-LLM` 的量化设计约束。

### [Language hooks](https://arxiv.org/html/2412.05967v1)

§2–2.1、§3.1–3.4、§7。hook 按已生成文本条件触发，执行程序或工具后改上下文再继续生成；对比无工具 CoT、ReAct 与 PAL/DSP，分别验数学、multi-hop 和组合 QA。它下放触发逻辑而非凭空增加模型原生工具能力。误触发与漏触发仍须回归；外部程序的权限、幂等或重试必须由 runner 保障，原评价不证明有副作用流程的安全性。归口 `AGENT-TOOL-CALLING`。

### [Nested Diffusion](https://arxiv.org/html/2412.05984v1)

§3.2–3.4、§4.2–4.3 表 2–4。使用冻结视觉编码特征降维并加噪形成层级先验，每层单独去噪再把产物交给更细一层。ImageNet 的 L=5 对比 L=1 改善 FID，但 CFG 条件是否保留抽象层噪声会改变结果，无 CFG 拿掉噪声反而更好；不能把这种收益写成更深恒胜或更少计算。归口 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Track4Gen](https://arxiv.org/html/2412.06016v1)

§3.3 图 2、§4.2、§4.4／表 1。SVD 特征经 refiner 进入点跟踪监督，也投回生成网络；同一视频训练数据微调的 SVD 和无 refiner 版本提供关键对照。VBench 与 64 人比较支持局部外观漂移改善，但 FVD 非所有指标第一；点跟踪标签、噪声和外观代理不能升级成碰撞动力学或对长期遮挡的保证。归口 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [FlexDiT](https://arxiv.org/html/2412.06028v1)

§3.2–3.4、§4.1–4.2／表 1–2。低层借平均池化形成上下文，中层合成稀疏/稠密 token，末层恢复密集局部特征；去噪后段保更多 token，需要重引位置与基座微调。ImageNet 及视频的 FLOP 与推理结果支持一定工作点；自建视频 FVD 参考集仅可与同表重跑对照比较。不能将 FLOP 减少等同部署端到端延迟或所有高频细节保留。归口 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Mixture-of-PageRanks（MixPR）](https://arxiv.org/html/2412.06078v1)

§4、§5／图 3–6。TF-IDF 稀疏表示生成结构/语义邻接，个性化项按任务改变 query 与图结构权重；在 RULER、BABILong、Hash-Hop 和多跳子任务对照 sparse/dense RAG 及长文直接输入。Threadripper PRO 5955WX＋RTX4090 对照测检索端 chunk/embed/retrieve，不等整个生成路径净费用；变量追踪有可被非图检索走捷径的例子，路径效果受文本分块和关键词重合影响。归口 `AGENT-RAG`。

### [Mamba and SSM Circuit Limits](https://arxiv.org/html/2412.06148v1)

§3.1–3.2、§4.2–4.5／定理 4.4–4.5、§5。在多项式规模的长度/数值表示及固定层深下，论文将选择、离散化和状态计算分解成 DLOGTIME-uniform TC⁰ 子电路，组合仍在 TC⁰；无法解所列 NC¹-complete 问题是 TC⁰≠NC¹ 假设下的结论，不证明 Transformer 与 Mamba 可解集合相同、任意精度/无界自回归亦受同界，或硬件串并行/SLO 由该上界决定。归口 `MODEL-LONG-CONTEXT`。

### [Query-Efficient Planning](https://arxiv.org/html/2412.06162v1)

§2、§3.1–3.2、§4.1–4.2／表 1、图 5。ToI 用 LLM 为手工树搜索挑节点或动作；Boomerang 提整段动作，环境返回失败信息后修订。Blocksworld、Logistics/Grippers 和 Robotouille 的成功曲线支持整段生成在所测查询预算下占优，但 LLM 调用和 token 支出另计，不能用查询数替最短可行路径、真实工具代价或执行安全。归口 `AGENT-PLANNING`。

### [SparseAccelerate](https://arxiv.org/html/2412.06198v1)

§2.4–2.6、§3.1。组合 vertical-slash 与 block-sparse；作者双 A5000-24GB 上，8K 和 16K 的 TTFT 仍慢于默认实现，到约 32K 才大致追平。这里为核摘要中的 16K 延迟主张定点加深，不能把可运行性提升当同质量的 ITL/TTFT 优势；模型构型、精度与在线负载也不得向未披露场景外推。归口 `INFER-PREFILL`，不将近似路径覆盖精确路径。

### [iLLaVA](https://arxiv.org/html/2412.06263v1)

§3.2、§4.1–4.2／图 4、§5／表 10。用 attention 选稳定保留者，并把被合并内容按权重聚入它们。LLaVA-OneVision 7B 示例 729 → 361（视觉中间层）→ 253（语言中间层）；不同模型上的可达吞吐不是同一硬件/SLO 合并值。DocVQA、InfoVQA、ChartQA 一致下降说明细粒度读图是重要回退条件。归口 `MULTIMODAL-REPRESENTATION`。

### [BatchTopK SAE](https://arxiv.org/html/2412.06410v1)

§3–4／图 1–3。把固定每样本 k 改成整批 k×batch size，训练容许难样本多用 latent；推理以校准阈值的 JumpReLU 避免同批伙伴改变某条输入。GPT-2 Small 第 8 层、Gemma 2 2B 第 12 层上重建优于逐样本 TopK；Gemma 的相对 JumpReLU 下游 CE 优势只出现在报告的 k=16。校准分布变化或更好重建不等特征因果可解释。归口 `WORLDVIEW-REPRESENTATION`。

### [Active Information Gathering](https://arxiv.org/html/2412.06438v1)

§3、§4.1–4.4／图 3。文本及 3D 环境分别设单个隐藏奖励特征和特征合取，以最大信息增益上界及有/无完美记忆随机策略为对照。Gemini 1.5 Pro/Flash 单特征相对接近上界，合取显著退步；剥离策略翻译与上下文记忆说明单一分数不能定位故障，视觉识别还引入额外混杂。只支持这组环境和模型的评价区分。归口 `AGENT-PLANNING`。

### [Sloth](https://arxiv.org/html/2412.06540v1)

§3.1–3.4、§4.1–4.4／图 1–2。家族只设不同截距/效率，由共享的 size/tokens 斜率形成潜变量，并用 benchmark 载荷映射准确率；在只给测试家族最小一/两个已知模型的设置比较误差。截距吸收了数据质量、后训练和其他未观测因素，latent 需额外可识别性约束，skill 解释和外推不是因果或给新家族的通用倍数。归口 `WORLDVIEW-SCALING-LAW`。

### [Bridging Softmax and Linear Attention](https://arxiv.org/html/2412.06590v1)

§4.1–4.2／命题 1–2、§5.3、§5.5。特定核映射下共线 query 导致同一归一权重；softmax 注入性需要 key 的秩/差分条件，且证明的是权重而非与 V 相乘后的输出。DeiT-T 局部 mask 比同数量随机 mask 大幅降分提供视觉局部性证据，但新结构同时引入局部改动与核变换，不能由单一消融或分辨率建立所有线性 attention 上的因果解释。归口 `MODEL-SELF-ATTENTION`。

### [The Narrow Gate](https://arxiv.org/html/2412.06646v1)

§3.1–3.3、§4.2–4.3／图 4–5。以 attention knockout、neighborhood overlap 和激活替换对比 Chameleon-7B/34B 与 Pixtral-12B；Chameleon 的 [EOI]→文本干预显著伤及图像分类读出，Pixtral 更依赖多个视觉位置。与只看注意力图相比更能约束路由命题，但不同 tokenizer、训练目标和模型同时变化，外推到其他 VLM/提示或删除全部图像位置仍无依据。归口 `MULTIMODAL-REPRESENTATION`。

### [Coconut](https://arxiv.org/html/2412.06769v1)

§3、§4 表 1、§5.2–5.4、附录 B。连续位置直接消费前一位置顶层 hidden，不经词表选择；课程逐阶段替换最前文字步骤，损失函数屏蔽问题/latent，不要求重构被删 CoT。训练有 n 个 latent 时需 n+1 个顺序前向，KV 只能复用中间状态；论文主要部署实验用固定步数恢复文本。GPT-2/GSM8K 为 34.1%，高于 iCoT 的 30.0% 但低于显式 CoT 的 42.9%；ProsQA 97.0 对 CoT 77.5，仍低于 iCoT 98.2，无 thought 也有 95.5。附录 B 是 A100、batch 1，未把 iCoT 放进同墙钟表，且 comparator 不具相同训练配方。强制退出后的词表概率不认证真正执行 BFS。Ch18 原有 GLR 位移、词表混合和必要性反证，已补最基本的直接回灌、监督和串行代价，独立核对未覆盖这些其他路径。

### [Visual Contrastive Decoding Analysis](https://arxiv.org/html/2412.06775v1)

§3.2、§4.2–4.5／图 4–6 和 §5。对同提示及原图的输出对照噪声、无图、降采样及图像编辑；POPE/MME 等总体分数能因改对多于改错而上扬，仍有不重合的纠错集合与原来答对但改错的样本。融合增加模型前向，不能把概率距离或熵当单例正确性证明。归口 `PLATFORM-EVALUATION-SYSTEM`。

### [CARP](https://arxiv.org/html/2412.06782v1)

§3.1–3.3、§4.1–4.3。VQ 动作编码把动作块分多尺度，条件 Transformer 先预测粗轨迹再细化，解码成动作交给执行。Robomimic/Kitchen、multi-task 及受限 UR5e 任务对照 diffusion policy 支持部分成功率/生成时延取舍；尺度数、动作块长度和推理频率不同，作者速度不是端到端控制周期，更不认证真实环境泛化。归口 `MULTIMODAL-EMBODIED-VLA`。

### [Ranking of LLMs with Nonparametric Prompts](https://arxiv.org/pdf/2412.05506v1)

§3.1–3.3、§4.3–4.5、§5。令 Bradley–Terry–Luce 分数随 prompt 变化，以连续条件域的覆盖离散和 Gaussian multiplier bootstrap 构造联合置信带／配对及 Top-K 检验。仿真和 MMLU 子切片只展示用途：比较图随机抽样、GPT-4 判对、表示降维；样本独立、光滑性、比较图密度与覆盖数是近似条件。不能从单评委/选定分布推出全提示稳定排序或具体领域正确性。归口 `PLATFORM-EVALUATION-SYSTEM`。

### [Training-Free Bayesianization（TFB）](https://arxiv.org/html/2412.05723v1)

§3–4、§5.1–5.3／表 1–2。固定已微调的 LoRA 中心，选定低秩高斯族内与锚集性能阈值相容的方差，并汇总多个权重样本的预测；理论与变分推断的等价只在论文明示的近似和先验条件下成立。Llama-2-7B-hf 与 LoRA、BLoB 等在数个选择题任务对照 ACC/NLL/ECE；原文实验锚数据是原训练集而不是完全 data-free，较强分布偏移仍退化。免重训不消除锚集评估、方差搜索与多次推理；不保证动态请求/SLO 或任意 LoRA 校准。归口 `TRAIN-LORA`。

### [Improved Sample Complexity Bounds for Diffusion Model Training](https://arxiv.org/html/2311.13745v3)

当日原榜 Replacement #819；仅比较同家族 [v2](https://arxiv.org/html/2311.13745v2) 与 v3 的直接依赖。v3 勘误致谢定位附录 A.1 与新增 F.7：将高概率残差界和坏事件条件期望分开，后者要由尾界控制，不能因异常概率小便认定异常残差积分小。标题、核心定理条件与阶数未改；Girsanov 定理随编号移至 F.8，并不表示它被新证。保留新证明引用，不据此将原训练样本数结论改成真实高维数据、任意近似网络或系统成本结果。归口 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [MaskBit](https://arxiv.org/html/2409.16211v2)

当日 Replacement #1059，[v1](https://arxiv.org/html/2409.16211v1) 已有 bit-token 与 ImageNet 主实验。v2 附录 E–G、表 5、图 7–10：相同仅 ImageNet 训练的 tokenizer，用 COCO 短边缩至 256 后中心裁切，Taming-VQGAN／VQGAN+／embedding-free 的重建 rFID 分别为 16.3／8.7／8.3。这是新域**重建**，不是生成 FID；bit-flip 可视例只是局部邻域。对生成样本在 ImageNet 训练集分别按 LPIPS 和位码 Hamming 找 top-10，近邻不同支持度量偏好不等价，少量展示不能排除训练记忆。TMLR 刊行身份/日期不从 replacement 评论推出。归口 `MULTIMODAL-REPRESENTATION`，本次无重复 Books 写入。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 腾讯混元整源与不可分材料、用户暂停的指定 OpenReview 材料：授权暂停，未查原件或替代通道。只有明确恢复授权才定点重开。
- 智谱与 MiniMax：分别缺 [智谱 Research](https://www.zhipuai.cn/zh/research) 及 [MiniMax 中英文技术发布目录](https://www.minimax.io/blog) 的 2024-12-10 逐日历史条目。现存目录、主题窄检与具名提交只支持已列事实。可用同日官方目录快照或带原始日期的具名官方发布正文；分别只重开 SRC-ZAI／SRC-MINIMAX 的本日切片，不复跑已判断材料。
- NeurIPS 2024 公开卷在本窗的首次发布/正文变更时点不由会议日期或卷编号决定；如有同期官方发布原件，仅定点核受影响论文。MaskBit 仅采用此窗可验证的 arXiv v2，TMLR 独立刊行若补到，仍按自己的证据和归属处理。

**窗外归属线索（不阻塞本窗）：**

- [Canvas Day 4 官方视频](https://www.youtube.com/watch?v=qZ0ImE41pVs) 与 [OpenAI 入口](https://openai.com/12-days/#day-4) 归北京 12/11；只在对应日报核实际产品增量。10 月 3 日原版机制不移入本窗。
- [智谱 GLM-4 910B 改动](https://github.com/zai-org/GLM-4/commit/52cd14ce8ce0e87e021b90d62fa18272bd5689f2.patch) 首次 main 推送属北京 12/09；README 12/10 是公告标签。复核应锁定对应提交和支持范围。
- [S²FT 早稿](https://api2.openreview.net/notes/search?term=Efficient%20Scalable%20and%20Generalizable%20LLM%20Fine-tuning%20by%20Structured%20Sparsity&content=title&limit=6) 在北京 11/06 已公开同核心方法，已在 [11/07 日报](../../11/07/README.md) 定点处理；12/10 arXiv 登载不作为再一次首次公开。
- [Does RLHF Scale? 早稿](https://api2.openreview.net/notes/search?term=Does%20RLHF%20Scale&content=title&limit=8) 北京 10/04 已公开同作者同核心问题；该日定点恢复时以早稿证据为准，不重列为 12/10 新研究。
- [FlexAttention 的 paged 支持早期实现](https://github.com/pytorch/pytorch/blob/68134a320e81e72cc588be53dc80d638afcc6ab2/torch/nn/attention/experimental/_paged_attention.py) 已在 10 月的代码里包含逻辑/物理 block 及谓词双向转换；12 月论文微基准不构成该接口首次公开。
- [千帆 12/12](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年12月) 的闲时 RLHF 容许被抢占，是另一日的资源约束变更，不与 12/10 的 API/SDK 合并。

## 6. 复核

复核者：主协调（非日报作者）；`day20241211` 独立复核 Ch43 和 Ch18 实际写入及相邻论证。

结论：通过

核对 33 家族证据与处置，New、Cross 的公开事件及两条 Replacement 按当时公告分开；核 DS proof 的坏事件条件积分和 MaskBit v2 的域迁移重建/近邻不等价。Batch-Max 不等价于精确 chunking，Coconut 串行回灌不证明 BFS。抽核 Ascend、Canvas、S²FT、FlexAttention 与机构限域；已公开的接口、会议条目和后续实验不重复入选。SparseAccelerate 摘要与 16K 工作点的差异作设计反证定点加深，其余 5～6 分不默认复查全文或全版本。未重审宽榜上其它明确排除论文，历史目录保留 §5 所列限制。

机器校验：V3 格式/一致性、相对引用、Markdown 空白检查通过。
