# 2023-06-23 Daily 后批准入、证据与来源独立复核

- 复核者：Codex `01a29bc9-62d7-70f3-a6b1-fe7ffaa97261`，非 McClintock。实际复核日 2026-12-22（北京时间）。对应 [§2](../../23/README.md#2-来源覆盖)、[§3](../../23/README.md#3-候选与判断)、[§4](../../23/README.md#4-证据与知识整合) 与 [DISCOVERY](DISCOVERY.md)。只在本日 `_sources` 写复核，不改作者正文、验证状态或 Books。
- 结果：后批 14/14 的日期、身份和准入/低分关闭路由可维持；12 项现稿证据通过（含 #217 按合同关闭），#179、#397 两项需修订证据表述后定点读回。首批不重做，[原回执](FIRST_BATCH_INDEPENDENT_REVIEW.md)的 #95 仅核作者修正，已通过。合计现稿 24/26 的证据或关闭判断可复用，尚非整日通过。Books PRE/POST 和终稿收口归父线程。

## 需作者修正

1. **#179 跨域迁移引用了错误的表，也容易让读者误认为是单开关消融。** [精确 v1](https://arxiv.org/pdf/2306.12205v1) 的 Tables 1–4 对比 scratch、不同预训骨干和汇总；预训输入 embedding 与重置输入的直接证据位置是 §4.5 / Table 8 / Fig. 2。它是作者自己的 GPT-2 和引用工作 [10] 的 GPT-2 结果对比（CIFAR10-LRA 62.0% 对 21.0%），接口还分别使用原词嵌入读取整数和新的输入层读取 patch，故不能把差额独归「初始权重」。保留「应把输入编码/初始化单列验收」和 5 分，不改候选日期，不引用无关领域结果。作者修正后只重核这条。
2. **#397 把 v2 已有对象实验误列为 v3 新增。** [v2](https://arxiv.org/pdf/2303.07345v2) 的 §5.3、Table 2、Fig. 8 已有 Imagenette 对象类别、非目标退化和擦除不全；[v3](https://arxiv.org/pdf/2303.07345v3) 保留同一 Table 2，实质增量是新 §5.4 的跨强度目标抑制与非目标分类退化证据，原 limitations 后移至 §5.5。§4 应分开既有对象结果和本窗新增对照，不因释义错误撤掉 important revision。仅用此结果说明需独立核目标残留、非目标退步与发布约束，不采用攻击/规避或重现步骤，也不签 Books 覆盖。

**#95 回读通过。** 父线程已转达首批问题；作者修正版现在明确写 8×A100、FP16 PyTorch AMP、SuperGLUE RTE、epochs 1–5、两组实际秒数和相对 FP16 用时降幅，另保留小形状反退。重核 [Appendix C.4 / Table 3](https://arxiv.org/pdf/2306.11987v1) 的单位及分母通过，RTX 3090 算子 2.2 倍没有混入，也不把墙钟推成等质量训练加速。首批其余 11 项沿用原回执。

## 版本、日期与后批逐项证据

窗口仍是北京时间 2023-06-22，UTC `[2023-06-21T16:00Z,2023-06-22T16:00Z)`。复用已对读的原榜指纹，重新把后批映射至同一 [CS 原榜](https://web.archive.org/web/20230622014621id_/https://arxiv.org/list/cs/new) 的 New/Cross/Replacement 段；只取同窗主题相关材料，不把 493 行变成逐项重审。12 项 v1（含跨列 #255）在原榜与[同窗 arXiv DataCite 原件](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-21T16%3A00%3A00.000Z+TO+2023-06-22T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)匹配，登记范围 06-22 01:02:55Z–01:16:20Z，只作交叉佐证。两个 Replace 用榜位与 arXiv 精确版史：#358 v2 提交 06-21 12:35:16Z，#397 v3 为 06-21 01:51:17Z；不以 DOI 登记推断修订，也不把提交钟当公开钟。

| 后批对象 | 独立证据或关闭判断 |
| --- | --- |
| #8 [DP-SSGD v1](https://arxiv.org/pdf/2306.11754v1) | §§3–6、Table 1：预剪和更新时丢弃坐标不是 DP-SGD 的范数裁剪，也不因少更新而自动更私密。固定所报 ε=1，ImageNet/ResNet-50 从头训五次均值 6.78 对 6.09；公共 ImageNet 预训再做私有 CIFAR-100 时，联合 67.74 低于只预剪 68.64。支持固定预算下的受限反例，不挪用到其它隐私预算或数据。 |
| #60 [Deep Fusion v1](https://arxiv.org/pdf/2306.11903v1) | §4.3/Table 4：TPU v3 4×4，基线 T5-Medium 1M 步 39.2h；self-fusion 是 500k 小模型 8h 加 500k 大模型 21.9h，合 29.9h；两份小模型的 fusion-prop 为 37.9h。确认包含小模型制备，不能称三组同一模型、同计算量、同训练拓扑的独立因果对照。[现机构页](https://research.google/pubs/deep-fusion-efficient-network-training-via-pre-trained-initializations/)作者表与版次已不同，不用正式版回填或重计。 |
| #75 [Code LM v1](https://arxiv.org/pdf/2306.11943v1) | §§3–4/Table 1：测掩码运算符与表示距离，保义 block swap 通过人工审和副作用过滤；GraphCodeBERT 87.97/68.34/65.19 分别是原文、变换后、两侧都对。机制反证是词面和代码等价应拆验，不是执行安全或验证器正确性。 |
| #128 [LaDID v1](https://arxiv.org/pdf/2306.12077v1) | §§3/6.1–6.2/Table 1/Fig. 6：固定实例读口与共享时空转移分工；无 attention 的消融退化，换质量/长度或移柱等新系统仍需少样本微调。小数据不是零样本；不把这些参数干预混称真机动作控制，复杂过程长期预测仍受限。 |
| #169 [Feature Interactions v1](https://arxiv.org/pdf/2306.12181v1) | §§3–7/Tables 1–3：以已知语法关系检验二阶归因及 token removal baseline，Identity、Dyck 与真实依存句法不能交换评价。ARR 不认证实际内部算法；组合搜索开销限制长度。 |
| #171 [DDS v1](https://arxiv.org/pdf/2306.12185v1) | §§III–VI/Table I/Fig. 6：DAG 划分与服务器资源竞争共定策略；5–100 客户端模拟中的 ~1.25× 是对 DADS 的整体时延比较，不是实际 GPU 生产吞吐。整体含本地、网络和服务端，选买更多资源与平均延迟不等公平/尾延保证。 |
| #177 [Opening the Black Box v1](https://arxiv.org/pdf/2306.12198v1) | Table 1 只解冻第 10 vs 第 12 层，modified ListOps 86.1 vs 80.8，但全量 95.1；Tables 2–3 的长度外推另用 fully fine-tuned 模型且最长段明显退。二维 Tic-Tac-Toe 没有同样明确的图样，不能把层归因与外推当同一因果实验。独立于 #179。 |
| #179 [Cross-Domain v1](https://arxiv.org/pdf/2306.12205v1) | Tables 1–4 和 §4.5/Table 8 是两类证据；需要按上文修正 §4 链接和控制边界，当前不签证据块通过。 |
| #192 [PatchMix v1](https://arxiv.org/pdf/2306.12243v1) | §3、Tables 5–7 以来源 patch 份额生成软关系目标，测试普通 mix 与逐损失移除。保持 natural↔natural；CIFAR-100 kNN 三来源 75.4、四来源 70.9，不能推出混合越多语义越好或一般跨模态充分性。 |
| #198 [PuzzleQA v1](https://arxiv.org/pdf/2306.12255v1) | §§2–4/Fig. 2：50.2% 是 GPT-3.5 放宽匹配的解题分，不是生成良率。生成部分从五示例构造提示后，先以自解一致性、再人工验规则符合，即使规则闭合也可能平凡。训练重叠无法排除；适用为条件验证反例。 |
| #217 [IPA v1](https://arxiv.org/pdf/2306.12317v1) | §5/Table 1：WikiText-103 的近似参数量下，短序列 m=100 loss 4.38/4.45，但 m=500 为 3.89/3.90、每迭代时间近同；未有训练总预算/任务扩展证据支持默认替代。4 分关闭恰当，不以此声称结构毫无贡献。 |
| #255 [音频频率归一化 v1](https://arxiv.org/pdf/2306.11764v1) | CS Cross 非首次充分依据；[同窗 eess](https://web.archive.org/web/20230622011825id_/https://arxiv.org/list/eess/new) New #2、[上一 eess 主榜](https://web.archive.org/web/20230621154849id_/https://arxiv.org/list/eess/new) 无同条。§§III–V/Fig. 3/Tables II–III：输入 SFC λ=0.9 在未见设备 61.50 vs 43.35、设备 A 73.84 vs 82.22，换来迁移而非所有组提升；probe 只读可辨识的统计，不证唯一因果轴。 |
| #358 [Peekaboo v2](https://export.arxiv.org/pdf/2211.13224v2) | 从 export 实取完整 v1/v2。v1 §6/Table 1 的裁改 RefCOCO-C 不与 v2 §4/Table 1 的 RefCOCO 合并；深度版还调用 MiDaS。v2 同表 .204 mIoU 高于 GroupViT .112、低于 LSeg .235，VOC-C 数值另验；每图 200 次更新和伪前景反例足以否定免费或稳健外推。重要修订证据通过，不重评家族。 |
| #397 [ESD v3](https://arxiv.org/pdf/2303.07345v3) | 日期与 important revision 成立。v2 已有 §5.3，v3 新调强度的代价见新 §5.4；现稿归因范围照上面更正，待点验。只签非目标退步与不发安全证书的边界，不核 Books PRE/POST。 |

## 排除和来源核验

- **已知纠错/修订信号。** [#388 v2](https://arxiv.org/pdf/2302.08703v2) 对 [v1](https://arxiv.org/pdf/2302.08703v1) 的有效 AST 前提仍在，实测不可解析例低于 0.1% 是特定测试人口的说明，不能读成无效样本上仍有覆盖或无条件保证。[#465 v3](https://arxiv.org/pdf/2306.09633v3) 对 v2 的摘要和 Fig. 3 引述把另一研究的 5 个 TPU blocks 改为 4，本文另列的 20 个 blocks 没改，不是重新测试 serving。[#480 v2](https://arxiv.org/pdf/2306.10968v2) 将 §4.4.2 English 总分 34.49 对齐原 v1 Table 4 的 35.31，并非新增跑分。确认这三项不重计贡献。
- **普通排除抽 6 条。** 阅读 [#52](https://arxiv.org/abs/2306.11885v1) 的 MDP 热力学建模、[#63](https://arxiv.org/abs/2306.11913v1) 的联邦通信/DP 问题和 [#70](https://arxiv.org/abs/2306.11932v1) 的 Polis 小试；三者各有局部贡献，但前两者没有本项目采用的生成或分布式训练接口，后者的截断/漏主题观察依赖指定 Claude 与 pilot，没证明通用聚合机制。[#151](https://arxiv.org/abs/2306.12141v1) Table 4 的随机/文本和图像压缩不是模型 checkpoint；[#191](https://arxiv.org/abs/2306.12241v1) 是多来源驾驶日志重放、格式适配与仿真评估，不等 learned world model 或真实驾驶验收；[#239](https://arxiv.org/abs/2306.12387v1) 的进一步遮盖训练是指定 Minecraft grounder，不证明可迁移执行/状态接口。首批 #7/#154 的安全和反证见前回执；#154 仍建议日级决策人定点裁决是否保为人机协作诊断的低分或标准候选，不按「必须全自动」排除。未穷读其余领域及普通修订，不宣称全条目覆盖。
- **同物不重计。** #274 在 eess New #12；[出版社 DOI](https://doi.org/10.1109/ICASSP49357.2023.10095084) 与 [Crossref](https://api.crossref.org/works/10.1109/ICASSP49357.2023.10095084) 的 06-04 `published` 早于 06-22，不能用 05-05 `created` 作为公开钟。[Google 06-22 SoundStorm 博文](https://research.google/blog/soundstorm-efficient-parallel-audio-generation/)未改变[五月 v1](https://arxiv.org/abs/2305.09636v1)的并行声码/对话命题。07 月等后来正式版不回填。
- **日源可证范围。** OpenAI RSS 实解析 1,487 项、06-13/28 夹界；只签该 RSS。Anthropic 历史 News 精确 CDX 空，不能写为全源零；#70 确有 Anthropic 合作者，建议 §2 该行补原榜已核 pilot 且排除的事实，不用项目日冒充官网发文日。Google 月页核 SoundStorm、当前 DeepMind 不签历史覆盖；#60 仍为一个家族。Qwen 的 [08-03 项目公布记录](https://github.com/QwenLM/Qwen#news)仅支持本具名开放项目线；DeepSeek Coder、Kimi 平台 Blog、MiMo 后设证据也不能支持这些机构当期没有其它技术产出。Z.ai/百度/MiniMax 按作者的有界分支/页面处置保缺口，不重抓各机构全站；混元未访问。
- **补到的 FAIR 原件。** [首页同窗 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2F&from=20230621160000&to=20230622155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&output=json)实列 8 条。实开 [06-21 17:45:09Z](https://web.archive.org/web/20230621174509id_/https://research.facebook.com/)、[06-22 02:38:58Z](https://web.archive.org/web/20230622023858id_/https://research.facebook.com/)、[06-22 10:12:12Z](https://web.archive.org/web/20230622101212id_/https://research.facebook.com/) 首/中/末，回放时间匹配，均为同序六张策展卡。机构 `publications/` 精确键空。请作者将 Meta 行的泛称「缺同期快照」收窄为「已核同期策展首页，仍缺完整可裁日出版目录」，保受阻，不据策展静态断言零发布。
- **补到的 Seed 停点。** [英文论文目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&order_desc=true&page_token=0&count=10)显式 `x-tt-locale: US`，0/10 两页 10+1、空终 token，06-13 ID 15 / 08-28 ID 29 夹界；同年英文博客为空。`/en/public_papers` 同窗精确 CDX 空。[旧年查询](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)解压后 `total=12` 但仅同一 11 个 ID、无续页。请作者将 §2/§5 加入实际停点，只有可列缺失第 12 项且可裁日的作者书目/原件才重开；不能以年筛无日期当组内绝无遗漏。
- **按需与表外。** OpenReview 只读作者登记的确版关联；后续会议稿未被用作当时证据。实际开 [Inflection-1 memo](https://web.archive.org/web/20230622173107id_/https://inflection.ai/assets/Inflection-1.pdf)：封面 06-22，回放已为北京时间 06-23；p.2 的 compute 类别混有估算，p.3 的 TriviaQA 分割另列，未指令调/未 RLHF 的 leaderboard 不提供新架构或同预算因果对照。维持排除，不追无关首发时分秒。

交接给父线程：请转作者修 #179/#397，并吸收到期来源的三处增证（Anthropic 已核排除、FAIR 旧首页、Seed 尾页差项）。收口前让作者正文区分仍可执行的更正与隔离的终态缺口；未核 Books、未写入任何共享文件、未签日报通过。
