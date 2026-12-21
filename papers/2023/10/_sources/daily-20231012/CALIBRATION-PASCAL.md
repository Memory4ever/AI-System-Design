# 2023-10-12 Daily：Pascal 非作者实稿复核

范围：[日报 §§2–6](../../12/README.md)、[原作者发现记录](DISCOVERY.md)。独立核 20/20 实际候选的必要确版、日期、论点和 Books 判断；下列只列本轮复核的排除/版差，不把原广表或全部附件当逐项重读。没有新增无争议的当窗候选。未运行作者代码或复现实验；受限制的安全、生物和其他操作材料只按已有身份隔离，不查操作细节。结论：候选证据层的回执可复用；下列书稿处置、正文修正与日级复点未完成，未签 §6。

## 日期与覆盖

- 重新取 [20 个 exact-v1 的官方 Atom](https://export.arxiv.org/api/query?id_list=2310.06839v1,2310.06694v1,2310.06770v1,2310.06201v1,2310.06117v1,2310.06452v1,2310.06762v1,2310.06827v1,2310.06824v1,2310.06347v1,2310.06389v1,2310.06234v1,2310.06594v1,2310.06830v1,2310.06498v1,2310.06588v1,2310.06408v1,2310.06116v1,2310.06450v1,2310.06266v1) 和 [DataCite 查询](DISCOVERY.md#arxiv-日期与实际覆盖)：20 提交时间均符合存档公告规则相应批次，在 UTC 10-09 19:47:03 至 10-10 17:59:58；20 DOI 均为 `arxiv.content/findable`，登记时刻 10-11 01:23:36 至 01:40:46Z。按[同期官方公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，最早 10-11 00:00Z，即北京 08:00。上下界都落北京 10-11；不将任一字段当实际公告时刻、榜单组别或全球首发。没有改动 20 个日期。DataCite 同查询 total=917，无下一页；官方 OAI 同请求独立重得 433 条，无 resumption token，两者都不是公告。
- 查过的新增档案路径：cs `/pastweek`、export `/recent`、cs `/recent?show=2000`、cs `/new?show=2000` 无目标档；cs 的 `/recent` [20231014144232](https://web.archive.org/web/20231014144232id_/https://arxiv.org/list/cs/recent) 有实际 HTML，但页头是 Fri 13 Oct、仅显示当组前 25/442；不当 10-11 或三段原榜。cs.CL 的 `/recent` [20231014144323](https://web.archive.org/web/20231014144323id_/https://arxiv.org/list/cs.CL/recent) 回放 503；不把 CDX 键当表。只有实际提供 10-11 页头/等价邮件与分区载荷的材料才补相应原榜范围。
- **PaRO：** `2310.06003v1` 的北京 10-10 08:00 至 10-11 09:20:57 仍跨日；10-09～11 的 exact abs CDX 无成功键。只接受带版本的同期公告/邮件或带钟同稿与独立日期夹逼；不借其他稿的 DOI 登记或后发会议版本推定。**Motion Memory：** 作者 YouTube oEmbed 可取标题和作者，不能取代 09-27 录像实质载荷。只恢复早期录像/讲稿是否含 v1 的 30k 场景与 open-/closed-box 对照，或 v1 确实新增哪组必要对照。两者均不入候选/Books、也不用于填补榜单覆盖。
- [CodeFuse 固定九月模型卡](https://huggingface.co/codefuse-ai/CodeFuse-13B/raw/00744121fdf8bb0b13bba826ab4065e267b9778f/README.md) 实取 Python HumanEval 37.1%（beam 3）；只收 v1 新并列分项。Step-Back 的现 DeepMind 卡早于公告但同族，不能证明早期已有该 exact Table 2。不以 OpenReview 现稿替换；直接 notes 端点对 SWE-bench/Step-Back/RLHF 的本轮请求均 403，仅复用作者据 exact title search 取得的北京 10-14 字段，不声称本轮重新取得其旧附件。

## 实稿 20 项

下表的对照点均对照 [§§3–4](../../12/README.md#3-候选与判断)；“修正”是交还作者的窄范围，不改变既有日期、分数或候选集合。

| 候选、原件位置 | 独立复点与采用边界 |
| --- | --- |
| [LongLLMLingua v1 §4–5/T1–2](https://arxiv.org/html/2310.06839v1#S5.T2) | 第 10 位 70.8/39.7/65.7；39.7 分支换回 LLMLingua 的熵相关性，不是撤掉全部粗排；输出后处理仅将可匹配的压缩子串关联回原文，不找回任意漏证。§5 另披露压缩侧 V100-32G、LongBench 约 10k 输入、API 输出设 200，未披露的是闭源 reader 的机器/精度等，不应笼统写硬件不详。Ch75 保真、原证回查、固定 consumer/完整费用及位置切片已有。 |
| [Sheared LLaMA v1 §3/T3–5](https://arxiv.org/html/2310.06694v1#S4.T4) | T4 未续训，1.3B 51/9.1→58/10.3，3B 37/7.0→43/7.7（tok/s/PPL），单 A100 80GB、B1、512。T5 分别为 0.2B/4.6B 与 1.6B/3.2B 的表列预算，7.46→7.08，未隔离动态采样。T3 C4 的 15.0→49.2% 仅该运行。Ch28 已分真实 shape/backend 与恢复费用，邻 Ch27 已分域权重与采样反馈。 |
| [SWE-bench v1 §§3–5/T5](https://arxiv.org/html/2310.06770v1#S5.T5) | Claude 2 BM25 resolve/apply 1.96/29.86%，供真实所涉文件 4.80/47.00%；GPT-4 oracle 1.74% 是随机 25% 子集。仓快照、需求及旧行为测试是三份条件；Ch66 已写实际执行、语义及旧行为三层。仅看普通软件评价和聚合结果，不使用具体敏感实例。 |
| [Selective Context v1 §3/T1–3](https://arxiv.org/html/2310.06201v1#S5.T2) | 0.873/0.900 属同删减率 greedy；0.909/0.887 属 temperature 0.7。80% 行是 200 对中 27 个 `Sorry`，作者另计算 0.086，不把拒答计为不保真，判准是参考答案的蕴含而非世界事实。Ch75 已区分 surprise 与证据及实际压缩费用。 |
| [Step-Back v1 T2–3](https://arxiv.org/html/2310.06117v1#S4.T2) | TimeQA RAG 57.4 / Step-Back 66.0 / 联合 68.7；SituatedQA 57.5 对 RAG 59.3；StrategyQA 的 82.7 对 82.8、联合 86.4。抽象问不取代原题，不同调用/检索预算，故仅报告。 |
| [RLHF Generalisation v1 §§5–6/Eqs.2–3/Figs.2,5–6/App.D](https://arxiv.org/html/2310.06452v1#S6) | 摘要任务中拆 SFT、RL 策略与同起点 Bo16 选样费用；500 条不同输入、每条 16 次用于条件量尺，另每条取一份组成跨输入集合。主图 EAD、Sentence-BERT 反差显著大小不同；NLI 无同样清楚的主图差距，指令跟随初试也未得到同样结论，长度是混杂。人机逐例约 69–74% 同意，不当普遍偏好。Ch31 有窄实质缺口，见下一节。 |
| [TRACE v1 T1/T3](https://arxiv.org/html/2310.06762v1#S4.T1) | OP/BWT 49.9/−7.0、28.0/−36.5、56.6/+0.4；八窗，不能从旧样本权限与累计训练账不同推算法本性。小训练集对照另列。Ch29 已要求逐 checkpoint 看新目标和旧技能并保 replay 权限。 |
| [SynTra v1 T1](https://arxiv.org/html/2310.06827v1#S3.T1) | 取 QMSum 而非临床例：Orca 18.1/16.2/24.8%，Vicuna 31.4/35.7/56.9%，依次原模型、仅合成调连续 system、仅合成全参；另有 synth.+reference 人口。GPT-4 评分不作事实验证；仅报告。 |
| [Geometry of Truth v1 §4/F5/T2](https://arxiv.org/html/2310.06824v1#S5.T2) | cities+neg_cities 的 true→false −0.55/0.18/0.79 是判词 token 优势，不是外部真假准确率；LR/MM 步长 17/9 不匹配。已有 Ch5 的读出与受控干预边界。 |
| [JointNet v1 §4/T1](https://arxiv.org/html/2310.06347v1#S5.T1) | 零初始跨支不等冻结输入；RGB FID 16.15/14.15/14.38，保 Direct Extend 反侧、两支预算及无物理深度认证。仅报告。 |
| [LEGO v1 §3.3/T1/App.C.1](https://arxiv.org/html/2310.06389v1#S4) | 步内砖块不等减少时间步；DiT-S/2 与 LEGO-S-PR 为 33M/.4G/2.52 和 35M/.2G/2.09（参数/FLOPs/FID），不是单消融。C.1 才是同模型跳砖；Ch24 的 denoiser 与 solver 分责已有，不写墙钟结论。 |
| [ARC v1 §3/T5](https://arxiv.org/html/2310.06234v1#S4.T5) | 共享投影、按层重标定不等各层同 adapter；ViT-B/16 的 50/200 宽度为 73.4/71.4 与约 .13M/.36M；所测点不提供通用服务延迟。仅报告。 |
| [REVO-LION v1 §3/T5](https://arxiv.org/pdf/2310.06594v1#page=9) | SPLIT1 Q-Former 同 50%/464115 样本 S1/S2 为 175.13/172.82 (CIDEr)，原全量 175.49；70%/80% 194.70/177.16 及 SPLIT2 反侧不能写配额普适最优。矩阵与反复训练评价非免费。仅报告。 |
| [Lemur v1 §2/§4.1 T3](https://arxiv.org/html/2310.06830v1#S4.SS1) | 30.5→35.4、11.3→30.7 与 68.9→64.5、56.8→54.9 均来自 base；§3 的“续训与 SFT 构成整体”不能被读作该表合测。改为“表只比较 base 续训，SFT 独立评价；未隔离配比、语料来源或训练量”。不采用攻防环境。 |
| [PHD v1 §§3–6/T3](https://arxiv.org/html/2310.06498v1#S6.T3) | RV-EM 总体 F1/P/R 59.1/48.0/76.9，PHD-High 41.9/31.0/64.3；SelfCheck 的 97.4 recall 不能脱离 26.0 precision。模型复问不是独立外证。仅报告。 |
| [FTFT v1 T1/T4/A.1](https://arxiv.org/html/2310.06588v1#S5.T4) | 同 DeBERTaV3 Large 的 ERM/DM/FTFT 32/64/15.2（按最小参考模型的归一化训练计算，不是 PFLOP 实值或墙钟）；ELECTRA Small 参考 WANLI 62.09 低于随机 65.31。保域内/域外反向与两段费用。仅报告。 |
| [Repeating Text v1 §3.2/§§5–6/F4](https://arxiv.org/html/2310.06408v1#S5.F4) | GPT-2 Small 是通过微调从 BPE 转为词级，非只换运行 tokenizer。留出拟合 40.4% 与非重复 PPL 逾 40%、约 15% 是不同轴。100 人/五刺激，不能证明人脑同机制或长窗口收益；建议正文明确发生过微调。 |
| [OptiMUS v1 §5/F5–6](https://arxiv.org/html/2310.06116v1#S5.F5) | 正文应注明完整配置的测试经专家修订，对每题多个改写分别尝试，“至少一个解出”才算题成功；67% 是相对朴素提示在作者完整组合中的结果，不是 Autotests 独立收益/同费用/自主部署。GPT-3.5 的纯自动测试反退保留。 |
| [CDF v1 §3/T1–2](https://arxiv.org/html/2310.06450v1#S4.T2) | 4.10 对 3.82，dialogue 同 3.99；人评 CDF-RLHF vs RLHF-Prefer 的 +30.0pp 仅 **摘要任务**，QA +9.0、对话 +4.0，表列平均 +13.8pp，平均胜/和/负 29.7/54.5/15.9。正文把“摘要”改成“摘要任务（非整体）”；不采桶分配的独立因果或普遍安全。 |
| [CodeFuse-13B v1 T4](https://arxiv.org/html/2310.06266v1#S4.T4) | 同家族并列 Python 24.83→37.10、JS 19.62→31.71、C++ 22.08→19.51；仅采用九月旧 README 未有的并列反侧，不重计权重及旧 Python 度量。 |

## 唯一需要协调的实质 Books 差额

`TRAIN-RLHF` → [Ch31「目标扩展：奖励对象、参考分布与多样性」](../../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)。实读其中 Best-of-N/InfAlign → BOND 及其恢复路径、后方“目标与 target-distribution 适配”和 reverse-KL 小节左右。现有段落已定分位/候选预算和训练 vs 在线费用，且有同题 500×16 的其它测量与独立 diversity gate；没有并列说明“同一题多次生成的输出差异”与“每题只取一次的全输入池差异”不能替代。两者也都不是有效解的数目。Ch66 有分项评测和聚合边界，不另立第二 owner。本条不是为补一篇历史论文，而是新增上线回归要固定和各自记录的人口。

建议一处窄段，在 Ch31 已有行为优化的域迁移对照之后、one-way trust-region 段之前。只保同题重复采样 vs 异题各取一份（输入人口混合），相同 prompt/采样长度/成本与 lexical、embedding、NLI 等尺子的边界，主摘要对照的条件退化可被跨题集合掩盖，Bo16 保留完整生成及评分费；以固定输入/版本的两份测量选择回退原 SFT 或有限在线重排，不从该实验获普遍塌缩、真实偏好或同费用保证。建议唯一标识 `SF-2023-ARXIV-2310-06452`，未写、未取得 Books 写锁，非 PRE/POST 通过。主对话需明示保留仅报告或协调独立写者与 PRE/POST；不要求为其他 19 项写书。

## 代表排除与新旧版

- 实读代表排除五项，覆盖观点（[RLHF 观点 v1](https://arxiv.org/abs/2310.06147v1)，不能拿“三个解释”代配对数据）、不在主线（[iTransformer v1](https://arxiv.org/abs/2310.06625v1)，数值预测两轴）、有限检索（[Topic-DPR v1 PDF T1](https://arxiv.org/pdf/2310.06626v1#page=7)，固定 BERT-base 时 MRR@100 91.82/90.29→93.01/91.16，未测 reader）、有限生成评估（[LVLM v1 §4](https://arxiv.org/html/2310.06311v1#S4)，微调有小 CLIPScore 0.3010→0.3032，但编辑仅图例、同类评价/停机不独立；不写成整篇无量化）；以及去重（[C-VQA 会务议程](https://wvlar.github.io/iccv23/)＋[CVF 旧 PDF T1](https://openaccess.thecvf.com/content/ICCV2023W/VLAR/papers/Zhang_What_If_the_TV_Was_Off_Examining_Counterfactual_Reasoning_Abilities_ICCVW_2023_paper.pdf#page=4)，实取旧 VisProg 40.0→43.0/40.8→18.6/73.6→31.1 和 ViperGPT 80.6/31.6/27.6，核心句不属本窗新增）。PaRO/Motion Memory 另属时间/载荷，见上；受限类维持范围性隔离。未重读作者其余非高信号排除或全 DataCite/OAI 宽表。
- 重点相邻版：DatasetDM v2 T4 的 84.3→85.4 是同 v2、10.6k 真标注配 0/40k 合成；v1 对全量真样本规模的印式不同（11.5k），不能当跨版同预算。Reflexion v4 App.A/T4 新弱模型 8 trials 的 pass@1 同为 .26，T5 是 100 个 HotPotQA；不是旧主体再入。CLIP 微调 2211.09359v2 T4 是 Titan-X、H/14：冻结后有动量仍 10.1 GB，7.6 GB 的行还撤 momentum，AdamW OOM，不把差额归冻结。Compress Then Prompt v2 的 3-bit LLaMA-7B/PTB 0/25/50/75 soft token 是 15.74/9.26/8.61/8.17，含 prefix 费用；旧版已有组合而非方法新发。
- 进一步独立抽检：Directional Stimulus v4 的 text-davinci-002 两组算术刺激 T2 在 v3 未见，不搬摘要任务；Debate v2 T7 的 GPT-4 29.0/7.0 是 Model-first/User-first 失败率，v1 未见该表；SDDR v2 T1/T2/S2 的 70.96→75.50 是 growing memory 20/class、ImageNet-Subset 25 增量、三 run，v1 未见 75.50；MTDiff v2 App.E T4 实见动态误差/数据距离不是同指标，v1 HTML 本轮不可取，不把 v2 行当已独立证实首次出现；HaELM v2/v3 T1 的人注评价可复点同数，v3 新显式仓链接不证同日仓工件。上述差额只在得到同期确版公告或该**具体结果**的带日期载荷时重开；不靠 OAI、v1 DOI 或后稿给 Replace 定日。其余版对保留 [作者具名界限](DISCOVERY.md#替换事件恢复)，本次不是 17 对的第二次全稿 diff。

## 机构可复用回执

- **Qwen：** 实取 HF 现存 main 四仓时间切片（30/30/33/50 条返回，均跨过目标窗）；每仓恰一条。北京时间 10-11 15:28:37 [Qwen-7B](https://huggingface.co/Qwen/Qwen-7B/commit/c9bdb955021a80ae26fa6978891996dbe4951d8d) 与 15:28:30 [Qwen-14B](https://huggingface.co/Qwen/Qwen-14B/commit/5eda9482e32a8ea7ed2dc47178f3b491eb207939) 的两个 JSON 只改格式；23:34:55 [Qwen-VL](https://huggingface.co/Qwen/Qwen-VL/commit/59ab7f511461b6ea656369c43eb6732756c2b633) 与 23:36:43 [Qwen-VL-Chat](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/e71876524333aa79e65b19c557c639175552e689) 同一 `modeling_qwen.py` diff：dropout 结果在写入图像 embedding 前增加 `.clone()`。未见权重、训练配方或评测差量，不能由 patch 推故障/净收益/首次公开；四条均不入候选。已恢复这四仓的实际改动，不再请求它们；仍缺历史官方发布索引或其它有日期与技术载荷的制品。
- **Seed：** [官方论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)（`x-tt-locale: US`）实回状态 0，2023 筛选 total=11、has_more=false，`ArticleMeta.PublishDate` 最近邻为 09-09、10-20，10-11 无条目。仅该**今天仍可查询**的论文目录切片非 2023-10 的全量公告，不填其它研究/产品发布；仅同期正文/目录补齐。
- **Anthropic / Meta：** 对已具名两个 10-12 [Anthropic](https://web.archive.org/web/20231012153844id_/https://www.anthropic.com/research) / [Meta AI](https://web.archive.org/web/20231012183500id_/https://ai.meta.com/research/) 回放各实试超时、0 bytes，不能改记已读；只接受能实际定位北京 10-11 的旧目录或标时技术原件。Meta 联合作者 RLHF 与 arXiv 同一候选；Google 当前 Step-Back 卡只作同族路由，两者不承诺机构完备。
- DeepSeek-Coder、MoonshotAI-Cookbook、CogVLM、ChatGLM2-6B、PaddlePaddle/ERNIE 的 GitHub API `/commits` UTC 10-10 16:00:00～10-11 15:59:59 窗口实试仍全部限流；与作者旧 HTML 限流合并，不推断仓在该窗为空。OpenAI、Google、这些仓所属机构与 MiniMax 的具名检查和精确重开点见[原停点](DISCOVERY.md#机构来源与可恢复材料)；不把当代主页、超时或元数据当历史空榜。MiMo 不适用范围只到该来源；混元暂停，未查询。
