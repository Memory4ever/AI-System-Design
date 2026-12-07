# Daily Research — 2024-12-18

**规范：** V3
**窗口：** 2024-12-17 ～ 2024-12-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:33:00+08:00

## 1. 结论

本窗最值得保留的两个选择都发生在局部接口：少更新参数不等于少算训练路径，Skip Tuning 把固定前缀前向和类别采样分成两笔账；能解码出原语料中的证据也不等于检索正确，RetroLLM 的朴素全库约束可在早期剪掉真正相关的原文。两条已分别整合进 Ch30、Ch76，写后已按原文核查。ReDrafter 当日修订撤下原 TensorRT-LLM 比较并收窄 PyTorch 结果，不把后续单独的集成发布倒填本日。

已按相关专题和实际来源筛出 47 个材料家族，其中 4 个处理既有家族的当窗重要版本事件；逐项证据核查及独立复核已完成。混元、智谱与 MiniMax 的外部缺口和窗外日期边界见 §5；它们不参与“无遗漏”判断。[原始发现记录](../_sources/daily-20241218/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 12-13→12-20 与[官方节目表](https://openai.com/12-days/)；[Day 8](https://www.youtube.com/watch?v=OzgNJJ2ErEE&t=487s) 北京 12-17，对照[10 月 Search](https://openai.com/index/introducing-chatgpt-search/)中已存在的自动/手动查网、链接和引用。 | 已检查 | 扩用户范围不是机制；本次新增 Advanced Voice 会话中的联网检索接口。Demo 不证明架构或延迟。Day 9 新 API 见 §5 窗外线索。 |
| SRC-ANTHROPIC | [研究](https://www.anthropic.com/research)和[同期新闻快照](https://web.archive.org/web/20241215201024/https://www.anthropic.com/news)，Clio、Elections 至 [Alignment Faking](https://www.anthropic.com/research/alignment-faking)的日期邻段。 | 已检查 | 12-18 研究不能并入本窗。 |
| SRC-GOOGLE-AI | [DeepMind p8](https://deepmind.google/blog/page/8/)及 [Google Research 十二月档](https://research.google/blog/2024/12/)，由 Gemini 2.0 经生成模型和 FACTS 到 12-19 年度回顾；本窗 Veo 2、Imagen 3-002、Whisk、FACTS 四家族入选。 | 已检查 | 当前模型页重定向，恢复同期 Veo 2/Imagen 3-002 评价原件，不用后续 Veo 卡片补首发方法。 |
| SRC-META-AI | [FAIR 论文 p10](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10)12-18 UniBench→12-17 FLAME→12-12，核 [FLAME v1](https://arxiv.org/abs/2405.01525v1)及 LCM 当窗 v2。 | 已检查 | 首发和索引分开；FLAME 为较早同稿，LCM v2 仅修链接。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)有时区的 QwQ 11-28→QVQ 12-25；限语言/多模态发布。 | 已检查 | 可见公开切片无本窗新稿。 |
| SRC-DEEPSEEK | [API 更新档](https://api-docs.deepseek.com/updates/)与[原权重公告](https://www.deepseek.com/news/v2-5-final/) 12-10 V2.5-1210→12-26 V3；模型、训练与推理主题。 | 已检查 | 可见公开切片无本窗新稿。 |
| SRC-MOONSHOT | [平台更新档](https://platform.kimi.com/blog/posts/changelog) 12-02→2025-01-13，[MoonshotAI](https://github.com/MoonshotAI)限本日长上下文、训练与 Agent。 | 已检查 | 只判断可复查的公开发布。 |
| SRC-TENCENT-HUNYUAN | 依用户要求暂停整源和不可分材料；未访问、未检索替代入口。 | 受阻 | 恢复授权前不重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)与[发布档](https://docs.z.ai/release-notes/new-released)，按日定点检索 GLM/训练／Agent。 | 受阻 | 不能恢复当窗同期相关研究目录；不以今日档案或空搜索断言无命中。 |
| SRC-BYTEDANCE-SEED | [2024 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)12-19→12-08，[2024 博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)12-12→10-11，续页为空。 | 已检查 | 只用站内日期定位扫描，不拿挂载日期当首公开。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[千帆更新史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，对应 2024 年的 12-13 SDK→12-19 DPO/模型评价细项。 | 已检查 | 只判断存续档案切片，无当窗独立机制。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)确认 MiMo 开源推理模型 2025 年 4 月首发。 | 不适用 | 仅对清单 MiMo 源。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[官方组织](https://github.com/MiniMax-AI)与[Agent Tech](https://agent.minimax.io/docs/techblog)，限语言模型/视频／Agent 日期线索。 | 受阻 | 旧具名 Video-01 不能补完 12-17 原始目录或当日正文。 |
| SRC-ARXIV | [官方 12-17 原榜精确回放](https://web.archive.org/web/20241217040633id_/https://arxiv.org/list/cs/new)三片自带完成位置；按语言/训练、推理运行时、检索规划与多模态分片发现，去重后看题摘，替换定点核精确 vN。 | 已检查 | 容器 877/97/542 不是入队、审阅量或项目命中；只承诺约定主题范围，不声称全学科无遗漏。 |
| SRC-OPENREVIEW | [NeurIPS 官方会议日期](https://neurips.cc/Conferences/2024/Dates)结束于北京 12-16，不触发当窗会议扫描；只为具名同家族的 GROOT-2、SPaR、DTEM 分辨正式版与早稿。 | 已检查 | OpenReview GROOT-2 公开作者目录的正式版为 2025-01-22，SPaR 后续 ICLR 正式版不代首发；个别 forum API 403，不扩扫投稿。用户暂停单项继续封存。 |
| SRC-TENSORRT-LLM | 定点区分 [ReDrafter 当窗 v5](https://arxiv.org/html/2403.09919v5)和后续 [NVIDIA 工程发布](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-now-supports-recurrent-drafting-for-optimizing-llm-inference/)。 | 未触发 | v5 删除该组证据，不是 TensorRT-LLM 当日 release；站内工程文后出，不扫描 release 历史。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FACTS Grounding](https://storage.googleapis.com/deepmind-media/FACTS/FACTS_grounding_paper.pdf) | 2024-12-17 | 把回答任务的资格门与文档内主张支持拆开，避免用无帮助的保真应答取高分；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Veo 2 首次公开公告](https://blog.google/innovation-and-ai/models-and-research/google-labs/video-image-generation-update-december-2024/) | 2024-12-17 | 给出镜头级条件示例及同分辨率、不同片长的整片人评，限定可比较口径；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Imagen 3-002 重要版本更新](https://storage.googleapis.com/deepmind-media/imagen/imagen_3_tech_report_update_dec2024_v2.pdf#page=26) | 2024-12-17 | 重要修订：同名模型变更用明确 001/002 身份，在 GenAI-Bench 分开偏好、视觉质量与跟随提示；不重复评分 | 深入完成 | 仅报告 |
| [Whisk](https://blog.google/innovation-and-ai/models-and-research/google-labs/whisk/) | 2024-12-17 | 将主体、场景、风格参考图映成可编辑文字条件，暴露可检查但有损的跨模型接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ChatGPT Search Day 8](https://www.youtube.com/watch?v=OzgNJJ2ErEE&t=487s) | 2024-12-17 | 已有网页检索能力可在 Advanced Voice 对话内被使用，改变输入输出接入而非搜索首发；2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [GROOT-2](https://arxiv.org/html/2412.10410v1) | 2024-12-17 | 用无标注示教学动作分布，以少量带标注的示教对齐潜空间意图；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Constrained Decoding with Speculative Lookaheads](https://arxiv.org/html/2412.10418v1) | 2024-12-17 | 昂贵目标前瞻由轻草稿先生成，再用目标一致性与任务 reward 联合处置；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SweetTokenizer](https://arxiv.org/html/2412.10443v1) | 2024-12-17 | 把时空视觉压缩的查询容量与预训练语言导出的离散码本分成两个控制面；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Video Curious Agent](https://arxiv.org/html/2412.10471v1) | 2024-12-17 | 让长视频取帧由查询条件、段落奖励和树上回访共同决定；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Centaur](https://arxiv.org/html/2412.10652v1) | 2024-12-17 | 按推理输入与模型参数区分保护机制和信任假设，讨论保密—代价折中；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Chasing Progress, Not Perfection](https://arxiv.org/html/2412.10675v1) | 2024-12-17 | 把动作先决条件成立与最终达到目标分开，测出部分规划改进并非成功；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VisDoM / VisDoMRAG](https://arxiv.org/html/2412.10704v1) | 2024-12-17 | 在多文档问答中并列召回视觉与文字原件，用两条证据路线检查跨模态一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Video Diffusion Transformers are In-Context Learners](https://arxiv.org/html/2412.10783v1) | 2024-12-17 | 成组联合 caption 与小规模任务适配改变多镜头联合控制，不用改 DiT 主干；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Optimizing Few-Step Sampler](https://arxiv.org/html/2412.10786v1) | 2024-12-17 | 将少步 PF-ODE 的采点误差和在这些时刻的去噪模型适配拆分优化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Zigzag Diffusion Sampling](https://arxiv.org/html/2412.10891v1) | 2024-12-17 | 通过去噪与回噪引导差额累积条件，形成不改权重的质量—次数分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SoftVQ-VAE](https://arxiv.org/html/2412.10958v1) | 2024-12-17 | 用可微码字混合替代逐 latent 单码字，显式区分 token 数和每 token 表示容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Cocoa](https://arxiv.org/html/2412.10999v1) | 2024-12-17 | 把隐式聊天任务变成可 edit 和逐步执行的共享计划，实测何时更易接管；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Entropy-Regularized Process Reward Model](https://arxiv.org/html/2412.11006v1) | 2024-12-17 | 用固定初始策略采样与 KL 正则构造局部步骤价值，而非等同人工逐步正确性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Exploring Diffusion and Flow Matching Under Generator Matching](https://arxiv.org/html/2412.11024v1) | 2024-12-17 | 以边际路径与 Markov generator 分离随机扩散、确定流及其混合的可行条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [NITRO](https://arxiv.org/html/2412.11053v1) | 2024-12-17 | 将动态 AR 的增长状态写入定形 KV 槽，换取静态 NPU 编译与固定最大长度代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GEM](https://arxiv.org/html/2412.11198v1) | 2024-12-17 | 把自运动、对象外观/位置与姿态条件分开，联合预测 RGB 和深度并推进视频窗口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Smaller Language Models Are Better Instruction Evolvers](https://arxiv.org/html/2412.11231v1) | 2024-12-17 | 分离 instruction 生成者的参数规模与数据变体的下游效用，给出反向实例；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TrimLLM](https://arxiv.org/html/2412.11242v1) | 2024-12-17 | 按域逐步裁物理 Transformer 层并继续适配，暴露领域专精同迁移质量的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Segment-Level Diffusion](https://arxiv.org/html/2412.11333v1) | 2024-12-17 | 按语段定义扩散 latent、再分段 AR 解码，用更粗的生成单位换规划跨度；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [OmniVLM](https://arxiv.org/html/2412.11475v1) | 2024-12-17 | 在投给 LLM 前压缩视觉序列，并分别观察首 token 与 decode 的实机代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FTP](https://arxiv.org/html/2412.11494v1) | 2024-12-17 | 按 block 的可容稀疏度配预算，再逐 token 选择实际分支跳过；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Skip Tuning](https://arxiv.org/html/2412.11509v1) | 2024-12-17 | 以冻结浅层特征缓存减少路径长度，并在训练损失侧抽类减少路径宽度；3 + 2 + 2 = 7 | 深入完成 | 整合：TRAIN-LORA [Ch30 训练显存](../../../../books/part-04-training-system/30-lora.md#为什么会节省训练显存) |
| [Let your LLM generate a few tokens…](https://arxiv.org/html/2412.11536v1) | 2024-12-17 | 将参数知识的选择性检索门放到前 32 个草稿 token 之后，和问题级门控比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MPQ-DM](https://arxiv.org/html/2412.11549v1) | 2024-12-17 | 用层内离群通道分配位宽，并分离不同去噪时刻的低比特蒸馏误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Token Prepending](https://arxiv.org/html/2412.11556v1) | 2024-12-17 | 用上层输入中的句向量写回改变因果 encoder 的信息流，而非直接取消下三角 mask；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SPaR](https://arxiv.org/html/2412.11605v1) | 2024-12-17 | 从同一失败回答派生局部修订偏好对，减少独立采样把无关表述差异混进监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AsymRnR](https://arxiv.org/html/2412.11706v1) | 2024-12-17 | 按 DiT 的特征、层与 timestep 分配 token 缩减，缓存匹配而非复用全部状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [InterDyn](https://arxiv.org/html/2412.11785v1) | 2024-12-17 | 用驱动实体的时序运动条件，区分交互运动生成与只预测静态终态；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [UAlign](https://arxiv.org/html/2412.11803v1) | 2024-12-17 | 把置信与语义熵传给事实性 reward，把已知应答与未知拒答分别优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Wonderful Matrices](https://arxiv.org/html/2412.11834v1) | 2024-12-17 | 用共享相对位置相位把 attention 与 state-space duality 接到同一混合架构；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Systems Trade-offs in RAG Inference](https://arxiv.org/html/2412.11854v1) | 2024-12-17 | 让 RAG 性能归因于编码、查库与附加 prefill 的完整首 token 链；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Transformers Use Causal World Models in Maze-Solving Tasks](https://arxiv.org/html/2412.11867v1) | 2024-12-17 | 先用读取分析提出结构假说，再以连接干预验证对小模型路径生成的因果作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RetroLLM](https://arxiv.org/html/2412.11919v1) | 2024-12-17 | 在回答解码中生成经索引许可的原语料短证据，以文档线索和后看窗口减轻误剪枝；3 + 2 + 2 = 7 | 深入完成 | 整合：AGENT-RAG [Ch76 生成式检索](../../../../books/part-07-agent/76-rag.md#生成-document-identifier-把排序压力移到编码与解码) |
| [Precise Length Control in Large Language Models](https://arxiv.org/html/2412.11937v1) | 2024-12-17 | 训练时教模型使用剩余 token 的位置编码，让调度预算成为软生成条件而非只做硬截断；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MAPS](https://arxiv.org/html/2412.11965v1) | 2024-12-17 | 参数中的词对算子先提出头功能候选，再用随机消融和任务对照区分统计与因果；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Emma-X](https://arxiv.org/html/2412.11974v1) | 2024-12-17 | 把策略示教切成空间子段，再用终点 gripper 及位移指导局部动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SpeechPrune](https://arxiv.org/html/2412.12009v1) | 2024-12-17 | 按问句相关性选语音证据并与截前段和随机剪枝比较，区分证据回收与纯缩短；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SepLLM](https://arxiv.org/html/2412.12094v1) | 2024-12-17 | 将分隔符和近窗保留策略并入 attention／缓存，暴露长序列处理与精确保留的差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CausalFusion](https://arxiv.org/html/2412.12095v1) | 2024-12-17 | 在顺序组和组内去噪两轴因式分解，实测训练未覆盖的采样分组会退步；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 Block Diffusion](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#block-diffusion局部自回归与块内并行) |
| [ReDrafter v5 重要修订](https://arxiv.org/html/2403.09919v5) | 2024-12-17 | 重要修订：移除 v4 的 TensorRT-LLM 两张 serving 表，并下调 PyTorch 速度边界；不重复评分 | 深入完成 | 仅报告 |
| [SAM Decoding v3 重要修订](https://arxiv.org/html/2411.10666v3) | 2024-12-17 | 重要修订：对同一后缀草稿与回退策略新增评价条件、反例和多方案边界；不重复评分 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48 检索式 proposal](../../../../books/part-05-inference-system/48-speculative-decoding.md#历史-logits-与-n-gram-cache-只能提出候选) |
| [Teola v2 重要修订](https://arxiv.org/html/2407.00326v2) | 2024-12-17 | 重要修订：在原 primitive DAG 执行框架上新增 contextual retrieval 与多应用共置对照；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

以下选择引用当窗事件的精确版本，而不是今天的最新版本。实验由各自作者报告，未复现；本文未采用的运行配置指标不作跨论文数值比较。未公开参数、精度、输入输出、并发或 SLO 不由实现名称推断。

### [FACTS Grounding](https://storage.googleapis.com/deepmind-media/FACTS/FACTS_grounding_paper.pdf)

同期首版 PDF §2–4、表 2/5/6：1,719 个需完整回答的长文任务分为公开 860 和盲测 859，先核是否回答任务，不合格计失败，再由三家模型分别判全部需要支持的主张能否归于输入文档。402 条单独的人标响应呈显著类别不平衡，选择 judge 提示看 macro-F1 而非只看 accuracy；去掉不合格后分数下降且局部次序互换。读数保留逐 judge，不假设投票无偏，也不把切分、范围内置信区间或给定文档内保真当成真实世界事实、复杂推理或在线检索评价。仅提供这个历史协议的受控结果。

### [Veo 2 首次公开公告](https://blog.google/innovation-and-ai/models-and-research/google-labs/video-image-generation-update-december-2024/)

原公告中镜头、景深和运动有配套示例；这些控制并非凭空新发，[原版 Veo 的五月公告](https://blog.google/innovation-and-ai/products/google-generative-ai-veo-imagen-3/)已有影视术语输入。本版新增的受限证据来自[同期 Veo 2 产品页 Benchmarks](https://web.archive.org/web/20241217202449id_/https://deepmind.google/technologies/veo/veo-2/)：同 1,003 条 MovieGenBench 文本、720p，人评看完整成片；Veo 2 为 8 秒、VideoGen 10 秒、其他模型 5 秒，因此总偏好/提示跟随排序不隔离片长或采样方案。架构、质量评价之外的软硬件配置和服务 SLO 未披露；VideoFX 部分开放及水印不证明物理、身份保持或任意运行安全。2025 卡片不补写首发时尚未披露的资料。

### [Imagen 3-002 重要版本更新](https://storage.googleapis.com/deepmind-media/imagen/imagen_3_tech_report_update_dec2024_v2.pdf#page=26)

[同期产品页](https://web.archive.org/web/20241217173804id_/https://deepmind.google/technologies/imagen-3/)链接的 12 月更新原件 Appendix D §D.1–D.2、图 14–15 定义旧 001 与新 002；GenAI-Bench 把总体偏好、画质和提示对齐分开，先以 001 校准新模型 Elo，再与初步 Elo 接近的前后各四个模型做并排比较。002 在该组作者人评三轴领先；比较集合、初始锚和已更新基线会影响 Elo，不等均匀全对全、任意用户满意或可归因的模型设计改进。此次只记录检查点变更与新的受限比较，不重复首次 Imagen 3 评分，不把 8 月论文、稍后的 arXiv 版本或当前 Nano Banana 页当此次依据。具体底层改动未公布。

### [Whisk](https://blog.google/innovation-and-ai/models-and-research/google-labs/whisk/)

同期专题正文明确 Gemini 为各参考图写详细描述、Imagen 3 消费描述作 remix，用户可查看/修改文字；这不是像素级 identity-preserving conditioning。通过显式文本接口可定位条件遗漏，但未有角色保真、图像直接条件或同资源对照。示例只证产品接口和做不到精确复制的作者限制，不引入新生成算法或通用质量保证。

### [ChatGPT Search Day 8](https://www.youtube.com/watch?v=OzgNJJ2ErEE&t=487s)

[10 月官方公告](https://openai.com/index/introducing-chatgpt-search/)已支持由聊天问题自动或手动触发联网检索、链接与上下文；12 月这场直播约 08:07 起展示在 Advanced Voice 对话里问时效性问题，从网页信息组织口头回答，称接下来数日 rollout。产品机制增量是让语音会话也消费查网结果，并非新检索后端或全部用户当时就能使用。演示与扩大登录用户的范围是两件事；收录这一接口事例，不据此断言实时检索时延、语音时钟/中断方案、完整引用质量或新的训练方法。

### [GROOT-2](https://arxiv.org/html/2412.10410v1)

v1 §2–4、图 4、表 1–5：无标签走受限自模仿的后验/先验和 KL，带文本或预期回报的示教让 per-modal encoder 与同一 latent-conditioned policy 对齐；消融拆两条训练路径。Language Table 表 2 在 200 步内、250 rollout、3 seed，视频条件弱于文本；Minecraft、Atari、Simpler 评价协议不同，不能合成跨物理域安全或零标注可控。

### [Constrained Decoding with Speculative Lookaheads](https://arxiv.org/html/2412.10418v1)

v1 §3.1–3.2、算法 1、§4–5、表 1/图 2：近似 lookahead baseline 只替换 rollout，CDSL 还依联合阈值决定接受或回退。Bloomz/OPT/Llama 系列在 CommonGen 与单一无害文本评价下相对原 CDLH 的 runtime 有收益；不同任务不共用阈值。其目标与约束满足分数不是目标模型原分布保持证明，也非语法约束或安全保证；比较表同时保留 greedy 与 approximate CDLH，不能由相对昂贵基线推出吞吐/SLO。

### [SweetTokenizer](https://arxiv.org/html/2412.10443v1)

v1 §3.2/表 1–4：CQAE 用学习查询分别收空间、时间 token，码本经语言嵌入构造，逐步训练影响收敛。256 像素 UCF-101/K-600 上 1,280 与 OmniTokenizer 5,120 的重建 FVD 接近而非完全相同；UCF-101 的 gFVD 来自 17 帧类别条件 AR 实验，不是任意视频或同成本收益。时空拆分、训练安排、语言码本和 token 容量不能合并归因；语言相似不证通用语义对齐。

### [Video Curious Agent](https://arxiv.org/html/2412.10471v1)

v1 §3–5、表 1–4：VLM 相关性信号组织树搜索并更新 frame buffer，对照固定均匀帧、去奖励／去树搜索及部分同模型基线。LVBench/EgoSchema 的保留帧和准确率并非总模型调用代价，分别有 16/8 帧 buffer；若误判段落或关键线索在剪枝分支，取帧少不保证完整。这里仅为长视频问答的自适应取证实证。

### [Centaur](https://arxiv.org/html/2412.10652v1)

v1 §3–4、§6–7：同一执行链给输入秘密共享，给模型参数不同强度的保护；模型保护并不与输入保密得到同一个证明。作者 Transformer workload 对照和安全分析依赖文中参与方/信任设定及配置，不能将局部性能或受限隐私实验外推为同等形式安全、任意部署或服务 SLO。只保留防御性的信任分界，不转述攻击过程。

### [Chasing Progress, Not Perfection](https://arxiv.org/html/2412.10675v1)

v1 §3.2–4、表 1–3、图 6：可执行要求逐动作前提且评估排除三步以下投机，validity 还须达目标；不同顺序、CoT/SFT 与含最长连续公共子序列奖励的 RLOO 同表比较。只看最终成功会漏掉可执行改善，但 OOD 尤其新域失败仍在，近邻文字轨迹奖励不等环境验收。它是受控 PlanBench 反例，不认证开放环境的计划。

### [VisDoM / VisDoMRAG](https://arxiv.org/html/2412.10704v1)

v1 §4–7、表 3–4：分别评估来源检索与端到端 QA，文本/视觉管线各整理证据，然后以模型检查论证一致性；与单模态及长上下文 baseline 对照。公开文档合集和现成 evaluator 能证明此任务中多路召回价值，不证明每条证据是真值、双路互相独立，也不能遗漏视觉索引与二次推理开销。

### [Video Diffusion Transformers are In-Context Learners](https://arxiv.org/html/2412.10783v1)

v1 §3–4：把同源视频沿空间或时间拼接作为训练样本、联合描述多场景，再用任务集适配；视频效果示例与推理条件只支持有限场景的一致生成/编辑，不是任意新任务免训练的 ICL。质量评估主要定性，未在等训练与采样预算下证明任意时长或角色恒定；不延伸为一般状态迁移模型。

### [Optimizing Few-Step Sampler](https://arxiv.org/html/2412.10786v1)

v1 §3–4/算法 1、表 1：用一阶估计的误差上界近似挑 timestep，再在选点微调；ImageNet64 的预培训扩散模型中，消融比较 schedule 与微调。图像低步评价改善是固定配置训练—推理配合，不保证代入任意 solver/数据；需计 schedule 搜索、额外训练和实际函数求值，不能直接推出服务加速。

### [Zigzag Diffusion Sampling](https://arxiv.org/html/2412.10891v1)

v1 §3–4、表 1–2、附录 A：固定模型比较原采样与 resampling，跨 U-Net/DiT 若干生成评价；HPSv2 和 GenEval 测的不是同一对象。去噪—回噪交替增加 score 求值，较小实现改动不是固定预算免费；条件更强不保证所有构图真实或等时延。

### [SoftVQ-VAE](https://arxiv.org/html/2412.10958v1)

v1 §3.2–3.4/§4.2–4.5、表 1–4：软后验聚合多个 codeword，得到连续 latent 而非离散 token ID。ImageNet 256/512 的两个短序列设置需分别看 rFID 与同协议 SiT 下游 gFID；同训练 recipe 比较和 latent alignment 消融有帮助，跨 tokenizer/CFG/denoising 方案的端到端结果不全是软分配贡献，更不等码率或服务净吞吐。

### [Cocoa](https://arxiv.org/html/2412.10999v1)

v1 系统设计和用户研究：文档内展示可编辑的 interactive plan，用户和 agent 各可推进或干预单步；先做 9 人形成性研究，再以 16 人与强聊天基线比较。研究任务只是交互载荷，保留 steerability 与 ease-of-use 的局部比较，不采用科研领域结果；未证明计划状态即授权、无人运行可靠或跨团队生产效果。

### [Entropy-Regularized Process Reward Model](https://arxiv.org/html/2412.11006v1)

v1 §3.1–3.2/§4–5、图 2–5/表 1：KL 正则 MDP 下由初始策略的完成轨迹和终点校验构造中间 reward，依采样策略、可核终点和正则。Mistral-MetaMath-7B/deepseek-math-7b-instruct 的 GSM8K/MATH500 best-of-N 与 rejection fine-tune 须区分；小局部增量不扩成可归因于每步逻辑正确，也不认为生成候选和重打分免费。

### [Exploring Diffusion and Flow Matching Under Generator Matching](https://arxiv.org/html/2412.11024v1)

v1 §2.3、§3.2–3.5、§4：同一时变密度的 generator 可以不唯一，满足前向方程的组成可在给定边际路径下共存；边际相同不保证逐样本耦合、数值误差和计算预算相同。反向扩散和 flow 的稳定性讨论不构成统一实测排名；没有同模型部署对照。因此只采用理论接口，不取稳健性宣传为结论。

### [NITRO](https://arxiv.org/html/2412.11053v1)

v1 §3.3–3.6/§4、图 4–6/表 1：Llama 重写张量输入，用固定容量 cache、逐 token 更新位置和 mask 消除 concat 的动态 shape，同时仍算最大长度维。Meteor Lake/OpenVINO 以相同静态设置对比 CPU、GPU、NPU 的 avg decode；模型 1B/3B/8B 分块和容量不同。未测公共吞吐或尾部，固定 cache 不是 paged KV、动态 prefill 或零闲置成本。

### [GEM](https://arxiv.org/html/2412.11198v1)

v1 §3–5、图 2/4、表 2–3：参考帧、稀疏 DINO 特征、ego-trajectory 与姿态独立条件；progressive noise 分布推进窗口，RGB 和 depth 联合输出。nuScenes/OpenDV 及人工挑选的 50 个歧义样本支持有限可控性，不能用直行常见人群解释所有改善。监督含伪标深度/姿态，选定视域的视觉轨迹不等物理可执行、规划闭环或长期一致。

### [Smaller Language Models Are Better Instruction Evolvers](https://arxiv.org/html/2412.11231v1)

v1 正文的数据进化、后续学习与限制：指令遵循、数学、代码三个进化任务中，有较小生成者提供更复杂／多样且下游更有效的变体；用 IC-IFD 另检查复杂度与原难度量尺。不能由代理长度、模型家族与预算混杂宣称所有小模型都胜大模型，仅支持对数据生产者不按参数规模拍板。

### [TrimLLM](https://arxiv.org/html/2412.11242v1)

v1 §3–4 与附录 A.2–A.3：LLaMA-7B/13B 专域数据渐裁过渡，比较量化/剪枝、A100/V100/RTX 3090 推理且有训练开销；邻域或许可保持，跨无关域则明显退步。实际少层能少调度整层，但文章的域内速度和任务结果不能移给跨域、任意后端或完整 SLO。领域 QA 只作机制的压力样本，不采用专业答案。

### [Segment-Level Diffusion](https://arxiv.org/html/2412.11333v1)

v1 §3–4、附录 B：在连续文本段 latent 上去噪，重建训练含对抗、对比与样本指导，解码并未摆脱 AR；XSum/ROCStories 等对照及消融验证有限英文生成质量。不把较强段落连贯性全归段粒度，或把可指导 latent 当满足格式、长度或事实约束。

### [OmniVLM](https://arxiv.org/html/2412.11475v1)

v1 模型／视觉 token 压缩小节和 Appendix B：视觉输入从 729 降到 81 token，出现在 vision-to-language 接口；作者同一笔记本对 nanoLLAVA 比较 TTFT 与 decode，并报告多套图文评价。基座容量、训练路径与 tokenizer 同时变化，不能把端到端数字全给压缩，更不能把一台单机局部测量当服务 SLO。

### [FTP](https://arxiv.org/html/2412.11494v1)

v1 §3–4、表 4：搜索分层比例再训练 router，对照同稀疏度两类结构剪枝；同等 token sparsity 不等同实际 kernel IO。LLaMA2/3、Qwen1.5 的验证结果是 accuracy retention 边界，与稀疏度搜索所用 WinoGrande 校准并非完全独立；不从 FLOPs 预算或局部正确率推通用加速。

### [Skip Tuning](https://arxiv.org/html/2412.11509v1)

v1 §2.2–2.3、图 2/3、§3.3 表 4 把可训参数量、显存/时间和类别泛化分开：缓存固定图像与类别文本浅层输出，再训练深层；样本相关类别采样改变训练时对比集合，不是在推理删减类别。11 个 CLIP 分类数据集的 base-to-new/少样本对照有清楚的受限 ablation，但受缓存口径与训练数据视图影响，不是任意 LoRA 或预处理不变的证明。现有 Ch30 讲冻结且无上游可训路径才可截断梯度，本次补入可重用前缀的离线前向和不同的横向类别预算。独立写后已对照两侧衔接与版本/增强失配、重新回到在线前/反传的边界。

### [Let your LLM generate a few tokens…](https://arxiv.org/html/2412.11536v1)

v1 §3–4、表 1 / 图 1：蒸馏 teacher 判别 I Know，比较只读问题与再读 32 个生成 token；四个小模型和 NQ 等任务在选定阈值下少做部分检索且保持、偶有提高问答分。多生成 token 与误挡证据要计费，LLMEval 及阈值不是对未知请求的自知或事实证明，不把省检索调用数改成全链延迟下降。

### [MPQ-DM](https://arxiv.org/html/2412.11549v1)

v1 §3–4、表 1–5：OMQ 分通道分配、TRD 约束全精度与量化关系表示；LDM 的 ImageNet/LSUN 与 SD 1.4 的文本条件分别评价，小位宽设置有现成对照退化甚至失效。验证的是 W/A 组合特定采样质量，蒸馏工作和混合布局/内核实际支撑须另验证，不把 FID 下降换算吞吐。

### [Token Prepending](https://arxiv.org/html/2412.11556v1)

v1 §3–5、局限性：把一层生成的句向量置于下一层早位，因果读口可以访问这个包含整句的代理；用 7 个 STS 数据与分类验证匹配，而不是仍对旧步骤输出等价。层深、读出层和 prompt 的最优点随模型变化；这一干预用于离线 embedding，不把它复用到普通 decode 或宣无新增成本。

### [SPaR](https://arxiv.org/html/2412.11605v1)

v1 §2.2–2.3、§3.3–3.5/表 1–3：从共同失败的回答出发，用树搜索寻找只修指令缺口的偏好正例，隔离一些随机独立采样造成的风格差；合成任务另对比受干扰和修订反例。Llama3、GLM 上的多轮 DPO 和 IFEval/FollowBench 不能单归最后一次树搜索；模型自评修订强于外部 GPT-4o judge，三轮后也须区分 actor、refiner 与线上另付搜索预算。不写自演进普遍保能力或自评真值。

### [AsymRnR](https://arxiv.org/html/2412.11706v1)

v1 §3.1–3.4/§4、表 2、图 7：Q/KV 等路允许不同冗余预算，K 与 V 的对齐仍须保持；相邻去噪步缓存匹配结果以摊销匹配成本。text-to-video 同预算的 schedule 消融与局部质量评估支持条件性，许多低冗余位少删也退化。匹配与 restore 都计费，不能将计算轴改动证明为原轨迹等价。

### [InterDyn](https://arxiv.org/html/2412.11785v1)

v1 §3–4/附录 C：初帧和对象/手的驱动运动控制视频，比较 CLEVRER 的可控交互和 Something-Something-v2 手物交互；见具体不一致示例，物体可能消失或变形，深度关系也会错。可支持新增条件接口与时间连续性的有限比较，不保证作用力真值、真实策略闭环或物理可行。

### [UAlign](https://arxiv.org/html/2412.11803v1)

v1 §3–4、表 1 及附录 H：给 reward model 置信和语义熵特征后再 PPO，分别检查三个 ID 与一个 OOD 的事实性对照，以及不确定性估计的 AUROC。置信受 teacher、样本与 evaluator 影响，拒答提升不证真实知识边界；额外采样和 calibration 不是零代价，未授权用其替代独立证据。

### [Wonderful Matrices](https://arxiv.org/html/2412.11834v1)

v1 Position Encoding / Rotational Position Embedding 与局部实验：有针对 SSD 表示的 RoPE 结合，以及单独的 mask 检索与 expert retrieval 展示。本文只取相位/状态可共用的设计选择；合成 MQAR 与计时不能合并证明混合模型预训练或大规模服务收益，未把各支路相加当全模型结果。

### [Systems Trade-offs in RAG Inference](https://arxiv.org/html/2412.11854v1)

v1 §III–IV、图 2–3：BGE Large/Gemma2-9B，512 输入/128 输出、batch 32、只检索一次，对 1 亿 Common Crawl chunks 的 HNSW-SQ、IVF-SQ/PQ 做工作量分解；本配置实测/建模的 TTFT 变化不是任何 RAG 的固定倍数。相近 recall 不等同最终回答质量；更大存储和并发策略不能从单链 profile 外推，检索可独立扩缩并须测尾部。

### [Transformers Use Causal World Models in Maze-Solving Tasks](https://arxiv.org/html/2412.11867v1)

v1 §2–4/图 6–10：在合成 shortest-path maze 上比较不同位置编码，semicolon 汇集连接，SAE 解码与 attention circuit 对照；用原表征重建和开关 feature 检验路径重规划，有引入与删除不对称和长度失配。supports toy task 中的因果使用，不能从线性可读或这种干预推出通用世界模型、跨域语义或持续环境状态。

### [RetroLLM](https://arxiv.org/html/2412.11919v1)

v1 §2.2/§3.1–3.3、表 1–3、§7：把原文连续证据而非 corpus 全段/DocID 作为生成对象。全库朴素 prefix 限制在表 3 甚至比不约束更差；线索先圈文档，reranker 评未来窗口以修正下一 token。五个 QA 任务的证据可支持这一 false-pruning 边界，但词串存在不等相关、事实、授权或答案支持；原文仍依线索扩写、索引、重排，较 naive RAG 稍慢。Ch76 原有合法 ID/prefix 与原文回读；新段落加入另一解码消费者的证据资格和误剪枝，独立写后确认权限、版本与全费没有被跳过。

### [Precise Length Control in Large Language Models](https://arxiv.org/html/2412.11937v1)

v1 §3–5/§7、图 2–5：LDPE/ORPE 添加倒计时位置，Max New Tokens++ 用上限条件而非要求填满。Mistral 7B/Llama3 8B 的 QA、摘要相对 prompt-only 与 prompt-tuned 语言条件比较，接近目标不等硬保证；不同 tokenizer 不能交换字数。仍要保硬上限、验证质量与异常输出，不按均值签 SLO。

### [MAPS](https://arxiv.org/html/2412.11965v1)

v1 §2–4、表 1–2：从 QK/OV 在词空间的矩阵读出关系，以模型实际输出的相关性与基于目标关系／随机头的干预互证。受控关系显著不代表单头在任意上下文唯一实现功能，空间多 token 投影、模板任务与联消融改变解释域；不由参数可读性直接保证部署控制。

### [Emma-X](https://arxiv.org/html/2412.11974v1)

v1 §3.1–3.3/§4、表 1–2、Limitations：把 BridgeV2 按夹爪和运动分段，加上未来 2D/3D 约束和 grounded reasoning 监督；12 个 WidowX-250 真机任务与 OpenVLA/ECoT 不同。语义标签、动作时序和质量需分验，约 10 倍 reasoning tokens、遮挡失误与单平台泛化限制都保留；不声称实时控制、任意硬件安全或单一模块因果。

### [SpeechPrune](https://arxiv.org/html/2412.12009v1)

v1 §III–IV / 表 I：SPIRAL 的约 90 秒长音频，Qwen2-Audio 原条件裁前 30 秒，方法在整个可见音频内先选等长输入再压缩，须与随机非连续和裁块比较；因此对原基线的差额也含访问覆盖变化。Quadro RTX6000 实测局部 prefill，FLOPs/显存部分为估算，不推从端到端响应、跨语音任务保真或关键声学词必不漏。

### [SepLLM](https://arxiv.org/html/2412.12094v1)

v1 §3–4/图 3–4、表 1–2：分四类 KV 处理近窗与旧分隔符，不是第二次把全部旧文本无损重编码。Llama-3-8B-Instruct 的免训 GSM8K-CoT/MMLU 与从头训练分表，不外推为一般 precision、请求 tail 或精确可回忆 400 万 token。分隔符 tokenization, 缓存上限与 workload 决定折中，注意力高不证明语义充分性。

### [CausalFusion](https://arxiv.org/html/2412.12095v1)

v1 §3–6、表 1–4：in-context DiT 控制参数形状后，固定训练分组数在切换推理分组数时明显失配；随机／衰减地覆盖 AR groups 允许更多运行点但不保证等质量或同比例加速。类条件 ImageNet 与联合图文演示的训练与采样分母不同，正确读法是两轴可调且需要同协议实测。Ch24 已以训练混合 block widths/共享 AR–diffusion survivor 和固定宽度回退承载同类长期边界，本次保留这份早期连续 latent 证据，不新增段落。

### [ReDrafter v5 重要修订](https://arxiv.org/html/2403.09919v5)

当日替换，[v4](https://arxiv.org/html/2403.09919v4) 与 v5 仅为定位变更对照：v4 §4.2 的 TensorRT-LLM 并发率与 TP 表在 v5 缺席；v5 §4.1 表 1 的 H100、PyTorch、Vicuna、MT-Bench 结果收窄了原文速度声明，33B 仍可能落后 EAGLE。核心 RNN/topological tree 前缀合并并非新发，未当作撤回整篇；同版部署不取旧表，也不拿之后单独发布的集成补齐本次 v5 缺席。报告不引用无法绑定完整服务条件的倍率。

### [SAM Decoding v3 重要修订](https://arxiv.org/html/2411.10666v3)

同日替换，初稿见 [11-20 日报](../../11/20/README.md)；v3 §3.4/§4/§7及附录 B–C 的 workload 对照扩大，纯后缀表与 EAGLE-2 组合分别看。Vicuna 训练生成语料与短后缀门限是特定条件，语料重叠和任务分布决定命中；附录不能把近似调度阈值推广成普遍常数或各配置等效。Ch48 已解释历史检索只提 proposal、验证另付费且取决于分布，保留修订新增的比较，不改 Books。

### [Teola v2 重要修订](https://arxiv.org/html/2407.00326v2)

同日替换；[v1](https://arxiv.org/html/2407.00326v1) 已具细粒度 DAG/并行和流水，v2 补 §5.3/§7.1–7.2 图 8/9。Contextual retrieval 的 chunk contextualizer 仍是未能由图级优化消除的主要开销；共置实验是两个 TruthfulQA RAG 应用、Llama-2-13B、每应用 3 req/s、相对 LlamaDistPC 的平均延迟，没有跨应用 KV 共享/优先级调度。修订是证据边界而不是新调度机制，不移用之后正式 ASPLOS 的 v3。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 腾讯混元整源及不可分材料、用户暂停的单项 OpenReview：均未查询或替代恢复。只有恢复对应授权才重开相应来源，不追其他渠道。
- [智谱 Research](https://www.zhipuai.cn/zh/research)和 [MiniMax 历史技术发布](https://www.minimax.io/blog)：现代目录与定日搜索均不能恢复目标日的同期相关历史段。取得同日原始技术目录/存档或具体带公开日期的机制正文，才只重开对应的 §2。

窗外线索，不阻塞本窗：OpenAI [Day 9](https://www.youtube.com/watch?v=14leJ1fg4Pw) `datePublished=2024-12-17T14:27:06-08:00`，与同期活动当地 12-17、北京时间 12-18 相符；其 [o1 / Realtime / preference fine-tuning 技术公告](https://openai.com/index/o1-and-new-tools-for-developers/)保留给 12-19 Daily，不能按 UTC 午夜 RSS 占位时间改归。Anthropic [Alignment Faking](https://www.anthropic.com/research/alignment-faking)按官方 12-18 标签留给适当窗口。ReDrafter [Apple 工程公告](https://machinelearning.apple.com/research/redrafter-nvidia-tensorrt-llm)及 [NVIDIA 同题工程说明](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-now-supports-recurrent-drafting-for-optimizing-llm-inference/)标当地 12-18；请真实归属日单独核首次公开时区和具体发布产物，不与 arXiv v5 共账。

## 6. 复核

复核者：主协调（非本日报作者）；Ch30、Ch76 写后复核由未改书的日报作者完成。

结论：通过

核查 47 行的家族、归属、证据位置、审阅深度及 Books 处置；42 条 arXiv 链接全部与原榜分段匹配（39 首稿、3 替换），其余为 5 个具名机构事件。检查 Veo 2 不等时长的比较、Imagen 001/002 §D 三轴与锚点、FACTS 的合格门、语音 Search 接入的 rollout 边界；配套评价原件不各立发布时间。检验 CausalFusion 的分组失配、ReDrafter 删表与收窄声明、SAM 和 Teola 替换增量；以 FLAME、无实质修订的 LCM、既有工作坊论文、领域应用和非独立因果对照作代表排除复核。Ch30 的冻结浅层与训练采样、Ch76 的子串约束与误剪枝均核实际段落和降级路径。未复现、未遍历宽榜、不将 §5 当作覆盖。V3、引用和空白检查通过。
