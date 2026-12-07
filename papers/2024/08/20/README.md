# Daily Research — 2024-08-20

**规范：** V3
**窗口：** 2024-08-19 ～ 2024-08-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:08:36+08:00

## 1. 结论

今天有两个值得长期保留的接口变化。训练调度不一定保证同一组资源：Rubick 以用户原计划和原请求资源所能达到的训练吞吐为下限，再找可行的替代计划。视觉生成也不一定先训练 VQ codec：Jpeg-LM 直接预测已有的压缩码流，省了 learned codec，却要另验字节流能否解码、序列成本是否可接受。两项分别写入 Ch63 和 Ch23。

推理证据要按职责读：Token Recycling 继承的表只提出候选，不参与 target 的提交决定；ABQ-LLM 的位宽组合在支持的设备上能映射到二值矩阵操作，但不同精度的内核快慢不等于同质量、同负载的部署收益。Tokenizer 研究也提醒：同一字符串的多路径概率和多选题答案排序是两种对象。

arXiv 原榜三栏展示量是 260 New、39 Cross、214 Replacement，非候选数。限定主题初筛、查重后，22 个材料家族完成本窗相应深度的证据处置（含两项重要修订和一项已关闭的 API 兼容事件）；两章写入，另有三项按要采用的核心判断确认已有覆盖。未复现实验或核验生产性能；来源范围与已隔离事项见 §2、§5，日级独立复核另记 §6。

## 2. 来源覆盖

入口、日期口径与排除样本见[本日发现记录](../_sources/daily-20240820/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方新闻 RSS](https://openai.com/news/rss.xml)按原时间转北京时间；08-16 → 08-20，后者 GPT-4o fine-tuning，不迁回本日 | 已检查 | 无本窗同主题事件；限 RSS 可见记录 |
| SRC-ANTHROPIC | [研究组发布](https://www.anthropic.com/research/team/interpretability)及 [API 日志目标节](https://platform.claude.com/docs/en/release-notes/overview#august-19-2024)，后者 08-14 → 19 → 22；核 07-15 beta 前项 | 已检查 | API 行为以官方日期为据，未披露精确切换时刻 |
| SRC-GOOGLE-AI | [Google Research 2024-08](https://research.google/blog/2024/08/)模型/系统 08-16 → 08-21；[DeepMind News p9](https://deepmind.google/blog/page/9/)八月切片及 Research Publications 目标日期补检 | 已检查 | 只覆盖可见目录与四主题定点，不把检索结果当完整论文史 |
| SRC-META-AI | [FAIR Publications p13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)目标位置 08-16 → 08-20，中间无同日记录 | 已检查 | 按目录的标签日期，不拿目录转载重新归属 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)的 08-09 Qwen2-Audio → 08-29 Qwen2-VL | 已检查 | 无本窗同主题事件 |
| SRC-DEEPSEEK | [官方 API changelog](https://api-docs.deepseek.com/updates/) 08-02 context caching → 09-05 V2.5；定点核[发布](https://www.deepseek.com/en/news/deepseek-v2-5/) | 已检查 | 无本窗同主题事件 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 08-07 → 09-02；[平台日志](https://platform.kimi.com/blog/posts/changelog) 07-31 → 08-28；官方组织作具名模型补检 | 已检查 | 无本窗同主题事件；不以仓库创建时间代替模型发布 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不获取、不补搜、不绕道恢复与之不可分割内容 | 受阻 | 用户限定非本次覆盖，不表示入口当时不存在 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首屏及 [GLM-4](https://github.com/zai-org/GLM-4)、[LongWriter](https://github.com/THUDM/LongWriter)、[新闻 p3](https://www.zhipuai.cn/zh/news?page=3)定点。08-19 命中合作稿，未给模型或系统增量 | 受阻 | Research 首屏不覆盖 2024 年；无法复原目标日研究页 |
| SRC-BYTEDANCE-SEED | [公开论文目录](https://seed.bytedance.com/en/public_papers)的 2024 过滤、`page_token=0/20/40`，定点核相关项目 07-29 到 09-13；博客分页与[模型技术发布](https://seed.bytedance.com/en/seed_model_portfolio)按日期补检 | 受阻 | 英文论文可见 47/52；不足以复原当日论文和博客目录 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)与[千帆 2024-08 平台更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 08-16 → 19 → 20，检查 19 日 Go SDK 覆盖已有 API | 已检查 | 未披露底层训练或推理机制改变；不收录 SDK 表面积为算法增量 |
| SRC-XIAOMI-MIMO | [MiMo 官方 Paper/Blog](https://mimo.xiaomi.com/)与[项目发布史](https://github.com/XiaomiMiMo/MiMo)的首批 MiMo 系列为 2025 年 | 不适用 | 仅 MiMo 来源未到历史窗口，不泛化到小米全部研究 |
| SRC-MINIMAX | [中英技术博客](https://www.minimax.io/blog)与[官方中文目录](https://www.minimaxi.com/blog)；旧型号/视频具名补检止于 [08-31 Video-01](https://www.minimax.io/news/video-01)、[同日活动说明](https://www.minimax.io/news/3-billion-interactions) | 受阻 | 官方技术博客暂未复原 2024-08-19 日档，专名匹配不代表整体覆盖 |
| SRC-ARXIV | [当日 CS 官方原榜存档](https://web.archive.org/web/20240819022037id_/https://arxiv.org/list/cs/new)，核 12 类的限定主题、相关标题及 Replacement 的具体变化；发生在纽约前一公告晚间的公告在本窗 | 已检查 | 原榜不是全学科召回；范围异常和保留项见 §5 |
| SRC-MLSYS | Rubick 具名触发：比对[正式会议原件](https://proceedings.mlsys.org/paper_files/paper/2025/file/270339c997293ca2988c62f4308e389f-Paper-Conference.pdf)，仅确认 2025 收录，不作为 2024 新材料 | 已检查 | 不查其他会议论文 |
| SRC-OPENREVIEW | 指定对象及其替代路径保持暂停；本窗未触发其他必要 OpenReview 原件 | 未触发 | 无，不以替代渠道填暂停边界 |
| 表外：[Salesforce xGen-MM](https://www.salesforceairesearch.com/opensource/xGen-MM/index.html) | 官方发布段 05-07 v1.0 权重、07-24 MINT-1T、08-19 v1.5 与同日新报告；同家族归并 | 已检查 | 不复核后来代码或后续版本 |

未扫描每周入口；其余按需入口无必须处理的在窗变更或所需材料。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Rubick: Exploiting Job Reconfigurability for Deep Learning Cluster Scheduling](https://arxiv.org/html/2408.08586v1) | 2024-08-19 | 原计划吞吐作为可行资源分配下限；3 + 2 + 2 = 7 | 深入完成 | 整合 `PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#从固定-job-shape-到-elastic-configuration-portfolio) |
| [JPEG-LM: LLMs as Image Generators with Canonical Codec Representations](https://arxiv.org/html/2408.08459v1) | 2024-08-19 | 让成熟 codec 的码流成为模型的生成目标；2 + 2 + 2 = 6（具体表示接口缺口深入） | 深入完成 | 整合 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#量化单位预测符号与实际码费) |
| [Turning Trash into Treasure: Accelerating Inference of Large Language Models with Token Recycling](https://arxiv.org/html/2408.08696v1) | 2024-08-19 | verifier 历史的 top-k token 作受限草稿状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#历史-logits-与-n-gram-cache-只能提出候选) |
| [ABQ-LLM: Arbitrary-Bit Quantized Inference Acceleration for Large Language Models](https://arxiv.org/html/2408.08554v1) | 2024-08-19 | 位平面布局让非原生精度组合有执行路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的 b1 BMMA 部分积和位权还原 |
| [Where is the signal in tokenization space?](https://arxiv.org/pdf/2408.08541v1) | 2024-08-19 | 一般 AR 下路径聚合复杂度及排序对照；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖 `MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事) 的事件与路径分离；多选实验留报告 |
| [xGen-MM (BLIP-3): A Family of Open Large Multimodal Models](https://arxiv.org/html/2408.08872v1) | 2024-08-19 | 比较同一 VL 接口的 token 数、图像切片和训练配方；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TurboEdit: Instant text-based image editing](https://arxiv.org/html/2408.08332v1) | 2024-08-19 | 反演持久状态把初次反演与单次编辑成本分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering](https://arxiv.org/html/2408.08444v1) | 2024-08-19 | 离线答案 likelihood 提供检索训练标签，不等证据真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Beyond Uniform Query Distribution: Key-Driven Grouped Query Attention](https://arxiv.org/html/2408.08454v1) | 2024-08-19 | 改变 query→KV 头分组，并发现模型尺寸反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Context-Aware Assistant Selection for Improved Inference Acceleration with Large Language Models](https://arxiv.org/html/2408.08470v1) | 2024-08-19 | 按输入/开销选 draft 或原 AR，不更换目标模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SelectLLM: Query-Aware Efficient Selection Algorithm for Large Language Models](https://arxiv.org/html/2408.08545v1) | 2024-08-19 | 减少实际参与投票的模型，检验选择器和投票预算的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [A Mechanistic Interpretation of Syllogistic Reasoning in Auto-Regressive Language Models](https://arxiv.org/html/2408.08590v1) | 2024-08-19 | 可迁移的局部 circuit 在信念冲突输入下失去充分性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LLMs Are Biased Towards Output Formats! Systematically Evaluating and Mitigating Output Format Bias of LLMs](https://arxiv.org/html/2408.08656v1) | 2024-08-19 | 将格式可消费性同内容正确性分测；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Mean Field Ansatz for Zero-Shot Weight Transfer](https://arxiv.org/html/2408.08681v1) | 2024-08-19 | 宽度迁移保留依赖坐标，而非独立采所有 scalar；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [The Fellowship of the LLMs: Multi-Agent Workflows for Synthetic Preference Optimization Dataset Generation](https://arxiv.org/html/2408.08688v1) | 2024-08-19 | 人类一致性与合成标签胜率需独立验证，模型家族会混杂；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Lower Layer Matters: Alleviating Hallucination via Multi-Layer Fusion Contrastive Decoding with Truthfulness Refocused](https://arxiv.org/html/2408.08769v1) | 2024-08-19 | 对照跨层分数和额外条件打分对候选排序的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Evaluating the Evaluator: Measuring LLMs' Adherence to Task Evaluation Instructions](https://arxiv.org/html/2408.08781v1) | 2024-08-19 | rubric 干预和不提示基线区分部分评价信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [PFDiff: Training-free Acceleration of Diffusion Models through the Gradient Guidance of Past and Future](https://arxiv.org/html/2408.08822v1) | 2024-08-19 | 在既有 solver 的采样预算内复用跨步预测，观察低 NFE 反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Visual Agents as Fast and Slow Thinkers](https://arxiv.org/html/2408.08862v1) | 2024-08-19 | 视觉问答有快慢路径并验证错误路由代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Ada-KV: Optimizing KV Cache Eviction by Adaptive Budget Allocation for Efficient LLM Inference](https://arxiv.org/html/2407.11550v3) | 2024-08-19 | v3 重要修订：明示变长 KV 的展平布局及计算接口；不重复评分 | 深入完成 | 仅报告 |
| [DopQ-ViT: Towards Distribution-Friendly and Outlier-Aware Post-Training Quantization for Vision Transformers](https://arxiv.org/html/2408.03291v2) | 2024-08-19 | v2 重要修订：以直接中位数代替邻域搜索选层级 scale；不重复评分 | 深入完成 | 仅报告 |
| [Claude Sonnet 3.5 outputs of 8,192 tokens — GA](https://platform.claude.com/docs/en/release-notes/overview#august-19-2024) | 2024-08-19 | 旧 beta 能力退出 opt-in header；1 + 1 + 1 = 3 | 已关闭 | 仅报告 |

## 4. 证据与知识整合

### [Rubick: Exploiting Job Reconfigurability for Deep Learning Cluster Scheduling](https://arxiv.org/html/2408.08586v1)

§5.1–5.2、Alg.1：固定资源请求在执行计划也固定时是直观的保障，但 DP/TP/PP、ZeRO/Offload 让同一训练进度有不同资源组合。保持全局 batch，以用户原计划和资源给出的预计吞吐为下限，在显存和切分可行的组合中找逐维不超过原请求的需求向量；不存在就留原计划。保障类的需求先满足，余量再按模型估计的边际吞吐分配。这是启发式，不是全局最优，也不等于承诺某个完成时刻。§6、§7.1–7.3：Kubernetes/Kubeflow 原型通过 checkpoint 与重启改配；64 张 A800、406 个经抽样和改造的作业，作者在 Base trace 的平均 JCT 0.96h、Synergy 3.10h；Sia 以 time-to-accuracy 为目标，且公开实现对 TP/PP 的覆盖不同。未见配置的最大预测误差可到 10.4%，作业重配置报告平均 78s；不能拿短程 loss 随机种子对照推出端到端训练等价。没有复制生产集群条件。§5 的进度下限、可行性与退路已进入 Ch63；原固定计划与 generic portfolio 保留。

### [JPEG-LM: LLMs as Image Generators with Canonical Codec Representations](https://arxiv.org/html/2408.08459v1)

§3.2、注 6：与 VQ index 或「预测 raw symbol，再让熵 coder 编码」不同，模型学的是 JPEG 编码完成后的字节（再用 BPE 合并）；省去的固定量化/Huffman 表要补回，再由既有 decoder 读取。论文没有报告任意输出合法率；需要单独验码流，不从图像质量推导字节级正确性。§4.1/4.3、Table 1–3：7B Llama-2、同 2300 万张 256² 训练图片，但 JPEG Q25 平均约 5000 token，VQ 为 1024 个且编码器另在非公开的 2 亿张图片预训练。ImageNet-1K 半幅条件，5000 个样本、三种 seed，FID 123.09 对 VQ 的 172.73；只给四分之一图像时选用的 diffusion 参照有更低 FID，配置不同也不是统一算力比较。AVC 仅视频样例，不授同等质量。该码流接口、费用与退路写入 Ch23，不迁移 Ch24 的 AR factorization。

### [Turning Trash into Treasure: Accelerating Inference of Large Language Models with Token Recycling](https://arxiv.org/html/2408.08696v1)

§3.1–3.3、Fig.2：邻接表以当前位置的 token ID 为键，记录 target 在树验证时所给出的后继 top-k 候选（不是历史完整 logits/KV 或未来分布）；从末 token 展开预算内的树。逐路径 tree attention 和 target argmax 保留匹配前缀，给定同 target、位置、mask、数值与 tie 行为才与普通 greedy 一致。继承前一请求的表只是热启动；§5.2 的打乱数据次序仍沿用热表，只测了顺序敏感性，不是 cold-vs-hot 因果对照，也不建立跨租户读取权限。§4/Table 1：PyTorch 2.3、CUDA 12.2、单 A100-80GB、batch=1、greedy、k=8；Vicuna/SpecBench 与 Code Llama/MBPP 各有对照，relative speed 指对 HF AR，非线上容量。Ch48 已分别解释 verifier-derived proposal、跨请求域隔离和 target-only fallback；本次不为换一个表实现重复写书。

### [ABQ-LLM: Arbitrary-Bit Quantized Inference Acceleration for Large Language Models](https://arxiv.org/html/2408.08554v1)

§3.2–3.4、App.B：量化校准和执行分开。把 p 位 activation 与 q 位 weight 拆成 p×q 个 bit-plane 部分积，交 BMMA，再按位权（含符号）归约；权重可离线打包，activation 打包、量化、输出归约仍计费。W2* 对应 bit balance 的精度设定，不能把它同任意 INT2 实现视为等价。§4/Fig.5–6、Table 4/12：RTX 3070/4080 的形状对照有 W2A8 与 W8A8 等不同数值格式，7.47× 是单个 GEMV 点；A800-40GB/FastTransformer 是固定 15 input tokens 下的模型延迟与内存，不能把两种实验互换或外推服务并发。W2*A8 的 WikiText2 PPL 结果是该校准与模型的质量条件，不证明任意组合可用。Ch49 已把位平面矩阵路径、scale、归约和回退精度拆开。

### [Where is the signal in tokenization space?](https://arxiv.org/pdf/2408.08541v1)

§3–5（PDF pp.2–6）：模型词表内可有多条同串路径；对一般 AR 概率模型，最大概率切分 NP-hard、全路径质量 #P-hard，不是任何固定 Transformer 或 tokenizer 都有这一下界。作者用受字符串约束的 proposal 做序贯重要性采样，按路径的模型质量/proposal 质量加权。在论文的固定 prompt 与答案边界下，估计 marginal 通常接近 canonical。§6/Table 1/§8：三组各抽 1000 题测试，sample count 在另留子集调；Gemma-2B、Llama2-7B 和 Mamba-130M 的局部排名收益不是单调，Mamba 的 HellaSwag 32.4→31.6。额外模型调用是成本，重新加权的分类分数不是对线上生成全分布的证明。Ch11 已分别界定路径、可见字符串事件和多路径下界，并明确更多质量不担保更好的答案。

### [xGen-MM (BLIP-3): A Family of Open Large Multimodal Models](https://arxiv.org/html/2408.08872v1)

§3–4、§7 Tables 5–8：冻结视觉编码器，将高分辨率切片和缩略全图分别经过 Perceiver resampler 再给 LLM；预训练 384×384、约 100B multimodal tokens，以文本 token 的 AR loss 定义训练目标，any-resolution 用于微调和后训练。128→64 视觉 token 的 few-shot 对照在部分任务近似，而不同数据混合、视觉 backbone、SFT 与安全 DPO 是不同变量。只把降低单图上下文开销和保留不同分辨率信息当作当版设计证据，不授任意分辨率质量、自动多图推理或安全保证。05-07 的权重已公开，08-19 的报告及 v1.5 资产是同一家族的不同事件。

### [TurboEdit: Instant text-based image editing](https://arxiv.org/html/2408.08332v1)

§3 Alg.1、§4 Table 1、§5：用当前重建与原图预测下一步反演噪声；固定该噪声轨迹再改编辑描述，让同一输入的多次编辑重用初始反演。作者区分 8 NFE 反演和 4 NFE 每次编辑，在 PIE-Bench、单 H100 比较背景保持与编辑一致性。最快的 4 步 DDIM 不一定输在速度；反演不能摊到只编辑一次的请求，也未覆盖开放域编辑和线上 SLO。留作 Ch24 的有限案例，不把这一组模型和编辑分数写成通用反演方法。

### [W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering](https://arxiv.org/html/2408.08444v1)

§3.1–3.3、§4.3、§5.1–5.2：先用 BM25 top-100 限定监督支持，再以已知正确答案在给定单篇 passage 下的 log-likelihood 重排，最高者作为正例训练 DPR/ColBERT。四个 OpenQA 数据集报告检索和回答两侧对照，但问题/模板/生成器本身能提高同一答案的分数，首层没召回的文档不会变成弱标签；模型较自信不是 passage 确实支持答案。监督生成的多次前向也不是在线免费。只报告所测弱标注候选支持和代理混杂。

### [Beyond Uniform Query Distribution: Key-Driven Grouped Query Attention](https://arxiv.org/html/2408.08454v1)

§3、§4–5 Tables 2–4：固定 KV head 数时，把 query 到 KV 头的均匀分组改为范数驱动，DGQA 用训练期间的范数变化。ViT-L 部分分类提升，ViT-S/B 的 DGQA 对 GQA 反退；对同一 GQA checkpoint 微调的检查不能替代不同模型独立训练。只支持 ViT 下分组规则和模型规模相互影响；没有自回归 LLM cache、kernel 或事务成本证据，不改 Ch15 的一般机制。

### [Context-Aware Assistant Selection for Improved Inference Acceleration with Large Language Models](https://arxiv.org/html/2408.08470v1)

§2.3–2.4、§3 Tables 1/3/4、§6：独立生成 target/draft 的离线答案，以输出一致性及成本代理学出按 query 选择 draft 的策略。Flan-T5-XXL 下，偏 XSum 的 draft 在 XSum 的 greedy 对照加速，在 IWSLT En-De 对同一基线反而放慢，说明需保留 target-only。sampling 的 BLEU/ROUGE-L 不是随机种子逐样本输出相同的验收，多个 draft 驻留、选择和更新成本也不能省略。保留实验证据，不扩大 Ch48 现有的 proposal 策略职责。

### [SelectLLM: Query-Aware Efficient Selection Algorithm for Large Language Models](https://arxiv.org/html/2408.08545v1)

§4–6、Table 2：分类器选可能答对的子集后做多数投票，明确会改变最终答案，不能与只改 proposal 的 selector 合并解释。GSM8K 与 MMLU 用预先记录各 model、每 query 的多次生成和耗时评估；报告的 Lat 是各子集的统一计时口径（单 query 十次 generation），oracle 枚举结果作上限，不是已部署并行服务的端到端延迟。其有效性有赖于非常接近训练题型的监督与选择器校准；不写成生产路由 P95 或速度保证。

### [A Mechanistic Interpretation of Syllogistic Reasoning in Auto-Regressive Language Models](https://arxiv.org/html/2408.08590v1)

§方法及经验评估、Fig.5–6/Table 2：按 GPT-2 三段论补全的 token/logit 差定义效果，做保留或去掉子 circuit 时的干预检验。符号数据上支持必要与充分；信念冲突的自然词替代里同一 circuit 仍必要却不足，信念一致与冲突人口不能合并。转移到其它 schema 的高分任务有限，不支持通用抽象逻辑学得，保留这一受限反证。

### [LLMs Are Biased Towards Output Formats! Systematically Evaluating and Mitigating Output Format Bias of LLMs](https://arxiv.org/html/2408.08656v1)

§3–5、App.A：按是否遵守指定格式、是否可抽取以及可评分内容定义不同指标；格式违例一律作零会混合消费失败与内容失败。规则 parser、条件指标的人口选择和格式遵守率决定估计是否可靠，不能把只在遵守样本观察到的能力补成整个总体。15 个格式、多个任务和三组模型的包裹/映射结果用于诊断；不把无格式解析权的模型结论或一次方差下降外推为通用解法。

### [A Mean Field Ansatz for Zero-Shot Weight Transfer](https://arxiv.org/html/2408.08681v1)

§3 Ansatz/Alg.1、§4 Fig.4.1–4.3：用共享 row/column 随机变量描述依赖组，宽度改变时连同有关坐标采样，不是把参数矩阵的边际独立重抽。3 层 MLP 在 mean-field 参数化显示关联，标准/μP 对照没出现同样清晰模式；GPT/Llama 的有限观察不能外推到任意结构或训练等价。作者也不把旧 transfer 配方据为新机制；本窗采用参数依赖诊断，不给增长策略做生产推荐。

### [The Fellowship of the LLMs: Multi-Agent Workflows for Synthetic Preference Optimization Dataset Generation](https://arxiv.org/html/2408.08688v1)

§4.1 Tables 2–5 比较独立打分、并排打分、jury 和 debate 对人工标注的 Cohen's κ；胜者随 benchmark 与候选家族变，不能把更多 Agent 当更高标注质量。§4.2–4.3 的反馈 loop 与合成数据胜率由模型 judge 评定，不能替代人评或使用数据后实际训练收益（留给后续验证）。有实际的评价分责，不把现有流程组合当新运行时。

### [Lower Layer Matters: Alleviating Hallucination via Multi-Layer Fusion Contrastive Decoding with Truthfulness Refocused](https://arxiv.org/html/2408.08769v1)

方法 §3、Table 3/§5：expert 与另建 amateur 的对比分数加入较低层，再加条件重打分，改变生成决策而非保留原分布。Llama-2-7B-Chat 的 TruthfulQA/FACTOR 中多层移除多数下降；FACTOR Expert 去掉 truthfulness refocusing 反可从 71.11 到 71.54。对照不能把拟合出的层与一般事实知识划等号；增加模型和 score 前向成本，未核等成本的开放式任务。

### [Evaluating the Evaluator: Measuring LLMs' Adherence to Task Evaluation Instructions](https://arxiv.org/html/2408.08781v1)

方法及结果 Tables 1–4：从不提示、一般提示、criterion 名称到完整 rubric，分别与既有人评算 Pearson。GPT-4-Turbo 的聚合相关性从 generic 0.414、指定 criterion 0.468 到 rubric 0.469；无提示 PPL 对 GPT-4-Turbo 不可得，其它开放模型上有按 criterion 方向不一致的案例。不提示不等没有模型偏好，增加 rubric 也不等于提高 groundedness 或任务正确性；只报告已有人工评价人口中的局部诊断。

### [PFDiff: Training-free Acceleration of Diffusion Models through the Gradient Guidance of Past and Future](https://arxiv.org/html/2408.08822v1)

§3 Alg.1、§4 Fig.3–4：邻近时间的 ODE solver 预测相似时，缓存早一步的 noise evaluation，配合中间状态的前瞻估计而少做模型求值；高阶只用过去预测，低阶组合使用。低 NFE 的 ImageNet 64×64、classifier guidance=1，以及 Stable Diffusion v1-4 的 MS-COCO 配置各有 FID 曲线，超出合适步间隔或换成 SDE 相似性减弱。NFE 只是求值次数，不能推算真实端到端 latency、不变采样分布或任意 guidance 都不掉质。

### [Visual Agents as Fast and Slow Thinkers](https://arxiv.org/html/2408.08862v1)

§3.2、§4.2 Table 3、App.E：训练 switch adapter 决定是否从首轮视觉回答升级到证据链，再做定位与推断。MME 受测计时下，自适应比 always-slow 便宜但仍慢于 fast-only，分数也位于两者之间。路由漏转、证据提取与分割失败是不同环节；训练负例覆盖有限，不能推真实环境正确性或并发 P95（未披露）。不把这里只处理视觉问答/分割的路径推广为通用 Agent。

### [Ada-KV: Optimizing KV Cache Eviction by Adaptive Budget Allocation for Efficient LLM Inference](https://arxiv.org/html/2407.11550v3)

0819 Replacement；[v2 §3.6](https://arxiv.org/html/2407.11550v2#S3.SS6) 已有 adaptive per-head budget、同预算 quality/latency 曲线及 FlashAttention 支持。v3 §3.4 披露变长 heads 由 custom CUDA 展平存储，再供 attention 计算；这影响从评分结果到可执行 cache 布局的判断，不是新 eviction 原理。A.2 仍用 Needle 条件固定 `128h` 比较四种淘汰路线，不能把旧曲线当作单测新 kernel 的性能提升；未核恢复/分页/GQA 兼容或真实 decode 并发。只记录披露变化，不替 Ch45 添加未经实施验证的内核承诺。

### [DopQ-ViT: Towards Distribution-Friendly and Outlier-Aware Post-Training Quantization for Vision Transformers](https://arxiv.org/html/2408.03291v2)

0819 Replacement；[v1](https://arxiv.org/html/2408.03291v1#Sx3.SSx3) 在中位数附近选误差较小的区段再对区段取平均；v2 改为直接用通道尺度的中位数，zero-point 同理。中位数最小化的是这些数的绝对偏差之和，不是任意任务误差的全局最优。§4/Table 4/5 在低位 ViT 的配置和消融支持此工作点，含校准/优化与 TanQ 的独立设置；不是对 v1 SOSF 在同条件下的直接赢率，亦没有 LLM kernel/服务证据，故只报告精确版本改变。

### [Claude Sonnet 3.5 outputs of 8,192 tokens — GA](https://platform.claude.com/docs/en/release-notes/overview#august-19-2024)

官方 07-15 已宣布 8,192 output-token 上限的 beta 路径；08-19 是退出 beta、不再需要对应 header，而非能力首次公开、更长输入窗口、所有供应商平台同步或模型/推理机制更新。作为当时 client 兼容改动关闭，不写 Books。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。当前无其他可执行待办；不主张可重现实验、源码版本等价、线上 SLO 或全科召回。

- 机构日期目录的限制见 §2：仅对有覆盖界限的入口作否定判断。若拿到 Z.ai、Seed、MiniMax 的目标日档案或相关原始发布 URL，只重开对应入口及具体贡献，不据目录缺页判零。
- [ICL prompt format v1](https://arxiv.org/html/2408.08780v1)本来可用于格式与描述的对照；[后续 v3 撤回说明](https://arxiv.org/abs/2408.08780v3)指出实验数据有错误，未明确哪批数据或表受影响，不能可靠分离当窗 v1 的受影响命题。v3 本身不审阅、不评分，后来重新提交的 2025 版本不复认证据。此项不用于本日候选、Books 或覆盖断言；只有作者能映射具体修正与 v1 对照，或有针对同题的独立复验证据时，才定点重开。
- `arXiv:2408.08435` 保持隔离：未确认其与本次暂停边界可安全分离，不查询对应 OpenReview、镜像或执行细节，不形成候选、Books 或覆盖保证。仅明确范围允许且有独立的非操作性证据时定点重开。混元、指定 OpenReview 及替代渠道、AI for Science 不在本次范围。

## 6. 复核

复核者：/root（非报告作者）
结论：通过

核 14 日日源、Rubick 正式论文等具名触发、原榜三段和全部 22 家族的日期、版本及证据处置；19 项首次正文、2 项重要修订不重新评分、1 项低分兼容更新关闭。分层抽查 PQV-Mobile、HiFuse、Plan with Code 与前稿、评测域提案、FLEXTAF/PEDAL、暂停或不合范围项、MMAU 和 ICL 数据生成版本排除，不无差别重筛宽榜。定点比对 Ada-KV 的新增展平布局而非新增性能、DopQ 两版 quantizer 口径和 ICL v3 的撤回数据说明，确认撤回版未采用、旧实证未被后版倒证。实检 Ch63 和 Ch23 两处新增正文及邻接内容，保留 Rubick 固定配额退路、JPEG 与 VQ 的实验预算和费用边界。报告 V3、路径和空白检查通过；未运行工件。
