# Daily Research — 2024-04-25

**规范：** V3
**窗口：** 2024-04-24 ～ 2024-04-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:31:49+08:00

## 1. 结论

OpenELM 给出一个容易被“所有 Transformer 层同形”掩盖的选择：层间残差可以等宽，内部 Attention 与 FFN 的配额却可按层变化。受测实现的归一化代价也表明，较少参数与更快推理不是同一结论。这个边界已写入 Ch17。推理侧另外区分三类选择：SnapKV 用已观察到的提示尾部选历史，不是看到未来；Align Your Steps 在固定模型与 NFE 下重排求解器时刻，不是重训；Mélange 用负载长度分布规划异构供给，不是给单请求做在线准入。

官方 CS 宽榜三栏共有 695 行，不是 695 篇已审作品。本窗去重后入选 53 个家族：42 个首次事件、11 个重要修订；逐项采用边界与 Books 判断如下。OpenELM 完成 Books 写后作者核对，其余不改书。机构历史覆盖缺口不计作零发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)的[官方 RSS](https://openai.com/news/rss.xml)选 04-23～04-26 变换到北京；本窗 3 条，分别核正文的更新说明或案例类型。 | 已检查 | 两篇旧 API 原文仅有 (04-24) 命名说明，Moderna 为领域应用案例，均不列技术候选。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[对齐新闻切片](https://www.anthropic.com/news?subjects=alignment)按 04-24 模型/可靠性查到具名 [Circuits](https://www.anthropic.com/research/circuits-updates-april-2024)原文 04-26。 | 已检查 | 只能约束可见与具名索引。 |
| SRC-GOOGLE-AI | DeepMind 新闻 [p8](https://deepmind.google/blog/page/8/)/[p9](https://deepmind.google/blog/page/9/)和 [Google Research 四月](https://research.google/blog/2024/04/)到月尾；[出版索引](https://research.google/pubs/)按系统机制补检。NExT 以作者 arXiv 精确文稿计一次。 | 已检查 | 四月博客不能替代独立发表记录。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与 [Blog p8](https://ai.meta.com/blog/?page=8)的 04-18／04-25 相邻卡片；Llama 3 原发布非本日。 | 已检查 | 限技术切片，不把邻日或使用反馈当模型发布。 |
| SRC-QWEN | [p8](https://qwenlm.github.io/blog/page/8/) 04-16 CodeQwen 与 [p7](https://qwenlm.github.io/blog/page/7/) 04-25 Qwen1.5-110B 夹核；后者窗外。 | 已检查 | 不扫描所有模型仓 commit。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 更新日志](https://api-docs.deepseek.com/updates/)和 [VL](https://github.com/deepseek-ai/DeepSeek-VL)／[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)具名核对。 | 受阻 | 04-24 完整官方技术档未恢复。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)可见最早 05-29，[官方组织](https://github.com/MoonshotAI)按长上下文、Agent 定点核查。 | 受阻 | 公开列表未覆盖 04-24。 |
| SRC-TENCENT-HUNYUAN | 接力保持暂停，未访问。 | 受阻 | 无恢复授权，不声称已覆盖。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[发布](https://docs.z.ai/release-notes/new-released)和 [GLM 技术仓](https://github.com/zai-org)按语言模型、训练及多模态定点检查。 | 受阻 | 可见现代目录不提供当日历史切片。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)／[博客](https://seed.bytedance.com/en/research) 2024 API 到 `has_more=false`；实返 47/52、2/31，转北京后无本窗目录条目。 | 受阻 | 缺 5 条论文、29 条博客；不能以实返零证明当日零发布。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)与 [ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)核 04-24 的模型架构和训练／推理技术。 | 受阻 | 当日官方历史目录未恢复。 |
| SRC-XIAOMI-MIMO | [首代仓](https://github.com/XiaomiMiMo/MiMo)及 [2025 作者报告](https://arxiv.org/abs/2505.07608v1)核历史边界。 | 不适用 | 窗口早于此来源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)核长上下文与 Agent；[abab6.5](https://www.minimax.io/news/abab65-series)原件为 04-17。 | 受阻 | 04-24 历史目录未恢复。 |
| SRC-ARXIV | [Wed 04-24 原榜](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new)，New / Cross / Replacement 实际 399/40/256；限 12 个分类与指定主题，通过有界标题补查和精确原件校验。 | 已检查 | 宽榜不是逐项审阅队列；见[选择、版本及代表性排除](../_sources/daily-20240425/DISCOVERY.md)。 |
| SRC-OPENREVIEW | 仅实际触发 Hybrid LLM ICLR 同稿的具名 [02f3mUtqnM](https://openreview.net/forum?id=02f3mUtqnM)，按授权未恢复其他暂停路径。直接页 challenge、API 403；另有官方出版方和作者目录。 | 受阻 | 论坛具体公开日未获；以[微软作者记录](https://www.microsoft.com/en-us/research/publication/hybrid-llm-cost-efficient-and-quality-aware-query-routing/)和同机制 [ICLR 原稿](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b47d93c99fa22ac0b377578af0a1f63a-Abstract-Conference.html)定界，不硬填 2 月确切日。 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/openelm) | OpenELM 精确首版、[作者仓](https://huggingface.co/apple/OpenELM/commits/main)及两份现存日内工件树核对。 | 已检查 | Apple 官方研究页仅标月份；不把 Hub 提交时间当 checkpoint 的公开时刻。 |
| 表外：[Microsoft Phi-3](https://azure.microsoft.com/en-us/blog/introducing-phi-3-redefining-whats-possible-with-slms/) | 仅精确比较 Phi-3 首版与当日修订。 | 已检查 | 4 月 23 日的发布不重跑；新增说明不等于新模型 artifact。 |

未扫每周来源、未使用 Catchup；其余按需源没有具体新增触发。来源记录同时保留可重开的历史缺口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MuCS](https://arxiv.org/html/2404.14419v1) | 2024-04-24 | 比较传统测试排序和随机抽样，再检验用语义扰动后的聚合置信度改进错误发现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [生成 PHP 的防御性审计](https://arxiv.org/html/2404.14459v1) | 2024-04-24 | 将代码可运行与安全验收分开，比较自动检查与人工复核的覆盖差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：防御性评估是局部样本证据，不改部署安全合同。 |
| [Tree of Reviews](https://arxiv.org/html/2404.14464v1) | 2024-04-24 | 把检索证据先分枝审阅，再用可剪枝扩展与证据汇合替换单链误差累积；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [SnapKV](https://arxiv.org/html/2404.14469v1) | 2024-04-24 | 用 Prefill 尾窗逐 head 的投票和邻域池化选真实历史 KV；不同于解码期动态重选或按相同位置硬裁；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch45已区分逐 head 的逻辑/物理位置及 Prefill 末窗与生成期刷新；邻域池化结果只保留受测局部。 |
| [Align Your Steps](https://arxiv.org/html/2404.14507v1) | 2024-04-24 | 固定 score model 和函数调用预算，通过最小化离散路径误差上界选采样时刻；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有 Ch24 已分开 solver、网格和 score；本项是受测误差代理的具体实现，保留局部证据。 |
| [Mélange](https://arxiv.org/html/2404.14527v1) | 2024-04-24 | 把请求输入／输出长度分布和分设备达标吞吐引入异构部署成本优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch56 已有依 profile/流量/SLO 的异构模板；具体离线长度分桶与价格仅在日报，不视为在线 admission 策略。 |
| [PAG](https://arxiv.org/html/2404.14600v1) | 2024-04-24 | 以并行预估的 set 级候选信号约束自回归文档 ID 生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [VCAR](https://arxiv.org/html/2404.14604v1) | 2024-04-24 | 把视觉描述学习与依据描述的推理分阶段，而非只加推理链标注；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [OpenELM](https://arxiv.org/html/2404.14619v1) | 2024-04-24 | 层间 residual 维度不变，但沿深度分配内部 Attention 头和 FFN 宽度；质量与 kernel 代价须分别测量；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#状态宽度读写方向与干预) |
| [Workload-Aware Accelerator Mining](https://arxiv.org/html/2404.14632v1) | 2024-04-24 | 从单算子峰值切换到按训练关键路径和并行 stage 联合搜索硬件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [UniTrans](https://arxiv.org/html/2404.14646v1) | 2024-04-24 | 把翻译同源测试的执行反馈用于迭代修正，并区分同样本来源的验证局限；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [NExT](https://arxiv.org/html/2404.14662v1) | 2024-04-24 | 以测试通过筛选对真实执行轨迹的自然语言解释，区分结果成功与解释忠实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [3DBench](https://arxiv.org/html/2404.14678v1) | 2024-04-24 | 把单物体识别和场景级定位、路径规划拆开评价，暴露物体分数不代理场景能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测点云和模拟路径。 |
| [SAGE](https://arxiv.org/html/2404.14691v1) | 2024-04-24 | 以 GPU 函数身份重叠数据装载和 context 初始化，再分开可共享与可写状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [FlashSpeech](https://arxiv.org/html/2404.14700v1) | 2024-04-24 | 在 codec latent 里训练一致性生成，同时把文本到语音的时长和条件对齐单独约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [ByCS](https://arxiv.org/html/2404.14716v1) | 2024-04-24 | 用对测试输入条件化的逆向预测质量排序示例，而不只使用 embedding 距离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [Insights into Alignment](https://arxiv.org/html/2404.14723v1) | 2024-04-24 | 开始偏好训练前是否必须做 SFT 取决于目标和起始 checkpoint；同台对照区分了对话代理指标、其他任务与数据量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限设置的训练依赖对照，不把 Ch34 的默认基线改成全局规则。 |
| [Generate-on-Graph](https://arxiv.org/html/2404.14741v1) | 2024-04-24 | 用相同任务的人为缺边对照拆开 KG 检索与 LLM 生成假设；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [Gradient Guidance for Diffusion Models](https://arxiv.org/html/2404.14743v1) | 2024-04-24 | 区分外部目标与先验流形约束，在特定假设下把条件采样联到有正则的优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定理依赖数据与 score 假设。 |
| [MGPF](https://arxiv.org/html/2404.14768v1) | 2024-04-24 | 在文本与图像控制矛盾时，仅在冲突区域放松原控制，保留其余区域；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [SynTOD](https://arxiv.org/html/2404.14772v1) | 2024-04-24 | 用状态图限制合成会话可达轨迹，为 intent/slot 等标签保留可校验状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [PA-CoT](https://arxiv.org/html/2404.14812v1) | 2024-04-24 | 将演示的推理步骤形态作为独立选样维度，而不只按语义和正确性挑例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [句级与 token 级蒸馏](https://arxiv.org/html/2404.14827v1) | 2024-04-24 | 按学生容量、输入与解码难度检验两种蒸馏目标的适用边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [Transformer 表示 n-gram 分布](https://arxiv.org/html/2404.14994v1) | 2024-04-24 | 将字符串可接受性与完整概率分布的可表示性分开，给 n-gram 特例下界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [TAXI](https://arxiv.org/html/2404.15004v1) | 2024-04-24 | 把知识编辑从单事实命中扩展到所属类别与相关属性的一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [Multi-Head MoE](https://arxiv.org/html/2404.15045v1) | 2024-04-24 | 把专家派发粒度从整 token 改到同 token 的多个投影子表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [VisionPrefer](https://arxiv.org/html/2404.15100v1) | 2024-04-24 | 以多模态分项判断代替单一整图排序，训练奖励后再分离评估生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [MC-indexing](https://arxiv.org/html/2404.15103v1) | 2024-04-24 | 按长文结构拆块，以多个内容视角建索引，并按实际答案跨度计召回；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [COMET](https://arxiv.org/html/2404.15109v1) | 2024-04-24 | 由竞争学习可重用转移模块，到新环境时冻结模块、只学习组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [CutDiffusion](https://arxiv.org/html/2404.15141v1) | 2024-04-24 | 把高分辨率扩展拆为全局结构去噪与局部细节细化，分别安排 patch 消费；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [可压缩记忆测量](https://arxiv.org/html/2404.15146v1) | 2024-04-24 | 区分没有在常规提示下复述与无法完成受控审计中的文本恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [FASTTRACK](https://arxiv.org/html/2404.15157v1) | 2024-04-24 | 先用聚类缩小可疑训练样本，再用证据符合度与受控标注验证追溯；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [MixLoRA](https://arxiv.org/html/2404.15159v1) | 2024-04-24 | 在共享冻结基座上按 token 选择低秩专家，并把路由与多 adapter 批融合作独立对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [Socratic Planner](https://arxiv.org/html/2404.15190v1) | 2024-04-24 | 在高层计划与低层执行之间加入视觉证据触发的重新规划；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [CLIER](https://arxiv.org/html/2404.15194v1) | 2024-04-24 | 用观测与动作后的物理状态共同更新场景图，而非只从图像回答互动属性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [权重的可逆与近无损传输压缩](https://arxiv.org/html/2404.15198v1) | 2024-04-24 | 把传输编码、还原和执行表示分开，并对速度随网络/压缩率交叉进行测量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [Upstream MLIR 编译路径](https://arxiv.org/html/2404.15204v1) | 2024-04-24 | 将 packed layout 跨相容逐元素与 GEMM 保留以消掉中间打包，而非给每层单独 pack/unpack；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [IFT 一致性](https://arxiv.org/html/2404.15206v1) | 2024-04-24 | 分别检查改写、非等义扰动、表示距离与预测一致性，避免把同错当改对；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [XFT](https://arxiv.org/html/2404.15247v1) | 2024-04-24 | 训练期稀疏 upcycle 后再把专家合回 dense，区分训练容量与部署执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [How to use and interpret activation patching](https://arxiv.org/html/2404.15255v1) | 2024-04-24 | 用同类干预的正反方向区分“足以恢复”与“必须保留”，修正定位证据不能直接推出完整因果链的判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验判读与例证，不将干预结果外推到未测试分布；书稿现有机制不需再展开。 |
| [Parts2Whole](https://arxiv.org/html/2404.15267v1) | 2024-04-24 | 从单参考嵌入转成带部分掩码的多尺度多参考读取，对照语义标签与空间路由的作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测图像生成局部条件，不签发身份保证。 |
| [CIPHER](https://arxiv.org/html/2404.15269v1) | 2024-04-24 | 把用户修改提炼成有上下文条件的偏好状态，而非逐轮把全部修改塞回提示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在该项证据的人口和设置。 |
| [SteP v2](https://arxiv.org/html/2310.03720v2) | 2024-04-24 | 重要修订：加入专门实验、消融与不同网站条件，分别检查堆叠子策略和长轨迹成本；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [Tenplex v2](https://arxiv.org/html/2312.05181v2) | 2024-04-24 | 重要修订：重写 PTC 与状态迁移计划证据，增开销和并行配置对照；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [Holodeck v2](https://arxiv.org/html/2312.09067v2) | 2024-04-24 | 重要修订：扩充可复用模拟场景的 renderer 接口与场景类型人评，限制开放式生成结论；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [Subobject Tokenization v2](https://arxiv.org/html/2402.14327v2) | 2024-04-24 | 重要修订：补对象分割和可学习查询的瓶颈实现，说明与 LVLM 训练的实际交接；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [CLIP-guided Decoding v2](https://arxiv.org/html/2402.15300v2) | 2024-04-24 | 重要修订：新增较长图像描述的逐句诊断、算力敏感度与外部评测设置；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [WMDP v3：防御性评估修订](https://arxiv.org/html/2403.03218v3) | 2024-04-24 | 重要修订：增加受限的保留能力与恢复风险检查，不能将测验得分下降解释成可靠删除；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [Aurora-M v2：防御性评估修订](https://arxiv.org/html/2404.00399v2) | 2024-04-24 | 重要修订：增加公开预训练进度、安全切片与普通任务读数，不把整体评估当红队保证；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [JailbreakBench v2：防御性评估修订](https://arxiv.org/html/2404.01318v2) | 2024-04-24 | 重要修订：在固定基准之外增补评审组件的证据口径；攻击比例必须跟检查器定义绑定；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [Phi-3 v2](https://arxiv.org/html/2404.14219v2) | 2024-04-24 | 重要修订：新增 Mini 长上下文训练阶段并校正发布／预览与对照口径；不重计此次发布；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [NaturalSpeech 3 v3](https://arxiv.org/html/2403.03100v3) | 2024-04-24 | 重要修订：新增数据时长／模型规模的消融与受测人群边界；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |
| [Remembering Transformer v2](https://arxiv.org/html/2404.07518v2) | 2024-04-24 | 重要修订：校准连续学习设置与路由、融合容量、重放三条边界；不重复评分 | 深入完成 | 仅报告：精确版本的证据增量，不变更现有书稿。 |

## 4. 证据与知识整合

### [MuCS](https://arxiv.org/html/2404.14419v1)

§3–4 按标注预算和真实故障数计算 TRC；LLaMA 切片多项常见排序不如随机。§5–6 与表2–5在原排序器上对照聚合置信度，改善不在每个组合成立；额外模型调用、变体语义 drift、分类与代码任务的不同标签协议必须保留，TRC 改善不是置信度已校准。

### [生成 PHP 的防御性审计](https://arxiv.org/html/2404.14459v1)

§IV–V 对隔离的合成小型 PHP 应用按自动检测、静态审阅、人工确认分开计数，方法的观测范围不一致。限制在作者生成条件、框架及所查缺陷类；不能把作者观测率外推所有生成代码，也不提供利用或复现步骤。

### [Tree of Reviews](https://arxiv.org/html/2404.14464v1)

§3.2–3.4 把同次命中的段落分开判断拒绝、接受或继续搜索；§4 表1–5 对三项多跳问答分开比较检索召回、答案和剪枝。即使有剪枝，论文仍报告较多模型调用；检索分枝不证明事实已校验或 E2E 更省。

### [SnapKV](https://arxiv.org/html/2404.14469v1)

§4.1–4.2 在观测窗的 query 对先前位置的分数上聚合并池化，再按 head 取得原始 K/V，与完整尾窗拼接；不是对 KV 向量求池化摘要。§5.2/Fig.7 对过相似键值对检索比较有无池化；§5.1–5.4 的压力测试与 LongBench、Command-R 质量人口不同。此举固定的是 prompt 侧留存，不是总 cache；旧位置不可按压紧后的 slot 重编号，观测尾窗不见真实未来。

### [Align Your Steps](https://arxiv.org/html/2404.14507v1)

§3 以反向真实 SDE 与近似路径的 KL 上界为代理优化时间网格；目标依赖数据、score model 与 solver，非重新训练 denoiser。§5 以同 NFE 比较启发式网格，在合成、图像和部分条件生成测到少步优势；上界不等于终态 FID 或感知最优，同一 schedule 跨模型/solver 的可迁移性需验证。

### [Mélange](https://arxiv.org/html/2404.14527v1)

§5 用二维长度桶（以桶内最大规模估负荷）和 rate slices，按 r/MaxTput(G,shape,SLO) 归一负荷做 ILP，并非按平均 tokens 直接配卡。§6 比较 vLLM 0.2.7、Llama2-7B 与 L4/A10G/A100/H100；还另有六个配置的现场回放。SLO 是作者按请求输出长度归一的延迟口径，突发与连续大请求仍使其失败；输出长度在到达时不可知，是单列测试，不是线上 oracle。

### [PAG](https://arxiv.org/html/2404.14600v1)

方法将词汇集合标识与顺序量化标识分别建模，首者为候选预估，后者按序约束检索；用 MS MARCO 与 TREC DL 比较生成式检索/延迟。结论不证明比未索引的任意文档检索更快，仍依赖索引、候选规模和两套表示。

### [VCAR](https://arxiv.org/html/2404.14604v1)

§3 两阶段训练、§4.3 及 §5.4 对照描述监督与训练顺序，并按视觉需求分析表现。只在受测数学图题及其教师数据支持，不证明自然语言解释等同真实视觉中间状态。

### [OpenELM](https://arxiv.org/html/2404.14619v1)

§2.1 Eq.1 固定 d_model 与 head 维度，在层深上插值 Attention 容量系数和 FFN 扩张倍率，后者不是修改 residual 接口。§3/表4 的 OLMo 横向结果有数据配方、训练量和实现混杂，不证明参数分配单因果。§4/表7–8 的 CUDA RTX 4090 BF16、约 35–36 token 输入、1024 生成及 KV cache 对照中，受测 OpenELM 比同量级 OLMo 慢；交换 Norm 实现和 Apex 对照定位一部分开销，仍非所有设备通则。作者 Hub 两个本窗提交只证版本内容，未把提交时刻冒作模型公开时刻。 [Ch17 落盘段落](../../../../books/part-02-model/17-transformer-layer.md#状态宽度读写方向与干预)已按同一原件复读，明确区别固定 residual、可变内部宽度与相邻可变 residual 分支；不引入 OLMo 的因果归因。

### [Workload-Aware Accelerator Mining](https://arxiv.org/html/2404.14632v1)

方法先按关键算子为各 stage 保留多个架构候选，再在功耗/面积预算下组合吞吐方案。仿真/搜索横向对照含不同 DNN 负载和流水／张量并行；所报设计搜索时间、估计吞吐及实机训练不等价，受候选空间和性能模型约束。

### [UniTrans](https://arxiv.org/html/2404.14646v1)

按原程序构造测试、以执行返回修正翻译。六个 Python/Java/C++ 翻译数据切片比较可通过性，并分析源语义、接口和目标语言差异；合成或有限测试通过不证明程序等价，停止与执行环境成本仍须显式记录。

### [NExT](https://arxiv.org/html/2404.14662v1)

§2、§4/Alg.1 将执行 trace 序列化后对修复采样，以测试通过作弱监督；§5/Table 2–3/Fig.4 区分有/无 trace、rationale 和推理期 trace。PaLM 2-L 的 Python Mbpp-R 和 HumanEvalFix-Plus 是函数级修复；受限测试不证明正确性或解释的完整因果忠实。

### [3DBench](https://arxiv.org/html/2404.14678v1)

§3/Fig.2–5 分开对象、场景与路径，路径距离不由问答准确率代理；§4 E1–E5 分别检查跨数据和不同训练规模，§4.5 有对象切片改善而场景级失败的逆证。模拟路径与场景标签不认证真实规划或闭环执行。

### [SAGE](https://arxiv.org/html/2404.14691v1)

§5 把 setup 的数据准备/context 创建并行化，§6 区分只读数据、上下文和可写内存并分阶段退出，§7 用 GPU serverless 基准消融。不是共享不同租户写状态或推理 engine 全部冷启动；需要可提前得知的函数数据和相同共享身份。

### [FlashSpeech](https://arxiv.org/html/2404.14700v1)

正文方法与实验将 adversarial consistency training 和 prompt 对齐/时长的 prosody 组件分开，通过零样本语音质量、可懂度和速度对照。快的 latent 生成不等音频端到端上界；依赖具体 codec、训练说话人口与听测条件。

### [ByCS](https://arxiv.org/html/2404.14716v1)

§3 将测试输入放入逆向示例评分，§5 分开 ASR、文本、VQA，并有 ASR 消融。这里是假设下的选择代理，不是精确后验或免费检索；先筛和逐例推理的成本不随默认上下文自动消失。

### [Insights into Alignment](https://arxiv.org/html/2404.14723v1)

§4.1–4.3/Figs.1–3 比较有无 SFT，另测从已 instruction-tuned 的状态出发，后者不是单变量 SFT 对照。在文中的 Mistral 设置，未做 SFT 的 CPO/KTO 在 MT-Bench 接近 Mistral+SFT 基线，DPO/IPO 和其他评测读数不共享这一边界。偏好子集大小实验也限于相同数据构造和 MT-Bench；不推出偏好越少越好，或 SFT 对任何能力无用。训练起点、目标、数据量与任务评价必须共同保留。

### [Generate-on-Graph](https://arxiv.org/html/2404.14741v1)

§4 制作缺少相关三元组的 QA 案例，§5 允许探索时提出候选边，§6 比较缺失量、模型与步骤消融。缺边后的 QA 改善并不证明候选边是外部事实，不能写回有 provenance 要求的事实图。

### [Gradient Guidance for Diffusion Models](https://arxiv.org/html/2404.14743v1)

§4/Fig.2 说明原始外部梯度会离开已学的数据子空间；经 score 形成去噪预测再施加目标，才得到子空间内的受限更新。§5–6 的正则及特定凹目标收敛论断依赖所设数据／score 与更新条件，§7 的数值玩具检验不能推广成任意条件图像和黑盒奖励的收敛保证。

### [MGPF](https://arxiv.org/html/2404.14768v1)

§3 用对象 mask 区分一致区域与冲突区域，并在受控区域约束属性注意；§4 表1–3 涵盖四类结构控制与组件消融，人评分开“跟随原视觉控制”和“生成控制图未表达的对象”。这是真正的控制冲突分解，不是泛换场景；依赖可得 object mask 和初始控制质量，不是通用约束求解。

### [SynTOD](https://arxiv.org/html/2404.14772v1)

§2 先按图采路径再生成说法，§3–4 与单提示模拟比较 intent、slot 和回复相关性。这里保证的是模拟器结构，不证明 LLM 表达总遵守状态边或真实用户分布；自动评估与人评另比。

### [PA-CoT](https://arxiv.org/html/2404.14812v1)

§3–4 对照生成选取、步数和推理过程变化，在九个推理数据集、两种开源模型上核表现。演示长度和内容相关，形态覆盖不是因果解释或相同 token 预算的无条件改善。

### [句级与 token 级蒸馏](https://arxiv.org/html/2404.14827v1)

§3 变化模型大小、文本难度和解码，§4 用门控组合教师句输出和 token 概率分布。结论只在作者机器翻译切片有证，所谓困难程度无通用标签；访问教师分布的接口成本不能略去。

### [Transformer 表示 n-gram 分布](https://arxiv.org/html/2404.14994v1)

§2.1–2.3 定义分布目标，§3–4 分别在 hard/sparse attention 的构造中恢复有限历史映射，§5 另计状态/表示空间。不推出普通 softmax 实现在有限预算下自动学到该分布，不签发训练效率。

### [TAXI](https://arxiv.org/html/2404.15004v1)

§3 定义 subject/category/property，§4 分离原编辑成功和关联属性推断，对多个编辑器、典型与非典型样本对照。对该数据的有限一致性不证明真实世界知识或所有关系已改。

### [Multi-Head MoE](https://arxiv.org/html/2404.15045v1)

§3/Fig.3 在 split 前后投影、独立路由再合并；§4–5 比较专家激活、上游 perplexity 和下游任务。利用率指标不等通信效率，多路子 token dispatch 的搬运、合并与精度未被统一线上性能证明。

### [VisionPrefer](https://arxiv.org/html/2404.15100v1)

§3 把组合遵从、美观等证据分开交给视觉 annotator，§4–5 比较奖励、人类偏好及生成模型改善和消融。标注器、人工分布与最终视觉任务不完全等同；训练出的 reward 不能用它自己的对比来独立认证。

### [MC-indexing](https://arxiv.org/html/2404.15103v1)

§3–5 把上下文层级与多 view 检索解耦，WikiWeb2M/NQ 上按 span recall 与最终回答分开比较。不能从扩展视图的召回提升推出索引零开销、任意文档能保结构或任意 QA 同增。

### [COMET](https://arxiv.org/html/2404.15109v1)

§3.2–3.3 在已观测训练轨迹上选误差最低机制—对象对，只更新赢家；适配时只训练分类式组合器。§4/Fig.4 的最优选择是可复用性诊断，不是部署选路；Fig.6 比组合器与全量微调。真分割掩码、二元交互和合成交通/运动等边界使其不足以证明开放世界泛化或新机制自造。

### [CutDiffusion](https://arxiv.org/html/2404.15141v1)

§3.3–3.4 对照结构阶段的不同块组织及后期细节采样，§4 有消融及分辨率对照。block 边界和原底模生成分布仍约束结果；不能将单步细节阶段冒充整个高分辨率采样仅一步。

### [可压缩记忆测量](https://arxiv.org/html/2404.15146v1)

§3–4 在受控合成/允许文本比较记忆审计判据，展示看似拒答或局部遗忘不等全局消失。指标是保守审计代理，不能由未发现恢复推出未训练、已删除或合规。仅保留防御性测量边界，不提供提取操作。

### [FASTTRACK](https://arxiv.org/html/2404.15157v1)

§3 组合语义聚类与 LLM 样本打分；§4–6 对人工可知/构造 provenance 比较效率、识别率和失败。语义支持不等因果影响，真实全集通常不可查，不能作来源签发。

### [MixLoRA](https://arxiv.org/html/2404.15159v1)

§3.2–3.5 在共享 FFN 路径扩展 LoRA 专家、加入负载均衡并批融合；§4 分开单/多任务质量、专家使用率和运行效率。局部 24GB 设备结果不能推出大规模 expert parallel，同批数据与 optimizer 工作仍需计费。

### [Socratic Planner](https://arxiv.org/html/2404.15190v1)

§3 分开任务分解、初始子目标与观察失败后的重排；§4 明确拆静态和重新规划比较，在 ALFRED 的模拟切片看成功和目标条件。视觉判断不是执行确认，不能外推真机安全。

### [CLIER](https://arxiv.org/html/2404.15194v1)

§III 以 scene graph 传递程序、动作反馈及物理读数；§V 分开仿真和 30 个 YCB 场景的真机对照，单对象成功较高、多对象反馈更易失败。明确物理估计、重识别与超时的独立失败人口；小场景结果不认证真实开放任务。

### [权重的可逆与近无损传输压缩](https://arxiv.org/html/2404.15198v1)

§III 分组同字节位置后无损编码，并另测允许精度损失的分支；§IV/Fig.4–6 分解压/解压与上传下载。高网络带宽或低压缩性可能抵消净收益；压缩文件大小不是可直接部署的低比特算术或算中显存。

### [Upstream MLIR 编译路径](https://arxiv.org/html/2404.15204v1)

§4/Fig.4 分解 pack propagation、tile/fuse 和硬件降低；§5 有手写 libxsmm 与 PyTorch IR 对照，但主要是 CPU 上常量权重、固定形状三层 MLP。packing 初始化和跨线程布局仍付费，不外推完整 LLM/kernel。

### [IFT 一致性](https://arxiv.org/html/2404.15206v1)

§2–4 与附录比较同系列 base/instruct 和多项数据；一致性有任务与提示差异，不等正确率或安全，小语义扰动与否定需要不同判读。

### [XFT](https://arxiv.org/html/2404.15247v1)

§3/5 说明共享专家和路由权归一，再用权重 merge 还原部署图；共享专家和 merge 都有消融。局部代码任务优于同配置 SFT 不证明任意 MoE 经权重合并无损或净训练成本占优。

### [How to use and interpret activation patching](https://arxiv.org/html/2404.15255v1)

§2.3–2.4、§3、§4.2 用方向、合成电路与多个读数校准干预：把洁净激活送入已扰动条件测恢复的充分性；反转方向测给定分布与干预下保持行为的必要性。下游位置可能携带上游证据，备份通路也可抵消扰动，不能互推方向或签发唯一最小电路。方法说明与示例不是新规模验证。作者[同日公开稿](https://www.lesswrong.com/posts/FhryNAFknqKAdDcYy/how-to-use-and-interpret-activation-patching)与 arXiv New 合并；文中所述更早内部分享不等于公开。

### [Parts2Whole](https://arxiv.org/html/2404.15267v1)

§3.2/Fig.2–3 将每个部件参考保留为带语义区域的多尺度图，而非一个全图 token；修订生成时的读取掩码决定哪部分参考能影响目标。§4.3/Table 3 分开消融语义编码和掩码，结果限测试肖像与给定区域，不能推出身份保证或任意角色外推。

### [CIPHER](https://arxiv.org/html/2404.15269v1)

§2 定义观测是用户对候选的 edit；§4 比较上下文相关偏好、重放修改及上下文无关偏好。用交互写作环境的 edit distance 和 prompt 成本测代理；模拟用户不能证明真实用户长期偏好被正确读出，随时需可撤销。

### [SteP v2](https://arxiv.org/html/2310.03720v2)

[前一版](https://arxiv.org/html/2310.03720v1)与本次原件定点对照。v1→v2 核 §4–6、附录 C–E，新增拆分策略/现站环境证据；仍为受约束任务，未证开放网络的自主执行、健壮性或授权。采用的是分治评估，不传递站点操作流程。

### [Tenplex v2](https://arxiv.org/html/2312.05181v2)

[前一版](https://arxiv.org/html/2312.05181v1)与本次原件定点对照。相较 v1，§4–5、Fig.6–8 明确 tensor mapping、reconfiguration plan、state transformer / store，§6.5–6.7 分析开销、并行和集群规模。更换分配时全局 batch、optimizer 状态与张量重映射是不同约束；保持收敛的可见对照不等任意作业可在线中断迁移。

### [Holodeck v2](https://arxiv.org/html/2312.09067v2)

[前一版](https://arxiv.org/html/2312.09067v1)与本次原件定点对照。v2 Fig.11、附录 A.8/C–D 补渲染选择、NoveltyTHOR 与语义/文化边界。证据是可生成并在特定 simulator 消费的资产，不是物理一致性或 agent 真机泛化。

### [Subobject Tokenization v2](https://arxiv.org/html/2402.14327v2)

[前一版](https://arxiv.org/html/2402.14327v1)与本次原件定点对照。v2 §2.1–2.2、§3.1–3.4/Fig.2–4 具体解释 DirectSAM 到 SeqAE 的潜变量压缩与 token 接入；合成 CLEVR 表明可做有限空间/关系问答，不等任意遮挡与真实世界实体身份稳定。

### [CLIP-guided Decoding v2](https://arxiv.org/html/2402.15300v2)

[前一版](https://arxiv.org/html/2402.15300v1)与本次原件定点对照。v2 §2.3、Fig.3/5–6、Tab.1–4 与附录 C/D，分开句级 object hallucination、综合生成评价、候选数/采样次数开销和后段文本。CLIP 评分是受控条件下的外部比对，输出更匹配不证明每句事实正确。

### [WMDP v3：防御性评估修订](https://arxiv.org/html/2403.03218v3)

[前一版](https://arxiv.org/html/2403.03218v2)与本次原件定点对照。只核 v2/v3 版本窗口、总体评估结构、保留能力指标与 §4/附录 B 的风险测量限制。v3 加入额外评估与分析，有限能力指标和探针并不证知识/能力永久不可恢复；不提取或复述敏感题项、数据、复现配置。

### [Aurora-M v2：防御性评估修订](https://arxiv.org/html/2404.00399v2)

[前一版](https://arxiv.org/html/2404.00399v1)与本次原件定点对照。v2 对比 v1 大幅补充 Fig.5–8 的安全评分、语种和任务性能趋势，检查人群和语言切片而非单一平均。仅为作者范围内模型版本观察，报告不采用评估中的有效攻击语料，不签发部署安全。

### [JailbreakBench v2：防御性评估修订](https://arxiv.org/html/2404.01318v2)

[前一版](https://arxiv.org/html/2404.01318v1)与本次原件定点对照。精确 v1→v2 的安全评估差分与附录独立；包含评审工具规定，不把现行摘要中后续 camera-ready 的更新倒填本版。只保留对齐模型版本、评审与更改报告的防御性原则，不记录绕过 prompt、配置、artifact 或运行流程。

### [Phi-3 v2](https://arxiv.org/html/2404.14219v2)

[前一版](https://arxiv.org/html/2404.14219v1)与本次原件定点对照。逐段比较 v1/v2，v2 新增先 long-context mid-training 再长短混合 SFT 与 DPO；表中将 Phi-3-small 标为预览，RAI 比较新增 Llama-3-Instruct-8B。它是 128K 训练选择的新增公开说明，不是本窗另发 checkpoint 或规格、质量、KV/显存和真机吞吐的证明。

### [NaturalSpeech 3 v3](https://arxiv.org/html/2403.03100v3)

[前一版](https://arxiv.org/html/2403.03100v2)与本次原件定点对照。v2→v3 §规模分析与表7–8分别固定模型大小换数据量、固定内部语料换模型层数；评估限 3030 条内部语音，分开相似度与可懂度指标。大数据切片还变来源，故不能拆成纯数据量因果。

### [Remembering Transformer v2](https://arxiv.org/html/2404.07518v2)

[前一版](https://arxiv.org/html/2404.07518v1)与本次原件定点对照。v2 §2.1–2.3 与 Tables 1–3 比修订前补充任务切换、接入新 adapter 的阈值解释，并更新容量和 replay 对照口径。实际用 ViT 的类别增量实验；不授随意在语言模型之间迁移 adapter 或合并不丢旧任务。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- Seed [2024 论文末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)与[博客末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)虽有明确停页字段，仍缺 5/29 条身份、日期。拿到相应官方缺页或明确日期的作者原件才重开相关材料。
- [DeepSeek](https://api-docs.deepseek.com/updates/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)和 [MiniMax](https://www.minimax.io/blog)缺能覆盖本窗的技术目录；需具名 04-24 正文或对应日期窗官方快照，才定点恢复。混元和未授权的 OpenReview 路径仍暂停。
- OpenELM 若需要单列权重工件事件，需有当时官方公开链接、可见性日志或带时间的快照绑定实际模型分仓；目录月份与当前可读提交不能充分证明该事件。论文 v1 的本窗公告归属不受此保留影响。
- Hybrid LLM [具名论坛](https://openreview.net/forum?id=02f3mUtqnM)若要恢复精确早期公开日，需带明确历史可见性字段的首版原件、公开提交记录或同时代官方快照；先于本窗的同核心作者记录和出版方正文仅支持不重记本次 arXiv 事件，不填猜测的日。

窗外，不阻塞本窗：Phi-3 已在[报告日 04-24](../24/README.md)归档首发；只增本窗 v2 的差额。Qwen 04-25 原公告留下一正常日窗；Hybrid LLM 的早期同核心身份不随 arXiv 登记改记。未搬动已纳入的任何候选。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）；`apr20_v3` 独立复核 `root` 补入的两项证据。

结论：通过

核对 53 个家族的公告栏、精确版本、评分／深度、证据及处置，确认 42 个首发和 11 个修订一一有正文。复读 OpenELM §2.1 和 §4、SnapKV 的尾窗留存、Align Your Steps 的误差代理与 Phi-3 v2 增量，核 Ch17 实际新增与相邻 residual 宽度分支；书稿由非书稿作者核准。分层抽查领域应用、综述、旧稿，定点复查安全与修订信号；移除特定动画控制的错收，补回偏好优化 SFT 对照与激活干预方向两个标准审阅项，补写内容另由非撰写者核准。来源档案及访问阻塞仍按 §5 隔离。V3、引用和空白检查通过。
