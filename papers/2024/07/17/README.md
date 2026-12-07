# Daily Research — 2024-07-17

**规范：** V3
**窗口：** 2024-07-16 ～ 2024-07-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:05:51+08:00

## 1. 结论

有 19 个经当窗归日和贡献筛选的唯一材料家族：18 项完成标准审阅，1 项因后版明确纠正相似度定义而加深了对应的核对。最值得保留的是两组不能混算的证据：FLUTE 说明低位权重要在**真实解包布局和相同执行条件**下才可能提速，LeanQuant 说明相同名义位宽下**校准误差分配**仍会改变质量；Spider2-V 要求以环境终态验收，FLAMe 则说明训练出的判分器即使可迁移，也不能继承目标评测的独立性。SmolLM 的语料技术披露以当日公开 PR 原稿归属，不按权重仓创建日或官网合并日移动结论。7 项已有 Books 覆盖、12 项仅报告，无书稿改动；来源限制与独立验收见 §5–6。

## 2. 来源覆盖

统计口径和入口停止位置见[当日来源记录](../_sources/daily-20240717/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) `pubDate` 转北京，07-10 → 07-17 18:00；止于第一条窗后。 | 已检查 | 无；仅公开订阅。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Newsroom](https://www.anthropic.com/news?subjects=alignment) 07-11、16、17 邻界；当日 Android 仅产品访问入口。 | 受阻 | 当日 Research 独立完整历史档未恢复。 |
| SRC-GOOGLE-AI | [Research 七月 7 行](https://research.google/blog/2024/07/)和 [DeepMind 选刊第 4 页](https://deepmind.google/research/publications/page/4/) 的 07-16 行；Science 暂缓、推理期刊同族不重列；FLAMe、线性 ICL 以当日 arXiv 原稿入选。 | 已检查 | DeepMind 所见为选刊，不代表内部或所有目录。 |
| SRC-META-AI | [Blog 第 9 页](https://ai.meta.com/blog/?page=9) 06-20 → 07-23；[论文入口](https://ai.meta.com/research/publications/)及 FAIR/LLM 官方域首屏补检。 | 受阻 | 未恢复 07-16 Research 目录。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) `pubDate`，06-07 → 08-08；止于第一条窗后。 | 已检查 | 无；仅公开订阅。 |
| SRC-DEEPSEEK | [发布日志](https://api-docs.deepseek.com/updates/) 06-28 → 07-24；官方研究与仓库首页加本日主题点查。 | 已检查 | 仅日志和可见原件，不推断全 Git 历史。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog) 07-10 → 07-31，[官方 GitHub 组织](https://github.com/MoonshotAI)及官方域本日主题补检。 | 已检查 | 仅可见日志和具名入口。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源和不可分交叉路线，本日没有调用。 | 受阻 | 仅在用户明确恢复后重开，不判无发布。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和[发布说明](https://docs.z.ai/release-notes/new-released)，现有时间下界晚于本窗；官方域查当日机制。 | 受阻 | 没有目标日研究档，查询不证明缺席。 |
| SRC-BYTEDANCE-SEED | [2024 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)及技术 Blog 的 US/CN 页，到末页 `has_more=false`；可见 US 论文 07-10 → 07-29。 | 受阻 | CN 论文返回空；US 及 Blog 可见行数与声明总量不一致。 |
| SRC-BAIDU-ERNIE | [千帆更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 07-15 → 07-16 → 07-18，07-16 只指明定制服务列表 API 名称更新；[ERNIE Blog](https://ernie.baidu.com/blog/zh/)及官网域点查。 | 受阻 | 平台日志已核；当日研究目录未恢复。 |
| SRC-XIAOMI-MIMO | [小米官方季度披露 §AI](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首发为 2025-04。 | 不适用 | 该注册项目尚未发布。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)技术首页与 [Agent Tech](https://agent.minimax.io/docs/techblog) 当前覆盖更晚，官方域限当日模型、训练和运行主题首屏。 | 受阻 | 未恢复目标日技术历史档。 |
| SRC-ARXIV | [当日合并 CS 原榜](https://web.archive.org/web/20240716025520id_/https://arxiv.org/list/cs/new)及逐类主题切片；690 New、88 Cross、480 Replacement 是未作主题筛选的原始行，不当作逐项队列。 | 已检查 | 范围是约定 12 类主题；暂停内容及宽表无全量召回声明。 |
| 表外：[SmolLM 作者公开 PR](https://github.com/huggingface/blog/pull/2217) | 只核当日初始原稿、版本界线及作者模型/数据记录；没有扫描 HF 固定来源。 | 已检查 | 技术披露已确认，权重/数据的历史可访问时刻未证。 |
| 表外：[RSS 2024 具名 VLMPC](https://roboticsproceedings.org/rss20/p106.pdf) | 只核 (15–19) July 会期与题名/作者身份；报告用当日 arXiv v1，不开启整场会议来源。 | 已检查 | 会期日期不是该论文的更早正文公开日期。 |
| SRC-OPENREVIEW | 继续暂停指定对象；未触发其他本日 OpenReview 批次。 | 未触发 | 暂停项不归入覆盖。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Self-Consuming Generative Models with Curated Data](https://arxiv.org/html/2407.09499v1) | 2024-07-16 | 自消费环的偏好选择改变训练分布，不只改变合成样本比例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定理要求理想重训和特定选择模型，不扩展生产自训练结论。 |
| [Diversifying Expert Knowledge for Task-Agnostic Pruning](https://arxiv.org/html/2407.09590v1) | 2024-07-16 | 按专家冗余缩减常驻库，并成对改变 gate；2 + 1 + 2 = 5 | 深入完成 | 仅报告：后版明确调整相似度描述，不采用 v1 的阈值或具体相似度结论。 |
| [Diagnosing and Re-learning](https://arxiv.org/html/2407.09705v1) | 2024-07-16 | 分辨弱模态信息不足与模态训练失衡，按可分性差软重置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可分性是分类代理，未辨识生成模型实际模态贡献。 |
| [Multi-Token Joint Speculative Decoding](https://arxiv.org/html/2407.09722v1) | 2024-07-16 | 联合概率前缀可用更宽松的接受目标交换速度和输出分布；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#允许改变分布之后质量仲裁不是透明加速)。 |
| [VLMPC](https://arxiv.org/html/2407.09829v1) | 2024-07-16 | VLM 给出采样与代价先验，动作条件视频预测和真实观测重规划承担不同职责；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干) 的候选、验证及真实反馈闭环。 |
| [Hydra](https://arxiv.org/pdf/2407.09941v1) | 2024-07-16 | 双向 SSM 可拆成两次移位扫描与独立对角，不必做两个全参数模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定非因果 encoder，不改写逐 token 推理的状态结论。 |
| [Fine-grained Analysis of In-context Linear Estimation](https://arxiv.org/html/2407.10005v1) | 2024-07-16 | 相关示例下单层估计器等价条件及跨位置加权反例改变归因；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限合成线性任务，不升格为 `WORLDVIEW-LLM-INTELLIGENCE` 的一般性机制。 |
| [LeanQuant](https://arxiv.org/html/2407.10032v1) | 2024-07-16 | 用逆 Hessian 对角敏感度学码本，在相同非均匀表示下比较质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化算法必须区分选择误差度量与忠实执行更新轨迹)。 |
| [Curriculum Learning for Small Code Language Models](https://arxiv.org/html/2407.10194v1) | 2024-07-16 | 固定迭代预算下执行与补全得益不同，单向难度递增可以退化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#从解答拆出-curriculum难度仍是待校准代理)。 |
| [Proteus](https://arxiv.org/html/2407.10366v1) | 2024-07-16 | 没有教师训练集时，代理数据上的多层表示监督改变蒸馏可达边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ImageNet/DINOv2 等视觉读出边界，不主张任意域迁移。 |
| [SOFA](https://arxiv.org/html/2407.10416v1) | 2024-07-16 | 早期稀疏预测、区块筛选与在线归一化共享布局，分阶段节约不能直接相加；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-必须联合逻辑稀疏tensor-lifetime-与硬件数据流)。 |
| [LiteFocus](https://arxiv.org/html/2407.10468v1) | 2024-07-16 | 频率结构给稀疏注意力候选，跨频预算的边际收益随音频长度变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单音频模型、训练长度及局部块，不能推导实时流式生成。 |
| [AccDiffusion](https://arxiv.org/html/2407.10738v1) | 2024-07-16 | 同一全局 prompt 在各 patch 重申对象，局部条件与全局信息分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对象重复读出以定性证据为主，未给泛化控制。 |
| [FLAMe](https://arxiv.org/html/2407.10817v1) | 2024-07-16 | 通用评审训练与针对特定评审集的再配比有不同独立性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：RewardBench 直接用于尾部选权，没有独立目标集可证明普适样本效率。 |
| [Spider2-V](https://arxiv.org/html/2407.10956v1) | 2024-07-16 | 同起点可执行环境与任务专用终态检测，暴露混合操作和远端工作区边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#基础设施-agent-要验证持久状态恢复与累积修改)。 |
| [FLUTE](https://arxiv.org/html/2407.10960v1) | 2024-07-16 | 把 3-bit LUT 格式的重排与查表带宽移进离线布局及融合内核；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)。 |
| [Q-Sparse](https://arxiv.org/html/2407.10969v1) | 2024-07-16 | 训练时适配 top-k 激活，定量分开总参数与激活参数的质量曲线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：最优点是活跃参数代价代理，尚未给出等质量部署闭环。 |
| [Make-An-Agent](https://arxiv.org/html/2407.10973v1) | 2024-07-16 | 从轨迹生成可运行策略权重，改变下游适配发生的位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：策略空间、硬件与预训练 checkpoint 库是前置条件，不证明开放世界迁移。 |
| [SmolLM 作者 PR 初稿](https://raw.githubusercontent.com/huggingface/blog/d2d674b66c23042ddf8723844332493a431a2619/smollm.md) | 2024-07-16 | 语料按主题、种子与读者群构造，并用早期学习曲线选不同过滤阈值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原作者披露有可用对照，但没有完整混合因素分解与部署能耗证据。 |

## 4. 证据与知识整合

### [Self-Consuming Generative Models with Curated Data](https://arxiv.org/html/2407.09499v1)

v1 §§2.1–2.2 把每代从模型抽样、通过带固定 reward 的 K 选一、再理想拟合被选分布写成更新。纯自训练在 reward 上界和初代在其近邻有正质量等条件下，会把质量推向该 reward 的顶端；混入固定真实参照的漂移界还要求混合量和正则假设，不能把“有一点真实数据”理解为无条件稳定。§4 的高斯/两月牙与 CIFAR-10 验证曲线说明有偏好方向时也会放大有偏 reward；它们不是大语言模型的验证。保留在报告，不为线上筛选器提供通用稳定阈值。

### [Diversifying Expert Knowledge for Task-Agnostic Pruning](https://arxiv.org/html/2407.09590v1)

原 §3/§4 对 Mixtral-8x7B、8x22B 缩减每层常驻专家，检查保留的知识与合并的路由；仍是 top-2 激活，不能从参数减少推出 token 计算量同比下降。作者的四张 A100 80GB、128 个 C4 校准样本对照，禁用各基线的任务微调；Table 4 中不合并 gate 的消融退化，而部分引入数据的相似度设置也降低成绩。后续 [v4 §3.3](https://arxiv.org/html/2407.09590v4) 将专家相似度测量作为明确修订点；本报告不把 v1 的 CKA 分析表、实际剪枝配对所用 MSE 和后来方法混为一谈，不采用旧值作为可剪阈值，也没有核准在线 kernel、并发或专家负载。只保留「合并还改变 router，校准不能替普遍可替代性」的当次对照。

### [Diagnosing and Re-learning](https://arxiv.org/html/2407.09705v1)

v1 §3 用训练和验证的单模态簇可分性差异估计过训，再软重置单模态 encoder，使已占优分支暂时退让而非单纯放大弱模态梯度。§4.6/Table 4 给 CREMA-D 音频加白噪声，两类调制方法都退化，提出方法退化较小；§§4.4–4.5 还换过融合结构和三模态数据。它区分「当前学得差」与「源模态几乎无标签信息」，但人为噪声和分类簇判据不等于真实模态缺失或生成系统的语义权重控制。

### [Multi-Token Joint Speculative Decoding](https://arxiv.org/html/2407.09722v1)

v1 §3.2 用 draft beam 找联合概率较高的串；target 为该串并行算各前缀的累计似然，取超过固定比率阈值的**最长**前缀，丢弃剩余尾缀，再由 target 发出保底 token。前缀门可跳过局部低概率，目标不同于经典逐 token 接受／余量采样；beam、验证、丢弃、保底都占预算。§5 Table 2 以同一实现框架的 OPT-125M/13B、Llama-68M/Llama-2-13B，三数据集、每输入最多 128 token、四次重复；作者平均为普通 speculative 的 1.49×，不是精确同分布的加速，SpecInfer 在其设备 OOM 也不是同资源速度对照。更多 beam 的边际收益递减，阈值到 1 退回目标单 token greedy；低自生成 PPL 不等所有下游质量，未披露生产并发/SLO。[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#允许改变分布之后质量仲裁不是透明加速) 已将主动改变接受规则的目标和 classic exactness 分开验收。

### [VLMPC](https://arxiv.org/html/2407.09829v1)

v1 §III 用 GPT-4V/Qwen-VL 从真实观测提出对象和子目标，据此偏置短动作序列采样；DMVFN-Act 预测候选视频，按像素代价与 VLM 定位的子目标/干扰物代价评分；只执行第一个动作，重新观察后再规划。§IV 的 UR5 单相机、四任务各 30 次；擦水图目标 36.67%、语言目标 23.33%，对应平均时长 289.3/331.9 s，像素-only 在图目标擦水和放香蕉均为 0。视频预测器有三个数据子集预训练及本环境 20 条适配轨迹；预测与动作失配、逐步 VLM 调用成本和困难任务低成功率限制泛化。不是实时或安全控制认证。[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干) 已要求模型给出提议、可执行性验证并由真实反馈闭环，不另立 owner。

### [Hydra](https://arxiv.org/pdf/2407.09941v1)

HTML 精确链接没有可读的正常正文，采用 v1 PDF。§3.3/Proposition 3.2 的严格下三角用向前半可分扫描右移一位；严格上三角用反向扫描同样移位后翻回；输入相关的对角单算，避免两条扫描在当前位置的直接项互相束缚。§4.1.2 Table 3 同 12 层、约 69–70M 的 Add/Concat/Quasi，GLUE 为 80.6/81.1/81.7，Concat 为匹配参数改变隐藏维度；较大模型 Table 4 对 BERT 也改变深度。证明解释双向混合器的结构，不代表双向 encoder 有自回归因果缓存或长服务实时延迟优势。

### [Fine-grained Analysis of In-context Linear Estimation](https://arxiv.org/html/2407.10005v1)

v1 §2/Proposition 1、§§3.1–3.2 的一层线性注意力和一层 H3，在指定线性回归训练目标下共享一步预条件更新的最优风险解释。改变任务和示例特征的相关性会改变有效样本量，低秩风险受协方差谱约束；§4/Figs. 2–4 用 d=20 合成数据扫相关强度，位置变化或同模型跨长度共享时 H3 卷积还能学示例权重，使单长度等价不再意味着处处相同。它不是对真实检索语料、深层非线性 LLM、任意 Transformer 或任意 LoRA 的算法识别。

### [LeanQuant](https://arxiv.org/html/2407.10032v1)

v1 §§3.1–3.3 给局部二次重构误差，按逆 Hessian 对角的倒数幂给量化残差加权，先拟合非均匀码本，再逐列更新；这不同于「离群权重幅值大就多留精度」。§4 Table 4 比较同位宽/同有效 BPW 的非均匀未加权网格（p=0）与加权版本，支持局部校准质量；p 是调参，不是普适二阶常数。Table 5 是 V100 32GB 的 HF Transformers/PyTorch profiler，LLaMA-2-7B 解码 128 token 的 CUDA 时间 FP16 4.872 s vs 3-bit 1.553 s，另记 VRAM；并发、请求分布与 SLO 未披露，13B FP16 OOM 不是可在同卡计算速度比的基线。质量和执行是两条证据，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化算法必须区分选择误差度量与忠实执行更新轨迹) 已保留误差预算和更新轨迹的双重核对。

### [Curriculum Learning for Small Code Language Models](https://arxiv.org/html/2407.10194v1)

v1 §§3–7 Tables 2、4–8：约 1M GPT、同 batch 64、120k steps，按组合难度指标分三档；混合课程执行准确率 74.58% → 79.23%，严格顺序为 62.56%，token 补全混合从 81.23% 到 81.13%。7B CodeLlama 在同一体系微调的执行结果 81.29% → 85.18%；档位采样频率与训练顺序共同变化，并报告选择出的日程，不能归因于纯时间排序或外推生产代码。[Ch27](../../../../books/part-04-training-system/27-data.md#从解答拆出-curriculum难度仍是待校准代理) 已区分难度代理和独立能力检查。

### [Proteus](https://arxiv.org/html/2407.10366v1)

v1 §§2–4 使用 ImageNet-1K 约 120 万代理图，教师的 token/patch/feature 监督替代仅对任务分类 logits 做蒸馏；§4.1 对 ViT-S/14、DINOv2-B、300 epoch 变更监督组合，区分标签分布偏置与教师表示转移。大尺度 ViT-L 使用已有 DINOv2-g 教师，ImageNet 线性读出比原 DINOv2-L 仍低 0.1 点，分割线性与全量微调结果也不是同一能力。训练资料少指新学生的代理数据，不包括构造教师的成本；不等价于复现所有教师能力或对任意数据成立。

### [SOFA](https://arxiv.org/html/2407.10416v1)

v1 §§III–V 用 DLZS 低开销预测候选、分段 SADS 排序、SU-FA 用上游次序减少在线更新和不需要的 K/V 搬运。§V-B 在损失阈值约束下把乘法/排序/归一化与朴素分段基准作算术开销消融，过小 k 仍会筛掉重要对。§V-A/C/D 的原型评估基于综合与仿真，A100 功耗另测、能效依赖允许的质量损失和硬件归一口径；不能把 accelerator 对比读作线上 LLM tokens/s。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-必须联合逻辑稀疏tensor-lifetime-与硬件数据流) 已覆盖稀疏选择、tensor 生存期与消费布局为何必须一起核算。

### [LiteFocus](https://arxiv.org/html/2407.10468v1)

v1 §§3.3–4，单 A6000、AudioLDM2-full、200 diffusion steps、AudioCaps 4,845 条，在指定 UNet block 以同频 K/V 加 10% 全局随机补偿。Table 1 对原 inference 同模型，80s 取得 1.99×、FAD 7.74→6.56；10s 仅 1.02×且 FAD 2.89→4.17。Table 3 同频-only 对 10s/20s 退化更大，但 80s 的 FAD 等指标并非必须添跨频才更好；不能把补偿容量当固定改善，更没有首包、在线抖动或任意时长测量。

### [AccDiffusion](https://arxiv.org/html/2407.10738v1)

v1 §§3.2–3.4/§4.4 从 SDXL 低分辨率跨注意力派生每 patch 的文本子集，而在跨窗口采样维持全局结构；完全去 prompt 可抑制重复但会掉细节。4096² 消融主要用图示判断小物体重复，因为 FID/CLIP 不直接标识重复数；默认 DemoFusion 仍有逐级放大和邻块去噪时间，误注意力掩码也可能删去真实对象。保留具体条件和反例，不把可见图例外推到所有高分辨率或其他模型。

### [FLAMe](https://arxiv.org/html/2407.10817v1)

v1 §§3–5 用不同公开项目的人工判分重构多任务评审数据；§5.1 原作者区分 held-in／held-out，不能从任务标签外推逐样本或数据生成链已无泄漏。§4.3 因目标无开发集，直接用 RewardBench 变化给各来源的尾部补训选混合权，同轮 5,000 steps 的优化混合和初期基线迹线支持较快到达该工作点；5k 87.0 对普通 FLAMe 末期 86.0 是目标选择参与了评估，不是独立泛化收益。§6.2 另以同批生成候选重排报告 HumanEval，CodeGen-16B 的 top-1 21.2→31.1，oracle 46.9；不同生成模型/判分器组合不等价，也不能给人类或部署验收签字。

### [Spider2-V](https://arxiv.org/html/2407.10956v1)

v1 §§2–4 先从 VM snapshot 和任务配置恢复初态，再对输出文件、应用/外部服务状态做任务级布尔检查；494 个实例并不代表 494 套彼此独立的初始化/判分实现，论文列 170 个初始配置、151 个评估脚本。§4 Tables 3–4 的顶尖整体 14.0% 不等上线率，GPT-4o 分层涉及 15.6%（无外部账号）对 10.6%（有账号），任务类型和难度有混杂；这是可执行数据工作流的局部失败证据，不是远端权限本身的因果效应或安全授权。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#基础设施-agent-要验证持久状态恢复与累积修改) 已要求最终状态、清理与恢复独立证明。

### [FLUTE](https://arxiv.org/html/2407.10960v1)

v1 §§3–4 将静态 weight index 重排为 MMA 消费布局，3-bit 拆 1-bit 与 2-bit bit-slice 向量加载并合并；共享存储的成对 LUT 减少访问指令，同时复制缓解 bank 冲突，代价是码本和片上占用。§4.1 A100/A6000 合成 8B/70B 矩阵、Group=128、小批 kernel 的 2–4× 不等于线上吞吐。§4.2 Table 1 的 GPT-Fast 不使用 CUDA Graph，batch 1、prompt 长 1：A100 上 LLaMA-3-8B 从原文表列的未量化 16-bit 90.2 token/s 到 3-bit group 128 的 133.5，WikiText2/C4 PPL 从 6.1/9.2 到 7.5/11.7，实际约 3.13 bits/param。70B 单卡原全精度 OOM，只能比较同资源多卡项或分别披露可容纳配置；vLLM 另为单批延迟。精确输出长度、运行时并发/SLO 未绑定到这行；[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) 已明确位宽、布局、反量化和端到端预算不能互相代替。

### [Q-Sparse](https://arxiv.org/html/2407.10969v1)

v1 §2 训练前向保留幅值最大的激活，STE 让被 mask 的方向仍可收到梯度；§3 同 RedPajama 条件 300M–7B 拟合 loss，按活跃参数数目折算推理成本。§4 Table 3 的 Qwen/Mistral 稀疏适配在一些任务接近、也有精度下降；§3.6 的 45.58% 是拟合代理的最优点，不是 GPU 最优稀疏率。Top-k 选择、索引搬运、非结构化 kernel、权重驻留与 KV 必须另算；不能从 1.58-bit 兼容或 FLOPs 预算表断言 tokens/s、节能或可替代量化部署。

### [Make-An-Agent](https://arxiv.org/html/2407.10973v1)

v1 §§3–4 将历史策略压为权重 latent，把早期轨迹与成功后状态的表示对齐，再以轨迹生成可解码的策略权重。MetaWorld 10 个见过/8 个未见任务、同类测试轨迹提供给多任务 IL/RL 与 meta-learning 基线；比较包括 best 与 top-5，不能当一次盲生成必成功。RoboSuite 的形状变化需要重训 autoencoder/微调生成器，实机是用仿真条件及已有适配模块的四足实验；每任务约 30 GPU 小时收集 SAC checkpoint 这一前置成本远非免费。只作策略适配接口的例子，不把生成候选当物理安全判断。

### [SmolLM 作者 PR 初稿](https://raw.githubusercontent.com/huggingface/blog/d2d674b66c23042ddf8723844332493a431a2619/smollm.md)

从 [23:23 北京时间开启的公开 PR](https://github.com/huggingface/blog/pull/2217) 取初始 immutable 版本。`Generation Style` 比较 1.8B 模型、8B 训练 token、每组两个 seed；有的合成集只生成 2B unique tokens 后重复四轮，训练 token 同量不等生成、多样性或成本同量。同种 web prompt 改读者层，初中面向的生成数据在若干任务较强而非 MMLU 全胜；换更大生成教师没有一致增益。`Stack-Edu-Python` 用相同思路在 40B Python tokens 中经评分阈值 4 留 4B，比较阈值 3 和未过滤数据，12B 训练 token 的 16% pass@1 仅为作者该代码对照；与三种模型总体 benchmark 不足以单变量归因。当前博客的整机、权重和端侧延迟不作为当窗实测结果。语料筛选与学习进展有可保留的受限证据，不制定普适阈值或宣称跨任务胜出。

## 5. 缺口与下一步

本窗终态保留项：Anthropic Research、Meta Publications、Z.ai Research、ERNIE 技术档和 MiniMax 技术档未恢复 07-16 历史切片；Seed API 的 US/CN 行数缺口仍在。不用于正面证据、Books 或无遗漏断言。只在取得相应官方该日列表、完整分页快照或具名/有日期的作者原件时重开对应来源，并核具体当窗事件。SmolLM 权重/数据仅在有当时公网可见记录时重开 artifact 日期，技术稿不重复。暂停的对象和科学分支保持原状。

窗外且不阻塞：OpenAI Prover-Verifier Games 的 RSS 明确为北京时间 07-17，交对应 Daily；SmolLM PR 的 07-17 合并没有为本稿的语料命题增加独立对照，不重复计分。更晚 ACL 对 expert similarity 的修订另按真实发布日解释，不通过本窗迁移。

## 6. 复核

复核者：主审（非 `jul17` 作者）

结论：通过

核查 14 个每日源、主题停点和 19 个家族的逐项归日、准入、证据强度及 Books 处置。SmolLM 取有原始技术正文的公开 PR，不用仓库创建或主支合并替代该事件；定点核低秩 FFN 同族短稿、FA3 v2 实质性、MoE 相似度的后续纠错，保留范围/分布/模型的反侧。其余排除按已获技术披露、领域性 benchmark、产品入口及会议排期分层抽核；不从宽榜推出全量审阅。检查 Ch26、Ch27、Ch48、Ch49、Ch66 的命题与引用锚点，不将低位 kernel、候选截断或训练评委的结果外推为通用服务结论。无书稿写入。

V3、内部引用和 diff 范围/空白检查通过；未暂存、提交或推送。
