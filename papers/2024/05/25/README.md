# Daily Research — 2024-05-25

**规范：** V3
**窗口：** 2024-05-24 ～ 2024-05-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:20:53+08:00

## 1. 结论

- 语言偏好训练中，SimPO 用各输出的平均逐 token log-probability 设 margin，较高持出 pair 排序准确率和独立质量可背离；该差额进入 Ch34。KV 位宽分配中，ZipCache 让历史权重除以实际参与分数的机会，并在 probe 计算与分块 attention 间拆开代价；该条件进入 Ch45。
- 证据按版本和公开渠道分别归档。DeepSeek-V2-Lite 技报撤除 Chat 含 RL 的表述；CogVLM2 公开中英 INT4 工件；Vertex 正式启用两款已有 Gemini 版本。Qianfan 两个真实 wheel 约束本地客户端，不据它们认证在线服务。Meta Cookbook 可选 judge 的输出分母有明确实现边界。
- 1,671 个 cs 唯一 ID 为原榜发现量，另查 stat.ML 仅多 11 个唯一 ID，再按研究贡献筛选。当前表 97 个唯一家族，其中 43 深入、53 标准、1 关闭，21 重要修订不重复评分。2 处 Books 已写后核对，1 处确认已有覆盖，其余仅报告。已通过独立整日验收，未恢复的历史来源保留在本窗终态缺口。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[当日 News 原回放](https://web.archive.org/web/20240524045325id_/https://openai.com/news/)、[API 日志](https://developers.openai.com/api/docs/changelog)、[Python 发行时点](https://pypi.org/pypi/openai/json)。 | 已检查 | 原页可见研究列表至 05-21，1.30.3 两条首发时钟均属相邻窗。本行所列可见入口未选；不证明未归档内容为零。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[近档 News](https://web.archive.org/web/20240527170036id_/https://www.anthropic.com/news)、[Golden Gate 原件](https://web.archive.org/web/20240523205313id_/https://www.anthropic.com/news/golden-gate-claude)及 [API 日志](https://platform.claude.com/docs/en/release-notes/overview)。 | 已检查 | 本窗确见 Golden Gate 被保存的短期交付，05-21 技术机制已有，缺新增受控证据；05-23 财务任命排除。近档日期角色各留原字段。 |
| SRC-GOOGLE-AI | [DeepMind Blog 时段](https://deepmind.google/blog/page/9/)、[Research 05 月](https://research.google/blog/2024/05)、[Research Publications 2024 切片](https://research.google/pubs/?category=2024)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)与 [Gemini API](https://ai.google.dev/gemini-api/docs/changelog)。 | 已检查 | 保 Gemini 1.5 Vertex GA。05-24 AGREE 同 2023/04 既有原文，Google I/O 汇编不构成新机制。年级目录与 DeepMind 月级目录不单独用来认证精确日。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[05-24 Meta AI 原博客](https://web.archive.org/web/20240524062635id_/https://ai.meta.com/blog/)、[Engineering May](https://engineering.fb.com/2024/05/)和定点 [公开 Cookbook 分支](https://github.com/meta-llama/llama-cookbook/commit/9092139aca0c6b5a42f769da0cf9ae2c0c96552b)。 | 已检查 | 目录回放停到 05-22/20 可见条目；主分支按窗查询，另用确切已知 branch 的公有事件回放补本窗评价代码。 |
| SRC-QWEN | [官方目录 p7](https://qwenlm.github.io/page/7/)、[相邻 p8](https://qwenlm.github.io/page/8/)与 [Qwen1.5](https://github.com/QwenLM/Qwen1.5)、[Qwen-VL](https://github.com/QwenLM/Qwen-VL)指定分支。 | 已检查 | 首方迟/早项 06-06、05-11 夹住目标日；两端 main/master 同窗口零 commit。只限实际日期目录与公开仓。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 历史](https://api-docs.deepseek.com/updates/)、[DeepSeek-V2 原仓](https://github.com/deepseek-ai/DeepSeek-V2) 和 [具名公开事件小时](https://data.gharchive.org/2024-05-24-15.json.gz)。 | 已检查 | 1 次本窗 exact 报告纠错；Coder/MoE 定点分支无本窗条目。API 的独立条目按 05-17 与 06-14 间停止，不把副本更新作服务变化。 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog)、[Kimi Blog](https://platform.kimi.com/blog)及 [MoonshotAI](https://github.com/MoonshotAI) Cookbook/历史站指定分支。 | 已检查 | 平台实际记录 04-30→05-29；两公开仓在精确查询窗口无记录。阴性限现可读日期段。 |
| SRC-TENCENT-HUNYUAN | 既有明确停止适用全源；本日未访问任何入口。 | 受阻 | 未取得恢复授权。只在用户明确恢复后定点处理本日范围。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布日志](https://docs.z.ai/release-notes/new-released)、[CogVLM2](https://github.com/zai-org/CogVLM2) 与 GLM3/4、CogVideo 精确分支；[CogVLM2 当窗公有事件](https://data.gharchive.org/2024-05-24-10.json.gz)。 | 受阻 | CogVLM2 工件及 GLM3 #1235 普通许可已获；现代 Research 出版目录不回显完整 2024 日条目，两形态 CDX 本窗空，需同期列表补此源历史缺口。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[2024 官方查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true)与 decoupleQ 指定 main。 | 受阻 | 实际论文 token 0/20/40→空，47/52；博客 0/20→空，2/31。现有可见目录命中 ConBench 邻近名义日期，与精确 arXiv 日期分开；未暴露条目及同期历史出版事件不能验证。 |
| SRC-BAIDU-ERNIE | [ERNIE](https://ernie.baidu.com/blog/zh/)、[千帆发布历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)及 [原 SDK 发布](https://pypi.org/pypi/qianfan/json)；Paddle ERNIE release/v1.5 定点。 | 已检查 | 本窗 Python 两个真实版本、Java 历史 05-24 日期事件；Paddle 目标分支无窗内 commit，技术博客现代目录只限其可见日期。 |
| SRC-XIAOMI-MIMO | [MiMo 首方](https://mimo.xiaomi.com/)及 [2025 首方精确技术稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 本窗早于 MiMo 公开研究项目。 |
| SRC-MINIMAX | [中文新闻尾页](https://www.minimaxi.com/api/news?page=9&locale=zh)、[英文尾页](https://www.minimax.io/api/news?page=9&locale=en)至 p10 空，另 [近档查找](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimax.io%2Fnews&timestamp=20240524110000)。 | 受阻 | 中文可见止于 2024-10-23，英文止于 2025-02-09；旧通知入口 404，近档未覆盖本日。未把品牌存在与目标日技术目录可判定混为一体。 |
| SRC-ARXIV | [Friday 原 cs 公告](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new)，窗内另两回放，及 [stat.ML 同内标 Friday](https://web.archive.org/web/20240524201450id_/http://arxiv.org/list/stat.ML/new)、原 DOI/OAI。 | 已检查 | cs 955 New / 126 Cross / 590 Replacement 共 1,671 ID；stat.ML 124 中 113 已在 cs，11 仅在其名单，均按题摘范围处置。补检仅定点，见原始记录。 |
| 表外：[GitHub public events](https://www.gharchive.org/) | 仅 05-23 17Z、05-24 10Z/15Z 三小时的具名主仓与分支事件核定；测试已落盘的 gzip 结构与尾部。 | 已检查 | 实际采用三条已命名、带 head 的 public PushEvents；不当作全 GitHub 的历史扫描或主分支发布许可。 |
| 表外：[PyPI 发布索引](https://pypi.org/) | OpenAI、Anthropic、Google 及 Qianfan 包首次文件，定点 0.3.12、0.3.13、0.3.13.1 精确 wheel。 | 已检查 | 三包无本窗首文件，Qianfan 2；发布轨迹不替服务器验证。仅此触发。 |

[原始来源与停点](../_sources/daily-20240525/SOURCE_EVIDENCE.md) · [精确论文版本与筛选](../_sources/daily-20240525/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qianfan Python 0.3.13 与 0.3.13.1](https://pypi.org/project/qianfan/0.3.13.1/) | 2024-05-24 | 批任务列表、训练输入和部署副本是不同客户契约，保版本/语言边界。 2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [CogVLM2：中英 INT4 工件](https://github.com/zai-org/CogVLM2/commit/a0e7b079e5fa1983102feed1c7132fc883e968be) | 2024-05-24 | 同家族固定量化格式与可占用内存的制品增量。 2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [DeepSeek-V2-Lite Appendix B 纠错](https://github.com/deepseek-ai/DeepSeek-V2/commit/7cafc417b68b1294c5e517840bc2b0c7d4dc8444) | 2024-05-24 | 撤除 Lite Chat 原技报的 RL 断言，保与首份卡相符的受限读法。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Meta Llama Cookbook：Chatbot 评价支路](https://github.com/meta-llama/llama-cookbook/commit/9092139aca0c6b5a42f769da0cf9ae2c0c96552b) | 2024-05-24 | 明确独立 judge 与被测生成模型的调用身份和分母。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Vertex AI：Gemini 1.5 001 版本 GA](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 2024-05-24 | 同版本在 Vertex 的发布角色有独立兼容边界。 1 + 2 + 1 = 4 | 已关闭 | 仅报告 |
| [FAE：解释与分类特征](https://arxiv.org/html/2405.13032v1) | 2024-05-24 | 视觉解释需另外复核模型所用判别区域。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoLay：多条件版面生成](https://arxiv.org/html/2405.13045v1) | 2024-05-24 | 按条件接口保留可独立调节的引导，承认数据质量决定后段。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [LeaPformer：无需预知总长的位置重权](https://arxiv.org/html/2405.13046v1) | 2024-05-24 | 线性注意力的位置权现在可选从表征预测而非依赖已知终点。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MeteoRA：由 token 选择常驻 LoRA](https://arxiv.org/html/2405.13053v1) | 2024-05-24 | 指定 adapter 的接口可换成学习式 token 路由，但没有消除 payload。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CMIL：只对想象转移施加模型不确定性成本](https://arxiv.org/html/2405.13193v1) | 2024-05-24 | 区分真实和模型生成转移的估值成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CamViG：相机路径作为离散控制模态](https://arxiv.org/html/2405.13195v1) | 2024-05-24 | 把相机轨迹的离散误差同视频解码误差分开。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Random-Access Reading：按读到的内容跳过输入](https://arxiv.org/html/2405.13216v1) | 2024-05-24 | 入模跨度与实际读入预算可以分开，并需验证跳失证据的代价。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [三类生成目标的计算对照](https://arxiv.org/html/2405.13218v1) | 2024-05-24 | 相近训练预算下同时验收样本质量、算量及采样依赖。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Sparse Scan ViT：空间扫描改变连接图](https://arxiv.org/html/2405.13335v1) | 2024-05-24 | 把连接模式与核并行性从 token 数一并拆开。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [SecViT：语义聚类的等规模注意](https://arxiv.org/html/2405.13337v1) | 2024-05-24 | 语义路由仍需对稠密算子规定输入形状。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [AdpQ：从权重确定量化分离](https://arxiv.org/html/2405.13358v1) | 2024-05-24 | 把校准样本依赖与异常值负担分开验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TabPFN：训练先验限制决策边界复杂度](https://arxiv.org/html/2405.13396v1) | 2024-05-24 | 先验生成的边界复杂度可以独立于小样本输入测。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SLALOM：软权重下的特征归因](https://arxiv.org/html/2405.13536v1) | 2024-05-24 | 单一加性系数遗漏 token 对别项权重的影响。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DDDM：训练维护每个样本的临时解](https://arxiv.org/html/2405.13540v1) | 2024-05-24 | 评估采样步数时同时收入样本级暂存和重估账。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Curriculum DPO：生成偏好按难度阶段调节](https://arxiv.org/html/2405.13637v1) | 2024-05-24 | 区分偏好数据难度的安排与具体生成目标的替换。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [单层 Transformer 下一 token 记忆界](https://arxiv.org/html/2405.13718v1) | 2024-05-24 | 分开表达容量、经验分布的插值能力和泛化。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [ComboStoc：扩散过程的属性级时刻](https://arxiv.org/html/2405.13729v1) | 2024-05-24 | 把局部噪声时钟和可组合控制在训练过程对齐。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [AVDiT：跨音视频和时间段的不同噪声级](https://arxiv.org/html/2405.13762v1) | 2024-05-24 | 按模态和时钟表示条件而不把补全等同整体生成。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [In-context TD：前向策略评估的算法辨识](https://arxiv.org/html/2405.13861v1) | 2024-05-24 | 先检固定参数是否能表达，再用受控动力学测实际学习的规则。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [DCT 注意力：初始化与实际降采样是两项选型](https://arxiv.org/html/2405.13901v1) | 2024-05-24 | 辨认理论 FLOPs、频率截断的质量与真实变换成本。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [分层 latent 的扩散能量先验](https://arxiv.org/html/2405.13910v1) | 2024-05-24 | 把可训练先验的复杂度与执行每步 MCMC 成本分开。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [eXmY：任意位宽的存储和执行边界](https://arxiv.org/html/2405.13938v1) | 2024-05-24 | 通用打包可独立于计算位宽，未证明硬件原生加速。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Aaren：固定查询的稳定前缀归并](https://arxiv.org/html/2405.13956v1) | 2024-05-24 | Attention 递推的关键条件是归并前是否已经固定查询坐标。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [ReAct 的示例相似度诊断](https://arxiv.org/html/2405.13966v1) | 2024-05-24 | 先把示例蕴含的任务路径从交错 reasoning 的贡献分开。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [HOPE-SSM：有限 Hankel 谱和时域参数](https://arxiv.org/html/2405.13975v1) | 2024-05-24 | 可直接对可学习冲激响应验收，而非只看状态维数。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [AGILE：共享 attention 与任务投影的持续学习](https://arxiv.org/html/2405.13978v1) | 2024-05-24 | 单共享状态的任务隔离需要同时考虑新参数和访问工作量。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [LookHere：分头方向约束与分辨率外推](https://arxiv.org/html/2405.13985v1) | 2024-05-24 | 图像分辨率外推须考查物体尺度和 attention 可见方向的配合。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SlipStream：训练 pipeline 的同 stage 补位](https://arxiv.org/html/2405.14009v1) | 2024-05-24 | 重算恢复需保持原微批与阶段权重的一致，并测高峰。 3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `TRAIN-PIPELINE-PARALLEL` · [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#checkpoint-与-failure) |
| [ViT 增强下的位置表示方差](https://arxiv.org/html/2405.14115v1) | 2024-05-24 | 验收增强时把位置编码的分布漂移纳入可观测指标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [NoRGa：以专家解释 prefix 持续学习](https://arxiv.org/html/2405.14124v1) | 2024-05-24 | prefix 的路由形式可影响已训练主路和新任务的耦合。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Tina：按文本条件生成分类参数](https://arxiv.org/html/2405.14132v1) | 2024-05-24 | 迁移可把任务依赖放进权重生成器，但需要限定输出参数空间。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [ConBench：同图多格式的联合一致性](https://arxiv.org/html/2405.14156v1) | 2024-05-24 | 同图多个问法须分别看正确率、联合正确性与生成评价。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MSVMamba：给部分扫描方向降低输入尺度](https://arxiv.org/html/2405.14174v1) | 2024-05-24 | 视觉扫描的距离、输入粒度与层数是独立预算。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Seeker：将长文本映射图像 token](https://arxiv.org/html/2405.14213v1) | 2024-05-24 | 验收上下文压缩要分别量输入表示开销和可恢复内容。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [监督预训的序贯决策泛化](https://arxiv.org/html/2405.14219v1) | 2024-05-24 | 预训平均 imitation 误差转换渗入行为分布的额外条件。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiM：扩散骨干改用视觉 state-space](https://arxiv.org/html/2405.14224v1) | 2024-05-24 | 取舍要收入局部空间结构和 scan 对应 kernel。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [高斯扩散：分开初始化、截断和离散误差](https://arxiv.org/html/2405.14250v1) | 2024-05-24 | 有解析对照时从总误差中识别采样各分量。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [ZipCache：用偏差校正显著度指导 KV 精度](https://arxiv.org/html/2405.14256v1) | 2024-05-24 | 重要度统计须说明观察分母与何时实际可得。 2 + 2 + 3 = 7 | 深入完成 | 整合 `INFER-KV-CACHE` · [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#位宽分配必须说明误差在哪个坐标中衡量) |
| [DynMoE：按阈值激活并改变专家集合](https://arxiv.org/html/2405.14297v1) | 2024-05-24 | 把每 token compute 和可用专家驻留分开调。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GLU 激活峰值与低位失配](https://arxiv.org/html/2405.14428v1) | 2024-05-24 | 逐层异值和整体量化位宽应分别控制。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PipeFusion：用上一扩散步特征填流水线](https://arxiv.org/html/2405.14430v1) | 2024-05-24 | 按块推进与按扩散步更新要分开约束过期程度。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [LoRA-Ensemble：同主干多成员的预测不确定性](https://arxiv.org/html/2405.14438v1) | 2024-05-24 | 共用权重节省驻留，与样本计算和误差相关性分开。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [LiteVAE：小波分解重新分配编码成本](https://arxiv.org/html/2405.14477v1) | 2024-05-24 | 重建、表征压缩和生成质量是不同验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FractalMamba：fractal scan 的邻域代价](https://arxiv.org/html/2405.14480v1) | 2024-05-24 | 给二维邻域的序列化考虑改变哪些局部连接。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Integer Scale：整数化组尺度与高精度恢复](https://arxiv.org/html/2405.14597v1) | 2024-05-24 | 量化细粒度的代价包含 scale 的乘法和累加时序。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [Visual Echoes：联合 mask 的双模态生成](https://arxiv.org/html/2405.14598v1) | 2024-05-24 | 共享生成器需分开定义各模态的掩码与恢复预算。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Sparse-Tuning：适配器仍受 token 激活计算](https://arxiv.org/html/2405.14700v1) | 2024-05-24 | 在比较 PEFT 时同时跟踪 token 通路和激活驻留。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SimPO：长度归一的 reference-free 偏好差](https://arxiv.org/html/2405.14734v1) | 2024-05-24 | 长度和输出间隔分别设定，偏好拟合精度不替代独立生成验证。 3 + 2 + 3 = 8 | 深入完成 | 整合 `TRAIN-DPO` · [Ch34](../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事) |
| [FLoRA：保卷积轴的张量低秩参数](https://arxiv.org/html/2405.14739v1) | 2024-05-24 | 低秩参数可按张量轴分配，逐应用验证成本与表达。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Smart Invocation：代码补全是否触发](https://arxiv.org/html/2405.14753v1) | 2024-05-24 | 补全模型和是否展示输出是不同线上判定。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [PaGoDA：单步生成器超出教师分辨率](https://arxiv.org/html/2405.14822v1) | 2024-05-24 | 教师供给语义/粗目标，超出它的细节预算由新监督承担。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Direct3D：显式三平面 latent 与高分辨解码](https://arxiv.org/html/2405.14832v1) | 2024-05-24 | 输入形状编码、latent 采样及三维输出表面须各验。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [TerDiT：三值权重与真实解包成本](https://arxiv.org/html/2405.14854v1) | 2024-05-24 | 部署压缩的内存收益可以与延迟劣化同时成立。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Semantica：同网页弱配对与分布转换](https://arxiv.org/html/2405.14857v1) | 2024-05-24 | 同现弱监督的收益要用分布内外相反表现验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [低维结构扩散的采样复杂度](https://arxiv.org/html/2405.14861v1) | 2024-05-24 | 要宣称按内在维数伸缩先写清支撑、误差和调度。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [MOFT：从视频生成特征提取运动线索](https://arxiv.org/html/2405.14864v1) | 2024-05-24 | 给视频控制独立验收运动度量和内容保真。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [条件扩散的双向桥采样](https://arxiv.org/html/2405.13794v1) | 2024-05-24 | 条件分布可显式约束，但 sampler 预算仍需验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [回归 MoE 的 sigmoid/softmax 专家估计](https://arxiv.org/html/2405.13997v1) | 2024-05-24 | 把门的竞争形式与专家可辨识条件一同声明。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [余弦路由的可辨识扰动](https://arxiv.org/html/2405.14131v1) | 2024-05-24 | 路由模型的局部辨识病态可能需显式修正，而非只扩大语料。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [ReLU 几何参数化 v4：深网训练对照](https://arxiv.org/html/2305.15912v4) | 2024-05-24 | 已有几何算法的新网络实测，保同训练配方的结论。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [REPLM v3：同 backbone 匹配比较](https://arxiv.org/html/2310.11085v3) | 2024-05-24 | 补前版欠缺的同 backbone 关系抽取比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MVBench v4：增加异构长视频评估](https://arxiv.org/html/2311.17005v4) | 2024-05-24 | 用额外的长视频与意图识别对照限制旧总分。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CDPM v2：合成条件下的误差分离](https://arxiv.org/html/2401.13115v2) | 2024-05-24 | 补充 score 与离散误差条件不同的直接对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Panacea v2：从少目标更新到多维偏好控制](https://arxiv.org/html/2402.02030v2) | 2024-05-24 | 测试新增多维设定的可调边界，不重复评分。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [L4Q v3：补分离式 QAT-LoRA 控制](https://arxiv.org/html/2402.04902v3) | 2024-05-24 | 加确切的适配器合并边界和量化流程对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GAR v3：补 pairwise loss 的训练代价](https://arxiv.org/html/2402.06104v3) | 2024-05-24 | 补齐 pairwise 构造的同工作负载开销边界。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [HyenaPixel v2：修正定位任务的滤波条件](https://arxiv.org/html/2402.19305v2) | 2024-05-24 | 定位退化与较大卷积核的关系因局部邻域选型而变。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [合作 Agent v2：组织层级的规模对照](https://arxiv.org/html/2403.12482v2) | 2024-05-24 | 仅复用针对普通模拟的队规模与组织开销信号。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PiD v2：分解解码方案的训练量对照](https://arxiv.org/html/2403.13112v2) | 2024-05-24 | 补分解结构在低监督预算下的有效范围。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Diffusion² v3：补部分观测的 4D 重建](https://arxiv.org/html/2404.02148v3) | 2024-05-24 | 部分观测在合成重建情境有新的证据分割。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [BAdam v2：同设备扩到 Llama3-8B](https://arxiv.org/html/2404.02827v2) | 2024-05-24 | 新增 8B 条件下的阶段时钟和显存实证。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PhyloLM v2：增加开放与托管模型的行为相似性试验](https://arxiv.org/html/2404.04671v2) | 2024-05-24 | 复核“模型族”作为行为群组的测量边界。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Many-Shot ICL v2：NLL 外推和跨模型负例](https://arxiv.org/html/2404.11018v2) | 2024-05-24 | 不能用长上下文预测损失替代各任务的 few/many-shot 曲线。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SACPO v2：增插值策略与顺序对照](https://arxiv.org/html/2404.11049v2) | 2024-05-24 | 新增同配方的阶段权重插值及受限评估。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DreamScene4D v2：可见性控制的实例诊断](https://arxiv.org/html/2405.02280v2) | 2024-05-24 | 保留原流程的局部反例与控制可视化。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [USP v4：修订硬件角色及吞吐数字](https://arxiv.org/html/2405.07719v4) | 2024-05-24 | 按 exact current workload 修正拓扑基准，原并行机制不变。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Switched Flow Matching v2：补小步数失败轨迹](https://arxiv.org/html/2405.11605v2) | 2024-05-24 | 把 solver 步数和模型族的作用在额外控制里验。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FAdam v2：对角预条件的自适应 epsilon](https://arxiv.org/html/2405.12807v2) | 2024-05-24 | 影响对角预条件是否吞掉小梯度，不能由总拟合归因。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [QCRD：用质量判别器拆理据蒸馏信号](https://arxiv.org/html/2405.13014v1) | 2024-05-24 | 正反理据、质量权和学生自身负例须分开评估。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [联邦通信：按裁剪和量化误差确定尺度](https://arxiv.org/html/2405.13365v1) | 2024-05-24 | 固定通信位宽下分开估计尾值截断误差和舍入误差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FedCache 2.0：蒸馏样本缓存的按端采样](https://arxiv.org/html/2405.13378v1) | 2024-05-24 | 缓存内容从知识信号改到小样本，端侧样本分布是另外一项约束。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AEPO：固定偏好标注预算的取样](https://arxiv.org/html/2405.13541v1) | 2024-05-24 | 标注预算约束下同时核候选覆盖、选择规则与评分成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [概率电路：求和与 MAP 使用不同近似算术](https://arxiv.org/html/2405.13639v1) | 2024-05-24 | 近似算术可按查询目标单独启用，需要验舍入及误差回退。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DSI：异步草稿树与验证者推进](https://arxiv.org/html/2405.14105v1) | 2024-05-24 | 验证线程选择和分枝并发需要同时限制目标序列条件与额外 GPU 预算。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [RAQ-VAE：同接口可换码率的重构](https://arxiv.org/html/2405.14222v1) | 2024-05-24 | 重构质量、码本占用和压缩率代理的口径分别验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MiniCache：以近似方向表示相邻层历史](https://arxiv.org/html/2405.14366v1) | 2024-05-24 | 跨层压缩要保留独立幅值、例外向量和恢复成本。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [EdgeShard：设备与层切点联合选择](https://arxiv.org/html/2405.14371v1) | 2024-05-24 | 异构边缘推理的层分割须计网络瓶颈和设备驻留。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoMERA：张量秩与执行路径按训练共同优化](https://arxiv.org/html/2405.14377v1) | 2024-05-24 | 张量参数节省需要与 contraction、GPU 执行和总训练成本对读。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PerLLM：按服务时间选边端与云端](https://arxiv.org/html/2405.14636v1) | 2024-05-24 | 边云路由与分配本地计算资源是两项约束。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Modular norm：复合模块的更新尺度](https://arxiv.org/html/2405.14813v1) | 2024-05-24 | 模块度量给更新尺度和学习率迁移的可检验约束。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [DMD2：移除回归对并将学生状态用于训练](https://arxiv.org/html/2405.14867v1) | 2024-05-24 | 分布匹配的稳定、真实样本监督和学生访问状态须给独立训练预算。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [自定义梯度估计 v3：新增 ImageNet SGD 对照](https://arxiv.org/html/2405.05171v3) | 2024-05-24 | 新增优化器对照不能变成低比特梯度估计等效结论。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Qianfan Python 0.3.13 与 0.3.13.1](https://pypi.org/project/qianfan/0.3.13.1/)

[0.3.13](https://pypi.org/project/qianfan/0.3.13/)、[0.3.13.1](https://pypi.org/project/qianfan/0.3.13.1/) 首文件分别 05-23T17:40:07.994334Z、05-24T13:21:22.365473Z；均落北京时间本窗。逐包对读 0.3.12→0.3.13→0.3.13.1。0.3.13 的离线批任务列表 POST action 为 DescribeBatchInferenceTasks，请求代码把 marker 放进 maker，另有 maxKeys/pageReverse。部署配置的 replicasCount 与数据采样、输入数据分离，DatasetConfig 只取第一份 dataset 并依字段真值发送配置。0.3.13.1 改 ERNIE-4.0-8K-0329、-0104、-Preview-0518 与兼容 alias 的映射，filelock 延后到写路径导入。[千帆文档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)另记 05-24 Java 支持这些线路的公开角色，客户端只支持已查版本。字段实现未实调，不能由 SDK 推断服务会接受拼写、配额或可用状态。

### [CogVLM2：中英 INT4 工件](https://github.com/zai-org/CogVLM2/commit/a0e7b079e5fa1983102feed1c7132fc883e968be)

[公共 PushEvent 38677446266](https://data.gharchive.org/2024-05-24-10.json.gz) 把两个发布工件文档绑定到 10:26:55Z 和已冻结来源。与前版 README 对照新增 en/zh INT4，HF 各 pinned tree 显示名义权重字节数，配置注明 bitsandbytes fp4、uint8 storage、float32 compute、无 double quant，和模型声明的 context 独立。此前讨论只有拟发布及说明，当前绑定确切公开工件。源称单卡 16GB，未披露并发/图像尺寸及输出长度，不换算吞吐或 runtime 许可。

### [DeepSeek-V2-Lite Appendix B 纠错](https://github.com/deepseek-ai/DeepSeek-V2/commit/7cafc417b68b1294c5e517840bc2b0c7d4dc8444)

[公共 PushEvent 38687035046](https://data.gharchive.org/2024-05-24-15.json.gz) 15:29:35Z，main 从 2ab6a658 到 7cafc417，对读原仓相邻的两份 PDF。PDF 文本逐字差分仅 Appendix B 两行把 “long-context extension, SFT, and RL” 改为 “long context extension and SFT”。[arXiv v3](https://arxiv.org/pdf/2405.04434v3) 与 [v4](https://arxiv.org/pdf/2405.04434v4) 对读同一修改，v4 15:24:58Z 是提交角色，今日 arXiv 原榜未列此版本。纠正 Lite Chat 的报告口径，不把完整 V2 流程或其他未披露训练史从这行反推。

### [Meta Llama Cookbook：Chatbot 评价支路](https://github.com/meta-llama/llama-cookbook/commit/9092139aca0c6b5a42f769da0cf9ae2c0c96552b)

[公共 PushEvent 38654388685](https://data.gharchive.org/2024-05-23-17.json.gz) 17:08:43Z 落北京时间本窗，绑定 chatbot-e2e 分支。eval_chatbot.py 加可选 endpoint，固定另一 70B judge 收问题、参照和本次答案，严格将响应 Result 等于 YES 的项计数，再以返回列表长度除。这里是静态流程变化，不认证 judge 误差、参照来源覆盖或接口读写权限。parsed JSON 缺字段或空结果可打断评估，应分报失败数、语义一致度及接受成本。PEFT 另一支路只证明尝试读取 adapter，不声称恢复训练全状态。

### [Vertex AI：Gemini 1.5 001 版本 GA](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)

Vertex 官方 May 24 公告明确 gemini-1.5-pro-001 与 gemini-1.5-flash-001 一般可用。对照 [May 23 Gemini API 日志](https://ai.google.dev/gemini-api/docs/changelog) 已对这两个版本使用 GA；先后条目支撑 Vertex 的生命周期变动和部署渠道差异，发布日期按各官方 date-only，不补造时刻。仅核本窗口精确 ID，无新模型机制或从当前服务状态回推历史功能。

### [FAE：解释与分类特征](https://arxiv.org/html/2405.13032v1)

[原榜 New #37](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item37)，精确 `2405.13032v1`。§3/4、Fig2、Table1。固定分类器的判别特征生成解释，分别对通常注意区域和受约束区域检验说明。FER 与文字相似度评价不同对象。限 CUB、MPII-ANO 等数据和 ResNet101 条件；同一区域内解释未必穷尽分类依据。

### [CoLay：多条件版面生成](https://arxiv.org/html/2405.13045v1)

[原榜 New #47](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item47)，精确 `2405.13045v1`。§§3–5、Fig3。版面元素的类别和几何先压入共享 latent，各条件编码后对文本、类别数量、已有设计和参考线使用可独立加权的 CFG；固定不变元素的实验与自由生成分开。CLAY/C4 自带质量与数量限制，权重对未见组合的行为未证。

### [LeaPformer：无需预知总长的位置重权](https://arxiv.org/html/2405.13046v1)

[原榜 New #48](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item48)，精确 `2405.13046v1`。§§2.3/3.1–3.3/4，Tables 1–7。原 cosFormer 的相对序列比例在长度事先未知时不能直接使用，LeaP 分别从 Q/K 学习比例并保留核的可分解结构。长序列、逐 token 语言建模和同步翻译三组协议分别验收；吞吐或 BLEU 不单因比例量。

### [MeteoRA：由 token 选择常驻 LoRA](https://arxiv.org/html/2405.13053v1)

[原榜 New #54](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item54)，精确 `2405.13053v1`。§§3.1–3.3/4.1–4.3，Figs2–3。冻结基本模型及现成任务 LoRA，训练门按 token 选加权 adapter，聚合 kernel 还需搬运每套权重。Llama2-13B、Llama3-8B 的 29 个 adapter 和串接 composite-3/5/10 只测给定任务拼接，实际驻留、调度与新任务识别另验。

### [CMIL：只对想象转移施加模型不确定性成本](https://arxiv.org/html/2405.13193v1)

[原榜 New #114](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item114)，精确 `2405.13193v1`。§§4–6、Figs1–3。训练潜在动力模型并让 ensemble 的不确定性降低想象转移的目标值，真实 buffer 项不加这一惩罚；策略搜索依赖已有示教分布。Franka Kitchen 与 ShadowHand 的受控模拟展示成功率和误差项差异，数据偏移及真实台架未随之解决。

### [CamViG：相机路径作为离散控制模态](https://arxiv.org/html/2405.13195v1)

[原榜 New #116](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item116)，精确 `2405.13195v1`。§§3.1–3.3/4.1–4.3、Fig1。把沿整段视频的相机路径编码成离散 token，作为首帧生成后续帧的条件；NeRF 室内场景提供带姿态监督。回估相机误差与视频质量分别反映可控性和生成质量；17 帧、该类合成路径和编码长度的限制保留。

### [Random-Access Reading：按读到的内容跳过输入](https://arxiv.org/html/2405.13216v1)

[原榜 New #124](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item124)，精确 `2405.13216v1`。§§3–5、Fig1。语言模型输出跳读动作，输入服务器予以执行，当前实验只允许单向向后续位置跳；位置仍随原文/动作配置。长文语言建模和 QA 对实际检查过的 token 预算及质量分别读，训练有各自的构造和微调方案；不把跳过片段当作被模型看过或把读 token 率折算服务延迟。

### [三类生成目标的计算对照](https://arxiv.org/html/2405.13218v1)

[原榜 New #126](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item126)，精确 `2405.13218v1`。§§4–5、Table2、Figs3–5。固定所用 Transformer 家族与数据量尺，分别训练连续 latent diffusion、离散 mask 和自回归目标。作者将训练 FLOPs、生成步数下质量和小并发延迟分开，AR 较少推理 FLOPs 仍可因逐 token 依赖延迟较高。连续和离散目标各用其适配 autoencoder，网络输入与训练预算之外仍有差异，未建立所有生成模型的优劣排序。

### [Sparse Scan ViT：空间扫描改变连接图](https://arxiv.org/html/2405.13335v1)

[原榜 New #168](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item168)，精确 `2405.13335v1`。§3.2、Fig4、§4.5。把可见位置拆成较稀疏的规则扫描集合以缩减局部注意覆盖，再由网络堆叠补充连接；Table 系列用 ImageNet、检测/分割及玩具变体控制稀疏率。FLOPs 和准确率按模型报告，实际内核访存和跨组信息传递仍有成本。

### [SecViT：语义聚类的等规模注意](https://arxiv.org/html/2405.13337v1)

[原榜 New #170](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item170)，精确 `2405.13337v1`。§3.2、Fig1、§4.4/Table6。用 token 与初始簇中心的相似排列，给各簇近似固定成员数以做规整注意；对齐窗口与层数后看 accuracy、FLOPs 与实测速度。聚类成本、平衡约束和语义误分不会随 token 分组自动消失。

### [AdpQ：从权重确定量化分离](https://arxiv.org/html/2405.13358v1)

[原榜 New #181](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item181)，精确 `2405.13358v1`。§§3.1–3.3/4/5、Table6。修正开始于 Adaptive LASSO，在所用对角近似后实现为只依赖权重的软阈值、例外值与常规低位分离；该处无需运行激活的校准数据。3-bit 剪裁和保留的例外占用要计入有效位宽；OPT/Falcon/MMLU 或困惑度按原表各自协议，未复跑 kernel。

### [TabPFN：训练先验限制决策边界复杂度](https://arxiv.org/html/2405.13396v1)

[原榜 New #207](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item207)，精确 `2405.13396v1`。§§4/5.2–5.4、Fig1/6、Table2。改变合成森林的深度、基样本量及微调，量出急弯/多分区的决策边界和真实表格准确率；WhyTrees 不同数据分组表现不同。模型可在真实任务再适配，原私有训练分布和所有 ICL 能力均未被该对照还原。

### [SLALOM：软权重下的特征归因](https://arxiv.org/html/2405.13536v1)

[原榜 New #256](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item256)，精确 `2405.13536v1`。§§4.1–4.3/5、App E.1/Table6。原命题针对规定架构和序列域的加性表示，不外推至所有带位置/残差的 Transformers；替身将某 token 本身的值与调节其他项权重的显著度分开。合成 additive 数据与 IMDB/Yelp 局部拟合读 MSE 和预测精度，替身接近仍不能证明内部因果。

### [DDDM：训练维护每个样本的临时解](https://arxiv.org/html/2405.13540v1)

[原榜 New #258](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item258)，精确 `2405.13540v1`。§§3.1/4/5.2/7。近似未知目标时更新每样本存储的重估状态，预测原图并以估计残差迭代；直接回归和 Pseudo-LPIPS 的损失比较在给定小图数据执行。训练额外内存随样本量增长，增加迭代与真实训练成本仍需分别比较。

### [Curriculum DPO：生成偏好按难度阶段调节](https://arxiv.org/html/2405.13637v1)

[原榜 New #303](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item303)，精确 `2405.13637v1`。§§3.2–3.3/4。为 consistency 模型用目标与固定参考的距离差建立 pair 目标，再分别比较按难度分段用样本和直接偏好训练；图像喜好量尺对应各自模型和推理步数。参考模型成本和不同难度定义需要重测，未改变语言 DPO 的证据。

### [单层 Transformer 下一 token 记忆界](https://arxiv.org/html/2405.13718v1)

[原榜 New #340](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item340)，精确 `2405.13718v1`。§§3–7/Theorems 1–5/Fig1。作者以不同上下文及经验 conditional distributions 定义记忆，参数到预测的光滑可定义条件用于上界；构造性下界使用单层 decoder、指定表示/激活、可区分输入。简单合成序列复核所需维度而非每参数字节数。结果不等于模型在前缀未见或下游可泛化。

### [ComboStoc：扩散过程的属性级时刻](https://arxiv.org/html/2405.13729v1)

[原榜 New #344](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item344)，精确 `2405.13729v1`。§§2–4/Table1。训练将单一样本全维共享的时间改成分坐标或属性组抽样，以覆盖已知与未定成分的组合；反馈按图像、条件编辑和同训练迭代分开。选择分组和采样策略影响可组合性，未证明任意局部采样保持原 joint。

### [AVDiT：跨音视频和时间段的不同噪声级](https://arxiv.org/html/2405.13762v1)

[原榜 New #361](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item361)，精确 `2405.13762v1`。§§3.1–3.3/4/6、Fig3、Tables2/4–6。可控音视频扩散对每种模态与时间位置设置独立水平，保持已知段无噪以支持补全或延长，按设置选择可见条件。音画质量、同步、主体连续性各用作者任务与人评，仍受数据、剪辑及训练噪声模式影响。

### [In-context TD：前向策略评估的算法辨识](https://arxiv.org/html/2405.13861v1)

[原榜 New #404](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item404)，精确 `2405.13861v1`。§§3–5、Appendix C。给一层线性 attention 和固定 mask 的参数构造以表示 TD(0) 更新，冻结参数后的多层线性 Transformer 在受控 Markov reward processes 的轨迹上比较预测、迭代和更新方向。实际学到相似的规则是该训练分布的实证而非一般 RL 定理。

### [DCT 注意力：初始化与实际降采样是两项选型](https://arxiv.org/html/2405.13901v1)

[原榜 New #424](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item424)，精确 `2405.13901v1`。§§3.2–3.4/4/5、Tables3–6。DCT 可只初始化基，也可选择频带来缩小注意输入。冻结/可训练、空间区域和低频占比改变结果；实现以稠密矩阵乘模拟 DCT，作者明确 fast DCT 尚未证。

### [分层 latent 的扩散能量先验](https://arxiv.org/html/2405.13910v1)

[原榜 New #429](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item429)，精确 `2405.13910v1`。§§3/5.5/6、Table3/Fig6。在潜变量多层间沿 forward 标架分段优化每步条件能量，并在反向用 Langevin 做局部采样；训练和恢复同时依赖生成器先验及取样步数。作者有独立退化结论，图像任务离强 diffusion baseline 仍有差距。

### [eXmY：任意位宽的存储和执行边界](https://arxiv.org/html/2405.13938v1)

[原榜 New #446](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item446)，精确 `2405.13938v1`。§§2.1–2.2/5、Figs1–2、Tables2–3。将 sign、指数、尾数组态和额外 metadata 组合表示，并把 5/6/7-bit 等按可处理的 2 的幂位宽分组 pack。PaLM 2 S 的数值模拟和格式比较要加解码、块大小及底层 kernel 两笔预算。

### [Aaren：固定查询的稳定前缀归并](https://arxiv.org/html/2405.13956v1)

[原榜 New #457](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item457)，精确 `2405.13956v1`。§§3.1–3.3/Fig1/Alg1/§4。固定共享查询可保存在线 max、加权和与分母，归并保住归一化，训练以并行 prefix scan 获得所有前缀；若当前查询变动到不同方向，历史权无法用同一个三元组恢复。原 RL、事件预测等配有受限组别，不能替换通常任意 Q 的 KV 接口。

### [ReAct 的示例相似度诊断](https://arxiv.org/html/2405.13966v1)

[原榜 New #463](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item463)，精确 `2405.13966v1`。§§3–6、Tables1–3/Fig5。作者把推理文字含义、可见任务对象提示和例题相似度在 AlfWorld 家务模拟内逐项扰动，高重合时看似会推理的完成率可由示例路径提供。模型对输出解析格式敏感且仿真只含有限顺序任务，不能归纳为推理文字始终不必要或工具执行可靠。

### [HOPE-SSM：有限 Hankel 谱和时域参数](https://arxiv.org/html/2405.13975v1)

[原榜 New #469](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item469)，精确 `2405.13975v1`。§§3–5、Theorems3–4、App B/C。对规定 iid 初始化与有限 Hankel 矩阵证明秩阈和扰动放大关系，改用有限个 Markov 参数作为显式学习对象。时域截断与谱阈值影响近似和长度变化；长序列、小任务规模内比较，有限窗口全秩不证无限记忆。

### [AGILE：共享 attention 与任务投影的持续学习](https://arxiv.org/html/2405.13978v1)

[原榜 New #472](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item472)，精确 `2405.13978v1`。§§3.3–3.5/4.1–4.4、Table5/Fig5。回放样本经共享层和任务相关 projection 产生表征，配 EMA 一致性重新权衡旧/新任务优势。buffer 200/500、Task-IL 与 Class-IL 分别读；按任务增加投影、重复前向和采样存储仍计。

### [LookHere：分头方向约束与分辨率外推](https://arxiv.org/html/2405.13985v1)

[原榜 New #477](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item477)，精确 `2405.13985v1`。§3/§4、Tables5–6/Fig5。把固定空间方向映射到 attention head 的可见倾向，测试 224 方图训练后模型在不同分辨率/物体像素尺度的性能。微调分辨率复配和免再训练外推是两种实验。只留普通分辨率和对象大小对照。

### [SlipStream：训练 pipeline 的同 stage 补位](https://arxiv.org/html/2405.14009v1)

[原榜 New #493](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item493)，精确 `2405.14009v1`。§§3.1–3.3/4–5，Figs2–6/Tables1–3。同阶段副本可替失效槽位重算微批，中间高峰可拆 activation/input 梯度与 weight 梯度的时刻；本阶段更新须等齐归并，再交接下一迭代的兼容状态。作者玩具图的 8.3% workers 失败和 33% 额外迭代长度说明简单补位会放大开销，实机 A100 与规模模拟另计。Ch38 已有同阶段、同迭代且 peer 接回和梯度齐套的主约束；这里只留该实现的局部反例。

### [ViT 增强下的位置表示方差](https://arxiv.org/html/2405.14115v1)

[原榜 New #555](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item555)，精确 `2405.14115v1`。§§2.1–2.3/3、Tables5–6/Figs3–4。随机尺寸裁切、插值、Mixup/CutMix 影响图像 patch 与位置表征比值，作者比较补偿尺度与常见增强，附具体随机擦除配置。ImageNet 配方和方差统计只是局部诊断，不能由位置方差单独推出准确率。

### [NoRGa：以专家解释 prefix 持续学习](https://arxiv.org/html/2405.14124v1)

[原榜 New #562](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item562)，精确 `2405.14124v1`。§§3–5。把注意力 prefix 写成在原始子模块外加入少量可训练分量，用非线性 residual gate 改变初期干扰与后续混合。泛化推导限所述回归形式，连续分类评估同时变动数据顺序和容量，实机服务成本未证明。

### [Tina：按文本条件生成分类参数](https://arxiv.org/html/2405.14132v1)

[原榜 New #567](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item567)，精确 `2405.14132v1`。§§2.1/2.2/3.4、Fig3/Table3。固定视觉特征基础，构造带任务描述的现成分类器训练分布，再由条件 diffusion 生成分类器参数；同数据做 classifier selection、TAPER 等对照。文本模板覆盖、输出只限此类分类头，不等同任意新网络。

### [ConBench：同图多格式的联合一致性](https://arxiv.org/html/2405.14156v1)

[原榜 New #581](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item581)，精确 `2405.14156v1`。§§3.1–3.4/4、Fig4/Table1。固定同图和同知识点为二选、选择、短问三种格式，用三者都正确定义 ConScore[D]；caption 与判别回答的一致性另用 judge 并做人抽验。1000 图的结果来自选定基准和 parser，非独立三样本准确率。Seed 目录后置日期不替代本日 exact v1。

### [MSVMamba：给部分扫描方向降低输入尺度](https://arxiv.org/html/2405.14174v1)

[原榜 New #591](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item591)，精确 `2405.14174v1`。§§3.2–3.4/4.4、Fig3/Table4。部分 2D scan 先降采样缩短沿序列距离，保留另一尺度以覆盖细节；同近似计算量转换 block 数和 ConvFFN。低分辨率信息损失、较大 state 空间与图像任务以外的适用性分别保留。

### [Seeker：将长文本映射图像 token](https://arxiv.org/html/2405.14213v1)

[原榜 New #615](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item615)，精确 `2405.14213v1`。§§3/4/5、模型规格对照。渲染长文本再以固定分辨率的视觉 encoder 读图，每 1024 方格页 576 visual tokens 的配置同时依赖排版/字号和再微调；对长文 QA、片段读取与解释性挑战另列。图像 token 数不能直接换算无信息损失或低编码器成本。

### [监督预训的序贯决策泛化](https://arxiv.org/html/2405.14219v1)

[原榜 New #617](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item617)，精确 `2405.14219v1`。§§2–5、Fig9。把历史环境及专家动作分布纳入监督预训，以假设类复杂度、样本及行为覆盖约束部署后的决策 regret；与学习者输入的历史长度和象征算法分开。模拟含 bandit、简单决策；有不同分布或更复杂环境时不能使用相同界。

### [DiM：扩散骨干改用视觉 state-space](https://arxiv.org/html/2405.14224v1)

[原榜 New #620](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item620)，精确 `2405.14224v1`。§§3.2/3.3/4.2/4.5、Table4。长跳接与不同扫描方向、padding token、局部增强协同缓解一维 scan 对二维布局要求；同文给分辨率扩展的算力与 CIFAR 模块消融。多组件同调且 memory layout 不同，不能把指标全归 Mamba。

### [高斯扩散：分开初始化、截断和离散误差](https://arxiv.org/html/2405.14250v1)

[原榜 New #633](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item633)，精确 `2405.14250v1`。§§2–5、Fig5、Table3。假设数据分布为高斯，用精确反向 SDE 和 probability-flow ODE 直接算 Wasserstein 误差，独立检查有限时间初始、末端截断和数值步进，另在高斯微纹理里拟合 score。真实图像的非高斯、模型逼近和感知指标不能由该精确分解直接推结论。

### [ZipCache：用偏差校正显著度指导 KV 精度](https://arxiv.org/html/2405.14256v1)

[原榜 New #638](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item638)，精确 `2405.14256v1`。§§4–5、Fig4 与 quantization/probe 对照。对不同 Key 实际被看见的次数归一化，重要 token 使用较高精度；K/V 的粒度及其元数据开销也可变。接近 fused attention 的路径用估计而不把全 attention 矩阵常驻。量化率、重新估分、实际 kernel、长期质量各有验收。 Ch45 位宽分配小节新增每列非零机会分母、probe 与 fused attention 的划分。原 AlignedKV 在读取阶段改变精度，和这个先分配位宽的选择不同。

### [DynMoE：按阈值激活并改变专家集合](https://arxiv.org/html/2405.14297v1)

[原榜 New #663](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item663)，精确 `2405.14297v1`。§§3.1–3.2/4、Tables4–6。Top-Any 让 router 的可学习阈决定每 token 用几个专家，训练还依据平时使用状况修改专家集合。GLUE BERT-large 与视觉域各用其形状。容量、负载均衡、服务放置和不规则 kernel 不随均值专家数一同变小。

### [GLU 激活峰值与低位失配](https://arxiv.org/html/2405.14428v1)

[原榜 New #730](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item730)，精确 `2405.14428v1`。§§3.1–4/5.4、Fig6。统计激活峰值的层间位置和量化伤害，局部保高精度及分阶段尺度处理各有消融，对比的是作者 GLU 模型与推理量化。少量 spike 支配全局尺度的证据不证明训练发散根因或固定阈值必适用。

### [PipeFusion：用上一扩散步特征填流水线](https://arxiv.org/html/2405.14430v1)

[原榜 New #731](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item731)，精确 `2405.14430v1`。§§3–4（含同步 warmup）、Table1。把空间切块与模型 stage 分开，阶段重叠当前块并以一步前状态近似未到的块；受限初始步不够冗余时先全同步。作者 PixArt 设置比较步间一致性、异步点对点通信及 stage 状态驻留。不同深度、切块、硬件条件和图像质量不能从单倍率外推。

### [LoRA-Ensemble：同主干多成员的预测不确定性](https://arxiv.org/html/2405.14438v1)

[原榜 New #737](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item737)，精确 `2405.14438v1`。§§2.1/3.1–3.2、Table5。成员只在低秩参数不同，共用主干权重但沿 batch 复制输入，校准/预测不确定性与计算时间各测。只用 CIFAR 普通分类切片，ensemble 分歧不会覆盖共享主干系统误差，不能把参数占用等同推理开销。

### [LiteVAE：小波分解重新分配编码成本](https://arxiv.org/html/2405.14477v1)

[原榜 New #757](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item757)，精确 `2405.14477v1`。§§4.1–4.3/5–6。使用非学习小波谱的多分辨带与受训编码解码器，将较细纹理的输入组织和解码一起测试。ImageNet128 等表格、FFHQ 部分非学习替代及生成 FID 明确区分；减少 VAE 算量不自动提高下游生成。

### [FractalMamba：fractal scan 的邻域代价](https://arxiv.org/html/2405.14480v1)

[原榜 New #759](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item759)，精确 `2405.14480v1`。§§3.2–3.3/4.4、Fig2/Table5。Hilbert 曲线调整邻域在一维 scan 的距离并通过偏移减轻分块切缝。高分辨率稳定性和分类准确率仅按已测 patch 尺度以及 ablation 说，跨行布局复制和 kernel 未独立给出。

### [Integer Scale：整数化组尺度与高精度恢复](https://arxiv.org/html/2405.14597v1)

[原榜 New #816](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item816)，精确 `2405.14597v1`。§§3/4.1–4.2/5.7/6、Fig2/Table6。组 scale 用整数量表示并另保放大因子，组和先整数累加后在恢复边界缩放；W4A8 IntScale 与 W4A8 Float Scale、W4A16 Marlin 是各自 kernel/精度的对照。Llama2/3 的困惑度和原硬件端到端只能校准所测设置。

### [Visual Echoes：联合 mask 的双模态生成](https://arxiv.org/html/2405.14598v1)

[原榜 New #817](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item817)，精确 `2405.14598v1`。§§3.2–3.4/4.2、Figs2/5、Tables2–4。离散化音频和图像后，训练同一 masked Transformer，用逐批 unmask 处理单向条件或联合生成；对 CFG 是否额外训的消融与生成方向分开。VGGSound 部分 50 类及样本协议不能推广为多模态长时间对齐。

### [Sparse-Tuning：适配器仍受 token 激活计算](https://arxiv.org/html/2405.14700v1)

[原榜 New #864](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item864)，精确 `2405.14700v1`。§§3.2/4.3、Tables3–6。adapter 可从多层特征取样、ViT token 稀疏器减少后续序列长度，分别看只开稀疏器、只开 adapters 及两者组合。指标随层位置变化；训练激活和算子搬运使低可训练参数比例无法独自解释节省。

### [SimPO：长度归一的 reference-free 偏好差](https://arxiv.org/html/2405.14734v1)

[原榜 New #882](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item882)，精确 `2405.14734v1`。§§2.2–2.3 Eqs4–6，§§4.1–4.3/Figs2–3/Table5。固定长度平均、beta 与目标间隔，比较移除归一以及不同 margin；更大的 margin 改善 pair 分类准确率但不保证更优长度控制胜率或较高 chosen 似然。AlpacaEval 2 等所测对话与 SFT 起点分开，未证测量尺度通用。 Ch34 的相对 margin 小节新增按各答长度归一、参考分数的计算边界及预先评分成本。参考式、平局和 hinge 的相邻讨论保留。

### [FLoRA：保卷积轴的张量低秩参数](https://arxiv.org/html/2405.14739v1)

[原榜 New #885](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item885)，精确 `2405.14739v1`。§§3.2–4/5.2，Figs2/5、Table4。Tucker 核和各输入输出/空间轴 factor 直接适配，不将四轴卷积习惯性拉平。作者比较特定视觉/生成用途中的尺度、训练显存与时间，这个结构不代表线性层或上游吞吐全有收益，也不涉及联邦聚合。

### [Smart Invocation：代码补全是否触发](https://arxiv.org/html/2405.14753v1)

[原榜 New #895](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item895)，精确 `2405.14753v1`。§§4–5、Table4。静态预测触发点，以用户主动请求及接受的自动建议为正、拒绝的自动建议为负，分别比较过滤精确性和子群。历史采样只收插件触发后的日志，遗漏本该建议的位置及行为偏差不能从已接受统计恢复。只限普通代码编辑。

### [PaGoDA：单步生成器超出教师分辨率](https://arxiv.org/html/2405.14822v1)

[原榜 New #925](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item925)，精确 `2405.14822v1`。§§3.1–3.3/4.2/5、Table7。用低分辨扩散教师塑造起始 latent/粗目标，再分阶段扩大 decoder 并用全分辨训练数据给重建/对抗和条件信号。保留原假设下分阶段的理论与各 loss 权重消融；未对任意放大率或精细结构保证。

### [Direct3D：显式三平面 latent 与高分辨解码](https://arxiv.org/html/2405.14832v1)

[原榜 New #929](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item929)，精确 `2405.14832v1`。§§3.1–3.2/4、Fig2/Table1。自动编码器把形状点云映到三平面 latent，CNN 解码恢复高分辨表示，随后图像条件 DiT 在该 latent 上采样。GSO 及人评只能分清本协议几何与视觉质量，单视图不可见面仍依赖数据 prior。

### [TerDiT：三值权重与真实解包成本](https://arxiv.org/html/2405.14854v1)

[原榜 New #940](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item940)，精确 `2405.14854v1`。§§3.2–3.4/4.2–4.3/5、Table2/Fig5。QAT 把 DiT 权重训练成三值、改变 AdaLN 的输入归一并打包，运行使用专用恢复。文件与显存下降，作者同表报告推理略慢；降低参数位宽仍计恢复/激活，低位训练也不更稳定。

### [Semantica：同网页弱配对与分布转换](https://arxiv.org/html/2405.14857v1)

[原榜 New #942](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item942)，精确 `2405.14857v1`。§§4.1–4.3/5.3/5.6–5.8、Table1。作者用网页同现而非类标签建立图像条件/目标 pair，并比较额外语义过滤及 ImageNet 同类 label grouped。后者在分布内优、分布外弱，模型与数据策略的影响不能由跨协议分数分离。

### [低维结构扩散的采样复杂度](https://arxiv.org/html/2405.14861v1)

[原榜 New #945](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item945)，精确 `2405.14861v1`。§§2/3.1–3.2/4。为已定义低维支撑/覆盖和 score 误差构造 DDPM 调度，给以 intrinsic dimension 而非 ambient dimension 表达的收敛界及系数设计条件。覆盖数受精度、训练 score 及步数限制，不代表学习任意低维流形无代价。

### [MOFT：从视频生成特征提取运动线索](https://arxiv.org/html/2405.14864v1)

[原榜 New #948](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item948)，精确 `2405.14864v1`。§§3.1–3.3/4/5.3/7.1、Fig4/Tables1/4。对已有视频扩散中间特征分离静态内容相关项、选运动通道，再以参考特征约束生成对应物体的普通动作。作者有遮挡/复杂运动等限制，通道与轨迹相关不能证真实世界动力学或完美控制。

### [条件扩散的双向桥采样](https://arxiv.org/html/2405.13794v1)

[原榜 Cross #1009](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1009)，精确 `2405.13794v1`。§§2–4、Tables1/3。写出有部分观测的条件随机过程，Gibbs/CSMC 与 pseudo-marginal 实现用每步有状态 particle 估计，给合成矩和 CelebA-HQ inpaint 误差的粒子数对照。边缘目标的数学定义与小粒子数下混合偏差/运行成本分开。

### [回归 MoE 的 sigmoid/softmax 专家估计](https://arxiv.org/html/2405.13997v1)

[原榜 Cross #1027](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1027)，精确 `2405.13997v1`。§§2–3、Table1。固定有噪最小二乘、给专家函数可辨识条件后比较两种 gate 在 over-specified 的不同参数 regime 的收敛率。部分 regime 速率相同，强结论只作用于特定 family 和估计器。生产 Top-k MoE 未从此得到利用率或语言质量保证。

### [余弦路由的可辨识扰动](https://arxiv.org/html/2405.14131v1)

[原榜 Cross #1033](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1033)，精确 `2405.14131v1`。§§2–5、Theorem 与 Table1。原普通 cosine gate 存在参数耦合导致非多项式最慢辨识；特定扰动模型在假定专家/参数条件重新分离速率。作者语言建模作一个数值佐证，替换前后部署 token 比例及 communication 未证。

### [ReLU 几何参数化 v4：深网训练对照](https://arxiv.org/html/2305.15912v4)

[原榜 Replacement #1143](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1143)，精确 `2305.15912v4`，对读[前版 2305.15912v3](https://arxiv.org/html/2305.15912v3)。v3 已有 CAB 极坐标和 MLP/VGG 对照。v4 §4.2/Table2 添 ResNet-34 全 ImageNet，把同一架构的普通参数与 GmP 的准确率对照扩至更深网络。关键量是阈的位置与激活幅度分工，weight decay、BN 和步长仍决定训练结果。

### [REPLM v3：同 backbone 匹配比较](https://arxiv.org/html/2310.11085v3)

[原榜 Replacement #1207](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1207)，精确 `2310.11085v3`，对读[前版 2310.11085v2](https://arxiv.org/html/2310.11085v2)。v2 已有句级 relation extraction 及检索示例机制。v3 §§7–8/Fig6 在同 GPT-3.5 backbone 下将 REPLM 的检索/集成与 GPT-RE 比较，并有语言模型换代的单列数据；按文档级与句级测试分开，数据、预算和样本池限制仍在。

### [MVBench v4：增加异构长视频评估](https://arxiv.org/html/2311.17005v4)

[原榜 Replacement #1248](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1248)，精确 `2311.17005v4`，对读[前版 2311.17005v3](https://arxiv.org/html/2311.17005v3)。v3 已有任务集合、时序构造和帧数/分辨率对照，v4 新增 Appendix Tables17–18 的 EgoSchema 及 IntentQA zero-shot，前版仅此处所述的 NExT-QA/STAR/TVQA 等。长视频、意图与主表的选择任务分开，帧配置与人工标签改变不能当单一消融。

### [CDPM v2：合成条件下的误差分离](https://arxiv.org/html/2401.13115v2)

[原榜 Replacement #1293](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1293)，精确 `2401.13115v2`，对读[前版 2401.13115v1](https://arxiv.org/html/2401.13115v1)。v1 已有 backward contraction 和 CIFAR-10 生成。v2 §4/Tables1–2 增写在合成 OU 中固定 score 误差、比较离散步进和实际 Wasserstein 的控制，另列 Swiss Roll/MNIST。按受控动态而非真实 score 估计复用，CIFAR 只旁证。

### [Panacea v2：从少目标更新到多维偏好控制](https://arxiv.org/html/2402.02030v2)

[原榜 Replacement #1323](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1323)，精确 `2402.02030v2`，对读[前版 2402.02030v1](https://arxiv.org/html/2402.02030v1)。v1 已有把偏好向量映射进 SVD-LoRA 的方法及三目标，v2 §§5.3–5.4 加几十维的扩展和受约束的配方/度量，放缩因子的消融有部分沿用。评价系于作者建好的评分模型与偏好角，前沿曲线不证明普适覆盖或安全准入。只取普通评分机制。

### [L4Q v3：补分离式 QAT-LoRA 控制](https://arxiv.org/html/2402.04902v3)

[原榜 Replacement #1352](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1352)，精确 `2402.04902v3`，对读[前版 2402.04902v2](https://arxiv.org/html/2402.04902v2)。v2 已有 merge-then-quantize。v3 §§2.4/3.1/Table1、§4.2/App Table4 明确补 QAT-LoRA 对照及显存，冻结预训练权重和分离保 adapter 的 QAT 不同于合并后共同量化。相同模型和数据对照才读准确率，A100 训练峰值不替部署耗时。

### [GAR v3：补 pairwise loss 的训练代价](https://arxiv.org/html/2402.06104v3)

[原榜 Replacement #1356](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1356)，精确 `2402.06104v3`，对读[前版 2402.06104v2](https://arxiv.org/html/2402.06104v2)。v2 已含差值、归一与绝对回归组成，也已有少量用时表。v3 §4.3/Table2 将 1500 epochs 的统计扩至五个 tabular 数据集及变体，增加样本和训练协议说明。采 pair 与误差退化须按表内同条件重验，不能把跨版本平均误差当同对照。

### [HyenaPixel v2：修正定位任务的滤波条件](https://arxiv.org/html/2402.19305v2)

[原榜 Replacement #1404](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1404)，精确 `2402.19305v2`，对读[前版 2402.19305v1](https://arxiv.org/html/2402.19305v1)。v1 §4.3 已有检测与分割并说加大核不改善特定定位；v2 §§4.3/5、Tables4–5 增完整场景与定位对照，限定有各 stage 归一与固定 neighborhood 时大核的贡献。分辨率及训练结构不等，故效果仅归作者设置。

### [合作 Agent v2：组织层级的规模对照](https://arxiv.org/html/2403.12482v2)

[原榜 Replacement #1431](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1431)，精确 `2403.12482v2`，对读[前版 2403.12482v1](https://arxiv.org/html/2403.12482v1)。v1 已有总结/反思和团队领导。v2 Appendix C/Table2/Fig15 评估不同 team sizes，并在良性物体运输模拟展示九成员主/副领导与通信样式；提示选择所致的相关证据与稳定机制不同，未证明开放环境协作可控。

### [PiD v2：分解解码方案的训练量对照](https://arxiv.org/html/2403.13112v2)

[原榜 Replacement #1436](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1436)，精确 `2403.13112v2`，对读[前版 2403.13112v1](https://arxiv.org/html/2403.13112v1)。v1 已有 shared encoder、算术强度分析和 MultiWoZ 基线。v2 §4/Table5 补相同 MultiWoZ2.4 内 1%、5%、10%、100% 训练片段的 full fine-tuning / ICL 对照。模型和采样对照限定在任务 local 结构，训练量曲线与生成质量/延迟成本分开。排除医疗表。

### [Diffusion² v3：补部分观测的 4D 重建](https://arxiv.org/html/2404.02148v3)

[原榜 Replacement #1463](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1463)，精确 `2404.02148v3`，对读[前版 2404.02148v2](https://arxiv.org/html/2404.02148v2)。v2 的正交 diffusion score 合成已在；v3 Appendix §Partial Reconstruction/Fig7/Table3 用固定参考视角/单视角视频与视图图像约束重建新位置，对 Consistent4D 等作定量。只有样本内观测、生成细节和视图一致性对照，不能证未观测几何。

### [BAdam v2：同设备扩到 Llama3-8B](https://arxiv.org/html/2404.02827v2)

[原榜 Replacement #1465](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1465)，精确 `2404.02827v2`，对读[前版 2404.02827v1](https://arxiv.org/html/2404.02827v1)。v1 已有 block-coordinate Adam 和 RTX3090 上 Llama2-7B。v2 §2.2 Tables2–4/§3.1 加 Llama3-8B 真设备内存、逐 epoch 分段和 backward 对照，输入上限 728，batch 2 的测试和 BF/FP 配置各实列。峰值减小不能推任何模型全参数训练均可用或无精度差。

### [PhyloLM v2：增加开放与托管模型的行为相似性试验](https://arxiv.org/html/2404.04671v2)

[原榜 Replacement #1470](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1470)，精确 `2404.04671v2`，对读[前版 2404.04671v1](https://arxiv.org/html/2404.04671v1)。v1 有原模型输出序列的相似族谱与任务预测。v2 §2.4 和 §3.2/App D–F 添加 tokenization 对齐的协议细节及 111 开放/45 托管模型范围，分数学与代码提示对照。推断亲缘只是输出距离，不能识别权重/数据采用或给模型能力证书。

### [Many-Shot ICL v2：NLL 外推和跨模型负例](https://arxiv.org/html/2404.11018v2)

[原榜 Replacement #1480](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1480)，精确 `2404.11018v2`，对读[前版 2404.11018v1](https://arxiv.org/html/2404.11018v1)。v1 已有 Gemini 1.5 Pro many-shot、无监督和强化示例主题。v2 §§4.4–4.6/Figs14–16 新明示 SFT 三 seed 对照、GPT-4-Turbo/Claude3-Opus 的低资源翻译和示例数 NLL 曲线；较低 NLL 不充分预测任务 ICL 性能。受测 CTX、真实/模型生成答案的成本与任务不同。

### [SACPO v2：增插值策略与顺序对照](https://arxiv.org/html/2404.11049v2)

[原榜 Replacement #1482](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1482)，精确 `2404.11049v2`，对读[前版 2404.11049v1](https://arxiv.org/html/2404.11049v1)。v1 已比较安全/帮助性次序。v2 §§3–4/Fig2、App G.3/Table3 增 P-SACPO 的参数插值与朴素线性混合对照及三 seed 厂方评价，分别读帮助/无害评分。只用聚合防守结果，标签人口与混合系数不能推出实际风险改进。

### [DreamScene4D v2：可见性控制的实例诊断](https://arxiv.org/html/2405.02280v2)

[原榜 Replacement #1523](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1523)，精确 `2405.02280v2`，对读[前版 2405.02280v1](https://arxiv.org/html/2405.02280v1)。v1 已有联合优化去 parallax、120 随机视频的补全实验。v2 Appendix 的 Figs8/10 加可直接比较时空 attention、consistency guidance 和联合优化前后实例。原指标及少量普通动态物体画面只支撑可见处对齐，不证明补全的隐藏几何。

### [USP v4：修订硬件角色及吞吐数字](https://arxiv.org/html/2405.07719v4)

[原榜 Replacement #1552](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1552)，精确 `2405.07719v4`，对读[前版 2405.07719v3](https://arxiv.org/html/2405.07719v3)。v3 已有 Ulysses×Ring 和两种单机拓扑。v4 §§5.1–5.3 Tables3–6 重整 L20 PCIe 与 A100 NVLink 标签顺序并调整 8K/32K/128K 数值，一至两节点 A800 端到端也有数值改变。L20 的 Ulysses4×Ring2 与 A100 的 Ulysses8 选型边界仍按相应平台，正文 tflops 与表头 iters/sec 的混用不拿来换算。

### [Switched Flow Matching v2：补小步数失败轨迹](https://arxiv.org/html/2405.11605v2)

[原榜 Replacement #1579](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1579)，精确 `2405.11605v2`，对读[前版 2405.11605v1](https://arxiv.org/html/2405.11605v1)。v1 已定义 switch 与数个不连续 toy 目标。v2 App C/D 的 Tables3–7 给 NFE、训练迭代及 coupling 选择的逐轨迹/点云对照，突出只在特定不相交路径和 support 的局部结果。机制早已在，不依 toy 界外推图像质量。

### [FAdam v2：对角预条件的自适应 epsilon](https://arxiv.org/html/2405.12807v2)

[原榜 Replacement #1601](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1601)，精确 `2405.12807v2`，对读[前版 2405.12807v1](https://arxiv.org/html/2405.12807v1)。v1 默认常量并探索按权重规模调整。v2 Alg1/App B.3/C.1.2 用当前梯度 RMS 与上界取较小值，在 exponent 后加入分母，重跑与 AdamW 同基础 epsilon 和局部 ablation。参数量启发式实测不改善，改动是稳定项而非 empirical Fisher 等同真实曲率。

### [QCRD：用质量判别器拆理据蒸馏信号](https://arxiv.org/html/2405.13014v1)

[原榜 New #20](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item20)，精确 `2405.13014v1`。§§3.2–3.3/4、Tables 1–5。对教师多条理由用答案和模型行为形成正负例，判别器估计理由质量后给对比蒸馏加权；学生早期快照为训练补自身负例。常规任务上的答案分数与生成理由的忠实性分别验，不把长理由或判别器打分当因果解释。源比较使用受测 T5 系列和固定基准，教师、判别器、负例和输出长度另计。

### [联邦通信：按裁剪和量化误差确定尺度](https://arxiv.org/html/2405.13365v1)

[原榜 New #185](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item185)，精确 `2405.13365v1`。正文量化器及 Figures 1–2 分开分析 clipping bias 和量化方差，尺度以这两个成本同时选择。受测权重首末层 4 bit、中间层 2 bit，结果随客户端和训练设定改变。比较双方在同位宽的准确率和降精读写费，不由码字数换算任意端到端网络收益或隐私。

### [FedCache 2.0：蒸馏样本缓存的按端采样](https://arxiv.org/html/2405.13378v1)

[原榜 New #194](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item194)，精确 `2405.13378v1`。§§4.1–4.3/5、Tables 1–3。原 FedCache 已有服务器知识缓存；2.0 在本地提炼样本并登记进中心缓存，服务端按设备已有数据特征再取相匹配的缓存样本。本地模型大小、样本隐私、发送字节、计算均独立验，CIFAR 等非 IID 切片上的通信改动不提供通用隐私或训练等价。

### [AEPO：固定偏好标注预算的取样](https://arxiv.org/html/2405.13541v1)

[原榜 New #259](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item259)，精确 `2405.13541v1`。§§3–4、Tables 2–3/5 与 Figure 2。在同题多个生成回答中按多样性和候选质量选受标注子集，对照只取极端高低评分的 West-of-N。令标注件数、提前生成/打分费和训练后独立评价分列；有限数据和用于筛选的判别器无法认证通用偏好。

### [概率电路：求和与 MAP 使用不同近似算术](https://arxiv.org/html/2405.13639v1)

[原榜 New #304](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item304)，精确 `2405.13639v1`。§§3.2–4.5/5，Tables 1–2。把 log-sum-exp 改写并分开 MAR 的求和路径与 MAP 的最大路径，原文只在标明条件下替换乘法，再估误差和校正。单个 NLTCS 的 Virtex-7 实现与资源/最高时钟结果、65 nm 仿真能耗估计和算法误差分账；不推非概率电路模型的硬件收益。

### [DSI：异步草稿树与验证者推进](https://arxiv.org/html/2405.14105v1)

[原榜 New #548](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item548)，精确 `2405.14105v1`。§§3.1–3.2/4，Algorithm 1、Theorems 1–2、Table 1。草稿和目标分枝异步启动，现 verifier 按已确认前缀推进，取消不符和重复子树。Algorithm 1 按目标 token 严格匹配；§3.1 另讨论在保目标分布条件下用较宽的拒绝采样，不能把理论或独立采样的目标样本当逐次相同随机流。单 A100 80GB 首先测每模型 TPOT 与匹配估计，Table 1 的 DSI 加速来自线程池模拟，Figure 1 另是无池模拟；理论保目标、运行独立性和速度假设，分支副本、状态重复、回收和通信需真实部署测。

### [RAQ-VAE：同接口可换码率的重构](https://arxiv.org/html/2405.14222v1)

[原榜 New #618](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item618)，精确 `2405.14222v1`。§§3.1–3.2/5.1–5.2、Figures 1–2/4。给出由现有码本聚类的免再训练路径，以及借可调大小码本训练的替代路径，分开实际码本利用率／perplexity、PSNR 与 rFID。有限视觉重构任务的码率代理不等真实熵编码传输量，聚类、导出、回归的费用仍在。

### [MiniCache：以近似方向表示相邻层历史](https://arxiv.org/html/2405.14366v1)

[原榜 New #694](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item694)，精确 `2405.14366v1`。§§3.1–4.3/5–6、Figures 3/5/6、Tables 1–2。针对若干较深相邻层的同一 token/同类 KV，合并方向、分开保存各层幅值及角度信息，差距大的对独存。重建方向是近似，不能当两层训练期共享 KV。LongBench 固定所测模型的任务差异和阈值表反映损失；吞吐对照改变可容纳 batch、受合成工作负载约束。恢复、例外容量和与量化搭配另验。Ch45 已区分改变模型产者和读者关系，具体离线/运行压缩仅报告。

### [EdgeShard：设备与层切点联合选择](https://arxiv.org/html/2405.14371v1)

[原榜 New #696](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item696)，精确 `2405.14371v1`。§§III–V。用设备速度、内存和链路传输估分段代价，再动态规划设备、分段和路径；优化单任务延迟与稳态吞吐的工作点不同。论文实测限定其网络变动和设备集合，10 Mbps 以上的趋势只对该受测系统，不由峰值算速推移动链路或任意模型表现。

### [CoMERA：张量秩与执行路径按训练共同优化](https://arxiv.org/html/2405.14377v1)

[原榜 New #698](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item698)，精确 `2405.14377v1`。§§3–5。训练期用多目标在表达与压缩间调整 tensor-train 秩；TTM embedding、乘法缩并路径和 CUDA Graph 是分别的执行优化。表中不同模型规模、精度、压缩目标和实际测时逐组读；不能用参数率代替峰值分配、质量或端到端时间。

### [PerLLM：按服务时间选边端与云端](https://arxiv.org/html/2405.14636v1)

[原榜 New #838](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item838)，精确 `2405.14636v1`。§§3.1–3.3/4，Table 1 和 Figures 2–5。按请求级服务时间约束在线选边缘或云端，再配置边缘资源，实测处理时间、吞吐和能耗趋势各异。它调度整体请求，EdgeShard 对模型做层分割；不把论文单租户工作点推为任意网络和输入的 SLA。

### [Modular norm：复合模块的更新尺度](https://arxiv.org/html/2405.14813v1)

[原榜 New #922](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item922)，精确 `2405.14813v1`。§§2.3–3.4/4、Figure 1。对模块给定 norm、敏感度和质量分配，按组合规则取得复合度量，再用相应归一化更新。作者在 OpenWebText、context 128、10k steps 的有限宽/深配置比较学习率迁移；保训练预算、同任务搜索及理论光滑的前提，不推广 transformer 其他尺度或任意 optimizer。

### [DMD2：移除回归对并将学生状态用于训练](https://arxiv.org/html/2405.14867v1)

[原榜 New #950](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item950)，精确 `2405.14867v1`。§§4.1–4.6/5。相对原 DMD 删除昂贵预配对 regression，fake score 使用更多更新跟上当前学生，引入访问真实数据的 GAN 目标，多步分支用学生自走状态训练。真假分类读头接在 fake denoiser 的瓶颈，仍与 score 估计承担不同的监督；作者的 ImageNet、COCO 任务和 SDXL 设置下，FID、人评与步数分别读，额外更新、real batch 和自走增加训练账，不能视回归普遍多余或四步保相同分布。Ch24 现有少步蒸馏分别处理真实参照、online fake-score 与学生状态支持，保本版实验只报告。

### [自定义梯度估计 v3：新增 ImageNet SGD 对照](https://arxiv.org/html/2405.05171v3)

[原榜 Replacement #1535](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new#item1535)，精确 `2405.05171v3`。对读[前版 2405.05171v2](https://arxiv.org/html/2405.05171v2)。v2 已有理论、重初始化/学习率调整、MNIST 及 ImageNet-ResNet50 Adam 实验。v3 §6.1/Tables 4–5 右侧增同一 ResNet50 的 ImageNet SGD 对照，比较 2-bit HTGE 与 STE，并保参数对齐和准确率两项；预训练起段共用，SGD 支路仍约有 1 个百分点验证准确率差。只限新增这个优化器/配置，不重评分或泛化为 STE 训练轨迹等价。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。只在相应材料到达后定点重开。

- SRC-TENCENT-HUNYUAN 延续用户对全源的停止。本日未打开，恢复须用户明确授权。
- SRC-ZAI 的本日研究目录无法由现代官网与当日 CDX 恢复。已核 CogVLM2 作者仓与中英制品、具名 ChatGLM3 #1235。其他该日机构论文需要可复查的同期目录或归属本日的精准技术正文，重开 §2 的相应行。
- SRC-BYTEDANCE-SEED 当前返回尾页比公布总量短。只缺实际未暴露的论文/博客和历史出版日期，不把这一差额计入本日候选。补同日归档目录或可校验的原 author timestamp 后重开该源在本日的部分。
- SRC-MINIMAX 各当前新闻段在 2024 年下半年或以后，历史通知入口 404、近档落 2025。需要 2024-05-24 的同期目录、明确日期的作者原件或官方发布记录，才重开本日机构技术范围。
- 特定已停止 Google OpenReview 仍停。任何确属本日且未能比较的同身份材料要取得当时公开原件并符合现有访问权限，才处理其日期或修订，当前结果不给新主张。

窗外项已按真实角色交接。OpenAI Python 1.30.3 发布在 05-24 16:05Z 以后、自属北京时间 05-25。DeepSeek v4 首次提交虽在本窗，后到 arXiv 公告和本日首次原仓 PDF 是同一修订。CogVLM2 下一次 main 变更 05-24T16:01:10Z 为下一窗，不倒灌当前量化工件。

## 6. 复核

复核者：/root/week_acceptance（独立非作者）

结论：通过

- 独立复算三份 05-24 cs 原榜的 955 New、126 Cross、590 Replacement，将较晚仍标 Friday 的 stat.ML 回放与 cs 对照。97 组表项与证据逐组核定链接，其中 69 New、3 Cross、20 Replacement 和 5 项机构、工程或正式交付事件。核定原榜位置、精确版本、北京时间，以及重要修订与重复材料的处置。
- 从精确原件复核首批和末批新增机制，并复查代表性旧版、负结果、域外排除。DSI 保留严格匹配、提出的保分布验证与线程池模拟三层边界，概率电路不混用 FPGA 与 ASIC 仿真，DMD2 分类头取用 fake denoiser，R1535 仅认新增 SGD 对照。机构证据检查原 PDF 更正、公开仓事件、Vertex 与 SDK 日期角色。
- 复用 /root 首批准入及两处 Books 的独立写前、实际写后记录，复读两处实盘段落、邻段与原件，核 Ch34/Ch45 索引不变。终验无待审或未处理的可执行项。第 5 节仅保有限重开条件。
- Books 实盘：Ch34 的 SimPO 从 0e1b89b0a03e… 到 0389027e59b6…，索引 4dd2a590e… 原样。/root 独立确认唯一段在相对 margin 开头及既有平局、hinge 之前，Eq4–6 和 Fig3/Table5 的条件均保持。Ch45 的 ZipCache 从 c5209dc8fa0e… 到 3adf990727d1…，索引 bc8b61d6… 原样。/root 独立核验唯一段在位宽小节，保持原 AlignedKV、其他先前增加的 CLA/LCKV 内容，并保 Eq7–9 的计数和近似探针范围。
- 机械检查：V3 校验通过；3 份 Markdown、11 个本地链接和 97 组候选/证据一一核对，Git worktree/index whitespace 检查通过。
