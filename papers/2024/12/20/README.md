# Daily Research — 2024-12-20

**规范：** V3
**窗口：** 2024-12-19 ～ 2024-12-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:45:00+08:00

## 1. 结论

两处知识增量各自解决一种“共用一个池”的风险。SCOPE 把已筛过的输入 KV 和生成历史分开，防止它们在长回答中互相挤占；Energy-Based Preference Alignment 则表明，离线 pair loss 可能完全看不到某些回答的相对分值，应把覆盖、拟合与目标识别分开。前者写入 Ch45，后者写入 Ch34。两者都是特定条件下的设计分支，没有实机部署或训练复现。

本窗记录 48 个候选家族，其中 6 个为已公开家族的本日重要修订；证据与 Books 处置逐项完成。原榜数量不是研究候选数或全学科筛选数。外部目录、暂停单项和定点恢复见 §5。[原始发现记录](../_sources/daily-20241220/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 与[节目表](https://openai.com/12-days/) Day9–11；[Day10](https://www.youtube.com/watch?v=LWa6OHeNK3s) 回放元数据归北京 12-19。 | 已检查 | 电话/WhatsApp 新入口；未公开模型、路由或等条件实时服务测量，非候选。Day11 北京 12-20。 |
| SRC-ANTHROPIC | [研究档](https://www.anthropic.com/research)与[Alignment faking 同期新闻快照](https://web.archive.org/web/20241219004053/https://www.anthropic.com/news/alignment-faking)、[Building effective agents 同期快照](https://web.archive.org/web/20241219183148id_/https://www.anthropic.com/research/building-effective-agents)。 | 已检查 | 前者带原首稿的发布时间归北京 12-18，12-19 arXiv 入榜不另立新家族；后者官方字段归北京 12-20。 |
| SRC-GOOGLE-AI | [DeepMind 新闻档](https://deepmind.google/blog/page/8/)、[Google Research 12 月](https://research.google/blog/2024/12/)及 [Gemini API release note](https://ai.google.dev/gemini-api/docs/changelog#12-19-2024)，回顾、Flash Thinking、机器人合作定点核查。 | 已检查 | 回顾与商务合作未公开新技术；Flash Thinking 具名同期产品公告时间归北京 12-20。 |
| SRC-META-AI | [FAIR 论文档 p10](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10) 12-18 至 2025-01-02 索引段，并用日榜作者稿核 MetaMorph。 | 已检查 | 索引挂载不是首次正文；MetaMorph 只在候选计一个家族。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) QwQ 11-28→QVQ 12-25 切片。 | 已检查 | 可见档中未发现当日新技术稿。 |
| SRC-DEEPSEEK | [API 档](https://api-docs.deepseek.com/updates/)与 [12 月末 V3 公告](https://api-docs.deepseek.com/news/news1226)，有据日期 12-10→12-26。 | 已检查 | 限公开模型与执行切片。 |
| SRC-MOONSHOT | [Kimi changelog](https://platform.kimi.com/blog/posts/changelog) 2024-12-02→2025-01-13 与 [MoonshotAI](https://github.com/MoonshotAI) 的长上下文/模型/Agent。 | 已检查 | 仅可查的公开切片。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料，不访问、不检索替代入口。 | 受阻 | 恢复授权后才重开。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)最早静态可见 2025-12，官方[发布档](https://docs.z.ai/release-notes/new-released)及同期 GLM 具名仓库切片。 | 受阻 | 12-19 完整同期研究入口无法恢复，不以当前页声称无遗漏。 |
| SRC-BYTEDANCE-SEED | 官方 2024 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 12-19 两条→12-08 与[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true) 12-12→10-11；日榜补作者稿 RoboVLMs。 | 已检查 | FlowAR/PAR 栏目日期不是论文上线证据；官方 arXiv 公告归后续日，见 §5。 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)与[千帆官方 2024 更新史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 12-13→12-19 四条，核训练和评估接口。 | 已检查 | 只有兼容和任务生命周期更新，训练内部更改及效果未披露。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)确认 MiMo 2025 年 4 月首次公开。 | 不适用 | 仅对本来源。 |
| SRC-MINIMAX | [英文研究](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[官方 GitHub](https://github.com/MiniMax-AI) 与 [Agent Tech](https://agent.minimax.io/docs/techblog) 查 2024-12-19 模型/生成/Agent 源。 | 受阻 | 未恢复本窗同期目录或具名公告原件。 |
| SRC-ARXIV | [12-19 原榜](https://web.archive.org/web/20241219025708id_/https://arxiv.org/list/cs/new) 截止 432/432 首发、46/46 cross、324/324 替换；主题查询、语义复筛和定点 vN 差额见记录。 | 已检查 | 原榜未全量入队，不称全学科无遗漏；不纳入操作性安全证据及暂停范围。 |
| SRC-TENSORRT-LLM | 定点核 [NVIDIA 联合部署说明](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-now-supports-recurrent-drafting-for-optimizing-llm-inference/)及[十月原开发记录](https://github.com/NVIDIA/TensorRT-LLM/discussions/2298)，未扫描每周来源。 | 已检查 | 旧支持的新展开；未确认本窗另有兼容性或执行契约变动，局部性能不采用。 |
| SRC-OPENREVIEW | [NeurIPS 2024 官方会议日程](https://neurips.cc/Conferences/2024/Dates)已于 12-15 温哥华当地收束；未出现本窗新会议批次触发。 | 未触发 | 用户暂停单项继续封存，不检索或替代恢复。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ManiSkill-HAB](https://arxiv.org/html/2412.13211v1) | 2024-12-19 | 将居家重排拆成可单独查询失败原因的低层技能与连续任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Posterior Mean Matching](https://arxiv.org/html/2412.13286v1) | 2024-12-19 | 用共轭观察与 posterior mean 回归统一检验离散和连续生成路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Hint Marginalization](https://arxiv.org/html/2412.13292v1) | 2024-12-19 | 把推理提示当抽样变量，区分提示多样性和同提示多次解码；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FastVLM](https://arxiv.org/html/2412.13303v1) | 2024-12-19 | 在视觉编码器中改变高分辨率下采样，拆开编码时间与 LLM 读入 token 数；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Expansion Span](https://arxiv.org/html/2412.13328v1) | 2024-12-19 | 在固定局部 Attention 容量内，将一部分给远程检索而非全部留给近邻；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Beyond Accuracy](https://arxiv.org/html/2412.13333v1) | 2024-12-19 | 比较微调后预测正确性和被图像证据支持是否同向变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Unveiling the Secret Recipe](https://arxiv.org/html/2412.13337v1) | 2024-12-19 | 在小模型 SFT 中拆开最终质量、学习率/批量与实际训练成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SummExecEdit](https://arxiv.org/html/2412.13378v1) | 2024-12-19 | 可执行事实编辑在同源摘要上分别验发现错误和解释/纠正；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Mixture of Concepts for Inductive Reasoning](https://arxiv.org/html/2412.13422v1) | 2024-12-19 | 先扩展假设的概念候选，而不是对同一归纳思路反复采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Lightweight Safety Classification](https://arxiv.org/html/2412.13435v1) | 2024-12-19 | 用中间层表征和浅分类器替代为每次判别解码文本；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Salience-Aware Sparse Fine-Tuning](https://arxiv.org/html/2412.13488v1) | 2024-12-19 | 保留更新参数的稀疏布局，比较确定位置的显著性排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [VGCure / MCDGraph](https://arxiv.org/html/2412.13540v1) | 2024-12-19 | 将看懂视觉图元和在结构上推理分开验证，再比较多链解码；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [EscapeBench](https://arxiv.org/html/2412.13549v1) | 2024-12-19 | 长会话中的未知目标与逐步提示暴露自动规划分数的盲区；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EvoWiki](https://arxiv.org/html/2412.13582v1) | 2024-12-19 | 稳定、更新和未见事实分别对比闭卷、检索与持续训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LIFT](https://arxiv.org/html/2412.13626v1) | 2024-12-19 | 以单请求的测试时训练把长输入写入临时参数而不是延长窗口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Model Prior in Inductive Reasoning](https://arxiv.org/html/2412.13645v1) | 2024-12-19 | 反转标签测试预训练先验是否压过新观察，而非把通常答对全归纳为泛化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SCOPE](https://arxiv.org/html/2412.13649v1) | 2024-12-19 | 输入保留池与输出滚动池解耦，避免长答复中的竞争，并独立调输出刷新；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45：从统一额度到随 Workload 变化的保留预算](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) |
| [ModernBERT](https://arxiv.org/html/2412.13663v1) | 2024-12-19 | 将 encoder 的局部/全局层布局与 ragged 执行共同计入检索和分类成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AntiLeak-Bench](https://arxiv.org/html/2412.13670v1) | 2024-12-19 | 以事实发生变化而不只题面发布时间界定时间污染的评测对象；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Typhoon 2](https://arxiv.org/html/2412.13702v1) | 2024-12-19 | 泰语特化保留文本、音频与视觉训练切片，拆开数据筛选和模态任务收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RAG-RewardBench](https://arxiv.org/html/2412.13746v1) | 2024-12-19 | 把一般 reward 的偏好判定改为有证据、矛盾/噪声条件下的评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DFIT-OccWorld](https://arxiv.org/html/2412.13772v1) | 2024-12-19 | 场景占据推进把自车姿态带来的静态变化与物体流分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Nullu](https://arxiv.org/html/2412.13817v1) | 2024-12-19 | 用成对视觉问答的表示差构造局部权重编辑方向以抑制幻觉；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RAcQUEt](https://arxiv.org/html/2412.13835v1) | 2024-12-19 | 在同图多可能指代和故意不确定场景中单独考查模型是否先澄清；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Energy-Based Preference Alignment](https://arxiv.org/html/2412.13862v1) | 2024-12-19 | 把 pair 覆盖造成的不识别与全候选的条件概率目标分开；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DPO`，[Ch34：改写目标之前，先区分改变了哪一层](../../../../books/part-04-training-system/34-dpo.md#改写目标之前先区分改变了哪一层) |
| [LLaVA-UHD v2](https://arxiv.org/html/2412.13871v1) | 2024-12-19 | 保留多级视觉特征，通过层级窗口映射而非单尺度拼接应对高清细节；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RoboMIND](https://arxiv.org/html/2412.13877v1) | 2024-12-19 | 对多本体示教以共享记录与真实失败试验检验迁移资格；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Few-shot Steerable Alignment](https://arxiv.org/html/2412.13998v1) | 2024-12-19 | 将偏好观察映成可更新的 latent 用户上下文，而不是为每人重新训练一整模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Hansel](https://arxiv.org/html/2412.14033v1) | 2024-12-19 | 用位置机制表达剩余输出预算而不是仅提示长度；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Cross-Lingual Transfer of Debiasing](https://arxiv.org/html/2412.14050v1) | 2024-12-19 | 同一类后训练对语言一致性、偏差和毒性不可在单语指标上互代；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RoboVLMs](https://arxiv.org/html/2412.14058v1) | 2024-12-19 | 对齐 VLA 背骨、动作头和跨本体数据三件独立选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Entity Knowledge Across Modalities](https://arxiv.org/html/2412.14133v1) | 2024-12-19 | 控制同一实体后分开从图识别实体和在语言状态中取出属性事实；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GLIDER](https://arxiv.org/html/2412.14140v1) | 2024-12-19 | Rubric 分数、理由和证据跨度分别观察小型 judge 的可验证性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AKiRa](https://arxiv.org/html/2412.14158v1) | 2024-12-19 | 将相机光线/运动和光学条件显式送入视频生成，而非只写入文字提示；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TheAgentCompany](https://arxiv.org/html/2412.14161v1) | 2024-12-19 | 用隔离的办公环境状态与任务判据验长程工作，而不仅看最终文本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MetaMorph](https://arxiv.org/html/2412.14164v1) | 2024-12-19 | 统一文本离散预测和视觉连续 token 预测，分离生成头与视觉理解数据的边际贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VideoDPO](https://arxiv.org/html/2412.14167v1) | 2024-12-19 | 视频偏好对生成将语义对齐和画质联合纳入样本权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [NOVA](https://arxiv.org/html/2412.14169v1) | 2024-12-19 | 用帧间因果、帧内集合并行和 token 连续去噪作为三个独立设计位；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [E-CAR](https://arxiv.org/html/2412.14170v1) | 2024-12-19 | 同时缩短空间生成阶段和连续 token 去噪跨度，而非只从离散换连续；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Thinking in Space](https://arxiv.org/html/2412.14171v1) | 2024-12-19 | 把语言推理样本数与显式构造场景图分开测试空间可用性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Humanoid-X / UH-1](https://arxiv.org/html/2412.14172v1) | 2024-12-19 | 流水线将人类视频语义与重定向后本体姿态监督分开验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [REVS v2](https://arxiv.org/html/2406.09325v2) | 2024-12-19 | 当窗重要修订，不重复评分；增补/重做 Llama-3-8B、GPT-J-6B 的目标遗忘与对一般任务影响对照，以自然记忆邮箱和人为注入合成标识分开 | 深入完成 | 仅报告 |
| [SwitchCIT v2](https://arxiv.org/html/2407.11780v2) | 2024-12-19 | 当窗重要修订，不重复评分；相较 v1 语言任务新增 LLaVA 1.5/Vicuna 7B 的 GQA→OCR 图文连续训练；与 0.01% replay 比，旧任务保留改善、当前 OCR 差小 | 深入完成 | 仅报告 |
| [ZipVL v2](https://arxiv.org/html/2410.08584v2) | 2024-12-19 | 当窗重要修订，不重复评分；新增 token 选择近似与 probe/importance/threshold/overhead 实证；将少量 query probe 和全 attention 区分，低阈值下或更换分布仍须回归；prefill、decode、KV 与端到端测量不可由一个稀疏率推得 | 深入完成 | 仅报告 |
| [Scaling Laws for Pre-training Agents and World Models v2](https://arxiv.org/html/2411.04434v2) | 2024-12-19 | 当窗重要修订，不重复评分；加预训 loss 和特定环境 online return/表征质量的相关分析及机器人外部实验细节；拟合、留出外推和控制可用性不同 | 深入完成 | 仅报告 |
| [CosyVoice 2 v2](https://arxiv.org/html/2412.10117v2) | 2024-12-19 | 当窗重要修订，不重复评分；补说话人相似度 evaluator 身份与基线；括号 ERes2Net 与 WavLM 值不能混排 | 深入完成 | 仅报告 |
| [AIR-Bench v2](https://arxiv.org/html/2412.13102v2) | 2024-12-19 | 当窗重要修订，不重复评分；同一 Figure/Table 链上修订异构检索比较：新表明确 bge-en-icl 零样本两行，并修正若干跨子组名次；限定各数据组、NDCG 汇总和检索/重排协议，不能用总名次替检索相关和分布迁移验证 | 深入完成 | 仅报告 |
| [百度千帆 2024-12-19 版本记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) | 2024-12-19 | DPO 兼容模型与评估 V2 任务生命周期接口改变；1 + 2 + 1 = 4 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

以下 arXiv 新稿均按本窗公告中精确 v1 读取；实质修订仅用列明的 vN 及受影响段落。除明确列入 Books，证据限于局部受测任务、厂商兼容性说明或作者配置，未满足修改长期机制正文的额外依据。速度、质量、延迟与效率不可跨测量合同直接拼合；未列明模型、硬件、precision、并发或 SLO 的归因不扩张到这些值。未运行 artifact 或复现实验。

### [ManiSkill-HAB](https://arxiv.org/html/2412.13211v1)

§3–6、§7；ManiSkill GPU 环境把导航、开关、拾放接成阶段，并记录接触约束和完成方式；RL/IL 与有无教师条件分开评。单技能成功不能代表组合任务或真机结果；吞吐限其模拟器和并行配置。

### [Posterior Mean Matching](https://arxiv.org/html/2412.13286v1)

§2–5、附录 B；训练回归充分统计量对应的后验均值，逐步用噪声观测更新状态；CIFAR-10/32–64 ImageNet 的 Normal–Normal 和 Gamma–Poisson、文本离散分支是分别比较的。选择似然、更新步数与采样开销都影响结果，不是对任意分布的通用替换。

### [Hint Marginalization](https://arxiv.org/html/2412.13292v1)

§3–4/T1、§6；对不同候选提示产生答案再聚合，和 few-shot CoT/自一致/PHP 比；不同模型和数学、常识任务收益不一，提示本身必须改变条件输出，额外生成与复核计入总预算。

### [FastVLM](https://arxiv.org/html/2412.13303v1)

§3.1–3.2/§4.1/T2–5；FastViTHD 增加层级下采样，换较短视觉序列，不是先全分辨率编码再裁；LLaVA-1.5/Vicuna 消融与 OneVision 0.5B 对照是两种设置。极端 1152×1152 TTFT 比较同时改变视觉骨干、token 与执行，不是纯算子因果，也不含后续 decode/并发。2025 官方博客与仓库不替代 v1。

### [Expansion Span](https://arxiv.org/html/2412.13328v1)

§3.2–3.4/§4.3/§4.5–4.7；Mamba-2-Hybrid 在分块历史上选相关远处槽，本地窗口少留相应槽，另需 HyLoRA 适配；RULER、PG-19/下游和 attention 级剖析分开，不能把局部 attention cap 当所有历史状态与查询费恒定，漏召回来不及补。Ch22 类似分支已陈述混合/显式历史，本篇作为有限出例。

### [Beyond Accuracy](https://arxiv.org/html/2412.13333v1)

Experimental Setup/Qualitative and Quantitative Results/Additional Results；CLIP ViT-B/32、B/16 比较 zero-shot、线性探测、CLIP 式和全量微调；依据评分及区域归因不随准确率单调一致。归因不是因果唯一证书，ImageNet-C 控制扰动也非真实风险总体。

### [Unveiling the Secret Recipe](https://arxiv.org/html/2412.13337v1)

§2–4/附录 A.4；在其 3–7B 模型、通常固定其他超参的任务集合比较方法/批量/学习率与收敛轨迹；更大 batch 或较低 LR 有时改善终点但改变训练付费，不外推同一超参到所有数据或更大模型。

### [SummExecEdit](https://arxiv.org/html/2412.13378v1)

§3–5/Tables 与 Limitations；由编辑操作生成有金标准的错误对照，测试 Detect & Explain 与修正；作者单独人工分析已错/部分错解释，性能差额与错误类型有关。编辑不等自然模型失误，人工验证与素材分布限制覆盖。

### [Mixture of Concepts for Inductive Reasoning](https://arxiv.org/html/2412.13422v1)

§2–4/Tables 与 Limitations；在 List Functions/MiniARC/MBPP+ 比较普通生成与概念条件、用相同开源/闭源族分析多样性和 solve；多概念增调用，公开任务可能有先验，方法不是开放域推理保证。

### [Lightweight Safety Classification](https://arxiv.org/html/2412.13435v1)

§3.2/§4 的防护测量；Qwen2.5 与专用判别模型上按任务选择层深和分类器，按当前数据比较内容判定表现。省后层/解码不消除特征、选层和校准开销，未声称跨分布防护保证；不保留越界实例。

### [Salience-Aware Sparse Fine-Tuning](https://arxiv.org/html/2412.13488v1)

§3–4/T1 与 §7；OPT、BERT/RoBERTa 的 GLUE 探针分开比较稀疏 PEFT 与 LoRA；选择统计和不规则参数更新另付费，小模型分类结果不说明低秩失效或训练 kernel 变快。

### [VGCure / MCDGraph](https://arxiv.org/html/2412.13540v1)

§3.1/§5/T5；13 个公开 VLM 的诊断与两强底座上的额外调训分别看；可改善受测图结构任务，但视觉布局/样式单一，额外数据与生成不可算免费，不能外推一般流程图语义。

### [EscapeBench](https://arxiv.org/html/2412.13549v1)

§3–5/T3/T5；36 个游戏设置将关键动作、工具使用、提示与完成分开，BaseAgent 与反思/前瞻组合对照；强模型更可能减少提示或步骤，但游戏定义的瓶颈和成本不是现实工作任务完成率。

### [EvoWiki](https://arxiv.org/html/2412.13582v1)

§3/§4/T4；Llama3.1-8B 与 Mistral-7B、Wikipedia 时间切片，闭卷中稳定事实优于其他类，检索与更新影响不同题谱。Wikipedia/Wikidata 的时间或事实噪声使类别不是零污染凭证，RAG 和继续训练成本也不同。

### [LIFT](https://arxiv.org/html/2412.13626v1)

§3/§4.2/§6/附录 A；Llama 3 比较仅 LIFT、LIFT+ICL 与不训练基线；LooGLE/LongBench 有提升，但只适配而不复看上下文时精确抽取难，4×A100 测试时训练不是免费记忆，需按请求隔离、清理和限制成本；不是支持任意长证据的服务承诺。

### [Model Prior in Inductive Reasoning](https://arxiv.org/html/2412.13645v1)

§4.3–§6/T4；GPT-4o、Qwen2-VL-72B、Gemini 1.5 Pro，正确/翻转及不同先验类型对照；人评只覆盖三域，假设新颖性与语言 judge 可能共变，不能断言某模型普遍忽略反例。

### [SCOPE](https://arxiv.org/html/2412.13649v1)

§2.1–2.2/F2、§3.2、§4.3/T1–2、§5.3/T3 与 Limitations。固定的是 Prefill 后已得到的选择集，不是原输入无损；生成侧用滑窗统计、近期/历史槽，再按需变更容量和间隔刷新。Llama 3.1 8B Instruct/Mistral 7B Instruct v0.3，LongGenBench 4K/8K，压缩组相同合计预算，FullKV 单列；句题拼接观察不授全推理适用。Adaptive 反复搬运、Discontinuous 降低观察频率，作者当前仍更新整池。排序、刷分、转移、质量和全服务另算，未验证物理页或在线 SLO。Book POST 对读精确 v1 和前后文通过。 已写入 [Ch45：从统一额度到随 Workload 变化的保留预算](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算)，明确比较压力是池之间竞争，不是全局 allocator。

### [ModernBERT](https://arxiv.org/html/2412.13663v1)

§2.1–2.2/§3–4/T1–2/§6；交错全局和局部 RoPE 注意力、unpadding/FlashAttention 与训练数据配方一起改变，不能把 BEIR/GLUE 差值归因某一部件；固定/变长、短长文档的吞吐另报，英语与测得 GPU 设置不代表跨语言、任意部署或逐位等价。

### [AntiLeak-Bench](https://arxiv.org/html/2412.13670v1)

§3.1–3.8/§4.1–4.3/F4/T4–5；从 Wikidata 新更新关系造题与支撑文档，按时间、语言、单跳/多跳、gold 文档及供检索条件分开，以开放模型做受限验证。时间趋势与截断日证明不了所有预训数据清洁，自动问题/原始事实时间仍需审。

### [Typhoon 2](https://arxiv.org/html/2412.13702v1)

§2.6/T2、§3/§4.5/T25；不同筛选子集贡献不一，Llama 3.2/Qwen2 在相同指令料比较，泰语与通用能力需分看；不把任务成绩当所有模型与语言都适用的配比。

### [RAG-RewardBench](https://arxiv.org/html/2412.13746v1)

§3–4/T2 与 Limitations；45 个开源/闭源 reward 受测，RAG 专项选优与一般排名不可互换。SFT 的 RALM 也不能仅凭回答质量推断偏好改进；LLM 辅助标注相关性与人工结论有限，未验证优化到更高最终质量。

### [DFIT-OccWorld](https://arxiv.org/html/2412.13772v1)

§3.2–3.6/§4.1–4.3/T1/T4；静态按 pose warp，动态用预测 flow，图像仅训练侧提供投影一致性。nuScenes/OpenScene 预报及规划指标不等闭环驾驶安全；占据真值输入与预测占据输入条件需要分开。

### [Nullu](https://arxiv.org/html/2412.13817v1)

§3/§4.2–4.5 与补充；CHAIR 与 POPE 对照作者测得部分受测模型缓解，得分依对象词、评估器及编辑强度；训练-free 推断不免标注和编辑的成本，投影不能证明唯一“幻觉子空间”或通用保真。

### [RAcQUEt](https://arxiv.org/html/2412.13835v1)

§3/§4.1–4.3 与 Limitations；两版 GPT-4o 和公开 VLM 的无/有澄清提示条件，模板内有效实体和语言反馈分开；促进澄清不等真识别，样本人口/单注释者约束与多轮成本另验。

### [Energy-Based Preference Alignment](https://arxiv.org/html/2412.13862v1)

§3.1–3.2/§4.1–4.3/App.B.1–B.4：从不采到的回答不会改变 BT 观测差值；IPM 归一化的是人类最优选择而非生成 policy，唯一定义依赖有限正支持/支持外负无穷/可实现性，reward 在正支持内至多差 prompt 常数。采样近似另需分布条件及 N、M 同时变大；实际强负样本与跨 prompt 弱负只是代理。§5/T1–2 中 UltraFeedback 由 GPT-4 标注、Mistral 7B/r16/3 epochs、MT-Bench 选 checkpoint，部分配置随弱负数反退。不能声称深网参数唯一、有限批次恢复全局人类偏好或普遍优于 DPO。已写入 [Ch34：改写目标之前，先区分改变了哪一层](../../../../books/part-04-training-system/34-dpo.md#改写目标之前先区分改变了哪一层)，限定正支持的反例及替代目标，已对读精确 v1 与实际相邻段落。

### [LLaVA-UHD v2](https://arxiv.org/html/2412.13871v1)

§3/§4.2–4.5/A.2；联合上采样与逐尺度窗口桥接，OCR/视觉问答与不同插值、模块消融可比较；较高分辨率、训练规模和桥接均会改变计算，不把平均分推为精确空间理解。

### [RoboMIND](https://arxiv.org/html/2412.13877v1)

§IV/§V；55k 轨迹、四类本体，但各本体量不均，实验按真实设备/任务给结果；统一记录不让执行器坐标、环境、控制频率或标签变得可互换。

### [Few-shot Steerable Alignment](https://arxiv.org/html/2412.13998v1)

§3–5/§6；Neural Process 同时塑形 reward 和生成 policy，少量偏好样本条件下比较自适应能力；UltraFeedback 与较小 LM 是实验上限，不能外推真实群体、安全或漂移适应。

### [Hansel](https://arxiv.org/html/2412.14033v1)

Method/Experimental Setup/Results；Phi-2 在多数据对比原始与 Gretel/新位置处理，长度贴合与内容质量需分开，原文训练仍需目标长度样本，生成仍受 EOS 或任务分布，不是精确硬截断保证。

### [Cross-Lingual Transfer of Debiasing](https://arxiv.org/html/2412.14050v1)

§3–4/Tables、Limitations；先筛具目标语言能力的模型，再比较不同微调来源的迁移，效果随模型/语种/目标改变；半自动翻译的评价集与可用语言人口限制跨语结论。

### [RoboVLMs](https://arxiv.org/html/2412.14058v1)

§II-A–D/§III/IV-D；按动作架构、8+ VLM 和不同跨本体混比比较，实机与模拟不同任务；同一泛化指标不能把收益全归模型参数或混更多数据，也不能证明异构动作空间可直接拼接。Seed 作者稿与日榜同一族。

### [Entity Knowledge Across Modalities](https://arxiv.org/html/2412.14133v1)

§3/§4 及限制；LLaVA-1.5-7B 的图/文字对、介入位置和信息传播比较；局部表示可读不能唯一定位真实决策因果，也不能外推所有模型、实体或修复方案。

### [GLIDER](https://arxiv.org/html/2412.14140v1)

§3–6/T1；训练使用带 rubrics 的评分，OOD pointwise benchmark 与理由抽检分开；打分相对对照不证明解释真实或可直接上线，合成训练、人工复核和评价偏好均需记账。

### [AKiRa](https://arxiv.org/html/2412.14158v1)

§3/§4.2–4.3/Fig4 与附录 F/G；AnimateDiff/SVD 对照同相机运动方法，并另外比较焦点、视角等目标。合成/增广控制和特定相机轨迹评价不能证明摄影几何正确或通用世界状态。

### [TheAgentCompany](https://arxiv.org/html/2412.14161v1)

§3–7/T3–4；任务完成与部分进展两种结果，固定 OpenHands CodeAct、模型与办公接口为一个比较合同；最佳基线约 24% 自主完整完成，仅为此日作者配置下的模拟结果，不外推真实组织适用或通用自主执行。

### [MetaMorph](https://arxiv.org/html/2412.14164v1)

§2–4/F3–5/App.D/T4/6；接预训练 LLM、视觉连续目标与另一个 diffusion renderer，控制理解/生成样本组合看效率；强视觉理解不独自产图，连续 latent 训练、外部解码器和联合数据全部付费。FAIR 作者稿与日榜去重。

### [VideoDPO](https://arxiv.org/html/2412.14167v1)

§4.1–4.3/§5.1–5.4；VideoCrafter2 和 T2V-Turbo 对照中用 OmniScore 排序、筛强差对，再重加权；VBench 与部分成对评估支持受测模型，不把共用奖励维度或成本当独立用户福利证明。

### [NOVA](https://arxiv.org/html/2412.14169v1)

§3.2–3.4/§4.1–4.4/T2–3；3D VAE 压缩，帧间保因果与可缓存历史，帧内双向但每批集合有采样顺序，分布用 per-token denoiser；0.6B 与其他 AR/扩散的训练数据/规模不同，双向全视频消融的时序不稳支持有限归因，不说明更长视频无漂移。

### [E-CAR](https://arxiv.org/html/2412.14170v1)

§3.2–3.4/§4.1–4.5；ImageNet 256、SDXL VAE，跨尺度同时预测和部分去噪，比较 DiT/连续 AR、batch 受限的 4090/CPU/M2 实测与消融；FLOPs、FID、实机时间不等价，不能推高分辨率或服务并发。

### [Thinking in Space](https://arxiv.org/html/2412.14171v1)

§3–6/F6 与附录 C；VSI-Bench over 5k QA，CoT/自一致/树状比较有局部不收益，显式认知图对特定距离估计帮助；多看帧、图生成与评分成本另记，局部空间读出不等模型具有可靠持久世界模型。

### [Humanoid-X / UH-1](https://arxiv.org/html/2412.14172v1)

§3–5/A.E.1；自动收集、描述与运动重定向形成数千万姿态，仿真/有限真实姿控与规模分支各测；短姿态成功和人类动作统计不覆盖复杂交互、稳定恢复或实机安全。

### [REVS v2](https://arxiv.org/html/2406.09325v2)

4.1/4.2/§5/T1–2/A.2。增补/重做 Llama-3-8B、GPT-J-6B 的目标遗忘与对一般任务影响对照，以自然记忆邮箱和人为注入合成标识分开。只保验收指标分责；命中指标改善不能签真实数据彻底删除，不提供提取方法。

### [SwitchCIT v2](https://arxiv.org/html/2407.11780v2)

§5–6/T4 与 §9。相较 v1 语言任务新增 LLaVA 1.5/Vicuna 7B 的 GQA→OCR 图文连续训练；与 0.01% replay 比，旧任务保留改善、当前 OCR 差小。只两任务、固定顺序、任务路由/LoRA 配置，非不断增新任务的保证。

### [ZipVL v2](https://arxiv.org/html/2410.08584v2)

§4.2/§5.4/附录 B。新增 token 选择近似与 probe/importance/threshold/overhead 实证；将少量 query probe 和全 attention 区分，低阈值下或更换分布仍须回归；prefill、decode、KV 与端到端测量不可由一个稀疏率推得。

### [Scaling Laws for Pre-training Agents and World Models v2](https://arxiv.org/html/2411.04434v2)

§2.2/§4.3/§5/附录 C/D。加预训 loss 和特定环境 online return/表征质量的相关分析及机器人外部实验细节；拟合、留出外推和控制可用性不同。一次大尺度外推相符和相关不是一般因果或物理任务保证。

### [CosyVoice 2 v2](https://arxiv.org/html/2412.10117v2)

§3.2–3.3/§4.2/T5–6。补说话人相似度 evaluator 身份与基线；括号 ERes2Net 与 WavLM 值不能混排。SEED 难例仍可退，且 ASR/合成与人声误差通过同一测量装置，不将比较称普遍人类水平。

### [AIR-Bench v2](https://arxiv.org/html/2412.13102v2)

§5.1/T5。同一 Figure/Table 链上修订异构检索比较：新表明确 bge-en-icl 零样本两行，并修正若干跨子组名次；限定各数据组、NDCG 汇总和检索/重排协议，不能用总名次替检索相关和分布迁移验证。

### [百度千帆 2024-12-19 版本记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)

同期四条原始更新中，DPO 新支持 ERNIE-3.5-8K、所列每条数据上限 8192 tokens，精调任务 API/SDK 暴露 `maxPromptLen` 和 `maxSteps`；评估 V2 对任务修改、停止和导出增加显式动作。导航迁移无技术差额。两个接口的变化属于此平台此版本；公告不给出 DPO 目标、上下文实际覆盖、调优结果、评估通过语义或旧版迁移完备性，不以此修改 Books。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 腾讯混元整源、不可分材料和已指定 OpenReview 单件封存；未访问、未作旁路恢复。仅用户重新授权后定点重开，不将暂停视作无命中。
- 智谱、MiniMax 缺 12-19 对应的同期原始目录或具名项目公告正文；接受带范围的官方旧目录、日期可复核的官方 release 或同期发布存档，只重开这两行及对应新增候选，不补猜目录。
- AI for Science 不在本轮范围；操作性安全材料不用于正面证据，也不输出流程或复现依据。

窗外路由（不阻塞本窗）：[Building effective agents](https://web.archive.org/web/20241219183148id_/https://www.anthropic.com/research/building-effective-agents)、[Gemini 2.0 Flash Thinking](https://ai.google.dev/gemini-api/docs/changelog#12-19-2024) 与 [OpenAI Day 11](https://www.youtube.com/watch?v=g_qxoznfa7E) 为北京时间 12-20 的定点线索；[FlowAR](https://arxiv.org/abs/2412.15205) 与 [PAR](https://arxiv.org/abs/2412.15119) 在 [arXiv 12-20 原榜](https://web.archive.org/web/20241220030524id_/https://arxiv.org/list/cs/new)，Seed 的 12-19 目录日期不证明有较早正文。

## 6. 复核

复核者：`root`（非日报作者；两处 Books 实际写入由非写入者 `day20241220` 独立复核）。

结论：通过

把 47 个 arXiv 家族逐项匹配 New/Cross 或 Replacement，另核百度原版接口记录；检查 48 项的准入、证据和处置。定点复核 SCOPE 的输入/生成 KV 分池与 EPA 的观测覆盖边界，并核实书稿实际位置；两处均无本地运行或复现声明。按模型/系统、应用、评测和修订抽检排除项，补核 ReDrafter 同源部署说明与更早开发记录，未访问暂停来源，不把抽检当全学科查全。V3 和 diff 空白检查通过。
