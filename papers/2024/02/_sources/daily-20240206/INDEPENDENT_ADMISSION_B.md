# 2024-02-06 Daily：补批 B、具名修订与机构准入

复核者：本对话主协调者，非作者。只核 2024-02-05 北京时间[真实公告](DISCOVERY.md#官方公告原件)和[补充提议](AUTHOR_SUPPLEMENT_ADMISSION.md)；进入审阅不等于正式证据通过。New 由榜题摘定范围，Replace 定点对读主要差异，不评旧事件第二次。

| 当窗对象 | 独立决定与审阅界限 |
| --- | --- |
| N125 [DTS-SQL v1](https://arxiv.org/html/2402.01117v1#S3.T3) | 入。同 Spider-dev 的 Mistral-7B 各臂 71.9/78.6/86.6 只提供 schema 前置与 oracle 差额的离线解释。核 training、联合改动、schema 漏选及前处理，限普通评估聚合。 |
| N137 [ReEvo v1](https://arxiv.org/html/2402.01145v1#S6.T7) | 入。普通 TSP Table 7 的三次运行对比明确，评价采用同一搜索目标，不能把更少 gap 推广开放环境、模型自治或同资源净速度，不给工作流配置。 |
| N209 [CoBSAT v1](https://arxiv.org/html/2402.01293v1#S6.T2) | 入。示例图像与文字交付在不同输出属性上的反侧改变 ICL 评价口径；表中各任务、shot 和普通输出协议独立，不能当图文无损替代。 |
| N234 [LVLM hallucination v1](https://arxiv.org/html/2402.01345v1#S3.T4) | 入，仅核防御的长度控制和得分反侧。改变格式和训练分布证据不能混成唯一因果；只保普通评估 Table 4，不采诱导、操作步骤或重现。 |
| N365 [Style Vectors v1](https://arxiv.org/html/2402.01618v1#A4.F12) | 入，仅普通输出质量诊断。原文 Fig. 12 明示一组受训方向存在句子不完整，风格判分非形式/语义保持；不采用激活位置、操纵配方、规避用途或控制实现。 |
| N79 [CodeAct v1](https://arxiv.org/abs/2402.01030v1) | 仅接受可独立裁切的普通任务聚合及判断边界：动作表示不同会改变任务有效预算，不以通用执行和自我调试证明权限或安全。旧 README 的项目工件与本窗原榜的论文事件分开，不重报实现；若不能从原件拆出良性聚合或正文归属回查发现明确更早原稿，记具体原因，不采用工作流、执行工具或代码。 |
| R575 [TAPA-CS v1→v2](https://arxiv.org/html/2311.10189v2#S5.F17) | 排除当窗差额。单卡 TAPA 加入后可区分旧 Vitis 与新的 CNN 网格映射工作点，确实有新台架；新增 KNN/CNN 的固定 FPGA 设计无法建立对此项目大模型算子、训练并行或 runtime 的可迁移新选择。不是「两版无变化」。 |
| R576 [FIKIT v4→v5](https://arxiv.org/html/2311.10359v5#S4.T3) | 入重要实测扩展。GPU 同设备运行的队列插入、优先服务与背景负载稳定有可迁移约束，晚版 100s、10 组 JCT 变异是新增测试口径。比较高优先任务退步、统计均值及尾部分位未披露，不拿作 LLM 服务 SLO。 |
| R596 [CBQ v1→v2](https://arxiv.org/html/2312.07950v2#S4.T7) | 入重要对照。训练 GPU 小时、OPT 配置与原跨块机制分开；Table 7 的 QLLM `*` 是不同模型代际，不授等硬件服务结论。 |
| R603 [DSPy Assertions v1→v2](https://arxiv.org/html/2312.13382v2#S5.F2) | 入：v1 Hotpot 表不等 v2 的编译、教师触发、执行期检查矩阵。只核自检约束与外部正确率的反侧、推理调用费，在普通任务，不取攻击或自主执行。 |
| R610 [Activation Beacon v1→v2](https://arxiv.org/html/2401.03462v2#A4) | 入：新 passkey 和检索支线的区别会改变选原 KV、压缩或检回原文；保无检索反退、限定分母及整体成本，不以 100% 合成通过声称无损。 |
| R620 [CPO v2→v3](https://arxiv.org/html/2401.08417v3#A9.T16) | 入：DPO+NLL 是可区别 CPO 目标的新增控制。查翻译方向与指标、非 COMET 结果及估算 FLOPs，不将局部现象变通用偏好优化。 |
| R638 [Sparse FT v1→v2](https://arxiv.org/html/2401.16405v2#A4.T5) | 入：新增更新频率与调度搜索，Llama2-7B/Flan 比较同表，未改已知稀疏训练主机制和已报 LoRA 对照。 |
| R673 [EXO v1→v2](https://arxiv.org/html/2402.00856v2#S4.T2) | 入重要勘误：实际两版 Table 2 只有 Anthropic-HH PPO 四列由 74.3/73.5/64.5/49.0 到 75.0/74.0/66.5/52.0；EXO 相关行不变，SFT 参考分布的文字说明不证明重跑或等预算。只止变动处。 |

Qwen1.5：已独立读[固定官方 README](https://raw.githubusercontent.com/QwenLM/Qwen3/221b62ae9fbd36559a0f8408144f419ba27fa0bf/README.md)的 2024.02.05 发布自述，与[14B-Chat 对应模型卡](https://huggingface.co/Qwen/Qwen1.5-14B-Chat/raw/758e952bcae8b90a521ca193c291e3fadb2b3ef1/README.md)的 32K 和 Transformers ≥4.37.0 确版对照。入本窗独立制品/加载事件，不重计标签为 02-04 的新闻、不假称分尺寸首次权重时点或 32K 的有效上下文质量。

ChatGLM3 #823：认可“依赖范围收回及适配配置变化”是重要兼容性差额，但本轮独立请求的官方 PR 与 files 端点同为 403，停止访问，不绕过；作者的成功读取若有已合法保存的实际官方原始 JSON 或固定提交差分，交独立本地审阅，再决定是否正式收入。只有作者摘要暂不代签。若缺当窗官方原件，按具名来源终态保留。
