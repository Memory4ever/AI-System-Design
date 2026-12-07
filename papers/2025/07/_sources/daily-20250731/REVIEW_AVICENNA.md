# 2025-07-31 非作者复核：尾七 Evidence 与 Coverage

复核人 Avicenna；作者 Popper。只处理 2025-07-30 BJT，[当前日报](../../31/README.md)。重读合同与当日交接；复用已签日期/准入与 [MemShare 实际 POST](MEMSHARE_POST_20261123.md)，不重签 Books 正文。**尾七标准证据和 Books 判断通过；整日未签。**

## 尾七：实读 v1 的主证、反侧与 Books

| 固定 v1 | 独立证据和适用边界 | 实读 Books 与决定 |
| --- | --- | --- |
| #272 [TriangleMix §2.4、表 3、5、6](21526v1.html#S2.SS4) | 浅层 dense、深层保首/近邻和尾部全历史；梯度以首答 token 定义，不是所有行为证明。128K 的 750→49 ms 是一层核；34.5→23.4 s 是同模型整段 TTFT，32K 为 4.1→3.6 s；RULER 128K 为 78.1/77.5/39.0（dense/混合/全层三角）。浅层全算、不能签线性 prefill 或无损。 | [Ch43](../../../../../books/part-05-inference-system/43-prefill.md#L281) 实段将注意力裁剪误差、掩码发现和全段开销分开；保此固定层位的量化对照，仅报告。 |
| #264 [World Model §3.3、§4、B.1](21513v1.html#S3.SS3) | 输入、输出的“简单读出”各限声明的函数类；完整因果要求输出经抽象因子化，部分仅保显式非恒定输出属性。Othello 单层末 token 干预会留下较早位置的信息通路，多层干预是旧结果，不是新基准或通用闭环能力。 | [Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#信息存在可读与被使用是三个不同命题) 有读出预算、只读输入对照和局部干预反侧；本篇的输出退化约束是形式化补充，仅报告，不迁 Ch25。 |
| #406 [RSD §§3.2、4.4，Tables 3–4](21844v1.html#S4.SS4) | 批内 teacher–student Pearson 跨相关逼近单位阵，不证明独立性。Swin-T→ResNet18 的 74.01/80.65/83.92 拆相关对齐和去相关；82.94→82.26、80.73→79.93 是可移除对齐的同维配对。训练投影丢弃不等训练免费，现设计限 1-D 表征，未验依赖空间特征的下游。 | [Ch29](../../../../../books/part-04-training-system/29-sft.md#L745) 有可比较读出和投影职责、行为验收；此视觉目标不改现行跨架构主张，仅报告。 |
| Cross #15／全榜 #520 [RAVEN §§2.3、4，Tables 1–3](21448v1.html#S4.T1) | 纯噪声单路 9.239 dB 高于组合 8.924；三干扰说话者 −10 dB 时，相对 AV-HuBERT 加 TalkNet 的 SI-SDR/ESTOI 升、PESQ 1.097→1.096；指标不能代听评。Apple M3 Max 上 28 ms/帧只属 VSRiW demo，120 ms 另为算法缓冲，不是组合端到端。交接中“CPU 单路”改称“M3 Max 单路”；正文已准确。 | [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2539) 有条件互补及任务分账；不同混音反侧仅报告，不取音色或身份能力。 |
| #194 [ProMemAssist §§4.5、5、6.1、7.1](21378v1.html#S6.SS1) | 12 名内部受试者、顺序平衡、同类感知；生成/时机解耦与带启发式 prompt 的整体基线比。32/130 对 31/332 是已发消息分母；编码机会 395 对 534，延后 31 不当已发送。175/182 秒未显著，无漏提醒真值或净费用证明。 | [Ch77](../../../../../books/part-07-agent/77-memory.md#从按需读取到选择性主动干预) 有清晰的维护/时机分责、沉默代价；已有覆盖，不用潜在认知态或小样本改章。 |
| #453 [MapAgent §§4.1–4.2、5.2–5.3，Table 3](21953v1.html#Sx5.T3) | GPT-4o 单应用三臂结果英 42.8/53.1/62.7、中文 32.0/43.3/55.3；没有仅记忆臂，只有在已加评审条件下才有第二个差额。表两资源列均升；与 Fig.3 及 §5.2 定义的时间/美元量级不宜拼接，不采用绝对值；未证测试隔离或跨应用。 | [Ch77](../../../../../books/part-07-agent/77-memory.md#先对齐当前环境目标与表示) 有现状/目标匹配、上下文注入非重放、额外检索和验证成本；已有覆盖。只核良性评价，不核工具执行或权限。 |
| #485 [UI-AGILE §§3.2–3.4、4.4、4.6，Table 2](22025v1.html#S4.T2) | 训练连续奖励/依标注裁图、真值框诊断、无真值多视图推理是三路。Table 2 同模型 44.0→48.7 和 OS-Atlas 18.9→33.1；31.6→56 明确是 UGround-V1-7B oracle，非该模型。去短想法的定位反侧属 3B，建议标明 Fig.3，不需借 AndroidControl Fig.4。A800 全套 30/35+4 分钟不等请求延迟。 | [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) 已将 oracle、自然观察及逐阶段分母分开；仅报告良性坐标定位切片。 |

## Coverage：可接受范围、强信号与抽样

- [官方回放](https://web.archive.org/web/20250730115052id_/https://arxiv.org/list/cs/new) 独立 HTTP 200，2,471,092 B，SHA-256 `563e8a1286dda7a73365fa71bcdba2f0d2d8262e56d85f6ac17e8f6f4f394`；页题 Wednesday, 30 July 2025，按三栏复算 505/52/279＝836 唯一；注册表主题分类含次分类为 402/38/218。109/8/50 是作者题名路由，不是逐篇动作数，未独立复刻该关键词词表。核 14 个榜位/版本组，不把当前网页、提交或会议标签代同日公告。RAVEN v1 提交 07-29 02:38:56 UTC，原回放 Cross 15，8 月后版无回填。
- 普通抽检：New #53 原题摘的 20 组提示与双小模型几何读数支持探索，未给区分单纯提示变化与行为使用的定向观察，不以模型小为排除理由；#260 是分类综述，无独立协议实验。Cross #5 量子实机 MNIST、#30 通用次序统计不支持本项目的主线执行/数据接口。Replacement #50（2410.12342v1/v2，异构蒸馏）、#142（2505.11864v2/v3，向量奖励理论）对读官方题摘和历史：本批摘要的主张已在旧版，不因录用标签或版本号重计；未声称逐式同一。复用首批 #7、#212 范围停点，不打开操作性安全或生物正文。
- 强信号：原榜 #123/#124/#210 官方撤回解释分别为因果不成立、复杂度指标关键缺陷、已有同核大重叠；核精确撤回标记，未采正文和较晚恢复稿。实看 SQuat 两幅原图，0.766 的 pre 改报 0.770、另增标准 0.770 臂，不授显著性；IRASim 四 checkpoint 的 0.99 与 P=0、K 1→50 的 0.637→0.418 反侧不能代实机。两版 15857 §3.2 与 v3 §9 是公式和增广对照，不能证明训练重跑或唯一因果。PEVLM 标签/聚合与配置澄清，VLA-Touch 两版 Tables 1–2 逐行相同、删限制不能签已解决；LAT 两版只核小于 10B 防御样本边界，不签攻击/扩尺度。三项有实质修订应在 §5 明写“不重复评分”，并链接当前已有定点差分；不是新增家族。
- 日频 14 行齐，接受 [§2/实际停止范围](../../31/README.md#2-来源覆盖) 的有界口径：OpenAI 两帧九篇标题/日期对一致，Intercom 7/30 是客户案例；Anthropic 两帧 74 个日期/slug 对一致，最新 Project Vend 6/27；DeepMind 当前窗后回放的 8/1→7/16 不等 Google Research 学术目录，Google Blog 7 月页最后是 7/29 RLM。Qwen GSPO→Qwen-Image 夹窗且 Coder-Flash 仓首提交 07-31 07:04:55 UTC；Kimi Blog 7/17→8/1，K2 投稿不冒充本日公告。DeepSeek API、ERNIE RSS（四实条，两 0001 模板项）、MiMo 报告卡、MiniMax News p6 均只认实际切片；Meta 7/30 信件与 MiniMax 7/30 Keynote/正文所见 Miami 都不提供新机制。
- Seed 另从[论文 CMS](https://seed.bytedance.com/api/get_article_list_v2?count=20&locale=en&publish_year=2025&page_token=0&article_type=1)和[博客 CMS](https://seed.bytedance.com/api/get_article_list_v2?count=20&locale=en&publish_year=2025&page_token=0&article_type=2)带 `x-tt-locale: US` 各取正式 API 首面，200、18 行、`has_more=true`、游标 20；非置顶日期行分别跨 Seed-Prover 07-31→信息论 CoT 07-10、Diffusion Preview 07-31→LiveInterpret 07-24（BJT）。已见行无 07-30 BJT，固定只签首面可见切片；Seed-Prover 官方页也显示 07-31，不把 CMS 当历史首发。未发现需新开按需来源的本窗正式批次/版本；后续会议标签只作去重。没有扫每周清单。
- 外部保留可隔离：Google Research 需 07-30 日期学术列表或具名原件；Meta FAIR、Z.ai Research、MiniMax Research/Agent Tech 的错年回放均不能替代当日技术目录；DeepSeek 需可正常访问的当期资料（不重试 429）；混元等明确授权解除。以上不给候选、Books 或无遗漏背书。无其他已确定能补的窗内具名原件；不扩大旁日、验证或注册表。

## DAY 前仍需实际独核

早七的日期/准入已签，但除 MemShare 的写后范围外没有非作者 Evidence：直接补 LeMix §§IV–VI/Fig.17 和共置、隔离的训练进度反侧（Ch63）；MemTool §3/4 Table 1、3-turn 分母和完成率（Ch78）；UserBench §3.3 / Tables 2–4 双分母与 active 反退（Ch66）；AGORA Table 2/Fig.6 监督人口和预算（Ch82）、Graph-R1 §4/Fig.5(a)/Table 3 组件删除及美元单位（Ch76）、RLSF Eq.1/Table 2 置信偏好与准确/ECE 反向案例（Ch31）。MemShare 不重做 POST；仅需独立核日报 §3 局部界及 §5 Tables 1–2 的离线吞吐、准确率反侧与 affected-token 分母。上述为普通可执行待办，不伪装成外部阻塞。尾七可复用此回执，复核后由主会话执行 DAY 和状态收尾。
