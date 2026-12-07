# Daily Research — 2025-03-14

**规范：** V3

**窗口：** 2025-03-13 ～ 2025-03-13

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T15:13:23+08:00

## 1. 结论

本窗 13 个家族的证据和 Books 处置均经独立复核；Block Diffusion 是当窗实质修订，不重复评分。QLLM 只补 Ch46 的层内 expert 恢复条件，实际写后通过；2 项已有覆盖、10 项仅报告。Anthropic 两项以历史官页时钟落在北京时间 03-14；Gemini Robotics 归 03-12，均不回填本窗。具名 FAIR 页的无时区日期与下窗 arXiv 已证公告区分处理。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [03-16 Research Index 原档](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)近期研究切片；03-10 CoT monitoring、02-27 GPT-4.5 system card 相邻 | 已检查 | 只覆盖原档索引和具名公告，不指称全站无发布 |
| SRC-ANTHROPIC | [窗前 03-10](https://web.archive.org/web/20250310194539id_/https://www.anthropic.com/research)／[窗后 03-15 Research](https://web.archive.org/web/20250315011032id_/https://www.anthropic.com/research)原载荷及 [Hidden Objectives](https://web.archive.org/web/20250313162523id_/https://www.anthropic.com/research/auditing-hidden-objectives)／[Token-saving](https://web.archive.org/web/20250313183052id_/https://www.anthropic.com/news/token-saving-updates)原历史页 | 已检查 | Research 60→61 唯一新条目的原时钟恰好出窗，Token-saving 也出窗；只签目录切片和具名事件 |
| SRC-GOOGLE-AI | [DeepMind Blog 第 8 页](https://deepmind.google/blog/page/8/)与 [Research 03 月 Blog](https://research.google/blog/2025/03/)，[03-12](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)／[03-16 Pubs](https://web.archive.org/web/20250316131728id_/https://research.google/pubs/)各 15 个链接，右侧独有 12，已定点查主线；Gemini Robotics、Gemma 3 原件已核 | 已检查 | 仅历史首屏差额、博客切片及具名原件，不把卡片轮换当首发 |
| SRC-META-AI | [官方 Blog 第 5 页](https://ai.meta.com/blog/?page=5)、FAIR 目录原路由 CDX、[Subobject-level 具名补查](../_sources/daily-20250314/INDEPENDENT.md#qllm-实际写后与整窗签收) | 受阻 | 旧目录未恢复，具名卡 03-13 无时区；可定的 arXiv v3 原榜为北京时间 03-14，不回填 |
| SRC-QWEN | [Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)见 03-06 QwQ-32B 至 03-24 Qwen2.5-VL-32B 段 | 已检查 | 只限该官方技术目录 |
| SRC-DEEPSEEK | [官方 API 更新](https://api-docs.deepseek.com/updates/)的 R1 01-20 与 V3-0324 夹窗，另核 03-12～14 公开组织创建查询与三个具名仓 release | 已检查 | 只限原日志和所查代码切片，空组织结果不说明没有具名 issue 或 RFC |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和[日志](https://platform.kimi.com/blog/posts/changelog)相邻日期；官方组织与 Moonlight release 已作定点查询 | 已检查 | 新旧博客近窗回放无记录；只保当前官方日志及查得仓库范围，不声称已还原被删除记录 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 须用户恢复，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页与近窗 CDX，尚无当窗官方列表 | 受阻 | 历史目录未恢复，不由现代 Research 证明零发布 |
| SRC-BYTEDANCE-SEED | [年份升序接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)03-10 Seedream 2.0 后到两条 03-14；另核历史 Research 与 Seedream 技术专文 | 已检查 | 技术专文标 03-12；只限当前年份切片、历史可见卡及具名原件 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)现为模型首页，近窗 CDX 空；[Baidu 发布原件](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)为 03-16 | 受阻 | 具名模型窗外，缺中文技术博客原日期切片 |
| SRC-XIAOMI-MIMO | [发行方中期报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)明确 2025-04 推出首代，[正式仓](https://github.com/XiaomiMiMo/MiMo)创建于 04-26 | 不适用 | 不把官仓创建当精确公开时间，只限 MiMo 研究线 |
| SRC-MINIMAX | [旧 Agent Tech Blog](https://agent.minimax.io/docs/techblog)转现行 Code Research，近窗 CDX 空；[03-03 Director](https://www.minimax.io/news/01-director)至[04-02 Speech-02](https://www.minimax.io/news/speech-02-series)均为具名产品原页 | 受阻 | 产品页不能替 Agent 历史技术目录 |
| SRC-ARXIV | [当日官方 CS 原榜](https://web.archive.org/web/20250313020057id_/https://arxiv.org/list/cs/new) 422 New／53 Cross／341 Replacement；首批准入、后续主题与具名重要修订见 [DISCOVERY](../_sources/daily-20250314/DISCOVERY.md) | 已检查 | 仅当日原榜和所列定点，不把整榜当逐篇队列或宣称无遗漏 |
| SRC-OPENREVIEW | 具名触发 Block Diffusion，已实取 [02-17 窗前 PDF](https://web.archive.org/web/20250217034920id_/https://openreview.net/pdf?id=tyEyYT267x)与[当窗论坛](https://web.archive.org/web/20250313120708id_/https://openreview.net/forum?id=tyEyYT267x) | 已检查 | 不绕过直连验证；窗前 PDF 与当窗 arXiv v1 对照，不以根帖 mdate 证明两个正文逐字相同 |

补充线索（非合同来源）：[HF 日期接口](https://huggingface.co/api/daily_papers?date=2025-03-13) 22 条，交官方 CS 榜 13；具名 #736 已比 v1/v2。推荐日不是首发时间，未把宽榜变成全文队列。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SAGE-KV](https://arxiv.org/abs/2503.08879v1) | 2025-03-13 | Prefill 后一次选择保留子集，对比完整驻留上的动态稀疏读；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 读取、保留与淘汰](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)；参数实证留日报 |
| [QLLM](https://arxiv.org/abs/2503.09304v1) | 2025-03-13 | 将混合优先级让出点前移到 MoE expert 执行边界，并保存中间进度；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 层组前沿](../../../../books/part-05-inference-system/46-continuous-batching.md#计算前沿可以按层组推进)，实际写后复核通过 |
| [Search-R1](https://arxiv.org/abs/2503.09516v1) | 2025-03-13 | 检索返回仍给策略条件，但不属于优化的策略 token，保掩码消融；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 已分策略动作与观察，不重写 Ch76 |
| [Plan-and-Act](https://arxiv.org/abs/2503.09572v1) | 2025-03-13 | 用动作轨迹标注并扩充计划，比较固定 executor 下的重规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成数据与训练变化共变，未改变 Ch79 的观察与执行契约 |
| [Cost-Optimal GQA](https://arxiv.org/abs/2503.09579v1) | 2025-03-13 | 将 query/KV head 数和目标长度共同放入 loss/成本比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限结构与成本估算，不动 Ch15 的机制或给生产参量 |
| [Block Diffusion 当窗修订](https://arxiv.org/abs/2503.09573v1) | 2025-03-13 | 重要修订：在更早已公开家族上增补两长度质量/NFE 对照与自由长度分布；不重复评分 | 深入完成 | 仅报告：增量不是新的块间 AR 或块内扩散机制，不改 Ch24 |
| [In-Context Defense](https://arxiv.org/abs/2503.09241v1) | 2025-03-13 | 分别量在规划前后做风险判断的效果与任务成功反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：模型内风险信号不是动作授权或权限门 |
| [Safer or Luckier](https://arxiv.org/abs/2503.09347v1) | 2025-03-13 | 将配对下的安全评审稳健性、人类一致率及重复性拆分，验证多数表决残余偏差；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限评委群的反证，不作为安全放行或通用阈值 |
| [BIMBA](https://arxiv.org/abs/2503.09590v1) | 2025-03-13 | 在消费视频 token 前，把时空摘要 query 交织入可学习的选择性扫描；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 VQA 与设备对照，未取得在线因果缓存或一般重构证据 |
| [MoC](https://arxiv.org/abs/2503.09600v1) | 2025-03-13 | 分块模型输出可执行边界规则而非复述片段，另测边界与跨块黏连；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部读口度量不是引用完整性，未改变 Ch76 证据接纳约束 |
| [SpurLens](https://arxiv.org/abs/2503.08884v1) | 2025-03-13 | 跨数据在同目标类别查有无共现提示时的识别与误报；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66；按有无线索筛出的不同图不是同图因果干预 |
| [AF-LDM](https://arxiv.org/abs/2503.09419v1) | 2025-03-13 | 亚像素平移一致性、去噪质量和视频编辑参考条件的分轴对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24；有参考小运动不是一般等变或三维保真 |
| [TPDiff](https://arxiv.org/abs/2503.09566v1) | 2025-03-13 | 去噪分段扩大时间网格，固定步数验阶段费用及对照质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已覆盖噪声阶段的网格成本与切换约束，保时间轴局部证据 |

## 4. 证据与知识整合

[作者证据](../_sources/daily-20250314/CORE_EVIDENCE.md)保存精确段落、反侧和费用；独立复核范围见 §6。

### [SAGE-KV](https://arxiv.org/abs/2503.08879v1)

§§2–4、Table 1／Fig. 2：完整版 Prefill 后以最后 prompt query 按 head 选中段 KV，保开头和滚动近端。Llama3.1-8B 的 LongBench 均分 53.01→52.49；八任务等质量的 2K 对 8K、4K 对 8K 是 token 预算，不是峰值显存或线上提速。需另验 Prefill、重排、页释放和长生成回归。

### [QLLM](https://arxiv.org/abs/2503.09304v1)

§§3–4、Figs. 2–4：按 expert 队列延后低优先工作，已经完成的部分得以保留，不抢占已发 kernel。单 A100 80GB、Mixtral 8×7B 4-bit/FP16、20% 高优先的受控到达，3 秒 TTFT 界报告至 7 请求/秒；低优先周转仍增约 1.38×、峰值 2.04×。摘要和正文的平均倍数不一致，不采用其单一头条数字。

现已在 [Ch46 层组前沿](../../../../books/part-05-inference-system/46-continuous-batching.md#计算前沿可以按层组推进)整合这一层内分支，不重写层组、调度全局目标或 KV 所有权。[实际写后回执](../_sources/daily-20250314/INDEPENDENT.md#qllm-实际写后与整窗签收)确认原有两侧及采用边界。

### [Search-R1](https://arxiv.org/abs/2503.09516v1)

§§3–5、Tables 2–4：外部返回写入后续条件但不计策略损失。E5／2018 Wikipedia 每次取三段、终局 EM；Llama3.2-3B-base 掩码消融 0.305 对 0.147，另有模型与算法反侧。调用次数、总延迟、归因到支持证据和实际网络权限仍须独立验收。[窗前 README](https://raw.githubusercontent.com/PeterGriffinJin/Search-R1/0ecaf6da7676acf74d27d302aa96c1f01a642424/README.md)已有实现和日志、论文链接为空；本窗事件是正式论文披露，不重计 artifact。

### [Plan-and-Act](https://arxiv.org/abs/2503.09572v1)

§§3–5、Table 1：WebArena-Lite 165 题，匹配 executor 列中，静态针对扩充 43.63、动态 53.94，零样本 planner 23.63 低于无 planner 36.97。动态版额外训练及改造，不能把差额全归因在线重规划，也不证明等总成本或生产授权。

### [Cost-Optimal GQA](https://arxiv.org/abs/2503.09579v1)

§3 Table 2、§§4–5：query heads 主要改注意力计算，KV heads 主要改随上下文增长的状态，不能以单一比例代价模型。Fig. 1 是 8K 训练长度与按 128K 推理长度估算成本，短上下文参数占主导；不测服务墙钟和实际 TP/HBM。

### [Block Diffusion 当窗修订](https://arxiv.org/abs/2503.09573v1)

[窗前 PDF](https://web.archive.org/web/20250217034920id_/https://openreview.net/pdf?id=tyEyYT267x) §6.3 Table 6 仅为固定 1,024 token 的生成比较；当窗 v1 §6.2 Tables 6–7 另有 500 份生成长度分布和 1,024／2,048 的成对质量/NFE 比较。2,048 档 BD3-LM（block 4）和 MDLM 都是 2K NFE，生成困惑度 23.6 对 41.3，AR 仍为 13.2；NFE 不同于训练算力、时延或真实任务质量。原家族更早成立，窗口只收这次实质差分。

### [In-Context Defense](https://arxiv.org/abs/2503.09241v1)

[§4 Table 6、§5](https://arxiv.org/html/2503.09241v1#S4)的 VisualWebArena 顺序消融中，防御先行的攻击成功率较低（0.003 对 0.057），但同一受攻击设置的整任务成功率也较低（0.444 对 0.492）。模型内风险判断和外部动作授权不能互换，示例增大首轮成本，输出格式也并不总遵守；只读防御与验收边界，不记录攻击复现。

### [Safer or Luckier](https://arxiv.org/abs/2503.09347v1)

[§§2–4、Table 2／Figs. 3–4](https://arxiv.org/html/2503.09347v1#S4)涵盖 11 个 judge、5 个模型家族；以同安全内容的配对与比较胜率变化分别检查表面信号，并与人类一致率、重复性分开。按偏差互补的三评委多数表决仍存在残差，且组合是按已观测结果挑选；需额外调用、独立留出与人工复核，不处理规避评审的方法。

### [BIMBA](https://arxiv.org/abs/2503.09590v1)

[§§4–6](https://arxiv.org/html/2503.09590v1#S6)比较池化、全注意力和对时空 query 的双向选择性扫描；所测 LLaMA 分支的全注意力长输入可 OOM。§6.3 Table 2 无／有问题条件的 NExT-QA 为 75.57／76.61，EgoSchema 为 62.20／64.33；主模型选不加问题条件，以复用同一视频表示。输入帧、LLM token、覆盖及每问题重压缩分别付账，不把整段双向读取写成流式因果。

### [MoC](https://arxiv.org/abs/2503.09600v1)

[§§3–4 Tables 1–3](https://arxiv.org/html/2503.09600v1#S4)比较由小模型写分块规则、再从原文本抽取，与规则和语义切分的差异；等平均长度 178 不等每次召回同 token 数或完整覆盖。Table 2 的 MoC ROUGE-L 为 0.4510、较优单标记 0.4470；这是有限 QA 指标，仍需验原文跨度、匹配失败、解析费用与完整 RAG 开销。

### [SpurLens](https://arxiv.org/abs/2503.08884v1)

[§§3–6 Tables 1/4](https://arxiv.org/html/2503.08884v1#S5)筛同一目标类的有／无共现图，不是逐图只改背景。Table 1 的 COCO Qwen2-VL 两侧识别 94.5%／81.5%；Table 4 两阶段询问降低高共现误报（9.5%→4.0%），也降低无线索识别（91.9%→82.3%），两指标分别来自 Spurious ImageNet 和 HardImageNet。筛样、人工查验和额外模型调用均计费，编码器探针不排除语言端贡献。

### [AF-LDM](https://arxiv.org/abs/2503.09419v1)

[§§3–4.1、Table 3、附录 D](https://arxiv.org/html/2503.09419v1#S4.SS1)的 FFHQ 对照中，推理期 CFA 的原 LDM 到最终 AF-LDM，latent SPSNR 38.22→40.94，但 FID 14.91→19.05。训练等变损失、重采样和跨参考读均不能从代理分数中免账；参考未见的新内容、遮挡或大运动仍不能获得一般一致性保证。

### [TPDiff](https://arxiv.org/abs/2503.09566v1)

[§§3.2–3.5、§4 Tables 1/3](https://arxiv.org/html/2503.09566v1#S4)用早期较少帧、后期全帧并在过渡补噪声。均为 30 个去噪步时，MiniFlux-vid 20.79→12.18 s、AnimateDiff 6.01→4.04 s。去训练数据噪声配对时两底座 FVD 均退；不补推理校正噪声有定性闪烁/模糊。同去噪步数不证明模型调用数、训练预算相同，也未测端到端服务开销或实时出帧。

## 5. 缺口与下一步

- 无尚可执行的本窗必需工作。[整日独立复核](../_sources/daily-20250314/INDEPENDENT.md#qllm-实际写后与整窗签收)含候选和源覆盖的范围；HF 唯一 Replacement #736 的精确版本对照不支持实质增量，不计候选。
- **本窗终态保留项。** FAIR、Z.ai、百度、MiniMax 的历史目录缺口已在 [DISCOVERY](../_sources/daily-20250314/DISCOVERY.md#窄补查与来源停点)记录精确查询及回放；只在获等范围的近窗官方清单、可信原样回放或具名原件时重开对应路由，不把空响应当零，不用于正面证据，不进入 Books，不支撑无遗漏声明。腾讯混元只在用户恢复授权后定点重开，适用相同隔离，不计零命中。
- **窗外不回填。** Gemini Robotics 03-12；Hidden Objectives 及 Token-saving 以原 `publishedOn` 分别落在北京 03-14 00:00、00:24；Subobject-level 的可证 v3 公告也为 03-14。具名 FAIR 官发要归本窗，须有明确落在北京 03-13 的同正文历史发布原件，再定点重开而不重复计家族。

## 6. 复核

复核者：协调 Codex 与 Dirac（非本日报作者）。

结论：通过

[独立记录](../_sources/daily-20250314/INDEPENDENT.md#qllm-实际写后与整窗签收)核准入、13 项必要证据和 Books 处置、当窗修订与具名排除、QLLM 实际写后与两侧、源覆盖和终态外部缺口。未使用历史待补目录作无遗漏保证。
