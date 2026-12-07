# 2024-04-11 Daily 原始发现与筛选

目标窗：北京时间 2024-04-10 自然日。仅重用官方原始入口及历史回包，未复用相邻日期候选、评分或完成结论。未跑 Weekly、当日研究或 Catchup；暂停项未访问，不扩大到 AI for Science。

## arXiv 公告边界

[官方 CS 原榜回放](https://web.archive.org/web/20240410053401id_/https://arxiv.org/list/cs/new)：三个标题均为 `Wed, 10 Apr 24`，New / Cross-lists / Replacements 行分别为 343 / 43 / 254，完整到 Replacements 末端，捕获 HTML SHA-256 `f63929d11dc0ff719d17ab667d2229d7d01887894557b0c5d79f7428a1f39ea5`。以正式公告组为日期依据，并与[日程](https://info.arxiv.org/help/availability.html)和[历史规则版本](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)交叉，周二 EDT 20:00 的例行公告落在北京周三；不把捕获时刻、投稿日、Cross-list 或后续版本当作另一份首公开。

本窗沿 CL/LG 的语言模型、上下文、tokenizer、学习、后训练数据与目标，AI/IR/MA 的检索、计划、验证、代理执行和评价，CV/RO 的视觉语言、扩散、预测/动作与真实反馈，DC/AR/PL/OS/PF 的并行、设备、执行与代价划分检索。补看不含常见关键词却明显挑战学习、状态或优化约束的题目。先按 ID 跨组去重；对相关或含糊标题读完整题摘，对审阅项回到精确版本；Replacement 仅按同一主题检验有实质修订信号的项目。以上公告分组数是宽榜原始行数，不是逐项审阅数或项目命中数。

## 每日机构入口

使用 `April 10, 2024`、`2024-04-10`、`2024 年 4 月 10 日` 日期变体，配模型、训练、推理、多模态、Agent 主题定点补官方域；只有具名线索才开官方原件。搜索无命中本身不补足历史档。

| 来源 ID | 实际入口、材料判断与停止点 |
| --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 读 `item/pubDate` 转 +08:00，04-01～04-21 段中 04-05 Klarna 与 04-14 OpenAI Japan 相邻；[Research](https://openai.com/research/)和目标日官方域补检未得当天技术正文，社区讨论不算。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及 [Alignment 档](https://www.anthropic.com/news?subjects=alignment)的 4 月早段，与当日 Claude/model/Agent 官方域补检；未见具名合窗技术正文。 |
| SRC-GOOGLE-AI | [Research 2024 四月档](https://research.google/blog/2024/04/)读到月尾，[DeepMind p8](https://deepmind.google/blog/page/8/) / [p9](https://deepmind.google/blog/page/9/)查 4 月旧段及定点[发表页](https://deepmind.google/research/publications/31284/)。[SOAR 04-10 博客](https://research.google/blog/soar-new-algorithms-for-even-faster-vector-search-with-scann/)明确回指[NeurIPS 2023 原文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/0973524e02a712af33325d0688ae6f49-Abstract-Conference.html)，[ScaNN 包历史](https://pypi.org/project/scann/#history)在 03-28 与 05-07 间无当日版本，不把解释博文当新论文/包发布。Soccer 正式发表不是 [2304.13653v1](https://arxiv.org/abs/2304.13653v1)首次公开；不从体育任务指标推论 VLA。CodecLM 和 MoReVQA 以本日公告精确作者稿归并，不按官网目录的论文收录日期创造家族。Google Cloud Next 作为具名补源另列。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及 [Blog p8](https://ai.meta.com/blog/?page=8)的 SceneScript 与 OpenEQA 邻段；[MTIA 技术原文](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/)有 `April 10, 2024` 作者日期，同日[新闻正文](https://about.fb.com/news/2024/04/introducing-our-next-generation-infrastructure-for-ai/)交叉。文中已部署负载是排序/广告推荐；不把标题中的 Training 或计划中的 GenAI 当已执行 LLM 训练/推理。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)从[04-02 Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/)到后续四月批次；独立按日查官方域，未见合窗技术正文。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新说明](https://api-docs.deepseek.com/updates/)旧端及 [VL](https://github.com/deepseek-ai/DeepSeek-VL) / [V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)历史锚点；目标日官方域搜索未恢复日级档。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)公开旧端和[仓库组织](https://github.com/MoonshotAI)早期长上下文线索，定点查 04-10；未恢复日级技术档。 |
| SRC-TENCENT-HUNYUAN | 暂停，未访问或作镜像替代。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 [GLM-4](https://github.com/zai-org/GLM-4) / [CogView3](https://arxiv.org/abs/2403.05121)技术锚点；04-10 搜到的下游部署讨论并非发布，未恢复日级技术档。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)和 2024 官方[论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) / [博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)；论文 token 0/20/40 实返 19/18/10，`total=52`；博客 0/20 实返 2/0，`total=31`。以末页 `has_more=false`、next token 空停止，按 `ArticleMeta.PublishDate` 毫秒转 +08:00，49 条实返无 04-10，完整性受分页计数不一致限制。Magic-Boost 的 ArticleID 74 日期原字段 `1712592000000` 属北京 04-09；[作者仓 News](https://github.com/magic-research/magic-boost)亦明记 04-09，与当日作者 [README 记录](https://github.com/magic-research/magic-boost/blob/6c88852b/README.md)相佐；本榜 2404.06429 不重计旧公开技术。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)旧端、[ERNIE 官方仓](https://github.com/PaddlePaddle/ERNIE)、[季度公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)及官方域目标日期线索；季度公告不能代替日级技术档。 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)和[首篇报告](https://arxiv.org/abs/2505.07608)界定为 2025 年后来源，到创建/首报告年份即停。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[技术博客](https://agent.minimax.io/docs/techblog)、[官方组织](https://github.com/MiniMax-AI)可见旧端和 [04-17 abab6.5](https://www.minimax.io/news/abab65-series)时间锚点；未恢复目标日日级档。 |

## 具名原件去重与判别

- RWKV：约定源日为 arXiv 第一次公开论文。作者 [04-10 说明](https://blog.rwkv.com/p/eagle-and-finch-architecture-paper)明确该论文描述已公开权重；[Finch 权重提交](https://huggingface.co/api/models/BlinkDL/rwkv-6-world/commits/main)早于论文，不重记该 artifact。
- MiniCPM：[OpenBMB 早版技术博客](https://openbmb.vercel.app/minicpm-en)已有 WSD 和选超参，论文没有首发整个方法或已有权重；04-10 审的增量仅为精确论文中新纳入的实验设计与证据。
- InternLM：[官方仓](https://github.com/InternLM/InternLM-XComposer/blob/main/README.md)明确 4KHD 权重与评测代码已于 04-09 公开；本窗以实验细节具体增加的论文正文为事件，不改前日 artifact 归属。
- Google Cloud：[04-09 AI Hypercomputer 宣布 JetStream](https://cloud.google.com/blog/products/compute/whats-new-with-google-clouds-ai-hypercomputer-architecture)，[04-10 基础设施产品解释](https://cloud.google.com/blog/products/compute/accelerating-ai-inference-with-google-cloud-tpus-and-gpus)回述该发布；与[04-10 Gemma 实测细节](https://cloud.google.com/blog/products/ai-machine-learning/performance-deepdive-of-gemma-on-google-cloud)为同一条件对照的证据线，不把发布重计为本窗事件，不把 04-12 会后总览纳入。
- Mixtral 8x22B：[社区 HF 复刻文件提交 `42a1ba7…`](https://huggingface.co/mistral-community/Mixtral-8x22B-v0.1/commit/42a1ba7ede3e491b47fc3fdc4a61b7ebff9442e1)原记录 `2024-04-10T13:00:16.000Z`，是权重镜像，不是同日严谨的架构技术正文；[官方详细说明](https://mistral.ai/news/mixtral-8x22b/)与作者组织的权重/API 发布文档为 04-17。新尺度 artifact 本身可证明权重可取，不显示新路由或可归因质量/代价对照；仅留发现线索，不重贴后文档性能数字。

## 代表性排除与重要修订核对

| 身份 | 本次依据、筛出的具体增量或停止理由 |
| --- | --- |
| [2404.05919v1 AdaGossip](https://arxiv.org/html/2404.05919v1)、[2404.06453v1 PURE](https://arxiv.org/html/2404.06453v1) | 独审收窄：前者 §§3–4 以邻居差调共识步，视觉任务准确率与去中心化拓扑不足以建立基础模型 collectives 的同步、硬件或质量边界；后者 §§3–5/Fig.4 的上游归因聚类仅在 ResNet/ImageNet、CLIP 可视化代理内，缺对基础模型状态或解释设计的直接对照。保留已检查证据与排除理由，不由主题类比准入。 |
| [2404.05741](https://arxiv.org/abs/2404.05741v1)、[2404.06114](https://arxiv.org/abs/2404.06114v1)、[2404.05904](https://arxiv.org/html/2404.05904v1#S3) | 汇总推理优化、通信综述及分类汇编排行榜。Scope 有关联，未见本日改变设计对照的新增机制；不同事实性与一致性任务的名次无可比归因。 |
| [2404.06003](https://arxiv.org/html/2404.06003v1#S3) | FreeEval 把既有污染探针、注释评价及 vLLM/Ray 后端组合成 step/dataset/config。表 2–3 支持工具口径/单 A800 下的包间比较，不隔离新的污染证据或通用执行原语。只留工具线索。 |
| [2404.06075](https://arxiv.org/abs/2404.06075v1)、[2404.06139](https://arxiv.org/abs/2404.06139v1)、[2404.06153](https://arxiv.org/abs/2404.06153v1) | 图像恢复模型的任务特有轻量化、目标图像调和、以及单细胞转录组生成。前两者题摘未给可迁移的基础模型系统边界；后者属暂缓科学应用，不按 Diffusion 扩池。 |
| [2404.06212](https://arxiv.org/html/2404.06212v1#S3)、[2404.06278](https://arxiv.org/abs/2404.06278v1)、[2404.06390](https://arxiv.org/abs/2404.06390v1) | OmniFusion 有局部组件配方，但作者最佳点混含 adapter、视觉编码器、tiling 和训练数据变化，未见与本日报 4KHD 反例同等明确的新增选择；FFT 向量截断摘要没有确定的等召回工程边界；LD-Align 用重构潜空间距离构造偏好对，题摘与方法未支持距离确为独立偏好信号或排除样式难度代理。 |
| [2404.06290](https://arxiv.org/html/2404.06290v1#S4)、[2404.06345](https://arxiv.org/abs/2404.06345v1)、[2404.06364](https://arxiv.org/abs/2404.06364v1)、[2404.06369](https://arxiv.org/abs/2404.06369v1) | 数值黑盒题的低表现与串格式、prompt 表示及所选数值优化器预算耦合，未单独验证能改变 LLM 工具选择的条件；协同行车与调查助手偏场景组合，UI 数据集偏新增实例。未取为通用失败模式或产品能力。 |
| [2404.06452 PAAM](https://arxiv.org/html/2404.06452v1)、[Agile Soccer 正式发表](https://deepmind.google/research/publications/31284/)、[2404.06391](https://arxiv.org/html/2404.06391v1) | PAAM 新的是 ROS 2 安全关键回调设备仲裁，但证据限既有硬件回调链，未改大模型执行设计；Soccer 确有对照新增，含转向和近球/助跑条件（[早版](https://arxiv.org/html/2304.13653v1#S4.SS2)、[正式版所对应作者稿](https://arxiv.org/html/2304.13653v2#Sx2.SSx1)），该增量不改变已知两阶段机器人策略或 VLA/world model 接口；星状中心是有限宽度及教师–学生假设下的几何结果，并未验证普通训练初始化/可选对齐本身产生该中心，不重复采用成合并机制。保留 06498 的不同反证：一对轨迹能复用排列，仍不授权用同一个参考排列进行多 checkpoint 合并。 |
| [2404.06211](https://arxiv.org/abs/2404.06211v1)、[2404.06230](https://arxiv.org/abs/2404.06230v1)、[2403.16432v3](https://arxiv.org/abs/2403.16432v3) | 安全信号定点筛：前者图像识别挑战细分，未获 LLM 防御/执行新证据；后两者的新增目标为攻击/对抗方法，不采用或复述方法，亦不由其否认防御需求。LinkPrompt 已记为修订，接受会议不是新的防御事实。 |
| [2311.04951v2](https://arxiv.org/html/2311.04951v2)、[2403.13358v2](https://arxiv.org/html/2403.13358v2)、[2404.01306v2](https://arxiv.org/html/2404.01306v2) | 与各自 v1 对比，前者仅加载接口说明/编排文字（主要小节和三个表图不变），GeRM 的图注/表述未改架构与评价范围，NeuroPrune 是结论与发表标签措辞，无实际新机制。 |
| [2403.20330v2](https://arxiv.org/html/2403.20330v2)、[2404.04002v2](https://arxiv.org/html/2404.04002v2)、[2404.04167v3](https://arxiv.org/html/2404.04167v3) | 与相邻版检查，视觉评估重述视觉必要性但同样例、同图表；CLeWI 补实现说明，无新受控结果；Tiny LLM 文字组织与说明修饰，不把未改的表图和配方另计。 |
| [2311.06798v2](https://arxiv.org/html/2311.06798v2)、[2312.10240v2](https://arxiv.org/html/2312.10240v2)、[2312.13980v2](https://arxiv.org/html/2312.13980v2) | MetaMix 的附录增若干 CNN 工况可视化/同预算 bit-search 局部条件，未给新基础模型或运行时可比证据；RichHF 的新图注/数据描述仍为旧的分热图标注方案；Carve3D 重排图注、已有 KL/一致性证据与实验详细说明，基本 IS/SF 方法和强调的质量取舍不新计。 |
| [2404.05499v2](https://arxiv.org/pdf/2404.05499v2) | 精确 v1/v2 HTML 无正文，已恢复两个 PDF。比较摘要、§1.2–1.3、合法 token 算法、图表和评估：v1 已有 CFG/自回归约束；v2 改题目、图注和行业 DSL 文字口径，不是从普通提示改成约束执行，也未新增推理训练/校验边界。 |

本日报表内八个重要修订的对照基准：[2310.19698v1](https://arxiv.org/html/2310.19698v1)、[2311.03366v1](https://arxiv.org/html/2311.03366v1)、[2311.04902v1](https://arxiv.org/html/2311.04902v1)、[2311.05772v1](https://arxiv.org/html/2311.05772v1)、[2311.09480v1](https://arxiv.org/html/2311.09480v1)、[2312.02813v1](https://arxiv.org/html/2312.02813v1)、[2402.10877v4](https://arxiv.org/html/2402.10877v4)、[2403.19521v1](https://arxiv.org/html/2403.19521v1)。按榜头定相关替换日，再取 abs history 精确版本；2402.10877 此次是 v5，后面的 v6 不回填本窗。没有对所有历史版本重复评分。

## 首批准入校准

首批提交独立准入校准：05843、05868、05875、05892、05961、06004、06356、06395、06508、06512；以及作为代表性排除的 05741（策略概述）、05904（汇总式排行榜，无具体新混淆因素或可归因对照）、06114（通信综述）、06153（暂缓科学应用）与待专项判断的 MTIA。独立方向校准同意先核现有命题及精确新贡献；05868 限模型行为的受限评估，不展开危害内容；06004 检验证据应为工作集与 I/O 的置换，不以总体低延迟作为准入命题。最终整体复核仍在日报 §6。
