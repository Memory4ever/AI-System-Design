# Daily Research — 2024-02-15

**规范：** V3
**窗口：** 2024-02-14 ～ 2024-02-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:40:03+08:00

## 1. 结论

本窗保留 34 个家族，其中 6 项是重要修订。外部验证的接受权和模型自评不能混同；Tandem 独立生成和带目标验证的 SPEED 是两条路径；LWM 的长视频训练组合不等于 RingAttention 初发，能接收的窗口不等于任务能用的窗口。Tandem 的块间表征交接已写入 Ch48，通过独立写前和写后复核。两项新增的评价纠错只记于本报，不把更正后的评测人口或任务名当重跑结果。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 同批可读实体中，02-14 08:00 GMT 的 [防御披露](https://openai.com/index/disrupting-malicious-uses-of-ai-by-state-affiliated-threat-actors/)在窗；02-13 Memory 和 02-15 Sora 为日期邻接、均窗外 | 已检查 | 只用官方披露的防御事件和范围，不提取对手方法或未披露检测参数 |
| SRC-ANTHROPIC | 现 [Newsroom](https://www.anthropic.com/news)一般列表不达 2024；[旧过滤页](https://www.anthropic.com/news?subjects=alignment)随可读实体跨到 02-16 safeguards / 12-19 API 公告；[02-16 原件](https://www.anthropic.com/news/preparing-for-global-elections-in-2024)确认在窗后 | 受阻 | 过滤页不代表机构全档，需同期 Research 可读快照或具名原件 |
| SRC-GOOGLE-AI | [DeepMind Publications P6](https://deepmind.google/research/publications/page/6/) 02-15/14/13 邻接；02-14 [Premise Order](https://deepmind.google/research/publications/75421/)是目录日期，所链 arXiv 公开界落在北京时间 02-15；[Google Research 二月博客](https://research.google/blog/2024/02/)02-14 有 [concept drift](https://research.google/blog/learning-the-importance-of-training-data-under-concept-drift/)，所述 [2212.05908](https://arxiv.org/abs/2212.05908) 是旧论文 | 受阻 | 目录不能单独证明 Premise Order 另有本窗公开正文；§5 保留，不把旧论文博客重收 |
| SRC-META-AI | [官方 Blog P8](https://ai.meta.com/blog/?page=8) 可定位 V-JEPA 的 [Blog](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/) / [论文页](https://ai.meta.com/research/publications/revisiting-feature-prediction-for-learning-visual-representations-from-video/) 均标 02-15；同批历史 P19 缓存可见 02-12 后跳 01-30 | 已检查 | 仅限可见历史卡片与具名项目，非 FAIR 全库 |
| SRC-QWEN | [官方博客 P8](https://qwenlm.github.io/blog/page/8/) 本窗夹在 03-28 MoE 与 02-04 Qwen1.5 之间；[Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 主页日期与列表一致，代码主线当窗 HTTP 200 空 | 已检查 | 可见博客和仓的主线切片，不替后补新闻或所有型号发布 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)止于后来产品索引；DeepSeek-LLM/MoE/Coder 三个公开仓默认主线按本窗查均 200 空数组 | 受阻 | 需同期具名报告或官方历史索引；空数组仅证所查默认分支 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)在同批可读实体最低 2024-05-29；[平台发布记录](https://platform.kimi.com/docs/changelog)最低 2024-04，05 段记 Blog 上线 | 受阻 | 博客后建不等同期无机构发布，待 02-14 官方旧站/单件原文 |
| SRC-TENCENT-HUNYUAN | 暂停权限不变，未访问 | 受阻 | 待用户授权重开，不记零 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)未到本窗；ChatGLM3 公开仓主线精确窗口 200 空数组 | 受阻 | 需同期官方研究或发布原件；仓不替该日目录 |
| SRC-BYTEDANCE-SEED | [官方 get_article_list_v2](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 同批 11 个可读响应重筛发布时间和 arXiv ID：US 论文 47/52，CN 论文 0 实体，US/CN 博客各 2，均未命中本窗日期或 636 榜内 ID | 受阻 | 游标到尾仍有未返回实体，不能当机构零发布 |
| SRC-BAIDU-ERNIE | [ERNIE 中文入口](https://ernie.baidu.com/blog/zh/)落到当前产品，[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)公开主线精确窗为 200 空数组 | 受阻 | 需同期技术发布档或具名原件，产品首页不替历史 |
| SRC-XIAOMI-MIMO | [小米官方投资者材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将该注册项目的首次开源定位 2025-04 | 不适用 | 只限 MiMo 项目，不判断小米其他模型 |
| SRC-MINIMAX | [中文新闻 P9](https://www.minimaxi.com/api/news?page=9&locale=zh)同批缓存 5 条，`hasMore=false`，最早 2024-10-23 | 受阻 | 需更早可读归档或同期具名技术原件，现目录不覆盖 |
| SRC-ARXIV | [02-14 原 CS 榜](https://web.archive.org/web/20240214020140id_/https://arxiv.org/list/cs/new)同批缓存 636 个唯一 ID，三栏 340/46/250；[首批](../_sources/daily-20240215/CALIBRATION.md)及[覆盖与修订](../_sources/daily-20240215/BOUNDARIES.md) | 已检查 | 限可复算原榜、主题筛选和具名版本，不是逐篇审阅整榜或其它分类 |
| SRC-OPENREVIEW | [Tandem 的 ICML 论坛](https://openreview.net/forum?id=TN3fi7dwPo)复开遇浏览器验证；[PMLR 正式卷](https://proceedings.mlr.press/v235/s24a.html)可读，按作者、标题和方法对齐同一 arXiv 家族 | 受阻 | 不依赖未复开的评审记录；会场正式版不证明评审稿的首次公开时点，也不改 v1 公告归属 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Active Preference Learning v1](https://arxiv.org/html/2402.08114v1) | 2024-02-14 | 不均匀分配偏好标注，比较生成熵与隐式偏好置信度的样本效率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一模型 oracle 的受限验收，未证明人工标签效率 |
| [Self-Verification Limitations v1](https://arxiv.org/html/2402.08115v1) | 2024-02-14 | 对照将外部接受、再采样和自然语言批评分开；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别) 已要求配对区分重采样机会、验证权和 critique 内容 |
| [THE COLOSSEUM v1](https://arxiv.org/html/2402.08191v1) | 2024-02-14 | 将单轴、复合扰动和受限实物镜像并列，检验模板训练评估的泛化盲点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评价扰动与真实闭环风险不互代 |
| [Large World Model v1](https://arxiv.org/html/2402.08268v1) | 2024-02-14 | 训练课程、视频/文字混合和 masked packing/权重改变百万级训练可比口径；2 + 2 + 3 = 7 | 深入完成 | 仅报告：既有 RingAttention 载体在 Ch22、packing/权重区别在 Ch29；视频训练的联合改动和特定 TPU 实测不建立新的普适并行或因果机制 |
| [PreFLMR v1](https://arxiv.org/html/2402.08327v1) | 2024-02-14 | 分阶段扩大图文 late interaction 检索并独立观察不同查询人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部跨任务检索结果不授 QA 或服务吞吐 |
| [MoLA v1](https://arxiv.org/html/2402.08562v1) | 2024-02-14 | 固定预算改变各层的 LoRA 专家数，分开训练规模与有效容量布置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部高层偏置不是 LoRA 专家配置规则 |
| [Tandem Transformers v1](https://arxiv.org/html/2402.08644v1) | 2024-02-14 | 大模型按块投递过去表征，小模型在未来块内逐 token，自用与 target 验证可拆；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48「Drafter 的演进」](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)写后复核通过 |
| [OpenAI 防御披露](https://openai.com/index/disrupting-malicious-uses-of-ai-by-state-affiliated-threat-actors/) | 2024-02-14 | 在公司协作下将平台调查、账户处置和业界情报共享分开；2 + 2 + 1 = 5 | 标准完成 | 仅报告：观察到的调查样本不证明普遍能力上限或全部发现率 |
| [UFO v1](https://arxiv.org/html/2402.07939v1) | 2024-02-14 | 跨应用路由和应用内元素执行分工，敏感操作另需人确认；2 + 2 + 2 = 6 | 标准完成 | 仅报告：自建桌面 benchmark 不验证真实权限/身份或通用 OS 级可靠性 |
| [ScreenAgent v1](https://arxiv.org/html/2402.07945v1) | 2024-02-14 | 从元数据独立的屏幕交互轨迹学习规划与反馈，再分别量函数调用和近似操作匹配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：测试轨迹匹配不等完整任务执行通过 |
| [rDPO v1](https://arxiv.org/html/2402.08005v1) | 2024-02-14 | 教师构造候选与外部 reward 评估分工后进入偏好损失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成和外部打分均非独立安全真值 |
| [LoTa-Bench v1](https://arxiv.org/html/2402.08178v1) | 2024-02-14 | 在两个家居模拟协议固定可执行动作，单测反馈重规划、例子选择和模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟语言任务不确定真机可达性或安全性 |
| [Dense Reward View v1](https://arxiv.org/html/2402.08265v1) | 2024-02-14 | 对去噪轨迹的偏好损失按步折扣，从末端比较移向早步信用分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 SD1.5 LoRA 与偏好代理，不给所有采样器配相同折扣 |
| [Closed-loop State Feedback v1](https://arxiv.org/html/2402.08546v1) | 2024-02-14 | 执行可行性由状态和错误回报触发重规划，和语言分层能力分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟执行分与局部真机展示不互代 |
| [TDPO-R v1](https://arxiv.org/html/2402.08552v1) | 2024-02-14 | 逐步奖励与 critic 重置拆测，用交叉奖励检测代理过度优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同属模型代理之间泛化并非人类偏好的真值 |
| [MARINE v1](https://arxiv.org/html/2402.08680v1) | 2024-02-14 | 外部目标提示经解码 guidance 改变生成，在减幻觉与保持召回间取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：外部 detector 错漏与额外推理代价另验 |
| [IM-3D v1](https://arxiv.org/html/2402.08682v1) | 2024-02-14 | 用共享时序的多视角生成与显式重建闭环，比较一致性、采样和拟合开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：扩散调用数不等完整生成时间或几何正确 |
| [Nearest Neighbour Score Estimators v1](https://arxiv.org/html/2402.08018v1) | 2024-02-14 | 用训练样本近邻与均匀项构成 score 估计的 proposal，比较方差、偏差和开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小图像库的教师估计不推广到大图或通用采样 |
| [Text-to-SQL Contamination v1](https://arxiv.org/html/2402.08100v1) | 2024-02-14 | 用未公开数据库、被遮挡列名复原和执行语义对照区分已知基准与陌生数据库；2 + 2 + 2 = 6 | 标准完成 | 仅报告：行为差异不证明训练集成分 |
| [VMCTS v1](https://arxiv.org/html/2402.08147v1) | 2024-02-14 | 把部分程序的验证反馈搬入搜索而非只在整程序完成后验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：正式规格和五个小题的分支判断，不外推为开放任务验证 |
| [BBox-Adapter v1](https://arxiv.org/html/2402.08219v1) | 2024-02-14 | 外置能量模型对返回文本重排，改变只拿到输出时可适配的位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：取决于候选覆盖和额外调用，未修改底模 |
| [Instance-Obfuscated Inference v1](https://arxiv.org/html/2402.08227v1) | 2024-02-14 | 将输出决策暴露与输入暴露分开量，明确客户端恢复和额外推理代价；2 + 2 + 1 = 5 | 标准完成 | 仅报告：分类设定，非端到端保密保证或通用生成隐私 |
| [Evidence-Based QA Specialists v1](https://arxiv.org/html/2402.08277v1) | 2024-02-14 | 分离来源选择与回答可归因性，并对合成训练数据做等数量和等质量对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：找不到来源真值的测试人口不能继续报来源选择分 |
| [CAP2QA v1](https://arxiv.org/html/2402.08348v1) | 2024-02-14 | 约束合成视觉指令的图像事实范围，另计减幻觉是否牺牲识别召回；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 caption 质量和 COCO 工作点 |
| [Zero-Shot vs Systematic VLM Evaluation v1](https://arxiv.org/html/2402.08473v1) | 2024-02-14 | 在同一编码器并列通常分类与定向压力测试，隔离平均精度掩盖的脆弱性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压力测试人口非自然分布，防御探针不等通用防护 |
| [Bayesian Multi-Task Prompt Tuning v1](https://arxiv.org/html/2402.08594v1) | 2024-02-14 | 先联合近似源任务 prompt 后验，再初始化目标任务，区别逐任务训练后合并；2 + 1 + 2 = 5 | 标准完成 | 仅报告：prompt 参数节约不等源训练总费低 |
| [postEdit v1](https://arxiv.org/html/2402.08631v1) | 2024-02-14 | 将局部知识更正放到生成后，分开编辑正确、域外保留和原文风格；2 + 2 + 2 = 6 | 标准完成 | 仅报告：输出层规则不是权重更新或信息流安全证明 |
| [On Limitations of the Transformer Architecture v1](https://arxiv.org/html/2402.08164v1) | 2024-02-14 | 用通信下界隔离单层复合限制，另列多层的条件复杂性结论；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把渐近或条件下界写成所有模型幻觉的因果解释 |
| [Multilingual LLM Evaluators v2](https://arxiv.org/html/2309.07462v2) | 2024-02-14 | R496 增补分语言/指标 weighted F1 和 κ，重要修订，不重复评分 | 深入完成 | 仅报告：class imbalance 与人工分歧仍限制 judge 替代 |
| [Instruction Tuning with Human Curriculum v2](https://arxiv.org/html/2310.09518v2) | 2024-02-14 | R509 增补分项对照并细化排序假设的跨任务适用，重要修订，不重复评分 | 深入完成 | 仅报告：教材难度标签不是模型难度真值 |
| [Blinded by Generated Contexts v2](https://arxiv.org/html/2401.11911v2) | 2024-02-14 | R563 补冲突子集人口和相似性对照，说明自生成偏好不等对错或记忆一致，重要修订，不重复评分 | 深入完成 | 仅报告：构造冲突人口不能外推正常 RAG 的失败率 |
| [A Chain-of-Thought Is as Strong as Its Weakest Link: A Benchmark for Verifiers of Reasoning Chains v3](https://arxiv.org/html/2402.00559v3) | 2024-02-14 | R583 更正 Reveal-Eval 的步骤证据对和逻辑步分母及正确性计数，重要修订，不重复评分 | 深入完成 | 仅报告：准确标记评测人口版本，不把未变的得分表当成新实验 |
| [CroissantLLM: A Truly Bilingual French-English Language Model v3](https://arxiv.org/html/2402.00786v3) | 2024-02-14 | R585 把 FrenchBench 5-shot 主表及方法中的法语 ARC 任务由 Easy 更正为 Challenge，重要修订，不重复评分 | 深入完成 | 仅报告：纠正配对基准身份，不据未变的分数主张新跑分或新模型 |
| [REM / Parallel Observation Prediction v2](https://arxiv.org/html/2402.05643v2) | 2024-02-14 | R604 更正 Atari 100K 表 1 基线列与 TWM 汇总，重要修订，不重复评分 | 深入完成 | 仅报告：修订后均值打平且 IQM 不同，不推广到真实闭环 |

## 4. 证据与知识整合

### [Active Preference Learning v1](https://arxiv.org/html/2402.08114v1)

§3 的生成条件熵、隐式偏好置信度及混合 acquisition 都只决定向 oracle 查询哪些 pair，不改变 DPO 的相对偏好目标。§5 表 1–2 在 IMDB, TLDR 取九个 seed，128 条起始轮不作为方法拉开后的对照。GPT-4 在实验中既给偏好标签也参与评价；IMDB 胜率相对起始模型生成、TLDR 相对人工参考，不能横拼或称人审胜率。采样、候选打分、多轮重训、oracle 成本及漂移均须算入，不把该两任务结论推广到任意偏好标签。

### [Self-Verification Limitations v1](https://arxiv.org/html/2402.08115v1)

§4–5 表 1–2 将 GPT-4 自评、外部正确性判定、二值/详细错误反馈与不改提示的再采样分开，Game of 24、图着色、Mystery Blocksworld 每域 100 个实例。§5.2 中可靠核验配上不变提示再采样仍接近较复杂 critique，不能把增长归到解释语句；表 2 假阳、假阴对应错解放行和真解误拒。局部失败不能推出所有 verifier 无用，结论要求可判断的结构化任务和独立可信接受条件；自然语言不确定时保已验核验器、人审或显式未决。

### [THE COLOSSEUM v1](https://arxiv.org/html/2402.08191v1)

§III–V 图 2/5/7：20 个 RLBench 任务、12 个环境扰动轴，四个 BC 策略在相同形式的示范和固定评测回合见单变量及组合扰动。结果相对各自无扰动基线，基线成功率为零时百分比不定义。实物只在四任务、Franka Panda、PerAct 及限配变量配对，§V-C 的相关不能认证调度、成功率或物理安全；用作重验泛化范围，不以模拟排行榜给生产准入。

### [Large World Model v1](https://arxiv.org/html/2402.08268v1)

§3–4 表 1–7：先扩 Llama2-7B 文字上下文，再混长视频/图文及文本训练。用于平衡多模态样本的 sequence mask / loss weights 在 §4.2 和表 10 一起切换，不能分别归因。表 3 的多针找回、表 8–9 的图像/视频问答和生成示例不互代；没有证明可控动作下的因果或任意长视频质量。§5 在 TPUv4-1024 训练，作者列百万推理最低 v4-128 和 `32 TP × 4 SP` 的实现路径，不据此声称任意 GPU 支持或服务吞吐。原 [RingAttention v1](https://arxiv.org/abs/2310.01889v1)早于本窗；[LWM 作者项目页](https://largeworldmodel.github.io/lwm/)和[官方仓](https://github.com/LargeWorldModel/LWM)对齐家族，当前仓内容不回填 02-14 论文已发表的细节。作者同期社交链接不可直接核正文与页面日期；不为权重另立本日事件。

### [PreFLMR v1](https://arxiv.org/html/2402.08327v1)

§3–4 和 §5.2–5.5（表 2–4、7）：分别比较视觉/文本 encoder、指令条件映射和中间预训练，保留 M2KR 的图→文、问→文、图+问→文不同人口；zero-shot 与下游已微调也不合并。对照在 4×A100 的作者训练配置，对回答只在固定的 RA-VQAv2/BLIP2-T5XL 路线另外复验，检索 recall 不直接等答案正确率或端到端时间，索引体积和逐 token late interaction 须另计。

### [MoLA v1](https://arxiv.org/html/2402.08562v1)

§3.2–4.5 表 1–2：Llama2-7B 固定 rank 8、top-2，在四个层组用相同总配置数 20 比较不同形态，再将均匀方案与 32 配置分开。高层偏重在作者的受测配置常有收益，MRPC/RTE 与均匀对照、ScienceQA 中 `2468` 的较高结果说明方向不跨任务/训练协议统一。§5 路由使用或 Frobenius 诊断不是层因果重要性；可训练参数较少不等推理吞吐，搜索、dispatch 和额外适配器计费与短任务回归分别核。

### [Tandem Transformers v1](https://arxiv.org/html/2402.08644v1)

§3 式 (2)、训练/推理与附录 B：块内副模型逐 token 消费自己的块内表示与已成立的历史；跨块由主模型成块重算上一块，再投影供后续读取。裸 Tandem 仍按混合模型输出；§3.1 的 SPEED 才让主模型验证并纠正后提交，未接受草稿状态不能成为下一轮已提交历史。§4.3 表 3 裸 PaLM2-Bison/Gecko Tandem 的约 1.16× 对 Otter，非同目标输出协议。表 2 固定块的约 1.14× 例如 Reddit 的 1 response / `γ=7`（1.139×，对 Gecko-Distil+SPEED）；同 query 的 4 responses 不等部署 4 并发。表 4 自适应仅单响应，分别比 Bison 和固定块 Tandem-Distil+SPEED。原结果限 TPUv5e 与受测长度、block 和配置，不拼倍率、不填部署并发，greedy 式验证规则和质量对照也不证明任意随机方案无偏。已在 Ch48 补入块级交接与验证边界，不重复已有 EAGLE feature 适配或 EasySpec 同 token 层间并行；同时保留副模型与投影训练、主模型块计算/搬运、块内递推开销和独立 drafter/target-only 回退。当前 [官方 abs 家族页](https://arxiv.org/abs/2402.08644) 的精确版本史标 v1 为 02-13 18:24:08 UTC 提交，所查页面无撤回标记；N317 是 02-14 公告事件，同题 ICML 后版不是第二条本窗结果。

### [OpenAI 防御披露](https://openai.com/index/disrupting-malicious-uses-of-ai-by-state-affiliated-threat-actors/)

2024-02-14 RSS 与官方原文对上。只采用厂商对五组已发现活动的调查与账户处置、与合作方的威胁信息共享，以及“观测的使用不代表总体能力”的证据边界。未见统一样本人群、召回率或基线，不能推广检测完整性、攻击成功率或模型安全保证；不纳入对手细节和执行路径。

### [UFO v1](https://arxiv.org/html/2402.07939v1)

§3 AppAgent 和 ActAgent 负责应用选择与应用内控制；表 2 的敏感操作确认是作者选定的局部用户边界，不是操作系统完整权限治理。§4 表 3–4 的 50 项/9 应用对比文本基线由人代执行，和带图与元素信息、闭环观察的系统并未匹配输入条件；不能把差额全归 dual-agent 或外推真正跨应用生产安全。

### [ScreenAgent v1](https://arxiv.org/html/2402.07945v1)

§3–5 的训练轨迹将当前截图、计划、操作结果观测与修正分开；用人修正模型产生的演示，不把教师输出当完全真实任务标签。表 2 测可解析的调用，表 3 的 CC-Score 只在成功匹配操作上细量相对位置/动作误差；这与完整任务结束状态、未匹配失败、人类介入及授权不同。仅记常规桌面工作研究，不用于自动化入侵。

### [rDPO v1](https://arxiv.org/html/2402.08005v1)

§3.1–3.2 将教师合成的偏好对另交 reward model 为两条回答打分，分数转成归一化或二值偏好概率作为 student 的 DPO 式训练目标，而不是简单丢弃低分样本。§4 表 1–2 与迎合对照只说明受测标签和 judge 配置变化；生成器和评判器可能共享偏差，外部得分不认证人真实意图和新分布安全，造数及打分都计费。不采用对抗测试的可操作内容。

### [LoTa-Bench v1](https://arxiv.org/html/2402.08178v1)

§4–6 图 1 的 ALFRED/AI2-THOR 与 WAH-NL/VirtualHome 有不同技能表示和成功判据，不合并成功率。§6.2 表 2 的有无反馈重规划只测 ALFRED，与附录表 4 的两套数据基线不同；反馈路径还包括新观察与再次调用。不从单次规划推出可用执行，也不由模拟成功代真实机械臂可达性。

### [Dense Reward View v1](https://arxiv.org/html/2402.08265v1)

§2/附录 B 将折扣引入逐步相对似然对照，在特定奖励/折扣假设下强调逆扩散较早阶段，不等直接测得每步人类奖励。§4 表 2–3 分开 SD1.5 LoRA 的 HPSv2/Aesthetic 与有限人类偏好，折扣/KL 改变是多目标取舍，不能由偏好得分直接证明时序因果或其它扩散架构通用。

### [Closed-loop State Feedback v1](https://arxiv.org/html/2402.08546v1)

§III–V 表 I–IV：高层步骤与低层可执行动作之间，以环境当前状态、错误和不支持的动作返回反馈；受测改善不能仅归两模型分工。VirtualHome 的成功、纠偏成功与可执行性是不同分母，Franka 仿真表 IV 和少量实物图 5 不同，不作为安全、长期稳定或人类水平判定。

### [TDPO-R v1](https://arxiv.org/html/2402.08552v1)

§4–5、附录 A–C：时序 critic 给去噪中间状态赋估值，SD1.4 在目标 reward 与未优化 reward 间比较。§5.3 图 6 分开重置 critic 活跃、休眠和全部单元，后二者在该对照反而加剧过优化；附录图 8 改为重置 policy 的活跃单元会破坏学习。训练代理上升不等人类偏好上升，交叉代理也只是反侧；重置/估值与额外训练计算要分开，不推通用防过优化。

### [MARINE v1](https://arxiv.org/html/2402.08680v1)

§4 用物体 grounding 条件和原视觉语言预测构成 guidance，不多训 LVLM，却仍需额外检测和解码；检测漏检会把真实小物体一起压低。§5 表 1–3 分别看 CHAIR/召回、POPE 及 GPT-4V 详尽度；MSCOCO 受测六模型不认证任意图像、外部检测无偏或实际时延。

### [IM-3D v1](https://arxiv.org/html/2402.08682v1)

§3.1–3.4 用视频式多视角联合生成、Gaussian splatting 拟合和重渲染再调整；表 1 看输出对文本/图像条件的忠实度，表 2 消融拟合损失与表示，表 3 消融帧数，附录 A 表 4 的 diffusion 调用数另计，不能代完整 3D 时间。相机轨迹、遮挡和不常见视角仍影响可重建性，视觉一致与下游物理几何不能同算。

### [Nearest Neighbour Score Estimators v1](https://arxiv.org/html/2402.08018v1)

§3–4 图 1/3：用近邻与均匀采样的混合 proposal 估计训练分布的条件均值，和单样本高方差、截断近似中噪声段偏差分开。CIFAR-10 的 §5 表 1/图 4 比单步生成与检索规模，§6 图 5 是混合采样系统而非任意条件下完全不用网络；附录表 3 另记训练时间。扩大数据库或换噪声尺度时，先复核检索与 batch 开销，再决定是否保留神经 score。

### [Text-to-SQL Contamination v1](https://arxiv.org/html/2402.08100v1)

§3 以 Termite 自造的库和 Spider 按难度匹配并做小样本人工对照；§4–5 表 2 是列名预测，表 3 是执行测试套件准确度并另列删除部分结构的情形，不能把两种差距合成污染率。新旧数据库仍非同一批查询；列命名可由语义猜，私有底模样本不透明。可用封存新库作第二道验收，不能由行为差直接指认已见训练数据。

### [VMCTS v1](https://arxiv.org/html/2402.08147v1)

§3.1–3.2 图 1 与 §5.1–5.3 图 2：在部分程序上观察验证反馈以调整搜索，最终仍需完整规格成立。五个 Dafny、Lean、Coq 小题中作者报告四个整程序重采样一小时未解而该方法在六分钟内有解；图 2 另列该窗口成功率和最佳时间，不是每次都能解或硬件同吞吐。只有规格与部分验证可辨时才有这个回路，无规格不能用自评替代。

### [BBox-Adapter v1](https://arxiv.org/html/2402.08219v1)

§3.1–3.4 图 2 将输出文本的外置评分与 base 参数/概率分开；§4 表 2 是 GPT-3.5 下游准确、表 3 是迁移到另两种 base、表 4 是两项任务的估算成本。增益不能离开候选文本覆盖，也不能把作者成本换算直接当生产延迟；扩候选数或失配时维持原 base 的可回退路径。

### [Instance-Obfuscated Inference v1](https://arxiv.org/html/2402.08227v1)

§3–4 表 1 分别量面向客户端的可恢复分类准确与远端可直接见输出的决策泄漏代理；§4.2 的主实验没有启用输入隐私组件，§4.3 表 4 才测试与 PP-BERT 的组合。有限任务的随机猜测基线不能证明匿名性或强隐私，附录 A 与 Limitations 也将多次推理成本和分类协议范围单列。

### [Evidence-Based QA Specialists v1](https://arxiv.org/html/2402.08277v1)

§2–5 表 1 区分来源质量与句子是否有证据支撑；ChatReport/ClimateQA 无来源真值，不能声称四组都提升来源选择。图 4–5 固定样本数量看过滤质量、图 6–7 固定过滤等级变数量，表 2 看不同比较的统计差、附录 I 表 4 只给抽样代理相关。证据生成管道可先做质量消融，不能把可归因分数当事实真值或所有分布的性能承诺。

### [CAP2QA v1](https://arxiv.org/html/2402.08348v1)

§3 图像对齐描述限制纯文本教师能生成的指令事实；§4 表 2 在 COCO 用同一 InstructBLIP 口径分别计回答级对象幻觉、识别召回及剔除幻觉后召回，表 3 另看 VQA 与描述。这个配对能检验弱化回答是否只是少说对象，不能证明 caption 里漏掉的事实会被补足。

### [Zero-Shot vs Systematic VLM Evaluation v1](https://arxiv.org/html/2402.08473v1)

§5 图 5 的 Imagenette 零样本准确和图 6–10 的定向压力人口不同；本报只取正常分类性能不能替代表示鲁棒性评估，以及表 1 的检测探针需限定已测扰动。定向测试既不估自然流量失败率，也不支持部署防护保证。

### [Bayesian Multi-Task Prompt Tuning v1](https://arxiv.org/html/2402.08594v1)

§4.1/4.3 图 1/2 把每个粒子当源任务联合训练的 soft prompt，再用以初始化目标；§6 表 1/2 是 T5-base 常规与 4/16/32 样本测试，表 3 单独消融粒子数、任务采样、先验及更大模型。三次运行的表均值不表明源任务永无负迁移，效率还需算源端粒子与任务批的计算。

### [postEdit v1](https://arxiv.org/html/2402.08631v1)

§2–4 图 2/3、表 1/2：外置编辑器在生成后识别范围内外，只对范围内更正，并分别度量编辑和保留（含风格）；§5 表 4 的局部消融不表明未覆盖提示总能保留事实。两套知识编辑基准不证明黑盒权重发生变化；将编辑数据留在下游模块也不等整条数据流获隐私保证。

### [On Limitations of the Transformer Architecture v1](https://arxiv.org/html/2402.08164v1)

§2–3 的函数复合下界针对有限精度、受给定参数限制的单层、足够大定义域与非零错误概率；逐步外化中间结果改变计算预算，不否定下界。§4–5 对多层的对数空间论证及推论另有渐近/未证复杂性分离假设，不是开放任务中遇到错误的无条件根因。附录三组小例仅示范现象。主分类 `stat.ML` 和 CS Cross 位同一正式家族，定界见 [BOUNDARIES](../_sources/daily-20240215/BOUNDARIES.md)。

### [Multilingual LLM Evaluators v2](https://arxiv.org/html/2309.07462v2)

与 [v1](https://arxiv.org/html/2309.07462v1) 已有八种非英语语言、三任务、PA 和提示/温度敏感性区分。v2 §3.4 表 2 加了句级评分按语言/任务/维度的 weighted F1，附录 A.3 表 3 列 Fleiss κ；例如日语相对英语失配更明显，且 human-to-human 和 judge-to-aggregate 是不同组合。类别偏正、人工分歧和 prompt 口径未解除，不把高 weighted F1 当少数类或跨语种等效。

### [Instruction Tuning with Human Curriculum v2](https://arxiv.org/html/2310.09518v2)

对比 [v1](https://arxiv.org/html/2310.09518v1)：interleave/blocked/spiral 机制、图示稳定性和数据过滤均早已有；v2 §2.1.1–2.1.3 明确生成/过滤的分工，表 2 列六基准模型结果（§3.2 解读），§3.3 图 5 的三类别均值由附录表 3 拆开。只采用新增分项及基线对照，固定概念/难度和模拟教学元数据难以代表真实模型误差；不据 task 平均证明全局课程或领域无退步。

### [Blinded by Generated Contexts v2](https://arxiv.org/html/2401.11911v2)

对照 [v1](https://arxiv.org/html/2401.11911v1) 已有冲突构造、生成/检索偏好和语义完整度假设。v2 §5.1 表 3、附录 A.10 的表 10–11 给出 counter-memory 支持口径与匹配子集，让 GPT-3.5 在 NQ/TQA 的方向差异和上下文相似度混淆可定位；不能用“与内部记忆不同”排除结构/文本偏好，也不能把条件筛出的冲突人口外推到全量问答。生成候选与检索事实的 provenance 必须分别核实。

### [A Chain-of-Thought Is as Strong as Its Weakest Link: A Benchmark for Verifiers of Reasoning Chains v3](https://arxiv.org/html/2402.00559v3)

R583 对读 [v2 表 1](https://arxiv.org/html/2402.00559v2#S4.T1) 和 [v3 表 1](https://arxiv.org/html/2402.00559v3#S4.T1)：只改 Reveal-Eval，step–evidence pairs 3502→3608（其中 fully attributable pairs 仍 864），logic steps 1250→1390、logically correct 1063→1070、fully correct CoT 200→204（总 CoT 仍 1002，问题 704、总步骤 3360、归因步骤 1979 均未变）；低一致性的 Reveal-Open 整列不变。§5 说明 §6 只评 Reveal-Eval，所以变化影响主评测人口的解释和复核。§6 表 3–4 和附录 B 表 6–8 的公布结果、表 3 的类别比例均未改；表 1 直接相除的逻辑正确占比约 85.0%→77.0%，也不是两版 §5 同报的 87.5%。[发布方说明](https://huggingface.co/datasets/google/reveal)的 logic 示例另按唯一 answer/step、逻辑类型、relevance 及非空标签筛选；未能把两版表 1、§5 和 §6 对到同一组行，也未验证样本增补/重标或重新跑分。采用的是计数与分母的修订，不是新的 verifier 效果；若要追到行级，需两版对应的授权数据快照或作者的过滤及跑分清单。

### [CroissantLLM: A Truly Bilingual French-English Language Model v3](https://arxiv.org/html/2402.00786v3)

R585 对读 [v2 §4.2.2/表 4](https://arxiv.org/html/2402.00786v2#S4.SS2.SSS2) 与 [v3 §4.2.2/表 4](https://arxiv.org/html/2402.00786v3#S4.SS2.SSS2)：5-shot FrenchBench MC 的列名由 `Arc-e(fr)` 改为 `Arc-c(fr)`，同节也从标作 Easy 的译集改写为 GPT-3.5 所译的 ARC-Challenge；[作者发布的数据](https://huggingface.co/datasets/manu/french_bench_arc_challenge)对齐 Challenge，例项 ID 有 `ARC-Challenge/` 前缀。表 4 全部模型数值和均值未改，CroissantLLM 该列仍 0.26，英文表 3 也未变。更正的是法语任务身份：与 Easy 对跑不能当同任务复现，因此作为本窗重要修订单记；没有证据表明换集重跑、分数改变或本窗发布新 FrenchBench。只保这一可比性约束，不写 Books。

### [REM / Parallel Observation Prediction v2](https://arxiv.org/html/2402.05643v2)

与 [v1](https://arxiv.org/html/2402.05643v1) 对比，旧的单步并行观察 token、状态递推和消融逻辑没有在本窗初发。§3 表 1 按 DreamerV3/TWM/STORM 各自列核：v2 重排序后 TWM 的 human-normalized mean 从 1.266 到 1.222，IQM 从 0.636 到 0.561；REM 自身 mean 1.222 / IQM 0.673 未变，分别是新增并列与受测 IQM 不同。26 Atari 游戏、5 seeds 和作者 bootstrap 不是现实机器人成功率，时间消融亦不能代真实训练/控制总费。

## 5. 缺口与下一步

- **本窗终态保留项。** 下列外部缺口不用于正面证据、Books 或无遗漏断言，只在对应同期原件可得时定点重开。涉及筛选与版本的完整记录见 [BOUNDARIES](../_sources/daily-20240215/BOUNDARIES.md)。
- **Premise Order 归属保留：** [DeepMind 目录](https://deepmind.google/research/publications/75421/)仅给日期级 02-14 和同一 arXiv 链接。[v1 提交](https://arxiv.org/abs/2402.08939v1)晚于周二 14:00 EST 截止；结合[官方公告和发号规则](https://info.arxiv.org/help/availability.html)与[官方 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2402.08939)，arXiv 公开时间落在北京时间 02-15 09:00–10:27:07，不属此窗。机构目录不证明另有同窗全文，只在取得独立的同期可读公开原件及日期时重开，不改其它日。
- **机构缺口：** §2 未覆盖的机构仅凭可正常访问的同期官方目录/原件、或 Seed 未返回实体定点重开；OpenReview 仅待官方论坛恢复正常可读并有同期日期原字段时重开其归属，不影响已读 PMLR 正式卷的身份核对。不绕限制，不将不可见记零。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

复算同期原榜 636 个唯一 ID，三栏 340/46/250 并核实际尾项；核 34 个最终家族的准入、确版关键证据、反侧和 Books 处置，包括 C359 公告下界与 DOI 登记上界、OpenAI 防御披露及 6 项确版修订。抽检 N2/N19/N39、C341 与风险范围排除，定点比较具名修订；R583 主表计数变化、R585 法文 ARC 任务身份更正独立复算并对照发布方说明，未把数值更正、标签更正或数据集页面当重跑证明。对照 Tandem v1 式 (2)、§3.1 与表 2–4，重读 Ch48 的实际单段差分及 EAGLE-3、EasySpec 两侧，保留裸 Tandem 与主模型验证的区分及 greedy 的适用范围。V3 结构与一致性校验通过；历史来源不扩大为零命中。
