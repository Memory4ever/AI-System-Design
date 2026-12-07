# Daily Research — 2025-08-26

**规范：** V3
**窗口：** 2025-08-25 ～ 2025-08-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-24T09:30:19+08:00

## 1. 结论

本窗官方 CS 公告有 391 New、46 Cross、244 Replacement，合计 681 个不同条目，不是候选数。26 个已独立准入家族：23 个 arXiv 家族（20 个 CS New、1 个 EESS New、2 个重要修订），另有 ERNIE 的 3 个合入修复。21 项已完成标准审阅、4 项完成受影响范围的深入审阅；AgentFly 缺必要对照，单独隔离。25 项已审材料中，5 项已有覆盖、20 项仅报告，未写书稿；三项 ERNIE 修复不改变对应章节的长期设计判断。

两种扩散缓存提出了不同的选择：FoCa 在既定采样时点重构中间特征，OmniCache 先挑复用时点再纠正复用扰动；两者的实测都不能用 FLOPs 或省去的前向次数替代质量与时延的同台对照。VLA 的两项仿真结果也说明，重规划的帮助与任务难度相关，识别错误前提的能力不能代替正常任务的成功率。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 08-31 历史帧](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/)首屏 9 个有日标卡；定点另核 08-25 教育合作和 Business 连接器 | 已检查 | 首屏 08-27/08-22 夹窗；两具名条目未披露主线机制，不外推全站 |
| SRC-ANTHROPIC | [当窗 Research 历史帧](https://web.archive.org/web/20250825031629id_/https://www.anthropic.com/research)及 [Chrome 试点](https://www.anthropic.com/news/claude-for-chrome)日期字段和受控初试范围 | 已检查 | 历史帧到 BJT 11:16；具名材料只支持 1,000 名 Max 用户的计划试点，未采用攻击证据、推断防护效果或倒填后续开放 |
| SRC-GOOGLE-AI | [Research Blog 08 月](https://research.google/blog/2025/08/) 08-26/08-21 夹窗；[DeepMind 选编](https://deepmind.google/research/publications/page/2/)与 [Pubs 08-29 历史帧](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/)；[NotebookLM 08-25](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebook-lm-audio-video-overviews-more-languages-longer-content/)为语言与输出范围 rollout | 受阻 | 具名产品公告未披露方法差额；正式 Pubs 当日题目日期配对未恢复 |
| SRC-META-AI | [当窗 Research 历史帧](https://web.archive.org/web/20250825021619id_/https://ai.meta.com/research/)、[官方 Publications 第 7 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=7) 09-02/08-22 夹窗；定点 [DeepConf](https://ai.meta.com/research/publications/deep-think-with-confidence/) 08-22 | 已检查 | 仅覆盖正式目录可见夹窗及具名旧资料，不将展示位、后来发表或窗外论文重计 |
| SRC-QWEN | [Blog 首屏](https://qwenlm.github.io/blog/) 09-23/08-19 夹窗；[本窗 Image-Edit 制品 diff](https://huggingface.co/Qwen/Qwen-Image-Edit/commit/d74a782e4d5fae8d0ccbab7f352a10f407cf3e8d) | 已检查 | 具名模型卡只添招聘段，无机制或权重变化；不外推其它制品 |
| SRC-DEEPSEEK | [API changelog](https://api-docs.deepseek.com/updates/) 09-22/08-21，V3/R1 两默认分支限窗 API 200 空数组；[V3.1 原发布](https://www.deepseek.com/news/deepseek-v3-1/) 08-21，两个制品主历史 08-26/08-22 夹窗 | 已检查 | 只覆盖这些公开入口；08-26 UE8M0 配置在本窗外 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 09-05/08-22；Kimi-K2 默认分支限窗 HTTP 200 空数组 | 已检查 | 只覆盖上述可见流和主仓分支 |
| SRC-TENCENT-HUNYUAN | 用户要求完全停查，本轮零请求 | 受阻 | 只在用户明确恢复后重开，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当前分页到底仅到 2025-12-07；GLM-4.5 窗内 [55698559](https://github.com/zai-org/GLM-4.5/commit/55698559d132c095e1d85b821cc11fe8062fdd98)只有依赖声明；[08-25 公示](https://www.zhipuai.cn/zh/news/97)为联盟会议治理 | 受阻 | 目标日历史主目录仍缺；依赖声明不证明运行兼容性或模型变化 |
| SRC-BYTEDANCE-SEED | 论文/Blog 官方 2025 页 0 实得 18/15 项，分别 09-01/08-13、09-09/08-21 夹窗，见[执行附件](../_sources/daily-20250826/SOURCES.md) | 已检查 | 只覆盖两可见主题列表，不把日期标签当秒级上线 |
| SRC-BAIDU-ERNIE | [中文 Blog 第 2 页](https://ernie.baidu.com/blog/zh/page/2/) 09-12/08-14；九条提交线索及[三个已独立准入的公开合入事件](../_sources/daily-20250826/SOURCES.md#ernie-公开合入定点) | 已检查 | #1182 与开发分支等价补丁不重复计；仅支持合入与静态改动，不证明运行 |
| SRC-XIAOMI-MIMO | [官网 Papers](https://mimo.xiaomi.com/) 09-19/06-04 夹窗；MiMo 默认分支窗内 HTTP 200 空 | 已检查 | 只证所见 Papers 与一个默认分支 |
| SRC-MINIMAX | [技术 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[现有 Agent 技术入口](https://agent.minimax.io/docs/techblog)、MiniMax-M1 当窗主分支及[具名公告](../_sources/daily-20250826/SOURCES.md#本轮作者来源收尾) | 受阻 | 主分支 HTTP 200 空；08-25 是活动截止而非模型发布；中英和 Agent 历史技术切片仍缺 |
| SRC-ARXIV | [当期 CS 三栏与原榜](../_sources/daily-20250826/INDEPENDENT_ENTRY_20261123.md)、12 类主题定点和 EESS 仅查 RFSQ；[23 家族窄处置及分层抽查](../_sources/daily-20250826/INDEPENDENT_TAIL_ENTRY_20261123.md#成稿读回与机构准入) | 已检查 | 代表排除按主题与修订信号抽检，不代表 681 项全读 |

来源抽样：作者读回 CS 三栏、RFSQ 的 EESS 主类 New、Seed 两组官方切片的条数和停止游标、智谱分页的终点字段；独立回执另抽 Qwen、Kimi、ERNIE 的日期夹窗，复核三项历史目录外缺。排除项的样本、范围和限制见[来源附件](../_sources/daily-20250826/SOURCES.md#日级收尾抽样)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SurfaceLogicKV](https://arxiv.org/html/2508.15806v1) | 2025-08-25 | 按任务与头/层区分 KV 保留；2+2+2=6 | 标准完成 | 仅报告：Ch45 的容量归属不变；头分类和名义保留量不等实际状态费用 |
| [跨词表 KL 自蒸馏](https://arxiv.org/html/2508.15807v1) | 2025-08-25 | 词表不同时先定义可对齐事件再量蒸馏；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 跨词表概率事件](../../../../books/part-02-model/11-tokenizer.md#跨词表监督需要重新定义概率事件)已给出有效支持与投影边界，论文添局部对照 |
| [TPLA](https://arxiv.org/html/2508.15881v1) | 2025-08-25 | 分离精确正交改写、latent 分片近似和分离部署；2+2+2=6 | 标准完成 | 仅报告：Ch45 容量账及 Ch44 阶段独立，不能将局部计时提升为无损方案 |
| [CommonKV](https://arxiv.org/html/2508.16134v1) | 2025-08-25 | 分开跨层权重分解、状态共享和可变预算；2+2+2=6 | 标准完成 | 仅报告：有局部质量取舍，未把名义压缩配平成生产驻留和全链费用 |
| [SpecVLM](https://arxiv.org/html/2508.16201v1) | 2025-08-25 | 近似的草稿视频上下文与完整 target 验证义务分开；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 草稿与目标](../../../../books/part-05-inference-system/48-speculative-decoding.md#草稿模型和目标模型)，仅添视频台架读数 |
| [GreenLLM](https://arxiv.org/html/2508.16449v1) | 2025-08-25 | 分隔输入排队后以阶段 SLO 预算选择时钟；2+2+2=6 | 标准完成 | 仅报告：Ch56 的阶段 SLO/调频分责不变，回放条件不定通用时钟策略 |
| [RL 与 SFT 的表示及 OOD 对照](https://arxiv.org/html/2508.16546v1) | 2025-08-25 | 同一游戏的新题与谱干预可分开验局部转移；2+2+2=6 | 标准完成 | 仅报告：Ch31 不把局部方向干预写成 RL 恢复全部通用能力 |
| [SCOPE](https://arxiv.org/html/2508.15813v1) | 2025-08-25 | 生成重写是删除上下文 token 的另一个费用/保真选择；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75 压缩机制](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制)已区分删除、生成改写与实际预算 |
| [Z-Pruner](https://arxiv.org/html/2508.15828v1) | 2025-08-25 | 静态权重偏离度与校准激活联合做剪枝选择；2+1+2=5 | 标准完成 | 仅报告：非结构化掩码与离线用时不证明 Ch49 运行时能使用稀疏格式或 kernel |
| [AgentFly](https://arxiv.org/abs/2508.16153v1) | 2025-08-25 | 固定底座与可更新记忆、选择器不同；2+1+2=5 | 受阻 | 暂缓：本窗未取得同底座、非工具执行、可隔离记忆/选择器的留出对照，见 §5 |
| [多轮自修正](https://arxiv.org/html/2508.16456v1) | 2025-08-25 | 把正确改错与修对一起计入跨轮准确率；2+1+2=5 | 标准完成 | 仅报告：Ch80 停止策略不由估计的稳定转移代签，不增无限轮理论段 |
| [HyperFlexis](https://arxiv.org/html/2508.15919v1) | 2025-08-25 | 请求级 SLO 调度、P/D 容量调整与权重装载就绪分账；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 权重与请求状态](../../../../books/part-05-inference-system/55-pd-disaggregation.md#model-switch-不能把-weight-state-与-request-state-混成一次迁移)，本窗添 Ascend 局部对照 |
| [DRP v3 重要修订](https://arxiv.org/html/2505.13975v3) | 2025-08-25 | 重要修订：相对 [v2](https://arxiv.org/html/2505.13975v2) 新增不分解对照，只处理本窗事件，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 示教轨迹的结构与终值](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效)，新增消融不改变现有选择门 |
| [Jet-Nemotron](https://arxiv.org/html/2508.15884v1) | 2025-08-25 | 把迁移时保留全注意力的层位和线性块的硬件执行成本一起选择；2+2+2=6 | 标准完成 | 仅报告：`MODEL-LONG-CONTEXT` 的显式历史与线性状态取舍不由 64K 饱和批次替代 |
| [FoCa](https://arxiv.org/html/2508.16211v1) | 2025-08-25 | 用预测与校准替代部分 DiT 特征重算，而非删去相同数量的采样步；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，只采 FLUX 条件下的近似推理读数 |
| [OmniCache](https://arxiv.org/html/2508.16212v1) | 2025-08-25 | 轨迹几何选复用时点、步内校正各自承担误差，不能以相似度同时代签；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，蒸馏视频台架不签无损或全域适用 |
| [OPERA](https://arxiv.org/html/2508.16438v1) | 2025-08-25 | 以固定架构训练对照和拆模块对照分别估计静态多跳问答收益；2+2+2=6 | 标准完成 | 仅报告：`AGENT-RAG`，答案 EM 不能代替证据充分性或在线执行可靠性 |
| [FLAMES](https://arxiv.org/html/2508.16514v1) | 2025-08-25 | 固定合成起点后区分答案精选与训练题目保留率；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DATA`，不能由数学 SFT 的比较规定普遍的过滤阈值 |
| [Spatial Policy](https://arxiv.org/html/2508.15874v1) | 2025-08-25 | 区分空间计划表示、生成阶段重规划和基于执行反馈的重规划；2+1+2=5 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA`，普通仿真消融不代物理闭环验收 |
| [IVA](https://arxiv.org/html/2508.16292v1) | 2025-08-25 | 把错误前提检测与正常任务成功率分表比较，暴露总体分掩盖的反侧；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA`，不把限定场景的拒绝评测认作开放环境安全验证 |
| [MV-RAG](https://arxiv.org/html/2508.16577v1) | 2025-08-25 | 用扰动后的多视角条件训练，再按检索可信代理混合文本与检索条件；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，稀有物体的重渲染一致性不是真实三维测量 |
| [非对称矩阵感知 v2 重要修订](https://arxiv.org/html/2309.01796v2) | 2025-08-25 | 重要修订：相对 [v1](https://arxiv.org/pdf/2309.01796v1) 新增独立重采高斯测量下的 mini-batch SGD 界，不重复评分 | 深入完成 | 仅报告：`WORLDVIEW-WHY-MODELS-LEARN`，定理依赖测量可重采与低秩结构，不改一般训练解释 |
| [RFSQ](https://arxiv.org/html/2508.15860v1) | 2025-08-25 | 固定四级 FSQ 时，用逐级学习的尺度处理后级残差过小；2+1+2=5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION`，同结构的图像重建对照不足以改变 Ch23 实际码率与解码状态的判断 |
| [ERNIE #1160：稀疏输出头与 loss 的接口修复](https://github.com/PaddlePaddle/ERNIE/pull/1160) | 2025-08-25 | 接入 sparse-only 时同步修改 VL 的张量生产、PP 载荷与 loss 消费；2+2+2=6 | 深入完成 | 仅报告：`TRAIN-PIPELINE-PARALLEL`，限定于这次实现纠错，无新的通用调度或通信机制 |
| [ERNIE #1168：视觉 LoRA 目标和重算范围](https://github.com/PaddlePaddle/ERNIE/pull/1168) | 2025-08-25 | 同时更改视觉适配器目标集合与有视觉输入时的重算范围，两者需分开验收；2+1+2=5 | 标准完成 | 仅报告：`TRAIN-LORA`，特定实现的匹配范围与重算位置改变，不构成新的训练或泛化结论 |
| [ERNIE #1182：异步 checkpoint 入口约束](https://github.com/PaddlePaddle/ERNIE/pull/1182) | 2025-08-25 | 移除 VL trainer 在调用父类前把异步保存绑定到分片保存和分片装载的本地开关；2+1+2=5 | 深入完成 | 仅报告：`TRAIN-CHECKPOINT`，入口接受配置不等写入已提交、格式兼容或能精确恢复 |

## 4. 证据与知识整合

### [SurfaceLogicKV](https://arxiv.org/html/2508.15806v1)

New #21，v1 §§3.2–3.4、Fig. 2、Table 1。先用已知 needle 片段上的 attention 概率质量刻画头行为，再用合成分数分配头/层的固定与动态额度；这不要求线上任务已知目标标签，也不把头属性读作互斥或语义功能分区。另在 KV 超预算时保留近期窗，由窗内查询给较早的 KV 打分后选留；这是额度内的淘汰，不是头分类。Table 1 的 123B Mistral-Large-Instruct-2411、KV Size 64、β=1.351，QA 平均 30.86 对 HeadKV-R2 的 28.41；不受相同额度限制的 FullKV 为 37.83。长依赖均值只从 11.30 到 11.35，Info. Retrieval 反从 16.84 降至 16.26。评价限同一名义预算下的任务质量，不能推出相同物理字节、吞吐或在线收益；Ch45 仍先定位状态容量，分组打分的成本和漂移无足够证据写成通用控制器。

### [跨词表 KL 自蒸馏](https://arxiv.org/html/2508.15807v1)

New #22，v1 §3/Fig. 7、Table 1、附录 C。保留相同序列的对齐位置及分叉片段的首 token；在做该项 KL 的 softmax 前去掉学生新词表的行，只比较共同支持上的重归一化分布。该约束用于先适配新 embedding，再比较后续 LoRA 或论文所用的顺序全量微调；不是对整段字节事件的等价蒸馏。Table 1 的均值初始化 KL+CE 再 LoRA 是 BigCodeBench 21.14%、DS-1000 36.60%，未扩词表的基座为 20.84%、31.75%，表给合并比较 p=0.084，不称显著优于基座；随机初始化的 LoRA 两臂 BigCodeBench 反为 KL+CE 12.62% 对 CE 16.93%。全量微调的均值初始化两臂 DS-1000 也反向（31.65% 对 32.72%）。[Ch11](../../../../books/part-02-model/11-tokenizer.md#跨词表监督需要重新定义概率事件)已有投影、提交点和回退约束，本文未另证可无损换词表或节省全链费用。

### [TPLA](https://arxiv.org/html/2508.15881v1)

New #82，v1 §§3–4、§5/Table 2、§5.4。等价限未分片的正交重写：经参数吸收仍保持相应内积。切 latent 后，以局部缩放/局部 softmax 近似全局，不因 AllReduce 恢复原来全局 softmax。TP2 的示例每卡是 64+256 维而非 MLA 的 64+512，但不能由 320/576 直接宣布整服务总显存比例；双 H800/FA3 的 BF16 计时隔离注意力路径、去 MoE，不是完整服务。计算受限的 prefill 若保同样分片反而承受每卡更多 head 计算，分离方案让 prefill 保 MLA 头分片、decode 才切 latent。Table 2 DeepSeek-V3 LongBench 平均 58.19（MLA）、44.52（直接 TPLA）、56.04（PD 分离），不是无损；DeepSeek-V2-Lite 的对齐训练另立一臂。现有 [Ch45 TP 与 KV](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先判断哪一种状态超出容量再选择-tp-或-kv-compression) 对物理驻留分账仍有效，只报告此近似和隔离条件。

### [CommonKV](https://arxiv.org/html/2508.16134v1)

New #192，v1 方法、Tables 1–2。相邻层 KV 投影一起做离线低秩分解，形成部分共享投影以及可被合并的 latent；以余弦相似度决定不同层的分配，不是假定任意层的 KV 等值。Table 1 的 Mistral-v0.2-7B-Instruct，压缩比 0.5 档平均分 Palu 68.21、CommonKV 70.57，Full KV 未压缩为 73.07；LongBench 摘要列的该档 CommonKV 24.36 低于 Palu 26.31，不能以总均分覆盖反侧。ThinK 仅压 key，作者的比例取 K/V 平均，比例相同不自动等实际 bytes、突发回收或读时成本。组合量化/淘汰不替单 SVD 反证。不将共享参数当共享物理页或无损状态，Ch45 仅报告。

### [SpecVLM](https://arxiv.org/html/2508.16201v1)

New #232，v1 §4/附录 A、Tables 1–2。剪的是 draft 的视频上下文；target 仍取原视频，以原验证路径决定提交。该条件与采样验证规则要独立审计，论文运行 8 张 A100、每题 target greedy 生成 256 token，不能认证一般采样同分布。Table 1 的 LLaVA-OneVision 72B–7B 在 VideoDetailedCaption，Vanilla 2.94、SD-Tree 6.12、SD-Rand 7.36、SpecVLM 7.88 token/s；SpecVLM 接受长 3.48 仍低于 SD-Tree 3.68，速度不能全归接受率，计算草稿和 attention 取数都收费。7B 自投机同任务 SD-Tree 反低于 vanilla（11.25 对 13.31 token/s）；Table 2 另为不同模型/视频协议，不能并用倍率。只在该批测条件说解码，不推线上端到端。[Ch48 草稿与目标](../../../../books/part-05-inference-system/48-speculative-decoding.md#草稿模型和目标模型) 已分提案近似与验证义务。

### [GreenLLM](https://arxiv.org/html/2508.16449v1)

New #337，v1 §§3–5/Tables 3–4。按输入长度分流与 prefill 建模、decode 反馈调频分开，PrefillSplit 只作分流对照。A100 台架用生产历史 trace 重放，Azure 回放降采样，不能叫在线生产对照。Table 3 的 Qwen3-14B/Alibaba chat：1 QPS GreenLLM 报总能耗节省 27.52%，TTFT/TBT 达标 98.9%/99.6%；10 QPS 只省 6.78%，达标 88.2%/90.9%。同 10 QPS 的 DefaultNV 为 84.9%/90.7%，PrefillSplit 89.1%/91.3%，故不能说任何对照下都更守 SLO。短中 TTFT 阈值 400 ms、长为 2 s，TBT 100 ms，按请求形状和设定单独解释；以表中绝对达标率和同配置能耗作准，不将摘要 3.5% 无条件复写为全域 SLO 保证。保 Ch56 的阶段分责与限制，仅报告。

### [RL 与 SFT 的表示及 OOD 对照](https://arxiv.org/html/2508.16546v1)

New #380，v1 §§3.1–3.2、§4.3/Figs. 5–7。Llama-3.2-11B 在受测游戏中从 OOD 表现择优的中间 SFT checkpoint 得 17.52%，最终 SFT 为 8.97%；中间 checkpoint 不是盲选，训练过程 Fig. 2 记录的 loss 也不是逐点生成准确率。Fig. 7 将 RL checkpoint 的方向换回 SFT 方向，同一模型受测 OOD 准确率由 16.2% 到 10.6%；Fig. 5 同时显示还原部分中间层方向可伤同分布表现。两类干预支持这个任务下方向改变与结果相关且可干预，不证明知识只编码于特定层、RL 必然只恢复既有知识，或能外推新任务。没有通用 checkpoint 选择或额外训练成本证据，Ch31 仅报告。

### [SCOPE](https://arxiv.org/html/2508.15813v1)

New #27，v1 §3、§4/Table 2。先按语义分块和分档预算再生成短稿，最后按原序装配；保关键词也不等保住主张、数值关系或证据出处。GovReport 摘要、GPT-4o-mini 在 5× 目标档的 ROUGE-L 为 19.20，对 LLMLingua-2 的 18.15；2× 档则为 19.58 对 19.71，且原文路径 20.25 不属同预算。§4 衡量经过压缩的下游任务质量，非包含 embedding、chunk summary 与最终模型的请求计时；没有这些费用不能把短输入换成净加速。[Ch75](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制)已保生成漂移、实际预算与回原文条件。

### [Z-Pruner](https://arxiv.org/html/2508.15828v1)

New #41，v1 §§III–IV/Tables I–II。把权重基于统计分布的偏离度与校准激活用于选择一次性非结构化掩码，不重新训练。在 50% 稀疏率，WikiText-2 的 LLaMA-2 7B perplexity 6.74 对 SparseGPT 7.01；同表 OPT 1.3B 是 17.74 对 17.55，方向反过来。Table II 相同 7B、166 条校准样本的 11.81 对 35.15 分钟只量剪枝过程，Magnitude 更短（4.51 分钟）。不把零权重率等同物理表示、稀疏计算可达或线上推理更快；对 Ch49 不另写运行时承诺。

### [多轮自修正](https://arxiv.org/html/2508.16456v1)

New #341，v1 §2/Eq. 8、§3/Fig. 1、附录 C/D。正确人口继续正确的比例为 CL，错误人口转正确为 CS；一轮净变化须同时算修对和把原本正确的答案改错。在 CL、CS 跨轮近似不变且收敛条件满足时，固定点为 CS/(1−CL+CS)：初值高过固定点反会下降，不能将其无条件称为逐轮上界或保底。Fig. 1 在 Llama3-8B-Instruct、每题五份样本和五轮的条件下，用一轮估计的参数与多轮曲线比较；附录 C 的稳定性是所观察配置，不认证 prompt 或任务切换。理想 oracle 不是同模型自评，原文亦未把反复调用变成免费；Ch80 仍需要独立验收和有限重试。

### [AgentFly](https://arxiv.org/abs/2508.16153v1)

New #203，精确 v1，作者停止点是 §5 的实证限制。[v1 Table 5](https://arxiv.org/html/2508.16153v1) 的 SimpleQA 虽是良性题集，名为 Offline Executor 的是参照臂，并不是同底座非执行条件下有/无记忆及选择器的成对评测；记忆消融属于另一运行条件，不能从中拼出纯离线效果。保身份和准入判断，不采用其聚合跑分、执行细节或后续版；不进入 Books。

### [HyperFlexis](https://arxiv.org/html/2508.15919v1)

New #92，v1 §§5–8、Table 2、Figs. 3–5。按 TTFT/TPOT 预算调度请求，与按利用率、等待与队列等调整实例是两条控制路径。P/D 分开调容量，角色改派仍需要可用的阶段连接；扩容先准备未装权重的运行时，从活的源实例按拓扑搬权重，目标收到后才进运行池，复制失败回磁盘。这条就绪约束不替代在途 KV 已交接，更不是不用预热或通信。四台各八张 Ascend NPU、FP16/BF16，Table 2 的 Qwen32B（TP2）扩容测量为 D2D 2.05 s、CPU 19.41 s、磁盘 28.84 s；19.39× 最大值是另一 Llama70B 磁盘臂，不是请求净加速。每类 300 个请求、Poisson 到达的多任务台架中，Fig. 4 的 Qwen7B 分离扩容资源成本略高于 RR-PD；低负载延迟也并非必降。没有独立测到供方争用下的生产尾延迟及故障接管收益。已有 [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#model-switch-不能把-weight-state-与-request-state-混成一次迁移) 区分复用权重、KV 所有权与拓扑/带宽，[Ch56 按 SLO 的实例分档](../../../../books/part-05-inference-system/56-inference-scheduling.md)不由权重装载计时代签；不新增独立机制段。

### [DRP v3 重要修订](https://arxiv.org/html/2505.13975v3)

Replacement #573，不重复评分。对读 [v2](https://arxiv.org/html/2505.13975v2) 与 v3 的 Table 2、§6.1 和分解说明：旧 7B Base、默认步切分、按技能分解三臂及 Table 1 主结果均不再记为本窗新增；v3 同 DRP 框架仅在此表补了「不分解」臂。GSM8K 不分解 91.0%/434 token，默认切分 92.7%/350，DRP 94.1%/328；AIME24 分别 13/30、6201，14/30、4678，15/30、4966，默认反而最短。新增比较支持在该学生与数学数据下同时监测组织方式、正确率和长度，不把步数差当独立因果，不把生成 token 当教师离线修订与学生训练的总成本。已有 [Ch29](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效) 分离终答正确、轨迹结构和留出验收；仅补当窗对照，不另起 Books 段。

### [Jet-Nemotron](https://arxiv.org/html/2508.15884v1)

New #84，v1 §2、§3.1、Tables 3/6、附录 A.2–A.3。冻结既有 MLP，在预训练模型上搜索保留何处的全注意力、哪些层换线性块，再按目标硬件筛选候选；冻结不是免搜索或免继续训练。64K、单 H100、Transformers 4.52.0 下，2B 与 Qwen3-1.7B-Base 分别报 2,885 和 61 token/s，但 batch 分别是 128 与 8，prefill chunk 也不同，量的是各自显存约束下的最大 decode 吞吐，不是等并发、等延迟或 256K 峰值。Table 6 的检索均分 2B 仍落后 Qwen3-1.7B-Base；附录还单列搜索及两个继续训练阶段的 H100 小时。保留这组有条件的架构迁移结果，不将其写成 Ch22 中线性状态对显式历史的等价替换。

### [FoCa](https://arxiv.org/html/2508.16211v1)

New #237，v1 Method、[Table 1](https://arxiv.org/html/2508.16211v1#S4.T1)。用近期缓存的 DiT 特征做多步预测，并校准较远跳步的近似；保持采样轨迹时点，不是请求间 KV，也不是简单少采样步。只采 FLUX.1-dev 50 步 DrawBench：基础臂 25.82 s、3719.50 TFLOPs、ImageReward 0.9898、CLIP 32.404；FoCa 间隔 5 为 7.46 s、893.54 TFLOPs、1.0029、32.948。直接减到 22% 步更快（6.04 s），但两质量代理下降（0.8183、31.772）。墙钟 3.46× 与 FLOPs 4.16× 不互换；表未同时披露硬件、精度、batch 与并发（Not Disclosed），不推服务收益或无损。

### [OmniCache](https://arxiv.org/html/2508.16212v1)

New #238，v1 §§3.2–3.3、§4/Tables 2、4。先用轨迹曲率避开敏感去噪阶段，再对复用引入的噪声做校正与过滤；相邻特征相似不等终态误差可逆。RTX 4090、16 步 CogVideoX-5b-I2V-distill 的 100 个视频中，原模型、适配 AdaCache、OmniCache 的 Q-Align 分别为 0.790、0.770、0.792，报告速度比分别 1.00×、1.33×、1.45×，两缓存臂的复用步数不相同（平均 4 步与 5 步）。Table 4 固定复用 5 步时，Q-Align 从单复用 0.778 到加校正 0.788、再加过滤 0.792；§4.2 的人评文本遵从差额为负，不能由代理略升宣告无损。只记该近似条件，不外推其它视频模型或生产并发。

### [OPERA](https://arxiv.org/html/2508.16438v1)

New #331，v1 §§3–4、Table 2，只采固定语料的静态多跳 QA。问题分解、查不到时的查询改写和答题时使用证据分工；MuSiQue 中，同 OPERA 架构下 GRPO 为 34.8% EM、分模块 MAPGRPO 为 39.7%，另一路模块消融去掉规划后为 17.1%。不能将两种对照相加，也不能由删模块的下降推断所有改进来自规划或训练费用相同。终答 EM 不审计逐跳证据是否充分，也不测开放工具环境。只为 Ch76 保留离线的架构与训练分离对照。

### [FLAMES](https://arxiv.org/html/2508.16514v1)

New #367，v1 §§4–5.1 的质量控制实验。同一批 15 万合成题、每题三份解，给 DeepSeek-Math-7B 做筛选后 SFT。多数一致才保留，与无多数时仍保首解，相差额外约 6 万题；后者在作者变化覆盖实验中更好，但不是等训练 token 或等训练费对照。另有等 4.5 万条的子采样对照，MATH 上高可靠答案仍有价值，GSM8K 的趋势不完全相同；作者后续也因开销选择仅取首解。说明过滤同时在选择标签质量和题目人口，到此不推噪声有益的普遍法则、通用阈值或在线 RL 收益。

### [Spatial Policy](https://arxiv.org/html/2508.15874v1)

New #77，v1 结构说明与 Table 5，只采抽象接口与普通 Meta-World 仿真。结构化空间计划是条件，生成阶段重规划筛选预测，执行反馈后重规划才消费变化的观察。无重规划、仅生成、两阶段三臂在 Hard 组为 24.0%、24.0%、32.0%，总体为 82.4%、83.4%、86.7%；没有仅执行重规划臂，不能拿总体差分当两阶段独立贡献。追加观察、评价与重规划有费用，不以这一组仿真支持物理安全、可部署性或通用成功率。

### [IVA](https://arxiv.org/html/2508.16292v1)

New #276，v1 §§3–4、Table 1，仅采用假前提识别和真前提成功的配对评价。RLBench 九项普通仿真任务，每项 25 个 episode、单固定种子；真假前提分开判。以普通抽屉任务为例，IVA 域内／域外假前提检测是 100%／80%，基线是 0%／0%，但真实前提任务成功为 32% 对 40%。改进的是这一类错误前提的检测，不能让总体分掩盖真实任务反退，也不证明同样检测率会出现在新环境；不采用实际控制细节或开放环境安全主张。

### [MV-RAG](https://arxiv.org/html/2508.16577v1)

New #391，v1 §§3–4/Tables 1–3。3D 训练用扰动后的多视角参考模拟检索噪声；2D 训练则用检索图预测单张留出图，没有显式相机位姿。推理用无检索基座结果与检索图的相似度选择条件比重，相似度不是物体身份认证，也要支付检索和额外去噪成本。稀有物体集有 196 条样本，Table 2 人评一致性 MOS 4.44、MVDream 3.24，但这里重渲染对照的是检索或生成视图，不拥有真实三维几何。50 个域内对象有参考视图，Table 3 的 MV-RAG PSNR 16.63 仍低于 MVDream 16.95；不把域外相似度与域内测量合成单个收益。仅报告检索噪声和评价权限的有限实证。

### [非对称矩阵感知 v2 重要修订](https://arxiv.org/html/2309.01796v2)

Replacement #447，对读 v1 §2 与 v2 §2.2、Theorem 2.9、附录 E，不重复评分。v1 使用固定测量算子；此次采用的新增结论改为每步独立重采 Gaussian 线性测量，在给定低秩目标、小初始化、步长、扰动与足够批规模条件下给高概率重构误差界。批规模下界对秩、维度、条件数和失败概率显式依赖，误差界仍有扰动项；不等于对同一个固定有限数据集反复抽 mini-batch。理论比较的是测量需求，非同质量墙钟、训练通信或真实 LLM 的隐式偏置。Ch4 保留从可控模型到一般学习的外推边界，只报告这个可重采测量条件。

### [RFSQ](https://arxiv.org/html/2508.15860v1)

[EESS New #2](https://web.archive.org/web/20250825120035id_/https://arxiv.org/list/eess/new)，主类 `eess.IV`、精确 v1；CS Cross #395 为同家族。§3.2–3.3.1 的问题是残差逐级衰减，使后级固定网格难以分辨小变化；Scale 在进入第 k 级 FSQ 前乘该级学习的尺度，式 (7) 逆缩放该级量化贡献再更新残差。§4.1 与 Table 1 只对读同一 128×128 ImageNet 台架、同 encoder/decoder、四级且每级相同网格的 Scale 与 None（无额外尺度调节）：PSNR 22.9 对 22.2 dB，感知损失 0.101 对 0.121，L1 为 0.103 对 0.113。尺度参数及正反缩放有开销，表未报告实际码流、编解码耗时或结果方差；算法 1 的累计式未展开如何将各级尺度用于最终重建，不从式 (7) 推完整解码合同。只采用该重建质量差，不外推同实际码率、跨级比较或可逆 LayerNorm，不写入 Ch23。

### [ERNIE #1160：稀疏输出头与 loss 的接口修复](https://github.com/PaddlePaddle/ERNIE/pull/1160)

`develop` 合入事件为 UTC 08-25 07:20:57；只对读父版和 [`aaa95ccd` 精确 patch](https://github.com/PaddlePaddle/ERNIE/commit/aaa95ccde08917fd383179b6168652aded5088c5.patch) 的受影响处。VL 三个生产点与三个消费点原来只判 `use_recompute_loss_fn`，现在也接纳 `use_sparse_head_and_loss_fn`，由 criterion 消费 hidden state 加 head 参数而不是走预计算 logits 分支。PP 同步修改 head 的 4／8 元组生产、criterion 的解包及其本地 sequence-parallel 配置；对 sparse-only 扩用原重算路径的 LMHead gather 分工，不是新加 gather 算子。证明的是同一开关两侧的静态载荷与责任一致；没有运行前后对照，不证明旧版是否触发实际故障、gather 次数、数值一致或端到端吞吐。只报告这一实现接口修复。

### [ERNIE #1168：视觉 LoRA 目标和重算范围](https://github.com/PaddlePaddle/ERNIE/pull/1168)

`develop` 合入事件为 UTC 08-25 07:20:32。[精确 patch `08fbf8c3`](https://github.com/PaddlePaddle/ERNIE/commit/08fbf8c3e046701b6c1b8b564452b5690eac772f.patch) 引入两项独立差额：在既有 LoRA 目标列表增加 `spatial_linear` 与 `temporal_linear` 各自第 0、2 项的匹配；将原先包住整个视觉 embedding 辅助函数的 full recompute，移到训练态且有图像特征时的 resampler 调用。原外层 offload 参数不再传给这处 wrapper，新位置的 offload 行只是注释。差分能确认匹配与重算包围范围变化；没有单独比较两项，也没有显存、训练费、梯度或泛化实测。Ch30 仍以实际匹配的可训练模块定义 LoRA 更新空间，只保留此实现实例。

### [ERNIE #1182：异步 checkpoint 入口约束](https://github.com/PaddlePaddle/ERNIE/pull/1182)

`release/v1.1` 的公开合入为 UTC 08-25 12:29:05（BJT 20:29:05），[合入 patch `74ebdee6`](https://github.com/PaddlePaddle/ERNIE/commit/74ebdee675a6dd56ff5ddf7112bb2c5326b7951c.patch) 与 [`8aa7bf86`](https://github.com/PaddlePaddle/ERNIE/commit/8aa7bf86525f03449d271bbd5b3362d420e53166.patch) 的 stable patch ID 相同，只计已证的发布分支事件。对读 `pretraining_trainer.py` 的发布分支前后版本：旧构造函数在调用 `paddleformers.trainer.Trainer` 之前，仅当请求 async-save、分片保存和分片装载三个旗标同时为真才保留该请求；新版本删掉本地合取，`use_async_save` 默认仍为 `False`，不是改为默认开启。示例 YAML 删掉显式分片开关，也不证明父级 writer 接受所有配置。补丁里的抽帧默认值变化属于输入预处理，不用于此判断。只证入口不再提前覆盖参数，未核父级各 backend 的支持矩阵、写完或失败行为、格式兼容及恢复实测。[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#异步保存移动了-pause而没有删除-io)仍以一致 snapshot、后台写入完成和失败传播为前提，另有原子提交与可恢复状态约束；本次不改变这些条件，仅报告。

## 5. 缺口与下一步

**本窗终态保留项。** [AgentFly v1](https://arxiv.org/abs/2508.16153v1) 缺少可分离的同底座离线对照，现有处置已获窄独核；不用于正面证据、Books、无遗漏断言或性能／安全保证。只接受作者公开的良性离线留出任务，在固定底座、非工具执行条件下提供可归因的记忆和选择器对照；到时只重开该 v1 命题。

**本窗外部保留。** [Google 正式 Pubs](https://research.google/pubs/)缺目标日题名与日标配对，只凭博客夹窗和 Pubs 年份字段不能确定当日研究事件；接受有日期的官方发布页或目录快照。 [智谱 Research](https://www.zhipuai.cn/zh/research)当前目录分页到 12-07，不能以既有依赖差分或会议公示代替八月目录；接受目标日官方快照或具名的同期技术原件。MiniMax [中英技术流](https://www.minimax.io/blog)及 [Agent 技术流](https://agent.minimax.io/docs/techblog)缺目标日技术条目，活动截止与现行入口不提供技术正文；接受带目标日的官方技术卡或原文。原件到达只重开对应来源行。以上限制不用于正面证据、Books 或无遗漏断言。混元按用户限定零请求，不作替代访问，只在用户恢复后重开。

## 6. 复核

复核者：主协调者（独立日级验收），Avicenna（原榜与首批复核）。
结论：通过

[独立日级验收](../_sources/daily-20250826/INDEPENDENT_TAIL_ENTRY_20261123.md#2026-11-24-独立日级验收)通过当前可采范围：实际读回 #1182 成稿与 Ch35 处置，核对 26 个家族、14 个日频来源、Books 判断及外部隔离，无未处理的当前可执行项。复用[首批准入回执](../_sources/daily-20250826/INDEPENDENT_ENTRY_20261123.md)、[首批证据回执](../_sources/daily-20250826/INDEPENDENT_EVIDENCE_20261123.md)和[尾批读回与分层抽查](../_sources/daily-20250826/INDEPENDENT_TAIL_ENTRY_20261123.md#成稿读回与机构准入)。普通排除抽检为首批 3 例加尾批 2 例，另核 4 个重要修订／撤回信号，不等于逐查原榜。外部保留不用于正面证据、Books 或无遗漏断言。

作者机器校验：`validate_research.py --report` 通过 V3 格式与一致性，26 个唯一候选及其证据段一一对应；不是独立语义验收。
