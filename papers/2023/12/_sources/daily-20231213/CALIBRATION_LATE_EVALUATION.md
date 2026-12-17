# 2023-12-13 后续知识、适配和评价初版阅读

本日报作者。只处理来源窗 BJT 2023-12-12，[右界同期原榜](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new)中 New 固定编号 N111 、N114、N166、N368。每项需要独立复核，不是 §6。

- [N111 具体确版](https://arxiv.org/html/2312.05497v1#S5)的 GPT-J 筛选确认模型初始所知定义，§5/T3 同时检查已知历史/当前两类召回，而非只看 edit success。稿内作者答评审附录不是新会议日的证据。本窗正文与方法评分 2+2+2=6；Ch5 已有记忆存储与知识编辑的区别，限制为日报。
- [N114 §§3–5](https://arxiv.org/html/2312.05503v1) T1 与正文在十 token 参数数为 4.19K/42K，保冲突不采。T2 区分调整胜率与人类评价、T3 区分单答案得分，本次只报同在公开实验的两类失败边界。2+2+2=6；Ch30 已有适配方案与载入计费约束。
- [N166 §2/3/App.B](https://arxiv.org/html/2312.05621v1) 的 policy 选索引而非改输出模型分布的参数，重用 100 个提示、900 条训练选择器、200 条测试选择器；LoRA/SFT 另是全集训练，不能默认严格模型泛化。对照含相似选与 LoRA，以及 560M 表中退步，2+2+2=6，不改 Ch79。
- [N368 §III/IV](https://arxiv.org/html/2312.06056v1) 明指 [Zenodo 同题 v2](https://zenodo.org/records/10042353)。本次实取 [API](https://zenodo.org/api/records/10042353) `created`/`updated` 为 2023-10-26 00:28Z，网页提供公开工件（publication date 只有年）。ZIP 实取且 MD5 `233d8ac200c84aa2089ee83c4a156e84` 对上，内部确有 ExecutionModule 的输入、EvaluationModule 的程序、两组输出样本及图示附录。不执行、不取有害样例，不以存档创建钟单独推首公开。只收原榜当窗论文中明示的实验分母、代价与效度边界，不重计代码制品；若发现同一 TIII/IV 早公开的正式稿，仅重开这项差额，不动其他日期。2+1+2=5，仅报 Ch66。
