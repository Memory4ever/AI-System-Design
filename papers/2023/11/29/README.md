# Daily Research — 2023-11-29

**规范：** V3
**窗口：** 2023-11-28 ～ 2023-11-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T12:16:49+08:00

## 1. 结论

本窗两次同期 CS 回放一致，共 1,035 原始条（New 610、Cross 82、Replacement 343）。复核后保留 60 个独立家族：45 个 arXiv 首公开事件、14 个重要证据修订（13 个 Replacement，1 个同家族的跨渠道新增对照）及 1 个 tokenizer 兼容提案。SpotServe 在撤回通知有限时共同决定请求进度、布局与迁移预算；ODE–SDE 的受限证据表明两个采样器更一致时可以同时更远离真实分布。两项分别补入 Ch56 和 Ch24；评估、蒸馏和选择性答题仍按各自成本及测试人口限定。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)原件 1,457 条转 BJT，11-28 无条。 | 已检查 | 限该公开 RSS，不代未存档技术稿。 |
| SRC-ANTHROPIC | 官方域名精确日期与模型研究主题补检；同期 Research exact CDX 空。 | 受阻 | 需实际同期 Research 目录或作者正文，不能用旧 Claude 2.1 新闻填补。 |
| SRC-GOOGLE-AI | [Publications 回放](https://web.archive.org/web/20231128054532id_/https://research.google/pubs/)有目录壳；月度博客最晚 11-22；[DeepMind 选择档第 8 页](https://deepmind.google/research/publications/page/8/)读过 11-27／29 两侧。 | 受阻 | 该档未列 11-28，不代全部论文；需可定日归档实体和正文。 |
| SRC-META-AI | 官方域名日级搜索和 [Blog p7](https://ai.meta.com/blog/?page=7)/[p8](https://ai.meta.com/blog/?page=8)的 11-16、11-30 夹界；同期 Research exact CDX 空。 | 受阻 | 博客分页无本日条目不代同期研究目录或作者正文。 |
| SRC-QWEN | 72B Chat 工件窗外；核 [Qwen-VL 仓公告](https://github.com/QwenLM/Qwen-VL)和 [DocVQA 榜](https://rrc.cvc.uab.es/?ch=17&com=evaluation&task=1)。 | 受阻 | 11-28 自报成绩与当前同名榜条 12-07 分开，缺同期协议/报告；不能以仓切片代全源。 |
| SRC-DEEPSEEK | 当窗主支的 README commit 与 PR #57 同差分；独立实际查到 exllamav2 #189 公开提案与当窗答复。 | 已检查 | 不外推为实际模型性能或已发布支持。 |
| SRC-MOONSHOT | 当前 Kimi Platform Blog HTTP 200 未恢复同期实体。 | 受阻 | Kimi 同期官方制品或正文。 |
| SRC-TENCENT-HUNYUAN | 继续暂停，未访问。 | 受阻 | 需明确恢复授权。 |
| SRC-ZAI | 当前研究目录可达，ChatGLM3 默认支当窗检索 HTTP 403。 | 受阻 | 当日目录或同期官方制品。 |
| SRC-BYTEDANCE-SEED | [2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 以 `x-tt-locale: US` 取 11 个实体，声明 12，空游标、无下一页。相邻条目目录标签为 BJT 11-27 和 11-29，当窗无可枚举条目。 | 受阻 | 隔离遗漏的 1 条；当前目录的日期标签不当同期独立首发证据。 |
| SRC-BAIDU-ERNIE | 默认支在窗检索 HTTP 403；[厂方业务页](https://ir.baidu.com/baidu-general-business)的 11-01 ERNIE 4.0 付费开放窗外。 | 受阻 | 技术发布、原仓履历或可用历史目录。 |
| SRC-XIAOMI-MIMO | [官方项目](https://github.com/XiaomiMiMo/MiMo)首版为 2025-04。 | 不适用 | 仅限该主站和项目。 |
| SRC-MINIMAX | 当前技术 Blog HTTP 200，未恢复同期记录。 | 受阻 | 需要本窗主题条目或具名作者原件。 |
| SRC-ARXIV | [本窗两份完整回放与主题查漏](../_sources/daily-20231129/DISCOVERY.md#cs-发现范围)到 #1035。 | 已检查 | 限合同主题；#874 官方版本已撤回，排除。 |
| 表外：[Pika 1.0](https://www.youtube.com/watch?v=6b10jGNNbXQ) | 原发布视频页面带时区日期与发布说明。 | 已检查 | 技术机制未披露，产品发布不入选。 |
| 表外：[Stability AI](https://stability.ai/news-updates/stability-ai-sdxl-turbo) | 两个官方页面和 HF 精确仓树分别核实。 | 受阻 | 早期权重对象不证公共可见性；明确公开的公告在下一 BJT 窗。 |

## 3. 候选与判断

仅列复核后有可限定采用证据的事件。跨渠道补充证据不重记机制首发；不把榜单原始条数当候选数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SpotServe v1](https://arxiv.org/html/2311.15566v1) | 2023-11-28 | 外部撤回期限把请求进度提交、并行拓扑和迁移预算变成共同约束；2+3+3=8 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 抢占与状态恢复](../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界) |
| [ODE–SDE gap v1](https://arxiv.org/html/2311.15996v1) | 2023-11-28 | 近似 score 下的采样器自洽与对目标密度的准确性不是同一量；2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 ODE→SDE 分布反例](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [OccWorld v1](https://arxiv.org/html/2311.16038v1) | 2023-11-28 | 对占用和自车状态做联合 token 预测，并分开 oracle 与观测设置；2+2+2=6 | 标准完成 | 仅报告 |
| [QDIT v1](https://arxiv.org/html/2311.14736v1) | 2023-11-28 | 质量与覆盖联合筛选改变尾部而不必改善均值；2+2+2=6 | 标准完成 | 仅报告 |
| [Positional Description Matters v1](https://arxiv.org/html/2311.14737v1) | 2023-11-28 | 相对位值描述改变合成算术的位数外推；2+1+2=5 | 标准完成 | 仅报告 |
| [Reward Models under Distribution Shift v1](https://arxiv.org/html/2311.14743v1) | 2023-11-28 | 分别改变 prompt 和回答分布以定位排序校准失效；2+2+2=6 | 标准完成 | 仅报告 |
| [AdaDiff v1](https://arxiv.org/html/2311.14768v1) | 2023-11-28 | 按输入分配生成步数并与随机预算对照；2+2+2=6 | 标准完成 | 仅报告 |
| [AutoEval-Video v1](https://arxiv.org/html/2311.14906v1) | 2023-11-28 | 逐题判准把开放回答的评分错误与模型错误分开；2+2+2=6 | 标准完成 | 仅报告 |
| [Confidence-pruning MBR v1](https://arxiv.org/html/2311.14919v1) | 2023-11-28 | 避免为低价值候选支付全部效用求值，保留排序错误代价；2+2+2=6 | 标准完成 | 仅报告 |
| [TORE v1](https://arxiv.org/html/2311.15335v1) | 2023-11-28 | 切开新输入的局部编码与跨步聚合以复用视觉 token；2+2+2=6 | 标准完成 | 仅报告 |
| [Learning to Skip v1](https://arxiv.org/html/2311.15436v1) | 2023-11-28 | 同 token 可以绕过中间子层，后续仍执行，与提前退出不同；2+2+2=6 | 标准完成 | 仅报告 |
| [MoDS v1](https://arxiv.org/html/2311.15653v1) | 2023-11-28 | 在质量与覆盖之外用当前模型失败定义数据必要性；2+2+2=6 | 标准完成 | 仅报告 |
| [PlanBench v4](https://arxiv.org/html/2206.10498v4) | 2023-11-28 | 重要修订：新任务协议及模型对照揭示计划验证和最优不是同一判断；不重复评分 | 深入完成 | 仅报告 |
| [DynamiCrafter v2](https://arxiv.org/html/2310.12190v2) | 2023-11-28 | 重要修订：新增正式质量比较、人评与双流注入消融；不重复评分 | 深入完成 | 仅报告 |
| [Understanding Addition v4](https://arxiv.org/html/2310.13121v4) | 2023-11-28 | 重要修订：扩展训练损失与机制证据，区分合成算法可解读性和外推；不重复评分 | 深入完成 | 仅报告 |
| [UFOGen v3](https://arxiv.org/html/2311.09257v3) | 2023-11-28 | 重要修订：把训练去噪步长与固定单步生成分开；不重复评分 | 深入完成 | 仅报告 |
| [Concept Sliders v2](https://arxiv.org/html/2311.12092v2) | 2023-11-28 | 重要修订：补隔离程度、编辑强度及图像差异的分列评价；不重复评分 | 深入完成 | 仅报告 |
| [DECap v1](https://arxiv.org/html/2311.14920v1) | 2023-11-28 | 重要修订：相对同家族匿名稿新增非配对训练对照；不重复评分，不重记机制首发 | 深入完成 | 仅报告：图像描述编辑，不扩到通用文本解码 |
| [PointDif v1](https://arxiv.org/html/2311.14960v1) | 2023-11-28 | 分开每批独特输入、每输入采样时钟与有效样本数；2+1+2=5 | 标准完成 | 仅报告：点云证据不足以改写通用训练预算 |
| [Voice Anonymization for All v1](https://arxiv.org/pdf/2311.15804v1) | 2023-11-28 | 用同一批协议拆开匿名后识别效用、群体隐私差异与测试集波动；2+1+2=5 | 标准完成 | 仅报告：有限语音防御评估，不作全场景隐私证明 |
| [Code Data Cleaning v1](https://arxiv.org/html/2311.14904v1) | 2023-11-28 | 保留问题与可执行测试用途，比较原始/模块化训练材料；2+2+2=6 | 标准完成 | 仅报告 |
| [Uncertainty-aware Selective QA v1](https://arxiv.org/html/2311.15451v1) | 2023-11-28 | 把选择性答题的置信分位、精度和推理费用三者分开；2+2+2=6 | 标准完成 | 仅报告 |
| [MeshGPT v1](https://arxiv.org/html/2311.15475v1) | 2023-11-28 | 用拓扑相关的离散词汇自回归生成可读三角网格；2+2+2=6 | 标准完成 | 仅报告 |
| [ABEL v1](https://arxiv.org/html/2311.15564v1) | 2023-11-28 | 交替让稠密检索器与重排器相互蒸馏，不靠目标集人工标签；2+2+2=6 | 标准完成 | 仅报告 |
| [UniRepLKNet v1](https://arxiv.org/html/2311.15599v1) | 2023-11-28 | 重参数化的大核把训练表达和推理算子结构分开；2+2+2=6 | 标准完成 | 仅报告 |
| [MKS2 v1](https://arxiv.org/html/2311.15759v1) | 2023-11-28 | 给视觉信息单独参数模块并与文本适配组合，检验模型内存储的成本；2+1+2=5 | 标准完成 | 仅报告 |
| [PIPE v1](https://arxiv.org/html/2311.15806v1) | 2023-11-28 | 用多个可并行量化残差预测器换取精度与执行资源；2+2+2=6 | 标准完成 | 仅报告 |
| [EVCap v1](https://arxiv.org/html/2311.15879v1) | 2023-11-28 | 视觉样例索引与名字解码分别可更新，测试不足/扩展记忆；2+2+2=6 | 标准完成 | 仅报告 |
| [Sieve-&-Swap Video Instruction v1](https://arxiv.org/html/2311.15964v1) | 2023-11-28 | 把弱时间对齐与替换语言标签分开，检查视频训练样本的监督质量；2+1+2=5 | 标准完成 | 仅报告 |
| [Sparsify-then-Classify v1](https://arxiv.org/html/2311.15983v1) | 2023-11-28 | 只训练小的下游读出，不把选择神经元当作基础模型稀疏执行；2+1+2=5 | 标准完成 | 仅报告 |
| [MAST v1](https://arxiv.org/html/2311.16086v1) | 2023-11-28 | 以随机 sketch 定义训练目标，区分与原密集目标的最优值；2+1+2=5 | 标准完成 | 仅报告 |
| [Self-Correcting Diffusion v1](https://arxiv.org/html/2311.16090v1) | 2023-11-28 | 用检测反馈局部改图并单列逐轮成本与成功率；2+2+2=6 | 标准完成 | 仅报告 |
| [Video-Bench v1](https://arxiv.org/html/2311.16103v1) | 2023-11-28 | 把纯视频理解与其它能力分开，并公开评分协议变化；2+1+2=5 | 标准完成 | 仅报告 |
| [LLM Volatility v1](https://arxiv.org/html/2311.15180v1) | 2023-11-28 | 零温度仍需验证重复输出，而不是把温度当确定性开关；2+1+2=5 | 标准完成 | 仅报告 |
| [SinSR v1](https://arxiv.org/html/2311.14760v1) | 2023-11-28 | 蒸馏到单步超分，同时报告质量反侧；2+1+2=5 | 标准完成 | 仅报告 |
| [UHGEval v1](https://arxiv.org/html/2311.15296v1) | 2023-11-28 | 中文自由文本续写中分开词级事实偏差和整体续写相似；2+1+2=5 | 标准完成 | 仅报告 |
| [Minimax Diffusion Dataset Distillation v1](https://arxiv.org/html/2311.15529v1) | 2023-11-28 | 将小样本替代集的覆盖与分类效用共同计量；2+2+2=6 | 标准完成 | 仅报告 |
| [VLM Adaptability and Generalizability v1](https://arxiv.org/html/2311.15569v1) | 2023-11-28 | 对基础与新类别分开评估测试时适配，集成可缓解反侧；2+2+2=6 | 标准完成 | 仅报告 |
| [EgoThink v1](https://arxiv.org/html/2311.15596v1) | 2023-11-28 | 第一人称视图按能力分层，让局部定位与视觉观察差异可复检；2+1+2=5 | 标准完成 | 仅报告 |
| [FreeAL v1](https://arxiv.org/html/2311.15614v1) | 2023-11-28 | 用轻量模型筛弱标注反馈，区分训练内标注准确和独立测集；2+1+2=5 | 标准完成 | 仅报告 |
| [One More Step v1](https://arxiv.org/html/2311.15744v1) | 2023-11-28 | 起始噪声修正改善个别条件，但不保证分布质量共同改善；2+2+2=6 | 标准完成 | 仅报告 |
| [Side4Video v1](https://arxiv.org/html/2311.15769v1) | 2023-11-28 | 保留冻结图像骨干，用侧网络承载时间信息与训练梯度；2+2+2=6 | 标准完成 | 仅报告 |
| [WorldSense v1](https://arxiv.org/html/2311.15930v1) | 2023-11-28 | 用受控符号关系分别验证推断、一致性和信息完整度；2+1+2=5 | 标准完成 | 仅报告 |
| [OODCV-VQA v1](https://arxiv.org/html/2311.16101v1) | 2023-11-28 | 用条件反转检查只靠答题先验的视觉模型，保留数据分布反侧；2+1+2=5 | 标准完成 | 仅报告 |
| [Diffusion-TTA v1](https://arxiv.org/html/2311.16102v1) | 2023-11-28 | 预训练扩散模型为判别器提供测试样本反馈，区分按样本更新与在线共享；2+2+2=6 | 标准完成 | 仅报告 |
| [exllamav2 tokenizer 兼容提案 #189](https://github.com/turboderp-org/exllamav2/pull/189) | 2023-11-28 | tokenizer 兼容与模型架构/权重格式是独立阻塞条件；2+2+1=5 | 深入完成 | 仅报告 |
| [Counterfactual Visual Fairness v1](https://arxiv.org/html/2311.15108v1) | 2023-11-28 | 以同一合成情境内的配对对照诊断类别模型的测量偏差；2+1+2=5 | 标准完成 | 仅报告 |
| [Algorithm Evolution using LLMs v1](https://arxiv.org/html/2311.15249v1) | 2023-11-28 | 在固定问题上先比较多次采样与搜索，再判断演化选择的净收益；2+1+2=5 | 标准完成 | 仅报告 |
| [Unlearning via Sparse Representations v1](https://arxiv.org/html/2311.15268v1) | 2023-11-28 | 冻结编码器后的可选择读出改变遗忘成本，也限制删除语义；2+2+2=6 | 标准完成 | 仅报告 |
| [Functional Diffusion v1](https://arxiv.org/html/2311.15435v1) | 2023-11-28 | 把固定网格的张量去噪改成依样本上下文查询连续坐标的函数表示；2+2+2=6 | 标准完成 | 仅报告 |
| [TexForce v1](https://arxiv.org/html/2311.15657v1) | 2023-11-28 | 在冻结图像生成器时，以文本编码侧的偏好适配分别测单方案和组合；2+1+2=5 | 标准完成 | 仅报告 |
| [Direct2.5 v1](https://arxiv.org/html/2311.15980v1) | 2023-11-28 | 将法线几何与外观分两阶段建模，多视图条件不等于真实几何真值；2+2+2=6 | 标准完成 | 仅报告 |
| [DiffusionAD v3](https://arxiv.org/html/2303.08730v3) | 2023-11-28 | 重要修订：新增缺陷定位的分指标、分场景比较；不重复评分 | 深入完成 | 仅报告 |
| [In-Context Role Sensitivity v2](https://arxiv.org/html/2305.14930v2) | 2023-11-28 | 重要修订：增加中性、任务专长、域和非相关角色的对照；不重复评分 | 深入完成 | 仅报告 |
| [RealignDiff v3](https://arxiv.org/html/2305.19599v3) | 2023-11-28 | 重要修订：扩展语义对齐的对照范围并使粗细两个重排列可独立比较；不重复评分 | 深入完成 | 仅报告 |
| [SMC Steering v2](https://arxiv.org/html/2306.03081v2) | 2023-11-28 | 重要修订：纠正局部约束提议式的概率支持，并明确无偏量；不重复评分 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) 已区分局部屏蔽归零与完整序列条件分布 |
| [WavJourney v2](https://arxiv.org/html/2307.14335v2) | 2023-11-28 | 重要修订：补多体裁音频基准和听众评分，区分文本相关、情绪与节奏；不重复评分 | 深入完成 | 仅报告 |
| [C-VQA Counterfactual Evaluation v2](https://arxiv.org/html/2310.06627v2) | 2023-11-28 | 重要修订：由单类反事实扩展到真实与合成，以及分量和选择子集；不重复评分 | 深入完成 | 仅报告 |
| [h-space Editing v2](https://arxiv.org/html/2310.09912v2) | 2023-11-28 | 重要修订：新增潜空间方向的再识别、人评与图像分布代价；不重复评分 | 深入完成 | 仅报告 |
| [LaMo Offline RL v4](https://arxiv.org/html/2310.20587v4) | 2023-11-28 | 重要修订：增加不同离线数据质量切片与额外 Atari 任务；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [SpotServe v1](https://arxiv.org/html/2311.15566v1)

§3.2–3.4 先选择 DP/PP/TP 布局，再在设备图上减少需搬数据，最后用迁移顺序限制峰值缓冲，并不是只更换请求路由。§4.1 在实例撤回时只运行剩余时间减迁移预算能容纳的完整解码迭代，保留已完成 token 对应 KV；实例加入的停点目标不同。§4.2 提前失去实例时可放弃 KV 重算，必需权重分片的所有副本都失去才冷读，不作任意点恢复保证。§6.1–6.2 图 5–7：两个真实 20 分钟可用性窗口在 g4dn.12xlarge（每实例四张 T4）回放，并另构混合按需轨迹；LLaMA-30B P99 相对重并行无迁移约快 1.34–2.43 倍、相对重路由 2.14–9.13 倍，部分重路由已经过载，不能当相同队列人口。GPT-20B 的最多节约 54% 另测，同时许可平均时延上升不到 18%、P99 不到 90%，并非同一 SLO。`INFER-SCHEDULING` [Ch56 抢占与状态恢复](../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界) 已补入外部撤回截止的采用条件：低估解码或迁移耗时可能超期；高估搬迁则会过早停步。原保留/重算和不规则 TP 段仍分别解释已有状态与布局约束。

### [ODE–SDE gap v1](https://arxiv.org/html/2311.15996v1)

§3.1 Thm 1 在有界带合适边界条件的域、足够光滑的势函数与相同末端条件下，以 Fokker–Planck 残差控制近似 ODE/SDE 边缘之间的 W₂，不直接界定真实数据误差或任意离散步长。§4 表 1–3，Gaussian mixture 中 `w_R=0→10` 的 ODE/SDE W₂² 从 0.011599 降到 0.002208；ODE 到真分布从 0.010967 变 0.017225、SDE 从 0.002180 变 0.015989，三个量必须分报。合成二维、离散网格及特定势网络不是大型图像模型效果或实际采样用时。[Ch24 的 ODE→SDE 讨论](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)在精确 score 的理想条件后接此反例，仅支持“彼此更一致不保证各自更接近目标”，不将界或实验当通用采样保证。

### [OccWorld v1](https://arxiv.org/html/2311.16038v1)

§3–4 表 1 在同为真值输入的 Copy&Paste 和 OccWorld-O 上，未来一至三秒 mIoU 均值 11.33→17.14；这不是摄像头输入的质量。表 2 的 OccWorld-O、D、S 平均 L2 为 1.17、1.40、1.83 m，同时改变输入与监督；无标注 S 行对应离线几何冲突率 2.02%，不能按真值行给部署许可。另有不同的 VAD 指标口径，不能跨组排大榜。不从轨迹/占用指标推出真实控制闭环、碰撞安全或普适世界状态。

### [QDIT v1](https://arxiv.org/html/2311.14736v1)

同日原榜 #48；§3–4 表 1：Mixed 270K 上固定 50K，Quality→QDIT 的 HH 底部 10% 从 1.186 到 1.223，配对相对 Random 的胜分 1.065→1.051、底部 40% 败率 34.78→35.22；Alpaca 9K 底部 10% 反由 0.590 降 0.573。多样性是在特征/质量评分下重排，额外嵌入、判断和筛选成本需计；不把模型评审刻画的底尾写成所有真实用户的最坏条件。

### [Positional Description Matters v1](https://arxiv.org/html/2311.14737v1)

同日原榜 #49；§3 表 4–6 分开反转、补齐与中间过程。在同 2–10 位加法训练下，11–13 位测试 Basic 为 0/0/0，Random Space 为 .99/.09/0，Recursive Scratchpad 为 1/.96/.55。格式、输出预算和学习目标共同改变；不能单归给位置编码，也不推广到一般数学推理。

### [Reward Models under Distribution Shift v1](https://arxiv.org/html/2311.14743v1)

同日原榜 #53；§3–4 图 1–3 以构造的 prompt/response 扰动分别做 preference 排序正确率、置信度、检测 AUROC/FPR。回应近分布移位处置信度降幅小于准确率，远移位则可同步降低；与 prompt 移位相对温和的校准趋势不是同一个变量。两项分数检测只比较本文定义的移位和模型，非生产漂移检测或任意反馈标注下的回报门；记录失效边界，不采构造细节。

### [AdaDiff v1](https://arxiv.org/html/2311.14768v1)

同日原榜 #69；§3 的预算经提示难度预测，表 1 COCO-2017 固定 SD 30 步/1.44 s/FID 22.48，随机约 30.03/1.41 s/22.50，AdaDiff 28.61/1.35 s/21.92；SD 10 步更快（0.58 s）但 IQS 0.215 对 AdaDiff 0.412。指标不是统一质量标尺，另有训练预算预测器，不能按平均步数直接估生产尾时延或逐图保真。

### [AutoEval-Video v1](https://arxiv.org/html/2311.14906v1)

同日原榜 #121；§3–4 表 3 在模型和人类答案混合集上，按题规则评分准确 97.0%，无规则统一提示 87.0%；在 GPT-4V 答案子集分别 96.6 与 69.5。对照为作者试集和判定，不是回答模型准确率；规则编制和人工核验有费用，不视为无人工可扩展的通用评估。

### [Confidence-pruning MBR v1](https://arxiv.org/html/2311.14919v1)

同日原榜 #127；§3 bootstrap 候选优势用于早裁剪。表 2 的德英 100 句、3 次实验，效用计算 193.01→12.96 s，而总时 397.82→210.57 s，beam-10 为 26.79 s；生成和 embedding 仍付费，图 3 明示误剪随置信与参考样本而变。作者比较只支撑三种语言对与所选效用，不承诺等译质的全局最优。

### [TORE v1](https://arxiv.org/html/2311.15335v1)

同日原榜 #295；§3、表 2，SUN360 同 8×32²，ViT-B AME++ 13.6 GFLOPs/76.2%，TORE+AME 8.0/77.2%；CIFAR-100 28.6/77.9 对 19.2/78.9。复用前段受训练和可见区域策略约束，缓存驻留、逐步控制与实际时延不等于 FLOPs；不推广为普通 ViT 任意中间状态可增量等价。

### [Learning to Skip v1](https://arxiv.org/html/2311.15436v1)

同日原榜 #342；§2 与图 4–6：训练使用逐 token 的门并约束有效层密度；将学习门换随机门会改变多个 NLG/NLU 结果，说明不是任何等密度子网都有同能力。图 4(c) 解码/每 token 时与 (d) 训练速度分开，算力与时间受门控、稀疏调度、batch 影响。限作者规模，不把等有效 FLOPs 写成同参数、同总训练费或线上吞吐保证。

### [MoDS v1](https://arxiv.org/html/2311.15653v1)

同日原榜 #433；§3 的质量评分、K-center 种子和模型导向的追加选择分别有成本；图 5 固定混合集比较覆盖选择/随机，图 6 再比较只用种子，图 7 增量的胜分由 ChatGPT 评，并非同表 1 的 GPT-4 或独立人评。仅采用同一阶段对照下的必要性信号，不把用模型过滤、生成和评估的成本当成零。

### [PlanBench v4](https://arxiv.org/html/2206.10498v4)

同日原榜 #724；§6–7 表 1 的 Blocksworld，GPT-4/I-GPT3 生成 206/600 vs 41/600、成本最优 198/600 vs 35/600，与父版 500 例/旧模型不能当成同协议差。表 2 将同类规划改名后更难；deceptive 行 I-GPT3 14/600 与印刷 0.23% 不能同时成立，按可复算分母为约 2.33%，不当作可采纳的作者百分点。静态符号规划不代表有工具的真实长程 Agent。

### [DynamiCrafter v2](https://arxiv.org/html/2310.12190v2)

同日原榜 #929；表 1 UCF-101 对 I2VGen-XL 的 FVD 429.23 vs 571.11，KVD 62.47 vs 58.59 方向相反。表 3 在 MSR-VTT，删 VDG 一行 FVD/PIC 159.24/.6945 好于完整 234.66/.5803，图像忠实度和时间变化不能由一个数代替。表 2 的输入一致性允许多选，不给系统总榜。父版已有图像语义和像素两路，本次采用的是评价和训练配置，不另记首发。

### [Understanding Addition v4](https://arxiv.org/html/2310.13121v4)

同日原榜 #931；附录训练 5/10/15 位终值分别 0.009/0.011/0.031，不是未见位数准确率。父版已做残差平均消融并把位置称为 layer；v4 更正为输入/输出序列的 row，再说明单头消融。单层模型的中间位置不是新增 17 层；仅采用位置澄清及训练尺度对照，不把父版消融当新机制，不从行为图或局部消融推出真实模型通用心算程序。

### [UFOGen v3](https://arxiv.org/html/2311.09257v3)

同日原榜 #981；父版的前向条件字误纠正不重复。v3 附录 A.4 表 7–9 补参考系统的定性结果与训练步长消融；在推理始终一阶采样的条件下，1000→250 的 FID-5k 32.92→22.5，125 又变 24.7；CLIP 最好为 500 配置 .314，不是 250 的 .311。只能界定给定训练和数据，表 7–8 不给等时延/等训练费用结论。

### [Concept Sliders v2](https://arxiv.org/html/2311.12092v2)

同日原榜 #1003；v2 §10–12、图 14 的 15×12 配置与表 4，P2P/Composition/本法的 Interference 为 .33/.38/.10、LPIPS .15/.13/.06，ΔCLIP 1.10/3.14/3.93 不能写成同编辑强度。属性检测器及所选编辑人群构成边界；不由负方向截断或代理量授通用解缠、无偏和任意 prompt 保真。

### [DECap v1](https://arxiv.org/html/2311.14920v1)

原榜 #128。[OpenReview 匿名原件](https://openreview.net/attachment?id=xUzjizyzHg&name=pdf#page=7)已含 §3.4 的同轮预测和 T1 的旧比较（原 TIger/DECap：614.23/277.30 ms，CIDEr 176.7/173.7）。论坛挑战及 API 403 仍不能确定原稿可见时钟。本窗只采用 arXiv 确版在 T1–2 新添的非配对 TIger-N 基线：T1 同四轮、同为非配对训练的 TIger-N 对 DECap 为 611.72 对 277.30 ms、CIDEr 145.0 对 173.7；T2 随机参照十轮也新列 1417.09 ms/23.5 的 TIger-N。训练数据构造和预测器不同，不将时差全归并行头，也不把这个历史日写成机制首次公开；仅报告图像描述，未测通用解码和服务尾时延。

### [PointDif v1](https://arxiv.org/html/2311.14960v1)

原榜 #143；§3、§4.3/T7 在每批 128 个独特输入、每个输入 4 个噪声时刻、共 512 个训练项的比较中，改变时刻的采样区间数 1→4，点云分割 mIoU 69.68→70.02、mAcc 75.90→77.05。512 个训练项不是 512 个独特点云，改的是扩散时间覆盖；表也比较其他独特输入数，未把可见差值与方差、墙钟或其它任务的资源收益绑定。不把结果当作大模型训练通则。

### [Voice Anonymization for All v1](https://arxiv.org/pdf/2311.15804v1)

原榜 Cross #679。作者 [9 月仓确版](https://github.com/AnnaLesch/bias_evaluation_TIMIT_benchmark/tree/8ecc6f07b46778caed925eed50f46e862585cc97)已具两组测试名单与抽样说明，不重收数据集首发；其中未披露本采纳内容的语音检测和识别实验。v1 §§3–5、Figs. 1–3 在两组小型 TIMIT 测试切片比较匿名后语音的识别错误率与说话人核验差异；在同一测量条件下两个基线对话者组的隐私等级顺序反转，更严格测试条件下总体隐私指标还可能下降。只保留分群和分任务评价证据，不记录重识别的构造或执行；不足以推出跨语言有效、匿名完成或部署合规。

### [Code Data Cleaning v1](https://arxiv.org/html/2311.14904v1)

原榜 #119；§3–4 表 3，CodeLlama-7B 的 APPS 入门 ICL Pass@1 为 14.2→17.5、面试题 1.8→2.2；这是 ICL 行，不能嫁接到微调结果。图 3 的清洗子集与原数据对照不计同等构造成本；保留测试正确性、格式和合成预算的边界，仅处理一般编程。

### [Uncertainty-aware Selective QA v1](https://arxiv.org/html/2311.15451v1)

原榜 #348；表 2 按可答阈值/保留覆盖比较排序，不能把缩小回答人口后的精度写成全样本质量。原表列出的参数、平均相对推理时间分别看：组合方案 1.2075 倍时间、ensemble 4.997 倍，参数和采样轮数是不同费用；该计量条件不代表托管模型或换域也能达到同覆盖。

### [MeshGPT v1](https://arxiv.org/html/2311.15475v1)

原榜 #354；§3 图 3–5，邻居面编码再量化，生成序列后解为离散坐标面，不像像素输出需通过等值面重建。表 2 人评形状/三角化相对 GET3D 为 68.37%/73.47%，表 1 的简化版 GET3D* 不是同一对照；训练类别与面数截断限制细节，不保证通用水密或复杂场景几何。

### [ABEL v1](https://arxiv.org/html/2311.15564v1)

原榜 #394；§3–4 表 3 在同 BERT 初始化下 DRAGON/ABEL 平均 nDCG@10 46.8/47.2，RetroMAE 下是 47.4/48.0；图 5 去重排或改合成查询不等于同一训练数据/循环费用。只支持 BEIR/本文无目标标注设定，不能拿推理只用稠密检索当作训练也无额外模型代价。

### [UniRepLKNet v1](https://arxiv.org/html/2311.15599v1)

原榜 #411；表 2 同 13×13 目标层，未重参数化/膨胀支路方案 81.4/81.6 准确及 45.8/46.5 mIoU；同等感受野非膨胀分支也有 81.6，但 mIoU 46.2。§3 的等价折叠只对相应线性分支成立；表 1 实测吞吐与跨模态预处理分开，不假设任意设备后端都高效。

### [MKS2 v1](https://arxiv.org/html/2311.15759v1)

原榜 #468；表 3 同 410M 视觉模块而把图像样本 2.3M→12.3M，COQA 44.06→46.12，但 PIQA 67.10→64.68；不同任务、参数量和监督不能合成记忆增强普适结论。模块权重不是可单独删除某条视觉知识的数据库，也没有证明持续知识更新或跨模态去混淆。

### [PIPE v1](https://arxiv.org/html/2311.15806v1)

原榜 #486；§3 分组残差避免原来多个串行依赖，按假设只近似目标网络。§4.3.1/表 1 的等 BOPs W6/A6 对 PIPE W4/A6+残差不等于等 kernel、并发或内存，§4.3.2/图 4 另含可平行化设定。并行份数会增驻留、合并与调度；图像和 BERT 对照不能上升成 LLM 吞吐倍数。

### [EVCap v1](https://arxiv.org/html/2311.15879v1)

原榜 #514；§3 通过图像特征取物体名用于生成而非改 LLM 权重。表 4 原 LVIS 在 NoCaps overall/Flickr 为 119.3/84.4；删 60% 后 119.0/85.1，扩 WHOOPS 为 119.0/84.9。更多记忆不保证每域更准；另计索引误检、适配与解码，局部图像描述结果。

### [Sieve-&-Swap Video Instruction v1](https://arxiv.org/html/2311.15964v1)

原榜 #555；表 5 相同 48K 预训练视频，Only Sieve 对 Sieve-&-Swap 在 YouCook2 的 CIDEr 为 38.02→40.14、SODA-C 6.75→7.20；样本对 0.51M/0.84M 变成 0.51M/0.51M，变的不只有文本可读性。只留烹饪过程定位与监督设计，不视为无需对齐标注的通用视频指令方法。

### [Sparsify-then-Classify v1](https://arxiv.org/html/2311.15983v1)

原榜 #562；表 2 IMDb 的冻结 GPT2 基线加 STC 改善 6.40%，训练 FLOPs 估计 36.42% 的分母是一轮全量微调；筛选所需的层激活仍要提取，参数百分比不是在线资源。对监督分类成立不证明生成速度、检索能力或任意稀疏层可安全删除。

### [MAST v1](https://arxiv.org/html/2311.16086v1)

原榜 #597；§2–3 Thm 1 在光滑/强凸条件及相应 sketch 矩约束下界定相对原问题的偏差，围绕锚点距离解释为何稀疏条件不免费。收敛到 sketch 目标不等于恢复原目标；理论收敛或图 3 迭代数不能兑现稀疏硬件吞吐/LLM 质量。

### [Self-Correcting Diffusion v1](https://arxiv.org/html/2311.16090v1)

原榜 #599；§3 和表 2 同 SD 设置下平均 28.5→54.5→60.0%，一轮与两轮分别多做检测/解析/潜空间编辑，且属性从 24→25→31%，各维差异大。只采用评测覆盖的文字图像一致性差异，不套论文的保证表述或把循环当免费生成。

### [Video-Bench v1](https://arxiv.org/html/2311.16103v1)

原榜 #610；表 2 的 MSVD-QA* Video-ChatGPT 57.50，C-UniVi 38.15；ActivityNet-QA 同两者 46.60/48.50，名次可随任务倒转。星号重构题、短视频扩展及表 3 换 T5 判定会改变测量人口；不能把所有任务简单加总成开放视频理解能力。

### [LLM Volatility v1](https://arxiv.org/html/2311.15180v1)

原榜 #645；§3–4 仅保留 LLaMA2-7B 单标题三次重复和 GPT-3.5 每批 50 标题的观察；两者温度档、批提示与字符串提取协议不同，不能直接比较谁更稳定，也不认定某一硬件或服务因素为因果。没有使用投资回报、量化策略或金融推荐。

### [SinSR v1](https://arxiv.org/html/2311.14760v1)

原榜 #63；表 1 RealSR 中 ResShift-15 / 仅蒸馏 / 完整 SinSR 的 CLIPIQA .5958/.6119/.6887；MUSIQ 59.873/57.118/61.582，而完整仍低于其它对照 BSRGAN 的 63.586。步数不等于延迟，训练有教师和额外约束；仅超分感知，不当作通用单步生成与质量等价。

### [UHGEval v1](https://arxiv.org/html/2311.15296v1)

原榜 #278；§3–4 的新闻续写把有问题的局部关键词与参考文档对齐；模型生成不要求在二选一中猜答案。按原新闻表，NUM 的平均标注关键词 2.54/8.07，DOC 为 2.15/8.43，不宜跨类汇总当统一幻觉率。图 3 的分词路径让词级准确和 BLEU/ROUGE 口径不同；只说明该新闻集能诊断的错误，不能外推所有中文对话。

### [Minimax Diffusion Dataset Distillation v1](https://arxiv.org/html/2311.15529v1)

原榜 #377；表 1 ImageWoof 10 张/类下 ConvNet-6 原 DiT 34.2±1.1、方法 37.0±1.0、Full 86.4±0.2；ResNetAP-10 上 IDC-1 39.1±0.5 和方法 39.2±1.3 不支持稳定优势。训练生成器以及加工替代集的成本不计为零，结果不是原分布知识无损压缩。

### [VLM Adaptability and Generalizability v1](https://arxiv.org/html/2311.15569v1)

原榜 #397；表 1 SUN397 零样本 75.35，VPT+TA 74.52，固定系数集成 78.68；Stanford Cars 则 74.89、68.40、74.22。最优集成系数若依赖目标样本选择，不是默认可用，另计两路推理。窄取舍是适配已见类的收益不推出新类收益。

### [EgoThink v1](https://arxiv.org/html/2311.15596v1)

原榜 #410；表 3 的 LLaVA-1.5-13B 平均 55.3，并非各能力均领先；与 BLIP-2-11B 的存在/计数等列需要逐任务比较。单图、单答案及自动分的 protocol 不验证连续交互能力，第一人称数据也不等于严格隔离了视角与对象/问法分布。

### [FreeAL v1](https://arxiv.org/html/2311.15614v1)

原榜 #416；只采用通用 NLP。表 1 SST-2 的 GPT 轮 1 自标 92.16，轮 3 经第 2 轮筛选 94.93；表 1 不是 held-out，表 2 才是独立测试。追加上下文与多轮模型调用均付费，并不证明替代所有人工标注或医学泛化。

### [One More Step v1](https://arxiv.org/html/2311.15744v1)

原榜 #466；表 2 固定 50 步 DDIM，SD1.5 OMS 使 Wasserstein 22.47→7.84、precision .60→.64，同时 FID 12.52→14.74、recall .55→.46。附加模块有自己的训练和一步成本；修好所定义的先验偏差并不是优化任意质量评价。

### [Side4Video v1](https://arxiv.org/html/2311.15769v1)

原榜 #471；表 2 ViT-L/14 动作识别对 DiST，两行的训练内存 18.1→15.3、准确率 70.8→70.6，增大侧网络可到 71.8 但内存变 37.0。按作者同 batch 切片比较，而不把可训练参数、训练峰值和推理流式显存混为一个指标。

### [WorldSense v1](https://arxiv.org/html/2311.15930v1)

原榜 #538；表 2 GPT-3.5 55.6±.4、GPT-4 75.6±.4、Llama2-chat 56.2±.3、同结构专训 +1M 为 77.4±.4；专训样本量不是零样本可比前提。图 3 还分平凡/正常条件，关系合成任务不等同世界事实、视觉一致性或真实 Agent 行动。

### [OODCV-VQA v1](https://arxiv.org/html/2311.16101v1)

原榜 #608；表 2 基础与反事实版本的 Yes/No 在所述切片是全反分布，因此必须联合看配对关系、计数和输入语义。表 5 的 GPT-4V 是每任务 100 个选出难例，不和全量模型分直接排。只保留视觉可观测性与评价漏洞的防御结论，不复刻风险用例。

### [Diffusion-TTA v1](https://arxiv.org/html/2311.16102v1)

原榜 #609；表 1 ResNet18 的 ImageNet-A 从 1.4 到单样本方法 6.1，ImageNet-C 2.6 到 4.5，而在线 TENT 对照 12.1；后者看过的跨样本上下文属于不同协议。生成反馈要重复计算与更新，评价固定图像条件，不授权边缘时延、开放域鲁棒或模型持续进化。

### [exllamav2 tokenizer 兼容提案 #189](https://github.com/turboderp-org/exllamav2/pull/189)

与 DeepSeek-Coder README 的 #57 是同条适配线。#189 开帖 BJT 11-28 14:52:05；首次提案明确区分 Hugging Face tokenizer 和 SentencePiece。审查指出 Falcon 还受架构/模块支持约束，EXL2 当时未测；因此只有 tokenizer 入口条件，不说支持矩阵已经通过或合并发布。安全层仅保留第三方代码加载不得因 tokenizer 自动获信任的防御原则；不运行提案或记录不安全的操作。

### [Counterfactual Visual Fairness v1](https://arxiv.org/html/2311.15108v1)

同日原榜 #205；§3–4 表 1 用人工真实性和属性保真双检查控制合成质量，表 4–5 把基础与难标签的分类任务分开。同一情境降低部分混淆，却仍受外貌代理、生成器与标注者分布影响；只作非操作性的评估有效性证据，不冒充真实人口上群体公平认证。

### [Algorithm Evolution using LLMs v1](https://arxiv.org/html/2311.15249v1)

同日原榜 #260；§3–4 以同 TSP 目标下的原 LLM 平均、best-of 和演化版本分组；主表显示 GPT-4 平均解可明显劣于其 best-of，AEL 再有差异，既非单次生成改变，也不代表直接训练算法。需要额外执行、评估和选择预算，只纳入普通 TSP，不泛化至真实安全、自动化漏洞开发或其它任务。

### [Unlearning via Sparse Representations v1](https://arxiv.org/html/2311.15268v1)

同日原榜 #266；只核通用视觉类遗忘。表 2 和图 2–4 把遗忘集识别下降与保留识别精度分别记录，在已经训练好的离散读出上调整活跃关联；预训练编码和额外拟合仍非免费。不能把读出不再输出某类写成原始记录或底层可提取表征已被删除，也不授合规证明。

### [Functional Diffusion v1](https://arxiv.org/html/2311.15435v1)

同日原榜 #341；§3 表 1 与图 3–5：连续域的随机函数与坐标查询分开，但计算依赖抽样的有限上下文及噪声相关结构。用形状 SDF 和插值实例只证明给定的近似与实现，不意味着任意数据/拓扑可同一模型无损生成，查询密度和缓存的成本仍需计。区别 11-27 DDO 加了 MNIST-SDF 离散分辨率对照，这次是另一实现与证据，不重复合并。

### [TexForce v1](https://arxiv.org/html/2311.15657v1)

同日原榜 #434；同样 seed/prompt 的表 1，HPSv2 SDv1.4 .2752、TexForce .2767、AlignProb .2821、两者合用 .2914。组合增益不能全部归单侧；图 4 训练进度也不是端到端推理费用。奖励代理与训练预算限制可推广性，无需把用户偏好简化成通用人评。

### [Direct2.5 v1](https://arxiv.org/html/2311.15980v1)

同日原榜 #561；主表同 T2N 的 FID，从无 2D 联训 43.61 到完整 36.08；较少 3D 数据的 CLIP .294 高于完整 .289，说明代理指标不一致。全文的约十秒来自作者给定生成与后处理设置，额外优化/输入、视图不一致或复杂几何均未消除；不拿渲染 FID 当拓扑精度。

### [DiffusionAD v3](https://arxiv.org/html/2303.08730v3)

Replacement #774；[精确父版](https://arxiv.org/html/2303.08730v2)。v3 表 1 VisA 平均图级 AUROC/pixel PRO 为 98.8/96.0，RD++ 为 95.9/93.4；表 2 跨四集另列 AUROC、PRO、AP，不能用前两项替 AP。v2 已有单步重构，新增图 2 比的是作者图像/设备和分辨率条件，不授其它工业工作负载的实时性或泛化。

### [In-Context Role Sensitivity v2](https://arxiv.org/html/2305.14930v2)

Replacement #819；[精确父版](https://arxiv.org/html/2305.14930v1)。v2 图 4 在 MMLU 各领域/子任务分别报告中性、任务专家、域专家与非相关角色，图 5–6 将 CLIP 变体与语言模型独立变化。局部表现随角色而变不证明角色获得了真实能力或因果消除偏差；旧版本已有角色提示。仅采非操作性量测，不复述操控或敏感身份例。

### [RealignDiff v3](https://arxiv.org/html/2305.19599v3)

Replacement #827；[精确父版](https://arxiv.org/html/2305.19599v2)。确保确版标题换写不当新家族。v3 表 2 无重排/coarse/fine/组合的 FID 为 13.7599/7.5349/9.3622/6.9617，但仅 fine 的 CLIP .1371 低于无重排 .1626；表 1 的任务评审与 FID 不互换。额外语义重排与计算预算仍需计费，不能将组合效果都分配给单部件。

### [SMC Steering v2](https://arxiv.org/html/2306.03081v2)

Replacement #831；[v1 §2.2](https://arxiv.org/html/2306.03081v1#S2.SS2) 的印式将二值允许掩码乘到 logits 再 softmax。两个零 logits 只允许第一个时，这会仍给第二项 1/2，而 [v2 对应式](https://arxiv.org/html/2306.03081v2#S2.SS2)在概率空间将第二项置零，再用非零允许质量归一化。旧版紧邻的权重式已经使用允许集质量；本窗修正的是提议分布及其权重的支持一致性，不是 SMC 或约束解码首发。§3 的无偏声明针对边际似然、未归一化后验积分，不扩张到有限粒子自归一化后的期望；未追认实现曾照错式运行或修订带来新性能。[Ch20 Sampling](../../../../books/part-02-model/20-sampling.md) 已有屏蔽与零质量退路，本窗不重复写入。

### [WavJourney v2](https://arxiv.org/html/2307.14335v2)

Replacement #851；[精确父版](https://arxiv.org/html/2307.14335v1)。v2 §4–5、表 2–4：WavJourney/AudioLDM 的 Relevance 为 3.52/2.18；节奏给 3 为合适而不是越高越好，2.97 和 2.50 比较应按离目标中点距离解释。表 3 的文本转音频客观量与表 4 故事人评不能混。父版已有脚本和分段生成，新增的是评测和复核依据。

### [C-VQA Counterfactual Evaluation v2](https://arxiv.org/html/2310.06627v2)

Replacement #912；[精确父版](https://arxiv.org/html/2310.06627v1)。v2 表 3 LLaVA-1.5-13B 数量直接题从原问 62.0 到反事实 41.0；布尔从 88.0 到 60.7；图像不变但前提变化，差不是图像理解整体退化。表 4 的推理提示没有消除主要下跌，表 5 GPT-4V 的选择子集不直接与整表排。仅采受控反事实评价。

### [h-space Editing v2](https://arxiv.org/html/2310.09912v2)

Replacement #921；[精确父版](https://arxiv.org/html/2310.09912v1)。v2 表 1 分类重建准确不是人评；表 2 Anime/CelebAHQ 的 raw→shifted FID 为 8.96→9.21/15.79→16.70，AFHQ 13.24→12.65。局部编辑方向可识别不保证图像总体分布保真。只采图像潜空间的测量，不采用敏感属性编辑示例。

### [LaMo Offline RL v4](https://arxiv.org/html/2310.20587v4)

Replacement #955；[精确父版](https://arxiv.org/html/2310.20587v3)。v4 附录表 8–10 加 Medium-Replay、Medium-Expert 与 Freeway/Asterix 的对照；算法主体仍把已训练的 LM 当决策序列初始化。归一化分数用随机与专家参照，不能跨数据/游戏直接相加；新增小任务增强覆盖但不证明在线跨域、真实安全或同样采集成本。

## 5. 缺口与下一步

**本窗终态保留项**：以下时序或来源缺口不用于正面证据、不进入 Books、不支持无遗漏断言。仅在具名重开条件满足后定点重开。DECap 的匿名版可见时刻未确定，只影响旧机制首发；表内只用本次确版可区分的 TIger-N 新对照。

- [SDXL Turbo](https://stability.ai/news-updates/stability-ai-sdxl-turbo) 的公开公告和研究页为 BJT 11-29。仓有本窗 23:45:26 的权重对象，缺当时公开可见性；仅以同时期公有仓事件、可信快照或官方贴文重开归属。
- [Qwen-VL-Plus](https://github.com/QwenLM/Qwen-VL) 的 11-28 官方说明只给单模型和无 OCR 流水线／ensemble 的榜单主张；[正式榜](https://rrc.cvc.uab.es/?ch=17&com=evaluation&task=1)目前可读同名记录是 12-07。缺当窗的 submission ID、协议与技术材料，不将成绩纳入；有可定窗的正式评测/技术报告才重开。
- Anthropic、Google Research 论文目录、Meta Research、Qwen 研究目录、Moonshot、Z.ai、Seed、ERNIE、MiniMax 仅恢复 §2 的有限切片。Google 需带日字段的历史实体；Seed 需有题名、链接、日期的实体分页；其余需同期官方正文、可核的完备目录或公开权重/代码事件。用户另授权才恢复混元。
- #391 [ET3D](https://arxiv.org/html/2311.15561v1) 的 11-27 [项目仓确版](https://raw.githubusercontent.com/et3dProject/et3dProject.github.io/72aee50f42b166bc5b40f79c4b28cb807552563b/index.html)已载同一蒸馏主张、流程图及 8ms；提交时钟不等公开时钟。未恢复能判定其公开范围和基线表是否首次新增的同版项目或早稿；只有具时间的确版发布记录或含必要对照的早期全文才重开，不收裸倍率。

**具名排除（不当缺口）**：
- #874 官方 [v2](https://arxiv.org/abs/2308.14306v2) 和 [v3](https://arxiv.org/abs/2308.14306v3) 均标记撤回，v3 说明实验数据有重大问题。排除，不恢复撤回稿，也不使用旧实验或操作细节。仅有新的未撤回版本时按其自身公开日重新判断。
- #922 [v2](https://arxiv.org/html/2310.09926v2) 不是只有链接：把抽签前按剩余概率拒收的步骤写明，但公式求和下标与文字仍不齐。作者验证限生物医学专用分类任务，未提供适用于本项目的通用条件或独立评价；按范围排除，不把印式改成通用校准实现。

## 6. 复核

复核者：主对话（非日报作者，合并另一非作者 ASD-20231129-EXCL 的独立检查）

结论：通过

[候选、确版与写后回执](../_sources/daily-20231129/CALIBRATION.md)及[排除回执](../_sources/daily-20231129/EXCLUSIONS-CALIBRATION.md)：重取同期原榜、OpenAI 实际 RSS、Seed 11/12 实体及 GitHub 提案和答复，核最终 60 个候选的采用命题、必要对照、成本与 Books 处置。检查具名高信号排除与分层抽样，不称为 1,035 篇逐稿复核。复核增加 SMC v2 的支持纠错及两项视觉局部反证，定点处理 DECap 匿名早稿、语音防御评价及 ET3D 日期，移除撤回版的恢复请求。实际检查 Ch56 外部撤回的最新可迁移步和 Ch24 的两分布反例及原邻接，两处写后通过。未复现实验；§5 保留项不进入正面证据或 Books。

机器校验：V3 结构、窗口、候选和审阅标记通过，不替代语义复核。
