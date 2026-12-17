# Daily Research — 2023-11-15

**规范：** V3
**窗口：** 2023-11-14 ～ 2023-11-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T10:56:37+08:00

## 1. 结论

本窗 27 个家族通过独立复核：17 个首版、8 个重要修订、2 个接口兼容改动。主要取舍是较强教师不保证学生更好、扩散量化要结算误差沿采样轨迹的累积、局部排队实验不等于整链 SLO。Fovea 的近细远粗、容量边界和速度—质量取舍已有章节覆盖，本窗不重复写 Books；不可用于结论的原件缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 当窗 Research 21 个 slug、两份 payload 各 20 个旧日期 | 已检查 | 只限实际切片，不覆盖其他发布渠道 |
| SRC-ANTHROPIC | Newsroom 主题 11-05/11-21 邻界、Research 精确 CDX 空 | 受阻 | 缺同期 Research 日期索引 |
| SRC-GOOGLE-AI | 11-14 Mirasol 博文和 v2 去重；GraphCast/AI & Law 范围排除 | 受阻 | 缺 DeepMind/Research Publications 历史切片 |
| SRC-META-AI | FAIR 目录及当窗主题日期查询、两侧官文 | 受阻 | 缺同期 FAIR 可枚举原件 |
| SRC-QWEN | 默认支当窗五条，核 #632 Pydantic 修正与同日词表文档 | 受阻 | Blog 同期目录未恢复 |
| SRC-DEEPSEEK | DeepSeek-Coder 同窗三条、作者 1.3B 制品前序记录 | 受阻 | 其他技术发布历史切片未恢复 |
| SRC-MOONSHOT | Kimi 长上下文、原版制品与发布日期切片 | 受阻 | 无同期发布日期目录 |
| SRC-TENCENT-HUNYUAN | 延续暂停，未访问 | 受阻 | 仅授权恢复后重开 |
| SRC-ZAI | ChatGLM3 默认支核定五条本窗，#285 SDK 兼容 family 进正文 | 受阻 | 缺 Research 的同期切片 |
| SRC-BYTEDANCE-SEED | 带 locale 的响应声明 12、无实体数组；非作者重取 US 请求实见 11/12、无下一页 | 受阻 | 已见实体均无本窗目录日期；仍缺第 12 个实体与同期目录 |
| SRC-BAIDU-ERNIE | 当前默认支历史切片无条目，技术博客同期档未恢复 | 受阻 | 缺同期技术发布切片 |
| SRC-XIAOMI-MIMO | [小米官方里程碑](https://www.mi.com/global/about/) 载 MiMo 2025 年发布 | 不适用 | 不否定其他小米研究 |
| SRC-MINIMAX | Abab、语音/语言机制按日定点检索，档案 CDX 空 | 受阻 | 缺可定日的早期公告或制品 |
| SRC-ARXIV | [当窗 New/Cross/Replace 原榜](../_sources/daily-20231115/DISCOVERY.md)，#1–547/#548–634/#635–987，具名主题及父版对照 | 已检查 | #806 实现归属保留，只检查合同范围 |
| 表外：[SC23 日程](https://sc23.conference-program.com/) | Denver 11-13 09:00 至 11-14 09:00，收加速器/内存系统议程并辨 TensorRT-LLM 预告窗外日期 | 已检查 | 议程不等新论文或制品首发 |
| 表外：[Defog SQLCoder](https://huggingface.co/defog/sqlcoder-34b-alpha) | 精确提交时间换算落 11-15 BJT | 已检查 | 不是 11-14 本窗权重或 model card |

[机构入口、聚合口径及外部恢复条件](../_sources/daily-20231115/INSTITUTIONS.md)。

## 3. 候选与判断

先列日期与具体证据已定位的候选。完整首批及首轮代表排除见 [DISCOVERY](../_sources/daily-20231115/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Capacity Gap v1](https://arxiv.org/html/2311.07052v1) | 2023-11-14 | 教师和学生容量差不能只用教师质量解释；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度) |
| [ViLMA v1](https://arxiv.org/html/2311.07022v1) | 2023-11-14 | 视频反事实和前置能力成对计量，独立对照静态模态；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ElasticLM v1](https://arxiv.org/html/2311.07204v1) | 2023-11-14 | 压缩模型的计算容量和队列调度联合决定工作点；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#admission-也可以联合选择-modelquantization-与-placement) |
| [IndexMAC v1](https://arxiv.org/pdf/2311.07241v1) | 2023-11-14 | 结构稀疏索引消费从访存改为寄存器间接读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PCR / QDiffBench v1](https://arxiv.org/html/2311.06322v1) | 2023-11-14 | 逐段校准随量化采样轨迹传播的误差，并分开逼近原模型与任务质量；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#加速后的输出必须与未加速轨迹建立一致性边界) |
| [CREA-ICL v1](https://arxiv.org/html/2311.06595v1) | 2023-11-14 | 跨语种搬示例在分类和生成有不同收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [In-context Vectors v1](https://arxiv.org/html/2311.06668v1) | 2023-11-14 | 分离普通格式/风格示例与在线上下文，比较语义保留的取舍；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Trusted Source Alignment v1](https://arxiv.org/html/2311.06697v1) | 2023-11-14 | 把 source-label、提示设定与响应解析分开作为评估条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [General-Purpose Speech Abilities v1](https://arxiv.org/html/2311.06753v1) | 2023-11-14 | 音频 embedding 避免单一转写 bottleneck，按 WER 切片控制级联比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MetaMix v1](https://arxiv.org/html/2311.06798v1) | 2023-11-14 | 将位宽选择与训练权重分开以控制搜索中的激活漂移；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FLAMES v1](https://arxiv.org/html/2311.06899v1) | 2023-11-14 | 区分按答复模型留出与按提示留出，检验评分器可迁移的范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ExpNote v1](https://arxiv.org/html/2311.07032v1) | 2023-11-14 | 用整理后的训练轨迹经验替代仅检索原样例；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Fovea Transformer v1](https://arxiv.org/html/2311.07102v1) | 2023-11-14 | 同一次注意力用距离决定读取粒度，而非只决定是否丢弃；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT [Ch22](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接) |
| [Volcano v1](https://arxiv.org/html/2311.07362v1) | 2023-11-14 | 消融表明直接用改写可能退化，修订需另作接受判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LM-Polygraph v1](https://arxiv.org/html/2311.07383v1) | 2023-11-14 | 用访问权限和拒判指标分开比较生成不确定性估计；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AMBER v1](https://arxiv.org/html/2311.07397v1) | 2023-11-14 | 不用 LLM judge 的评价把生成中对象漏报与判别中的虚报分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SPHINX v1](https://arxiv.org/html/2311.07575v1) | 2023-11-14 | 全图和细粒局部图块共同进入视觉读口，代价是序列人口增长；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Divergent Token Metrics v2](https://arxiv.org/html/2311.01544v2) | 2023-11-14 | 重要修订 v1→v2 修正理论的参照分布和稀疏统计分母，补具体量化判别对照；不重复评分 | 深入完成 | 仅报告 |
| [Ghostbuster v2](https://arxiv.org/html/2305.15047v2) | 2023-11-14 | 重要修订 v1→v2 增加仅真人文本的非母语分层，暴露错误指控边界；不重复评分 | 深入完成 | 仅报告 |
| [Qwen 默认支合入 #632](https://github.com/QwenLM/Qwen/commit/91675cbcd4.diff) | 2023-11-14 | 服务端流式序列化支持两代 Pydantic 方法并保留缺席字段处理；2 + 2 + 1 = 5 | 深入完成 | 仅报告 |
| [ChatGLM3 默认支合入 #285](https://github.com/zai-org/ChatGLM3/commit/2f95d814b02ff133037f069531c248935d1a4155.diff) | 2023-11-14 | SDK 升级同时改变 completion 调用及响应读取边界；2 + 2 + 1 = 5 | 深入完成 | 仅报告 |
| [Tighter Bounds on the Expressivity of Transformer Encoders v3](https://arxiv.org/html/2301.10743v3) | 2023-11-14 | 重要修订 v2→v3 修正计数公式所识别的语言；不重复评分 | 深入完成 | 仅报告 |
| [Theory of Mind Might Have Spontaneously Emerged in Large Language Models v5](https://arxiv.org/pdf/2302.02083v5) | 2023-11-14 | 重要修订 v4→v5 重报有真假信念控制的评价结果，模型分数改变；不重复评分 | 深入完成 | 仅报告 |
| [Learning to Generate Better Than Your LLM v2](https://arxiv.org/html/2306.11816v2) | 2023-11-14 | 重要修订 v1→v2 增加偏好摘要下的 guide roll-in 对照；不重复评分 | 深入完成 | 仅报告 |
| [RTLLM v3](https://arxiv.org/html/2308.05345v3) | 2023-11-14 | 重要修订 v2→v3 增加更强底座的自规划对照并保留功能退步；不重复评分 | 深入完成 | 仅报告 |
| [Are Language Models Worse than Humans at Following Prompts? v2](https://arxiv.org/html/2301.07085v2) | 2023-11-14 | 重要修订 v1→v2 扩展新版 GPT 对人类提示行为比较，保留分项反例；不重复评分 | 深入完成 | 仅报告 |
| [Style Over Substance v3](https://arxiv.org/html/2307.03025v3) | 2023-11-14 | 重要修订 v2→v3 加入裁判一致性的成对范围及 tie 处理；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Capacity Gap v1](https://arxiv.org/html/2311.07052v1)

§3/Fig. 4 的 pilot 固定 OpenWebText 比较 GPT2/Pythia 不同教师规模并从教师裁剪学生，使用 WikiText2 PPL 和 LAMBADA 最后 token 准确率。保留同一研究中学生变大与教师变大两个轴，不宣布最优倍数。§4.1/Table 3 中 MiniMA 3B 使用 Llama2-7B 与来自 13B 的变体，在 MMLU 28.51 对 26.82、CEval 持平；换教师也会换裁剪来源，不能归因为纯教师 logits 或容量比。App A 训练 compute 包含教师前向但为公式估计且含推测 token 数，不当实测成本。Ch28 此节已经把 child 初始化与 teacher 身份分开，并明确较强 teacher 未必在每个阶段都好；本次反例不另立同义书段。

### [ViLMA v1](https://arxiv.org/html/2311.07022v1)

§4.3/Table 2：P 验前置识别能力，T 验反事实区分，P+T 仅在两者都正确时计成功；不能把 P+T 当成 T 对齐能力的单独测量。CLIP 的静帧控制在部分关系和动作上强于视频模型，但并非按所有任务维度均胜，capability gate 也受 caption 与对象识别难度。仅报告此评价口径，不把平均差当所有模型无时序能力。

### [ElasticLM v1](https://arxiv.org/html/2311.07204v1)

§4.1–4.3 构造按层/宽度变化的预训练子模型，每步遍历多个子配置并积累梯度；调度按队列人数和单请求处理耗时估时延，这不是动态 batching 的条件期望。§5.3 用单 Intel i7 的 120 秒负载模拟，前 50 秒并发升到 100，为只观察 query embedding 免去 passage search；未测整链 P99 或产品 SLO。§5.4/Table 8 的同档 ElasticDenser 对照中，大教师本身 NQ R@5 更高（73.0 vs 70.7），相同 50% 学生反为 65.2 vs 67.2，只作本系统受限对照，不并入另一家族的 scaling 估计。Ch56 已有按请求、预认证质量、容量和 deadline 联合选模型大小，以及仿真不得代服务验收；Ch28 另有按预算选择 nested 子模型的训练分支。本结果作为早期检索案例，不重复写书。

### [IndexMAC v1](https://arxiv.org/pdf/2311.07241v1)

§III/§IV/Fig. 4–5 在 gem5 向量单元模型上比较 row-wise SpMM 与间接向量寄存器取数，双方用 B-stationary 并展开循环；1:4/2:4 ResNet50 等 CNN 层结果不换成实体芯片或 LLM SLO。降低从内存装载次数与功能正确为不同验收；需另外看模型重训、密度、指令调度与硬件面积，不能从局部 kernel ratio 外推。

### [PCR / QDiffBench v1](https://arxiv.org/html/2311.06322v1)

§§3.1–3.2 的离线校准读取此前量化步骤产生的中间状态，并与改变部分时点的激活精度分账；§4 把 FID-to-full-precision 和 FID-to-COCO 区分，前者不是图像质量真值。Stable Diffusion v1-4 COCO 校准消融 Table 5，W4/A8 的 FID-to-FP32 基线 25.29、加入放松 15.63、再加入逐段校准 14.25，CLIP score 则 26.21→26.35→26.48，不能用 CLIP 近似漂移；Table 2 SDXL 768² 另为不同尺度。校准、较高精度计算与 kernel 开销均需计，不给同质量部署 SLO。Ch24 已分开步内与跨步误差、离线 FP/quantized 配对校准和在线修正，并说明对 FP 的分布差不是真实质量；这里不引入第二套书稿框架。

### [CREA-ICL v1](https://arxiv.org/html/2311.06595v1)

§3 以跨语种相关样例作为提示上下文；§5/Table 1 中 SentNoB 的 BLOOMZ-3B F1 为零样例 0.34、取 1/3 个 0.44；Table 3 的 QA 反侧为罗马尼亚语 F1 49.39→20.93（3 例），摘要也不是始终改善。样例语言、任务和底座语言覆盖会影响接受，不据此定所有生成任务的跨语种最优策略。

### [In-context Vectors v1](https://arxiv.org/html/2311.06668v1)

只审普通风格任务：§4.2/§5.2/Table 4，Llama-7B、五个演示的正式度分类 32.96→48.30（标准 ICL→ICV），而参考 ROUGE-1 83.85→80.23、BERTScore 93.61→92.81；输出风格更中目标不等语义更忠实。没有等部署计算/版本迁移对照，若改底座或 style classifier 则须再验，不能由试验外推所有指令或安全保证。与 Ch74 已有上下文适配对比仅保留这个无权重适配分支，不纳入攻击、绕过、激活操作配置或相关样例。

### [Trusted Source Alignment v1](https://arxiv.org/html/2311.06697v1)

§§3–5/Tables 2、4–5：20,871 条英语 claims 以来源判词映射标签，其中 6,646 条模糊标签不入二元主集；失败解析会被剔除，最大最小模型率不同。PaLM-2 XXS/S/L 的 balanced accuracy 0.51/0.72/0.80，XXS 的 TPR 0.05 不被总正确率掩盖；S 的无上下文/日期国家/搜索结果是 0.71/0.72/0.74，改变证据权限，不是同提示的纯架构对照。对已选来源的标签吻合不是独立事实认证。

### [General-Purpose Speech Abilities v1](https://arxiv.org/html/2311.06753v1)

§3/§4.3：语音表示直接进固有文字模型，相比只传单个 ASR 文本两条路径信息条件不同。Table 3 对 TriviaQA-TTS 按级联 WER 切片各抽 50 条作人评；37.5% WER 的级联与直入成功率 40%/52%，4.3% 切片都 80%。Table 2 的 reference PPL 用转写输入模型生成的目标，不是外部真值。保留高 ASR 误差时的受限反例，不外推为真实噪声、多语和流式能效。

### [MetaMix v1](https://arxiv.org/html/2311.06798v1)

Table 1 的 meta-state 先稳定不同量化分支的激活，再选位宽、训练权重。ImageNet ResNet-18 的 Table 5 报搜索 13.4 GPU 小时、2 epoch，EdMIPS 36 GPU 小时和 25 epoch；对照训练日程及 DNAS 搜索数据量不完全匹配。Table 7 的 30.1/30.3G 是 BOP 而非部署 latency，附录同权重初始化的 N2UQ 复现差异保留；不外推 LLM 或实际低比特 kernel。

### [FLAMES v1](https://arxiv.org/html/2311.06899v1)

只取评分器的非操作性证据。[Table 6](https://arxiv.org/html/2311.06899v1#S6.T6) 的测试集留出两种答复模型，但沿用同一批提示，不能据此判断评分器能否迁移到新提示。测试总体准确率 RoBERTa-Large 为 77.4%、Base 为 76.4%；Large 在 fairness 最低等级标签的召回率仅 12.8%。不以总分代替分标签召回或通用安全判断。Ch66 已要求分别验证跨提示与跨模型表现，故仅报告。

### [ExpNote v1](https://arxiv.org/html/2311.07032v1)

§§3–4/Table 2：在 CLUTRR，同为 128 条记忆，检索原案例 49，检索抽象经验 61；禁用 35 并非同样例预算，保存正、负经验只用其中子集也不能当等容量。比较反映提示消费表示的成本和效果，不验证生产 agent 反馈可信、无额外调用成本或跨任务稳定泛化。

### [Fovea Transformer v1](https://arxiv.org/html/2311.07102v1)

§2/§3.4/Fig. 3 用距离决定读取多尺度树中哪层聚合表示，同时保留近邻细粒输入。§2.2 中选中节点的覆盖区间拼接无重叠，并不表示构建树时各节点区间无重叠；原方法两侧对称，不是因果 decode 的可见性协议。Multi-News 大模型 1k–8k batch 1 的训练吞吐与显存图显示长输入更有利，不能外推到连续批处理的 decode。Table 4 的另一任务 Fovea RL 46.08 低于 LongT5-xl 的 46.67，部分 baseline 来自他稿且非同训练预算；粗表示遗漏稀疏证据不能用 ROUGE 均分免验。[MODEL-LONG-CONTEXT](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接) 已直接说明近处原 K/V、远处逐 token 降宽或聚合代表、可见权限与远处细节分别验收；Fovea 是早期非因果实例，不独立改书。

### [Volcano v1](https://arxiv.org/html/2311.07362v1)

§3.2 的反馈教师使用文本化图像信息和参考答，推理时无金答案，训练和部署权限不同。§4.4/Table 4 的 MMHal-Bench：只预测 2.45/0.52，无接受判断地提交重写 2.33/0.56，完整 2.60/0.49（分数/幻觉率）。额外回合增加推理成本，判分基于另一个模型和提供的对象信息；不由自述反馈认证正确或与初答独立。

### [LM-Polygraph v1](https://arxiv.org/html/2311.07383v1)

§§3、5–6 将可取 logits/hidden states 与只可多次采样、比较输出的方案分组。Table 2 的 Vicuna 最大序列概率 PRR 在 AESLC 的 ROUGE-L 标签下为 0.24，在 XSum 的 BERTScore 标签下为 -0.18，评价排序强依赖任务和“质量”参照。多次采样另计请求和时延，拒判质量不代表校准概率，更不是事实真实性。

### [AMBER v1](https://arxiv.org/html/2311.07397v1)

§3.2 用对象标签、同义词表和词法抽取算生成 CHAIR/Cover，再用标注的对象、属性、关系做判别，不混用分母。Table 3 的 InstructBLIP 判别 F1 82.6 高于 CogVLM 80.0，生成 CHAIR 10.3 反高于 CogVLM 7.9（低更好）。GPT-4V 只抽一部分，语言变体和未标实体仍会改变分数，不能说规则测量等于完整视觉真实性。

### [SPHINX v1](https://arxiv.org/html/2311.07575v1)

§3.1–3.2/§4.2：共享全图和局部图块，基础、1k、2k 档分别 289/1,445/2,890 视觉 token，有细读能力也加 attention/显存预算。Table 2 的 2k 不能全面战胜 1k，部分 benchmark 下降、另一些上升；训练任务、权重和读口混合，未对所有机制提供等计算拆分。结论限定为可能的视觉预算分配，不主张通用分辨率增益或免费延迟。

### [Divergent Token Metrics v2](https://arxiv.org/html/2311.01544v2)

[v1](https://arxiv.org/html/2311.01544v1) 已给 FDT、SDT、DPPL 和训练费用；不重报。v2 §3.5 Prop. 3.3/App A 将上界参照从标注序列的 PPL 更正为 base completion 的 DPPL：贪婪不一致时参考 token 的候选概率不高于一半，所界的是固定参考历史下的不一致数，不是两条自由采样序列的等价。§4.2 把“超过 90% 稀疏”的 40 项明确为 160 个 attention 组件中的 40 项，而 §4 开头仍用全模型 280 组件作为分母；前者给 attention 内部比例，后者不能替代它，不能把两行相减成修剪效果。App E/Figs. 10、13 补 Llama2-7B 的组件与搜索对照，保留 16 A100 GPU-days 属原有搜索成本，非量化后服务延迟。不把早期 FDT 当任务能力或确定性无损判定。

### [Ghostbuster v2](https://arxiv.org/html/2305.15047v2)

[v1](https://arxiv.org/html/2305.15047v1) 已有 detector 和跨文本域结果。v2 §8/Table 6 新增三个人类文本切片，TOEFL 11、Lang8 各 1,000，另有 91 篇 TOEFL；全为人写，正确率仅反映真负类识别，不能从这个分母估计 AI recall 或部署 precision。91 篇的中位长度 104、TOEFL 11 为 315，长度/来源与语言背景相关，非单因果。只报告误判和独立取证边界，不采规避细节，也不用分类器批准自动惩罚。

### [Qwen 默认支合入 #632](https://github.com/QwenLM/Qwen/commit/91675cbcd4.diff)

默认支 17:07:16 BJT 的 diff 仅 `openai_api.py`：用两代 Pydantic 序列化 API 的兼容分支，三处 stream chunk 都保留显式省略未设置字段；消费方需验分块与缺席字段，不是权重、Tokenizer 或 HTTP 端点兼容性声明。未运行历史依赖矩阵、没证明逐字节一致或所有 API 行为；作为版本化接口纠错仅报告。

### [ChatGLM3 默认支合入 #285](https://github.com/zai-org/ChatGLM3/commit/2f95d814b02ff133037f069531c248935d1a4155.diff)

默认支 18:10:24 BJT 的父线 diff 汇聚同窗三项 SDK 迁移，修改的是示例调用层与依赖：构造 client、对象读取替代字典判断、处理 stream 中无文本增量；根依赖与示例最低版本分别为 1.0/1.2。无 server 处理和模型变动，也不证明新客户端协议全量兼容。此事件不是 11-11 的训练模板纠错，也不是前日只列未锁定依赖；未运行样例。

### [Tighter Bounds on the Expressivity of Transformer Encoders v3](https://arxiv.org/html/2301.10743v3)

[v2](https://arxiv.org/html/2301.10743v2#S5) §5 证明中，两处计数谓词都指向 0，因此仅计数子句对任何二进制串都能以其 0 的数量满足；与不变的顺序条件合起来只限制 0 在所有 1 前，`001` 是反例。v3 把第二计数改为 1，连同顺序条件才识别 `0^n1^n`。§4 的普通 0/1 等数量示例在 v2 已正确，不能把两处混用。本窗保留证明实例纠错，不声称提高 encoder 表达能力、覆盖现代 decoder 或改变训练机制；版本说明另提附录/§8.1 勘误，不据 HTML 宣布 PDF 其他格式都没变。

### [Theory of Mind Might Have Spontaneously Emerged in Large Language Models v5](https://arxiv.org/pdf/2302.02083v5)

[v4](https://arxiv.org/pdf/2302.02083v4) 到 v5 PDF 的结果段及 Fig. 3 报 ChatGPT-3.5-turbo 35%→20%，GPT-4 90%→75%。v4 **已**有真信念控制、反转、全组 16 prompts 同过，不能说 v5 首次引入，或把作者对更早版本的归因直接套到 v4→v5。新版重报题目与控制下的读数，不是模型迭代或两个人群的对照；未独立对齐两次实际 API 输出日志和全部逐题改动，不从分数识别单一因果或人类心智等价。

### [Learning to Generate Better Than Your LLM v2](https://arxiv.org/html/2306.11816v2)

[v1](https://arxiv.org/html/2306.11816v1) 已有 guide 作为 prefix 起点或结尾专家的不同角色；v2 §6/Table 2 新增同一 GPT-J/LoRA 摘要场景，普通 PPO 与 guide roll-in 的模型裁判 win rate 54.25%→55.01%，Best-of-8 下 57.53%→60.30%。单 seed 且裁判是 Llama2-13B-Chat，不当真人偏好；AggreVaTeD 不一定胜 PPO，也不能把增加推理采样收益都归训练。App C.1 的 KL 系数从 v1 的动态叙述改为 v2 固定，CommonGen App C.4 训练步数和批也变化，禁止跨版拼同配方。

### [RTLLM v3](https://arxiv.org/html/2308.05345v3)

[v2](https://arxiv.org/html/2308.05345v2) 已有语法、仿真功能及综合质量分级。v3 Table III 新增 GPT-4 加规划的列。每题五次独立生成，语法数是通过次数，功能勾是至少一个样本过测试；多一个通过语法的设计也可能仍不过功能，且某分项加规划从功能通过转为未过。Table IV 的 PPA 没列新配置，不能把较好的功能汇总当实际芯片 PPA、大规模设计或生产质量证书。

### [Are Language Models Worse than Humans at Following Prompts? v2](https://arxiv.org/html/2301.07085v2)

[v1](https://arxiv.org/html/2301.07085v1) 已有众包与较早指令模型的比较。v2 §2–4/Fig. 2 在同一 NLI 对照加入 GPT-3.5/4，GPT-4 整体在非目标指令条件更接近人类，但方差高：单个释义子条件人类 NLI 得 0，GPT-4 得 1，反而说明该切片模型更常做原任务而非按表面指令。不是高 NLI 准确率即更会按要求；NLI 评估口径、人类按指令汇总与模型按题汇总也非同方差。不能由此归因 RLHF 或推出普遍人类对齐。

### [Style Over Substance v3](https://arxiv.org/html/2307.03025v3)

[v2](https://arxiv.org/html/2307.03025v2) 已做双向顺序、长度/事实错及多维 Elo，不重报。v3 Table 3 的增量是包括 tie 的成对 Cohen κ：GPT-4/Claude-1 0.51，含专家的比较覆盖 200 场，GPT-4/专家 0.09。它测同样任务内标签一致超出偶然程度，不等准确率；与去 tie 的原始 agreement 不是同指标，题目和裁判变化也不保证数值迁移。

## 5. 缺口与下一步

- 本窗终态保留项：[MVDiffusion v4](https://arxiv.org/html/2307.01097v4#S4.SS2) 与 [v5](https://arxiv.org/html/2307.01097v5#S4.SS2) 的深度条件支路描述变动，不能由主表相同或项目页标注判断实际使用了哪一版训练/权重。缺精确版本与训练实现的归属；只有取得可匹配两版的训练快照、权重或作者勘误，才重开 #806，不当成本窗已经变化的实现证据。
- 本窗终态保留项：外部缺档按 [机构来源](../_sources/daily-20231115/INSTITUTIONS.md) 的原件与日期条件定点重开；Seed 实见 11/12，缺一个可辨识且带日期的实体，混元只在用户授权恢复后重开。均不用于正面证据，不进入 Books，不支撑无遗漏断言。

## 6. 复核

复核者：历史批次主对话（非本日作者）

结论：通过

独立重取 987 项同期 CS 总榜，散列与记录一致，25 个 arXiv 家族都在本窗公告；以主题、版本和具名排除检查范围，不把全榜变成全文队列。实际重取 OpenAI payload、Seed US 原件及两仓提交/PR 差分，分开 Qwen 服务端序列化与 ChatGLM3 客户端兼容，核实 #285 的公开提案早于本窗而合并落窗。对读 §3–4 确版必要证据，重点校正 Transformer §5 的 `0^n1^n` 计数证明、Divergent Token Metrics 同时存在的两个分母，以及真信念协议在父版已经存在。Mirasol v1/v2 静态正文和数学文本去版签后同散列，博文未构成新的核心贡献；RCACopilot 两版所证部署仍为诊断采集、不授根因预测。MEGAVERSE 没把污染试验补到新增集，FLAMES 则改判按评分留出边界非操作性纳入；只用评分器分层证据，不纳入规避内容。核 Ch22/24/28/56 的既有具体规则，无本日 Books 写入；必要归属缺失依 §5 隔离，不对覆盖无遗漏背书。未运行模型或复现实验。
