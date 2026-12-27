# 2023-05-24 Daily：第三组独立证据复核

**结论：第三组有条件通过，待作者更正；旧 RWKV 差额、代表排除、机构停点通过分项复核。** 作者更正下列正文后，§6 可引用本回执作为第三组的独立复核，不代替日级终审。复核者为 04-01～04-10 分片作者，未写本日报或本日报所涉 Books；没有重做 Sagan 已复核的第一、二组，也没有重扫宽标题。

## 给当日作者 Archimedes：更正 §4

1. **#244 PiVe，Table 3：** 不写「重复提示优于离线修图」的无条件结论。KELM Single Verifier 第四轮，迭代提示对离线追加的 T-F1 `20.17 / 18.55`、G-F1 `6.61 / 6.17`、GED `11.95 / 12.18` 支持前三项更好，但 G-BS `86.83 / 86.94` 反向。Table 4 的六示例另改初始生成条件，不当成等调用预算。
2. **#246 PINS，Tables 6–7：** Table 7 同两行同时给出 RTE 的 `0.110→0.041 s`、`69.3→69.0` 和 `340→38 MB`（0%→80%，Xeon E5-2640、batch 1、DeepSparse/CSR）；把「质量是另一个比较」改为同一稀疏执行对照。真正独立的是 Table 6 的目标消融 `70.9/70.3/72.7`，同为 RTE，但不是 Table 7 的实验行。
3. **#216 InstructVid2Vid，§4.1：** 8 帧、`512×512` 是输入采样设置，50 步 DDIM 是生成时采样器；勿合写为 50 步用于训练。Table 2 的帧差/光流消融数值照旧。
4. **#341 AuT-Few，§5.1/Table 2：** 将「所测训练成本约七倍」改为相对 T-Few 的估算训练 FLOPs 约七倍，按 FLOPs/token 和处理 token 数计，不是本表实测墙钟时长。
5. **#527 Meta-in-context，§§3.1、3.3：** Fig. 2 是人工一维负斜率任务；Fig. 4 的 `42×50` 是从 60 个真实回归数据集剔除不足五特征后的提示模拟，五特征设置，报告 RMSE 和输出范围，非 42 次负斜率检验。把「根模型」改为同一模型在后续任务中的上下文先验，不写参数更新。
6. **#729 跨语影响，§4：** Fig. 1 画 PAWS-X 正向样本移除；负向样本移除的 Fig. 7 也为 PAWS-X。XNLI 前 100 个负向样本移除未出现对称置信度升幅见 §4 Results 文字，不挂到 Fig. 1 或 Fig. 7。Table 4 的平行数据份额不是语言份额因果效应。

## 十七项的确版与处置

按 [第三组原位次](DISCOVERY.md#第三组确版与尾部恢复点)逐条对两份原榜及 exact-v1 正文/必要表图，读回 [当前 §4](../../24/README.md#4-证据与知识整合) 和相应 §3 处置。下列链接为所读确版。六条更正不改变准入或 17 项「仅报告」，未发现需要新增 Books 的差额。

| 原榜 / 版本 | 独立读回的比较与边界 |
| --- | --- |
| New #60 [OPT-R](https://arxiv.org/pdf/2305.12001v1) | §3.2、§4 Tables 2–4：四评分规则取峰；数值 44.8/65.2/64.7、类比 49.0/62.9/60.8 不能归因于解释监督独占。计训练解释和示例成本。 |
| New #141 [Diffusion Co-Policy](https://arxiv.org/pdf/2305.12171v1) | Tables I–II：搭档近期动作作条件；留出布局/新构型各 84，CoDP-H/CoDP 的三种子平均分别 77.38/67.86、32.54/28.97；有人试验是另一分母，不支持安全外推。 |
| New #154 [GraVAC](https://arxiv.org/pdf/2305.12201v1) | §III 算法允许稠密回退，§IV 的示例轨迹也可退至最小压缩率 10×，并非每次都退稠密。Table II 对 Top-k 10×，ResNet101 4.32×、80.2% 对 80.14%；VGG16 1.95×、90.48%，静态 RedSync 1000× 则 3.6×、90.3%。是旧 V100 集群训练时间，不是字节量折算。 |
| New #193 [Lookahead Attention](https://arxiv.org/pdf/2305.12272v1) | §2、§§4.2–4.3 Figs. 3–5：候选续写不是真未来，温度影响依任务，额外普通层不是等 rollout 预算；非无损加速。 |
| New #216 [InstructVid2Vid](https://arxiv.org/pdf/2305.12328v1) | §4.1、Table 2：帧差 38.91→30.67、光流代理 12.86→9.49，不能代长视频运动与指令遵守；采样角色按上改。 |
| New #244 [PiVe](https://arxiv.org/pdf/2305.12392v1) | Tables 3–4：迭代与离线改图有实对照，G-BS 的反例及六示例预算按上补。 |
| New #246 [PINS](https://arxiv.org/pdf/2305.12394v1) | Tables 6–7：先区分稀疏训练目标与实际执行；Table 7 的质量、时间、体积是同组，按上改。 |
| New #299 [Autotelic Agents](https://arxiv.org/pdf/2305.12487v1) | §4、Figs. 2–3：普通文本环境，69 个手编目标/奖励；不新增交互的 oracle 重标区分行为和目标标签，不可充作在线策略。 |
| New #341 [AuT-Few](https://arxiv.org/pdf/2305.12576v1) | Tables 1–2：同 T0-3B、每类 32/五次，66.3±2.5 对 64.2±2.4；Amazon-CF 为 MCC。仍用标注筛选，按上说明成本口径。 |
| New #364 [BBNLI-next](https://arxiv.org/pdf/2305.12620v1) | 只核普通诊断汇总。Tables 6–7 的 AlBERT 29.78 由方向和双方误差 7.45、7.28、15.04 构成（舍入），不映射自然频率。 |
| New #461 [ICL as Kernel Regression](https://arxiv.org/pdf/2305.12766v1) | §§4–5、Figs. 3–4：HMM 假设和特选 GPT-J 头是不同证据；89.2% 对模型/86.4% 对真值，相关图弱，不证因果。 |
| New #527 [Meta-in-context](https://arxiv.org/pdf/2305.12907v1) | Figs. 2、4 及补充 GPT-4：两种回归设置分开，任务经验积在上下文中，按上改实验身份。 |
| New #623 [ControlVideo](https://arxiv.org/pdf/2305.13077v1) | Tables 1、3：25 DAVIS 输入×5 提示，跨帧交互与 smoother 对照有边界；全交互要额外时间，不从代理推出长视频无闪烁。 |
| New #650 [Diffusion Policy Representation](https://arxiv.org/pdf/2305.13122v1) | Table 1、§7.3：动作改进、分布拟合分开；100/20 步 HalfCheetah 均值 10472.31/9343.69，Walker 4409.18/4467.20 反向；带波动、不推显著性或控制时限。 |
| New #726 [OOD Detection](https://arxiv.org/pdf/2305.13282v1) | Table 2：KNN FPR95 的 20NG→SST-2 `0/.155` 与 NewsCategory 同域异类 `.845/.465` 是相反选择，不能混成 Mahalanobis 读出或无 ID 参考数据。 |
| New #729 [Cross-lingual Influence](https://arxiv.org/pdf/2305.13286v1) | §§3–4、Table 4 与 Appendix A：排序和删样重训有边界，按上改图/文定位；不能由归因排序得因果配比。 |
| New #734 [VideoLLM](https://arxiv.org/pdf/2305.13292v1) | Table 3：同 GPT-2 OAD 的 Top-5 Recall 基础 20.1、四档 LoRA 19.5–19.8、prefix r4 21.4，参数数不同；不跨任务替换 PEFT 选择。 |

**代表排除 New #119 通过。** [2305.12130v1](https://arxiv.org/pdf/2305.12130v1) §§II–IV 组合缓存模型与历史示例；§IV 是 100 时隙的 Poisson 数值模拟，以其衰减、切换和云边价格假设计账，未跑图示模型的真实生成质量、切换或链路。排除的是相对于已有缓存/时效规则缺可归属实效差额，不是因使用模拟即排除。

## RWKV 旧图、机构和恢复点

- **RWKV 通过。** [五月较早固定 README](https://raw.githubusercontent.com/BlinkDL/RWKV-LM/a8a6809b52a14151e2489d1229687aa813a4ada9/README.md)及其 [Git tree](https://api.github.com/repos/BlinkDL/RWKV-LM/git/trees/a8a6809b52a14151e2489d1229687aa813a4ada9)确认 `truncated:false`、`RWKV-eval2.png` 为 [blob `2dddc455…`](https://api.github.com/repos/BlinkDL/RWKV-LM/git/blobs/2dddc4553ecc0fae8ea8b3066fce86f7e58b43cc)。实际图 70,306 bytes、1174×198，SHA-256 `1677e01505e99e9359f99ef695e094e974f990bc995554886149473531b40a7c`。对 [2305.13048v1](https://arxiv.org/pdf/2305.13048v1) 附录 H Tables 3–4，读回 14.2B 的 LAMBADA/PIQA/TriviaQA `70.83/77.48/24.58` 以及插值行 `70.94/76.49/22.37` 和 7.4B 行；这些不计本窗新实测。只收 §6/附录 I Figs. 10–11 的生成资源比较（CPU EPYC 30 核/200 GiB，GPU A100 80GB，FP32；Fig. 10 不含参数，不是服务峰值；Fig. 11 是生成时间，不是部署吞吐/SLO）。按这个窄差额 `2+2+2=6` 及「仅报告」成立，不重写 Ch22。
- **机构保留边界通过。** OpenAI 官方 RSS 1492 条按 UTC `[05-22 16:00, 05-23 16:00)` 重算零；Google 当窗 Atom 零 entry，不代 Publications/DeepMind 的空 CDX；Anthropic [05-27 后邻回放](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)正文有 May 4/24 标记，不能代当天目录。FAIR 的 [窗内真回放](https://web.archive.org/web/20230522184227id_/https://research.facebook.com/publications/)原 gzip 哈希 `0b325e96bf3ef7bae8b074a2c5287187c76715efd61447e6169c3f1a16595a51`，含六/八月条目及 Load More，不是可裁日的档案；旧 research 路径唯一捕获 05-24 06:05:53Z 在窗外。MMS [Newsroom](https://about.fb.com/news/2023/05/ai-massively-multilingual-speech-technology/)原 `16:15:45Z` 落窗，[PR #5110](https://github.com/facebookresearch/fairseq/pull/5110)的公开 main `merged_at=05-22 04:15:50Z` 落前窗，[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.13516)注册 `05-24 01:04:53Z` 结合截止时刻落后一北京日。三者不能替代尚缺时点的 FAIR 技术正文首公开；窗内 README 目录/链接改动不重计机制。
- Qwen 两端、DeepSeek 两端、Moonshot 三端、MiniMax 三端的指定精确 CDX 回空，只证明各端点/过滤范围的归档缺口。智谱旧仓 README 导入社区链接、百度 ERNIE 旧分支原 `commitGroups=[]` 都不代机构同期目录；Hunyuan 保持暂停。按 [§5](../../24/README.md#5-缺口与下一步)取得同期可裁官方目录或一方具日技术正文再重开，不用于正面证据、Books 或无遗漏断言。
- **仍非整日覆盖。** [01:22:54](https://web.archive.org/web/20230523012254id_/https://arxiv.org/list/cs/new)和 [15:49:55](https://web.archive.org/web/20230523154955id_/http://arxiv.org/list/cs/new)原榜均为 `announced Tue, 23 May 23`，逐序相同：New 1–750 / Cross 751–850 / Replace 851–1250。独立按 ID 对账 1,442 个 DataCite 原对象、1,250 个公告 ID、847 重叠、595 仅注册；595 的原主题字段无所列 12 个项目标签，只是主题查漏。核对了 [尾部停点](DISCOVERY.md#第三组确版与尾部恢复点) 的原榜位次：Cross `819/832/841`；Replace `861/919/988/1007/1078/1122/1130/1133/1138/1146/1154/1185/1193/1194/1226/1233/1246/1248`。这些是作者/协调人待裁的日期与版本差额，本回执没有关闭它们、没有覆盖无关条目，也不应把 §2 arXiv 改成已检查。继续按确版与必要前版定点，不复扫宽标题。
