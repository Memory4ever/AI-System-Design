# 2024-02-06 Daily：作者补充准入

只限北京时间 2024-02-05，使用[当日官榜与停止位置](DISCOVERY.md#官方公告原件)。以下是独立校准请求，不是正式候选总数或正式证据。New/Cross 已阅完整原榜题摘、打开确版并定位必要控制；Replace 只说明实质差额，旧机制不重报。确版日为本窗 arXiv 公告日，非提交或会务日。

## New 和 Cross

| 对象 | 作者拟议与证据限定 |
| --- | --- |
| N15 [MoDE v1](https://arxiv.org/html/2402.00893v1#S5.SS5) | Ch21。路由专家采用温和互蒸馏，在保有分工的前提下注入别组监督；复核原专家 assignment 与 probe/消融，专家收到额外信号不等路由负载、通信或大模型线上净收益。 |
| N54 [Recurrent Transformers with Dynamic Halt v1](https://arxiv.org/html/2402.00976v1#S4) | Ch22。深度循环的整体停机与跨段读写是不同状态接口，测 ListOps、flip-flop、LRA 等各自的反侧；误差/步骤不换算大规模 KV 或服务延迟，也不将模型宽度与停机步数混用。 |
| N109 [Specialized Language Models v1](https://arxiv.org/html/2402.01093v1#S3) | Ch7。分别约束域未知预训、域已知的适应、目标域数据、推理费用；比较共享模型条件化和直接用重采样训练小模型。使用 v1 的实际 GPUh/模型与 PPL，不借后续改题 v2 或把域适应提升当通用任务收益。 |
| N118 [Simulation of Graph Algorithms with Looped Transformers v1](https://arxiv.org/html/2402.01107v1#S6) | Ch8。指定图接入注意力和外部循环下，固定宽度构造不等固定总步骤或有限精度无界；只收理论算法表达性，需将图内存、精度和循环开销的前提分开。 |
| N147 [Truncated Non-Uniform Quantization for Distributed SGD v1](https://arxiv.org/html/2402.01160v1#S5) | Ch36。裁剪长尾再按条件分配通信量化级别；拟核控制里的通信约束、剪切偏差、收敛假设以及实测协议口径，非直接等于模型权重量化或网络实际节省。 |
| N151 [Integer Swin without GELU v1](https://arxiv.org/html/2402.01169v1#Sx4.T2) | Ch49。用再蒸馏让不易融合的非线性变成整数路径可执行的算子；核 RTX 4090/量化实现与准确率变化的比较边，不能把被替换算子或单卡收益推所有后端、时延/SLO。 |
| N154 [CorpusLM v1](https://arxiv.org/html/2402.01176v1#S4.SS3) | Ch76。用生成排序的 DocID 接入连续解码，再取外部 corpus；必要证据分文档排名、答案质量及落索引/训练成本，不能因有 DocID 就认为答案已证据绑定或文档更新免费。 |
| N166 [Structured World Modeling via Semantic VQ v1](https://arxiv.org/html/2402.01203v1#S5) | Ch25。对象 slot 内先分块量化概念，再学习组合先验；跟 patch VQ 和直接 slot VQ 的反侧比，不用静态生成/分解证明动态可控或真实世界仿真。 |
| N236 [Beyond the Answers v1](https://arxiv.org/html/2402.01349v1#S3.SS2) | Ch66。等题意的呈现变化与选项候选数变化要分开；单次准确率不等选项重写稳定性，随机猜测分母随选项数变化。只取普通基准切片，不把专业场景结论外推。 |
| N343 [Boximator v1](https://arxiv.org/html/2402.01566v1#S5.T4) | Ch24。冻结视频底座，以限定位置与宽松范围作为不同条件；单独核对齐、画质和组件消融，只收普通视频聚合，不延伸到身份操纵或真实行动。[作者页历史 02-04](https://github.com/Boximator/boximator.github.io/blob/3e45bb14eea385ce1081832ea94042c36466bc6d/index.html)已有演示但 Paper 主链接仍占位，[02-05 04:00:22 UTC 对象](https://github.com/Boximator/boximator.github.io/blob/1560109ba656072801d8227b9fb31bce2d2d2584/index.html)才指该 arXiv；不是演示/制品首发，也不将 Git 秒当公众时刻。 |
| N366 [KB-Plugin v1](https://arxiv.org/html/2402.01619v1#S5.SS5) | Ch76。分离 KB 本地 schema 学习和跨 KB 程序诱导迁移；保留 oracle 实体、source-target 关系重叠、数据标注及实际读查询的费用，限普通有界问答。 |
| N367 [MAGDi v1](https://arxiv.org/html/2402.01620v1#S3.T1) | Ch29。多教师的交互图转成学生训练监督，离线分正负推理和图结构，不能从在线只运行学生推出离线净省；核去掉图的控制、采样和普通数学/常识效应。 |
| C396 [Nonlinear Features In Context v1](https://arxiv.org/html/2402.01258v1#S6) | Ch8。MLP 作共享非线性特征、线性注意力读出；限定 mean-field、两时标和损失景观/梯度流结论，有限训练不是同一命题。主类 stat.ML；v1 提交 02-02 09:29:40 UTC，合周五截止与本窗原榜联合界，非凭 Cross 字段单证首发。 |
| C416 [BAT v1](https://arxiv.org/html/2402.01591v1#S5.T3) | Ch23。普通双耳音频的空间证据与文字推理分账，合成监督、单/双声道与空间定位指标不外推现场泛化，不采身份推断或执行。主类 eess.AS；v1 提交 02-02 17:34:53 UTC，合周五截止与原榜约束本窗 arXiv 公告，不写 Cross 首发时刻。 |

## Replace：提请校准精确差分

| 对象 | 作者拟议与证据限定 |
| --- | --- |
| R575 TAPA-CS [v1 §5](https://arxiv.org/html/2311.10189v1#S5) → [v2 Fig. 17](https://arxiv.org/html/2311.10189v2#S5.F17) | 候选：v1 已有 KNN、CNN 及多 FPGA 主机制；v2 将 TAPA 单卡纳入显式分解对照，另列不同规模 KNN 的单卡与多卡和 CNN inter-FPGA 流量表。只核同设置基线和通信，不能搬作 LLM 加速。 |
| R576 FIKIT [v4 §4](https://arxiv.org/html/2311.10359v4#S4) → [v5 图 21/表 3](https://arxiv.org/html/2311.10359v5#S4.T3) | 候选：旧有基于优先级/识别的时间分配，新增长时序下各轨迹 JCT 的均值、标准差和相对变异。该表不提供尾分位，需与高优先级和同 GPU 对照分解，不能作生产 SLO。 |
| R596 CBQ [v1 §4](https://arxiv.org/html/2312.07950v1#S4) → [v2 表 7](https://arxiv.org/html/2312.07950v2#S4.T7) | 候选：跨块依赖、LoRA-Rounding 已在 v1；新增比较校准训练 GPU 小时和 OPT 泛化支线，只核配平规格、来源有星号的行及是否净省，不当 serving。 |
| R603 DSPy Assertions [v1 Tables 1–2](https://arxiv.org/html/2312.13382v1#S5.T1) → [v2 Table 1/Fig. 2](https://arxiv.org/html/2312.13382v2#S5.F2) | 候选：运行期断言/回退不新；v2 扩展评价和 compile/infer 的策略列，核 intrinsic 过约束及 extrinsic 任务指标，并结算额外调用。只核普通 QA、测验等良性聚合，不授权自主执行。 |
| R610 Activation Beacon [v1 §3](https://arxiv.org/html/2401.03462v1#S3) → [v2 附录 C–E](https://arxiv.org/html/2401.03462v2#A3) | 候选：压缩激活主机制不新；v2 增与显式检索共存的超长 PPL、Passkey 测试及比例实验。必须核启用检索支线和受限合成分母，不用可检索通过换无损压缩承诺。 |
| R620 CPO [v2 附录 C](https://arxiv.org/html/2401.08417v2#A3) → [v3 附录 I／表 16](https://arxiv.org/html/2401.08417v3#A9.T16) | 候选：旧版已有 CPO 推导与翻译实验，v3 附录独立加 DPO + NLL 控制和非 COMET 指标；核目标差异、代理人评和相对资源估算，不能授无限泛化或把附加正则当唯一提升。 |

## 机构具名项和未纳入界面

- **Qwen1.5 公开制品提请限定准入。** [固定项目 README](https://github.com/QwenLM/Qwen3/blob/221b62ae9fbd36559a0f8408144f419ba27fa0bf/README.md) 标 2024-02-05 released（合入 UTC 15:35:22）；[发布项目的 14B-Chat 固定卡](https://huggingface.co/Qwen/Qwen1.5-14B-Chat/commit/758e952bcae8b90a521ca193c291e3fadb2b3ef1) UTC 15:34:54 已指官方博客及仓库，正文给 32K 跨尺寸支持及原生 Transformers 加载边界。只提该窗系列制品和接口变化，不重报页面标 02-04 的公告，不以更早上传或同系列不同卡确认每个具名权重首次公开，不认 32K 可用质量或后加 MoE。
- **ChatGLM3 #823 提请重要兼容性修订准入。** [官方 PR 对象](https://api.github.com/repos/zai-org/ChatGLM3/pulls/823)为 `merged=true`、UTC 02-05 14:46:16（北京 22:46:16），[固定合入](https://github.com/zai-org/ChatGLM3/commit/c2c6ddf978aa19f1bea95d7d90aa59f2bce7e8e7)及 [PR 三文件 diff](https://api.github.com/repos/zai-org/ChatGLM3/pulls/823/files)明确根依赖 `transformers>=4.37.2`→`transformers==4.36.2`，微调从 `peft>=0.8.1`→`peft==0.7.1` 并新增同 Transformers pin，P-Tuning v2 配置添 `task_type: CAUSAL_LM`。PR 说明是暂不升级至 4.37/PEFT 0.8；只核 P-Tuning 与依赖组合的合入事实及迁移约束，不宣称已复现崩溃、全矩阵不兼容、训练成功或模型/权重发布；须独立核 Books 已有适配器与运行时版本分责，未请求写入。
- N79 CodeAct [02-02 固定 README](https://github.com/xingyaoww/code-act/blob/57fba900cea8c80ab6afe17a0f402eee9900cc26/README.md)给项目/任务及评价描述，Paper 仍是占位；[02-05 05:22:38 UTC 版](https://github.com/xingyaoww/code-act/blob/14e0ffcc546350d060f2dfd2afa34704af9ea7fa/README.md)加入同 arXiv 链。这里只核公开身份、泛化/权限边界；不采实际自主代码执行工作流，若提出正文采用需要先校准可分离的普通 benchmark 聚合，不把旧工程递交成 02-05 首发。
- #248 等攻击线索不取方法，不因题名属于模型系统而纳入技术复现。

## 补充 B：具名适用边界与反侧

以下为同一来源窗的后续小批。新稿和工程条目尚不进入日报 §3，另请非作者核准。

| 对象 | 作者拟议与核对点 |
| --- | --- |
| N125 [DTS-SQL v1 表 3](https://arxiv.org/html/2402.01117v1#S3.T3) | Ch76，限定只读的标准任务评价。两阶段 schema 选择/生成在同 Mistral 7B Spider-dev，执行准确从完整表微调 71.9 到两阶段 78.6，oracle 86.6；不同方案并非同成本，重点核 schema recall、额外前处理与模型的共同作用，不授实际库执行权限。 |
| N137 [ReEvo v1 表 7](https://arxiv.org/html/2402.01145v1#S6.T7) | Ch80，限普通数学组合优化。比较反思信息与已有搜索，每个条件 3 次；白盒 TSP100 成本差距的指标由无反思 9.21 降为整体 8.40，保留其它移除项及方差；不授开放领域、高风险系统或自主执行能力，不提供可复现工作流。 |
| N209 [CoBSAT v1 表 2](https://arxiv.org/html/2402.01293v1#S6.T2) | Ch66。图像输出 ICL 与将示例图像换成文本描述的口径对照，Qwen-VL 两样例 Color-I 0.475 对 0.854，Color-II 则 0.457 对 0.272；不能把描述 oracle 当无损输入或以更多 shots/单点推普适改善。仅普通生成评估。 |
| N234 [LVLM 幻觉缓解 v1 表 4](https://arxiv.org/html/2402.01345v1#S3.T4) | 条件提议，只取防御聚合及等长度对照，不采攻击/诱导正文。BakLLaVA greedy 的指定干预 C_s 44.00→38.96，而 InstructBLIP-7B sampling 52.52→53.08，说明长度配平仍有反侧。仅对特定模型生成格式约束的可靠性评价，不授通用干预或对抗能力。 |
| N365 [Style Vectors v1 图 4–5](https://arxiv.org/html/2402.01618v1#S4.F4) | 限普通文本的感情色彩/文体聚合。比较无需拟合的表示统计与已拟合方向，并核 [质量反侧](https://arxiv.org/html/2402.01618v1#A4.F12)；不从风格分数推语义或事实保真，不采用层位/配方、不取绕过或策略改行为的方向。若独立确认无可分离的质量比较则不采用。 |
| R638 Sparse Fine-Tuning [v1](https://arxiv.org/html/2401.16405v1#S5)→[v2 附录 D 表 5](https://arxiv.org/html/2401.16405v2#A4.T5) | 重要修订提议：v1 的 SFT/LoRA、Flan v2 工作负载及资源账不是新；v2 追加 SpIEL-AG 更新频率／调度消融及训练参数；Linear 10/20 步 MMLU 52.0/50.7、TyDiQA 56.4/56.2，只支持当前 LLaMA2-7B 切片的调度敏感性，不是 SFT vs LoRA 的新性能阶跃。 |
| R673 EXO [v1 表 2](https://arxiv.org/html/2402.00856v1#S4.T2)→[v2 表 2](https://arxiv.org/html/2402.00856v2#S4.T2) | 重要评价修订：Anthropic-HH 的 PPO 行四列按 Reward Model / GPT-4、分别 vs SFT / vs Chosen 从 74.3/73.5 / 64.5/49.0 改为 75.0/74.0 / 66.5/52.0；EXO 两行和另一个数据集的表 1 对读值不变。v2 §3.2 另说明 SFT 参考模型用同域数据或 chosen completions，不证明由此发生等预算重跑，也不是 forward/reverse KL 主论证首发。 |

**具名版差代表关闭。** R485 [v3](https://arxiv.org/html/2305.14279v3#S3.T2)→[v4](https://arxiv.org/html/2305.14279v4#S3.T2)编辑距离表 2 行值相同、两类一致性测试已有；图题阐述不当新反例。R489 [v2 §§5–6](https://arxiv.org/html/2305.17026v2#S5)→[v3 §§IV–VI](https://arxiv.org/html/2305.17026v3#S4)展开同一单层单头模拟及无限精度/输出假设，不证明有限系统的新能力。R593 [v1](https://arxiv.org/html/2312.06182v1#S3.T1)→[v2](https://arxiv.org/html/2312.06182v2#S3.T1)改标题和讨论，核同 ViT 配置宽度/深度表未变；不重新纳入经典 encoder 的既有相似性分析。R607 [v1](https://arxiv.org/html/2312.16903v1#S5.T2)→[v2](https://arxiv.org/html/2312.16903v2#S5.T2)所核 350M/1.7B 表 2 数字相同，Residual Branch→Shortcut 标题更精确，不重报既有 Spike 诊断。R667 对读 [v1](https://arxiv.org/html/2402.00559v1)→[v2](https://arxiv.org/html/2402.00559v2) 可抽取正文段落只见 Hugging Face 链接改前缀；不判未核附件全同。R671 [v1](https://arxiv.org/html/2402.00786v1#S5.T5)→[v2](https://arxiv.org/html/2402.00786v2#S5.T5)同数据 mix、FrenchBench 表 5、A100 表 9 的可抽取数值相同，补 ROUGE1 标题与参考源不构成新评测结果。不以版号宣称全版相同；若找到改变对照/许可或使用边界的具体段只定点重开。安全项、专域应用不作全榜待关闭。
