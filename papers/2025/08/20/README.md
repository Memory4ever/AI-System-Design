# Daily Research — 2025-08-20

**规范：** V3
**窗口：** 2025-08-19 ～ 2025-08-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T22:20:23+08:00

## 1. 结论

08-19 官方 arXiv CS 公告原榜含 723 New、76 Cross、470 Replacement，共 1,269 个不同 ID；这是发现范围，不是候选或审阅分母。22 个材料家族逐项有证据与 Books 处置：4 整合、2 已有覆盖、16 仅报告。[独立 DAY](../_sources/daily-20250820/INDEPENDENT_DAY_20261123.md)已通过，所查范围内无普通待办。DeepSeek-V3.1-Base 只保当窗外部可见与制品事实，不是 08-21 API 发布；Qwen 官博只补同核心，Diffusers 两次合入合计一项工程更正。历史源外缺保留局部重开条件，不作无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 前档](https://web.archive.org/web/20250818150934id_/https://openai.com/research/)实读 08-07 等日期卡；晚侧定位仍返同档 | 受阻 | 学术历史缺目标日切片，不能以近档证明无发布 |
| SRC-ANTHROPIC | [窗内与窗后 Research 回放](../_sources/daily-20250820/SOURCE_RECOVERY.md#第二轮日期切片复验)及 [API 发布日志](../_sources/daily-20250820/SOURCE_RECOVERY.md#发布日志与定点源收口)实查 | 受阻 | API 的 08-19 条仅给已有请求 ID 新增错误体载体，按贡献排除；目标日 Research 截面未恢复 |
| SRC-GOOGLE-AI | [DeepMind 可见模型发布正控 08-14→08-26 与 Google Pubs 后档](../_sources/daily-20250820/SOURCE_RECOVERY.md#第二轮日期切片复验)分开实取 | 受阻 | 可见模型发布已查，未恢复目标日历史研究/Pubs 日期切片 |
| SRC-META-AI | [工程与 Meta AI Blog 后档](../_sources/daily-20250820/SOURCE_RECOVERY.md#第二轮日期切片复验)实取，DINOv3 正文 08-14 | 受阻 | FAIR Publications 无可用目标日档；两条可见流不替 FAIR |
| SRC-QWEN | [08-19 01:30 BJT 官博](https://qwenlm.github.io/blog/qwen-image-edit/)对读较早固定卡、[作者 News](https://github.com/QwenLM/Qwen-Image#news)及当日 Diffusers 修正 | 已检查 | 双路条件与编辑例为同核心补证，不另计候选或移动模型发布日期；只单列一项同族工程更正 |
| SRC-DEEPSEEK | [API](https://api-docs.deepseek.com/news/news250821/) R1-0528→V3.1（08-21）；[本窗 Base 外部讨论与固定制品](../_sources/daily-20250820/DEEPSEEK_V31_BASE.md)另查 | 受阻 | API 已查，Research 缺历史切片。08-19T14:49:48Z（22:49:48 BJT）首见非组织成员公开提问，结合该同核心实际权重树的分批形成；不称全量权重在同秒首次公开 |
| SRC-MOONSHOT | [Kimi 官方 Blog](https://platform.kimi.com/blog) 中 08-01→08-22 两条相邻公告 | 已检查 | 仅该正式 Blog 可见日期切片；不赋予全部作者工件覆盖 |
| SRC-TENCENT-HUNYUAN | 用户要求完全停查，本窗零请求 | 受阻 | 仅用户解停才重开 |
| SRC-ZAI | [现行 Research](https://www.zhipuai.cn/zh/research)与 [正式发布说明](https://docs.z.ai/release-notes/new-released)实取；历史定位只返 2026 后档 | 受阻 | 未恢复 08-19 Research 子流，不由后档推无项 |
| SRC-BYTEDANCE-SEED | [官方英文 2025 论文/Blog](../_sources/daily-20250820/SOURCE_RECOVERY.md#第二轮日期切片复验)独立分页到 `has_more=false`，85/40 张可见英文卡 | 已检查 | 仅当前可见正式条目；08-14 VeOmni、08-21 Seed-OSS 日期正文作正控 |
| SRC-BAIDU-ERNIE | [中文 Blog 后档](https://web.archive.org/web/20250927184731id_/https://ernie.baidu.com/blog/zh/)08-14→09-12，[官方 Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=30)列 06-30 | 已检查 | 可见技术帖和具名正式发布切片，不遍历普通提交 |
| SRC-XIAOMI-MIMO | [官方选录](https://mimo.xiaomi.com/)实读 MiMo-VL 06-04→MiMo-Audio 09-19 | 已检查 | 仅可见正式论文/新闻切片，不替所有制品或仓动态 |
| SRC-MINIMAX | [中英 Research、News 与 Agent Tech](../_sources/daily-20250820/SOURCE_RECOVERY.md#第二轮日期切片复验)实取并定位历史 | 受阻 | 未恢复窗内两种技术流的日期序列，不能用 News 或后档替代 |
| SRC-ARXIV | [官方原榜](../_sources/daily-20250820/arxiv-cs-20250819.html)及 [DAY 抽检](../_sources/daily-20250820/INDEPENDENT_DAY_20261123.md)：题名、具名差分和重要信号分层 | 已检查 | #1145、#1269 未有可采新对照，#551 据同版 PDF 关闭；不宣称逐项读完全部题摘，未用 Catchup |
| 表外：[Diffusers 更正](https://github.com/huggingface/diffusers/pull/12190) | Qwen 08-19 公告触发，实核 [#12188](https://github.com/huggingface/diffusers/pull/12188) 和 #12190 的两次合入 | 已检查 | 只采用输出尺寸、源图条件预处理差分，合并为一个工程事件，不采性能 |
| 表外：[Skywork Matrix-Game](https://github.com/SkyworkAI/Matrix-Game#news) | New #646 触发，实比 [08-12 发布、窗前固定作者页与 v1 Table 1](../_sources/daily-20250820/SOURCE_RECOVERY.md#实际触发的定点原件) | 已检查 | 窗前已见主机制与两项相反方向的同表结果，不重收同核心；未签 PDF 全同 |
| 表外：[MI300A 作者制品 / IISWC](https://zenodo.org/records/16900964) | 作者固定基准附件、会议同题录用行定点 | 已检查 | 同论文补证，不另计事件或推实测复现；未扫描会议其他论文 |
| 表外：[NVIDIA Sound-CoT](https://github.com/NVIDIA/audio-flamingo#audio-flamingo-sound-cot-technical-report) | New #79 触发，查[论文与固定作者渠道](../_sources/daily-20250820/SOURCE_RECOVERY.md#实际触发的定点原件) | 已检查 | 仅核此报告归属，不把底座发布时间当报告时间；定点 HF 401 已停止 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SamKV v1](https://arxiv.org/html/2508.11661v1) | 2025-08-19 | 先利用别的文档决定每个独立文档 KV 的读集，再局部补跨文档依赖；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 分块重算与条件缺失](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L397)；读集启发式与受限分项仅留日报 |
| [ZigzagAttention v1](https://arxiv.org/html/2508.12407v1) | 2025-08-19 | 同名义缓存预算下将混排的注意力头改为层内同一角色；2+2+2=6 | 标准完成 | 仅报告：Ch45 已保头级角色分责，单模型的整层分组得失不足以成为长期选择 |
| [MI300A UPM v1](https://arxiv.org/html/2508.12743v1) | 2025-08-19 | 同一物理容量下，分开 buffer 去重、页表准备和首次触页费用；2+2+2=6 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 共享池首次触页](../../../../books/part-05-inference-system/54-gpu-memory.md#L520)，独立 POST 通过 |
| [Uncalibrated Reasoning v1](https://arxiv.org/html/2508.11800v1) | 2025-08-19 | 按随机结果组内标准差归一会改变概率校准，即使阈值正确率不变；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33 随机结果的条件尺度](../../../../books/part-04-training-system/33-grpo.md#L91)，独立 POST 通过 |
| [TCEC v1](https://arxiv.org/html/2508.12094v1) | 2025-08-19 | 在原 PTQ 上按去噪时间和通道补偿局部累计误差；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 运行时补偿](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1962)，独立 POST 通过 |
| [MaxScore v1](https://arxiv.org/html/2508.12801v1) | 2025-08-19 | 把专家容量放入离散联合匹配，并区分可训练亲和分数与实际派发；2+2+2=6 | 标准完成 | 仅报告：Ch21 已有 transport、容量与截断边界；两阶段近似不足以定新派发或通信机制 |
| [MixCache v1](https://arxiv.org/html/2508.12691v1) | 2025-08-19 | 用定期完整求值控制复用间隔，并按阶段选 step、CFG 或 block 缓存；2+2+2=6 | 标准完成 | 仅报告：Ch24 已分时间步、CFG、执行重用；有限阈值与台架不定默认质量策略 |
| [Signal and Noise v1](https://arxiv.org/html/2508.13144v1) | 2025-08-19 | 基准选型分开模型间辨别力与同轨迹 checkpoint 波动；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 便宜模型配方选型](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L428)，独立 POST 通过 |
| [MDPO v1](https://arxiv.org/html/2508.13148v1) | 2025-08-19 | 在推理式去噪轨迹训练，并独立测已揭示位置可重掩的推理替代；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 重掩反侧与内部提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2562)；本稿保组合反侧，不再增段 |
| [Finite Automata Extraction v1](https://arxiv.org/html/2508.11836v1) | 2025-08-19 | 代码转移可较短，滚动状态仍会漂移，图像分数可偏爱不动基线；2+1+2=5 | 标准完成 | 仅报告：受限训练片段/DSL 对照未支持新增可迁移状态机制 |
| [Text-to-Structure Evaluation v1](https://arxiv.org/html/2508.12257v1) | 2025-08-19 | 词面相似未同时保结构连贯与事实忠实；三任务的反侧可分读；2+1+2=5 | 标准完成 | 仅报告：小样本相关和 judge 对齐不能替代结构化输出验收 |
| [Preference Ranking Sensitivity v1](https://arxiv.org/html/2508.11847v1) | 2025-08-19 | 历史偏好覆盖的变化与排名稳健性是另一验收维度；2+1+2=5 | 标准完成 | 仅报告：只用本样本聚合稳健性，不把特定阈值或选择过程纳入长期协议 |
| [Qwen-Image-Edit / Diffusers](https://github.com/huggingface/diffusers/pull/12190) | 2025-08-19 | 重要修订（工程更正）：两次同族合入分别改输出尺寸和源图条件预处理；不重复评分 | 深入完成 | 仅报告：局部 pipeline 兼容性与配置事实，不重归模型发行或采性能 |
| [Audio Flamingo Sound-CoT v1](https://arxiv.org/html/2508.11818v1) | 2025-08-19 | 以相近叶标签为干扰项的分类，与人工声音问答分离；2+1+2=5 | 标准完成 | 仅报告：Ch66 评估 owner；作者干扰项设计可抽核，但没有跨音频来源迁移或等训练预算的 CoT 隔离 |
| [SFT Data Mixing v1](https://arxiv.org/html/2508.11953v1) | 2025-08-19 | 用小配方拟合跨域有效样本，再按目标 token 预算选大配方；2+2+2=6 | 标准完成 | 仅报告：Ch29 的 SFT 配方边界；目前是受测域的网格与预算，不能为新域、新底模或任务质量定长期选型 |
| [Diffusion Inference-time Search v1](https://arxiv.org/html/2508.12361v1) | 2025-08-19 | 分开粒子数预算的时间分配和早期评分的温度；2+2+2=6 | 标准完成 | 仅报告：Ch24 的采样路径；受限 NFE 的代理分反侧不等质量、分布或全费都改善 |
| [Wireless HLM v1](https://arxiv.org/html/2508.12590v1) | 2025-08-19 | 不确定度和注意力重要度联合作选择性上传，比较本地提交与云端验证边界；2+1+2=5 | 标准完成 | 仅报告：模拟链路的近似分流，不是 Ch48 的目标分布保持条件，不采实际网络吞吐或生产保证 |
| [ToolACE-MT v1](https://arxiv.org/html/2508.12685v1) | 2025-08-19 | 把多轮工具数据的骨架、修订和离线验收分开，核过程与终态差；2+2+2=6 | 标准完成 | 仅报告：Ch78/Ch66 保工具合同与终态评估；低终态成功率和生成费反侧不支持增加另一套通用执行协议 |
| [DanceMoE v1](https://arxiv.org/html/2508.12851v1) | 2025-08-19 | 受异构容量约束做专家放置，迁移同时比较搬迁代价与预期局部性；2+2+2=6 | 标准完成 | 仅报告：Ch21/Ch56 分路由与重配置成本；单台节流与模拟证据尚不足以增通用重配置判据 |
| [Compact Attention v1](https://arxiv.org/html/2508.12969v1) | 2025-08-19 | 帧距分组下用规则 tile 表达两类空间窗口，离线选 mask、推理执行；2+2+2=6 | 标准完成 | 仅报告：Ch24 稀疏路径；一底模的图样、时延和质量取舍不定通用阈值或线上 SLA |
| [PC-Sampler v1](https://arxiv.org/html/2508.13021v1) | 2025-08-19 | 将全局位置轨迹与局部置信分重标定分为独立采样控制；2+2+2=6 | 标准完成 | 仅报告：Ch24 已分生成顺序与置信提交；固定底模与任务调参的差额不新增可靠提前提交条件 |
| [Quantization Hurts Reasoning v2](https://arxiv.org/html/2504.04823v2#A2.SS1) | 2025-08-19 | 重要修订：仅新增 Qwen3-8B 人口的 Table 5 权重与 KV 量化取舍；不重复评分 | 深入完成 | 仅报告：Ch49 已分权重、KV 和分项回归；新增模型局部证据不能批准统一安全位宽，不改单独书稿 |

## 4. 证据与知识整合

### [SamKV v1](https://arxiv.org/html/2508.11661v1)

New #5，§§3.1–3.3、4.1–4.2/Tables 1、3–4。独立预填文档的 KV 未含其它文档造成的 hidden-state 变化。SamKV 用用户问题加其它文档的局部 Q 信号给当前文档重排中间块，保首尾，再按层补算一部分保留位置；参与后层补算的临时 padding 块最终去掉，重算后仍按新的缓存再次 prefill 问题。选读和修补不是同一动作，15% 是受测加载序列比例，不是实际 bytes 或全部前向 FLOPs。作者修改 Transformers，在 64 GB NPU 上、64-token blocks、greedy、每个 QA 数据集 200 样本。Llama 3.1 8B 的 overwrite 对完整重算，HotpotQA F1 由 24.12 到 35.27，MuSiQue 却由 14.56 到 13.04；fusion 并非逐项更优。CacheBlend/EPIC 跨硬件只比 F1，不能拿来算同台 TTFT 优势。选块、搬运、保留原位置、padding、补算和二次 prefill 皆付费；未证完整条件等价或生产 SLO。

### [ZigzagAttention v1](https://arxiv.org/html/2508.12407v1)

New #359，§2.2–2.3、§3/Figs. 1–2、Tables 1–2。复用 DuoAttention 训练出的头分数，在同 streaming 比例下重新分配角色，让层只跑一种 attention 路径；不是更小 token 预算就更快。LLaMA-3-8B 长上下文版本、50% 名义预算、128 sink 与 256 window；Table 2 的 LongBench 39.45→38.44，同表 dense 为 39.78，Table 1 的 2WikiMQA 29.90→23.61，因此不能称等精度。Fig. 1 固定 16k prefill，变化的是 decode 长度，作者报最高约 37% 的 decode 每 token 改善；Fig. 2 的 prefill 不同口径，不把它写成整请求或生产收益。约 7 分钟的离线层选择、头角色错误和推理后端是否真省分支均应分开测；硬件、并发或尾延迟不由这个比较推出。

### [MI300A UPM v1](https://arxiv.org/html/2508.12743v1)

New #529，§§5.1–5.3、6/Figs. 7–9、11。MI300A 的统一物理池消除部分 CPU/GPU 双份 buffer，不消除首次触页、页表或一致性路径。`malloc` 的按需分配与 `hipMalloc` 的 up-front 分配分账；受测 GPU 首次触页的平均 major/minor 为 18/16 µs，不能转作服务尾延迟。CPU 预触页能改变 GPU fault 类型，但无法与工作重叠时，作者指出直接在 GPU fault 总耗时反而可低。六个 HPC 应用同 APU 对比显式管理：四个峰值内存降低 10–44%，dwt2d 与 heartwall 不降；dwt2d 计算段缩短 86% 而 I/O 主导的总时长近似。heartwall 静态 managed 方案变慢约 18%，动态重构后才近似显式基线；nn 缺页亦有反侧。保实际 allocator、触页稠密度、布局及完整时段，不外推生成推理或独立两池容量。

### [Uncalibrated Reasoning v1](https://arxiv.org/html/2508.11800v1)

New #69，仅 §§2、3.1–3.3、4、合成 Table 1、附录 A.1–A.4 的数学与非生物合成对照。二元随机标签下用预测概率的对数似然奖励；同题回复组减均值不等于再除标准差。作者在特定抽样/估计条件下得到不除标准差时的期望 advantage 为真实项乘 `(G−1)/G`，除标准差则近似为两个结果各乘不同的、随策略变化的权重。10,000 个合成样本、20 类 Bernoulli、99 个概率 token；合成 Table 1 是**每 rollout 一次更新**，GRPO ECE 0.239，去标准差/RLOO 各 0.002、PPO 0.005，阈值正确率均 0.75。附录 A.4/Table 2 的**十次更新**另列：两个 clipping 档中 GRPO ECE 都为 0.239，去标准差为 0.005，不并入 Table 1。校准变化不等准确率变化；单 token 代理不证明真实多 token RL 或 PPO 普适优势。value model、同题采样、clipping 与方差代价仍各自计费；不采生物部分。

### [TCEC v1](https://arxiv.org/html/2508.12094v1)

New #207，§3/Eqs. 7–18、§4/Tables 1–2。每步模型量化误差和前步偏移后的累计轨迹误差不同；作者先线性化传播、近似忽略局部 Jacobian，再将在线补偿截到当前和相邻已执行一步的噪声输出，用离线按时间步/通道拟合系数，不能读成累计误差天然只有两步。SDXL 走 50-step DDIM，Turbo 为 4 步默认，PixArt 用不同 solver，不能跨支路归因；OpenSora 的 100-step 配置下，同 W4A8 ViDiT-Q→TCEC，VBench Imaging Quality 61.07→64.97，但 Subject Consistency 88.72→90.05 仍低于 W16A16 的 90.28，Dynamic Degree 又高于后者，不能以单向质量统称无损。校准要跑高/低精度轨迹，推理额外保一份相邻 latent 输出并做变换；原文在其 Nunchaku 测法报 E2E 增量低于 1%，不是独立复现或任意 solver/硬件保证。不同位宽对其他基线的幅度不归为补偿本身。

### [MaxScore v1](https://arxiv.org/html/2508.12801v1)

New #558，§3/Eq. 6、Fig. 4、Alg. 1，§§4.1–4.5/Tables 3–4。以 token 和专家间单位容量边禁止同 token 重复分配同专家，在专家容量内最大化亲和分；SoftTopk 学分数，派发仍是离散支持集。通用 SPFA 顺序增广有代价，文中 top-2 实现先做 top-1、再用 Sinkhorn 解余量，不把这一分阶段选择说成任意 top-k 的全局精确解。8×A800、BF16、上下文 512、C4 约 65B tokens；同消融表 GShard 42.11，单流建模 42.16，单 SoftTopk 42.55，联合 43.44。Fig. 8 的首 MoE 层平均容量比 MaxScore 0.9996、GShard 0.8237，不等全部层不丢、不等 all-to-all 时间。匹配计算、容量各层分布、发收流量与同质量墙钟要另测；同 token/FLOPs 不等路由开销配平或生产吞吐。

### [MixCache v1](https://arxiv.org/html/2508.12691v1)

New #501，§3/Figs. 2–6、§4/Tables 1–2。前段完整去噪到相邻步骤输出差低于离线阈值，随后仍定期全算，按两次全算间的相对变化调整间隔，并用离线相似度/质量代理在 step、CFG、block 间选择；不是并发免付三种缓存成本。全算代理不是未发生的原始逐步轨迹，LPIPS 对原视频的相似度也不是独立质量。按底模 profiling 100 个 prompt，VBench 改写 prompt/每题五个种子，报告每 prompt 平均时间；Wan 14B 832×480、81 帧、50 步，原始 900 s/84.05，acc 528 s/83.97、effi 465 s/83.90，BlockDance 679 s/83.48 但 PSNR 24.01 高于 acc 的 23.45。各指标不同时改善，A800 64 卡是实验数据并行资源，不作为单请求使用 64 卡。全算校验、校准、cache 驻留与 I/O 另计；只用论文自身的非停查模型对照，不外推生产 SLO。

### [Signal and Noise v1](https://arxiv.org/html/2508.13144v1)

New #718，§§2.2、3.1、4.1、5.1–5.3/Table 1。量尺有两个不同问题：是否区分不同配方，是否在同一训练运行末端稳定。DataDecide 用 25 个小模型最终 checkpoint 衡量信号、末 5 个 checkpoint 波动为一个噪声代理，预测 1B 排名，不把 375 模型作为独立种子数。Table 1 用 bits-per-byte 下的 checkpoint **分数平均**，不是 logits ensemble 或权重平均；60M→1B 的 30 任务平均决策准确率 68.9→71.3（两端都平均），SocialIQA 却 79.9→79.0。另一个 13B 目标的 scaling 口径在两臂都平滑目标、仅改变拟合小模型是否平均；平均误差 1.03→0.86，并非每题都改善。按 SNR 选子任务也要留随机同规模对照与独立回归，不能用选后同任务得分认证通用量尺。全部 checkpoint 评价、拟合与选择都付费；相邻 checkpoint 相关，不替随机种子或数据排程重跑。

### [MDPO v1](https://arxiv.org/html/2508.13148v1)

New #719，§§3.2–3.4、4.1–4.3/Tables 1–2、Fig. 4。训练在推理式去噪轨迹上，对当步 masked 位置的动作做组相对更新；RCR 另以各位置历次作为 mask 时的最高 confidence 比较，允许未可靠定型的早期显露位置重新遮蔽，仍不是输出可撤销保证。LLaDA-8B-Instruct、8×H100、100 weight updates，两个 RL 方法组大小 8、rollout 128 去噪步；MDPO 主设还预筛约一成会出现中间答案退化的数据，不能把所有收益只归轨迹目标。MATH-500 的半 AR/64 步：diffu-GRPO 23.8、仅 RCR 25.4、MDPO 26.2、组合 30.4；Countdown 的纯扩散/256 步，MDPO 71.1 加 RCR 反而降到 57.4。只采两个静态可验证任务的配平设置，不把 60 倍更新数写成端到端计算；筛选、轨迹采样、中间评分、反传及推理重掩均付费。

### [Finite Automata Extraction v1](https://arxiv.org/html/2508.11836v1)

New #88，v1 的 Experimental Setup、Results/Tables 3–6 与 Limitations。作者从游戏画面提取符号网格，用受限 DSL 搜索离散状态转移。Approach 1 每步重新给真实帧，Approach 2 只给首帧并滚动自产预测；二者不能合报成同一种动力学。Pac-Man 测试 FID，逐帧 GEL→FAE 为 0.39→0.28，但滚动为 0.23→0.29；GEL 基线在滚动中复用同一首帧，像素分数较好不等状态正确，FAE 本身也因稀有状态没学好而漂移。表中条件数不是可迁移性验证；网格化、搜索、校核和真实重观察都有代价，作者少量视频不足以让 GameGAN 学到非随机模型，不用该弱对照推任何神经模型不行。这里仅保视觉分数和状态转移有效性分开，不取游戏操作。

### [Text-to-Structure Evaluation v1](https://arxiv.org/html/2508.12257v1)

New #280，§6.4/Tables 3–4 和附录 F。Table 3 三位标注者分别评分事实忠实和结构连贯，再求平均；表格输出 ROUGE-L 的 Pearson 分别为 0.267 和 0.607，知识图 BERTScore 为 0.100 和 0.211。不能据表格中等相关，把词面相似推广为图/图表合法性或事实真值。Table 4 在每数据集随机 30 个实例、同 rubric 的三人分上比 judge；图表因模态不对齐保 GPT-4o，不是所有任务都换同一 judge。相关性/误差、小样本人评和选例不足以给未见结构、标签独立性或线上费用保证；保任务分母、实际解析和结构/事实双验收，而非升级为通用评价器。

### [Preference Ranking Sensitivity v1](https://arxiv.org/html/2508.11847v1)

Cross #27（总 #750），§4.1–4.3/Table 1，仅取聚合统计审计。作者比较固定历史样本中 Bradley–Terry 排名对**不利缺失**的敏感性。§4.1 的人评原始条数是 Chatbot Arena 57,477、MT-Bench 3,355；Table 1 对应**实际分析分母是 39,716、2,575**，不能把缺失比例套到原始总数。两者所测头部判定的缺失比例落在不同量级，不能照搬阈值；不同 top-k 口径可改变人评/机评分支的相对敏感性。缺失压力测试不是随机抽样区间、真实漏标发生率或未来榜单保证；保 tie 处理、配对覆盖、独立复核与不确定性，不取选择记录、目标排名或复现实操。

### [Qwen-Image-Edit / Diffusers](https://github.com/huggingface/diffusers/pull/12190)

只读 `pipeline_qwenimage_edit.py` 两次固定合入。[A：#12188 / `dba4e00`](https://github.com/huggingface/diffusers/commit/dba4e007fed65d0cdfa35a431e02f4be7b90753d)在 17:12:26 BJT 合入，旧路径用来源图宽高覆盖输出 `width/height`，再取默认；A 改为用来源图比例直接算默认值，显式输出尺寸不再先被覆盖，仍受尺寸对齐。可辨反例是源图与请求输出尺寸不同；只验默认输出看不出这处 API 回归。[B：#12190 / `cc48b93`](https://github.com/huggingface/diffusers/commit/cc48b9368fc026fa1fd36d38bb3801bcb3be764d)在 20:45:18 BJT 合入，取消来源图独立预设档和 `_auto_resize`，使源图 resize、preprocess 及 `img_shapes` 中的条件尺寸读同一计算值；输出 latent 尺寸仍单列。因此即使请求输出尺寸正确，源图条件的尺寸/布局仍可变化。以上是静态调用合同与反例，未运行 pipeline、未配平输入输出和种子，不采用作者所称画质或速度改善。01:30 BJT 官博的双路条件及编辑案例已见于更早固定卡，不把同族的技术解释、代码修正与权重发行并作新模型。

### [Audio Flamingo Sound-CoT v1](https://arxiv.org/html/2508.11818v1)

New #79，§§3、5.1–5.3/Tables 1–2、6。人工 AQA 是 150 条（74 个是非、76 个多选），与从 FSD50K 取近邻标签作干扰项的 7,227 个分类样本、其中随机抽取的 300 个 mini 分类样本分账。Table 1 中 AF2 (3B) 的 AQA 多选 42.11→64.47，AF3 (7B) 75.00→73.68；Table 2 同系列分类改善不能据此认证通用音频推理。作者从各自阶段 checkpoint 恢复，加入 AF-CoT-Train 并移除用于生成它的原非 CoT 样本；不是在相同训练实例上单动损失。Table 6 同 AF2 的参考混合→只用 CoT 时 AQA 多选 64.47→53.95；未披露等训练量、同源内容和更新轨迹下只切换显式监督的对照。人工问答、标签树、干扰项、数据生成和训练均计成本；未见随机干扰项与等规模非 CoT 对照隔离两者贡献，不保证外域或认知因果。

### [SFT Data Mixing v1](https://arxiv.org/html/2508.11953v1)

New #151，配比模型、实验的 Figs. 3–4/Tables 2–4。用小型混配运行拟合各域有效样本及转移，再求特定总量的配比；对照为同一批指令跟随/数学/代码来源下、总比例为一的 21 个网格点。5M、20M、200M token 下同底模的最佳区域会变，拟合点不必是某单域最优；作者相对各域各自最佳网格点的平均验证损失差为 0.66%，Qwen2.5 的指令跟随域差距可更大。§5.2 在 Tulu3 和 Orca 另按原分组重配、必要时重复抽样；Tulu3 的 Llama3.1-8B 在 Table 4 相对原比例平均 50.1→50.4，却有 IFEval 54.5→48.2，不能当从未见过的域或底模零成本外推，更不是 0.66% 任务提升。保留单域最优基线，拟合用的训练/验证、目标预算试训和下游回归都付费；切换来源或任务权重先补独立配比验证。

### [Diffusion Inference-time Search v1](https://arxiv.org/html/2508.12361v1)

New #337，§§4–5.2/Table 2。以早期较多、后期较少的粒子安排搜索，另对早期噪声图的奖励权重降温度参数，二者不是同一控制。相同 240 次 NFE、30 个去噪步和同一组重采样时钟，对照固定 8 粒子与 12/10/6/4/4 漏斗；用 ImageReward 引导也观察其输出分，不能把它当独立裁判。SDXL 的 Best-of-N→F-SMC-A(D) 为 GenEval 64.01→66.55、HPSv2 0.3132→0.3112；SD2.1 的 HPSv2 0.2977→0.2981 是正文笼统下降说法的反侧。保粒子退化风险与早期误评分，不能拿 HPSv2 当直接多样性量尺；同 NFE 未配平奖励调用、峰值粒子驻留或墙时，不推实际线上单位成本和质量保证。

### [Wireless HLM v1](https://arxiv.org/html/2508.12590v1)

New #447，§§II–IV/Fig. 3、Table I。只有不确定度、注意力重要度同时过门才上传，其余由小模型提交，因此不保持云端目标分布。TinyLlama-1.1B 搭 LLaMA-2-7B、同机三张 RTX 3090、随机 100 条 Alpaca prompts，1 MHz 上行和平均信道是模拟。固定同一 top-k=7，从较严到较宽两档的上传率 0.96%→25.78%，BERT 分 84.9→87.0、CS 47.4→53.5；作者能源节省估计反向 69.2%→44.3%，吞吐 0.52→0.41 token/s。全上传 HLM 是 BERT 87.6、CS 56.7、0.25 token/s 的另一侧；相似度不是任务正确率。额外 logits 评分、attention 读出、上行和验证不可省记；未披露生产并发，未测真实网络尾延迟。

### [ToolACE-MT v1](https://arxiv.org/html/2508.12685v1)

New #498，数据构造与 §5/Tables 2、4。先合成多轮骨架，再补复杂度与一致性，最后离线验证。与逐轮多 Agent 模拟都用同一 GPT-4o-2024-11-20、候选工具池、离线验证器，训练各用 8,000 条；不能归因于某一阶段，也不等于两个语料等 token。Llama3.1-8B-Inst 的 ACEBench (En) 多轮 48.0→51.0、Agent 过程 15.0→34.0、终态 6.7→8.4；去离线验证臂的终态只有 1.7。同样取得 8,000 条验证通过样本，作者报 GPT-4o 调用次数 275k→188k，改用 GPT-4o-mini 则为 394k；调用次数不等美元、墙时或生产执行成本。只采用离线训练数据与评价，不取工具执行或危险操作。

### [DanceMoE v1](https://arxiv.org/html/2508.12851v1)

New #579，§§III–IV/Fig. 7、Table II。按 GPU 容量与历史代价放置专家，再把预计通信节省与专家权重传输时钟比较；更高本地计算比例不是少了同等比例的跨机字节。作者台架为一台四张 40GB A100 划成 1/1/2 卡三个逻辑服务器，Docker 网络限 500 Mbps；DeepSeek-V2-Lite 以人工 30% GPU 容量上界、每逻辑服务器从 200 个 MultiData 请求切到 200 个 BIG-bench 请求，静态→允许迁移的平均延迟 7.48→6.73 s。新旧统计混合导致再迁移，不能由此断言每次更快；Table II 的 Mixtral/MultiData 第二逻辑服务器对 EPLB 9.52→9.80 s。4–256 GPU 是另一个事件模拟，不是实机扩展。权重搬移、驻留变化、排队和观察窗口都付费；未证生产尾延迟或可用性。

### [Compact Attention v1](https://arxiv.org/html/2508.12969v1)

New #628，§§4–5/Tables 1–3，仅取 Wan2.1-14B。把远近帧分组，组内用两个互补窗口表达 tile mask；搜索在离线做，按注意力保留与计算代价收缩，不是在线逐头分类或 MixCache 的跨步结果复用。单 H800、81 帧、768×1280；Table 1 报完整 attention 1092.168 s、Sparse VideoGen（32.08%）1200.148 s、Compact（33.99%）663.824 s。Table 2 同档 Compact 的主体一致性 0.9659 低于全 attention 0.9681，背景一致性 0.9650 高于 0.9616；不能把相似度和所有独立质量维度合并。§5.2 把 Table 1 放在端到端视频推理框架，但列只标 Latency，未分各阶段计时；不当独立 kernel 或在线服务结果。需为新分辨率、时钟或底模复核 mask、回退全算与质量；离线搜索不计入该表时延。

### [PC-Sampler v1](https://arxiv.org/html/2508.13021v1)

New #651，§§4、5.2、6.2–6.4/Figs. 3–5。全局位置策略决定空间位置的开放次序，局部 confidence 校准压低早期无信息位置的优先力度；不是 MDPO 的训练更新或重掩已显的位置。主协议 MBPP 最长 128、去噪步数设为目标长度；Fig. 3 同 LLaDA 上 baseline 33.96、只加位置轨迹 43.79、只加置信校准 42.39。Fig. 4 的 Sudoku 偏好弱位置偏置，与多数顺序任务不同，过强左到右也会错过长程约束。分别报同长度/步数协议与 Fig. 5 另设的效率比较；正文没有细列 Fig. 3 每臂实际 NFE 或绝对在线墙时，不据匹配步数声称等服务费。位置评分、校准运算、重新验证及提前提交失败仍需单列。

### [Quantization Hurts Reasoning v2](https://arxiv.org/html/2504.04823v2#A2.SS1)

Replacement #990；[v1](https://arxiv.org/html/2504.04823v1) 不含 Qwen3-8B，仅核 v2 §3.1 的共享协议与附录 B.1 Table 5 的新增人口。作者 Lighteval/vLLM、temperature 0.6、top-p 0.95、最多 32,768 generation tokens，三种子。五任务同表 BF16 均值 75.8；只改 3-bit 权重的 AWQ、GPTQ 为 62.8、61.3（分别低 13.0、14.5 个百分点），不同于把 KV 设为 4-bit 的 QuaRot。后者均值同 75.8，AIME-120 68.6→70.0 与 GPQA-Diamond 60.6→59.6 方向相反，且 AIME 种子波动更大。不得把同均值写为无退化或等价性检验；解码预算是上限，不是实际输出长度同费，也无本新增人口的配平服务时延/能耗证据。其余老人口与结论不因版差重审或重收。

[四段实际写入及 POST 交接](../_sources/daily-20250820/BOOKS_WRITEBACK.md)只覆盖获准的 Ch54、Ch33、Ch49、Ch66。Ch44、Ch45、Ch36 现有 08-23 段不占用。

## 5. 缺口与下一步

**本窗普通待办：** 无。[独立 DAY](../_sources/daily-20250820/INDEPENDENT_DAY_20261123.md)已定点关闭 `#1145`、`#1269`；`#551` 同版 PDF 的同提示风格展示不构成隔离训练机制的对照，不纳入。已有候选与日期均不调整。

**本窗终态保留项：** [逐源停止与重开条件](../_sources/daily-20250820/DAY_PACKET.md#固定来源的实际停点)区分七个机构历史研究或技术子流缺档、Seed 英文可见列表与服务计数差、具名 HF 401，以及 Matrix-Game 的未读完 PDF。这些缺口不用于正面证据、Books 或无遗漏断言；只在取得目标日真实官方日期流、具名可定日期原件或能改变判断的精确版差时重开相关项。混元零请求，仅用户明确解停才重开。

## 6. 复核

复核者：Popper（首批准入）、主协调者（证据、Books 写前及写后、来源与整日），均非本日报作者
结论：通过

[独立 DAY 回执](../_sources/daily-20250820/INDEPENDENT_DAY_20261123.md)实际点检 14 个固定来源、4 个触发源及筛选分层，复算原榜与 22 项，补核 #1145、#1269 的相邻版；复用了首批、尾批及[四处实际 POST](../_sources/daily-20250820/INDEPENDENT_BOOKS_POST_20261123.md)，不等原榜逐条审阅。尾批[独立证据回执](../_sources/daily-20250820/INDEPENDENT_TAIL_EVIDENCE_20261123.md)通过 8 New 和 1 个限定修订、关闭 #551。[实际终稿读回](../_sources/daily-20250820/INDEPENDENT_DAY_20261123.md#final通过)与 V3 格式和一致性校验均通过。
