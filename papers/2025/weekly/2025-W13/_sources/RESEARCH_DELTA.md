# W13 具名研究差额

只查 [经日期归属核对的项目](LEGACY_DATES.md) 及直接相关对照，不按旧稿评分或所有分类命中展开。下面的原件均固定在 v1；较晚 repo 默认分支只可作入口或公开先后线索。已在 [Daily](DAILY_REUSE.md) 处置的不是新候选。

## 可采用的窄命题

| 原件 | 采用、反证及证据权限 |
| --- | --- |
| [FFN Fusion](https://arxiv.org/html/2503.18908v1#S3) | §3 Eq.4–5 先得到一串不含 Attention 的残差块，融合组各 FFN 共享最后一层的归一化和同一输入，各增量写回一次残差。Theorem 3.1 的权重拼接与并行求和等价，不是原串行函数等价。§5.1 表 4，Puzzle-49B 的 26→3 不新增训练时 MMLU 80.73→80.39、MT-Bench 8.87→8.30；加蒸馏到 80.56／9.00，费用另计。§5.2 图 5 删层对照和 §5.3 表 5 末层敏感性排除“任意层可并”。§4.2 的 49/50 层受单 GPU 显存限制分成四段；8×H100 TP8 单用户 63.38→70.92 tok/s 是作者 pre-/post-fusion 两个模型，后者还涉及后续训练，不用来证明融合独因或运营性能，不采用与原始 405B 的混合倍率。 |
| [CFG-Zero*](https://arxiv.org/html/2503.18886v1#S4) | §4 Eq.10 局部最小二乘是在无条件速度 `u` 的一维张成逼近条件速度 `c`；`u≠0` 时数学解为 `s=(u·c)/(u·u)`，只最小化 surrogate，不证明真实场最优或 exact runtime 用了这一式。v1 HTML Eq.11 分子与之不一致；v1 Eq.7 后参数定义也不采用。零化早期 ODE 速度不是把初始 latent 设零。§4.3 表 1 400M class-conditional Flow Matching/ImageNet-256 在第 160 epoch 已出现 Zero-Init FID 2.85 vs CFG 2.84、sFID 4.97 vs 4.56；正文 “up to” 以确表为准。表 2 另用 700M SiT-XL，不把它和表 1 串成同训练曲线，Flux 的 CFG-distilled 情况也不通用。 |
| [CoMP](https://arxiv.org/html/2503.18931v1#S3) | §3.1 保原图宽高比并适配位置表示以保高分辨率细粒度；§3.3 图 3 用冻结 LLM 词嵌入作为原型，把视觉全局表示与无图前缀的文本表示投影成分布另做交叉熵。分清分辨率、对齐监督和数据量。§4.5 表 5 row 4→5，DocVQA 55.3→67.7；row 7→8 加 alignment，DocVQA 75.0→75.9、ChartQA 65.2→66.7，AI2D 则为 62.0→61.9。只是 SigLIP-SO400M/Qwen2.5-0.5B 顺序更改，不是全因子对照或 DINOv2/任意 encoder 保证。 |
| [Video-T1](https://arxiv.org/html/2503.18942v1#S3) | 比较独立重采样与按已生成前缀剪枝继续的搜索；增加候选、选择评分与续生成须分账。表 1 的三个 GFLOPs 对照只针对相应方法/模型假设，不等端到端耗时；表 2 比较同模型启用 TTS 后 VBench 局部变化，评分目标和报告指标接近，不能视为独立质量认证。NOVA 的改善有限。只有独立评分和完整候选预算才适合决定启用，不报倍率和 Pareto 最优。 |
| [FAR](https://arxiv.org/html/2503.19325v1#S4) | §4.1/4.2 帧间因果，单帧 token 内可全注意，按帧进行连续流目标并用清洁上下文缓解噪声训练与条件推理间差异；不是像素逐 token 自回归。§4.3 Eq.5 inference-only 在线性时间距离上惩罚 logits；另以粗化远帧 patch 保近帧高分辨率，远近用不同投影。减小每远帧 token 数不等总上下文占用常数，时间先验过强可伤长距线索。Fig.6–7 与相应 short/long 表仅限作者任务。当前 [作者仓库](https://github.com/showlab/FAR) 明记多级 KV 更新为 04 月，不引入 v1 本周证据。 |
| [VBench-2.0](https://arxiv.org/html/2503.21755v1#S3) | §3 把基本画面/提示符合，与物理、常识、人运动等细分失败分开；各维度用不同评分器，含筛验和重复问法，并非单一总分判真。§4.2 Fig.5 验证量是该维度的**模型级胜率**与人类相对偏好相关，不是单样本判别准确率；Tab.3 四套模型的输出 FPS/时长不同，附录 I 成对胜率平手计半分。不能把相关性扩展为真实物理、生产参考或公平统一排行榜。 |
| [LeX-Art](https://arxiv.org/html/2503.21749v1#S3.SS3) | §3.3 Alg.1 OCR 词项与目标做最小成本匹配并对未匹配项加惩罚；附录 I 的洗牌和随机编辑对照只是证明该构造测什么（不是 0–1 分数）。顺序/版式没有被该匹配覆盖，OCR 错误也会入账，所以和 OCR recall、字序/布局及视觉质量分开。§4 的 LeX-Lumina 数据规模和 enhancer 切片是本方法受测条件，不能由评分证明复杂排版、所有语种或合成数据普适改善。 |
| [Video SimpleQA](https://arxiv.org/html/2503.18923v1) | §2–3 表 1/图 2 给参考答案的外部证据链接，视频识别/跨时序定位与外部事实对齐是不同验证对象；表 2 除正确率还分错答、未尝试、尝试后的正确率。GPT-4o-0806 对回答里的非矛盾缺项可判未尝试，后者并非总集合分母，不用高 CGA 给所有请求签正确。问答短、本文链接和打分器仍限制样本，不代表实时世界知识。不把所有题当长时序要求。 |
| [HAVEN](https://arxiv.org/html/2503.19622v1) | §4.3 表 3 同语义选项变体的 consistency 与正确率分开，各模型对二选/多选的差异很大；§4.4 图 4 按视频长度、帧数、题长做经验切片，有局部非单调，不等因果证明“多看帧导致幻觉”。与 Video SimpleQA 的外部可追溯事实是互补，不合计两个 benchmark 的分数。 |
| [Reasoning to Learn from Latent Thoughts](https://arxiv.org/html/2503.18866v1#S3) | §3.2 将同一离散文本空间的合成思路 Z 和文段 X 配对，用标记与前后顺序区分预测思路和按思路学习正文，仍是 next-token 训练；不是另一个词表或不产 token 的隐状态。§5.1 TinyLlama-1.1B 的 480M 原始 FineMath/8B CPT token 对照，GPT-4o-mini 生成约 1.1B 思路，WRAP-CoT 约 1.3B 合成与其不同。表 1 将训练时随机混配及推理时抑制 Z 分开列，前者同时动了配对和表示，后者改变 few-shot 格式和解码资格，不能隔离“存在真实潜在思维”或成本独因。Raw-Fresh 已买到 8B 唯一原文，也是不同路径。训练预算匹配不等 teacher 和推理成本匹配。不采用另一组自生成 EM 的普适结论。 |
| [Lumina-Image 2.0](https://arxiv.org/html/2503.21758v1#S5.SS4) | 仅补 03-28 **技术报告中的对照**，不重报 [二月仓库已有模型/演示](https://github.com/Alpha-VLLM/Lumina-Image-2.0)。§5.4 图 11 在 1024、单 A100、batch 1 分开测 solver 和 Guidance 分支；作者报告 FDPM 不稳定、TeaCache 模糊，最后采用 CFG-Renorm+Trunc，不能把省 step 或单加速项当质量保留。表 8 训练后段 DPG 上升同时 GenEval 5K→11K 有小幅回落，不证明两者单调。 |
| [SimpleRL-Zoo](https://arxiv.org/html/2503.18892v1) | 仅保 03-25 v1 对多种未对齐 base 的受限对照，不能重称 [SimpleRL-Reason](https://github.com/hkust-nlp/simpleRL-reason) 项目发明或 Zero RL 首发。§3 表 1 明写 greedy 基线与温度/Top-p 训练后结果口径不同；AIME24 Avg@32 才声明统一设置。长度变大、样本关联、format reward 和先验模型也要入账。适合做评估防错例，不把整表当训练净因果或宣称每底座都增益。 |
| [Reasoning SAE](https://arxiv.org/html/2503.18878v1#S4.SS3) | 只取良性数学推理切片的控件检查。表 1 同一干预 AIME 可能改善而 MATH-500 回落，且输出变长；不授“找到普适推理方向”或 score gain 纯来自解释机制。与日报 Anthropic 的 tracing 不是同家族，也不是相互复现。 |
| [ReaRAG](https://arxiv.org/html/2503.21729v1#A1) | 仅 ordinary QA：蒸馏/训练的检索观察链与闭卷答案不同。附录 A 表 4 的 MuSiQue 小样本 `ACC_L` 60→66 而 EM 43→40，直接反驳全面改善；外部评分器、参考答案和每轮搜索预算要分别绑定。无无界 autonomous workflow 推广。 |
| [CaMeL 防御性命题](https://arxiv.org/html/2503.18813v1) | 03-25（[DOI 同一 v1](https://api.datacite.org/dois/10.48550/arXiv.2503.18813) `registered 03-25T03:36:43Z`，当地名义定版为北京时间同日上午）。只收可信请求确定控制面、检索和工具读入须保数据 provenance、确定性执行器以 capability policy 核准 effect 的分责。它依赖受信入口、工具/策略范围和对实际副作用的覆盖；作者明示不改控制或数据路径的文本保真问题不在保护范围。未审或转述攻击、未跑基准、不用整体安全率。Ch72 已有固定图相对反应性控制、可信对象及 effect-time gate 的正文。 |
| [Synthetic Video Enhances Physical Fidelity](https://arxiv.org/html/2503.20822v1#S3) | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.20822) `submitted 03-26 00:45:07Z`，`updated 03-28 00:01:11Z`、`registered 03-28 01:55:32Z`，取公开日 03-28 而非提交日。§3 表 1–2 给出镜头、材质和渲染质量的差异，例低质 asset 的 spin shot 在文内结果 22.5% vs 默认 85%。§3.2–3.4 分开合成标签与额外参考模型，后者还要完整推理费用；人的可见伪影、关键点检测与 COLMAP 只约束各试验定义，不授权物理真值或机器人执行。旧稿只以概括得分排除，v1 的真实负面对照足以改变对合成质量轴的判断。 |
| [OlymMATH](https://arxiv.org/html/2503.21380v1#S3) | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.21380) `submitted 03-27 11:20:17Z`，`updated 03-28 00:46:17Z`，`registered 03-28 02:09:14Z`。03-28 同题双语，采用 T4–5 的部署语言检查，不用题库更难或尺更大直接准入。DeepSeek-R1 的 hard 子集英 21.2、中 16.1，但不是所有学科同方向，o3-mini 仅三次、不算 Cons@10；T6 星号跨来源不可直接作预算配对。§3.4 明示猜中不等证明；字符长度不当 token 或成本。 |

## 代表排除／限证

- [Think Twice](https://arxiv.org/html/2503.19855v1#S3)：重复喂入上一解答的局部经验，不加入候选。§3 表 2 的逐轮长度下降不等合计变短，且 §3.1.2 只限制每次最大输出；没看到等总预算与最佳单轮比较。也有正确→错误的样本，不说保证自修复。
- [ReSearch](https://arxiv.org/html/2503.19470v1#S2) §2/3 的普通多跳 QA：环境观察不计生成 token loss、最终答案加格式反馈，图 3 的生成长度不含检索文本；已经有更早 [Search-R1 v1 §5.4/T4](https://arxiv.org/html/2503.09516v1) 的同类掩码与同模型特定消融。新 7B/32B 配方的不同模型与 reward 不能作为更通用的验证，未见隔离新设计的实验，不按新机制重收。
- [LEGO-Puzzles v1](https://arxiv.org/html/2503.19990v1#S4.T4) 的提交 03-25，而 DOI 更新／注册是 UTC 03-27，归北京 03-27。该日 [Daily 定点筛选](../../../03/_sources/daily-20250328/DISCOVERY.md) 已按步数与任务难度混杂排除；不重复评价。同日 [Dr. GRPO](../../../03/28/README.md#4-证据与知识整合) 已采用。
- [LLM Agent Survey](https://arxiv.org/abs/2503.21460v1) v1 DOI 03-28 才成公开证据，是二次分类，不提供新区分的执行测试。旧稿另列 [AI/Robot Scientists Perspective](https://arxiv.org/abs/2503.22444v1) 及 [GUI Agent Survey](https://arxiv.org/abs/2503.23434v1)，DOI 注册分别 03-31T01:55:45Z 和 04-01T03:29:32Z；未发现早期可见替代原件，不以 03-28/30 提交改回 W13，且前者属 Science 暂缓范围。
- [Embodied-Reasoner](https://arxiv.org/html/2503.21696v1#S5) 表 2 是作者流程在报告环境下的联合任务结果，对比部分接口和评测规模不一；暂排“证明可迁移闭环控制”，只在能单独支持导航/停手/oracle 动作控制的差额时重新反审。
- [TBA](https://arxiv.org/abs/2503.18929v1) 与 [LookAhead Tuning](https://arxiv.org/abs/2503.19041v1)：不进入需要攻击、对抗生成或复现的部分，不采用混合汇总数字作防御证据。本稿不为这两项建立工作流、不展开攻击设置。只有能独立读到普通训练差额或非操作性的防御边界且能和敏感材料彻底分离才重判。
- 旧稿七个 04-01、两个 03-31 家族识别及原日期详见 [LEGACY_DATES](LEGACY_DATES.md)；按真实日期留给对应范围，不移动报道日期。Git 旧稿列 03-30 的其他近界发行也不自动迁移。检索目录中没有命中不能用于排除没有找到的材料。
