# 2023-12-08 Daily：末轮 New 栏非作者准入

复核者 Codex `01a25b21-8dc4-7211-8437-fa0c96534b52`。将作者的十个 ID 逐一对照 [12-07 BJT 近右界实榜](https://web.archive.org/web/20231207145225id_/https://arxiv.org/list/cs/new)的 New 栏位置、题摘和确版。BJT 来源窗 2023-12-07，UTC `[12-06 16:00, 12-07 16:00)`；只证实际 CS 通告和代表性主题筛选，不证全站、所有主类或任意制品的首次公开，不以提交、DOI 注册或仓库创建当公开钟。以下只给准入，不替标准/深入证据或 §6；不重做此前 27 项。

| 实榜/确版 | 独立准入意见 |
| --- | --- |
| N66 [VasE v1](https://arxiv.org/html/2312.03121v1) | 通过。差额是从逐任务的序位/成对偏好到可保留循环的聚合与稳定性检查，不是 Elo 在线换序的重复。区分任务是 voter 与各 population 采样，克隆一致性属指定规则和克隆定义；支持集不是全序。只用 v1 的例证，v2 不按提交钟并入。 |
| N169 [Lazy-k v1](https://arxiv.org/abs/2312.03367v1) | 有条件。机制窄到固定标签概率下的完整分配和延迟/约束/指标比较，不属 LLM 自回归生成。[作者仓历史树](https://api.github.com/repos/ArthurDevNL/lazyk/git/trees/31922aab1b1835748bd2078aa6577af4e901cc10?recursive=1) 有 10 月快照及算法源和约束测试，现存提交不单独证明当时匿名可达；[ACL 会稿](https://aclanthology.org/2023.emnlp-main.416/)只标 12 月，Crossref 12-10 UTC 登记不证明 ACL 首公开。不要写算法当天首次；若证据阶段能定位代码或前述会稿未给的确版评测差，就只收此差。 |
| N191 [RunLoRA v1](https://arxiv.org/html/2312.03415v1) | 通过，深入。是固定 LoRA 表达式的运算图/保存张量选择，不是改变 rank 或适配规则。v1 §2 区分不同结合顺序与不保存 `XA`；仅用 §3 实报训练形状，不能引用新版摘要的 28%，v1 摘要为最高 17%。 |
| N209 [F3-Pruning v1](https://arxiv.org/abs/2312.03459v1) | 通过。视频生成的时序注意力推理路径，分别核 CogVideo 和 Tune-A-Video、剪后质量反侧与实际运行时间；跳过计算、mask 及注意权重置零不是一回事。 |
| N246 [Holmes v1](https://arxiv.org/html/2312.03549v1) | 通过，深入。不是通用通信压缩，核 §3 不同并行域如何受异构 NIC 约束，再用 §4.1–4.4 区分集群、拓扑、分段和消融；不得用 v2/v3 代替 v1 数据。 |
| N257 [Context Diffusion v1](https://arxiv.org/abs/2312.03584v1) | 通过。视觉上下文编码与 query 条件结构分开；要有无文本/域外的各自对照，检查采样图片和用户研究分母，不将训练好的条件分路当推理时参数更新。 |
| N274 [TokenCompose v1](https://arxiv.org/abs/2312.03626v1) | 通过。是 token 与区域伪监督直接参与微调，不是 inference-only attention 命令。需要自动分割来源、训练范围和单支损失对照；无新增人工标签不等无监督或零成本。 |
| N281 [MotionCtrl v1](https://arxiv.org/html/2312.03641v1) | 通过，单源族归并。[作者页真回放](https://web.archive.org/web/20231207025534id_/https://wzhouxiff.github.io/projects/MotionCtrl/) 在 UTC 02:55:34 已含 arXiv 和作者 PDF 两个链接、相机位姿/对象轨迹示例。本窗内同族，不拆两个首次；链接不证明绑定 PDF 字节，当前项目 PDF 是 2024 v2。v1 §4.2–4.3/T2–3 支持时间层位置及密到疏训练的窄反侧；组合控制主要看定性，不授统计独立。 |
| N290 [Concordia v1](https://arxiv.org/html/2312.03664v1) | 有条件，仅模拟环境。真实榜与 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2312.03664)支撑本窗 arXiv v1；[官方 PyPI 元数据](https://pypi.org/pypi/gdm-concordia/json)早在 `2023-12-05T16:21:46.902202Z` 发布 `1.0.0.dev0` 文件，本窗还有三个 dev 版本。因此不能把库或 GM 机制称本窗首发。对早期制品做最小对照，或仅收首份确版中可定位、先前制品不含的模拟验证和已明确的限制；本文 §5 与 A.8 是早期示例，不是规模/效度实证，不获取或写外部执行流程。 |
| N306 [OneLLM v1](https://arxiv.org/abs/2312.03700v1) | 通过。差额是通用投影内多 image projector 混合与逐模态训练，而非某个单模态 encoder 的效果。核阶段对照、路由观察与各基准的分母和反侧；限项目相关图像/音频/视频，不推其他模态已等强验证。 |

代表排除回读：N24 是特定知识图谱抽取协作，题摘没有独立的系统状态验收；N63 是图遍历与 FPGA 原型，不作 LLM 互连实测；N278 的三集合反侧直接限制摘要的「免疫」，不泛化；N36 [现行 v3](https://arxiv.org/abs/2312.03038v3)确为作者撤稿，页面无可定位的可靠性澄清，不把旧正文数值作正面，只有明确撤因并能恢复对应证据才重开。N135 只允许非操作性的防御指标边界，不纳入异常输入生成。N19/N23/N221 尚须作者按已列的定点主题/确版收口，不能当已经完成或外部不可达。
