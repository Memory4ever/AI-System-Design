# 2023-12-20 第三批准入独立校准

- 复核方：主对话，非此日报作者。本回执承接[限定主题补批](ADMISSION_HANDOFF.md#三次补批限定主题和新稿)，不是标准证据审阅、Books 决定或整日 §6。归属以报告 BJT 12-19 与已恢复的 Tue CS 实榜为准，不用页面上的 Submitted 替代。

| 条目与原件 | 准入判断、下一证据任务 |
| --- | --- |
| N17 [Embodied auxiliary losses v1](https://arxiv.org/abs/2312.10069v1) | 同意 `2+2+2=6`。保持视觉主干，训练状态表示再冻结验证，可比较目标设计。正文需说明探索轨迹、两个下游任务、表征维度控制与反侧；不接受标题式「模仿就足够」。 |
| N42 [ICD-LM v1](https://arxiv.org/abs/2312.10104v1) | 同意 `2+2+2=6`。联合生成示范选择和顺序不同于单独的相似度召回，必须核序列配置成本、被测模型参与标签和跨模型验证。 |
| N133 [Nuggets v1](https://arxiv.org/abs/2312.10302v1) | 同意 `2+2+2=6`，owner Ch29 的 SFT 目标/样本筛选，Ch27 只作邻接。按示范牵引 anchor 困惑度筛样，不是样本普遍质量判据；需读挑选成本、探针与评测重叠、训练比较的 token 分母和已报告的回退。 |
| N170 [SPT v1](https://arxiv.org/abs/2312.10365v1) | 同意 `2+2+3=7`，分别核训练 attention 的存储节约和 FFN 的算量/重排支出。摘要中的 VLDB 提交和退稿不证明早期公众可读。对照表、稀疏构造开销及微调质量需读同版；不代指 LoRA、推理 MoE 或通用提速。 |
| N246 [Paloma v1](https://arxiv.org/abs/2312.10523v1) | 同意 `2+2+2=6` 的机制相关性；核实作者 [HF 集合](https://huggingface.co/collections/allenai/paloma)和 [paper 页](https://huggingface.co/papers/2312.10523)，前者混有后辅产物，后者把 arXiv 提交元数据和 12-19 投稿列表分开，数据集历史 API HTTP 401。可审本窗实证的 arXiv 公告及其域级评价协议；如报告不能区分首公开与当窗公告，当作外部保留项。原稿摘要 585，不可带入 2024 版 546；需核原版污染和 token/RNG 可比条件。 |
| N322 [Silkie v1](https://arxiv.org/abs/2312.10665v1) | 同意 `2+2+2=6`。GPT-4V 的三维反馈令通用文本偏好扩展到视觉；核评委与数据生成关系、人工偏好对照、协议内幻觉变化，不外推通用事实可靠性。 |
| N349 [Mixed Distillation v1](https://arxiv.org/abs/2312.10730v1) | 同意 `2+1+2=5`；混合训练和多路采样两条机制分开，若正文测试执行程序则明记此系统预算。 |
| N391 [Adaptive Teacher–Student Collaboration v1](https://arxiv.org/abs/2312.10835v1) | 同意 `2+2+2=6`。学生先生成、选择性请求教师修改；正文核 oracle 与实际评分器区分和总生成成本，不能把 oracle 上界宣传成可直接达到。 |
| N639 [SCEdit v1](https://arxiv.org/abs/2312.11392v1) | 同意 `2+2+2=6`。主干不改不等训练无梯度开销；继续核解码端经过的梯度、加条件位置、对应资源表和不改善的生成切片。 |
| N653 [PolyDiff v1](https://arxiv.org/abs/2312.11417v1) | 同意 `2+2+2=6`。原生量化三角面是输出表示契约变化，核评价如何将网格转换为分布分数，不能由 FID/JSD 推导有效拓扑。 |
| [Meta Seamless #286](https://github.com/facebookresearch/seamless_communication/pull/286#event-11281134737) | 公开活动 `2023-12-18T19:59:47Z` 与 merge `20:10:18Z` 同在本窗，检查 [合入内容](https://github.com/facebookresearch/seamless_communication/commit/85b3e0c1ec665092e52c9e38029e672f3366a7e4)见 encoder checkpoint、独立 builder 和配置。准入为 `2+2+1=5` 的组件交付，不重复旧论文；继续比精确父子与载荷要求，不能假设工件可用或在所有布局运行。 |

Graft 的 [作者 PDF](https://fangmingliu.github.io/files/TPDS23-Graft.pdf)首页刊期是占位符；[Crossref](https://api.crossref.org/works/10.1109/TPDS.2023.3340518)给 DOI 建档 `2023-12-07T19:52:26Z`、2024-02 刊期，`published-online` 不存在；相同 DOI 对应 [IEEE 10347464](https://ieeexplore.ieee.org/document/10347464)，此次仅有访问校验页，未得到 Early Access 时钟。DNN 重对齐与拼批是真正系统贡献，但单靠公告不能把同核心首公开钉在 12-19；不计确定首发，取得出版商带时钟的公开记录或同期作者快照才重开。
