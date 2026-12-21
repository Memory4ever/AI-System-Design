# 2023-10-26 来源账

本对话独占本日作者。来源窗口为北京时间 2023-10-25，UTC `[2023-10-24T16:00:00Z, 2023-10-25T16:00:00Z)`。只写本日 README 与这里；10-20 等非作者回执，10-24 不动。不用 Catchup，不查暂停来源，不写 Books、索引或学习状态。

## 原榜与首批校准

[10-25 15:33:51Z 同期原榜](https://web.archive.org/web/20231025153351id_/https://arxiv.org/list/cs/new)，解码原件 `/private/tmp/asd-root-1026-cs` 1,315,246 bytes，SHA-256 `3239f2ce5921e77d2879205a6047d979d041a566b42b0ca7c262e1860d88c31f`。三段标题全为 Wed, 25 Oct 23，New #1–364、Cross #365–415、Replacement #416–675；跨三段共 675 个唯一 ID。[同期官方日程](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)只约束名义 Tue 20:00 EDT / Wed 00:00Z，不给各篇精确发布秒，`Submitted` header 不是公开时刻。按语言建模、机制解释、训练/推理压缩、评估、检索、多模态等目标主题筛新条及邻近标题，再只看具名替换差额；不是 675 篇全文队列。

| 榜位 | 首批作者判断，待独立校准 |
| --- | --- |
| New #11 [Function Vectors v1](https://arxiv.org/html/2310.15213v1) | [同题 ICLR 记录](https://openreview.net/forum?id=AwyxtyMwaG)由官方标题查询确认 `odate=2023-10-13T16:17:52.796Z`，北京 10-14；当前 `mdate` 已到 2024-04。固定 PDF `/pdf/176fc59da520f0197e0e7e51d6afe7563d11bfcc.pdf`、forum ID 的 PDF 和直接 note 路由目前 403；[旧 forum CDX](https://web.archive.org/cdx/search/cdx?url=openreview.net%2Fforum%3Fid%3DAwyxtyMwaG&from=20231013&to=20231024&output=json)、PDF CDX 都是 200 空。[10-25 01:39:45Z 作者站原页](https://web.archive.org/web/20231025013945id_/https://functions.baulab.info/)内容已引用 arXiv 且有自然模板叙述，组合标题只是 HTML 注释，不代 10-14 正文。exact-v1 §3.1/Table 3 和 §3.3/Table 7：全样本组合，Last–Country-Capital 组合 .60 / 十示例 .32，Last–English-French .06 / .45；不以早稿缺页把当窗差额先确立。只重开上述自然模板及组合对照的早稿差，Ch5 当前已分开受限行为与格式不变性；不取操作配方。 |
| New #115 [CRaSh v1](https://arxiv.org/html/2310.15477v1) | [同题 EMNLP note](https://openreview.net/forum?id=PXkS70nuNp) `pdate=2023-10-07T20:08:18Z`，`odate=2023-12-01T19:42:59Z`，不把录取视作正文公开。实际 [10-17 日戳的仓库初版补丁](https://github.com/TsinghuaC3I/CRaSh/commit/10f238961874022abe55de4c70c6f78aae4589cf.patch)只有名称和收录提示，无层机制或对照；提交时钟不等公开，但内容即使早公开也不赚技术首发。v1 采用来源为 Wed25 #115。 |
| New #300 [Characterizing Mechanisms for Factual Recall v1](https://arxiv.org/html/2310.15910v1) | [同题 EMNLP note](https://openreview.net/forum?id=OUiW2DzpzT) `pdate=2023-10-07T20:08:03Z`，`odate=2023-12-01T19:42:44Z`；与 [Dissecting Recall](https://openreview.net/forum?id=F1G7y94K02) 及 [Summing Up the Facts](https://openreview.net/forum?id=P2gnDEHGu3) 不混家族。固定内容冲突、头部归因与干预读出只支持受测条件的答案竞争，不推知识唯一位置或普适抑制策略。 |
| New #194、#342 | 直接指向异常输入触发或漏洞发现流程，停在标题范围排除；不取操作内容，不运行或复现。 |
| New #26、#106、#324 | 临床病历序列、心理健康干预应用、医疗图像任务，不因扩散或 LLM 进入本项目模型/系统主线；不追实际首公开。 |
| Replacement #650 [Sycophancy v2](https://arxiv.org/html/2310.13548v2) | 与北京 10-14 的 [ICLR 记录](https://openreview.net/forum?id=tvhaxkMKAn)、10-23 原榜 [arXiv v1](https://arxiv.org/html/2310.13548v1)分开。实际父子文本有 Figs.1/3/4 示例或说明、鸣谢变化；§4.1–4.2 核心数值与 Fig.6 图注不变。实际 Fig.6 两个 SVG 跨版本逐字节相同：`bon.svg` SHA-256 `c9bc9398f181a9448813e11a558c0bf81a227327719f3bd20a0a13d8f7bee0`，`rl.svg` `8ae58df969db484a4c7a7ed5428ff65fe468f634e2c788e67728a02e03eec96b`。不重收评测或示例。 |

首批准入请求已在作者对话中发出；收到非作者回执前不记独立通过。其余项的作者证据已经继续，不以样本校准代整日复核。

## 其他已审原件与停止范围

| 区间 | 已推进与停止理由 |
| --- | --- |
| New #67/#120/#145/#308/#329/#353 | 分别为 Irreducible Curriculum、TRAMS、TCRA-LLM、E-Sparse、Mixture of Tokens、Visual Cropping，确版位置及决策见[日稿 §4](../../26/README.md#4-证据与知识整合)。标题查询只恢复 Irreducible [10-27 note](https://openreview.net/forum?id=zsNbN3NkzR)、TRAMS [12-01 note](https://openreview.net/forum?id=iCLJHkE5s1)、TCRA-LLM [12-01 note](https://openreview.net/forum?id=OZOrQQBDou)、Mixture of Tokens [后续 note](https://openreview.net/forum?id=0zFVhMBZHJ)、Visual Cropping [12-12 note](https://openreview.net/forum?id=YrYcoV2dAk)，不改变对应 v1 榜位；近名的 Guided Cropping 不同作者/任务。E-Sparse 用固定 v1 PDF 而非后来发布稿；作者局部表差交复核。TRAMS 来自 arXiv，不等恢复腾讯混元源。TCRA-LLM v2 的 `Submitted` 为 10-25 07:50:52Z，不是此原榜给的版本或公开时钟。 |
| New #61 [EpiK-Eval v1](https://arxiv.org/pdf/2310.15372v1) | [EMNLP note](https://openreview.net/forum?id=PomhVDrvco) `pdate=10-07 20:07:34Z`，`odate=12-01 19:42:12Z`，不以决定作技术公开。现 [作者主支历史](https://github.com/chandar-lab/EpiK-Eval/commits/main/?until=2023-10-25)的可见切片在该日及以前空，不替全站覆盖。#61 exact-v1 考召回与条件推理，不使用 2024 v2 的设计。 |
| New #126 [KITAB v1](https://arxiv.org/html/2310.15511v1)、#223 [ReLiT v1](https://arxiv.org/html/2310.15719v1)、#351 [长度泛化 v1](https://arxiv.org/html/2310.16028v1) | [KITAB b3kDP3IytM](https://openreview.net/forum?id=b3kDP3IytM)、[ReLiT dALYqPm9gW](https://openreview.net/forum?id=dALYqPm9gW)、[RASP AssIuHnmHX](https://openreview.net/forum?id=AssIuHnmHX)同题 title-query `odate` 均为 10-13 16:17:52Z（北京 10-14）。三件当前官方 note 固定 PDF 回放面临校验，当前可见摘要不是当批全文。KITAB 只重开 v1 Table 5/附录「oracle 书目仍可能不满足两约束」的不同控制；ReLiT 只重开 §4 良性模拟中的解析状态开销与实际 GTrXL 对照，不外推 LLM；RASP 只重开 §5.1/App.D 等难 carry 训练与格式对照，不把后来同题 10-28 note 当旧稿。在同一已公开版本可绑定的官方 PDF、同期镜像或等价补充未取到前，仅排除重复首发，隔离版本差，不因精确版可读就录为本窗实质新增。 |
| New #143 [Unveiling Multilinguality v1](https://arxiv.org/html/2310.15552v1)，Cross #370/#373/#409 | #143 §4–6/Figs.3–6 为单 XGLM 英捷平行前缀的选择系数统计和语言分类；top-10 层走势在 top-100 不复现，亲英语训练比例和词形/token 不平衡未分开。没有反事实行为、下游消融或跨语言复核支持接入 FFN 设计/定位，只保局部观察排除；[正式 BlackboxNLP](https://aclanthology.org/2023.blackboxnlp-1.9/)是后续记录。Cross 三件分别为生物领域应用、宇宙学模拟、医学成像，不进主线。 |
| New #358 [Woodpecker v1](https://arxiv.org/html/2310.16045v1) | [10-09 09Z 原始事件](https://data.gharchive.org/2023-10-09-9.json.gz) `32413078710` 09:38:20Z，`public=true`，`refs/heads/main` 和 [固定 README `b002e30`](https://github.com/BradyFU/Woodpecker/blob/b002e30a46b9789c582e2e1f6de21c99be9ddf67/README.md)吻合：已有框架和代码入口，9-26 自述只作线索。更关键的 [10-24 14Z 原始事件](https://data.gharchive.org/2023-10-24-14.json.gz) `32806970432` 14:51:26Z（北京 22:51），同支 `public=true`、head `7bb5d5fab3a0915bc3f5eb236ddad9fc7ef1ccfe`。[实读固定资产列表](https://github.com/BradyFU/Woodpecker/tree/7bb5d5fab3a0915bc3f5eb236ddad9fc7ef1ccfe/assets)及 `tab1.png`/`tab2.png`/`tab3.png` 三张表图，核 POPE recall 反侧、MME 子项和开放描述的 accuracy/detailedness 结果已在当时；无论文 Fig.5–6 的结果图或口径于此产物。后续 [10-24 23Z](https://data.gharchive.org/2023-10-24-23.json.gz) 的 `32819260763`（北京已 10-25）只是后续公开节点，不把既有图表重计。只保当窗初次论文版相对已证旧稿的诊断差；勿重跑仓或 demo。 |
| Replacement #456/#463/#513/#528/#574 | 分别固定 Batch Prompting v1/v2、DSIR v1/v2、GQA v1/v2、Just Ask v1/v2、MM-Vet v2/v3，对照 PDF 全文抽取后再读定点表及上下文。榜直接给 Replacement，不因为 `Submitted` 多在旧 UTC 日就挪窗。家庭、证据变化及是否整合见 §3/4，不用后版替代。 |
| Replacement #478 [CoLT5 v2](https://arxiv.org/pdf/2303.09752v2) → [v3](https://arxiv.org/pdf/2303.09752v3) | 实比 §3/Fig.3、§4 Tables 3/5/6、§4.3–4.4 与附录：v3 更明确跨不同指标表列按简单平均汇总，64k 的 1/32 路由是旧文 32k→64k 不增加 routed tokens 的展开；Tables 3/5/6 主结果已有。新增 Limitations 的 encoder-only/decoder 路由困难未引进一份新的 decoder 消融或执行路径；是必要口径澄清，不重收早方案或新性能。若可确认具体重跑且有端到端时间/质量差再重开。 |
| 窗口和主题代表排除 | OpenAI/Anthropic/Google 联署不当三个模型研究事件。Google [野火研究回顾](https://research.google/blog/looking-back-at-wildfire-research-in-2023/)是领域应用回顾，不并入架构；[语音问答](https://research.google/blog/spoken-question-answering-and-speech-continuation-using-a-spectrogram-powered-llm/)和 [MLCommons 公告](https://research.google/blog/supporting-benchmarks-for-ai-safety-with-mlcommons/)官方标 10-26，在本窗边界外。New 的直接攻防不打开机制，各领域排除不以取得摘要替代日期；其余 Cross/Replacement 未成研究命题的宽条不遍历全文。 |

## 每日机构的已核切片

- OpenAI RSS 1,481 项，按 UTC 窗唯一命中 [Frontier Model Forum updates](https://openai.com/index/frontier-model-forum-updates/) 10-25 07:00Z，前后为 10-19 DALL·E 3 产品公告及 10-26 Frontier Risk。读公告、基金与技术工作展望，只是人事、资助及规划。Anthropic/Google 同一联署事件，不算多件候选。Research exact CDX 200 空，但[窗前 10-23 11:06:08Z](https://web.archive.org/web/20231023110608id_/https://openai.com/research)和[窗后 10-25 16:49:58Z](https://web.archive.org/web/20231025164958id_/https://openai.com/research)都取到 163,669 bytes，SHA 各异、所抽 `/research/` 相对链接集合 22（含 `_payload.js`/`overview` 两非内容）和顺序相同。DALL·E 3/4V 卡为旧项；只确认夹窗目录所展示和 RSS 范围，未存档叶不判零。
- [Anthropic 10-23 原件](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research)为窗前；近年主页非历史目录，10-25 只核具名联署和 #650。需要目标窗目录或有精确公开日的官方技术材料。Google [月档](https://research.google/blog/2023/10/)两项及 [DeepMind Blog 的 10 月末切片](https://deepmind.google/blog/?page=9)（后续换页只作发现，标题日期要回原文）；EdiT5 原论文 Table 4 的 4.1ms 已在 2022。补 Google Pubs/DeepMind Publications 需当窗原档或可定日原始论文；不以月度博文过滤证明其全部论文。
- Meta 两份 [02:10:36Z](https://web.archive.org/web/20231025021036id_/https://research.facebook.com/) / [06:51:42Z](https://web.archive.org/web/20231025065142id_/https://research.facebook.com/) 均为 Meta Research 旧页，6 个 Featured Publications（LLaMA、Presto、BoTorch 等）和 3 个旧技术博客卡完全同序；实际导航仍另指 `/publications/`。[该路径 10-20 至 10-27 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2Fpublications%2F&from=20231020&to=20231027&output=json&filter=statuscode%3A200)空，需实际该索引或可绑定本窗的官方叶。
- [当窗 CDX 查询样式](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20231024160000&to=20231025155959&output=json&filter=statuscode%3A200)：Anthropic Research、Google Pubs、DeepMind Publications、Qwen 项目、DeepSeek 首页、Kimi Blog、Z.ai Research、ERNIE、MiniMax 目标 URL 查得 200 空。索引空不等无公开。对 [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-10-24&until=2023-10-26)、[Qwen-VL main](https://github.com/QwenLM/Qwen-VL/commits/main/?since=2023-10-24&until=2023-10-26)以及日报列的 DeepSeek/Kimi/Z.ai/ERNIE/MiniMax 分支，用 GitHub 回填的 `payload.commitsRefRoute.commitGroups` 日期切片只发现 Qwen `daf006…`。切片不是公开首发证据，也不涵盖其他分支、card 或机构域名；补缺需要当窗官方旧目录、可读固定技术材料加公开时钟，或命名缺项的公共 repo/Release 原始事件。
- Qwen 公开事件使用 [2023-10-25 04Z](https://data.gharchive.org/2023-10-25-4.json.gz) `32822537634`，04:05:22Z，北京 12:05:22，`repo=QwenLM/Qwen`、`public=true`、`refs/heads/main`、`before=10c3ceee394449f7db87eb09e5a4c10c7ace0990`、`head=daf00604d95f9d49d720a5e13e4909f887a46b9d`。读 [父](https://raw.githubusercontent.com/QwenLM/Qwen/10c3ceee394449f7db87eb09e5a4c10c7ace0990/finetune.py) 与 [子](https://raw.githubusercontent.com/QwenLM/Qwen/daf00604d95f9d49d720a5e13e4909f887a46b9d/finetune.py)，无运行，CPython AST 两者均通过。同窗五个 Hugging Face 官方对象 [Qwen-7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[7B-Chat-Int8](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat-Int8/commits/main)、[14B-Chat](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/commits/main)、[14B-Chat-Int8](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat-Int8/commits/main)、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)实读可见历史分别 36/18/34/18/50 条，当窗 `date` 均无记录，仅限这些对象/可见段；不能改发布日期或声称卡以外无更新。
- Seed 官方论文目录接口以 `x-tt-locale: US` 返回 11 个 2023 项目、无下页，`PublishDate` 邻项为 SALMONN 10-20 和 11-18，非历史完整目录。需本窗 Seed 旧目录或具名版次/公开时间；不恢复暂停源，也不把 2025 小米 MiMo 产品归属外推到 2023 任何机构。到此只剩上述外部精确缺口与独立复核，不扩到 Catchup、Weekly、当日日报或逐项全文。

## 非作者证据与来源复核

复核者：本次独立复核对话，非原作者 Carver。保留原 §3/4 证据，只修 29 处 `Books/` 链接到实际 `books/`；15 个不同章节锚点均确认存在。以下只接受明确读过的局部证据和 Books 决定，不签整日。

逐项核对原榜或具名发布、固定原件和实际 owner 段落：

| 原稿项目 | 独核结果及限度 |
| --- | --- |
| #115 CRaSh | v1 §§3–4 Tables 1/3 证共享冻结层的代理与原模型回插是两次评价；26.4/29.0/30.2 与 ARC-C 反侧均对，不用表旁异常差值。Ch30 实有 GradOT 的代理/回插和费用约束；仅报告。 |
| #300 Factual Recall | v1 Figs.2/6 与 §6.5：62,992 个输入、受控首都读出的 88%/4%、跨任务反侧均有，不能当事实正确率。Ch5 有知识存在、当前取用与输出纠正三层；已有覆盖，只保良性评价。 |
| #120 TRAMS | v1 Tables 1/2：池 600、读 200；WikiText-103 24.17→23.98，3529→3719 MB、33.27→49.55 s 共存；enwik8 另用 bpc。Ch22 已分候选 recall、状态和读取成本；已有覆盖。 |
| #61 EpiK-Eval | v1 §4 与 Fig.3：3,600/8,600 是两种 epoch 样本数；中、右图有条件分母和无推理步骤的例外，不是反证整体正确率。Ch66 的阶段替换分清被给信息和自然轨迹；已有覆盖。 |
| #308 E-Sparse | v1 Table 1 的 10.56/11.53/11.00 PPL 应算 0.97/0.44；正文差值不能替表。Table 5 仅 A100 的 FP16 GEMM，Ch49 已分稀疏制品、地址/实际 kernel；仅报告。 |
| #67 Irreducible Curriculum | v1 Table 1 的 random、25%/5000 与 25%/10000 反侧及 §3 的分域配比；既不由 MMLU 推 log-PPL，也不能替同预算。Ch27 已分排序代理、覆盖和实训；已有覆盖。 |
| #329 Mixture of Tokens | v1 §3、Figs.6–7 与模型配置：跨样本轴与独立推理有别，32× FF 容量、24% 步数与 33% 计时不可混作等参提速。Ch21 已区分 per-token 与不同聚合轴；仅报告。 |
| #353 Visual Cropping | v1 Tables 1–3：框标注与自动提议分开，BLIP2 TextVQA 23.93→26.35 同 VQAv2 51.22→49.67 不冲突；表内裁剪计时非 E2E。Ch23 局部视觉、Ch66 信息权限分责；已有覆盖。 |
| #145 TCRA-LLM | v1 Figs.5–6 与成本段：51/90.2 的检索改善不能给压缩记功，60/90.6 长度没配平，0.383s 是本地摘要计时，A10G 属估账。Ch76 实有证据、代价、充分性分账；仅报告。 |
| #358 Woodpecker | 10-24 14Z 原始 PushEvent `32806970432` 绑定窗前 SHA `7bb5d5f…`，复看三张固定表图（旧随机 POPE LLaVA recall 84.00→78.67）；v1 Fig.5 模块比较与 Fig.6 的 79.2%/漏纠/误纠口径才是本窗差额，分母为全部问题。Ch66 阶段证据分责已覆盖，不外推裁判为真值。 |
| Qwen | 10-25 04Z 原始 PushEvent `32822537634` 独立实取，父 `10c3cee…` 子 `daf0060…`；固定脚本 diff/AST 证只有普通 `device_map` 从 `auto` 到 `None`，QLoRA 覆盖仍在。Ch35 的恢复/实际执行分责已有；不签运行能力。 |
| Google EdiT5 | 10-25 首方技术文的伪目标、自训练/第二遍与独立分类器；2022 Table 4 早有 391M/4.1ms，只有技术披露差，不是上线、p99 或 gate 的独立收益。Ch66 已分放行阈值与模型质量；已有覆盖。 |
| #463 DSIR | v1 Table 4 的 82.30 已存在；v2 App.B/Table 4 的 neural 81.40、random 80.25 与 DSIR 82.30 是特征和估权共同变动。Ch27 现有子集物化及预算验收；已有覆盖。 |
| #528 Just Ask for Calibration | v1/v2 Tables 1–5 实读，新增 Claude/Llama 2；Claude-1 和 Llama 2 TriviaQA 的 ECE 改善伴 AUC 下降正确。Ch66 分区分能力、校准及放行；已有覆盖。 |
| #574 MM-Vet | v2 Bard 对照之后，v3 Tables 7–8 才有 GPT-4V 67.7 与 MM-ReAct 44.6、数学分项反转；138 题人验不是对 GPT-4V 的验证。Ch66 已有总分不能替失效分项；仅报告。 |
| #456 Batch Prompting | v1 Table 4 与 v2 Table 2，GPT-4 的 CSQA 84→86，GSM8K/SVAMP 各降三点；不继承其它 API 延迟实验。Ch70 的 shared-batch 成本分账不是提示内多题；仅报告。 |
| #513 GQA | v1/v2 Table 1、v2 §3 与 Limitations：约 600 TPUv3 chip-days、新的源架构限制和 MQA PubMed 47.2→46.9 确存在；GQA-8 0.28 s 原值未变。Ch15 现有从头设计、checkpoint 转换和在线执行分责；已有覆盖。 |

**公开时钟和有界抽检。** 独立解析保存的原榜，实得 1,315,246 bytes、同 SHA，三个标题及范围 364/51/260、675 个唯一 ID，逐项反查所记录榜位。OpenReview [日期官方说明](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public)定义 `pdate` 为录取、`odate` 为公开；CRaSh/Factual Recall/EpiK 三个 EMNLP live note 遇校验或 403，未重取数值，复用作者账时将它与当日原榜、12 月正式记录分开。ICLR 当批 raw 导出五个具名 ID（Function Vectors、KITAB、ReLiT、RASP、Sycophancy）均 `odate=1697213872796`，北京 10-14。旧 Function Vectors 当批原题 `LLMs Represent Contextual Tasks as Compact Function Vectors`、固定路径 [`83f3d9a…`](https://openreview.net/pdf/83f3d9a87dccb8134bc087fe8ad7a112326c911c.pdf)，不是作者账的较晚 `176fc59…` 指针；同期 RASP 用旧题 `Understanding Length Generalization by Thinking Like Transformers`。按该导出重核 [KITAB](https://openreview.net/pdf/be863a7eaa6f51198df579b632c74779151e87af.pdf)、[ReLiT](https://openreview.net/pdf/fc6538dd41043dd25078ede2d13f6dd47031fda6.pdf)、[RASP](https://openreview.net/pdf/d7f20d12816ded4941f43d742ee5f0290cb79747.pdf)及 Function Vectors 四个当批 PDF，未得正文；只在同指针或可认证等价副本取得时开差分，不拿后版补。OpenAI RSS 1,481 项仅联署在窗；两个保存的 Research 回放中 21 条 HTML 可见路径同顺序（含 `overview`，不计非锚点资源）。两份 Meta 回放仅精选及旧卡，Google 月档不代论文目录，Qwen 实证不代其余机构；其余机构旧目录仍按上节具名范围保留，不重新开暂停源。

**高信号排除与未闭合的普通工作。** 独核了 #143（XGLM 的 top-10 模式不在 top-100 重现）、#478（CoLT5 的 64k 不加 routed tokens 已在 v2，v3 Limitation 不新增 decoder 评价）、#650（两个固定 HTML 的 §§4.1–4.2 文本及 Fig.6 图注一致，另复用作者的 SVG 对照）、#435（DenseShift 两版仅首页版本标识有文本差）、#521（稀疏 FFN v2/v3 只改机构/署名及抽取顺序）。#615 MetaTool v2/v3 的正文差为新代码链接/脚注位移，不重收论文评测；仓库链接不证明何时公开实质实现，库的具名历史路径未得清单，仍需核是否另有窗内 artifact。对 #194/#342 仅核标题及风险范围，不读或复现机制；按主题抽查 New #26/#106/#324 与 Cross #370/#373/#409，不读无关学科全文。此抽检不是把榜上余项认定已筛完。

- **确认漏收的重要修订：Replacement #531 LaVIN。** [v2](https://arxiv.org/pdf/2305.15023v2) 到 [v3 pp.7–8](https://arxiv.org/pdf/2305.15023v3#page=7) 的 Table 4 COCO 新对照（LaVIN 同为 5.4M 可训练参数，无额外预训练的 CIDEr 为 126.9，使用 0.6M 条预训练数据为 131.7）及 Table 5 TruthfulQA/MME 新对照均为实质更新。MME-C LaVIN 963.6 仍低于 LLaMA-Adapter V2 972.6；不是全项赢、不是等预算，也不重收已有 MMA。原榜 Replacement + 官方版本史可归本窗。请作者补 §3/4，限定为新版的取舍证据并明确 Books 处置；不因新表直接授权写书。
- **须处置的具名 New 线索。** #169 [RetriKT v1](https://arxiv.org/pdf/2310.15594v1) 已读 §4/Table 2：将老师产物放在外部检索状态并让小模型消费，多任务对照不等端到端压缩，正式 ACL 12 月非更早公开证据；核存储/检索对照、早期 artifact 后作准入。#182 [CoAnnotating v1](https://arxiv.org/html/2310.15638v1) §4.3 固定 TempoWIC 的 40% 分配时，随机 53.2 对 56.9 F1，是训练数据选择差，非真实人力成本；需核仓公开归属及跨任务反侧。#234 [TRAN v1](https://arxiv.org/html/2310.15746v1) Tables 1–2 是冻结模型跨实例累积规则，应核反馈/标签可用性与离线对照，不泛称自我改进。#87 [ConstitutionMaker v1](https://arxiv.org/html/2310.15428v1) 有 14 人同人对照、删去多个界面条件，先分实际原则与主观评价，不当行为或安全收益。#352 [FOWM v1](https://arxiv.org/html/2310.16029v1) Tables 1–2 有真实 20 次适配反例（pick 的换色仍 0），核 CoRL/作者页早期公开，区分实机小样本与仿真；#356 [WebWISE v1](https://arxiv.org/html/2310.16042v1) Table 1 在 MiniWoB++ 变量任务单例 .75、CCNet BC+RL .89，仅核模拟读出和评价，不取一般自动行动流程。另 #13 SyncFusion、#235 Flipped-VQA、#250 MindLLM 摘要有独立同步条件、监督对照或训练配方信号，需定点完成首发去重与贡献筛选。不是所有线索都预先入选，不扩大到整个 675 条。

上述版本差和普通待办阻止整日通过；不是因为四个旧附件或机构历史目录不可达。原 17 项的限定证据及 Books 处置可复用；若后续获得能改变日期的原件，只重开相应项目。

## 增量作者收口

接手同日增量写作，保留上节作为原 17 项的非作者回执。复用固定原榜三段和候选位置；只处置复核点名的 New #13/87/169/182/234/235/250/352/356、Replacement #531/#615 及已具名高信号排除。使用同期原榜的公开日，不用搜索页“Published”、Git 作者钟或会议录取日。新增 9 项见 [§3/4](../../26/README.md#3-候选与判断)，不替新增签独立通过。

| 具名线索 | 当窗归属、采用与停止点 |
| --- | --- |
| #531 LaVIN | 固定 v2/v3 同为 13 页，实比正文及 Tables 4–5；v3 新的同 5.4M 参数 COCO 预训练对照和 TruthfulQA/MME 有入选价值，不重收已有 MMA。原榜 Replacement 与 v3 版本史对上。 |
| #13 SyncFusion | 固定 v1 Tables 1–3 分标注时点合成、视频检测和完整链；受测增强有同步 AP 反侧，不由模块比较估因果。现[官方代码仓](https://api.github.com/repos/mcomunita/syncfusion)创建时间 2024-05-19，不先于当窗；作者 demo 线索无可证的窗前同机制公开正文。不把 2024 代码反填为已核当日 artifact。 |
| #169 RetriKT | 固定 v1 §§3–5 的外置存储和权重蒸馏比较，原榜 New；[正式 ACL 载体](https://aclanthology.org/2023.findings-emnlp.578/)为 12 月，不当窗前发布。只收可证论文事件，不声称作者代码或在线节省已验证。 |
| #182 CoAnnotating | [项目 API](https://api.github.com/repos/SALT-NLP/CoAnnotating) 的 `id=706502097` 及 10-18 本支提交不是公开时间。[固定树 `6be9bf3…`](https://api.github.com/repos/SALT-NLP/CoAnnotating/git/trees/6be9bf3044f2e2c53eb6b8ebe6ea5da41738bad4?recursive=1)含 AG News 的四种相关 notebook、样例工作流及脚本，不是覆盖六数据集的 Table 2 原件。按仓名/ID 读 [10-18 04Z](https://data.gharchive.org/2023-10-18-4.json.gz)、06–09Z 和 [10-24 23Z](https://data.gharchive.org/2023-10-24-23.json.gz)/10-25 00Z，未见匹配；只报告范围，不据此断言从未公开。入选只依本窗 New v1 的六任务论文对照，尤其 TempoWIC 与 MRPC 的同标注比例反侧，不另记 repo 发布。 |
| #234 TRAN | 固定 v1 §2.3/Fig.2 依已揭示正确标签更新，§3/Tables 1–2 支撑已测顺序；[正式会议](https://aclanthology.org/2023.emnlp-main.109/)是 12 月，不前移论文。没有确认窗前的同技术原件；不当不需标签、不需成本的自改进。 |
| #235 Flipped-VQA | [10-19 02Z](https://data.gharchive.org/2023-10-19-2.json.gz) `32676434069` 公开推送绑定父 `7bbb113…`、头 `78f26f8…`。当前头独立接口 404；[10-25 02Z](https://data.gharchive.org/2023-10-25-2.json.gz) `32820933052` 绑定直接子 [`062cd8a…`](https://github.com/mlvlab/Flipped-VQA/commit/062cd8a6ecfb1a5888c5d77a4c37ad9dfd4010f3)；子树只有 README 与主图，唯一 diff 为 README 标记/项目说明，没有表。祖父与直接子主图字节相同（SHA-256 `77b321b1f29db11a109b8d3f93f6e8b4b20c110122096b6fe8c3dc3fb7d3f849`）；实看旧图已有三目标，所以只入 v1 Tables 4–5 的新对照，不认机制首发，也不把 README 榜单徽章当受控消融。 |
| #250 MindLLM | 固定 v1 §5.3.1 Tables 17–19 的等样本数扫点与跨任务反侧通过，范围限 SFT 数据选择；原榜 New，版本史 v2 为 10-29 另次提交。没有可绑定窗前的官方同配方制品，不以参数排名主张通用预训效率。 |
| #352 FOWM | [06-08 18Z](https://data.gharchive.org/2023-06-08-18.json.gz) `29628317501`/`29628371137` 证早期同家族项目仓及 `main` 已公开；初始 [`af8e3e7…`](https://raw.githubusercontent.com/owmcorl/owmcorl.github.io/af8e3e7d99f509b12ca5e48498a86d3ab52facef/index.html)的正文已给 offline-to-online、试时正则和 20 次适配，未出可见结果表。现存早阶段分支 [`bcf1e52…` 表图](https://raw.githubusercontent.com/owmcorl/owmcorl.github.io/bcf1e52909b9cee50ddcb139bb99d440b80c7cc2/images/results.png)实读为 Reach/Pick 与四个变体；图最早可见提交 `b340a6e…` 在六月，[06-13 18Z/23Z](https://data.gharchive.org/2023-06-13-18.json.gz) 与 06-14 00–01Z 没有该仓的匹配推送，不把图的提交钟作精确公开时刻。按最保守差额，只取 [10-25 项目实际回放](https://web.archive.org/web/20231025021427id_/https://www.yunhaifeng.com/FOWM/)指向的固定 arXiv v1 中新于旧表的 Kitchen 行，不重数已有换色失败；02Z 仓公开事件 `32820908757` / `32821288464` 不等实验复现。 |
| #356 WebWISE | 固定 v1 §5.2 Table 1 的良性 MiniWoB++ 条件结果，原榜 New；没有确证窗前的同题公开对照。本批只用模拟任务、给定输入视图与结果分母，不提供跨站行动、脚本或越权机制。 |
| #87 ConstitutionMaker | 不入选。读固定 v1 §§3–5/Fig.4：12/14 偏好该界面，同一实验同时改变可见候选数与原则生成入口；5.79 对 4.0 衡量感受，不是固定目标和主体下独立验收的 chatbot 行为差。反馈变成提示文本的实例不足以另立行为保障机制；不要求重做实验或追其全球首日。 |

**#615 MetaTool artifact：实质在窗外，不重收。** [v2](https://arxiv.org/pdf/2310.03128v2) → [v3](https://arxiv.org/pdf/2310.03128v3) 在本窗的论文差是加仓库链接，非新数据/方法。重取 [10-07 15Z](https://data.gharchive.org/2023-10-07-15.json.gz) `32390895305` 与 `32390920493`，后者 UTC 15:47:19（北京 10-07 23:47:19）`public=true`、`refs/heads/master`、SHA `e77d56c3937ad88a54c5ab273b4e19769f6b5f7b`；[固定树](https://api.github.com/repos/HowieHwong/MetaTool/git/trees/e77d56c3937ad88a54c5ab273b4e19769f6b5f7b?recursive=1)已含 `all_clean_data.csv` 2,770,203 bytes、`multi_tool_query_golden.json` 112,358 bytes，[固定 README](https://raw.githubusercontent.com/HowieHwong/MetaTool/e77d56c3937ad88a54c5ab273b4e19769f6b5f7b/README.md)列 21,127 条和评测分项。另核 [10-08 07Z](https://data.gharchive.org/2023-10-08-7.json.gz) 公开 `32396619640`。精确窗 UTC master 当前祖先查询 `[]`，官方 Releases `[]`，只给这些入口范围；没有具名本窗新交付，不把仓库涨到新状态或 v3 补链写成首次发布。只核 benchmark 制品身份、路径和大小，不读不运行潜在不安全内容。

之前已证的 #143/#435/#478/#521/#650 保原处置；#267 只核为主实验落在暂缓领域的分子生成，不向该领域展开；#194/#342 仍只记范围，不取机制。没有新增机构话语或跨日待办写入，本轮未重跑已验收日期、未扩大到其它题名或所有替换、未访问暂停源。未取得的 ICLR 当批附件、EMNLP 直接字段和历史机构目录仍按上述精确恢复条件隔离；本次新增 §§3/4 和这些定点判断交另一位复核者。

## 增量实际稿与整日验收

复核者：主对话，非本日作者。重新解析原榜 SHA `3239f2ce…` 的下列 11 个实际条号，读 11 份固定 PDF 的涉及部位（LaVIN 两版、8 篇入选 v1、ConstitutionMaker v1），无差别重读未发生。先前 17 项的独立证据及链接回执可复用。核实际 §3/4 和 owner 决定：

| 对象 | 复核结果及止点 |
| --- | --- |
| #531 LaVIN | 两固定版的旧 MMA/ScienceQA 与 5.4M 条件下 126.9/131.7 的新增 COCO 实证明确分开；Table 5 的 963.6/972.6 是 MME-C，47.9/38.7 是另一语言测量。Ch23 的多消费者回归已有，不写默认配方。 |
| #13 SyncFusion | Table 2 的音频条件牵涉给定时点，98.75 与全链 84.37 不是可减出检测器因果损失；增强使 84.37→79.11、FAD 5.50→5.38。正文的条件、单位、费用和 Ch24 的限制符合。 |
| #169 RetriKT | 固定 v1 Table 3 对相同 BERT2 的 40.94/47.87 和移去生成阶段 RL 的 41.57；训练教师、建索引和运行期都计费，Ch76 不为受测分类库补事实可用性。 |
| #182 CoAnnotating | Table 2 同列 40% ChatGPT 的 TempoWIC 53.2/55.9/56.9；MRPC 的同提示 72.7 对随机 74.4，统计标星为 10%。正文没有把固定配额变同人力，Ch27 派单/标签独立。 |
| #234 TRAN | Table 1 的 BBQ-Lite 零样本 91.6/75.4/85.3、Table 2 TweetEval 78.0/78.1。先有标签与当前题重新验证才更新外部规则库，保这一受限分支，不以赢家词汇替后来独立任务。 |
| #235 Flipped-VQA | 早图存在三个目标；只采 v1 Table 4 的 68.7/67.1/71.2/72.0 与 Table 5 测试切片，排除印刷 6.1。等轮次比较不验端到端耗费，Ch23 仍区分联合目标与视觉消费。 |
| #250 MindLLM | 同 50,000 抽样、三个熵中心在 v1 Table 17 附近分别对应 23.4/26.0/23.9 与未 SFT 25.0，样本数不能校准 token 或负载；现有 Ch27 owner 持稳。 |
| #352 FOWM | v1 Table 1 Kitchen 61±17/78±0 是第 20 次适配点，Table 2 干扰物上 0±0→67±11；表注判估人口为 18 trials、2 seeds，保和较早项目图 20 的差异。只收早图没有的 Kitchen，Ch25 不凭受测回合授权部署。 |
| #356 WebWISE | v1 Table 1 的单例最简单组 .97/.97，Variable Function .44/.75、CCNet .89，零示例两功能 .71/.64 正确；新稿将两整组名直接区分，不能将差额解释为单一反馈。Ch78 不从合成模拟签真实执行。 |

代表排除按类型核：#87 的 12/14 是用户偏好，5.79/4.0 为主观量尺，未隔离界面并改条件，无独立下游行为证据。#615 的 10-07 15Z 原事件 `32390920493` 实取，固定 README 见当时数据路径及人数说明；精确 PDF v2/v3 已核代码链接为本次变化，无另一个本窗实质制品。Git tree REST 本轮 403，不声称重取全部数据，本窗去重由实际早公开推送、已有可核树与新读固定 README 交叉。原独立回执的四个旧匿名附件、五处实质修订排除、明确域外与安全分层继续有效；此次范围不扩大至 675 条逐篇全文。机构盖章限实际有界记录，缺失的同期目录与早匿名附件在 §5 隔离。

结论：通过。本窗 26 个实际材料家族均已逐项获得独立证据与 Books 处置；未写 Books。有效复用前批，被隔离来源不作无遗漏、证据或运行保证，取得新原件仅重开相应项。
