# 2023-05-06：05-05 来源窗首批准入

作者停点，非独立回执。UTC 半开 `[2023-05-04T16:00:00Z,2023-05-05T16:00:00Z)`。主协调可先核下面的原件和建议，其余按可恢复材料继续。

## 同期公告与机构切片

- 实读 [00:47:57Z](https://web.archive.org/web/20230505004757id_/https://arxiv.org/list/cs/new)、[01:21:31Z](https://web.archive.org/web/20230505012131id_/https://arxiv.org/list/cs/new)、[02:15:04Z](https://web.archive.org/web/20230505021504id_/https://arxiv.org/list/cs/new)、[15:48:32Z](https://web.archive.org/web/20230505154832id_/https://arxiv.org/list/cs/new) 四物理实体：May 5、294 New/53 Cross/176 Replace，共 523。有序 `arXiv:ID</a>` 行 SHA256 都为 `3bf35df276fcf56212bd224f9216a280aa84ffb2d5895a56a53abb13ad6b50bb`。当日 [00:04Z](https://web.archive.org/web/20230505000400id_/https://arxiv.org/list/cs/new)仍返回 May 4，共 496；不拿 capture 日期代公告。首批词面 New 57/Cross 3/Replace 17，限 12 注册分类下语言模型/训练与评测、检索/Agent、GPU、扩散与空间表示。宽 DataCite 731 条（62 线索、五页）仅用来交叉日期和补强查漏，不等官网公告范围。
- [Anthropic 05-05 08:15:10Z 同期 Research](https://web.archive.org/web/20230505081510id_/https://www.anthropic.com/research)可读，最近研究仍是站标 05-04 Composition & Superposition，之后才有旧的 03-16/02-15。此实体只覆盖当时公开研究页可见人口，不是网站全日更新流水。
- [Google 当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-04T16%3A00%3A00Z&published-max=2023-05-05T16%3A00%3A00Z&max-results=50)唯一 [MaMMUT 作者博客](https://research.google/blog/mammut-a-simple-vision-encoder-text-decoder-architecture-for-multimodal-tasks/) 原时间 `2023-05-04T14:59:00.005-07:00`，即 05-05 05:59:00.005 BJT。已读其联合目标、不同参数共享和任务说明，与 [MaMMUT v1](https://arxiv.org/abs/2303.16839v1)同核心。[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2303.16839)为 `arxiv.content/findable`，v1 submission 03-29T16:42:30Z；日程下界 03-30T00:00:00Z、登记上界 03-30T01:05:48.000Z 同落 BJT 03-30，不拿 05-05 博客作论文首发。Google [同期 Pubs](https://web.archive.org/web/20230504213235id_/https://research.google/pubs/)已读实体、仍为 card 模板，旧 DeepMind Pubs 的精确 CDX 为空。
- [智谱 ChatGLM 旧仓](https://github.com/zai-org/ChatGLM-6B) 368 条可达历史按 committer 实测 5 条。旧 ERNIE `legacy/*` 512 条实测 0。两者限 `[1683216000,1683302400)`，不能替官方发布目录。
- [OpenAI RSS](https://openai.com/news/rss.xml) 1492 按 BJT 日期 0；旧 Research 精确 CDX 空，仍从榜识别 [OpenAI 原始 Shap-E 论文](https://arxiv.org/abs/2305.02463v1)，待查[正式仓](https://github.com/openai/shap-e)相关较早对外 artifact。RSS 不覆盖作者论文全集。

## 两个项目事件

- [MPT-7B 官方发布](https://www.databricks.com/blog/mpt-7b)的迁移原文 JSON-LD `datePublished=2023-05-05T11:57:41+0000`，为 05-05 19:57:41 BJT，归本窗。作者 Table 2/3 报基座 6.7B、1T tokens、440 A100-40GB、约 9.5 天训练；费用依图表保留价而非通用复现。StoryWriter 是同基座另训：65k-token 片段、2500 步、一节点 8×A100-80GB、microbatch 1、activation checkpointing/FSDP。Fig.2 约 68k 输入作续写及作者最高 84k 测试，是给定工作模式的可运行展示，未给同评估器跨长段检索、篇章准确率或服务 SLO。拟 `MODEL-LONG-CONTEXT`、3+2+2=7，把 ALiBi 的长度外推许可、训练适配、任务有效性和运行预算分开，不重收 ALiBi 或 FlashAttention 机制，不作许可证/商业适用的保证。
- [ChatGLM #851 精确合并](https://github.com/zai-org/ChatGLM-6B/commit/467ce73f4cbce8c454f9f403170346fd7ad8f37d)，GitHub committer 05-05 23:23:25 BJT。实际 diff 只改 `web_demo2.py`，截取的是 turn 对所组成的 history；同局部变量同时供 UI 渲染和后续 `stream_chat`，返回值再存入 session。限制条件按列表长度而非 tokenizer，因此不能保证 token cap、显存或已部署修复。拟以正式合并下的接口正确性事件独核，`AGENT-CONTEXT`、2+1+2=5，深入触发，不复现错误场景；仅报告备选。其余范围内合并 #831 仅社区链接，Mac README/FAQ 同属说明重排，CLI Unicode revert 相关提交只见一行普通输入兼容，不当新模型或运行时机制。

## 原榜完整题摘后拟入选

| 精确 v1 | 受约束的设计增量 | 拟 owner 和分 |
| --- | --- | --- |
| [Entity Tracking 02363](https://arxiv.org/abs/2305.02363v1) | 明确状态更新序列和语言切分；检查切分和模型能力，模型训练组成共变不能证明 code 是原因。 | WORLDVIEW-LLM-INTELLIGENCE；2+2+2=6 |
| [Approximating CKY 02386](https://arxiv.org/abs/2305.02386v1) | 固定解析任务，语法歧义上升给出近似输出不等执行 DP 的反例，另有 chart 结构归纳偏置。 | WORLDVIEW-TRANSFORMER；2+2+2=6 |
| [PET 02412](https://arxiv.org/abs/2305.02412v1) | 基座只产生阶段计划、过滤和达成信号，保留低层可训练 actor；限普通模拟任务对照。 | MULTIMODAL-EMBODIED-VLA；2+2+2=6 |
| [Selfmem 02437](https://arxiv.org/abs/2305.02437v1) | 候选 memory 从固定 corpus 扩展到生成并选择，检查轮次、复读开销和错误闭环，不作独立事实证据。 | AGENT-MEMORY；2+2+2=6 |
| [Idealized API Runtime 02440](https://arxiv.org/abs/2305.02440v1) | 将真实 API 延时、统一软硬件的估计运行时间、加速器占用分开，需查估计校验与规格保密时误差。 | PLATFORM-EVALUATION-SYSTEM；3+2+2=7 |
| [Shap-E 02463](https://arxiv.org/abs/2305.02463v1) | 用扩散生成隐函数参数，支持 mesh 和 radiance 两类读出；核编码器成本、Point-E 对照和合成资产不等物理真值。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [BitGNN 02522](https://arxiv.org/abs/2305.02522v1) | 二值训练节省不自动映射 GPU 加速，实际 bit-packed 后端重新布局；限三类图网络、同准确度与硬件，不冒充 LLM。 | INFER-GPU-MEMORY；2+2+2=6 |
| [FA-VAE 02541](https://arxiv.org/abs/2305.02541v1) | 同压缩档看高频丢失，分别比较 tokenizer 重建与生成语义；不同时改变两者再归因一个模块。 | MULTIMODAL-GENERATIVE-PARADIGMS；2+2+2=6 |
| [FormNetV2 02549](https://arxiv.org/abs/2305.02549v1) | 区域由文字图边决定，图上的统一对比目标替代各模态重建，复核模板交叠及外部图/词框成本。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |
| [FAME 02556](https://arxiv.org/abs/2305.02556v1) | 在蕴含树上做带预算的前看，比较直接理由与局部证据，不把树形输出叫真实推理机制。 | AGENT-PLANNING；2+2+2=6 |
| [DupMAE 02564](https://arxiv.org/abs/2305.02564v1) | CLS 重建和普通词的词袋目标两路训练同一 encoder，检查混合向量索引成本及 OOD。 | AGENT-RAG；2+2+2=6 |
| [LayerNorm Expressivity 02582](https://arxiv.org/abs/2305.02582v1) | 区分中心投影使平均读取可表达、归一范数让更多 key 可被选；核简化几何约束和两因素消融。 | MODEL-TRANSFORMER-LAYER；3+2+2=7 |
| [Conformal Nucleus 02633](https://arxiv.org/abs/2305.02633v1) | 将模型的累计 top-p 与现场预测集覆盖率分开，用样本校准；核交换性、分箱和不同质量指标。 | MODEL-SAMPLING；2+2+2=6 |
| [Language-Specific Layers 02665](https://arxiv.org/abs/2305.02665v1) | encoder 部分层按语言门控，比较相同激活宽度但不同总容量和切换成本。 | MODEL-MOE；2+2+2=6 |
| [BranchNorm 02790](https://arxiv.org/abs/2305.02790v1) | 训练按阶段变化的是非残差分支 scale，比较早期稳定性与后期收敛，不混作双残差或固定 scale。 | MODEL-TRANSFORMER-LAYER；3+2+2=7 |
| [Masked Structural Growth 02869](https://arxiv.org/abs/2305.02869v1) | 扩容时 mask 切换前后先保函数，然后逐步开放梯度，核初始化、深宽日程和同质量算力；效率命题按原始 BERT 条件。 | TRAIN-PRETRAINING；3+2+2=7 |
| [OctFormer 03045](https://arxiv.org/abs/2305.03045v1) | 将不规则 3D 窗口的点数固定而让形状变化，减少执行不规则性；测量窗口构造和点数条件。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |
| [PerSAM 03048](https://arxiv.org/abs/2305.03048v1) | 冻结基座、单参考 mask 到跨图目标并可调多尺度两权重；核重复实例、尺度和时间设置。 | MULTIMODAL-REPRESENTATION；2+2+2=6 |

读过的代表性反侧：[Caption Anything 02677](https://arxiv.org/abs/2305.02677v1)主要是 SAM／ChatGPT 的输入控制组合和个案，人评并没有在题摘中给 matched 控制或成体系失效界；[AutoML-GPT 02499](https://arxiv.org/abs/2305.02499v1)模型卡组合和预测训练日志不能签真实训练，需短查是否有同任务执行对照才入选；[低端硬件 02350](https://arxiv.org/abs/2305.02350v1)不能只以固定模型不调参排除，需分离编码成本、下游训练及低资源 accuracy 反侧；[SELF-ALIGN 03047](https://arxiv.org/abs/2305.03047v1)仅核普通后训练监督与控制组，不采用任何启用性细节，先查作者早稿；[Causal World Model 02749](https://arxiv.org/abs/2305.02749v1)先区分模型生成结构、可检验干预与后验叙述。[Panda LLM 03025](https://arxiv.org/abs/2305.03025v1)评估是否有等配置数据消融，[03051](https://arxiv.org/abs/2305.03051v1)检查触感硬件单例与可分离表示的问题，尚非入选。补充 Replace 优先 MiniDisc、DataComp、DiffFit、SeqDiffuSeq 和前期同家族的 KB-BINDER，不看版本号直接重收。
