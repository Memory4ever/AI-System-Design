# 2023-11-23 Daily｜原榜精确替换位复查

本窗为 BJT 11-22。条目来自 [11-22 完整原榜 Replacements](https://web.archive.org/web/20231122053812id_/https://arxiv.org/list/cs/new)。用历史公告批次与各原件提交史定精确子版本；下列结论只比较它与紧邻父版，不复述整族旧贡献。

| 原榜与父子版本 | 实际增量、处置及独立复核点 |
| --- | --- |
| #431 GPU Min-Reg Scheduling，[v3](https://arxiv.org/pdf/2303.06855v3) → [v4](https://arxiv.org/pdf/2303.06855v4) | 高信号排除而非跳过。v4 新 Fig.7 可视化的 MaxRP 217→176、更多 spill、更高周期估算，v3 §V 已逐项叙述并指出分配约束/启发式；3383 shaders 中 873/823/815 有 spill 的主要对照、算法与表未见变化。CPU 利用文字修复和图为展示变化，不把已有失败改签成新版实质增量。 |
| #456 DoReMi，[v3](https://arxiv.org/pdf/2305.10429v3) → [v4](https://arxiv.org/pdf/2305.10429v4) | 局部排除当窗新机制：2.6× 少训练步、280M→8B、GLaM 三轮及第 2/3 轮近似收敛、同尺寸 proxy DRO 与主模型重采样不等价已见 v3。核 v3/v4 主文表 2–3 与相同 Appendix 结果；新版明确加链接、压缩/移动文字和伦理说明，不用改排后的新句重报。 |
| #461 Tangent Task Arithmetic，[v2](https://arxiv.org/pdf/2305.12827v2) → [v3](https://arxiv.org/pdf/2305.12827v3) | 重要范围变化，v3 新 Appendix D.3、D.5–7。Table 4 的八任务 CLIP ConvNeXt 换线性化后绝对分 79.1→81.1、相对单任务归一 83.6→85.7；Table 5 的有监督闭词表 ViT-B/16 归一 52.2→66.1，可是绝对 54.9→41.8。不得用归一增益认证绝对质量；新增 T5-Base 两任务的局部参数邻域只测解耦，不是任意模型/多任务成功。 |
| #462 BigTranslate，[v2](https://arxiv.org/pdf/2305.18098v2) → [v3](https://arxiv.org/pdf/2305.18098v3) | 高信号排除。v2 §4 已有 FLORES-200 的评估与总体对照、对 BLEU 和人评不等价的限制；v3 增加附录分方向明细，并重写解释，但不改变三阶段训练或上述整体评估协议。摘要 8 个方向与正文 9 个方向的口径裂缝原版也存在，不能把任一数当新版新优势。 |
| #466 BM-DETR，[v1](https://arxiv.org/pdf/2306.02728v1) → [v2](https://arxiv.org/pdf/2306.02728v2) | 重要机制与证据增量。v1 §§3–5 已有背景负查询、可学习区间、时移、OOD 以及相关消融；v2 §3.3.3 增加视频/查询池化表征的语义对齐分支，Table 9 增加 GT/Non-GT 帧打分诊断，TACoS/ActivityNet 补条件边界。只采 v2 明确的新增分支和受测结果，不把 v1 的 Charades-CD 当新，也不换到 2024 v3。 |
| #481 Lost in the Middle，[v2](https://arxiv.org/pdf/2307.03172v2) → [v3](https://arxiv.org/pdf/2307.03172v3) | v3 将 closed-book/oracle 值上移主文并压缩章节；v2 已有相同两组 Table 1、位置与干扰文档实验、按指令微调隔离实验。抽核 MPT-30B-Instruct 31.5/81.9、Claude-1.3 48.3/76.1 未变，不采“v3 首次证明中段问题”。按主张变化排除；未称所有页面相同。 |
| #512 Attention Sinks，[v1](https://arxiv.org/pdf/2309.17453v1) → [v2](https://arxiv.org/pdf/2309.17453v2) | 重要反证。v1 已有 sink + 最近邻及索引重排；v2 附录 C Table 7 新增 StreamEval 可用距离：Llama-2-7B-32K-Instruct、4+2044，460/1840/2300 token 分别为 85.80/75.30/0.00%，4+4092 在 2300 为 61.60%。附录 D Table 8 固定 3500 预算，NarrativeQA 截断 1750+1750 为 18.7、4+3496 为 11.6、相同 1750+1750 的 StreamingLLM 为 18.2。稳定生成长度不是有效历史。 |
| #515 Pitfalls of Knowledge Editing，[v1](https://arxiv.org/pdf/2310.02129v1) → [v2](https://arxiv.org/pdf/2310.02129v2) | 重要测量扩展。原版已有 CONFLICTEDIT 和隐式冲突，不重报；v2 Table 1 新增 Reverse/Composite 的显式 CS 列（另保留原隐式及旧知识概率的相对变化）。PDF 第 5 页渲染验证 GPT2-XL/ROME：Reverse 65.92 对 0.00，Composite 71.70 对 38.70。问题表达与行为评估不同，显式反证不是证实事实完全擦除，也不提供绕过安全训练的操作细节。 |
| #524 Two-Layer FFN，[v2](https://arxiv.org/pdf/2310.10837v2) → [v3](https://arxiv.org/pdf/2310.10837v3) | 重要实现/配置变化。旧 Fig.2 固定 dmodel=512、专家数 8～256、RTX 3090、PyTorch 2.0.1/CUDA 11，自写 CUDA。新 Fig.2 固定每专家宽 128、K=4，变 dmodel，保持 1×/4×/1× 的宽度约束，RTX 3090、PyTorch 2.1/CUDA 12、混合精度 Triton；32,768 token（64×512）仍只测单层前反向。A.5/B.1 新图提供专家数、维数和组宽切片；软硬配置和横轴不同，不直接计算 v3/v2 倍率，不把 Volta 以上支持或训练显存外推为完整 LLM 推理。 |
| #533 Personas as a Way to Model Truthfulness，[v2](https://arxiv.org/pdf/2310.18168v2) → [v3](https://arxiv.org/pdf/2310.18168v3) | 15 页 vs 17 页。重要评价修订：v3 附录 B 加图 8 的分层准确率及 20 次随机重复，和图 9 的输入／生成 token 位置对照。v2 图 8 原有的合成数据反侧移到 v3 图 10，不作为新结论。只采答后探针的可见信息不同、防止从答后分数倒推答前能力；不采用操控输出的流程或内部因果断言。 |
| #557 Data Contamination Quiz，[v2](https://arxiv.org/pdf/2311.06233v2) → [v3](https://arxiv.org/pdf/2311.06233v3) | 抽取全文对照仅版头与两条引文修订，题目抽样、结果与附录未变。仅核防御性污染检测口径，不记录操作规避线索。非实质。 |
| #558 Diffusion PTQ/PCR，[v1](https://arxiv.org/pdf/2311.06322v1) → [v2](https://arxiv.org/pdf/2311.06322v2) | 分开 COCO FID 与以 FP32 生成分布为锚、以及 prompt 外推在 v1 已存在。Table 7 的 DiffusionDB W4A8 FID-to-FP32 仍 Q-diffusion 18.77 / PTQ4DM 17.84 / PCR 18.10，不能把 v2 的论述加强写成 PCR 满表领先；已核核心方法与代表反侧，非新增结论。 |
| #574 FastBERT → UltraFastBERT，[v1](https://arxiv.org/pdf/2311.10770v1) → [v2](https://arxiv.org/pdf/2311.10770v2) | 同一 ID 更名、链接和排版，Table 1 与子层的 CPU/GPU 对照口径未变。两版均有文字 0.03% 与 Table 1 0.3% 冲突，12/4095 约 0.293%；不是 v2 修掉的一项指标。只有原家族首次论文为相邻日证据增量；本 Replacement 作为纠错信号附独立核而不重计。 |
| #583 Photonic–Electronic MVM，[v1](https://arxiv.org/pdf/2311.11224v1) → [v2](https://arxiv.org/pdf/2311.11224v2) | 高信号重要边界。光电混合的原有拓扑和 Table II 数值没有等条件复测；v2 §I、§IV 加入光梳说明，§VII 将 d=256 的密度/能效优势明确限于未来扩展。Table II 两版均是计算估算，4-bit 与 8-bit TPU 不可作同质量比；TPUv4 busy power 来自 TPUv1 比率估算。仅报告证据资格的收窄，不重评也不报模型速度。 |

## 独立复核：六项重要替换

复核者：主会话（非 11-23 日报作者 Boyle）。范围只含本表的六项替换；核到数值、列身份和结论边界。其余项目、整日来源和 Books 写后未签。

- **#461，通过窄差和 Ch30 写前判断。** [v2](https://arxiv.org/html/2305.12827v2)已有相对各自单任务性能的归一方法，以及事后线性化会压低绝对分的旧比较；[v3 App. D.5–7，T4/5](https://arxiv.org/html/2305.12827v3#A4.T5)真正新增的是该现象的跨架构、不同读出检验。ConvNeXt 绝对/归一 79.1/83.6→81.1/85.7；闭词表 ViT-B/16 实际改动是各任务训练随机新头、组合时冻头，从非线性 FT 到**线性 FT**时 54.9/52.2→41.8/66.1。后者不是旧版的 post-hoc linearization；归一分母是同方案独立单任务表现，不是统一标尺。T5-Base 图 13 只测两任务局部的解耦误差。`TRAIN-LORA` 唯一 owner，[Ch30 的共同读出](../../../../../books/part-04-training-system/30-lora.md#组合需要共同读出与完整增量坐标)已有冻头与不承诺任务组合；可在该段仅补「合并后绝对分与相对各自单任务保留率必须并报」，不引入通用可加性或大模型实验主张。实际落盘仍需非写稿者写后核查。
- **#512，通过、已有覆盖。** [v1](https://arxiv.org/html/2309.17453v1)已有 cache rolling、sink 和效率或 PPL 对照；[v2 App. C/D](https://arxiv.org/html/2309.17453v2#A3)新增受控距离和固定预算任务。Table 7 里 4+2044 的 2300 token 距离为零，换 4+4092 是 61.60%，仍非完整可用；Table 8 18.7/11.6/18.2 比较的是另一个 Llama2-7B-chat 的 NarrativeQA，同 3500 总长度、不同内容保留策略。现 [Ch22](../../../../../books/part-02-model/22-long-context.md) 的可读范围、有效利用分责足够，§4 结尾的可能重复写书句应删除，不让 Ch45 重讲任务语义。
- **#515，通过、仅报告。** [v2 Table 1](https://arxiv.org/html/2310.02129v2#S2.T1)对照 [v1](https://arxiv.org/html/2310.02129v1)新增 GPT2-XL/ROME 的显式 CS；Reverse 为 65.92/0.00，Composite 为 71.70/38.70，是显式/隐式两种口径，不是版本间模型质量变化；旧概率的相对变化是 CM 等另列，不互换。不采用可操作的操纵、样例或安全绕过，不能从有限行为推出内部知识彻底删除。
- **#524，通过、仅报告。** [v2 Fig.2](https://arxiv.org/html/2310.10837v2#S3.F2)固定 `d_model=512` 扫专家数；[v3 Fig.2、App. A.5/B.1](https://arxiv.org/html/2310.10837v3#S3.F2)把横轴换 `d_model`、定 `G=128, K=4`，`d_ff=4*d_model`，RTX 3090 上还换 PyTorch/CUDA 与混合精度 Triton；v3 Fig.9 才是较接近 v2 横轴的切片。两者 64×512 token 是单层前反向，不是在线 batch/并发；架构、实现、宽度与精度不能从一张图各自归因。作者的显存和速度只在这些局部条件下有效。
- **#533，通过、仅报告，须消除重复运行误写。** [v2 §3.1](https://arxiv.org/html/2310.18168v2#S3.SS1)旧层级 F1 已用 20 次随机重复，不能把重复设计当新。v3 [App. B Fig.8–9](https://arxiv.org/html/2310.18168v3#A2)新增替代指标 accuracy 和生成 token 的 probe；v2 Fig.8 是移到 v3 Fig.10 的另一个合成实验。答后略强依赖不同的信息集合，不能给答前能力、内部因果或通用真值背书；不采用操纵模型输出的流程。建议 §4 明称「同 20 次重复的 accuracy 新列」，已有边界不变。
- **#583，通过、仅报告证据资格的修正。** [v1 §VII](https://arxiv.org/pdf/2311.11224v1#page=15)已把表用于估算，但结尾写 `d=256` 的对比为直接结论；[v2 同页](https://arxiv.org/pdf/2311.11224v2#page=15)明确依赖未来光梳扩展。两版 TII 对比相同；4-bit/8-bit 及 TPUv4 用 TPUv1 比率求 busy power 不可用作同质量、同测法、实机端到端倍率。仅保留版差的措辞收窄，不重计旧设计。

## 独立复核：其余相邻版与高信号排除

复核者：主会话（非作者），复用当日原榜，仅复取下列确切父/子版本的相关机制、表、正文措辞与附录对应部分，不签其他候选或整日。

- **#466 BM-DETR，重要修订。** [v1 §§3–5](https://arxiv.org/html/2306.02728v1#S3)无新对齐分支和帧诊断表，[v2 §3.3.3/T9](https://arxiv.org/html/2306.02728v2#S3.SS3.SSS3)增加对编码后的视频、文字做各自池化和对齐的目标，同 Charades-STA 表内 `0.42/0.20 → 0.56/0.13` 是标注区间内、外帧的均值，而非校准概率。旧稿的背景反例与 OOD 不重报。新增数据集对照仍有基线领先；仅按局部观察及新目标纳入，不写成检测全面改善。
- **#431、#456，排除新版重复。** [寄存器 v3 §V](https://arxiv.org/html/2303.06855v3#S5)已有 MaxRP 217→176 却引入更多 spill 的特例，v4 新图解释已有反侧，并非再次测得。DoReMi [v3 Fig.2/§4](https://arxiv.org/html/2305.10429v3#S1.F2)和 [v4](https://arxiv.org/html/2305.10429v4)都给 280M proxy、8B 目标与 2.6 倍步数口径，不能改写成不同原理、训练全链成本或新一致性保证。
- **#462、#481，排除新版重复。** BigTranslate 两版 §4 的 FLORES-200 devtest 各方向抽取 50 句、2023 年 5 月 GPT-3.5 及三段式策略没有成为新对照；v3 分方向明细不能用于宣称另一个译测总体。Lost in the Middle [v2](https://arxiv.org/html/2307.03172v2)至 [v3](https://arxiv.org/html/2307.03172v3)保留 MPT-30B-Instruct 31.5/81.9、Claude-1.3 48.3/76.1 的 closed-book/oracle 两组值；主文移动、重排不重计原中段反例。
- **#557、#558、#574，排除新版实质增量。** 两版污染测量报告保留相同的分区抽样与关键表，只采防御口径，不记录规避步骤。PCR 两版 DiffusionDB `W4A8` 的 18.77/17.84/18.10 同列，另一个质量列亦未改，不给修改过的结果措辞新增实验证据。FastBERT/UltraFastBERT 的 `12/4095 ≈ 0.293%` 与正文 `0.03%` 的冲突在 v1/v2 均存在，本窗更名并未修复；不能把同家族旧微基准或未闭算术加速重收入表。
