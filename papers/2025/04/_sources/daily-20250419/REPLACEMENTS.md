# 2025-04-19：具名 Replacement 的原件比较

只读同日榜上确有机制、反侧或纠错线索的相邻版本，旧稿和本窗新稿均精确 URL。[七修订及抽检回执](INDEPENDENT.md#具名修订与代表性排除的差分回执)已落盘；#540 按回执订正版本归因，主协调另确认修后 §6/Fig.16 的证据边界。版本提交时间仅用于定位同家族的精确两版，本窗事件日期用 CS 实际 Replacement 榜。#655 ReTool / #656 REAL 已在 [DISCOVERY](DISCOVERY.md#具名版本归属和官发)。

## 拟作重要修订

| 榜位 | 必要差额与反侧（不是新 family 评分） |
| --- | --- |
| [#480 FoA v1](https://arxiv.org/html/2405.06691v1) → [v2](https://arxiv.org/html/2405.06691v2) | v1 已有粒子式选择和 Game of 24/迷你填字。v2 §4.3 新增 50 道模拟 WebShop、环境属性 overlap 得分和美元，§6 比移除选择、全部克隆最高值与有多样性的重采样；更省时可以更不准，不能拼不同测法或看真站授权。 |
| [#497 ToolSandbox v1](https://arxiv.org/html/2408.04682v1) → [v2](https://arxiv.org/html/2408.04682v2) | 状态依赖、用户模拟、多里程碑原来已在。v2 App D.1/Table 9 增最小提示 vs ReAct 四个模型，增益不一致，所测相对排序没变；App D 还有 turn/feature 分析，不能由局部稳定签普遍模型排序不随 harness 变。 |
| [#503 DisBack v2](https://arxiv.org/html/2408.15991v2) → [v3](https://arxiv.org/html/2408.15991v3) | v3 App A/B 和 H/Fig.14 将另一个图像生成设置及失败样例写入：局部纹理可在但整体结构/背景不正确；§5 / App D 单步前向收益不应省去双阶段训练费用。用无害生成结果，不由作者推测确定 U-Net 因果。 |
| [#522 Attention-Gate v2](https://arxiv.org/html/2410.12876v2) → [v3](https://arxiv.org/html/2410.12876v3) | v2 已有学习式 head/layer eviction。v3 §3.6 显式计算 AG 自费与删后注意力，App A.2/Table 5 给同等 7B 不同家族的模型依赖反例：RedPajama 5K 的 Mistral 回归，不把数据失配的解释当已证；极长上下文 SLO 与端到端不是 FLOPs。 |
| [#540 InferMax v2](https://arxiv.org/html/2411.07447v2#S3) → [v3](https://arxiv.org/html/2411.07447v3#S6) | v2 §3/Algorithm 1 已有 batching、queue、KV/phase 约束，§4 与附录已有不同 contention 及短请求选择性驱逐。v3 §6 把它落实为实例：优先长的已运行 decode，KV 紧张时先驱逐短的，以在线 histogram 估输出长度来预留容量。Fig.16 为一小时 Azure trace（19.7K 请求）、Llama-3-70B、四 A100、`C=16384`、`KV budget=100K`；真实 vLLM-Sys 的工作负载完成时间约 7K→6K 秒，只有最左约 5K 秒的无限内存上界是估计。输出长短变化仍能使预留失准：低估可引发驱逐/重算，高估可使请求多等；不能把 §4 仿真冒作 Fig.16、把已知未来长度当线上输入，或从总时长推每类请求的 TPOT。仅报告；Ch56 已将重算、预测、短长请求与排队分账。 |
| [#618 GPG v1](https://arxiv.org/html/2504.02546v1) → [v2](https://arxiv.org/html/2504.02546v2) | v2 §3.3 新 CV-Bench/GEOQA；App A Eqs.9–17 假设各 rank 等原样本数、无效样本梯度为零，比较同一有效梯度和除以全局原样本数 B 或全局有效数 S，前者等后者乘 S/B。不是对每 rank 的局部有效均值等权平均，也不更改 v1 已有组中心化的归属。 |
| [#644 CameraBench v1](https://arxiv.org/html/2504.10090v1) → [v2](https://arxiv.org/html/2504.10090v2) | **实质表值及解释纠错。** Table 1 五选 Task (6) 三行变了：GPT-4o 0.280→0.444、GPT-4.5-preview 0.280→0.551、o1 0.290→0.646；其它分数抽取对照未变，五选随机线是 0.200。新版删掉旧「OpenAI 接近随机、其它约双倍」总结。正文未证这些变动来自新一轮跑分，也不由单任务分数签推理步骤的因果。 |

## 代表排除和定点剩余

- #463 由初拟重要改为排除：[v1 §§3.5–3.7 Tables 1–3](https://arxiv.org/html/2402.11700v1#S3) 和 [v2 §§IV–V Tables II–IV](https://arxiv.org/html/2402.11700v2#S5) 的完整两模型各五深度与三种 head/任务组合分数相同；v2 把左右两模型分成上下，添加提示模板、给已有设置补形式化，没有原来推测的从头训练匹配预算反证，不作为新比较。
- #452 Baichuan v3→v4 的 412 个归一文段/表行仅一处致谢删除；#534 2411.01639v2→v3、#621 DeepResearcher v3→v4、#646 Frozen Layers v1→v2、#664 Video Diffusion Attention v1→v2 在已查正文、图题/表行及标题无差别，不用版号作事件。
- #619 UWM v1→v2 的四处正文差额是断字/措辞、无新方法或表。#647 CSPLADE v1→v2 的两处为数学符号和 §3 措辞：直通近似仍在某些超参数失败，旧版也说失败；新版不把失稳完全消除的意思写得更准确，没展示此前错误推断所需的反向实验。保已有结论，不把它写成稳定性已证。
- #575 Conseca v2→v3 只读权限、验证责任及非操作性讨论：v2 已有可信上下文、上下文政策、确定性执行及暂不与用户交互。v3 §7 补不一定要用 LLM 生成政策、受限场景可沿用旧权限模型，§8 总结；无新协议或防御实证，不据稿面扩实际授权，也不记录危险操作。
- #297 Retrials v1 与 #480 Fleet 是不同 ID 且 arXiv 明示文字重叠。[精确 #297 §§3–4 / Fig.1](https://arxiv.org/html/2504.12951v1#S3) 改问「已有正确性信号时，不生成语言反馈能否用重试回本」；FoA v1 是粒子式多路径搜索，v2 新 WebShop 和按状态重采样反侧，不是同实验。[独立回执](INDEPENDENT_SECOND_B.md#五项证据与处置)确认 #297 独立增量 2+2+2=6，仅报告；保 HotpotQA 的离线验真与 App B/Fig.4 中 ToT 略胜 CoT 的反侧，美元与尝试次数不互换。不由同文案双计，不等撤回处理。
- #585 CAGSR v1 HTML 404，已实际取 [v1 PDF](https://arxiv.org/pdf/2502.10482v1)并提取正文；v1 已有 coverage/focus/repetition 的自奖励与 no-RL、synthetic preference、human preference 限定对照。v2 规范符号、训练流程和重排，Table 1 四行三列数逐格相同（例如 CAGSR 0.83/0.39/3.7）；旧稿实际也有评分表而非仅计划。未见新增系统结论，不把格式改写当新实验；不取得不相关旧值。
