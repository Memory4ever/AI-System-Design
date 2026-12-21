# 2023-10-25 独立实际稿复核

复核者：本对话，非 [10-25 日报](../../25/README.md)作者。窗口为北京时间 2023-10-24，UTC `[2023-10-23T16:00:00Z, 2023-10-24T16:00:00Z)`。检查实稿 §§1–5、[同期来源记录](SOURCES.md)、23 条候选精确版本、所述对照及 Books 处置，另核高信号和分层代表排除。不复现实验，不写 README、Books 或共享状态。

**结论：整日未通过。** #461 与 #988 当前对照口径有误，#1166 把旧表当成新证据，均可立即改稿；另有具体呈现与收口项如下。现有 23 行归属日不移动；如以真实新增 Falcon 表替换 #1166 的新增命题，可保这一修订家族。仅 #461 建议协调一个窄 Ch22 PRE，未授权落书，不是 POST。

## 可执行修订

1. **#461 分段训练的基线与 Books。** [v1](https://arxiv.org/pdf/2310.14633v1) Fig.1/§§3.1、4.3–4.4 明确是从同一长文抽取连续、互不重叠的短片，保留原绝对位置/相对距离后用 CLM 续训；没有读取被删的片段，也不是只对同一内容加坐标偏移。Table 4 的 `OOTB` 已经在原长上做一轮 arXiv 域适配，Pythia 的 69.288→5.891 是再做 `chunk-0.25`，**不是域适配本身的收益**；同表 Bloom/ALiBi 7.773→7.295。分开验证额外域适配的是 §5.4/Table 5：ALiBi 原长再训 7.417、抽段 7.295；APE 分别 7.050、6.425（均 4Lt PPL）。Table 3 的开发 APE `full` 在 **2Lt** 不抽段训练而在 **4Lt** 测得 7.819、`chunk-0.25` 7.989，RoPE `full` 的 4Lt 无值。请改 §4 对照名称与图号（机制 Fig.1，Fig.2 为 OOTB 外推），保跨模型混杂、长任务无直接数据及全成本边界。
2. **#988 SMoE 非等 FLOPs。** [v2](https://arxiv.org/pdf/2305.02176v2) Table 3 的参数、FLOPs/tok「same as Table 2」是**沿用各行在 Table 2 的各自配置**，不是 SMoE 与 Vanilla 等 FLOPs：两行均 963M 总参数，但 Vanilla MoE 606M、SMoE-4-12 656M FLOPs/tok。OPUS-100 31.36→32.37 BLEU、低资源 xxx→eng 33.21→31.37 均成立，且 [v1](https://arxiv.org/pdf/2305.02176v1) 无这组 OPUS-100 结果。请改 §§3–4「同算子/按先前设置匹配」的读法，明确非等计算、无实测专家通信。Ch21 已有激活/总量、容量与负载不均分责，不写。
3. **#1166 OmniQuant 去掉伪增量，换真实新增。** [v1 Tables A6–A7](https://arxiv.org/pdf/2308.13137v1#page=18) 已有 [v2 Tables A4–A5](https://arxiv.org/pdf/2308.13137v2#page=14) 的 W4A4 域对照 11.23/12.17/12.04 和 128/256 条 11.23/11.41，相同各数据表格并非当窗证据。可替换为确实新增的 [v2 §4.1、App. A6 Table A9](https://arxiv.org/pdf/2308.13137v2#page=18) Falcon-180B：同 W3A16g512，RTN/OmniQuant 均报 65 GB、单 A100 80 GB，WikiText2 PPL 5.33/3.71；BF16/FP16 参照 335 GB、5×A100、3.29，硬件并不配平。BoolQ 78.37/84.03 仍低于浮点 86.85。只认证该组容量/质量对照，非端到端吞吐或低位普胜；独立算校准、模型放置和实际后端代价。Ch49「校准人口与重构目标不能互相代替」已有分责，不写。请同时改 §§1/3/4 及有冲突的来源说明，不能以被移表支撑修订。
4. **两处证据表述。** #923 ATMAN [v3](https://arxiv.org/pdf/2301.08110v3) App. A10/Table 3 的 BLIP 数据成立；像素粒度表是 **Table 2** 的 IxG/IG/GC 比较，不是 ATMAN 自身的像素级消融，且 [v2](https://arxiv.org/pdf/2301.08110v2) 已讨论像素级基线。请明确两个证据对象。#679 FedPepTAO [v1](https://arxiv.org/pdf/2310.15080v1) §3.2/Alg.1 先交换全部层的 **prompt 参数若干轮**，之后按本地隐状态关联/曲率启发式和中心汇总筛共享层，再执行之后的选择性通信；不是全程只通信选中层。请把这一起步费用写实；Table 2 局部耗时及 Ch36 处置可保。

**#461 Books 协调（只读 PRE 建议）：** Stable Node `MODEL-LONG-CONTEXT`；实读 [Ch22「位置索引一致性」](../../../../../books/part-02-model/22-long-context.md#位置索引一致性需要保持内容与可见性不变)两段及其下一段文档独立编号，[Ch13](../../../../../books/part-02-model/13-position-encoding.md#选择位置接口还要固定任务与训练史)是位置映射/相位校准，不持有跨片训练人口；Ch27 的素材/标签抽样是上游，不拥有以固定输入长度扩大训练坐标跨度的目标。现有 Ch22 位置跳跃段保全 token 与 mask，RAT+ 是先写全长 recurrence 后稀疏读取，均不是本稿训练前实际掐掉上下文。最小落点：在位置一致性两段之后、MSA 独立文档段之前，仅并列「固定训练输入 token 数，真实抽片却不把留下片段位置压紧」；保段内连续、两种可见历史与跨段 CLM 目标的差别，列上述短基线、全长对照缺口、原长域适配/重复过源数据及评估成本。局部 PPL 不替代真实长任务、实际显存或服务预算；任务反退保原域适配、经验证位置扰动或负担得起的完整长训。唯一来源 `SF-2023-ARXIV-2310-14633`。作者修正报告后由主对话协调 PRE/写入者和实际 POST，当前未写。

## 逐条回执

| 原榜 / 家族 | 当窗确版与处置 |
| --- | --- |
| New #461 分段上下文 | 准入及 7 分必要深审成立；证据修正和窄 Ch22 差额见上。 |
| New #491 [Tree of Clarifications v1](https://arxiv.org/pdf/2310.14696v1) | §3 以原问题、子答、支持段验范围；ASQA Table 1 树未剪/剪的 D-F1 32.4/33.7、R-L 40.0/39.7；Table 3 12,838/40.9 与 4,239/59.3 是筛后不同人口。§5 给每问少于 20 次的上界，不是等费对照。Ch76 证据消费与分支验证、Ch78 用户确认的分界成立；仅报告。 |
| New #342 [Prompt prioritization v1](https://arxiv.org/pdf/2310.14424v1) | Table 2 Flan 同家族 top20% KL/CE 少平局 54.64%/51.15%，基数为随机抽题，非节省同等总标注；Figs.5–6 与 Table 3 只在该批人工人口/排列上参照。Ch66「自适应出题同时改变测试人口」及 Elo 顺序边界已覆盖。 |
| New #426 [HallusionBench v1](https://arxiv.org/pdf/2310.14566v1) | 24 页确版 §§2.1–2.4/Figs.13、18 区分无图、编辑图及旋转图；有分歧不推定位到单一层，未借后版 leaderboard。Ch66 构念、成对真值及独立人口边界已覆盖。 |
| New #516 [MCC-KD v1](https://arxiv.org/pdf/2310.14747v1) | §§3–4/Table 2 的 GSM8K 38.01→41.58、CommonsenseQA 78.42→78.46 及 Table 3 固定五理由的筛选/一致性消融成立。Ch29「概率形状与序列分布不是正确性标签」及轨迹监督分责成立；仅报告。 |
| New #206 [Fine-Grained Ranker v1](https://arxiv.org/pdf/2310.14122v1) | Tables 2–3：RG-2L/3L/三数字 0.4789/0.4992/0.4768；3L 峰值似然工作点 0.5005 可超过期望 0.4992。不等概率真值；Ch66「排序、概率校准与放行阈值」及 Ch76「排名次序与分数校准」均已有覆盖。 |
| New #553 [ALCUNA v1](https://arxiv.org/pdf/2310.14820v1) | §§3–4 的知识理解、区分和关联是合成构念。ChatGPT CoT 68.75/61.78/35.36，ChatGLM 关联 10.29→4.97 属反侧，不能合成真实新知识能力；Ch66 已有覆盖。 |
| New #626 [Penalty Decoding v1](https://arxiv.org/pdf/2310.14971v1) | Table 2 GPT-2 XL/WebText 对 contrastive 的 98.73/91.26、多样性更高但 coherence −2.15/−1.38 和输出长度不同；不从排印推 EOS 可执行实现。Ch44 局部 logits/停止与预算分验，留作局部报告。 |
| New #707 [SpecTr v1](https://arxiv.org/pdf/2310.15141v1) | 现重新取 [10-15 07:36:09Z 匿名 PDF 回放](https://web.archive.org/web/20231015073609id_/https://openreview.net/pdf?id=d0mGsaheuT)，HTTP 200、18 页、455,883 bytes，SHA-256 `bc8e964dc4e23015013c5265a29c56af68431d4b112632939a31dabad1b7580f`。早 Table 1 是 6M/97M LM1B 的每串行调用 tokens；当窗 §7/Table 1 才有 PaLM-2 Gecko/Bison 1,000 prompts/3 seeds：K=1、L=8 的 1.56× 与 K=8、L=8 的 2.13×，旧单草稿 L=4 为 1.67×。不重认算法首发。Ch48 已有多路径提议/剩余质量回退与进度不等成本，两阶段分界通过。 |
| Replacement #923 ATMAN | [v2](https://arxiv.org/pdf/2301.08110v2)→[v3](https://arxiv.org/pdf/2301.08110v3) 的 BLIP Table 3 确为增量，Chefer/ATMAN mAP 59.7/64.6、mAR 20.2/26.4；像素级评价归属须按上修正。Ch66 不将干预读出变成内部真值，仅报告。 |
| Replacement #961 [Context-faithful v2](https://arxiv.org/pdf/2303.11315v2) | [v1](https://arxiv.org/pdf/2303.11315v1) 无 Llama-2-7B-chat Table 2；Counter/QA 的 Base→Opin+Instr：ps 76.3→77.3、F1 38.9→36.9。偏向上下文和真实作答是不同分母，Ch76 证据交付/消费/结果分责已覆盖。 |
| Replacement #988 SMoE | OPUS-100 新增与分项反侧成立；同总参数、非等 FLOPs，待改实稿。 |
| Replacement #999 [FLARE v2](https://arxiv.org/pdf/2305.06983v2) | [v1](https://arxiv.org/pdf/2305.06983v1) 已有向前生成查询、Previous-window，区别于 v2 Table 4 新增历史窗扫参 16/32/48/全部的 43.2/43.6/40.0/39.0。旧机制不重认；Ch76 已分主动取证与独立回答验收，仅报告。 |
| Replacement #1033 [GCD v3](https://arxiv.org/pdf/2305.13971v3) | [v2](https://arxiv.org/pdf/2305.13971v2) 已有空串/长度归一。v3 Table 3 新增句法分析，Table 4 的 CPU cIE/ED/CP 69/1/4 与 A100 无约束 LLaMA-7B 54 ms/token 分设备；不相加承诺服务 SLO。Ch44 语法支持、截断与业务语义已有覆盖。 |
| Replacement #1074 [ITER-RETGEN v2](https://arxiv.org/pdf/2305.15294v2) | [v1](https://arxiv.org/pdf/2305.15294v1) 旧闭源对照不重认，新增 Table 8 的 13B StrategyQA 带检索直接答 63.3、一轮 62.8、二轮 67.2，均为 `Acc†` 而非人工 gold。Ch76 检索/作答成本和结论分验，保仅报告。 |
| Replacement #1140 [训练网络 v2](https://arxiv.org/pdf/2307.12169v2) | [v1](https://arxiv.org/pdf/2307.12169v1)→v2 式 (1)/(3) 模型通信项翻倍，7.68→7.2 Tbps，GPT3 32M→3.2M tokens，Fig.7 的两工况相对改善改变。模拟无端到端实测身份；Ch36 跨域成本用实测工作负载回归，仅报告。 |
| Replacement #1166 OmniQuant | 当前两张校准表均已在 v1；v2 Falcon-180B 新差额可直接换稿，Books 已有覆盖，见上。 |
| Replacement #1223 [Block Quantization v2](https://arxiv.org/pdf/2310.05079v2) | [v1](https://arxiv.org/pdf/2310.05079v1) 无 v2 Table 4 的 Vicuna/Alpaca 等家族同表；W6A6 BFP/FP32 LLaMA-7B 5.83/5.79、Vicuna-7B 7.08/7.06，且另有 LLM.int8 列。该表明确排除 GPTQ/SmoothQuant-c；Ch49 格式与设备执行分责，保仅报告。 |
| Replacement #1254 [LoftQ v3](https://arxiv.org/pdf/2310.08659v3) | 实对 [v2](https://arxiv.org/pdf/2310.08659v2) 与 v3 全文提取的差异；除日期/版头，Table 5 该 QLoRA 4-bit WikiText2 格 7.41→5.70，LoftQ 5.24 不变，GSM8K 35.1/35.0 不变。不猜改值原因，不移动 10-15 或修改 Ch49。 |
| New #131 [Ensemble-Instruct v1](https://arxiv.org/pdf/2310.13961v1) | §2.4 三 pair 的最低 ROUGE-L 须过门槛，取最高对中的第一项，失败则弃；Table 4 同 Pythia-1.4B，34.4/37.1/32.9 是 SuperNI ROUGE-L，不等相同训练人口。Ch27 来源、相容筛选及独立真假验收分责，已有覆盖。 |
| New #218 [O-LoRA v1](https://arxiv.org/pdf/2310.14152v1) | §3 基于 A 因子输入子空间的软正交项、旧因子冻结；Table 2 三运行，T5-large 常规 75.8/75.1、大任务组 69.6/77.9。Ch30 输入/输出因子、共享/独占支持和旧任务回归不等已覆盖，不把软罚当隔离证明。 |
| New #670 [BLA v1](https://arxiv.org/pdf/2310.15061v1) | Table 2 两份报告值为 BLIP2 64.15/52.10/52.19、人 92/90/85 的 accuracy，不是 Pt/Pf；主动/被动合一列。Pt/Pf 另报，条件属配对构念；Ch66 已覆盖。 |
| New #679 FedPepTAO | [v1](https://arxiv.org/pdf/2310.15080v1) Table 2 MRPC 230/1178 秒、QNLI 781/697 秒及斜杠未达门槛成立；暖启通信分开补写。Ch36「联邦协作」已有共同参数对象、局部状态和 Merge 边界。 |

## 来源实边界及具名排除

- [同期 CS 原件](https://web.archive.org/web/20231024144735id_/https://arxiv.org/list/cs/new)另取 HTTP 200，Memento 为 Tue 24 14:47:35Z；实际解码体 2,530,763 bytes，SHA-256 `79e5ddb775e706a391f6f0b6730251738593db7d353008b1ac0f9ff77c87b505`。首尾均 1–1324，三区日期均 Tue 24，DOM 实数 723/72/529；本次 13 New（含 SpecTr 证据发布）和 10 Replacement 的位置全对。SOURCES 开头若保留 701,380，须注明独立原件或传输压缩口径，不能标上述解码体。原存 DataCite 两页实际重算为 1,476 唯一、795 交集、681 非此榜，不能覆盖缺存分科修订；相关分科晚/早档不当本日清单。覆盖限 Daily 科类/主题，不把宽榜开成逐条全文队列。
- OpenAI 原 RSS 重数 1,481 有日期，窗内 0，前 10-19 07Z DALL·E 3 产品、后 10-25 07Z Frontier Model Forum。又实查 [Research 10-23 11:06:08Z](https://web.archive.org/web/20231023110608id_/https://openai.com/research) 与 [10-25 16:49:58Z](https://web.archive.org/web/20231025164958id_/https://openai.com/research) 两端策展页，20 篇可见研究链接集合相同（另有 Overview 导航），没有精确本窗原始目录。请在 §2 留两端快照并把 **RSS 已检查** 与 **同期 Research 覆盖受阻**分开。Anthropic 的 10-23 前置目录最晚可见 Oct 17；也不是当天无发布。其余机构按原实际目录/具名制品切片和重开条件记，不升级成整站覆盖。未查暂停来源、Catchup 或 Weekly。
- #239 iCT 和 #331 O3D 重对历史 raw note 的精确题名、`odate=1697213872796` 与文本指针：分别 [WNzy9bRDvG / 固定 PDF](https://openreview.net/pdf/fe6fad62242db75fbcb857932decf47a79fd1af4.pdf)、[a01qbkxbve / 固定 PDF](https://openreview.net/pdf/f54d2dddbd15b3e5b7e598b50100f7b7ea4e251d.pdf)。维持外部保留，当批固定附件或可认证等件才能核对应确版差额；不采用后版、推动日期或现场自动化。
- 高信号及代表排除：#978 OS+ 父子 shift/scale 及主要结果不因文本修正改变；#895 TESLA 父子 Table 4 CIFAR-100 内存对照未变；#1035 稀疏 FFN 的既有 Avg-K 关键结果不转成本窗新机制；#1310 [H2O v1](https://arxiv.org/pdf/2310.13012v1)→[v2](https://arxiv.org/pdf/2310.13012v2) 的摘要确实撤掉“代码及模型统属 Apache 2.0”的泛称，应在来源排除理由点明文案更正而非实物授权改变。正文既有工具许可说法仍在；没有确版模型或条款变化证据，不推出授权，也不把这次改句升级为技术候选。#68 情感探针用目标域样本，#510 的区域/场景配对仍受迁移反侧，#583 普通属性控制仅支持有限任务代理；不把这些改作通用部署机制。安全、密码及其他受限题名只作边界筛选，不读或采用受限细节。

外部保留不妨碍先完成以上普通改稿。改后定点复核上述对照和 §2；如果协调落实 #461 Books，再由非作者检查书稿真实位置与邻接后签。其余已核的原始归属和稿内证据可按未变范围复用。

## #461 实际书稿 POST

写入者：主对话。独立写后复核者：本对话，非该书稿写入者。实际读 [Ch22 位置索引一致性与后续两段](../../../../../books/part-02-model/22-long-context.md#位置索引一致性需要保持内容与可见性不变)：新增在 L263、L265，置于保留同一组 token 与 causal mask 的位置扰动对照之后、MSA 独立文档编号之前。书稿实际保留了「改变训练样本、保留抽中片段的原坐标」和「完整长文并未读入」的对举；归属 `MODEL-LONG-CONTEXT`，同一 source-family `SF-2023-ARXIV-2310-14633` 只在这一处。不引入 Ch13 的相位校准机制，也不把这个续训消费者写成 Ch27 的通用素材筛选。

**跨段监督例子通过，限 `chunk-α`。** [v1 §3.1/Fig. 1](https://arxiv.org/html/2310.14633v1#S3.SS1) 把连续不重叠的片段拼成训练序列、保留原位置，并明确说 `chunk` 的 CLM 目标出现断点（作者报告约 2%）；[§4.4](https://arxiv.org/html/2310.14633v1#S4.SS4) 使用因果语言建模交叉熵。因此书稿的 `t1,t2,t5,t6`、坐标 `1,2,5,6` 确是 `chunk` 例：在拼接序列上，片末之后的监督从原文的 `t3` 变为所保留的 `t5`，位置跳跃不恢复被删历史。另一 `prefix-α` 只在连续后缀计算损失，作者不把它计作这种目标断点；回执不将例子推广到该分支，不声称验证了实现中的 labels/mask 张量或复现实验。

实际 L265 的 [v1 Tables 3–4](https://arxiv.org/pdf/2310.14633v1#page=7) 比较、预算和回退仍在：Pythia/Bloom 以域适配后 OOTB 作基线；APE 7.819/7.989 为分别训练后在四倍长度的 PPL，完整对照训练长度为两倍，RoPE 无对应四倍完整长训值。书稿没有把 PPL 写成完整长文召回或服务容量，没有归因跨模型差别给位置编码。**Books POST：通过。**

## 修订后日级复核

- 实读 [README §§1–4](../../25/README.md#1-结论)：23 个家族仍是 12 个首版公告、1 个早发机制新增对照、10 个重要修订，归属日未动。#461 已修正 Fig. 1/2、域适配后基线、额外域适配对照及两倍训练/四倍评价；#988 已拆同 963M 参数与 606M/656M FLOPs/token；#1166 已退回 v1 的旧校准表并采用 v2 新 Falcon-180B Table A9，注明单卡 RTN/OmniQuant 及浮点设备不配平。
- #923 已分 BLIP Table 3 和 IxG/IG/GC 像素粒度 Table 2；#679 已补候选层确定前的全层 prompt 暖启通信。[SOURCES #1310](SOURCES.md#具名修订结果)已区分删除摘要中的泛称与没有证实实物授权变化，维持不入选。§2 已区分 OpenAI RSS 与受阻的同期 Research 目录，两端快照可追溯；SOURCES 已按实际解码体纠正原榜字节数和摘要。
- 复用上文其余逐项证据、Books 决定、实际来源截止和具名排除。iCT/O3D 仍仅凭可绑定的早附件重开，机构与分科仍按 §2–5 的确切历史材料重开，不能推成零命中或全覆盖。结构校验通过，42 项窗口测试通过；未见新的普通待办。

复核者：本对话，非该日报与本次 Ch22 段落作者。**日级结论：通过。** 此结论取代上方初审未通过状态；由主对话同步 README §§5–6。
