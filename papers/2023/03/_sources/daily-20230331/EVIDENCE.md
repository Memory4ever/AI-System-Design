# 2023-03-31 Daily：作者确版证据

仅北京时间 2023-03-30。范围与实际停止点见[发现](DISCOVERY.md)，独立[首发/跨类准入](ADMISSION_COORDINATOR.md)及[相邻版本准入](ADMISSION_REPLACE_INDEPENDENT.md)不是整日终审。本页用实际归档的具名 PDF，按表定位原文核对；无复跑或样本下载。

| 当日确版 | 实际对照、边界和止点 |
| --- | --- |
| [QDT v1 §4–5/Table 1](https://arxiv.org/pdf/2303.16207v1#page=8) | 五种子/每目标十回合；Ant-Omni 的常规仓→低散布仓→加 QDT 必须逐段解读，不能把原仓到最终改善全算给模型。Fig. 7 的随机缺点与整块缺支持对照不同，只采用普通仿真和聚合。 |
| [STSSL v1 §3–4/Tables 2–5](https://arxiv.org/pdf/2303.16235v1#page=6) | 同帧 P2C 与跨帧的伪簇连接分工；监督数量同时改变比较人口，SemanticPOSS 的域外反侧保留。不采用传感器部署、设备动作或安全声明。 |
| [HiREST v1 §4/Tables 2–5](https://arxiv.org/pdf/2303.16406v1#page=7) | 视频 R@k 与定位 IoU、分段、字幕指标不同。表 2 EVA-CLIP 20→32 帧 R@1 26.4→26.0，并非帧数越大越准；切片评估不等端到端时延。仅用指标，不采原视频和音频。 |
| [Knowledgeable but Inexperienced v1 §§4–6/Tables 4/6/8](https://arxiv.org/pdf/2303.16421v1#page=8) | 知识 F1、描述的事实准确和答案改变是三次观测；仅给知识文本的干预并不隔离知识选择。按实际闭源端点和那批人工标注，不回推训练过程。 |
| [Larger Probes v1 §§3–4/Table 1](https://arxiv.org/pdf/2303.16445v1#page=4) | 两种扩增和原较小探针是不同人口；表中的否定 accuracy 是 affirmative 切片，sensitivity 是 top-1 是否变化，翻转不保证更正确。人工过滤和模板/生成成本不忽略。 |
| [Implicit Diffusion v1 §3/Table 5](https://arxiv.org/pdf/2303.16491v1#page=7) | 连续坐标模型覆盖未训练的查询尺度；比较保留 PSNR 和 LPIPS 的异向。模型不能凭感知相似为细节真实性签字，不读取原样例图像。 |
| [HOLODIFFUSION v1 §3/Table 1](https://arxiv.org/pdf/2303.16509v1#page=8) | 四类聚合、已知姿态和辅助体素是必要条件；报告的 VP 标为作者方法分组，非直接独立几何真值。无 bootstrap 对照约束训练机制解释，不据 FID 认证未见区域。 |
| [LMExplainer v1 Tables 1/2/5/6](https://arxiv.org/pdf/2303.16537v1#page=7) | 第三方图被实际消费，QA 的准确率变化与解释的外部可信度分开；RoBERTa-only 相对图分支还改变了输入供给，不据此反推原参数的因果路径。 |
| [Point2Vec v1 §4.3/Table 5](https://arxiv.org/pdf/2303.16570v1#page=7) | 先增加延后的 decoder，再将被遮位置移出学生，区分解码与泄漏；选择类别/实例计分和 voting 会改变汇总。只保对象形状评价聚合，不用数据集中的个体类别素材。 |
| [BiCIR v1 §3/Table 3、附录 Table 5](https://arxiv.org/pdf/2303.16604v1#page=7) | Neg-Sampling、Bi-Token 与 fully configured 结果不能等同只换方向；两图库的平均指标定义不同。反向较弱不表明前向普遍失效，也不证明方向文本一定可逆。 |
| [G-Eval v1 Tables 1/3、§4 Fig. 2](https://arxiv.org/pdf/2303.16634v1#page=6) | 分数为与人评的相关，去概率归一化的较大 Kendall 有 ties 限制。模型来源偏好未被单因素识别，人标一致度保留。Ch66 约 3343–3345 行已有按来源、原质量和盲化/改写条件分别验证的长期职责。 |
| [MPO Deeper PLMs v1 §3/Tables 1/4/5](https://arxiv.org/pdf/2303.16753v1#page=8) | 移除 adapter 与改变 progressive stacking 的消融回答不同问题，表 4 的总参数随设置变。表 5 rank 64 当前数据反低于 8，不凭共享推理吞吐。 |
| [ILF at Scale v1 §4.2–4.3/Table 2/Fig. 3](https://arxiv.org/pdf/2303.16755v1#page=5) | [旧 v4](https://arxiv.org/abs/2204.14146v4) 归同族，只采普通摘要新增。比较随机选择的单轮奖励模型，与最终人类参考摘要胜率不是一个基线；联合偏好实验另次人评，另付 64 候选。 |
| [MDP v1 §4/Fig. 5](https://arxiv.org/pdf/2303.16765v1#page=6) | 只核普通背景编辑与三种操作对象的定性比较，区间选择和双预测负担不同。不记录复现操作、他人身份或任何图像素材。 |
| [BEVSimDet v1 Tables 2–4](https://arxiv.org/pdf/2303.16818v1#page=8) | 比较是所测公开聚合。同训练教师、模拟学生与仅相机各是受控配置，合计 mAP/时间不可跨表混算；无真实行动结论。 |
| [MaMMUT v1 §3/Tables 2/3/14](https://arxiv.org/pdf/2303.16839v1#page=16) | 表 14 比较主要是检索支路可看见的文字范围，不能为生成支路取消因果约束；两个计算通道共享参数不等吞吐不变。 |
| [AnnoLLM v1 Tables 3–6](https://arxiv.org/pdf/2303.16854v1#page=6) | QK 中的 CoT 数值是五套生成说明平均，BoolQ 同 8-shot 未有同量提高。只采用普通标签聚合，不采示例正文，人工众包结果与独立标签身份分开。 |
| [AutoAD v1 §3/Tables 2–4](https://arxiv.org/pdf/2303.16899v1#page=7) | 相同重量设置的 oracle 历史与递推历史分开，截图、台词、声音和人物信息均未取得。文本指标高不认证时间位或指称正确。 |
| [DSBM v1 §3/Proposition 2、§6 Table 2](https://arxiv.org/pdf/2303.16852v1#page=10) | 理想非退化正噪声投影与有限网络的路径、边缘、步数各有条件；更低端点 W₂ 不一定更低路径能量。Ch24 约 1960–1972 行已分离两端耦合、参考桥和有限求解的费用。 |
| [SmallCap v2 T6](https://arxiv.org/pdf/2209.15323v2#page=7) vs [v1](https://arxiv.org/pdf/2209.15323v1) | 只读新增 frozen decoder 比较；GPT2-Medium vs OPT-350M 也是同约 22M 可训练参数而 CIDEr 120.7/122.7，不能称完整端到端预算相等。 |
| [HARE v2 App. A.1](https://arxiv.org/pdf/2209.15469v2#page=14) vs [v1](https://arxiv.org/pdf/2209.15469v1) | 比较同配置的几段墙钟加总，论文给 0.51 未给完整请求分布。查询迭代主表旧已有，只记测量口径变化；缓存/索引建设费未比。 |
| [Asyrp v2 App. G/Fig. 22、N.1](https://arxiv.org/pdf/2210.10960v2#page=32) vs [v1](https://arxiv.org/pdf/2210.10960v1) | 越过阈值影响目标编辑/保持，作者报告的是图示；同类 ImageNet 潜空间例是否跨局部支持是新增反侧，不给一般划分。 |
| [CLIP Bind v2 §5/Table 2](https://arxiv.org/pdf/2212.10537v2#page=5) vs [v1](https://arxiv.org/pdf/2212.10537v1) | 将错误条件分布与整个测试准确率分开。属性错误的比例随切片/微调而变，不能直接把剩余错误比例推成绝对错误数。 |
| [Diffusion Classifier v2 Table 1](https://arxiv.org/pdf/2303.16203v2#page=6) vs [v1](https://arxiv.org/pdf/2303.16203v1#page=5) | 八组表与九组表不相并；CLIP frozen backbone 变更及有监督特征这两类参考条件分权。只报更版，保旧 MNIST 反例；不改原归属。 |

处置：#33 仅记录范围排除、未打开原文、不委派或入候选；Replace #418/#422/#485 按独立确版回执排重。具名重复与来源截止可见 [DISCOVERY](DISCOVERY.md) 和日报 §2/§5。两项 Books 已有覆盖，其余保留日报，不发长期书稿修改。
