# 2023-02-04：后七项与日级独立复核

复核者：Pauli（非作者）。结论：后七项准入及当窗身份成立；证据与日级终审待下列具名修正读回。未改日报或 Books。前七项、四件具名修订的相应部分及 LQAE 唯一写入分别复用 [Laplace 的准入/修订回执](ADMISSION_FIRST_HALF_INDEPENDENT.md)、[写前](LQAE_PRE_INDEPENDENT.md)与[实际写后](LQAE_POST_INDEPENDENT.md)，不声明重新独立审了这些部分。

## 本窗与停止点

- 日报路径、标题和北京时间 02-03（UTC 02-02 16:00 至 02-03 16:00）相符。复算 [09:06:18Z](https://web.archive.org/web/20230203090618id_/https://arxiv.org/list/cs/new) 与 [15:57:34Z](https://web.archive.org/web/20230203155734id_/https://arxiv.org/list/cs/new) 两份缓存原榜：三段均实际为 Fri 3 Feb、269/40/147、456 个唯一 ID，两次按分类/序号/ID/标题复算同指纹；CDX 有 84 条捕获记录，不是 84 次公告。DataCite 3 页 300/300/61、661 唯一 DOI 且末页无 next；六件新稿的同 DOI 均为 findable、registered 02-03 01:50:42 至 02:03:09Z，支持当窗原榜事件而非全球首发。第七件是 Replace #397，按实际公告及 02-02 10:34:04Z 的提交史确定 v2，不要求新的 v1 DOI。
- 原榜和辅助查询均限约定主题，不把 456 条变成逐件证据队列。主题排除样本沿用 Laplace 实读的 GPU DB/idT5 及三个早稿；复核本窗另外两条 Google Atom，出版分段实际是北京时间 02-03 01:56、05:13，Vizier 原白皮书和 package 的早期公开分开，系统回顾未证具名 XLA 部署日/条件，保留隔离判断。实重拉 OpenAI RSS，1492/1492 有 `pubDate`，按北京时间本窗 0；结论仅限现可读 RSS。核验 FAIR 首页中的实际分页链接及回放原件 02-06 11:52:15Z，不能用于 02-03 完整覆盖；Anthropic / DeepMind 近邻落窗外，Pubs Availability 响应是 timeout，不能说证明历史空目录。其余受限机构沿用作者具名原路，不绕 403；未重新扫描其历史目录。Hunyuan 仍暂停未访问。

## 精确版本与限界

| 后七项 | 独立检查 |
| --- | --- |
| New #246 [ReLOAD v1](https://arxiv.org/html/2302.01275v1) | §2.2 的凸-凹占用度/乘子问题，averaged iterates 的 no-regret 保证并不涵盖最后一项。§4.1 Cor. 4.1 的乐观更新收敛带步长条件，§4.2 神经近似需在同一 minibatch 比较新旧 value，§5 受限实验 8 seeds、误差条为一标准误。作者限定不保证一般 PPO、LLM 对齐或真实安全成立。可在 §4 证据段补引 §5；仅报告。 |
| New #260 [DeepMind Speculative Sampling v1](https://arxiv.org/html/2302.01318v1) | §§4–6 的目标分布与逐次输出身份不等；Table 1 是 70B/4B、16 TPU v4、batch 1、K=4 的早期均值，Fig. 1/§6.3 的 `K=3` 最佳仅指 nucleus XSum 所测工作点；没有服务并发/SLO 与部署精度的保证。较早的 Leviathan 等已公开相同 accept/residual 原理，本项的独立系统证据仍可收。实查 [Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 的前缀存活与总轮次成本，已覆盖采用命题。 |
| New #265 [Dreamix v1](https://arxiv.org/html/2302.01329v1) | §4.1 降质保留部分原视频结构；§4.2 **同一次逐视频微调**联用整段 clip（外观和运动）和打散帧（外观）的重建目标，同视频可多次提示而无需各自微调。§6.3 的 29 个五秒片段 / 127 prompts 三项人评中，风格常不需微调，改变运动不一定适合仅整段适配；只读文本和指标，未取演示素材。把报告和证据中可能指两次微调的“两类微调”改为两个联合监督目标，保仅报告。 |
| Cross #281 [DCM v1](https://arxiv.org/html/2302.00860v1) | §3.1 的干预替换指定节点，反事实对同一观测对象编码并重用 latent；§4 的单节点误差界还需编码/解码与真实机制有结构关系，非任意重建好即可。当前报告把既知 DAG、因果充分性及不能推出真实外生噪声写清，限受测机制，仅报告通过。 |
| Cross #302 [RePaint+ v1](https://arxiv.org/html/2302.01217v1) | §3.1 的分布拟合与缺失部分恢复不是同一目标，§3.2 Thms. 3–4 的低维生成子空间、列正交/掩码的可识别条件与已学到最优线性 DDPM 是边界。修正漂移与 dispersion 的系数有对应偏差与条件；不推到自然影像和任意 mask，仅报告通过。 |
| Cross #304 [Robust MDP v1](https://arxiv.org/html/2302.01248v1) | §§3–4 的惩罚鲁棒目标和样本随机逼近是铺垫；必须补 [§5 Alg. 1 / Thm. 5.1](https://arxiv.org/html/2302.01248v1#S5) 才支撑 `O(状态×动作)` 内存及双层样本代价，依能按状态动作访问名义生成模型并符合论文采样条件。可描述“生成式取样”，不把“有行为覆盖”暗作可替代生成模型的充分条件；§6 的收敛与统计误差分开。改证据处后仍仅报告。 |
| Replace #397 [Score Bounds v2](https://arxiv.org/html/2211.01916v2#S2.SS2) | [v1 §2.2 Cor. 3](https://arxiv.org/html/2211.01916v1#S2.SS2) 已有 Wasserstein/KL 组合控制。v2 Cor. 3 明确对缩放后的平滑代理计算两项，并修正对数中的 `epsilon_W²`；新增 Cor. 4 才是截断/缩放后对原分布的纯平方 Wasserstein 保证，带尾部条件和 score 误差要求。Theorem 2 的 KL 指向仍是平滑目标到早停采样分布。请将“v2 的新组合界”改成“修正已有组合界并新增纯 Wasserstein 截断保证”；不把已有三类场景算作修订，不重复评分，仅报告。 |

## 日级状态

实际稿 12 家族、10 个首次材料及 2 个重要修订，独立覆盖分工可对应。添加本回执后，需将 §2 的 `SRC-ARXIV` 从“未完成/待具名修订判断”改为做完的主题核查，§5 保留外部隔离条件、清除已经结束的内部待办；§6 最后由作者引用合格的最终独立回执。初稿 V3 校验通过仅是结构检查。未复核过的新内容或实际新增 Books 写入不得自动沿用本回执。
