# 2023-10-17 Daily：2023-10-16 北京时间来源账

## arXiv 原榜与初批

实取 [2023-10-16 官方 cs/new 原页回放](https://web.archive.org/web/20231016145501id_/https://arxiv.org/list/cs/new)。页头为 Mon, 16 Oct 2023，捕获为 `14:55:01Z`（22:55:01 BJT），SHA-256 `d6f4a1b87dad8798672465ac7ca954629e764d4e0a4f80e84e774233a1f53634`。实际结构分三段：New #1–303、Cross #304–341、Replacement #342–566。公告日与历史发号制度作批次依据，存档时钟不替代首公开或修订差额。只用这份宽表定位合同内主题，566 不是逐条深读工作量或候选数量。

首批准入提案（作者已读原件，待非作者校准）：

| 原榜 | 确版、机制、反侧、拟处置 |
| --- | --- |
| #288 [QUIK v1](https://arxiv.org/html/2310.09259v1) | 同 DOI DataCite 登记 `01:25:25Z`；检查了具名后发 ACL 论坛，仅作去重旁证，不作 10 月原件。§2.1–2.3 与 §3 Table 1、Fig. 5–6：校准确定例外列，低位基底和高精度列分别算，再合出线性输出；不等于所有模块都 W4A4。LLaMA-2-70B WikiText2 的 FP16、4-bit Down-Proj、256 Outliers 配置列分别为 `3.20/6.91/3.74`，是配置切片，不由行标签剥离全部独立变量。图 6 用 RTX 3090、单批 2048 token 的 prefill；OPT-66B FP16 用 8 卡/439 token/s，QUIK-4b 用 2 卡/1253 token/s，不是同卡同配置或 decode/SLO 实测。换成小 GEMM 时，量化及解码开销不可略。拟 `3+2+2=7`，`INFER-TENSORRT-LLM` 已分数值例外、量化接口与实际链路，不重复写；不带 11 月 [v2](https://arxiv.org/html/2310.09259v2) 新计量。 |
| #57 [Search-Adaptor v1](https://arxiv.org/html/2310.08750v1) | 同 DOI DataCite 登记 `01:08:12Z`。§4.1–4.4、§6.2 Table 5：冻结 API/开源编码器，用同一残差 adapter 变换 query 与 corpus；训练用的 query predictor 不进入线上。ST5-Base/ArguAna 的 nDCG@10 原始、共享、分别训练为 `0.3646/0.5501/0.3659`；`NFCorpus` 的两 adapter 独立版 `0.3047` 低于原始 `0.3100`。这不是双塔普遍无效的结论，也不是检索端到端速度测量；重新生成文档侧向量、切换索引版本、训练配对和回归都付费。拟 `2+2+2=6`，与 `AGENT-RAG` 对齐检索表示和索引身份；单相似度榜不证明跨 encoder 或跨目录迁移。 |
| #98 [CLIP to DINO v1](https://arxiv.org/html/2310.08825v1) | DOI 登记 `01:09:59Z`，§3–4、Table 1 与 Fig. 3。将视觉编码器的读层和连接器作为独立控制：CLIP 23 层基线 vs 多层融合的 Avg REC `47.3→70.0`，Flickr30k `80.7→79.3`。DINOv2 的所有层简单均值差于只读 19–24 层；双编码合成的 Avg REC `72.8` 不超过 DINOv2 多层版 `73.1`。因此按目标与读层剪裁，不用双编码默认升级，也不承诺成本持平。拟 `2+2+2=6`，定位 `MULTIMODAL-REPRESENTATION`；比较现稿分层读出内容后再定 Books。 |
| #252 [Explore-Instruct v1](https://arxiv.org/html/2310.09168v1) | DOI 登记 `01:23:16Z`，§3、§6.3–6.5 Fig. 6/Table 4：探索主题树的深度和最终样本数分开比较；固定 10k 下，brainstorming 的最佳工作点不在最深，不能把更深遍历当更好的覆盖。固定深度和样本数的重写去除去重过滤 `75.56→69.77` 为自动偏好率，不等事实正确；生成、探索、训练、人评与域外回归都付费。拟 `2+2+2=6`，再与 `TRAIN-DATA` 的采样和实际人口相比；本文不推出通用预算。 |

## 早稿与可执行停点

- #15 LoftQ `2310.08659v1`、#150 DSnoT `2310.08915v1`、#263 PaLI-3 `2310.09199v1` 的 [DataCite](https://api.datacite.org/dois) 同 DOI 登记依次为 `01:06:01Z`、`01:12:08Z`、`01:24:00Z`；但经 [ICLR 近同时导出的原 API 记录](../daily-20231015/ICLR_2024.md#三个不同的索引)独立据实际 JSON 逐题核到 `LzPWWPAdY4`、`1ndDmZdT4g`、`JpyWPfzu0b` 的 `odate=1697213872796`（北京 10-14）。OpenReview 当前具名 API 403；三项均不能当本窗首发，不移动旧候选。本窗只重开有匿名确版/首方差异回执而确有新贡献的版本，不用 2024 会刊代早稿。已读本版 LoftQ Table 1、DSnoT Tables 2–5、PaLI-3 Table 1，下一步按 10-15 的原件路线确定是否有可比较差额；未定前不计候选或 Books。
- #107 [Case-Based Persistent Memory v1](https://arxiv.org/html/2310.08842v1#S3)是方案立场和示例，未提供与 MemGPT 所核的实际状态/管理依据相比的对照，不当作已验证的持久记忆执行方案。其余明确域外从题摘停止。受限用途不打开或转述操作细节。
- New #155/#168/#204/#225/#247 与 Cross 余高信号尚未闭合；Replacement #375/#390/#402/#448/#449/#474/#480/#488/#495/#511/#528/#530/#546/#551/#555/#565 要用当窗版本与父版具名比较，不能按今日题名判定修订。首批非作者校准见 [回执](CALIBRATION.md)，后批和 §6 未完成。

## 后批确版与日期分流

同一原榜的作者证据包，不是独立复核。以下正面控制组、反例和公开归属分别保存；Raw 导出只对具名同题核 `.content.title.value`、`readers` 与 `odate`。未检出同题不证明没有改名早稿；发现同题也不等同当批附件中已有原表。

| 原榜 | 必要证据、反侧与候选处置 |
| --- | --- |
| #17 [Counting v1](https://arxiv.org/html/2310.08661v1#S3) | Algorithm 1 是按颜色选位置后求和的构造，实验不是通用表达下界。Table 1 的 20×20 网格计数，标准单层 30.76%，去两处 LayerNorm 100%，保留 attention 或 FF 单处为 33.79% 或 34.11%。只能说明该训练和读出中有用幅值易受归一化影响；容量、符号任务和深层生产模型不承诺。拟 `2+2+2=6`；Ch17 的「Norm 的代数约束与转换边界」「不计算归一化，也要控制信号」已有选择，不把局部结果升级服务建议。 |
| #43 [Joint Speech/Text v1](https://arxiv.org/html/2310.08715v1) | §§3、5.5 / Tables 2/4：对 HuBERT 离散单位去相邻重复后 `33.33 token/s`，SentencePiece 10k 的 `17.67`、32k 的 `14.33` 是输入表示密度，不是 GPU 速度。uLM+CST 行 SLUE-SA 文本微调→语音测试 `0.51`，同模型语音→语音 `0.48`，但相同 10k 的只用语音模型在后者仍为 `0.56`。不等模态互换、词边界对齐自由或相同预算。拟 `2+2+2=6`；Ch23 的声学内容与多源条件接口已有对齐/压缩、信息保留和下游验收的分责，先仅报告。 |
| #46 [World Model Novelty v1](https://arxiv.org/html/2310.08731v1) | §§方法/结果、Table 1 的 Minigrid 将 latent 先验—后验偏移与观察重构误差分作检测器，不把分数当真实新奇真值。DoorKeyStuck 的 KL `.78` 加距离 `.89`，基线 1；BrokenDoor `.939→.917`、基线 `.92`，增加检测信号不单调。仅受控模拟中监测信号对照，不推控制稳定性或上线门槛。拟 `2+1+2=5`，仅报告；Ch25 的状态预测与干预应分验。 |
| #83 [Distillation Comparison v1](https://arxiv.org/html/2310.08797v1) | §4–5 / Tables 1–2 比较 encoder-only BERT/XLM-RoBERTa 学生、关系/隐藏层监督与 teacher readout。多语 6L-DistilBERT 为 234M/CPU 34.02ms，窄 6L 为 106M/12.52ms，单语同名模型的词表和 embedding 容量另计；这两个架构不是同任务精度的因果对照。较小学生取中间 teacher 层不总优于末层，须按方法和架构重验；不推广 decoder-only。拟 `2+2+2=6`，§5 实证表送独立。 |
| #127 [Retrieval-Generation Alignment v1](https://arxiv.org/html/2310.08877v1#S5.SS4) | §5.3 Fig.3 中 oracle 实体对部分现有 T5 生成器仍弱于弱检索器，说明检索质量不完备地解释回答行为。Table 3 的 Ours-prompt 去 MML 时，Entity F1 `50.69→50.41`，Recall@7 `92.74→91.39`；两指标不可互代。Table 4 的 confidence-only 与 rank-only 随 prefix/prompt 载体反转，不能把标量分数认证为事实。拟 `2+2+2=6`；Ch76 现有按指定 reader 检查净收益与阶段归因。 |
| #325 [Adam-family v1](https://arxiv.org/html/2310.08858v1#S5) | Cross。框架 Assumptions 3.1/3.3、Theorem 3.8；专门化 Algorithm 1 把 `m+σx` 同时乘自适应预条件器，非通常把 AdamW 衰减单独乘一个不随坐标自适应的因子。Theorem 5.2 在 Assumption 5.1、有限和独立采样、正且和发散而 `θ_k log(k)→0` 的一阶动量步及受限固定原参数步下，证明几乎必然聚点为正则化目标的 conservative-field 驻点且目标值序列收敛。不发放参数整序列、全局最优或常数动量 AdamW/GPT 保证。拟 `2+2+2=6`；先核 Ch4 实际更新/收敛段与 Ch28 的训练诊断，避免重复理论。 |

以下六项的官方 ICLR 原 API 近同期导出均有 `odate=1697213872796`（北京 10-14），与本窗 New 同题早公开。以下只留**确版差额定位**；在没有当批确版可比较时不收为 10-16 家族首发，不以题名判定已有相同表，也不移动已知日期：

| 原榜和早 note | 本版已复看、最窄差额恢复点 |
| --- | --- |
| #53 [Circuit Reuse v1](https://arxiv.org/html/2310.08744v1#S5) / [`fpoAYV6Wsk`](https://openreview.net/forum?id=fpoAYV6Wsk) | §5/Fig. 5 在 GPT2-Medium 的彩色物体任务比较同样输入上干预的 `49.7/93.7` 与两单干预 `78.1/81.5`；右侧 logit/attention 分析只用最初答对的 496 项。若早匿名含同干预和同人口就去重，不外推普遍电路通用。 |
| #60 [CompA v1](https://arxiv.org/html/2310.08753v1#S4) / [`86NGO8qeWs`](https://openreview.net/forum?id=86NGO8qeWs) | Table 2 CompA-order 的自身 CLAP/CompA-CLAP group `11.50/33.85`，但 attribute `14.75/15.13`、人类 order `87.40`。去困难负例或模块对比均损 order group，但样本和训练计费不能省，普通检索没有同规模跳升。核早稿 Table 2 的版本和受测分组。 |
| #136 [EHI v1](https://arxiv.org/html/2310.08891v1#S4.SS3) / [`ESq3U7z6FD`](https://openreview.net/forum?id=ESq3U7z6FD) | §§3–4、App. E Table 11：SciFact 在五次 EHI 的 `R@100` 下 10% 访问 `80.68±1.51`、100% `93.51±.62`，对照的是访问量不是墙钟。模型与索引联合换，不把差别归 beam 某设置；只在当批确版没有特定分支/对照时重新判断。 |
| #178 [ChatKBQA v1](https://arxiv.org/html/2310.08975v1#S5.SS4) / [`tqhAA26vXE`](https://openreview.net/forum?id=tqhAA26vXE) | §5.4 Table 2 在 WebQSP 的 Llama-2-7B 逻辑形式生成，对 no / top1 / top10 前置检索 `EM 63.5/58.5/53.1`，联合改最长输入 `512/612/2012`。不推出后检索普遍更好，核前版是否已有按相同指标的顺序消融。 |
| #240 [Consensus Game v1](https://arxiv.org/html/2310.09139v1#S3) / [`n9xeGcI4Yg`](https://openreview.net/forum?id=n9xeGcI4Yg) | §3 和 GSM8K Table 3 先固定 20 条轨迹，再用同模型的生成/判别视图重排，收益相对于多数票为持平或略好。候选缺正确项时不能创造，额外打分次数与成本非等同。只比较前版是否已有明确的同池相对多数票。 |
| #243 [Goodhart RL v1](https://arxiv.org/html/2310.09144v1) / [`5o9G4XF1LI`](https://openreview.net/forum?id=5o9G4XF1LI) | 有限 MDP 的 proxy reward、相应早停与真实 reward 分开；报告明确有 320 条缺失来自数值不稳定，不把可运行子集当通用可靠性证据。早版若已有同定义、实验和缺失数据，不能转成 10-16 增量。 |

#107 排除理由已经独立确认。#320 非模型运行或可信反馈的一般信号变点检测，余需有实际机制证据才转为候选；不打开不适用的受限目的项。

## 机构制品确版与限窗边界

- 本窗 UTC `[2023-10-15T16:00:00Z, 2023-10-16T16:00:00Z)`；正式时钟只用于归属、当窗不要求取代版本证据。[OpenAI RSS](https://openai.com/news/rss.xml) XML `channel/item` 实查 1,481，按 `pubDate` 过滤本窗 0；OpenAI Research exact CDX 同窗无成功回放，不能排除未进 RSS 的旧研究记录。Anthropic Research、Google Research Pubs、DeepMind Publications、DeepSeek、Kimi、Moonshot 公司、Z.ai、Seed、ERNIE 和 MiniMax 中英入口的 CDX exact 200 切片均未给当窗目录；Google Research [10 月表](https://research.google/blog/2023/10/)实际有 10-16 交通疏散工程应用，解决交通信号和人口疏散任务，不是本项目模型或系统增量。Meta [10-16 17:59 UTC FAIR](https://web.archive.org/web/20231016175912id_/https://ai.meta.com/research/)可回放但已在窗后且是策展页；旧 Facebook Research 有 UTC 10-16 03:29:28 的索引，回放尚待核内容，不把索引 200 等同已读目录。
- Qwen 的 GitHub `Qwen/master` 限窗为空，不能覆盖托管制品；Qwen-VL 的 `master` 两个确版补丁 [cd98915](https://github.com/QwenLM/Qwen-VL/commit/cd98915f06d99dd9983e639be3c7a6ae12f4043b.patch)、[efa37ba](https://github.com/QwenLM/Qwen-VL/commit/efa37ba284d56192b246d9b4ed5d3668c1abd163.patch)只改联系链接和图片，不进候选。HF Qwen-VL-Chat 的制品提交按归窗筛无；HF [Qwen-7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)唯一当窗事件是北京时间 16:03:10 的 [`8857f77`](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/8857f7754f11d6b5b9d8f3b4fbff416fc102ed30)，base 7B 同日其 [`cfe0ba3`](https://huggingface.co/Qwen/Qwen-7B/commits/main/modeling_qwen.py)只作家族线索。对 Chat parent `33ae36b` 与 `8857f77` 的 `modeling_qwen.py` 实取并 diff，唯一变化是在 `use_logn_attn && !training` 的序位 scale 切片做 `.type_as(query)`，然后仍乘原 query；KV 量化/非量化仅影响取序位长度，scale 的缓存身份与位置不变。后续 fused 路径要求半精度 Q/K/V，修正的是乘法入口的类型，不能由静态补丁推出旧设备必然出错、对所有模型等数值或可量化提速。拟窄 `2+2+1=5`，`INFER-TENSORRT-LLM` Ch49 既有 kernel 数值边界，不写特定历史 flag。与北京 10-14 的停止位置与 SDPA 批量改动是父子不同事件。
- ERNIE `release/v1.5` 限窗无对应提交，百度署名 ERNIE 4.0 正式宣布在 10-17；不能据此下结论早期全线为空。相关明确工程线索额外检查 PaddleNLP `develop` 两条：[`edcd54d`](https://github.com/PaddlePaddle/PaddleNLP/commit/edcd54d86117d2cfd658c64f29d9d6fc13c64119.patch)只删 LoRA 警告，不改 fallback 值；[`dd9bec0`](https://github.com/PaddlePaddle/PaddleNLP/commit/dd9bec075cf030dff88dafe23e6f9d541b3e43cf.patch)确在训练入口增加 FP32 schema，分 `int64`/`float32` 两组首次广播计数和键名、按 group 切分广播、接收端按首次键名 zip；不能从中推出跨 batch 变字段安全。GitHub 显示当日提交，仍待公开合并/发布时间锚与 PR 的测试限制，不能拿作者 commit 时间确定公共事件；到并入证明后再单独判断。
- Z.ai 限窗核 ChatGLM2、CogVLM `main` 的 `commitsRefRoute` 为空；月域不是全团队档。Kimi-K2 的当前仓早于自身存在的时间段没有事件是预期，不当作对早期 Kimi 的覆盖；10-10 已发生产品首秀，需核早期官网历史近邻和 10-16 具名技术原件。DeepSeek Coder/LLM 两注册旧仓均在本窗之后，缺本窗官网研究目录。Seed 2023 现可读 11 条英文论文目录在 09-08/10-19 处夹窗，本窗无回填条，不由后来现存目录推缺失；MiniMax 最新入口/后来组织不替 abab 当时清单。下一步核这些具名旧源的历史邻捕获与可读性，报告不记虚假「已检查」。
- 已从旧 host 复得[北京时间 10-16 当窗 Meta Research 回放](https://web.archive.org/web/20231016032928id_/http://research.facebook.com/)并解压正文，Featured Publications 是 LLaMA、Presto、BoTorch 等策展旧条，不是以目标日为界的发布档。Anthropic 和 OpenAI 的 Availability 最近返回 10-20 与 10-19，均窗后；Seed 试取目标入口无最近档。只重开能覆盖目标日的实际正文，不反复用空索引替目录。
- 续核实取 [DeepSeek-Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-15&until=2023-10-17)、[Moonshot 旧站仓](https://github.com/MoonshotAI/MoonshotAI.github.io/commits/main/?since=2023-10-15&until=2023-10-17)两份 GitHub `commitsRefRoute`，组均空；实际旧官网仍无同窗目录。Z.ai Research 与 MiniMax 中英现代入口只提供本次可恢复切片。Seed 同口径 `article_type=2` 返回 2023 `total=0`，不当旧站零内容。百度现代博客入口亦不代历史技术目录，10-17 官宣不倒填 10-16。
- [10-16 08Z 的公开事件原件](https://data.gharchive.org/2023-10-16-8.json.gz)实读 PaddleNLP PR #7240：`32583172906` 08:06:54Z 提案，`32584606658` 08:57:10Z 合并，`32584606901` 08:57:11Z `refs/heads/develop` 公开推送，后两者精确同 SHA `dd9bec075cf030dff88dafe23e6f9d541b3e43cf`。对照[固定补丁](https://github.com/PaddlePaddle/PaddleNLP/commit/dd9bec075cf030dff88dafe23e6f9d541b3e43cf.patch)的 `DistDataLoader.__next__`，每批按两 dtype 分组，组计数和 key 在首次获取后固定缓存，输送数据按 MP（第 0 PP stage）及 PP 数据分组。接收根据缓存 key zip；静态源码不支持跨批混入新字段或动态 dtype，也无目标模型配对吞吐。拟 `2+2+1=5`，因兼容性合同局部深审；只作分布式数据 schema 工程证据，不把 PaddleNLP 当 ERNIE 模型效果，Ch36/38 的分组与微批生命周期继续有效。PR 自述只说明 FP32 支持，未附独立性能或兼容矩阵。
- Qwen 同一 08Z 的公开 `32583355606` 是 [#476](https://github.com/QwenLM/Qwen/pull/476) 数据，fixed head `67b3f949b6ff9e9929db47067c78fab6326f5070`，实际公开提案 10-16 08:13:28Z，在北京 10-16；[后续合入对照](../../20/README.md#4-证据与知识整合)是另一事件。这里的初稿是 Python loader 的 `device_map` 与 `low_cpu_mem_usage` 默认，不独立批准 CPU 峰值、并行一致性或训练吞吐，不重复收同组机制。09Z public push `32584689711` 确认 `235aa8f` 于 09:00Z 进入 `main`，是 README 新增 batch 示例、KV cache 量化和配置说明等，不是 10-14 代码首次公开；不使用原文无匹配负载“40%”或在版本间递进的速度表替真实对照。该确版让主支不再误作只查 `master`。

## Replacement：本批父子版差

原榜 #342–566 用 10-16 的 Replacement 身份与官方提交史配对，而非按最新版本。下表各对从 arXiv 精确 `/src/<id>vN` 实取源包，先比较活跃 tex、表格、图路径，再按具体段落判断；归属只对已定位的 Mon 16 置换事件，不把提交钟当公开钟。#474 另外核同家族 ICLR 早增量，不重复记。

| 榜位、确版 | 实质差额或排除理由 |
| --- | --- |
| #375 [2210.02671v4](https://arxiv.org/src/2210.02671v4) → [v5](https://arxiv.org/src/2210.02671v5) | `TransformersAreFOM.tex` 模型定义脚注新增证明边界：单步输出多于二类及因果注意力可依同论证理解；把生成 token 追加到下一步输入的递归不在此证明。形式在固定模型精度假设和输入长度下，不从逻辑表达推出普通 GPU 精度、长推理或训练可学性。建议作为重要范围澄清仅报告，Ch4 的表达与求解分开。 |
| #390 [2212.09849v4](https://arxiv.org/src/2212.09849v4) → [v5](https://arxiv.org/src/2212.09849v5) | 唯一活跃 tex 改 `9-appendix.tex`：对多输出的 Fisher 加权二次型写 `tr[(W-W_i)^T Λ_i (W-W_i)]` 才是标量。原矩阵正规方程及实验未改，因此只呈现符号修正，不重收方法或承诺新融合稳定性。 |
| #448 [2305.16130v1](https://arxiv.org/src/2305.16130v1) → [v2](https://arxiv.org/html/2305.16130v2) | App. 的新关系类型比较是主结论约束，不只改标题。GPT2-Medium 一次示例、5 seeds，Table 3 一对多/多对多与多对一不表现同一中层 argument logit spike；name-to-nationality 仍有 `73.2±2.0`。缺读出 spike 不证明不计算关系，也不证明所有非单射必失败。Ch5 已区分可读证据、局部干预和机制必要性；建议深入只审增量。 |
| #449 [2305.17216v2](https://arxiv.org/src/2305.17216v2) → [v3 §5](https://arxiv.org/html/2305.17216v3) | `4_analysis.tex` 新增仅生成训练去 retrieval loss。VIST 的 5 captions/4 images 切片，去掉为 CLIP `.636`、LPIPS `.694`，原 `.641/.693`；没有等价检索能力，也没有等预算胜负。建议重要修订，Ch24 的生成消费者与检索能力分验不需重写。 |
| #474 [GPT4RoI v2](https://arxiv.org/abs/2307.03601v2) | [前窗 ICLR](../../15/README.md#5-缺口与下一步)题摘已公开 `81.6`/`75.6` 的机制/比较信号，原会场 Table 6 缺确版。目前只证明 arXiv 本版把数字绑定到 VCR 的 13B 测试联合项，是否新增了在前窗未出现的有意义结果需要前窗原表；不移动已冻结日期，不写 Books。 |
| #480 [2307.13421v4](https://arxiv.org/src/2307.13421v4) → [v5](https://arxiv.org/src/2307.13421v5) | `main.tex` 未出现新实验段，新增 ECAI 海报/幻灯及媒体、另有引用细修。旧文重新呈现不算论文机制变化；海报/文件如能定位新的结论再具名复核，不重收。 |
| #488 [2308.02490v1](https://arxiv.org/html/2308.02490v1) → [v2 Tables 2–4](https://arxiv.org/html/2308.02490v2) | `3_results.tex` 修正 OpenFlamingo/Otter 的 LLM 身份为 MPT-7B，LLaMA-Adapter v2-7B 总体 `13.6→31.4`、recognition `16.8→38.5`，拆合任务列与上位主张实改。稿内 LLaVA/LLaMA 行名仍有冲突，以表中身份和具体切片为限，不断言是同 checkpoint 重跑或训练来源唯一归因。建议重要评估修订，Ch66 需要制品与评价链一致，已有覆盖。 |
| #495 [2308.12966v2](https://arxiv.org/src/2308.12966v2) → [v3](https://arxiv.org/html/2308.12966v3) | `template.tex` 新增 §4.4 随机多模态 exemplar 的四项曲线和零样本对照、§4.5 额外的 SEED-Bench/MME，及训练协议附录。比较对象同时切换 checkpoint/数据/参数，不由跨家族曲线得益推出同样预算、更强视觉表示或任意图像 few-shot 均涨。建议深入仅用新增少样本/分任务条件，不重收 8 月模型或同窗 README 链接更改。 |
| #511 [2309.10687v1](https://arxiv.org/src/2309.10687v1) → [v2](https://arxiv.org/src/2309.10687v2) | 旧 `sections/results.tex` 已有 GPT‑3.5 Turbo few-shot-CoT/GSM8K 的 `75.1→83.5`、DROP/SQuAD 零样本反退与答案抽取限制。`tables/cot_turbo.tex` 两版字节一致，`summarized_results.tex` 主要是模板／格式，`acc_with_perturb.tex` 新模板分支沿用 GSMIC-4k 同数据。旧稿亦已有 condensed LTM（如 GSM8K 63.2 与 SVAMP 82.2）。不能将重述、条件渲染或与引言的 82.6 不一致当新增实验；已知主要主张变化排除，交非作者核。 |
| #528 [2310.03328v1](https://arxiv.org/src/2310.03328v1) → [v2](https://arxiv.org/src/2310.03328v2)；#565 [2310.08475v1](https://arxiv.org/src/2310.08475v1) → [v2](https://arxiv.org/src/2310.08475v2) | v1/v2 文件内容逐个比：前者仅 `iclr2024_conference.sty` 改，且 [10-07 原审](../../07/README.md#4-证据与知识整合)已报告机制与合规性边界；后者源包同名文件哈希无差，不能因压缩产物不同重收。 |
| #530 [2310.03986v1](https://arxiv.org/src/2310.03986v1) → [v2](https://arxiv.org/src/2310.03986v2) | 活跃 18 个 tex 一致；七张 PNG 均由旧宽 500 改为较高分辨率（新宽 1052–2788）。把各新图 Lanczos 缩到对应旧尺寸，在解码 RGBA 上逐一比较，所有通道最大差 0；支持原示意及定性图内容未变，不推断高分辨率之外的实验。 |
| #546 [2310.06927v1](https://arxiv.org/src/2310.06927v1) → [v2](https://arxiv.org/src/2310.06927v2)；#551 [2310.07582v1](https://arxiv.org/src/2310.07582v1) → [v2](https://arxiv.org/src/2310.07582v2) | 前者 `main.tex` 将 finetuning 换为 fine-tuning，不是新蒸馏、稀疏或线上跑分；后者主要调整作者脚注、移除 probe 举例脚注，原线性读出定义与因果干预仍在，不重收棋盘世界状态解释。两项分别检查其校对微差，未以字节相同作依据。 |
| #555 [2310.07849v1](https://arxiv.org/src/2310.07849v1) → [v2 App. B.6/Table B.5](https://arxiv.org/html/2310.07849v2#A2.SS6) | 新增 GPT‑3.5 的直接分类 vs 用其零样本造数训练 BERT vs BERT 真数据。Tweet Emotion 宏 F1 `54.3/58.5/77.7`，IMDB `82.8/81.2/87.6`，排序不恒定，且不等总花费。只采新增路径分账和特定反例；Ch27 有可信真实数据基线与下游回归，不再加泛化默认。 |

补核 #402：v2 源包除 `example_paper.pdf` 外也有活跃 `non_icml_template.tex`，v3 的活跃稿是 `main.tex`，不能按单 PDF 判断。两版都冻结 encoder 再拟合 target classification head 读 loss，已有同数据/同任务聚类、插值/外推、BitFit 与 1K 小样本。MNLI 区域内／外的 PB 100% 和 In' 对 In 的 88% v2 已有。v3 正文将平均 4.03% 改为 4.04%，但两个同名附录表 `tab:efficient`／`tab:efficient_fs` 的数据和 Gain 行仍为 4.03／10.66，新柱状图只替换排版。不能由正文的百分比尾数推出重跑或新适用边界，亦不采用引言对整个区域的泛称。上列重要修订与代表版本排除须独立复核，未宣称 Replacement 批次完成。

## 具名 New 与 Cross 的追加判断

候选级作者核验，窗口仍为北京 10-16，榜单 New/Cross 不等全球首发。相同题名以 OpenReview 原检索的 note 权限和 `odate/pdate` 区分，CoRR 年度回填不是更早公开；只查有贡献或日期冲突的具名项。

| 榜位 | 必要增量、适用边界和 Books 比较 |
| --- | --- |
| #155 [MaxIG v1](https://arxiv.org/html/2310.08923v1) | Table 2 有真实反例：同 GPT-2 1.5B 一样 1-shot、使用 post-calibration，SST-2 的 Random→MaxIG 76.7→74.5，缩到 SST-2 一个点不能宣告稳定；另一列 68.3→73.5。可是[同题 OpenReview 05vb8rwGct](https://api2.openreview.net/notes/search?term=Towards%20Informative%20Few-Shot%20Prompt%20with%20Maximum%20Information%20Gain&content=title&limit=10) `pdate=2023-10-07T20:07:43Z`，`odate=2023-12-01T19:42:22Z`，当年旧权限未知，固定 PDF 与 note 直取 403。早正文可见时间和对应 Table 2 未核，不用 12 月 Findings 版回填。具名保留，取到同期冻结的附件或可核差额再判断，无书稿改动。 |
| #168 [EasyGen v1](https://arxiv.org/html/2310.08949v1) | 同题 [ICLR note `vnKf1jG5eK`](https://api2.openreview.net/notes/search?term=Making%20Multimodal%20Generation%20Easier%20When%20Diffusion%20Models%20Meet%20LLMs&content=title&limit=10) `odate=2023-10-13T16:17:52Z`、公开 `everyone`；摘要已有 BiDiffuser 与 LLM 双向联合。Table 7 同冻结 T5＋BiDiffuser，Pre→Mid 的 COCO CIDEr 90.7→145.7，GQA accuracy 33.2→31.5；不能从文本生成采样质量外推问答。匿名固定附件及直取 note 均 403。仅在取到早版 Table 6–7 或冻结正文证明确有新增时重开，不作本窗首发。 |
| #204 [MM-BigBench v1](https://arxiv.org/html/2310.09036v1) | §§3/5、Eq. 2–6、Tables 2–6：max-over-instructions 是给每个模型/任务用本测试集选到的最优设置，不是用同一生产提示做排名；候选指令均值与方差是另一个度量。以 §5/Appendix F 的通用对照，#7 在 MOSI-2/MOSI-7 的相对量 `26.55/-27.73`，不是绝对 Accuracy，也不表示由细粒度切换单独导致。模态是否实际喂入（视频取帧等）、标签粒度、模板变换及抽取都可能失配。拟 `2+2+2=6`，Ch66「Harness 配置需要 Item-level Fragility Gate」与相邻的共同/适配后协议已收这类分责，只留作为具体量尺反例。 |
| #225 [GLoRE v1](https://arxiv.org/html/2310.09107v1) | §§4.4/5.4，Tables 6–7，先分单答、同题多采样投票、打乱句序后的多采样；英文 LogiQA 2.0 单答 52.37、投票 54.58，中文配对却 53.18→52.01。Table 7 独立方法对照的 w/ shuffle 与 w/o shuffle 是另一组数字，不能同前表单拆；10 次投票多算，换顺序可能改变某些有序题的语义，播报取自受限评价而不是通用能力。拟 `2+1+2=5`，已有 `PLATFORM-EVALUATION-SYSTEM` 下保持语义的成对复核；不由于多次投票规定策略。 |
| #247 [Learning To Teach v1](https://arxiv.org/html/2310.09158v1#S4) | §§2.2/4.2、Table 2 与 Fig. 6，预定义关系冲突率 LI 与真实参照 Micro-F1 两账。Turbo/Causal-TimeBank、全装规则→按预测触发检索时 `F1 20.0→22.0`、`LI 36.8→11.3`；GPT‑4/MAVEN-ERE 则 `37.3→33.5`、`8.3→28.8`。后处理能令受定义冲突归零但改坏事实质量，不等看懂环境因果。把训练数据合成另计，不混作同分母；拟 `2+2+2=6`，Ch66 已分代理、约束和真答案，Ch76 的检索不能自签语义。 |
| #315 [Online Speaker Diarization v1](https://arxiv.org/html/2310.08696v1) | Cross，保按说话者历史状态做跟踪、块长和交付间距两轴。§III 与 Table I 的 DIHARD III Eval ResNet，0.8s shift、块长 2s→16s 时 DER/JER 15.31/34.65→13.31/33.83；其他前端不保证同趋势，时间不是 GPU 耗时或首次提交延迟，数据库历史增长/错误绑定要单核。Ch23 现有 past-only 和语音表示与专用读出的独立验收，有限传统 diarization 增量主要在局部参数；拟 `2+1+2=5` 仅报告，不能批准 speech LLM。 |
| #341 | 榜题摘为特定领域分布映射，不改大模型或本项目系统接口，不拆解领域原理、工具或实验；范围排除。 |

## 主题漏筛补检

复用本窗原榜完整正文，按 tokenizer、具身观察、RAG 效用、运行时深度与可信评价题材定点筛有贡献信号的条目，不把总位置变成逐条全文队列。#19 [Visual Navigation](https://arxiv.org/html/2310.08669v1)、#61 [Tokenizer Choice](https://arxiv.org/html/2310.08754v1)、#207 [KCTS](https://arxiv.org/html/2310.09044v1) 均在同期 New。KCTS 的同题公开 [OpenReview 7H45HfXsJb](https://openreview.net/forum?id=7H45HfXsJb) 为 `odate=1701459750247`（北京 12-02），Tokenizer Choice 的现同题 NAACL/CoRR 无早公开 `odate`；Visual Navigation 未匹配同题早公开条目。三项已把原版机制、对照、代价和 Books 决定落实际稿，不以题录阴性推全渠道无早稿。

从既有 [ICLR 原 API 历史导出](https://github.com/ranpox/iclr2024-openreview-submissions/releases/download/v0.1/raw_paperlist.json)同窗外只核去重：#53 Circuit Reuse `fpoAYV6Wsk`、#136 EHI `ESq3U7z6FD`、#236 Split-and-Denoise `vxmvbzw76R`、#249 JEI-DNN `jX2DT7qDam`、#303 Vision-by-Language `EDPxCjXzSb` 均 `odate=1697213872796`（北京 10-14）。本窗不重收这些早摘要已经明确的主分支；若发现本窗确版相对固定早稿的独立对照，才核该差额。Split-and-Denoise 本日只核家族公开时间，不使用任何攻击评价去扩写。联网复调同期 OpenAI 载荷与真实 API 的 CDX 两入口均返回 Internet Archive Temporarily Offline 的 HTML，并非 JSON 零结果；只保留已有 RSS 与存档范围，继续实际可独立复核部分。

### 同期日源补查

- 当窗 UTC 10-15 16:00～10-16 16:00 重查 `openai.com/research/_payload.js`、`openai.com/blog`、`www.anthropic.com/research`、`research.google/pubs/`、`deepmind.google/research/publications/`、`research.facebook.com/publications/` 六个 exact CDX 均 HTTP 200/空数组，替代先前不能解释成空的 503。另查开放 API 通配符返回一项：[实际 10-16 15:48:04Z Twill 回放](https://web.archive.org/web/20231016154804id_/https://openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net/api/v1/research-publications?sort=-publicationDate%2C-createdAt&page%5Bsize%5D=4&include=media&filter%5Bpublished%5D=true&filter%5Btopics%5D%5Bslug%5D%5B0%5D=language&filter%5Btopics%5D%5Bslug%5D%5B1%5D=human-feedback&filter%5Btopics%5D%5Bslug%5D%5B2%5D=safety-alignment&filter%5Btopics%5D%5Bslug%5D%5B3%5D=summarization&filter%5Bexclude%5D%5B0%5D=93) HTTP 200、解码后 50,519 bytes，是语言、人类反馈、安全对齐与摘要筛选并排除一条已知 ID 的第 1/14 页，实读 4/53 条，最新 10-03 DALL·E 3。只支持这个首屏未命中，不把相关专题代无过滤 Research 列表；收到当窗可枚举发布切片或带日期的技术原件才重开对应入口。
