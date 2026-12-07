# Daily Research — 2025-06-12

**规范：** V3
**窗口：** 2025-06-11 ～ 2025-06-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T11:45:37+08:00

## 1. 结论

正文保留并审阅 32 个材料家族（7 项深入、25 项标准）。V-JEPA 2 把无动作视频表示训练与带动作的转移预测分开，用视觉目标操控检验后者；不是从公开视频直接习得控制。Seedance 1.0 分开设计时间/空间计算和逐镜头文本条件，公布的是一套配方而非各优化项独立的收益。SCUD 将已知事件时钟与学习前态分开；SOP-Bench 和 SafeCoT 则分别区分工具可执行与流程完成、安全拒答与正常请求放行。Ch24、Ch25 两处整合已通过独立写后复核，Agent 安全分区在 Ch72 已有覆盖；其余材料仅报告。日期未定与约定停查的原件隔离在 §5，不支撑这些结论。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 和作者 [o3/o4-mini 更新](https://openai.com/index/introducing-o3-and-o4-mini/)；[发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 查 06-07、06-10、06-12 相邻条目。 | 已检查 | o3-pro 只披露沿用 o3 和更长推理，未交代新训练/调度机制；没有可采用的独立贡献，不追日期时区。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 及 [Engineering](https://www.anthropic.com/engineering?type=research) 的模型、Agent、系统与可靠性切片，工程归档跨 04-18 到 [06-13](https://www.anthropic.com/research/multi-agent-research-system)。 | 已检查 | 06-13 多 Agent 公开技术文窗外；06-10～12 限定域/主题补搜未得落窗技术文。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/)（公开筛选至 2025 年、没有日字段），按 06-10～12 限域查 Gemini、语言/视觉模型、推理和训练。核 [05-20 版本前情](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-updates-io-2025/)、[06-06 Preview 公告](https://discuss.ai.google.dev/t/gemini-2-5-pro-preview-05-06-deprecation-notice/87512) 与 [CVPR 作者日程](https://research.google/conferences-and-events/google-at-cvpr-2025/) 的 06-11 相关 workshop。 | 已检查 | 当日 workshop 日程不是论文或新正文首公开。明确停查的单项不访问，不以已查官方入口证明该原件或其内容。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、作者 [V-JEPA 2 publication](https://ai.meta.com/research/publications/v-jepa-2-self-supervised-video-models-enable-understanding-prediction-and-planning/) 和 [同日原始公告](https://about.fb.com/news/2025/06/our-new-model-helps-ai-think-before-it-acts/)。 | 已检查 | 同日官宣、Blog、稿件和 arXiv 不重复计数；首次发布 PDF 的当前 CDN 返回 403，精确 v1 和作者 Blog 可独立支撑本报告采用的机制。 |
| SRC-QWEN | [Qwen 官方归档第 2 页](https://qwenlm.github.io/page/2/)，Qwen3 Embedding 06-05 → Qwen VLo 06-26 间无匹配。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/) 与 [API 更新目录](https://api-docs.deepseek.com/updates/)；只看相邻模型、训练与系统发布。 | 已检查 | 无当窗题录命中，不视为已遍历全部实现仓库。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 的相邻 05-06 长思考模型 API 和 07-11 K2，核 [官方组织](https://github.com/MoonshotAI) 相关项目入口。 | 已检查 | 无当窗候选。 |
| SRC-TENCENT-HUNYUAN | 按已有停查约束不请求该来源或替代入口。 | 受阻 | 当前窗不作覆盖、候选或 Books 声明；仅在明确解除停查后恢复该来源。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首屏止于 2025-12，另查 [官方时间线](https://z.ai/company)、[GLM-4](https://github.com/zai-org/GLM-4) 与 [GLM-V](https://github.com/zai-org/GLM-V) 具名发布；GLM-4-0414（04-14）和 GLM-4.1V-Thinking（07-01/02）、[GLM 4.5](https://z.ai/blog/glm-4.5)（07-28）夹定分支。 | 已检查 | 两个 repo 的 4.1V 日期原口径均在窗外；首屏不是该日完整目录，使用限定域日与主题补搜。 |
| SRC-BYTEDANCE-SEED | [技术博客 Visual](https://seed.bytedance.com/en/blog_list/visual)、[原始中文公告](https://seed.bytedance.com/zh/blog/tech-report-of-seedance-1-0-is-now-publicly-available)、[论文目录具体项](https://seed.bytedance.com/en/public_papers/seedance-1-0-exploring-the-boundaries-of-video-generation-models) 和官方项目页。 | 已检查 | Seedance 1.0 技术文命中；可见下载按钮链接身份正确的 arXiv，排除同页面原始 payload 中身份不符的另一 PDF 路径。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 和 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)，相邻具名原始发布 [ERNIE 4.5](https://ernie.baidu.com/blog/posts/ernie4.5/) 为 06-30。 | 已检查 | 未发现 06-10～12 的文心技术原件，不以当前首页作为全部归档。 |
| SRC-XIAOMI-MIMO | [MiMo 官方站](https://mimo.xiaomi.com/) 和作者 [MiMo](https://github.com/XiaomiMiMo/MiMo)、[MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL)；[MiMo-VL v1](https://arxiv.org/abs/2506.03569v1) 提交 06-04，[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2506.03569) 最晚上界 `2025-06-05T01:48:26.000Z`。 | 已检查 | 具名 VL 技术报告最晚 06-05，后续 MiMo-VL 2508 更新窗外；未发现当窗新原件。 |
| SRC-MINIMAX | [技术 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[官方组织](https://github.com/minimax-ai)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)；相邻 [Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02)（06-18）和 [Agent](https://www.minimax.io/news/minimax-agent)（06-19）。 | 已检查 | 06-11 [韩国创作者活动](https://www.minimax.io/news/minimax-empowering-koreas-digital-creators) 为市场/应用合作，未披露模型或系统机制。 |
| SRC-ARXIV | [实际范围、分页、日期原字段和筛选记录](../_sources/daily-20250612/ARXIV.md)：12 个分类月页约定主题及 11 页 DOI 导航；按精确 v1 去重，与有先公开信号的作者或会议原件定点比较。 | 受阻 | 日 catchup 超过 90 天不可用；有界主题筛选与可证原件已处理，仅 §5 的七项仍缺可判定首公开日的原件。 |
| SRC-OPENREVIEW | 定点核 ICML 的 [08436 同族 PDF](https://openreview.net/pdf?id=hhhcwCgyM1) 及其公开日期字段，不扫描其他论文或停查条目。 | 受阻 | PDF 可取，但 forum 验证页与公开接口没有取回具名首次公开字段；不据截止日或正式会议日补定。 |
| 补检：[CVPR 2025](https://openaccess.thecvf.com/CVPR2025) | Google 作者日程上 Nashville 06-11 的 VLA、基础模型和多模态 workshop；补读官方会议状态、作者规则与 08210 的具名论文条目。 | 受阻 | CVF 当届入口直取曾返回 403，补读取回会议及具名记录。官方预定开放政策和公开状态日期不能钉住 08210 的精确 PDF 首公开；workshop 日程不当作论文公开。 |
| 表外：[StepFun](https://github.com/stepfun-ai/Step-Audio/blob/main/README_CN.md) | 按 arXiv 线索核 Step-Audio-AQAA 的中英文同族技术发布，未扩扫机构。 | 已检查 | 作者原始日期为 06-10，不能用 06-11 arXiv 日期界改写首公开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [V-JEPA 2](https://arxiv.org/html/2506.09985v1) | 2025-06-11 | 冻结被动视频表示、补训带动作和位姿的 latent transition，在真实视觉目标闭环区分预测与计划；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition)。 |
| [Seedance 1.0](https://arxiv.org/html/2506.09113v1) | 2025-06-11 | 将空间/时间算子和交错镜头条件分开，通过同一视频生成骨干统一 T2V/I2V；2 + 2 + 2 = 6 | 标准完成 | 仅报告：新配方与受限作者数据，未隔离影响系统取舍的通用增益。 |
| [Why Masking Diffusion Works（SCUD）](https://arxiv.org/html/2506.08316v1) | 2025-06-11 | 均匀化给已知事件取样时钟（事件可能原地不变），反向网络以计数为条件学上一状态；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先对齐预测参数化再对齐离散事件与采样时钟)。 |
| [PerfTracker](https://arxiv.org/html/2506.08528v1) | 2025-06-11 | 训练总吞吐异常时，对同函数做期望和同组 worker 差分定位，降低传输全量 profiling 的需求；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实务结果限定在作者集群、特定假设和问题集，不据此改写训练可观测性正文。 |
| [SeerAttention-R](https://arxiv.org/html/2506.08889v1) | 2025-06-11 | 将自蒸馏 block gate 从 prefill 迁到逐步 decode，结合打分、K 压缩缓存和块稀疏 kernel；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定模型、任务的近似计算与 kernel 微基准，不能拿固定稀疏预算指导一般部署。 |
| [AbstentionBench](https://arxiv.org/pdf/2506.09038v1) | 2025-06-11 | 分开评估回答正确性与不该回答的问题，暴露某些 reasoning finetune 的可靠性反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限评审和配对实验，未改变评估分账机制。 |
| [MagCache](https://arxiv.org/html/2506.09045v1) | 2025-06-11 | 对多次迭代中的 residual 幅值变化累积代理误差以决定刷新，非固定间距复用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在两种作者配置测得的复用策略与成本关系，不认定跨模型的漂移定律。 |
| [PI-LLM](https://arxiv.org/html/2506.08184v1) | 2025-06-11 | 同 key 历史覆盖值对末次值读取产生独立干扰，窗口长度不能替代覆写鲁棒性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成回忆反例，不外推人类工作记忆或长上下文一般定律。 |
| [A Good CREPE needs more than just Sugar](https://arxiv.org/html/2506.08227v1) | 2025-06-11 | 盲评可利用 benchmark 正负 caption 构造分布，而不用理解图片组合关系；2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证针对具名数据集；建议并非已验证的通用修复。 |
| [Draft-based Approximate Inference for LLMs](https://arxiv.org/html/2506.08373v1) | 2025-06-11 | 用 draft 的前瞻近似分配输入/KV 容量，改变的是目标模型可见信息而非无损投机验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：前瞻决策的局部对照，不够改写一般部署选择。 |
| [Reinforcement Learning Teachers of Test Time Scaling](https://arxiv.org/html/2506.08388v1) | 2025-06-11 | 教师直接受正确解条件约束，学生答案概率作为教师解释的密集奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：解释数据配方以给定解和小模型学生为条件。 |
| [TGRPO](https://arxiv.org/html/2506.08440v1) | 2025-06-11 | step/trajectory 相对优势分开计算后融合，改变 VLA 用环境反馈分配信用的方式；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟器和手工权重限制，不能泛化真机闭环。 |
| [DRAGged into Conflicts](https://arxiv.org/html/2506.08500v1) | 2025-06-11 | 对冲突检索证据按类型区分回答义务，不直接把事实命中等同冲突处理正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体标签集与 judge 条件下的评估。 |
| [e3](https://arxiv.org/html/2506.09026v1) | 2025-06-11 | 联动题难与 RL 训练预算并建立生成/校验探索链，比较超过训练预算的收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定数学任务、基础模型和预算条件下的外推。 |
| [Router-R1](https://arxiv.org/html/2506.09033v1) | 2025-06-11 | 将一次性路由改为观察前轮后按成本决定下一次模型调用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者代价是 token 代理，不是实际服务价格/延迟。 |
| [Understanding Task Vectors in In-Context Learning](https://arxiv.org/html/2506.09048v1) | 2025-06-11 | 单个隐藏 task vector 近似单一合成示例，不能假设它保留高秩映射；2 + 1 + 3 = 6 | 标准完成 | 仅报告：形式化只对约束模型成立，真实模型对照并非证明一般定理。 |
| [Bingo](https://arxiv.org/html/2506.08125v1) | 2025-06-11 | 将推理长度奖励按 token 内容、正确性与训练阶段解耦，而不是全程一律压短；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖外部 token 意义判别和特定数学任务。 |
| [High-Confidence Safe RLHF](https://arxiv.org/html/2506.08266v1) | 2025-06-11 | 先保守地找一个策略，再用独立数据按代价均值的可信界验收或拒绝返回；2 + 2 + 2 = 6 | 深入完成 | 仅报告：固定 proxy 人口的统计验收，不改变 Ch31 的训练约束或独立部署门。 |
| [Step AG](https://arxiv.org/html/2506.08351v1) | 2025-06-11 | 改变 CFG 在去噪轨迹中双预测的时间边界，比较只在早期加强条件与全程指导；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者的模型/步数/指标依赖，不统一替换各模型默认策略。 |
| [R-Search](https://arxiv.org/html/2506.08352v1) | 2025-06-11 | 搜索节点先显式声明依赖，再按拓扑把已就绪的异源搜索并行展开而非一串调用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用调度设计差异，不采用未匹配搜索预算的因果性能归因。 |
| [Positional Contrastive Decoding](https://arxiv.org/html/2506.08371v1) | 2025-06-11 | 同一 Llama 的原始/修改位置频率 logits 做对比，能抬高仍在候选集的远端依据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多分支的成本与短长任务反退限制应用。 |
| [AsFT](https://arxiv.org/html/2506.08473v1) | 2025-06-11 | 使用对齐参考方向作为参数微调的防御性锚定，区分任务能力和安全回归；2 + 2 + 2 = 6 | 深入完成 | 仅报告：特定参考模型与评审协议下的防御回归，不是安全不变量。 |
| [Importance Sampling for Direct Alignment](https://arxiv.org/html/2506.08681v1) | 2025-06-11 | 以截断的重要性校正显式调节离线偏好估计的分布差，与参考 KL 耦合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型规模、离线数据与偏好假设限定对照，不是 DPO 通用替代。 |
| [Design Patterns for Securing LLM Agents](https://arxiv.org/html/2506.08837v1) | 2025-06-11 | 以执行器授权、可信计划与不可信数据消费的连接边界解释可组合的防御，不依赖模型自判可信；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#控制图隔离来源约束与执行观察的组合)。 |
| [FZOO](https://arxiv.org/html/2506.09034v1) | 2025-06-11 | 在只做 forward 的低驻留内存微调中，用归一化批量估计和并行随机扰动减少查询成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：查询数、换算参数和实际吞吐不能推广为 Adam 等速。 |
| [ALE-Bench](https://arxiv.org/html/2506.09050v1) | 2025-06-11 | 公开评分反馈和独立私有评估分离；已通过编译和基本约束后仍可按预算优化分数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：竞赛与模型使用预算下的评估，不能代替真实业务算法交付验证。 |
| [SOP-Bench](https://arxiv.org/html/2506.08119v1) | 2025-06-11 | 可执行、正确完成和给定可执行时的完成率分别量化，暴露任务完成不能由工具调用成功代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟工作流、工具集和评分条件有限。 |
| [QA-lign](https://arxiv.org/html/2506.08123v1) | 2025-06-11 | 将规则判断拆成可编辑的问答及单独反馈，区分初稿与修订带来的效果；2 + 2 + 2 = 6 | 深入完成 | 仅报告：依赖预设规则、评审器、反馈算力与修订可用性，不改变部署验收。 |
| [BLUR](https://arxiv.org/html/2506.08164v1) | 2025-06-11 | 用双层优先级和局部梯度约束替代一开始给遗忘/保留损失固定加权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：优化指标和语料代理不证可验证删除。 |
| [SafeCoT](https://arxiv.org/html/2506.08399v1) | 2025-06-11 | 同一模型比较直接标签、规则模板和图文条件解释监督，分别看危险请求拒绝率与正常请求放行率；2 + 1 + 2 = 5 | 深入完成 | 仅报告：数据分布、标签与评审器限制，模板和条件解释均不是安全执行边界。 |
| [Spectral Principal Paths](https://arxiv.org/html/2506.08543v1) | 2025-06-11 | 对概念探针的逐层 Jacobian 做 SVD，方向接续与谱尺度一起决定路径贡献，不沿用固定 attention 特征空间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：识别局部表征诊断增量，不当成因果解释或泛化判据。 |
| [CoQMoE](https://arxiv.org/html/2506.08496v1) | 2025-06-11 | 用尺度重映射把逐通道量化移出共享线性核，稀疏专家与稠密 MLP 复用同一硬件路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：明确了 FPGA 上的实现选项；ImageNet 视觉 MoE 对照不改变 GPU 服务设计。 |

## 4. 证据与知识整合

### [V-JEPA 2](https://arxiv.org/html/2506.09985v1)

首先公开的依据是 [Meta Newsroom](https://about.fb.com/news/2025/06/our-new-model-helps-ai-think-before-it-acts/) 的 `article:published_time` 和结构化 `datePublished` 都为 `2025-06-11T14:30:28+00:00`（北京时间当日），并与 [作者 Blog](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/) 的同族内容一致。arXiv 归属晚一日，不用来给官宣定日；作者 publication 文件的 CDN 当前访问 403，不主张后来精确 v1 与原公告附件逐字相同。

§2/Fig.2 先用网络视频训练 masked latent prediction，§3 冻结 encoder 后以不到 62 小时 DROID 数据训练新 predictor，输入包括实际机器人操作与末端执行器状态，并结合 teacher-forcing 和短 rollout loss；§3.2 以视觉目标和预测 latent 的距离计分，优化候选动作后每步重观测。§4 Tables 2–3 的真机任务只在两套 Franka/RobotiQ、有限杯/盒任务、每条件 10 次实验验证；pick-and-place 人工指定中间图与切换时序。在 Lab 2 的单 RTX 4090，V-JEPA 2-AC 用 800 样本、10 次 CEM 迭代、horizon=1 为 16 秒/动作；Cosmos 用 80 样本、10 次、horizon=1 为 4 分钟/动作，非同预算的架构归因，不是实时控制指标。§4.3 的摄像机位姿、单视角推断、滚动误差和图像目标限制禁止外推语言指令通用控制、因果充分性或安全。§5–7 的动作识别、预判和 VQA 不是该闭环结果。[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition) 已增加被动预训练、实录动作转移、目标感知与观测反馈的案例，等写后独立复核。

### [Seedance 1.0](https://arxiv.org/html/2506.09113v1)

[作者中文公告](https://seed.bytedance.com/zh/blog/tech-report-of-seedance-1-0-is-now-publicly-available) 明示公开报告日期 2025-06-11。官方项目页显示早在 06-09 的排行榜快照，不能作为报告已经公开的证据；arXiv v1 公开日期界跨自然日（不是作者发布证据）。论文目录可见下载按钮链接 arXiv 2506.09113；同页原始 payload 另有 `recycler_arxiv (2).pdf`，响应虽为 PDF 但题名/正文是 Recycler，而非 Seedance。只依赖身份正确的官宣、正文与精确 arXiv v1。

§2.2 区分帧内视觉/文本交互和跨帧视觉时序 self-attention，时序层空间分窗但可跨全帧时间范围；3D 视觉 RoPE 与文本位置编码允许逐镜头描述交错，并不单独保证连续性。通过干净条件帧或零填充+条件掩码共用 T2V/I2V 训练接口。§2.3 先 480p 再 refiner；§5 的多阶段蒸馏和系统优化、§7 的内部人评和外部 Arena 提供整体证据，不能隔离出多镜头能力或单项速度的因果贡献。41.4 秒指 5 秒 1080p 和 NVIDIA L20 的作者样本；batch、并发、精度和 SLO 为 Not Disclosed，不将其解释为另一个 prompt/服务负载的承诺。仅报告。

### [Why Masking Diffusion Works（SCUD）](https://arxiv.org/html/2506.08316v1)

§3–4 区分真实状态跳转和 uniformization 虚事件：状态相关的退出时间不一定能先验采样；对有限状态生成矩阵，选取不小于最大退出率的共同速率，可令每次事件按合法的随机矩阵 K 走一步，其中对角概率允许停留。反向以每个坐标经历的事件次数和当前噪态为条件预测前态（若该坐标从未发生事件，则不是同一种目标）；终点以稳态先验近似，有限时间不必已经收敛，不能把时钟独立性误读成终态与事件次数独立。§4.2 的每坐标独立前向设计与已知前向矩阵支持按遍历事件转为带权损失，不能跳过矩阵幂或逆向网络求值的成本。§5 的均匀过程/掩码等价有过程与参数条件；§6.1–6.3 的 CIFAR-10 结构噪声对照支持离散似然下界的受限改善，语言图的同法对照只是 37.63 与 37.82 PPL，不能视为普遍提高感知质量或采样加速。不采用其他领域实验。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先对齐预测参数化再对齐离散事件与采样时钟) 已在退出 rate 与 destination 后加入可先验取样的虚时钟和逐位置计数条件，等写后独立复核。

### [PerfTracker](https://arxiv.org/html/2506.08528v1)

精确 v1 标题为 PerfTracker，当前题录亦出现 EROICA 名称，按同一 ID 去重。§3–5 不要求集中上传各 worker 的全量高精度事件：吞吐异常触发短窗采样，将单函数时间分布摘要成运行模式，再分别比较期望先验与同函数跨 worker 的差异。§6 的真实训练案例含 2,560 和 3,072 GPUs；实际吞吐变化对应硬件替换、调数据路径、同步 GC 等实施后的变化，不是 profiler 本身的性能收益。高精度采样窗口约 20 秒，结束时训练会短时等待数据制备，仓外硬件/模型/精度配置不能视为已核。§7 明示同质慢 GPU kernel 若无熟知的期望分布可漏检，且复杂 Python/CPU 原因仍需要人工调查。保留定位链与外推限制，不改 Books。

### [SeerAttention-R](https://arxiv.org/html/2506.08889v1)

§2–3 移除 query pooling 以适应增量 decode，GQA 组共享选择 mask；训练由 dense attention 派生关键块监督，在线还需维护压缩后的 K 特征、打分和选择块。§4 的质量对照区分固定 4K 激活 token 预算与生成长度限制；结果是 Qwen3 4/8/14B、DeepSeek-R1-Distill-Qwen-14B 的 AIME、MATH/GPQA 等作者 workload，4K 并非保证无损，§5 Table 1 显示小预算或低召回还能增加生成长度。§4.4 Fig.6 的 H100 decode kernel 微基准使用 64 Q 头 / 8 KV 头、head dim 128，序列 8K–128K、batch 1–16；90% 稀疏且长序列/batch 16 档相对 FA3 报告最高约 8.6×。不把它改称门控+KV 维护+排队+所有新 token 的服务归因；未验证线上 SLO 或本地复现。

### [AbstentionBench](https://arxiv.org/pdf/2506.09038v1)

精确 PDF v1 正文首页明示作者日期 June 11, 2025；HTML 重渲染的页下注日期变动不作原件。§3、App.C 把预设应弃答标签和实际输出分别交两类判断，记录未答的召回、精度及非弃答正确性；Llama 3.1 8B Instruct judge 对人工小样本的 abstention 标注准确率为 88%，不是每场景的真值。§4.3/Figs.6–7，s1 vs Qwen2.5、R1 Distill 的配对中部分推理训练改善答对同时降低适当弃答，控制思考预算达到相似但不一致的方向（闭源 o1 effort 对照混合），不能推出长思考必然更不可靠，也不能用思维中的不确定措辞代替最终用户所见的策略。§4.4 的 system prompt 改善部分弃答非不确定性校准证明；默认生成上限 4K、temperature 0.8，judge 和额外生成成本另计，非部署保证。

### [MagCache](https://arxiv.org/html/2506.09045v1)

§3.2–3.3 以每步残差幅值比的连乘估计当前与缓存差异，再累加近似误差；同时限制最多连续跳步，并保留最初 20% 步完整计算。数据到模型间的方向变化未由幅值表达，累积量是代理，不是实际误差硬上界。§4/Table 1 在单 A800、启用 FlashAttention、Open-Sora 1.2（480p、51 帧）与 Wan 2.1 1.3B（480p、81 帧）测得两个 fast 设置分别 2.10×、2.68×；Wan 50 步参照质量下的 LPIPS 用整算路径为参考，不是对任意评审标准的保真。接近同延迟 87 秒时 MagCache-slow 的 LPIPS 0.1206，TeaCache-fast 0.2412；同方法 fast 69.75 秒时退化至 0.1748。配置与模型需重新核代理、刷新开销、主观质量和尾时延，不由两个模型宣称普适规律。

### [PI-LLM](https://arxiv.org/html/2506.08184v1)

§2.2/Figs.3–5 固定 46 个 key、改变每个 key 的更新数，从靠近查询的末次更新取值；错误逐渐从近期移向被覆盖的旧值，也出现不在历史中的值。§2.3 的等长输入对照仍有干扰，不把位置效应或上下文窗口大小当充分解释。模型大小关系只是筛掉超时推理模型后在 30 个开源型号上的相关性，无法证明内部“解绑”机制或真实业务的普遍衰退。

### [A Good CREPE needs more than just Sugar](https://arxiv.org/html/2506.08227v1)

§2/Tables 2–4 对 SugarCREPE、VALSE、VL-Checklist 用不读图的 caption 长度和语言模型似然等基线，和 CLIP-B/32 对比；个别盲基线的平均表现可超过读图的基线。Table 5 说明按单一模型过滤的样本依旧可被同族或其他训练数据的盲模型识别。支持先测任务有没有捷径，而非证明模型无视觉能力。§3 的同分布正负例、多组图文匹配是构造建议，不是对全部组合评测的已验证修复。

### [Draft-based Approximate Inference for LLMs](https://arxiv.org/html/2506.08373v1)

§3–5 的 draft 预看将未来近似用于 SpecKV 保留相关 KV，或者 SpecPC 按 draft 的注意力压缩输入；被移除信息不会由目标模型逐 token 无损补回。§6 在 Qwen2.5-0.5B → 14B 等配对、同 256 KV 上限的 LongBench 表中，SpecKV 平均 44.09 vs SnapKV 40.25、完整目标 47.33；SpecPC 是另一档 1024 上限，不能跨档比较。长草稿有开销，长生成和更弱 draft 下不能默认有净延迟改善，§6.2 的准确性也不是目标分布不变。

### [Reinforcement Learning Teachers of Test Time Scaling](https://arxiv.org/html/2506.08388v1)

§3 将问题及已知解提供给教师，另一学生模型的解条件似然构成解释奖励；这不是教师在相同推理输入下比大型 solver 更强。§4/Table 1 中同为 17K 条蒸馏样本，7B 学生三个任务平均为 49.50 vs Bespoke 的 46.60，32B 为 73.23 vs 71.47。教师还要短 SFT、250 步 RL、group 64 和学生评分，输入必须可获得可靠解；作者博客是 [06-23](https://sakana.ai/rlt/) 而非首份论文，不移动当窗精确 v1。

### [TGRPO](https://arxiv.org/html/2506.08440v1)

§3 把一步相对优势和整条 trajectory 的相对结果组成训练信号；§4.3/Table 1 在 LIBERO-Object 的十类任务中，完整组合对 SFT 大多不退，但单成分在 Task 1、Task 3 各有超过组合的反例。§5 明示不同任务手工调权，无一般有效的分配规律。把结果限定为 LIBERO 模拟闭环和作者设置；不能推出无真人示教、离线动作自动等价真机，或单凭这一目标就能保证任务成功。

### [DRAGged into Conflicts](https://arxiv.org/html/2506.08500v1)

§2–3 划分互补、不同观点、过时和错误证据等义务，预期输出在某些类中应解释分歧，而非取一条拼接。§5 表中 Gemma 3 27B 的预期行为 59.4 → 76.2，taxonomy-aware 同时使 Answer Recall 89.0 → 86.0，Factual Grounding 94.4 → 92.9。不能把遵从行为、答案覆盖和事实依据写成共同提升；给出真实类别的 oracle 也不是原始检索流量中的可用分类器。人工建集和评审口径限定外推。

### [e3](https://arxiv.org/html/2506.09026v1)

§5 的教学模型对“可生成与可校验不对称”作特定假设；§6.2–6.3 结合负样本强化学习、难度与长度 curriculum，Qwen3-1.7B 从 8K 训练至 16K，AIME/HMMT 测试比较到 32K，Table 1 把不同采样 k 的成绩分开。Fig.8 更长预算边际回落，长推理需要额外 token，不是单请求时延降低；没有普遍跨域外推或任意预算的结论。

### [Router-R1](https://arxiv.org/html/2506.09033v1)

§3 逐步交替内部思考、路由到候选模型、读取回答后再决策，以 EM 和外部模型输出 token×价阶代理的奖励对冲；§4–5 用六模型池、七个 QA 集的对照（Router-R1-Qwen 平均 EM 0.416，固定 Largest LLM 为 0.338）。§5.2 与附录的代价/准确度折中依赖惩罚权重；A6000 训练、NIM 外部调用不提供全链尾延迟、并发、真实 API 花费或不可用回退的验证。

### [Understanding Task Vectors in In-Context Learning](https://arxiv.org/html/2506.09048v1)

§3 的线性 attention 模型、triplet 输入与受限权重结构下，task vector 可视作输入示例的一次线性组合；§4 按假说把单个组合示例代入，取得 rank-one 映射，对更高秩双射的合成任务不如保留多示例。实践模型实验是侧证，不能把约束模型的最优化结果升格为所有非线性 LLM 的显式表示定理；多向量也增加存储/注入成本，未据此给在线净收益。

### [Bingo](https://arxiv.org/html/2506.08125v1)

§3/Fig.2 按语义重要性给长度分开计分，早段给某些错误轨迹中的有意义 token 探索余量，再压缩；它不是单一静态长度惩罚。Table 3 对动态奖励、重要性拆分和探索激励分别消融：MATH500 完整 Bingo-A 为 82.2% / 894 token，Vanilla PPO 为 81.4% / 2,771；但 AIME24 仅重要性长度项为 40.0% / 5,138，完整方案为 33.3% / 2,943。两个维度有冲突，不能用长度归一指标说准确率无损。额外语义判断和训练代价也不等线上 token 节省。

### [High-Confidence Safe RLHF](https://arxiv.org/html/2506.08266v1)

§3 将数据分成候选搜索与独立检验；候选搜索用更保守的代价上界优化，最终当固定代价函数的高置信均值上界不能满足门槛时返回无解，而不把检验样本反复用于选择。§4 定理以同分布、独立无偏样本和 t 上界正态均值假设为条件；有界估计量才适合作者给出的 Hoeffding 替代。§5 的 Qwen2-1.5B、Qwen2.5-3B、Llama 3.2-3B 是特定有用性/代价模型和评估集，不能把 proxy 均值变成逐输出安全、成本函数有效或动态流量下的保证。仅报告：该条件化验收未改变 Ch31 的训练约束或独立部署检查。

### [Step AG](https://arxiv.org/html/2506.08351v1)

§3 利用前若干去噪步通常对 text condition 更敏感，将 CFG 限在早期，后段只计算条件预测。§5 Tables 1–2 比较图像 FID/CLIP 与不同模型/步数，§5.3 以 CogVideoX、ModelScope 的 VBench 对照全程 CFG；50% 和 30% 指导设置的作者生成耗时约为全程的 80% 和 70%。各质量指标不总同向，更改 guidance scale 也会伤害质量。测试只支持在作者调度条件下的一组选择，不支持 20–30% 的任意 API 加速；生产并发和尾延迟 Not Disclosed。

### [R-Search](https://arxiv.org/html/2506.08352v1)

§3.3/Fig.1 把每个搜索节点的子问题和来源与上游条件分开；解析器验证无环，等上游结果后按拓扑释放就绪节点，同级可跨源并行。它比“同一批固定查询并行”多了依赖与证据传递。§4 Tables 1、3 的金融/专家检索数据同时改变是否使用 ReFT、来源和实际 token/调用配置，能说明总流程与消融的局部结果，不能把未匹配搜索预算的延迟改善独归 DAG。未采用金融事实或生产延迟主张。

### [Positional Contrastive Decoding](https://arxiv.org/html/2506.08371v1)

§2 以修改 RoPE 低频后的分支作为局部偏向对照，用与原分支的 logits 差矫正，且只在可行候选内重新排序。§3 Tables 2–3 中 Llama-3-8B（262K）InfiniteBench KV 8K 案例 72.0 → 79.0，但原 8K 模型在同任务 8K 为 92.4 → 91.0，1048K 版本有 RULER 短长任务反退。不能增加模型可访问窗口；另一路分支的算力和位置编码依赖也不由训练-free 移除。

### [AsFT](https://arxiv.org/html/2506.08473v1)

§3 给对齐参考方向加防御性正则，同时保原任务损失；§4 Figs.4–5 将作者度量的有害性和任务准确度分开，与 Safe LoRA 等参考在相同任务口径对照。§5 和附录区分参考模型、训练规模、任务分布、评审器和正则强度，不能把经验方向认作唯一安全子空间；多评审器一致仍非真实动作的完整验证。附录 C.1 表明全参模式训练时间和峰值显存有额外开销。仅预训练/微调防御评价，不记录规避方法。

### [Importance Sampling for Direct Alignment](https://arxiv.org/html/2506.08681v1)

§3 从离线 DAA 到目标策略的分布偏差引入重要性比率，截断减小方差但改变原无偏条件；支持不足也不由重权恢复缺失样本。§4/Figs.3–5 的 TL;DR/指令跟随结果用固定参考和 reward judge，低 KL 正则场景较有利，clip 提升可扩张策略移动同时提高 KL；三 seed 的误差不支持更大模型普遍改善。附录 A 的 Bradley–Terry 假设与小模型规模限制结论。

### [Design Patterns for Securing LLM Agents](https://arxiv.org/html/2506.08837v1)

§3–4 的防御边界是为不可信输入处理器撤出外部授权，把可执行的计划/工具范围冻结在可信层，再让非可信处理结果只以受控数据引用交接；不可信文本不得变成计划。可信计划、数据能否影响控制流、完整执行中介和各工具权限要独立检查。它是威胁模型与分区设计的案例论证，不是产品安全认证。[Ch72 读侧](../../../../books/part-06-ai-infrastructure/72-security.md#hidden-reasoning-trace-不是-secrecy-boundary)已覆盖带调用方、会话及对象版本的 opaque handle 与可信解引用；[Ch72 控制图](../../../../books/part-06-ai-infrastructure/72-security.md#控制图隔离来源约束与执行观察的组合)已有外部感知前预构图、非可信结果仅作数据、以及对实际 effect 单独验权的边界。无需重复纳入。

### [FZOO](https://arxiv.org/html/2506.09034v1)

§3.2–3.5 用批量单侧估计和 loss 尺度校正替代大反向状态，再优化随机扰动 CUDA 的并行代价。§4/Table 1 的 RoBERTa-large 是 5 次平均任务准确率，Fig.1 以 Adam 反向折算为三次 forward 便于比较，不等测得 wall-clock 比。§4.4/Fig.3 的 OPT/MultiRC 使用平均 400 input tokens 的批样本，估计预算、模型规模和 GPU 内存开销不同；重复前向仍可能比可装入显存的一阶训练慢。只采用内存—查询交换，未验证训练上限或复现。

### [ALE-Bench](https://arxiv.org/html/2506.09050v1)

§3、§5.1–5.3 与 App.C 公开评估反馈可供反复调优，但私有评分不进入输入。所谓 one-shot 为编译/格式等失败保留最多五次生成，首次可接受即停止；iterative 在已可接受后仍按最多四小时继续优化，并保当前最佳和最近结果。区分分数型任务的反馈预算和通过率，不能把两条预算不同的路径的差距当成等算力算法归因；OpenHands 等脚手架已有提前退出与改进很小的反面。[作者博客](https://sakana.ai/ale-bench/) 为 06-17，晚于独立日期界限，不改 v1 归属。

### [SOP-Bench](https://arxiv.org/html/2506.08119v1)

精确 v1 §5 Tables 3–4 在 10 个模拟 SOP 上分别计可执行、任务成功和在可执行条件下的成功率。Patient Intake 的 ReAct 记录 100% 可执行、0% 任务成功；工具参数和最终业务状态仍须核验。§6 的 Video Classification 暴露 25 个工具（仅 5 个必要），该实验中每次均有不必要调用；工具数更少的 Content Flagging 是不同任务，不能从两者得出候选数的独立因果效应。只采用 v1 的口径，不引入后续扩展的领域，不主张真机/生产达标。

### [QA-lign](https://arxiv.org/html/2506.08123v1)

§3 将原则拆成可编辑问答程序，各项由评审器打分；初稿、批评和修订复用同一反馈来源，不能当作独立的安全见证。§5/Table 1 比较同为 100 步的评审结果；不能用 100 步与 800 步作等预算归因。Fig.6 的 GSM8K、ARC-Challenge、CSQA 只是有限的通用能力反侧。§7 所述多原则、多生成和批次使评审调用随三者乘积增长；若未生成要求的修订，记分为错。它检验窄条件下的规则遵循和修订收益，不证明规则完备或运行时安全。

### [BLUR](https://arxiv.org/html/2506.08164v1)

§2.2、§3 Eq.14–19 将保留放在上层优化、遗忘放在下层，并用局部线性化的方向约束调整更新，而非给二者一个固定加权和。驻点界以平滑和有界量为条件，不约束每条训练事实的残留。§4/Table 3 在 LLaMA2-7B + MUSE News，BLUR 对比 NPO 的应忘事实记忆分数 29.0 vs 43.9、应保事实 46.7 vs 37.5，但 PrivLeak 仍是 109.5；在 Books，应保事实 52.7 也低于从头重训的 74.5。保留与遗忘需分别验，不能推到不可恢复或彻底删除。

### [SafeCoT](https://arxiv.org/html/2506.08399v1)

§4.1–4.2 在相同的 Llama-3.2-11B-Vision 和同一安全/通用训练混合下，对比直接标签、与具体图文无关的类别模板，以及以风险标签辅助生成的图文条件解释；这是监督设计对照，不是部署时可以访问正确标签。MSSBench/Table 2 的模型评审中，直接标签的正确拒答/正常放行是 99.73%/0.25%，模板为 51.72%/67.00%；另一个评审器也给出拒答与过拒之间的取舍。不能只报正常放行改善，或把准备数据内的切分和模型评审当独立真实流量的安全效力。

### [Spectral Principal Paths](https://arxiv.org/html/2506.08543v1)

arXiv 标注和[前作 §3.2](https://arxiv.org/html/2503.22720v1#S3.SS2) 重叠。仅收录 v1 §4.2 Eq.7–12 的不同分析对象：固定概念探针对输入的梯度拆为层 Jacobian 乘积，单条谱路径由奇异值乘积、相邻层左右奇异向量的接续和端点读出共同加权，不能从固定 attention 矩阵的特征向量直接推出。§5.1–5.4 的 Idefics2-8B/COCO 角度和谱集中对照是观测诊断；没通过干预验证因果，也不证明概念天然线性存在于输入空间。

### [CoQMoE](https://arxiv.org/html/2506.08496v1)

精确 v1 §3–4 将逐通道尺度移出线性核的主要乘加路径；注意力单独采用二次幂量化，同一 DEMUX 选择的线性核服务稠密 MLP 和 MoE，注意力另作流式执行。§5.2 的 ImageNet 量化表对同一 M³ViT 给出：8/8/4（权重/激活/注意力）Top-1 为 84.89%，32/32/32 为 85.17%；与 8/8/8 MinMax 的 82.54% 不是等位宽消融，不能把差异全归给尺度重映射。§5 以 batch 4、ZCU102/U280 的核执行边界评估，不能用不同精度实现间的延迟推导同质量加速，更不外推到自回归 LLM、GPU 并发或服务 SLO。更早的 [06-03 作者仓库首提交](https://github.com/DJ000011/CoQMoE/commit/c1e82cb7c)只有标题，没有先公开机制。

## 5. 缺口与下一步

- 以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；有可定点复核的新原件时按列出的条件重开。
- 日期终态保留：08018、08022、08027、08060、08074 的 v1 公告界跨日；08210 和 08436 的 arXiv 公告可定日，但更早会议全文首公开不能排除。[各项日期口径和重开条件](../_sources/daily-20250612/ARXIV.md#补查与复核停点)见原始记录。均不进入确定候选、Books 或覆盖断言。
- 约定停查：混元来源与 Google 已明确停查原件不以替代路径访问，不使用于正向判断。
- 访问异常：Meta publisher 对应 PDF CDN 403；若要核历史附件逐字一致，需要原时点作者 PDF/可靠存档。Seed publisher 一处 PDF href 当前身份错配；如要核当天附件逐字一致，同样需身份正确的作者原始快照。不影响有作者公告或精确 v1 独立支持的有限结论。
- 窗外：Anthropic 多 Agent 作者文标 06-13，Qwen3 Embedding 和 Qwen VLo 分别标 06-05、06-26；此处只作停止边界，不转入本次候选。

## 6. 复核

复核者：`/root/audit_june12`（独立日级与 Books 写后）；`/root`（分批准入校准）

结论：通过

独立核对 32 个候选的日期、证据与处置，复算候选所用 arXiv 日期界，Meta 与 Seed 按作者公开原件核对；复核撤回、独立噪声反例、前作重合与 StepFun 早发布。分层抽查 6 个常规排除及 5 个导航线索（不等于全量），从中补回 CoQMoE 并回读。实际回读 Ch24 的事件时钟和 Ch25 的表示/转移闭环，确认 Ch72 的已覆盖论点。V3 及限定文件空白检查通过。
