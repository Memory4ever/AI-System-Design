# 2023-07-28：首批非作者准入校准

复核者：07-25 报告作者，非 07-28 报告作者。结论：六项首批准入通过，保留下列确版限定与反证；不签全日来源、证据、Books 或 §6。

从存于 `/tmp/asd-0725-29-historical/28` 的八份原始 HTML 分别提取公告段标题和裸 ID，核北京时间 2023-07-27（UTC 07-26 16:00 含至 07-27 16:00 不含）。三份 CS 都是 Thu 27 Jul，264/26/151，首 `2307.13698`、末 `2307.13617`，ID 顺序指纹同为 `f105d281a0b18e5409f073ebb9ce664f53f9437dde61392c14962ee022f0556c`；六项都在 [CS New 同期原榜](https://web.archive.org/web/20230727004725id_/https://arxiv.org/list/cs/new)，不是 Cross 或 Replacement。三份 [eess](https://web.archive.org/web/20230727011901id_/https://arxiv.org/list/eess/new) 各 20/24/21、末 `2307.12171`；两份 [stat](https://web.archive.org/web/20230727013107id_/https://arxiv.org/list/stat/new) 各 17/11/21、末 `2307.13364`；序列指纹分别同 Discovery。只核当窗复对与指定条目，不把可读取宽榜当作主题完成。

| 原榜与精确证据 | 要保留的反证和准入判定 |
| --- | --- |
| #17 [Composite Diffusion v1 §§3.2–3.4、Fig.6–8、§4 Table 1](https://arxiv.org/pdf/2307.13720v1#page=8) | 2+2+2=6。两条协调分支都从初步合成 latent 出发，但全局提示一路无需每步再合成，分区条件一路每步合成。更长的独立生成使掩膜锚定更强也更像拼贴。Table 1 自动融合与和谐度列越低越好，作者 7404 对纯文生图 6903、串行 inpaint 725，**自动指标未改善**，不可由人偏好排序反签；三者条件权限与去噪费用也不同。 |
| #58 [MAEA v1 §3–5、Fig.2/4](https://arxiv.org/pdf/2307.13850v1#page=3) | 2+1+2=5。预测类别上的 grad×activation 取自倒数第二个融合层，按模态 L2 汇总，作者故意不除维数；维度、分配与归因幅度不是单位模态贡献。100 条 validation-seen 训练后轨迹，对随机初始化每种策略 5 seeds、每 seed 10 条不是对齐的因果对照。Fig.4 类别正确、交互 mask 重叠小，是定性的局部诊断反例。 |
| #76 [LP-FL v1 §3.3 Alg.1、§4 Table 1](https://arxiv.org/pdf/2307.13896v1#page=7) | 2+2+2=6。LoRA 是交换对象；客户端用已经同步的全局版本给本地样本打软标签，Eq.5 还用验证表现给描述权重。336M BERT-Large、rank 8、五轮；IMDB 1% 标签中央 .850，2/5/10 客户为 .858/.840/.822。结论限这些文本分类切片，不是生成 LLM 结果、差分隐私或实测网络净收益。 |
| #111 [Diffusion/OOD v1 §3 Table 4、§4 Table 6](https://arxiv.org/pdf/2307.13949v1#page=4) | 2+1+2=5。Multi30K 重建中 SST2→72.5% 重合/loss .155，IMDB→99.2%/.75；原表分母不是分类准确率。长度与训练集选择有关，不由两列隔离纯长度因果；Table 6 的 AUROC/FAR95 是固定时点条件下的检测，不是把 OOD 重建做好。 |
| #126 [Negation-aware Evaluation v1 Table 2、Fig.4](https://arxiv.org/pdf/2307.13989v1#page=5) | 2+2+2=6。DEMETR critical-negation 的 .15→.93 是 BLEURT→NegBLEURT 灵敏度比，不是准确率；MTEB 43.10→36.12 和全任务均值 58.78→57.16 是 MPNet→NegMPNet，不是同一模型上唯一失效证据。仍可采用“专项评价和通用检索须分开回归”，不签其余任务普遍不退。 |
| #144 [One-layer Low-rank Attention v1 Thm.1–2、Cor.1–2、Prop.1](https://arxiv.org/pdf/2307.14023v1#page=7) | 2+1+3=6。无位置分支的一头 softmax 构造中 Q/K/V 各 rank 1，有限样本须 tokenwise 分离且同序列不重复；可训练位置放宽后者，不撤分离条件。Prop.1 固定长度/维度，紧域上的连续置换等变目标、前后两个 FFN、有限 `p` 的积分 `L^p` 误差；不是逐点/一致逼近、可优化性或一般模型只需一层。 |

代表排除：#77/#109 标题明确是特定病变或病理任务，不扩大到正文方法；#161 从题名即见攻击属性，不读取机制；#175 完整同期题摘为应用导向综述，新增 taxonomy 不提供可反查的设计对照或评价反证。未检查未分配候选、替换版差、机构进展及 Books owner。
