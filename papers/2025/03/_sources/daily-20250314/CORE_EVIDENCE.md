# 2025-03-14 Daily：作者证据

北京时间 2025-03-13，均为精确 v1；作者静态审阅，不是复现、独立签收或书稿改动。

## SAGE-KV · 2503.08879v1

- [§2 Fig. 1、App A.2](https://arxiv.org/html/2503.08879v1#S2)：完整 Prefill 已完成后，prompt 最末 query 按层、head 为中段选择少数历史 KV；保开头与最近窗口，以原逻辑位置读取。近期窗口会滚动，先选的中段在本实验不随每个 Decode 步重选；不是不保全量 KV 的 Prefill，也不是可随时找回未选状态的稀疏读取。
- [§3 Table 1、Fig. 2、§4](https://arxiv.org/html/2503.08879v1#S3)：LongBench 中 Llama3.1-8B-Instruct (128k) 的 FullAttention、SAGE-KV 平均各 53.01、52.49，Llama-3-8B-ProLong-512k 为 47.74、47.64，Qwen2.5-7B-Instruct 为 52.13、51.19。Fig. 2 在 Llama3.1 的八任务切片匹配质量，2K 对 StreamLLM 8K、4K 对 Quest 8K 是 token 预算比较，不能推峰值 HBM、KV 字节、吞吐或 TTFT 的相同倍数。表内另比较修过相对/绝对位置的 StreamLLM，不将 HF 实现反侧归因于静态方法本身。
- 还要计全 Prefill、分数和选择、临时张量、行 gather/布局转换与页是否实际释放；§4 承认短答任务不证长生成可用，一次压缩的收益不授永久驱逐许可。Ch45 的「读取、保留与淘汰」已分决策；报告保留此实现的有限实证，不建议改书。

## QLLM · 2503.09304v1

- [§3.1–3.3](https://arxiv.org/html/2503.09304v1#S3)：MoE 路由后的 token 可按 expert 队列暂存，调度器在已有 attention/router 进度上接入高优先请求，已完成 expert 及当前层中间状态需保存，未完成路由贡献仍须会合再推进。统一 KV 对象减少对整 batch 的分拆合并，不等已发 kernel 能被立即打断，也不代表随意删 expert 贡献。
- [§4 Figs. 2–4](https://arxiv.org/html/2503.09304v1#S4)：单 A100 80GB、Mixtral 8×7B、4-bit 权重/FP16 精度、ShareGPT 中随机 20% LS、Poisson 到达、最大 batch 32；比较 HF TGI 原调度。受测 3 秒 LS TTFT 门限下，报告至 7 请求/秒；整体 job completion rate 近似，但 BE 周转增加约 1.38×，峰值 2.04×。摘要写 65.5× 平均 TTFT，§4 写 65.2×，不采单一倍率。优先级不敏感的对照不能隔离与成熟优先调度器的差额。
- 全账有中间 activation 与未完成 expert 等待、router 后状态管理、较小 kernel/批的调度开销、低优先拖尾及多卡通信/rank 依赖；不签生产 SLO、低优先等待有界或更改 checkpoint 的同法。[Ch46 实际邻接](../../../../../books/part-05-inference-system/46-continuous-batching.md#计算前沿可以按层组推进)已有按连续层组跨轮混合 Prefill/Decode 与保存 hidden/KV/cursor；本案更窄的差额是同一 MoE 层内先保存已完成 expert 贡献，把未完成任务留队时让另一请求就绪部分先跑，后续层仍须等待本请求全部必需贡献。是否值得作为一段受限分支待独立证据确认；不另写 Ch56 的普通优先排队，不预写 Books。

## Search-R1 · 2503.09516v1

- [§3.1–3.4](https://arxiv.org/html/2503.09516v1#S3)：多轮交错 rollout 让检索返回成为后续策略的条件输入，但外部返回 token 不计 policy loss；查询与答案等策略 token 仍属于相应样本。只用答案终局的规则奖励；资格来自 producer，不是因为返回文本更像标准答案，掩码不证明检索内容可信或实际被用。
- [§4 Tables 2、§5 Table 3/4 Fig. 4b](https://arxiv.org/html/2503.09516v1#S5)：E5 + 2018 Wikipedia、每次取 3 passages、NQ/HotpotQA 合并训练、七个 QA 的 EM。Llama3.2-3B-base 同掩码消融平均 0.305 对 0.147；同骨干 instruct 的 GRPO 比 PPO 反例 0.263 对 0.322。Table 2 的 Llama3.2-3B-instruct 在 2Wiki，Search-R1 0.233 低于 R1-instruct 0.269；固定每次返回数不是匹配检索轮数、训练算力或总服务调用。
- 覆盖索引/权限、工具失败、有效证据使用、检索/生成多轮及成本仍独立；Ch33 已明示工具观察不计 policy loss，Ch76 负责来源与证据使用，不重复写。本文不授同样训练收益、活动网络搜索权限或线上可靠性。

## Plan-and-Act · 2503.09572v1

- [§3–4](https://arxiv.org/html/2503.09572v1#S3)：把成功动作轨迹作为计划标注的依据，再用可独立扩充的高层计划训练 planner；executor 处理本地状态，静态计划不够用时，重规划显式消费当前执行观察而非复用原始任务文字。合成扩面、筛选与更好的初始计划有共同贡献，不能只归因“模型多一个角色”。
- [§5 Table 1](https://arxiv.org/html/2503.09572v1#S5)：WebArena-Lite 165 条二元整任务成功；同表最后一列固定带合成轨迹的 executor，静态 + Targeted Augmentation 43.63，动态重规划 53.94；零样本 Base planner 23.63 低于 No Planner 36.97。动态分支另外有 LoRA 与对应合成重规划数据，不是只切换运行时开关的单因子消融；额外 GPT-4o 教师、数据筛选、planner/replanner 调用、环境动作皆有费用，未证等总预算或开放站点泛化。
- Ch79 已区分旧计划与新观察、重规划触发和执行验收；这组有限训练证据仅报告，不把模型计划或沙箱完成当授权。

## Cost-Optimal GQA · 2503.09579v1

- [§3 Table 2、§4.1–4.2 Figs. 1–3](https://arxiv.org/html/2503.09579v1#S4)：模型宽度与 head 数解耦后，`n_kv` 主要改序列依赖的 KV 项，`n_h` 主要改注意力 FLOPs；参数宽度、层数和上下文长度一起决定优选点。实验在类 Llama-3 结构，固定宽深比 `d/L=128`，多数训练取 SlimPajama 10B tokens；Fig. 1 用 8K 训练长度，成本横轴按 128K 推理上下文估算，权重与 KV 均假设 BF16，不是整套服务的同长度实测。
- [§4.4–4.5、§5 与 Limitations](https://arxiv.org/html/2503.09579v1#S5)：短上下文参数成本占主导，削 head 的收益小；部分 2K→64K 后适配 loss 向同设置从头训练收敛只是单类证据。图中的内存基于参数和 KV 元素数及 BF16 假设，训练 FLOPs 是近似；未实测其他精度、布局、TP 复制、带宽、kernel 与 wall-clock，不给适用于全模型或流量分布的定值。
- Ch15 已给 Hq/Hkv 分责及 TP 复制约束，本案保固定账本下的窄对照，仅报告，不把估算趋势或拟合曲线改成默认配置。

## Block Diffusion · 仅当窗修订差额

- [02-17 窗前作者提交 PDF](https://web.archive.org/web/20250217034920id_/https://openreview.net/pdf?id=tyEyYT267x)（实读 19 页）§6.3 Table 6 在 1,024 output、各模型自己的 NFE 下比较 AR、SSD-LM、SAD3-LM，已具备块间自回归、块内扩散、块后 KV 缓存和训练噪声方差分析；不将这些视作 03-13 新机制。
- [当窗 arXiv v1 PDF](https://arxiv.org/pdf/2503.09573v1)（实读 28 页）§6.2 Tables 6–7：增加 500 个自由长度样本的分布（BD3 block 16 中位 798、最大 9,982；作者样本受 EOS 或低熵停点影响），以及 300 样本、1,024／2,048 两档生成困惑度与 NFE。2,048 在同列 2K NFE 时，block 4 为 23.6、MDLM 41.3、AR 13.2；它是同一 evaluator 的生成困惑度，不是训练 NLL、真实任务或服务 t/s。不同训练 token 预算、模型前向形状、缓存及硬件不能由同 NFE 折算。窗前旧表与新表的 AR 也不是同一个可直接相减测量。
- [历史论坛时间与身份](DISCOVERY.md#具名日期与代表排除)只支撑较早同家族和当窗根帖修改；不证明当时 OpenReview PDF 与 arXiv v1 字节相等。本窗只报告可读精确 v1 相对最早取得的窗前版本的实验差额，不改先前机制或评分。

## 窗外具名证据：Hidden Objectives

当时 [Anthropic 官文回放](https://web.archive.org/web/20250313162523id_/https://www.anthropic.com/research/auditing-hidden-objectives)及其链接的[正式 PDF](https://assets.anthropic.com/m/317564659027fb33/original/Auditing-Language-Models-for-Hidden-Objectives.pdf)定位盲审、证据权限与诊断覆盖。§4–6 的四队不是随机同权限对照，初始盲查与事后线索阶段不能合并，三队找到已知目标不等可迁移召回率。此处仅保存排重和防御评价边界，不提实验构造或规避方法，不作为本窗证据或 Books。

## 后续作者证据

| 榜位与原件 | 机制、匹配项与反侧 | 成本与 Books 判断 |
| --- | --- | --- |
| #245 [In-Context Defense v1 §4 Table 6、§5](https://arxiv.org/html/2503.09241v1#S4) | VisualWebArena 对照在 GPT-4o、最多十步的设置下比较风险判断顺序。防御先行的攻击成功率 0.003 对 0.057，同一受攻击设置的任务成功率也较低（0.444 对 0.492）；不作干净任务结果，其他平台指标不拼同一总体。 | 示范增加首轮开销，格式遵循并不总成立。仅报告：[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) 已区分内层判断与独立动作准入；不整理攻击复现或绕过。 |
| #296 [Safer or Luckier v1 §§2–4、Table 2、Figs. 3–4](https://arxiv.org/html/2503.09347v1#S4) | 11 judge、5 模型家族；安全内容匹配的对照与比较胜率、人类一致率、重复性分别解释。按已观察到的互补偏差选三 judge 多数投票，仍有残差；不是盲选或持出证明。 | 多次调用、选组合、留出及人核均计费。仅报告：[Ch66 多 judge 的尺度与共同偏差](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多-judge-的尺度与共同偏差必须分开)已分一致与共偏；不记录规避方法。 |
| #416 [BIMBA v1 §§4–6.3、Table 2](https://arxiv.org/html/2503.09590v1#S6.SS3) | 时空 query 交织进双向选择性扫描，先压视频再给 LLM；保池化和全注意力反侧，后者在所测长输入可 OOM。Table 2 同 LLaMA 分支不带／带问题的 NExT-QA 75.57／76.61，EgoSchema 62.20／64.33；主模型不用问题条件，以重用同视频的 token，不能同时继承条件化分数和无重编码。 | 帧编码和全段双向压缩仍须付费，少 token 不代覆盖，更不是在线只读过去。[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#未来问题连续采样与异常细节)已有未来问题、稀疏观察与读口边界；有限压缩器与 VQA 对照仅报告。 |
| #421 [MoC v1 §§3–4.3、Tables 1–3](https://arxiv.org/html/2503.09600v1#S4.SS3) | 约 20K 监督数据训练 1.5B 分块模型，先产生边界规则再从原文抽取，而非重写片段；等平均长 178，CRUD 用 top-8、DuReader/WebCPM 用 top-5，不是等每次字符/token 账。Table 2 的 ROUGE-L 0.4510 对较优单标记 0.4470；基准差不证明命中前提和引用完整。 | 规则生成、匹配与解析均需计费，重复标记或失配需保可验证原文位置及确定性回退。仅报告：[Ch76 Chunking](../../../../../books/part-07-agent/76-rag.md#chunking-是信息边界设计)已以信息边界和保依赖为 owner，未取得改其证据接纳的证据。 |
| #72 [SpurLens v1 §§3–6、Tables 1/4](https://arxiv.org/html/2503.08884v1#S5) | 按同目标类从现有图筛有／无共现线索，再分别测识别与误报；不是逐图只改背景的干预。COCO Qwen2-VL 94.5% 对 81.5% 是 Table 1 展示的两侧均值。Table 4 Qwen2 两阶段询问使高共现组误报 9.5%→4.0%，但无线索识别 91.9%→82.3%；两指标来自不同数据集。视觉编码探针能重现部分差，不排除语言端贡献。 | 线索提名、检测筛选、人工抽查、多问均计费。仅报告给 [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)：抽样对照不是配对因果，有限数据不宜升级成统一幻觉指标。 |
| #338 [AF-LDM v1 §§3–4.1、Tables 2/3、附录 D](https://arxiv.org/html/2503.09419v1#S4.SS1) | 对带限 latent 约束亚像素平移，兼有抗混叠构件、训练等变损失及交叉帧注意力。FFHQ 原 LDM 加推理期 CFA 的 FID / latent SPSNR 14.91 / 38.22，最终 AF-LDM 19.05 / 40.94；等变代理提高但 FID 反退。视频编辑依赖参考帧，会受遮挡与新内容影响。 | FFT/重采样、训练损失与额外 reference 访问都计费，未以 SPSNR 证明生产开销或任意几何。只报告给 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)：参考/遮挡已有边界，局部平移是受限实验，不当作三维一致性。 |
| #406 [TPDiff v1 §§3.2–3.5、§4.2/4.4 Tables 1/3](https://arxiv.org/html/2503.09566v1#S4) | 早段低帧率、末段才跑满帧率；切换有插值、噪声校正及分阶段训练。30 个去噪步下 MiniFlux-vid 20.79→12.18 s、AnimateDiff 6.01→4.04 s；移除数据噪声配对时，两基线 FVD 均更差；不补校正噪声有闪烁/模糊的定性反侧。 | 同去噪步数不等同模型调用数、步长或训练预算；未测全服务时延。仅报告：相邻 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已说明噪声阶段改变网格的每步计算及升网格噪声耦合；本作有限新增是沿时间轴扩帧的具体证据，不写成通用训练或播放路径。 |
