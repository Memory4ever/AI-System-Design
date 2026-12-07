# 2024-10-24 Daily arXiv 来源与候选筛查

## 公告、注册与版本角色

[官方 Wednesday, 23 October 2024 cs 原榜](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new)正文完整 2,389,302 bytes（SHA256 `fb3ff4f9916d8cbab6963614369554c7456fc3aad1e1d429e0584128c76e5794`），435 New、62 Cross、306 Replacement，803 个不同 arXiv ID。保留每个母榜位。采集 [CDX 10-22～10-26](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20241022&to=20241026&output=json&filter=statuscode%3A200) 的 402 条索引，以实际标题与全文判断目标公告。目标 digest `QEA6WXZRBDCMZZ4PMU3IBXMADSS4IFXU` 有 94 个记录，从 02:09:14Z 延续到 10-24T01:36:14Z。独立取 02:09 / 02:38 / 05:07 / 12:00 / 15:09 / 次日 00:58 六次具体原回放正文相同。现行目录、缓存抓取时间不能作为历史秒级公告时间。`cs.AI/CL/CV/DC/LG/RO` 及 `stat.ML` 的具日 CDX 分榜切片各空，按母榜及作者索引补检，未访问 Catchup。

[DataCite `arxiv.content` 注册查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-22T16%3A00%3A00Z+TO+2024-10-23T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&sort=name)按 UTC 的目标日半开区间取 976 / 0 / 0；与 New、Cross 交集为全数 435、62，无 Replacement。用原入口的更新时间关键词再核日与 00、01 小时，实际 1322、1274、349 个 DOI，三组 ID 并集 2888；与原榜相交分别 30、609、153。这些数据含当前行政更新等异质匹配，不等本日正文事件，不与 803 相加。[OAI cs 同 UTC 日](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-23&until=2024-10-23&set=cs) 有 528 个 record，根无 resumption token，datestamp 不等公告。注册切片补查原榜外 `stat.ML` 相关主题，无新增候选；标题线索碰到生物或一般 PDE 等范围外，同核不深追。

作者按题目、分类、摘要、版本前言、代码身份及主题筛 497 个 New/Cross（拒绝把大分类自动当作证据队列），定点 137 种身份中收 113 家族，含 N99/N118 一组同族，两份原文。除 N315 用精确 PDF，正本所列首次正文使用精确 v1 HTML。剩余 Replacement 以涉及表示、训练、推理、普通 Agent、模型评价的材料定点 57 个身份，而共同机制不变/一般主题不打开无关领域。完成 13 个重要修订，43 个比较后不作为候选，另 1 个据精确作者撤稿关闭。比较 `vN-1→vN`，仅采用新的配置、实证边界或反例，方程 OCR/归一字符串仅作定位，不能替代前后阅读。

## 首次候选位置与实际证据路径

正文 §3／§4 用论文自己的原件标题、精确版本和有界命题；下列索引便于对应原榜并分批独立复核。

| 位置 | 精确证据 | 受审范围 |
| --- | --- | --- |
| [N4](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item4) | [`2410.16283v1`](https://arxiv.org/html/2410.16283v1) | SQL 解释粒度与人工复核 |
| [N19](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item19) | [`2410.16309v1`](https://arxiv.org/html/2410.16309v1) | 把算法结构和参数搜索分开 |
| [N21](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item21) | [`2410.16314v1`](https://arxiv.org/html/2410.16314v1) | 用软投影表达激活方向的集合 |
| [N48](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item48) | [`2410.16400v1`](https://arxiv.org/html/2410.16400v1) | 感知工具与最终判断分工 |
| [N53](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item53) | [`2410.16410v1`](https://arxiv.org/html/2410.16410v1) | 词元边界不变时改用字节合成嵌入 |
| [N57](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item57) | [`2410.16418v1`](https://arxiv.org/html/2410.16418v1) | 并行提出笔划再缓解渲染重叠 |
| [N62](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item62) | [`2410.16429v1`](https://arxiv.org/html/2410.16429v1) | 显式保留自动形式化证明的状态与共享变量 |
| [N66](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item66) | [`2410.16438v1`](https://arxiv.org/html/2410.16438v1) | 从音频词元库监督纯视觉语音读取 |
| [N69](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item69) | [`2410.16443v1`](https://arxiv.org/html/2410.16443v1) | 把稀疏编码写进架构再复核解释评价 |
| [N71](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item71) | [`2410.16445v1`](https://arxiv.org/html/2410.16445v1) | 从少量演示得到动作前后件只是规划域提案 |
| [N75](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item75) | [`2410.16456v1`](https://arxiv.org/html/2410.16456v1) | 旅行计划的自然语言提取与约束验算分开 |
| [N80](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item80) | [`2410.16464v1`](https://arxiv.org/html/2410.16464v1) | 用封闭测试比较页面与结构化接口角色 |
| [N83](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item83) | [`2410.16472v1`](https://arxiv.org/html/2410.16472v1) | 文档编辑先定位结构再生成修改 |
| [N85](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item85) | [`2410.16476v1`](https://arxiv.org/html/2410.16476v1) | 权重插值时总体尖锐度仍弱于局部诊断 |
| [N87](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item87) | [`2410.16484v1`](https://arxiv.org/html/2410.16484v1) | 子网络候选用表示相似度提出并配对干预 |
| [N92](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item92) | [`2410.16491v1`](https://arxiv.org/html/2410.16491v1) | 区分对话生成的目标风格与模型能力 |
| [N95](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item95) | [`2410.16499v1`](https://arxiv.org/html/2410.16499v1) | 用图约束保存单图生成物体部件关系 |
| [N98](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item98) | [`2410.16502v1`](https://arxiv.org/html/2410.16502v1) | 成对区分形式推断和语境里可接受答案 |
| [N101](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item101) | [`2410.16505v1`](https://arxiv.org/html/2410.16505v1) | 把同音频的多种表达视作训练正对 |
| [N103](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item103) | [`2410.16509v1`](https://arxiv.org/html/2410.16509v1) | 学习错误 span 时保前缀路径边界 |
| [N104](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item104) | [`2410.16512v1`](https://arxiv.org/html/2410.16512v1) | 稠密视觉用途单独消融描述和掩码自蒸馏 |
| [N106](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item106) | [`2410.16516v1`](https://arxiv.org/html/2410.16516v1) | 遗忘流程将昂贵排序代理与实际删除结论分开 |
| [N117](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item117) | [`2410.16531v1`](https://arxiv.org/html/2410.16531v1) | 用有限合成 ICL 曲线区分先验和示范效率 |
| [N118](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item118) | [`2410.16533v1`](https://arxiv.org/html/2410.16533v1) | 条件姿态与动作序列还需各自测时序 |
| [N119](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item119) | [`2410.16534v1`](https://arxiv.org/html/2410.16534v1) | 以目标语料拟合冻结生成器的软提示 |
| [N122](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item122) | [`2410.16540v1`](https://arxiv.org/html/2410.16540v1) | 中间推理扰动与末答案错误分开验 |
| [N127](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item127) | [`2410.16546v1`](https://arxiv.org/html/2410.16546v1) | 有限线性系统区分状态滤波与一步预测 |
| [N136](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item136) | [`2410.16571v1`](https://arxiv.org/html/2410.16571v1) | 接触阶段提议与普通台架执行分开 |
| [N141](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item141) | [`2410.16586v1`](https://arxiv.org/html/2410.16586v1) | 偏好数据的正确性和难度需独立测量 |
| [N146](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item146) | [`2410.16597v1`](https://arxiv.org/html/2410.16597v1) | 把多步构图蒸馏与下游证据召回分开验 |
| [N154](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item154) | [`2410.16623v1`](https://arxiv.org/html/2410.16623v1) | 多形态动作依同任务模板仍保不同出口 |
| [N159](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item159) | [`2410.16632v1`](https://arxiv.org/html/2410.16632v1) | 动作平滑与长期成功率分开作为评价 |
| [N162](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item162) | [`2410.16638v1`](https://arxiv.org/html/2410.16638v1) | 监测内部变化仍须标定误报和预算 |
| [N163](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item163) | [`2410.16640v1`](https://arxiv.org/html/2410.16640v1) | 同语义换表面表达时自评还有一致性损失 |
| [N170](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item170) | [`2410.16655v1`](https://arxiv.org/html/2410.16655v1) | 普通修复搜索要同时计算运行内存与验证次数 |
| [N171](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item171) | [`2410.16657v1`](https://arxiv.org/html/2410.16657v1) | 分隔训练数据再核隐私代理与样本质量 |
| [N174](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item174) | [`2410.16663v1`](https://arxiv.org/html/2410.16663v1) | FlashAttention 移植要分别结算片上排程与设备通信 |
| [N175](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item175) | [`2410.16665v1`](https://arxiv.org/html/2410.16665v1) | 审核权重与生成的结构化特征分开验 |
| [N179](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item179) | [`2410.16670v1`](https://arxiv.org/html/2410.16670v1) | 经验选择条件与共享收益分开 |
| [N180](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item180) | [`2410.16672v1`](https://arxiv.org/html/2410.16672v1) | 隐私与公平的自评代理会有相反变化 |
| [N185](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item185) | [`2410.16682v1`](https://arxiv.org/html/2410.16682v1) | 训练失稳同时检查块线性输出与注意力 |
| [N195](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item195) | [`2410.16703v1`](https://arxiv.org/html/2410.16703v1) | 替换打分关系时保普通解码的对照 |
| [N198](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item198) | [`2410.16708v1`](https://arxiv.org/html/2410.16708v1) | 先分可归因事实再检索支持 |
| [N200](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item200) | [`2410.16710v1`](https://arxiv.org/html/2410.16710v1) | 选择样本组时连同梯度方向的重复计算 |
| [N202](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item202) | [`2410.16712v1`](https://arxiv.org/html/2410.16712v1) | 降噪后误差改善和分组差距需分别报 |
| [N203](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item203) | [`2410.16713v1`](https://arxiv.org/html/2410.16713v1) | 递归合成需区分留存量、配比和计算配额 |
| [N204](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item204) | [`2410.16714v1`](https://arxiv.org/html/2410.16714v1) | 偏好对策的末次迭代需要独立证明 |
| [N206](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item206) | [`2410.16719v1`](https://arxiv.org/html/2410.16719v1) | 同场景改变单个组合关系后再训练生成方 |
| [N210](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item210) | [`2410.16727v1`](https://arxiv.org/html/2410.16727v1) | 运动优化的扩散先验只负责给初值 |
| [N219](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item219) | [`2410.16739v1`](https://arxiv.org/html/2410.16739v1) | 有界随机控制的动作密度受坐标变换影响 |
| [N229](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item229) | [`2410.16770v1`](https://arxiv.org/html/2410.16770v1) | 场景结构、实体描述与可见身份分别交付 |
| [N230](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item230) | [`2410.16775v1`](https://arxiv.org/html/2410.16775v1) | 近期原对话与旧摘要各自占阅读预算 |
| [N235](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item235) | [`2410.16790v1`](https://arxiv.org/html/2410.16790v1) | 稀疏复杂奖励先做训练阶段分配 |
| [N236](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item236) | [`2410.16794v1`](https://arxiv.org/html/2410.16794v1) | 一步生成器的分布差可通过隐式 score 匹配训练 |
| [N238](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item238) | [`2410.16801v1`](https://arxiv.org/html/2410.16801v1) | LoRA 约束更新方向时保新任务容量 |
| [N244](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item244) | [`2410.16812v1`](https://arxiv.org/html/2410.16812v1) | 先测计划安排失败再测按计划操作 |
| [N247](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item247) | [`2410.16821v1`](https://arxiv.org/html/2410.16821v1) | 部分动力学只给策略更新提供代理 |
| [N249](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item249) | [`2410.16823v1`](https://arxiv.org/html/2410.16823v1) | 共用生成式检索时分别检验搜索和推荐负迁移 |
| [N253](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item253) | [`2410.16834v1`](https://arxiv.org/html/2410.16834v1) | 评价指标的相关性受分组与系数定义共同影响 |
| [N257](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item257) | [`2410.16843v1`](https://arxiv.org/html/2410.16843v1) | 用数据把外源证据与参数事实冲突单独测 |
| [N260](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item260) | [`2410.16848v1`](https://arxiv.org/html/2410.16848v1) | 长文评价加入高信息覆盖条件 |
| [N262](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item262) | [`2410.16853v1`](https://arxiv.org/html/2410.16853v1) | 视觉文本匹配先验证跨模态维度对应 |
| [N268](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item268) | [`2410.16871v1`](https://arxiv.org/html/2410.16871v1) | 误差反馈与归一化动量的收敛条件分开 |
| [N277](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item277) | [`2410.16892v1`](https://arxiv.org/html/2410.16892v1) | 多视角重建在父场景上共同修正 |
| [N279](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item279) | [`2410.16901v1`](https://arxiv.org/html/2410.16901v1) | 后验随机扰动保局部线性训练预测 |
| [N281](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item281) | [`2410.16910v1`](https://arxiv.org/html/2410.16910v1) | 层级聚类的编码和条件生成分开验 |
| [N282](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item282) | [`2410.16919v1`](https://arxiv.org/html/2410.16919v1) | 环境可迁移经验先作提议再在当前约束复核 |
| [N286](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item286) | [`2410.16926v1`](https://arxiv.org/html/2410.16926v1) | 量化方向和增益由不同组件消费 |
| [N290](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item290) | [`2410.16930v1`](https://arxiv.org/html/2410.16930v1) | 仅前向选出的参数仍需数学与对侧任务配对干预 |
| [N296](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item296) | [`2410.16942v1`](https://arxiv.org/html/2410.16942v1) | 扩散裁剪的层选择要和去噪时步绑定 |
| [N298](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item298) | [`2410.16946v1`](https://arxiv.org/html/2410.16946v1) | 普通代码任务的测试反馈可重提角色间消息 |
| [N310](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item310) | [`2410.16973v1`](https://arxiv.org/html/2410.16973v1) | 形式化规则的外推与同模板拟合分开验 |
| [N315](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item315) | [`2410.16981v1`](https://arxiv.org/pdf/2410.16981v1) | 动作加快时区分纠偏、位置和原示范时标 |
| [N317](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item317) | [`2410.16983v1`](https://arxiv.org/html/2410.16983v1) | 交互次序是多模态评测的一项自变量 |
| [N331](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item331) | [`2410.17018v1`](https://arxiv.org/html/2410.17018v1) | 预训练忘却需跟踪同一实体与上下文 |
| [N334](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item334) | [`2410.17021v1`](https://arxiv.org/html/2410.17021v1) | 多跳问答将检索与终止条件显式区分 |
| [N336](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item336) | [`2410.17032v1`](https://arxiv.org/html/2410.17032v1) | 审核评价中的标注群体分歧是实测变量 |
| [N338](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item338) | [`2410.17040v1`](https://arxiv.org/html/2410.17040v1) | 地方语言审核量尺需保标注和自动评分分布 |
| [N340](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item340) | [`2410.17043v1`](https://arxiv.org/html/2410.17043v1) | MoE 放置与 dispatch 顺序共享拥塞约束 |
| [N343](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item343) | [`2410.17050v1`](https://arxiv.org/html/2410.17050v1) | 遗忘训练保对照三类留存结果 |
| [N346](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item346) | [`2410.17055v1`](https://arxiv.org/html/2410.17055v1) | 偏好对采集可用信息量目标分配固定预算 |
| [N354](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item354) | [`2410.17078v1`](https://arxiv.org/html/2410.17078v1) | 链路流数的失衡与链路时钟分开观察 |
| [N355](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item355) | [`2410.17081v1`](https://arxiv.org/html/2410.17081v1) | 连续语音表示用条件生成恢复细节 |
| [N363](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item363) | [`2410.17098v1`](https://arxiv.org/html/2410.17098v1) | 给遮挡数据的差分隐私声明保同一邻接定义 |
| [N364](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item364) | [`2410.17099v1`](https://arxiv.org/html/2410.17099v1) | 标注聚合时明确人工和模型分别读到哪些答案 |
| [N369](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item369) | [`2410.17112v1`](https://arxiv.org/html/2410.17112v1) | 来源归属要按真正声明粒度评价 |
| [N374](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item374) | [`2410.17126v1`](https://arxiv.org/html/2410.17126v1) | 程序奖励的可验证结果和探索稳定性分开 |
| [N375](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item375) | [`2410.17127v1`](https://arxiv.org/html/2410.17127v1) | 本地重写、远端回答与本地整合是三个信任边界 |
| [N376](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item376) | [`2410.17131v1`](https://arxiv.org/html/2410.17131v1) | 自己产生的偏好对仍要独立验证 |
| [N384](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item384) | [`2410.17146v1`](https://arxiv.org/html/2410.17146v1) | 按深度调模型 patch 时保目标和非目标任务 |
| [N385](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item385) | [`2410.17149v1`](https://arxiv.org/html/2410.17149v1) | 视频源模型的帧级分割与整段识别分开 |
| [N386](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item386) | [`2410.17152v1`](https://arxiv.org/html/2410.17152v1) | 搜索相关性教师离线扩标签并保廉价在线学生 |
| [N390](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item390) | [`2410.17161v1`](https://arxiv.org/html/2410.17161v1) | 词表外符号可互换也要保绑定身份 |
| [N392](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item392) | [`2410.17170v1`](https://arxiv.org/html/2410.17170v1) | 用模型自身样本作后训练量化校准需保审阅对照 |
| [N396](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item396) | [`2410.17174v1`](https://arxiv.org/html/2410.17174v1) | 首 token 注意力与激活异常必须分别做针对性检查 |
| [N404](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item404) | [`2410.17193v1`](https://arxiv.org/html/2410.17193v1) | 合成小集所强调的区域需与数据代表性分别测量 |
| [N405](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item405) | [`2410.17194v1`](https://arxiv.org/html/2410.17194v1) | 知识编辑前后分别验证原关系几何与被改事实 |
| [N406](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item406) | [`2410.17195v1`](https://arxiv.org/html/2410.17195v1) | 规划前看后续候选时需要独立费用与校准对照 |
| [N407](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item407) | [`2410.17196v1`](https://arxiv.org/html/2410.17196v1) | 语音助手同时对齐输入人物条件与输出事实 |
| [N414](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item414) | [`2410.17215v1`](https://arxiv.org/html/2410.17215v1) | 预训练蒸馏先按整序列差分选语料 |
| [N423](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item423) | [`2410.17233v1`](https://arxiv.org/html/2410.17233v1) | 偏好示范支持的奖励候选仍需人和环境约束 |
| [N424](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item424) | [`2410.17234v1`](https://arxiv.org/html/2410.17234v1) | 拒答训练要按正确率与参与程度联合核验 |
| [N425](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item425) | [`2410.17236v1`](https://arxiv.org/html/2410.17236v1) | 个人偏好在封闭网页角色中是另一个评价输入 |
| [N426](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item426) | [`2410.17238v1`](https://arxiv.org/html/2410.17238v1) | 迭代 AutoML 需保存实验状态而非只留最高得分 |
| [N427](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item427) | [`2410.17242v1`](https://arxiv.org/html/2410.17242v1) | 新视角生成两种模型保不同的可复用场景表示 |
| [N428](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item428) | [`2410.17243v1`](https://arxiv.org/html/2410.17243v1) | 全批负例不变时用跨 rank LSE 合并分片 |
| [N429](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item429) | [`2410.17245v1`](https://arxiv.org/html/2410.17245v1) | 激活干预要用持出语境和额外效应验证 |
| [N430](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item430) | [`2410.17246v1`](https://arxiv.org/html/2410.17246v1) | 低分辨触觉用于局部接触反馈依然要核部署成本 |
| [N431](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item431) | [`2410.17247v1`](https://arxiv.org/html/2410.17247v1) | 视觉 token 随深度裁剪须保之前层的读写资格 |
| [N434](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item434) | [`2410.17250v1`](https://arxiv.org/html/2410.17250v1) | 语言迁移评价需要区分广泛和地方情境 |
| [N435](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item435) | [`2410.17251v1`](https://arxiv.org/html/2410.17251v1) | 旧 alt-text 先与图像证据重新校对再用于训练 |
| [C450](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item450) | [`2410.16377v1`](https://arxiv.org/html/2410.16377v1) | 多次生成覆盖率须把试次相关性与题目异质性分开 |
| [C463](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item463) | [`2410.16647v1`](https://arxiv.org/html/2410.16647v1) | 定制词检测把注册短语原型和测试阈值分开 |

N99 [Allo-AVA v1](https://arxiv.org/html/2410.16503v1) 的作者数据是 N118 同名称数据产品，N118 §4.1 明确复用。按家族同日并条；仅采用实际数据视图、标注与同步边界，不推广到人脸辨识或真实个体。

## 具名拒绝和范围抽样

- N6 的 SelfScore 来自模拟咨询任务、自动评判及单一构造，与人类劳动替代没有独立测量和配对。N11 主要是单底座答八语言的既有编程练习，语言数不能分离推理、标准库与题集设计，没有新的判分协议。N72 同英文本美国与 Ghana 问答提供特定地域的语义差异，采样/释义本地性没有改变通用系统测量机制。N287 招募报告只取群体观察作范围判断，场景不可外推，不用作就业筛选或个人推断。
- N45 在指定肖像下对受控 3DMM 做表情外推，未采用真实个体身份复制；N86/N187 现证据限另类通用机械控制/探索场景，缺本项目模型形成断面。N208 本地传感器协同重在所测 IoT 任务与感知硬件分派；N225 IMC 是一般硬件工作量协同，在标题、摘要内无可用 LLM 训练或解码条件。N90 记 GH200/National Research Platform 运行经验，没有可独立采用的模型系统机制对照。
- N49、N111、N132、C453、C473、C490 是简化模型、随机算法或 generalization 分析；无现有训练 owner 所需要的匹配大模型或训练状态下可验证差额。本次选 MPO 是明确指定策略目标/参考更新的论断，不把数学主题本身都收入。N152 聚焦通用日志分类异常评估，缺 AI 模型运行与调度状态机制。N272 实际是居民用能时间序列预测，不能按题名中的 Transformer 视作编译或训练工作；N319 是计算机图形学教学评估。
- N196 Genomator 的实证涉及遗传数据实验，按已暂停的生物方向只保身份范围；不追生成或筛选细节。N32 / R653 是具攻击目标的安全测试材料，不展开操作性方法；R717 是隐写内容，不因图生成架构扩读。外部主题只作范围判断。
- C471 是低资源 ASR 的特定 TTS 数据补齐，C486 针对社会声学特质分类，C487 是说话人验证域适配；均无大模型端的新增条件。C463 选入的具体边界为关键词作为独立 enrollment/test 原型受控测量，与说话人身份识别分开。
- 未逐个关闭 803 个条目中范围外的其余材料，读者可以从原榜位置复查主题负例。旧榜跨日源与 Hunyuan 整源 Stop 无权变更；拟由校验者按来源、主题以及高信号排除项抽样或扩查。

## Replacement 原对照与处置

| 原榜位置 | 精确旧版 → 新版 | 处置与依据 |
| --- | --- | --- |
| [R527](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item527) | [v3](https://arxiv.org/html/2308.02594v3) → [v4](https://arxiv.org/html/2308.02594v4) | 新旧同时已有 Highway、Mountain-Car、Cart-Pole 报警分数与剩余步骤口径；保同一台架的防御原结论，不从重排读出可靠性扩展。 |
| [R537](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item537) | [v4](https://arxiv.org/html/2311.13721v4) → [v5](https://arxiv.org/html/2311.13721v5) | 二进制任务已有层级 attention 与评测；正文重排中未取普通训练/系统新增，涉及逆向或攻防能力的分支排除。 |
| [R545](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item545) | [v1](https://arxiv.org/html/2312.12090v1) → [v2](https://arxiv.org/html/2312.12090v2) | 深入完成：凝视条件的人体动作预测增加同基线的输入控制，证据见正本 §4。 |
| [R551](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item551) | [v2](https://arxiv.org/html/2401.16635v2) → [v3](https://arxiv.org/html/2401.16635v3) | 已有奖励模型 ensemble 选择与胜率；小改表列输入和文字补充，本次未找到新增独立消融。 |
| [R563](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item563) | [v2](https://arxiv.org/pdf/2403.02246v2) → [v3](https://arxiv.org/html/2403.02246v3) | 旧 PDF 与新 HTML 均已有 FANTOM 与同一 persona 指标，原任务设置和社会认知限制未建立新机制；抽核替代表述与失效。 |
| [R567](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item567) | [v1](https://arxiv.org/html/2403.08213v1) → [v2](https://arxiv.org/html/2403.08213v2) | 归属预测方法与数据接口范围依旧是特定作者识别实验；隐私相关操作与身份推断不采用，未以更多文本重列旧机制。 |
| [R569](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item569) | [v1](https://arxiv.org/html/2404.01617v1) → [v2](https://arxiv.org/html/2404.01617v2) | 深入完成：以候选流失和保留轨迹检验 ABR 自动设计，证据见正本 §4。 |
| [R571](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item571) | [v1](https://arxiv.org/html/2404.04846v1) → [v2](https://arxiv.org/html/2404.04846v2) | 短差主要为措辞、同机制段说明；网络扩展/迁移精确实验未形成重要修订。 |
| [R575](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item575) | [v1](https://arxiv.org/html/2404.11216v1) → [v2](https://arxiv.org/html/2404.11216v2) | v1 已有 RAG/ICL 的位置 grid 及移去说明段的比较，新编号不是新实验。 |
| [R581](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item581) | [v3](https://arxiv.org/html/2404.18923v3) → [v4](https://arxiv.org/html/2404.18923v4) | 规范化长段与主评估内容相同；修订不是新语言评测。 |
| [R586](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item586) | [v1](https://arxiv.org/html/2405.10523v1) → [v2](https://arxiv.org/html/2405.10523v2) | 实验范围仍限少样本分类、校准与固定任务，差分多处既有对照重列，未采普遍可靠性新增。 |
| [R587](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item587) | [v1](https://arxiv.org/html/2405.11100v1) → [v2](https://arxiv.org/html/2405.11100v2) | 规范化长段及既存道德量尺相同；组间输出不是个人或模型普适结论。 |
| [R592](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item592) | [v1](https://arxiv.org/html/2405.15319v1) → [v2](https://arxiv.org/html/2405.15319v2) | 深入完成：模型增长新增 Samba 混合状态空间与瞬态检查，证据见正本 §4。 |
| [R593](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item593) | [v1](https://arxiv.org/html/2405.15330v1) → [v2](https://arxiv.org/html/2405.15330v2) | 深入完成：扩散条件消融新增具名参考图分支，证据见正本 §4。 |
| [R594](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item594) | [v1](https://arxiv.org/html/2405.15551v1) → [v2](https://arxiv.org/html/2405.15551v2) | 深入完成：前向联邦适配拆解客户端每步与服务端每轮的计算账，证据见正本 §4。 |
| [R598](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item598) | [v1](https://arxiv.org/html/2405.16747v1) → [v2](https://arxiv.org/html/2405.16747v2) | 同 LP/FT 与 NTK 设置，公式呈现和文本组织变化未实质改可证数据条件。 |
| [R599](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item599) | [v4](https://arxiv.org/html/2405.18400v4) → [v5](https://arxiv.org/html/2405.18400v5) | 固定一次 pass 比较与给定生成顺序保持，作者署名等小差闭合。 |
| [R603](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item603) | [v4](https://arxiv.org/html/2405.20455v4) → [v5](https://arxiv.org/html/2405.20455v5) | 依赖检索和普通规划主段一致，版本本身不形成工作点。 |
| [R604](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item604) | [v1](https://arxiv.org/html/2405.20674v1) → [v2](https://arxiv.org/html/2405.20674v2) | 深入完成：四维视频扩散修订披露越过八帧的时序反证，证据见正本 §4。 |
| [R609](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item609) | [v1](https://arxiv.org/html/2406.05723v1) → [v2](https://arxiv.org/html/2406.05723v2) | 旧二值网络、CP block 与原超分辨率实验仍是核心，当前前后版未确认新增系统档位。本日不把论文呈现变动当新量化内核。 |
| [R612](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item612) | [v1](https://arxiv.org/html/2406.08598v1) → [v2](https://arxiv.org/html/2406.08598v2) | v1 已有 20 模型评审、无聚合 vs 多数及 9 模型的人类核对。改写不证明新评测样本或拟采范围。 |
| [R618](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item618) | [v2](https://arxiv.org/html/2406.12074v2) → [v3](https://arxiv.org/html/2406.12074v3) | 统一长段和核心数据表无持久可用差分。 |
| [R620](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item620) | [v3](https://arxiv.org/html/2406.12168v3) → [v4](https://arxiv.org/html/2406.12168v4) | 旧行为约束方法和分布目标保持，小段并不改变训练对照。 |
| [R624](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item624) | [v2](https://arxiv.org/html/2406.16264v2) → [v3](https://arxiv.org/html/2406.16264v3) | v2 已有 RULER、NoCha 局部/全局读出和检索对照；当前仍需保证范围与真实小说问题，不重收 v3 的重排。 |
| [R626](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item626) | [v1](https://arxiv.org/html/2406.17378v1) → [v2](https://arxiv.org/html/2406.17378v2) | v1 已有四个稀疏检索对照与超参数分析；更换小报告段不足以新增目标机制和指标。 |
| [R628](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item628) | [v1](https://arxiv.org/html/2407.00219v1) → [v2](https://arxiv.org/html/2407.00219v2) | v1 已有 human alignment / flip rate、过低 flip 与准确率分布 confound；v2 修辞与组织变化不重复评分或立新机制。 |
| [R638](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item638) | [v1](https://arxiv.org/html/2407.05841v1) → [v2](https://arxiv.org/html/2407.05841v2) | RoBERTa 初始化、扩词表与旧对照已在 v1；当前未见绑定新的语言/运行边界。 |
| [R639](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item639) | [v2](https://arxiv.org/html/2407.07457v2) → [v3](https://arxiv.org/html/2407.07457v3) | 深入完成：图语言基准新增同数据的模型容量对照，证据见正本 §4。 |
| [R645](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item645) | [v1](https://arxiv.org/html/2407.12883v1) → [v2](https://arxiv.org/html/2407.12883v2) | 深入完成。提交 `10-22T17:49:31Z`，原 R645 命中同版，v3 提交 `10-24T04:51:21Z` 在后；v2 §4.2/T4 与 T47 固定 Sonnet 评判、换生成器角色，附录 D/T48 是独立数学任务。仅取 v1 原例之外新增的下游数据。 |
| [R657](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item657) | [v1](https://arxiv.org/html/2408.10943v1) → [v2](https://arxiv.org/html/2408.10943v2) | 旧版已有多轮、CSR/ISR 与指令分组；重复任务结构不当新增。只用于良性输出要求，不保存绕行内容。 |
| [R658](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item658) | [v1](https://arxiv.org/html/2408.11194v1) → [v2](https://arxiv.org/html/2408.11194v2) | 深入完成：稀疏 guidance 新增保留时步策略的对照，证据见正本 §4。 |
| [R662](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item662) | [v1](https://arxiv.org/html/2409.01344v1) → [v2](https://arxiv.org/html/2409.01344v2) | 原 LangChain/RecipeNLG、类比与流程变换比较已存在；修订附录解释范围未创建另一流程依据。 |
| [R670](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item670) | [v1](https://arxiv.org/html/2409.10695v1) → [v2](https://arxiv.org/html/2409.10695v2) | 已对过既存深融合多模态机制；规范化差分为很小文档变化，没有新模型工件。 |
| [R675](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item675) | [v1](https://arxiv.org/html/2409.14710v1) → [v2](https://arxiv.org/html/2409.14710v2) | 角色设定、边界和普通评估在 v1 已有；在同数据下评价解释调整不推出新系统接口或用户关系管理。 |
| [R677](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item677) | [v1](https://arxiv.org/html/2409.15512v1) → [v2](https://arxiv.org/abs/2409.15512v2) | 精确 abs v2 显示作者撤稿，版本历史仅 1 KB、withdrawn。HTML/PDF 404 符合已撤身份，不重计早 v1 技术结论。 |
| [R684](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item684) | [v1](https://arxiv.org/html/2409.17066v1) → [v2](https://arxiv.org/html/2409.17066v2) | 深入完成：向量量化修订分开低位权重和确实可用的 kernel，证据见正本 §4。 |
| [R689](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item689) | [v1](https://arxiv.org/html/2409.20403v1) → [v2](https://arxiv.org/html/2409.20403v2) | 旧边缘算子/量化策略在受测平台已有，新文本未形成可迁移的训练或服务机制。 |
| [R691](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item691) | [v1](https://arxiv.org/html/2410.00467v1) → [v2](https://arxiv.org/html/2410.00467v2) | 对相同 GUI 动态规划路径的小改，不是新执行资格，保受控材料。不采任何越权或复现方案。 |
| [R707](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item707) | [v1](https://arxiv.org/html/2410.07563v1) → [v2](https://arxiv.org/html/2410.07563v2) | LLM 日语报告的训练、分词和评估仍同族，新增文段未确认实质的多模态单模型工件／独立对照。 |
| [R711](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item711) | [v1](https://arxiv.org/html/2410.10796v1) → [v2](https://arxiv.org/html/2410.10796v2) | 深入完成：上下文依赖反转新增关键上下文数据子集与完整微调对照，证据见正本 §4。 |
| [R712](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item712) | [v1](https://arxiv.org/html/2410.10851v1) → [v2](https://arxiv.org/html/2410.10851v2) | 旧动作生成路径和原 co-speech 测试不变；局部措辞/参考变化不重评。 |
| [R713](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item713) | [v2](https://arxiv.org/html/2410.11020v2) → [v3](https://arxiv.org/html/2410.11020v3) | 小改不改变语言训练方法和评估工作点。 |
| [R716](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item716) | [v1](https://arxiv.org/html/2410.11627v1) → [v2](https://arxiv.org/html/2410.11627v2) | 保旧 mT5/ByT5 和形态分析；小文本差不足以重列分词工程。 |
| [R733](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item733) | [v1](https://arxiv.org/pdf/2410.14262v1) → [v2](https://arxiv.org/pdf/2410.14262v2) | v1/v2 官方 exact PDF 的抽取长正文逐字相同，没有可采多 agent 边界变化。 |
| [R735](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item735) | [v1](https://arxiv.org/html/2410.14516v1) → [v2](https://arxiv.org/html/2410.14516v2) | 规范化正文同一，指令遵循内部探针未重测。 |
| [R736](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item736) | [v1](https://arxiv.org/html/2410.14582v1) → [v2](https://arxiv.org/html/2410.14582v2) | 规范化正文同一；校准任务与量尺无实变。 |
| [R737](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item737) | [v1](https://arxiv.org/pdf/2410.14594v1) → [v2](https://arxiv.org/pdf/2410.14594v2) | v1/v2 官方 exact PDF 近同，工具检索/评估/权责仍是原设计。未从链接差再次评分。 |
| [R740](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item740) | [v1](https://arxiv.org/html/2410.14669v1) → [v2](https://arxiv.org/html/2410.14669v2) | v1/2 Fig5 均已有英语拆分 LLaVA/GPT-4o 的 zero-shot/finetuning、group accuracy；保对照复用，不把改版图标题当首次。 |
| [R751](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item751) | [v1](https://arxiv.org/html/2410.15490v1) → [v2](https://arxiv.org/html/2410.15490v2) | 少量文本变动不改变原置信评估和自动样本条件。 |
| [R756](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item756) | [v1](https://arxiv.org/html/2410.15639v1) → [v2](https://arxiv.org/html/2410.15639v2) | 少量说明改动，不重采自改模型或代码算法的新能力。 |
| [R757](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item757) | [v1](https://arxiv.org/html/2410.15778v1) → [v2](https://arxiv.org/html/2410.15778v2) | v1/v2 长正文一致，既有 latent steering 实验不重收。 |
| [R759](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item759) | [v1](https://arxiv.org/html/2410.15859v1) → [v2](https://arxiv.org/html/2410.15859v2) | v1/v2 长正文一致，Weave 长度外推仍为原工作点。 |
| [R761](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item761) | [v1](https://arxiv.org/html/2410.15957v1) → [v2](https://arxiv.org/html/2410.15957v2) | v1/v2 长正文一致，camera-conditioned I2V 控制未形成新证据。 |
| [R765](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item765) | [v1](https://arxiv.org/html/2410.16077v1) → [v2](https://arxiv.org/html/2410.16077v2) | v1/v2 长正文一致，Cartesian route 没有新证据。 |
| [R767](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item767) | [v1](https://arxiv.org/html/2410.16152v1) → [v2](https://arxiv.org/html/2410.16152v2) | v1/v2 长正文一致，生成逆问题不因记录变更而重评。 |
| [R789](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item789) | [v1](https://arxiv.org/html/2406.05335v1) → [v2](https://arxiv.org/html/2406.05335v2) | 深入完成：温度相关统计的新版增加跨 Pythia 模型的量测，证据见正本 §4。 |
| [R795](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item795) | [v1](https://arxiv.org/html/2408.16532v1) → [v2](https://arxiv.org/html/2408.16532v2) | 深入完成：声学 codec 修订增加听感对照与声学码本诊断，证据见正本 §4。 |

R563 较旧官方 PDF 可读，R733/737 两个具体版本均用官方 PDF 补齐；R677 的 HTML/PDF 同为 404，精确 v2 abs 明确作者撤稿、submission history 1 KB，故按撤稿处理。上表均不把 HTML 占位、下载任务或长行比率当成终版真正证据。
