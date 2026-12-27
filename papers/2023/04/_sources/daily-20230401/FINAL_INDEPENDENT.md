# 2023-04-01：日级非作者证据复核

复核者：本轮主协调，非报告或拟写、实际写入 Books 的作者。原报告 26 项逐项对照确版证据、末态处置与实际正文；待确认作者完成 §2 剩余的可执行来源筛选后同步 §6。机构缺档不能借本票升级，候选日期不变。

来源窗为北京 03-31，实际 [arXiv 存档](20230331.arxiv.20230331010304.html.gz)标题 Fri, 31 Mar 23，New/Cross/Replace 起点 #1/#270/#305，完整快照 492 原位。实际核对 §2、[三层发现依据](DISCOVERY.md)、日期归属与初筛边界：DataCite 是辅助且不代官榜，Meta 当窗发布事件与其后 arXiv 论文分开，Bloomberg 新闻稿本地日期不能覆盖同内容原文的缺口，保具名重开；ChatGLM 使用公开主支事件而不是 Git 作者戳。只取具名历史目录所见，Google Pubs 后端缺内容和暂停 Hunyuan 不签来源已覆盖。

- DiffCollage 共享重叠得分的并行边界、表 1 同 task 结果与附录峰值；ToMeSD 表 4 的 RTX4090 配方、映射不能反演和 xFormers 不可叠加；SparseViT 实算 stage 内窗口步骤、骨干计时与 MAC 比较准确。三处中 Ch24 的 ToMe 已由当前书稿承载，不二次写入；DiffCollage、SparseViT 的实际段见[独立 POST](BOOKS_POST_INDEPENDENT.md)。
- 19 个模型的识别、回忆、后续保留三种条件与 100k 更新边界清楚，[Ch28 实读票](BOOKS_POST_INDEPENDENT.md)成立；OpinionsQA 的 60 组人口汇总、切片选择和可探索提示上界不写成个人真值，已有 Ch66；信息密度的 7,500 对话上下文／surprisal 分桶并非单变量因果。
- HyperDiffusion 的固定权重形状与 24³ voxel 工作点不能推任意结构；从 offline 转 online 的受测 500k/200k 与初期回落保同配方，未推广 LLM；SoftCLIP 的 ROI／标签及软目标的代价、合成图微调对属性与零样本的相反变化符合对应受限实验；复位触发符合 Fig. 7 两种横轴，[Ch26 实际 POST](BOOKS_POST_RESET_INDEPENDENT.md)成立。
- 读 Meta 原页和同家族原件：VC-1 的 17 任务及下游适配非端到端单控制器；ASC 可采用原文的 59/60 与 [作者精确 v1](https://arxiv.org/abs/2304.00410v1)的 44/60 顺序基线，不能倒用后续版本更大环境数。BloombergGPT 709B/569B 与 139,200/146,000 是四种量，不替匹配数据配比对照。
- LayoutDiffusion 保 FID/多样性，PAIR 保编辑区和外区不同指标，DDP 的 1/3/4 步 46.1/47.0/46.8 非单调；给定相机极线不等恢复真实相机，短片复用 32 段人评不证长时一致；类 token 的合成训练比真留出消费分开，限普通类别。
- 五项版本增量按[两版原件回执](SECOND_ADMISSION_AND_PRE_INDEPENDENT.md)对照实际正文，SigLIP 仅代码符号勘误、CODA 仅方差及可复现报告、FLIP 特定 256 GPU、DiHT 特定合并处理、MaMMUT 仅模型规格。ChatGLM 公共工件提交与所测依赖没混，加载及参数修正未当成功运行或原论文首发。

排除覆盖复用前票的样本，本轮再查看 RetClean 表 1 两组性能和 DataPerf 官宣对比既有机制，均未找到本日可转移的独立增量；重要修订采用逐项确版审阅口径，其余明确排除按先前主题抽检，不重读宽榜全文或未涉及附件。各报告中的兼容与公开日期隔离条件不用于正面证据。实际 V3 结构校验在同步前通过，非语义依据；最终状态需待来源项收口再写。
