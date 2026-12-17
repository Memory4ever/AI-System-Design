# 2023-11-07 Daily：重要修订定点复核

只看北京时间 2023-11-06 的 [Replace 原榜](raw/arxiv-cs-20231106151404.html.gz) 观测；此表里的早版供差异判断，不是当天新候选。依据有版本号的 arXiv 正文与 Submission History，UTC 提交时刻不是公告时刻；同日三组栏目分开。以下先送非作者校准。版本更新不重复评分。

| 原榜与版对 | 实质差额和边界 | 处置 |
| --- | --- | --- |
| #339 Flover [v2 PDF](https://arxiv.org/pdf/2305.13484v2) → [v3 HTML](https://arxiv.org/html/2305.13484v3)；v3 提交 11-03 03:37:20Z | v2 的 Poisson 到达对照（§V-C/Fig.8，GPT）已经包含动态 overlap，不能重报。v3 新列 §V-D/VI-D，预分配相邻缓冲、完成时回收并压紧活动请求，使非等长请求仍用连续批；这是请求状态与物理布局联动，不是单纯调 batch size。新版本也加入 Llama 与第 VI-E 调度对照；论文的 FasterTransformer／动态与并发基线不可当今天 paged serving。 | 拟重要修订，`INFER-CONTINUOUS-BATCHING` Ch46；核新分支收益仅限原负载、搬运量、同步成本、固定长度最大值与真实停止的区别。 |
| #352 APA [v2 HTML](https://arxiv.org/html/2306.02231v2) → [v3 HTML](https://arxiv.org/html/2306.02231v3)；v3 提交 11-02 22:47:14Z | v2 已有在线损失、HH、TLDR、Dolly 和离线 APA 不能直接适用的反例，不重报。v3 新增 §4.1 Figures 1–2 和 Appendix C.4 Table 1，StackExchange 用户投票来源上比较奖励/KL，并以 GPT-4 对相同提示的两个响应、参照 chosen response 作成对偏好。新验证跨到另一训练任务和另一评估器，但 chosen reference 与 GPT-4 不是独立人评，且不能把共用 reward model 的曲线解释为奖励泛化。 | 拟重要修订，`TRAIN-RLHF` Ch31；继续核模型、训练/LoRA 预算、奖励与 KL 控制对照。 |
| #305 Blame Game [v2 PDF](https://export.arxiv.org/pdf/2212.09146v2) → [v3 HTML](https://arxiv.org/html/2212.09146v3)；v3 提交 11-02 19:12:52Z | 对读 v2 18 页，§4.3.3/Appendix E 已有证据齐备时仍会错的示例，§4.3.4 的噪声影响与 multihop 方向差也不是新增。v3 §4.3.3、Appendix D.3/Table 9 新列已知每个样本的正确 `k` 时 EntailmentBank 340 项的条件计数：缺至少一条 gold 组 54/290 正确，gold 齐组 17/50 正确，以 F1 阈值 0.5 划错；这是条件相关，不是组件的独立因果责任，也不同于 v3 的 50 条 oracle 人评。 [OpenReview 同题 PDF 的 Table 9](https://openreview.net/pdf?id=1RVUxlrFJZ#page=14) 已有相同四格 `54/236/17/33`；[论坛](https://openreview.net/forum?id=1RVUxlrFJZ)要求验证，[ACL](https://aclanthology.org/2023.findings-emnlp.1036/)只证正式出版为 12 月。 | **确认 arXiv 相邻版本增量；本窗首公开保留。** 取得同一 OpenReview 稿件可公开边界或同期可信捕获后才判是否排除/收作重要修订，不列新候选或 Books。 |
| #454 FlashDecoding++ [v1 HTML](https://arxiv.org/html/2311.01282v1) → [v2 HTML](https://arxiv.org/html/2311.01282v2)；v2 提交 11-03 14:59:06Z | 两版实际比对摘要、§§3–6 的关键设计/硬件及 §6.2 倍率，已经存在统一最大值、flat GEMM、shape 调度和相同 NVIDIA/AMD 对照。A100 特定对照 1.37× 和跨 NVIDIA FlashDecoding 平均 1.24× 都是原有口径，不算 v2 增益。 | 关键命题初判未变，待非作者抽核核心及图表；无新版首发声明。 |
| #356 Monitor Guided Decoding [v1 PDF](https://arxiv.org/pdf/2306.10763v1) → [v2 HTML](https://arxiv.org/html/2306.10763v2)；v2 提交 11-03 11:13:15Z | v1 已有编译检查、仓库上下文、FIM/MGD 联用与 §5 未能验证功能正确性的限制；v2 相应位置仍保留，不把重新排版、会议名或附录增页算机制。仍查 v2 附录相对 v1 的新 evaluator、责任或错误发现，不从语法匹配承诺功能安全。 | 有界核后暂不拟入；后续只针对可能新增的条件/失效案例，不针对攻击或漏洞。 |
| #421 [Training-data detection v1](https://arxiv.org/html/2310.16789v1) → [v2](https://arxiv.org/html/2310.16789v2)；v2 提交 11-03 05:27:37Z | 只允许数据污染防御评估、假阳性和分布控制，不提能用于规避核验或泄露数据的操作；本轮两版并未确认新增这类防御约束，不声称全版本无改动。 | 安全代理指标/高信号排除仍需独立抽核。 |

## 补查的高信号修订

| 原榜与版本 | 已核边界 |
| --- | --- |
| #308 Tracr [v4 PDF](https://arxiv.org/pdf/2301.05062v4) / [v5](https://arxiv.org/html/2301.05062v5) | 压缩模型出现 superposition 的测试、编译器用于验证解释方法与 selector 逻辑组合限制在 v4 已有；v5 相应 §5、§7、附录仍保留。不重复认领解释性测试机制，后续只需核有无新增对照。 |
| #319 Pre-train Basin [v1 PDF](https://arxiv.org/pdf/2303.03374v1) / [v2](https://arxiv.org/html/2303.03374v2) | 早稿已经报告太局部的 SSE 对 corruptions 多样性不足；v2 §7/Fig.4 和附录 I 改清 OOD 分组并列 supervised pretraining 的对照。仅凭同一主张不判全版无差异，定点核 v1 对比图中有无新版监督前训组，若已有就不再收。 |
| #322 Slot Diffusion [v4 PDF](https://export.arxiv.org/pdf/2303.10834v4) / [v5](https://arxiv.org/html/2303.10834v5) | 已恢复 v4 完整 39 页，§5.4、Appendix C.1 Fig. 7 与 C.2 已有 Control-LSD 与 LSSD 两支、COCO 对象/部件粒度及 slot 数依赖，也有 2×48GB 的 batch 128；v5 C.2 将 LSSD 称为 Stable-LSD，保留冻结 DINOv2 和训练 slot attention 的路径。同场景限制与上述硬件例不作为 v5 新增，未断言其他内容无变化。 |
| #345 Diffusion reasoning [v2](https://arxiv.org/html/2305.16397v2) / [v3](https://arxiv.org/html/2305.16397v3) | 对读结论与 Appendix A：两版都已限制 bias 测量与向生成对齐外推，v3 的限制示例与目标证据未显示实质差，未采用为新增评价。 |
| #349 Grammar prompting [v2](https://arxiv.org/html/2305.19234v2) / [v3](https://arxiv.org/html/2305.19234v3) | v2 已含 NewFunc，明确给 full DSL grammar 含 held-out functions，v3 不能据此把机制写成可推导未知工具；v2/v3 已有 API 调用代价 Table 7。v3 §4.1 精确说明 Codex-davinci-002；Table 2 另有一个引用对照，仍须复核这能否改变结论，先不从新 model ID 或摄取排版推断新机制。 |
| #368 Transformers in RL [v3](https://arxiv.org/html/2307.03864v3) / [v4](https://arxiv.org/html/2307.03864v4) | **拟重要修订**。v3 已有 §5 的长记忆与 credit assignment 反例，不重报。v4 Appendix C.1 新增 equations 32–39，比较 separate 与 shared history encoder：共享时 actor loss 对 critic 侧状态和 critic head 出现两条额外梯度；只阻断 critic 参数路径但保留 `dQ/da` 反传入 actor，而不是冻结整个共享 encoder。在 v4 DDPG 推导的相同参数值下核路由，不能把代数等价解释为独立参数轨迹、对 PPO/GRPO 通用或稳定性实测因果证明。拟 `TRAIN-RLHF` Ch31，需确认对应既有书稿是否只涵盖 state-value critic。 |
| #448 CapsFusion [v1](https://arxiv.org/html/2310.20550v1) / [v2](https://arxiv.org/html/2310.20550v2) | Tables 1–5 的 caption 来源、100 样本小规模人评、SEED-Bench 与样本效率已在 v1；两版相关结果说明与相应表/图定位匹配，v2 不重报数据融合。 |
| #451 Simulated Audiences [v1](https://arxiv.org/html/2311.00687v1) / [v2](https://arxiv.org/html/2311.00687v2) | Tables 3–5 的人/模型 agreement、随机选样对照与搜索空间消融、附录标注者一致性在 v1 已含；v2 相同所在位置未见改变关键结论的证据。只约束作者的对话生成侧，不类推人类受众及安全。 |

恢复点：非作者优先复评 #339/#352/#368 的可采用差额、#322 的两支排除、#305 的 OpenReview 日期保留，再定 #319/#349 的两项切片。已知旧证据不再按版本复算，不把上述有界对读写成整份正文 diff。
