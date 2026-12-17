# Daily Research — 2023-09-01

**规范：** V3
**窗口：** 2023-08-31 ～ 2023-08-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T17:16:18+08:00

## 1. 结论

35 个家族通过独立复核，含八项重要修订；CS 首段、CV 的 New/Cross/Replace 与部分主线分类日段分别核验。Ch22、Ch31、Ch26 分别补距离封顶与重编号、使用参考选样与约束梯度、因果跟踪观测与动作权限。报告保留集成宽度和数据子集共变、LAUDNet 的设备时延反侧、以及防御性预算的实报口径。未恢复的榜页及具名原件不进入 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)，官方域 08-28～09-02 主线补检；[08-31 教学指南](https://openai.com/index/teaching-with-ai/)是产品使用资料，[Enterprise](https://openai.com/index/introducing-chatgpt-enterprise/) 08-28 窗外 | 已检查 | 现目录不是同期全量日报 |
| SRC-ANTHROPIC | [09-04 Research 回放](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research)已取，最新明确日期为 08-08；[后补 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)的带时区条目在 08-23 与 09-07 之间无本窗技术篇 | 已检查 | 限两个已恢复栏目切片，不外推到所有路径 |
| SRC-GOOGLE-AI | [Google Research 8 月博客](https://research.google/blog/2023/08/) 首页面跨 08-31～08-15；[DeepMind 论文第 9 页](https://deepmind.google/research/publications/page/9/)跨当日，WeatherBench 2 与量子计算非当前范围，RoboTAP 与 arXiv 归并 | 已检查 | 具名 RoboTAP 版本审阅另计 |
| SRC-META-AI | [Meta 08-31 技术发布](https://ai.meta.com/blog/dinov2-facet-computer-vision-fairness-evaluation/)与 [FAIR 条目](https://ai.meta.com/research/publications/facet-fairness-in-computer-vision-evaluation-benchmark/)：FACET 技术协议作标准审阅，DINOv2 许可及 dense heads 按固定仓库/发布资产深入审阅 | 已检查 | 不把后窗 arXiv 版本当同日，不把已发布当本地跑通 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen#news-and-updates) 纯文本 08-21～09-12 夹段，以及 [Qwen-VL](https://github.com/QwenLM/Qwen-VL#news-and-updates) 08-31 Int4 发布和 Base/Chat 同日实现 | 已检查 | 权重已发，窗内快照的加载依赖缺件（§4）；不混入后窗补件 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)现页、最近可定位的旧域回放为 11-07；Coder 后窗发布且有效 main 当窗空、无续页 | 受阻 | 限已查分支，缺本窗技术目录或同窗具名制品 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)到 2024-05-29 页尾；旧站仓库有效 master 当窗空、无续页；[Exposure Bias v2](https://arxiv.org/abs/2308.15321v2)确版只改单位／联系字段 | 受阻 | 旧域最近回放 12-09，缺同期技术目录或具名制品，不记不适用 |
| SRC-TENCENT-HUNYUAN | 用户明确维持暂停，本批不访问或恢复 | 受阻 | 本次明确排除的检查，不是零命中 |
| SRC-ZAI | [Research 当前页](https://www.zhipuai.cn/zh/research)无 2023 日期段；ChatGLM2 有效 main 当窗空、无续页；[团队讲稿](https://keg.cs.tsinghua.edu.cn/yuxiao/papers/slides-2023-chatglm-agent.pdf)用于区分已有模型与产品开放 | 受阻 | 缺 08-31 具名作者技术说明或历史 Research 原件；不从产品上线推断模型变更 |
| SRC-BYTEDANCE-SEED | [中文](https://seed.bytedance.com/zh/public_papers?order_desc=true&publish_year=2023&offset=0)与[英文](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)现站年筛均实读 11/11、无下一页，夹窗为 08-28 与 09-09；旧接口存档 12/11 的差额保留 | 受阻 | 当代策展结果不代替 2023 同期 AI Lab／技术博客档；仅有旧目录实际未列出的同期原件才重开 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、官方仓库有效默认分支 release/v1.5 当窗空且无续页；[厂商 08-31 公开开放公告](https://www.youtube.com/watch?v=RinbIh5NU4E)不含新增训练或模型机制 | 已检查 | 限所查分支和具名公告，现目录不是 2023-08 日档 |
| SRC-XIAOMI-MIMO | [MiMo 初代报告/作者仓库](https://github.com/XiaomiMiMo/MiMo)和[厂商资料](https://ir.mi.com/static-files/05b9d646-f806-40b8-968c-b6b76b2c6de2#page=3)为 2025 系列 | 不适用 | 无 |
| SRC-MINIMAX | 中英博客、GitHub、Agent 技术博客和官方域同日检索均未取到本窗历史原件；[厂商招股书](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=213)确认 2023 已运营 | 受阻 | 需可定位 08-31 的技术公告、固定版本制品或同期回放 |
| SRC-ARXIV | [公告与初筛](../_sources/daily-20230901/SCREENING.md)：CS 25/313，CV 50 New、15 Cross、62 Replace，DC 当日 9 项；部分专题日组、官方 API 31 条提交线索及四路 DataCite 47 个去重标题用于查漏。本次处理可见余项及五对修订确版 | 受阻 | CL/LG/AI 当窗 Cross/Replace 缺段；按原页面的真实分页链接补取仍未恢复，不能用题摘或宽榜充覆盖 |

机构详细核查和停止范围见[机构来源记录](../_sources/daily-20230901/INSTITUTIONS.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LM-Infinite v1](https://arxiv.org/abs/2308.16137v1) | 2023-08-31 | 不更新权重时分开控制可见集合与远端位置打分；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT`，[Ch22 Context Anchor](../../../../books/part-02-model/22-long-context.md#context-anchor-从-passive-sink-演进为独立状态轨道)补距离封顶和紧凑缓存槽的区别；已独立写后 |
| [BSDetector v1](https://arxiv.org/abs/2308.16175v1) | 2023-08-31 | 黑盒采样一致性和自评形成有额外成本的逐答排序信号；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 排序、概率校准与放行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Hodel / West 类比推理反证 v1](https://arxiv.org/abs/2308.16118v1) | 2023-08-31 | 字母串受控变体改变从原题成功外推的范围；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE`，[Ch8 外推检验](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从局部成功到更长组合还需要外推检验) |
| [RAFT v3](https://arxiv.org/abs/2304.06767v3) | 2023-08-31 | 重要修订：将 [v2](https://arxiv.org/abs/2304.06767v2) 附录的参考选样入正文，增加固定 K 的约束对照并改选样分组；不重复评分 | 深入完成 | 整合：`TRAIN-RLHF`，[Ch31 参考分布](../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)补候选排序与更新目标分责；已独立写后 |
| [TAPIR v2](https://arxiv.org/abs/2306.08637v2) | 2023-08-31 | 重要修订：点轨迹数据可监督独立运动模型，再条件化像素生成；[前版](https://arxiv.org/abs/2306.08637v1)，不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 的轨迹／渲染／真实闭环权限 |
| [Hanayo v1](https://arxiv.org/abs/2308.15762v1) | 2023-08-31 | 单模型交错波次和通信权衡，为流水线增加可调排程；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL`，[Ch38 Virtual Stages](../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages) |
| [FPTQ v1](https://arxiv.org/abs/2308.15987v1) | 2023-08-31 | W4A8 的离线通道均衡和逐层激活选择，修正部分负载的可行位宽范围；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 量化执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |
| [Peering Through Preferences v1](https://arxiv.org/abs/2308.15812v1) | 2023-08-31 | 标注协议和评估协议耦合，可改变同候选池下的策略相对排序；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF`，[Ch31 偏好数据](../../../../books/part-04-training-system/31-rlhf.md#preference-data-的难点不只是数量)及 [Ch66 评分与成对偏好](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rubric-与-pairwise-preference-是不同测量算子)；协议交叉点估计留日报 |
| [RoboTAP v1](https://arxiv.org/abs/2308.15975v1) | 2023-08-31 | 因果点跟踪接入独立视觉闭环，分开观察与动作；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26 几何与动作读口](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口)；补逐层逐点的因果历史，已独立写后 |
| [GREC v1](https://arxiv.org/abs/2308.16182v1) | 2023-08-31 | 对 gRefCOCO 加入可为空的框集合及基数错误验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定框集合评测，不重新采用原数据或通用 grounding 规则 |
| [MMVP v1](https://arxiv.org/abs/2308.16154v1) | 2023-08-31 | 未来关系矩阵与外观合成分责，避免仅逐帧传播；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [MerA v1](https://arxiv.org/abs/2308.15982v1) | 2023-08-31 | 按神经元对齐预训练 adapter 再合并初始化，识别同轨条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测分类任务及 adapter 不代表现代 LLM 通用 PEFT |
| [Can transformers learn the greatest common divisor? v1](https://arxiv.org/abs/2308.15594v1) | 2023-08-31 | 进制、操作数和结果人口分别改变模型能学到的 GCD 支持；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE`，[Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从局部成功到更长组合还需要外推检验) |
| [AskIt v1](https://arxiv.org/abs/2308.15645v1) | 2023-08-31 | 同一接口可选择在线模型调用或前置生成并验证程序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限编译式复用案例，不改变既有工具执行契约 |
| [Learning to Navigate from Scratch using World Models and Curiosity v1](https://arxiv.org/abs/2308.15852v1) | 2023-08-31 | 好奇探索的模拟覆盖不能外推变化环境的状态更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限实机反侧，不改变现有反馈验收规则 |
| [Qwen-VL-Chat-Int4](https://huggingface.co/Qwen/Qwen-VL-Chat-Int4/blob/9585e2a7bb123967a0a773cbed0cf803e6713532/README.md) | 2023-08-31 | 改变视觉模型部署格式，同时暴露 release artifact 与运行依赖不同步；2 + 2 + 1 = 5 | 深入完成 | 仅报告：所指确版的可装配性和测试局限 |
| [DINOv2 relicensing](https://github.com/facebookresearch/dinov2/commit/81b2b6419385a321287de91e00282ef7cbd26f94) | 2023-08-31 | 代码/模型许可与现成 dense heads 改变该模型可采用的交付资产；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本与资产范围，不是新架构 |
| [FACET 技术发布](https://ai.meta.com/blog/dinov2-facet-computer-vision-fairness-evaluation/) | 2023-08-31 | 类别与交叉分层修正视觉模型只看整体指标的盲区；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 切片与不确定性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#平均值切片与不确定性) |
| [SyViC v2](https://arxiv.org/abs/2303.17590v2) | 2023-08-31 | 重要修订：Table 7 的冻结／不冻结两行零样本值交换，使选择依据与正文冲突；[前版](https://arxiv.org/abs/2303.17590v1)，不重复评分 | 深入完成 | 仅报告：只采用有据的版间差异，不采用冲突的冻结策略结论 |
| [DREAM v3](https://arxiv.org/abs/2302.14416v3) | 2023-08-31 | 重要修订：首次在表中拆开选样与初始化达到基线的迭代投入，并增加 ImageNet-1K 对照；[前版](https://arxiv.org/abs/2302.14416v2)，不重复评分 | 深入完成 | 仅报告：限图像数据蒸馏设定，不更改语言数据选择规则 |
| [主动提问式机器人规划 v1](https://arxiv.org/html/2308.15684v1) | 2023-08-31 | 短对话可补信息，却仍可能遗漏约束并扩张目标；自判结束不应作为执行门；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26 不确定性与交回控制权](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#embodied-abstention-必须由可观测风险触发并交回控制权) |
| [ZIP v1](https://arxiv.org/abs/2308.15854v1) | 2023-08-31 | 以生成的视觉参照作属性供给，文本与重建监督负责选择性地写入冻结骨干；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部编辑取舍，不证明普适保真、免训练或净收益 |
| [DTrOCR v1](https://arxiv.org/abs/2308.15996v1) | 2023-08-31 | 同 GPT-2 对照给出直接 patch 输入可替代独立视觉编码器的 OCR 条件及中文反侧；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 多模态联合训练](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多模态联合训练) |
| [PROOFREAD v1](https://arxiv.org/html/2308.15851v1) | 2023-08-31 | 将生成知识按其对视觉回答的条件效用筛选，改变最高置信直接采纳的策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据集上的有害性过滤不等事实验证 |
| [AnoVL v1](https://arxiv.org/abs/2308.15939v1) | 2023-08-31 | 用同骨干局部 patch 读出替代重复滑窗，并拆分是否再做测试时适配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：工业异常定位的具体质量和开销取舍 |
| [ITERS v1](https://arxiv.org/abs/2308.15969v1) | 2023-08-31 | 在原奖励下有选择地修正轨迹片段，模拟对照显示惩罚强度与反馈负担依任务而异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：规则模拟反馈不改变真实偏好数据实践 |
| [多模态翻译的视觉反事实 v1](https://arxiv.org/pdf/2308.16075v1) | 2023-08-31 | 随机同域图片对照限制将多模态增益归因于配对语义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限翻译与合成噪声协议，不推出通用视觉依赖 |
| [Shatter and Gather v1](https://arxiv.org/abs/2308.15512v1) | 2023-08-31 | 在读入文字前形成可重组的视觉实体槽，文字再为多个掩码加权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：弱监督的选择对照，不把槽当实例标签 |
| [LGCL v1](https://arxiv.org/abs/2308.15827v1) | 2023-08-31 | 冻结骨干和零回放条件下，分别约束任务 prompt 与类特征的语言参照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两种 class-incremental 视觉提示的有限对照 |
| [MMC-Det v1](https://arxiv.org/abs/2308.15846v1) | 2023-08-31 | 以词到候选区域的教师权重传递配对上下文，部署不读取每张图的 caption；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch23 区域地址监督](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从长描述覆盖到区域地址监督)已覆盖训练局部对齐与下游分别验收 |
| [LAUDNet v1](https://arxiv.org/abs/2308.15949v1) | 2023-08-31 | 对候选粒度和调度联合筛选，实测展示同一稀疏选择在两块卡上延迟方向相反；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-必须联合逻辑稀疏tensor-lifetime-与硬件数据流)；不转用 CNN 的开销常数 |
| [Efficient Adaptive Ensembling v3](https://arxiv.org/abs/2206.07394v3) | 2023-08-31 | 重要修订：新增五分支和传统投票对照，定制五分支在每支训练子集也缩小的设置中反退；新增普通投票对照未见相同反退；[前版](https://arxiv.org/abs/2206.07394v2)，不重复评分 | 深入完成 | 仅报告：特定分割与训练设置，不能单独归因于集成宽度 |
| [Prom-PATE v2](https://arxiv.org/abs/2303.12247v2) | 2023-08-31 | 重要修订：新增可发布隐私预算口径，且性能对照换了学生初始化／半监督算法；[前版](https://arxiv.org/abs/2303.12247v1)，不重复评分 | 深入完成 | 仅报告：保留预算口径与配平反侧，不从图像实验扩写隐私实现 |
| [Global Magnitude Pruning v2](https://arxiv.org/abs/2209.14624v2) | 2023-08-31 | 重要修订：新增分层最低保留量的精度扫描，受测设置的精度随保留量先升后降；[前版](https://arxiv.org/abs/2209.14624v1)，不重复评分 | 深入完成 | 仅报告：受测 CNN 的掩码超参数，不作 LLM 默认值或实际稀疏执行依据 |
| [Frequency Shortcut Perspective v2](https://arxiv.org/abs/2307.09829v2) | 2023-08-31 | 重要修订：把 CNN 得到的类别频带筛选迁到 ViT-B，出现高命中同时高误报的类别；[前版](https://arxiv.org/abs/2307.09829v1)，不重复评分 | 深入完成 | 仅报告：受控输入诊断，不将条件错误外推为自然图像上的机制或模型排名 |

当前表含原 33 家族及本次追加的 CV Replace #117/#124，共 35 项（标准 21、深入 14，含 8 项重要修订）；两项已完成作者证据审阅，待主会话独立复核。[本次复核范围](../_sources/daily-20230901/SOURCE_FAMILY_ROUTING.md#报告-33-项之外的定点线索)只限这两项，[其余初筛](../_sources/daily-20230901/SCREENING.md)不冒充入池。

## 4. 证据与知识整合

首批日期原件及非作者准入反馈见[初筛记录](../_sources/daily-20230901/SCREENING.md#首批准入校准)，作者正文审阅和具体 Books 比较见[证据记录](../_sources/daily-20230901/EVIDENCE.md)。

### [LM-Infinite v1](https://arxiv.org/abs/2308.16137v1)

§3–5/Fig. 2–4：保留起始和近期 token，只对远端起始分支封顶超训练距离的相对距离，再一次归一；并不恢复被挡住的原文。合成 passkey 较原模型慢退化但仍漏取。计时有特定 32k/A100/ZeRO-3 条件，不能外推服务倍率。Ch22 具名差额是连通“位置规则”与“访问集合”两节的免重训对照，不写通用全文回读，不先改书。

### [BSDetector v1](https://arxiv.org/abs/2308.16175v1)

§3–5/Table 1–4：额外采样与自评可改善受测 QA 的正误排序，但 AUROC 不是校准概率，且更多样本并不单调变好（Table 2a 的 TriviaQA 反例）。多候选重排与单答预算不等，无净服务成本或 SLO 证据。Ch66 已区分排序/概率/门限及独立验证，并有多调用成本。

### [Hodel / West 类比推理反证 v1](https://arxiv.org/abs/2308.16118v1)

Fig. 1–2：依原协议，每变换 50 例；合成字母表和间距变动削弱多个规则任务，但删冗余/排序仍较稳。限 text-davinci-003 的字母串子任务，不反驳未重测的矩阵任务、不证训练记忆。Ch8 已有独立检查表面形式/生成规律与组合外推的要求。

### [RAFT v3](https://arxiv.org/abs/2304.06767v3)

当窗 CV #120 替换；[v2 附录 C](https://arxiv.org/pdf/2304.06767v2#page=24)已提出在排序时从 reward 扣 current/reference 的样本 log 比，不认作 v3 首现。v3 将该做法明确写入正文 Eq. 5，并在 Fig. 3／Table 6 增加固定 K=8 的参考系数对照；另把主算法从 v2 的批内取前 1/k 改为每个提示的 K 个候选取一。后续仍普通监督更新，样本 log 比不是全分布 KL，也不进 SFT 反传。只采用同起点结果中漂移与 reward 的取舍、参考前向代价以及相比 SFT 的困惑度反侧；Eq. 3–4 的记号不作为通用最优式采用。

### [TAPIR v2](https://arxiv.org/abs/2306.08637v2)

当窗 CV #98 替换；v1/v2 PDF 均核到版印。v2 新 §7/附录从点跟踪监督训练轨迹生成器与像素生成器；Fig.5 是选定可视样例，不验证预测的真实或物理合理性。Ch25 已有轨迹分工与验证边界，仅不重报旧跟踪机制。

### [Hanayo v1](https://arxiv.org/abs/2308.15762v1)

§3–5：同一逻辑模型多波次、动作列表和异步通信把部分气泡切细，更多分段增通信；弱互联的最佳波次反而较少。主对照 Chimera-wave 已去掉权重复本；不把摘要最大值当不同互联都适用。

### [FPTQ v1](https://arxiv.org/abs/2308.15987v1)

§3–4：对数用于离线求通道尺度，激活与权重反向等价变换，非在线对数算子。论文验证部分 W4A8 质量可行，MMLU 有反退，不从量化格式或离线质量推出实际加速。

### [Peering Through Preferences v1](https://arxiv.org/abs/2308.15812v1)

§3–5/T3–4/Fig.3：评分与直接排序的不一致包含并列处理。用同 Alpaca-7B 候选池、best-of-64 和固定 DaVinci-003 参照，只替换 reward model 与评估协议，对比结果有条件翻转；不是比较两个在线 RL policy。Ch31 的具名差额是监督协议 × 评测协议并列验收。

### [RoboTAP v1](https://arxiv.org/abs/2308.15975v1)

§III–IV：将离线轨迹细化改为因果逐帧并保留各层历史，再交给独立伺服器。九项实机任务有精度和误差累积的失败，不能拿点跟踪指标签发闭环成功；Ch26 的差额是明确从离线表示到因果观察的中间状态接口。

### [GREC v1](https://arxiv.org/abs/2308.16182v1)

§2–3/T2–3：同数据此前已有分割，新增的是框集合精准对齐及无目标验收。固定 top-k 天生不能为空，动态阈值也需要单独验有目标切片及泄漏控制。

### [MMVP v1](https://arxiv.org/abs/2308.16154v1)

§3–4：同样的历史外观可由最后观察帧连到各未来帧，而非逐次传播一对一光流。UCF Sports 和 KTH 的画质实验不给真实物理状态或行动权限。

### [MerA v1](https://arxiv.org/abs/2308.15982v1)

§2–4/T1–3：先对齐 adapter 神经元再合并初始化，仍需目标少样本微调。跨轨反退限定来源支持，不将两种 PLM 的分类任务当通用 PEFT 推荐。

### [Can transformers learn the greatest common divisor? v1](https://arxiv.org/abs/2308.15594v1)

§2、§4–6：分开改进制、操作数人口与结果人口；完全均匀结果不单调改善。预测因子规律不证明找到了唯一内部算法。

### [AskIt v1](https://arxiv.org/abs/2308.15645v1)

§4/T5–6：前置生成的程序运行可以快，但需要先支付编译、验证和重试。报道称的倍率不是同预算端到端请求，类型不授执行权限。

### [Learning to Navigate from Scratch using World Models and Curiosity v1](https://arxiv.org/abs/2308.15852v1)

v1 pp.3–5：在 Habitat 内变多的覆盖不保证能适应真实环境改变；较大场地中，机器人重复探索，预测未能更新移动后物体的位置。真实负例混合多种环境因素，不能认定奖励项是唯一原因。

### [Qwen-VL-Chat-Int4](https://huggingface.co/Qwen/Qwen-VL-Chat-Int4/blob/9585e2a7bb123967a0a773cbed0cf803e6713532/README.md)

末个当窗快照 `9585e2a` 的 GPTQ 配置为 4 bit、group size 128，有五个权重分片但缺同包视觉组件，后窗补件不倒授本窗可加载性；模型卡的短长度口径相减不一致，不采用性能数字。见[精确快照及代码](../_sources/daily-20230901/INSTITUTIONS.md#qwen-vl-08-31-发布与版本边界)。

### [DINOv2 relicensing](https://github.com/facebookresearch/dinov2/commit/81b2b6419385a321287de91e00282ef7cbd26f94)

补丁和发布页均表明代码和模型变更为 Apache-2.0；同日新增 dense heads，而非重训 backbone。FACET 数据另有用途限制，不能由 DINOv2 的许可推断。

### [FACET 技术发布](https://ai.meta.com/blog/dinov2-facet-computer-vision-fairness-evaluation/)

固定 backbone 比较显示角色或标注属性切片会偏离总体；来自人工感知标签，三家模型的训练并未配平，不能归因于某个数据处理或跨任务外推。未采用后窗 arXiv 稿来充当当日论文。

### [SyViC v2](https://arxiv.org/abs/2303.17590v2)

CV Replace #85，v1/v2 p.8 Table 7：第 4、5 行的 21 任务零样本均值交换，v2 表内冻结分支更低，而 §4.3 正文仍说冻结略有利。[ICCV 正式稿 Table 7](https://openaccess.thecvf.com/content/ICCV2023/papers/Cascante-Bonilla_Going_Beyond_Nouns_With_Vision__Language_Models_Using_Synthetic_ICCV_2023_paper.pdf#page=8) 延续同一冲突，不是勘误。只记录冲突，不替作者修正表或推断冻结通用效果。v2 挂出的仓库在窗前已经链接，确版占位页没有下载，公开代码历史不能证明同日放出完整资产。

### [DREAM v3](https://arxiv.org/abs/2302.14416v3)

CV Replace #76，v3 §4.3 新 Table 3 列显示：在同一 CIFAR-10 目标精度下，只改代表性匹配比只改初始化更早达到基线，两者结合更早；按该列计算不等于叙述的 `>8×`，更不等实时时间。新增 ImageNet-1K Table 6 仅一个 IPC 点，无方差或时间成本。聚类本身仍付费。

### [主动提问式机器人规划 v1](https://arxiv.org/html/2308.15684v1)

§III–V、Fig. 3–6：两类厨房任务各三次对话，部分字段被补齐，仍有无关问题、遗漏信息及擅自扩展任务，且没有运行实机。不把模型停止提问当外部确认；独立确认、状态检查和必要时移交控制是采用边界，不是已实现的实验结果。

### [ZIP v1](https://arxiv.org/abs/2308.15854v1)

§4–5 相对已有文本反演路径增加生成参照和可训练属性编码器，冻结编辑骨干不等流程免训练。域外属性的 CLIP 对齐提高而对 Asyrp 的 FID 有反退，不能从图例和相关指标推出逐图保真、同预算优势或跨域通用性。

### [DTrOCR v1](https://arxiv.org/abs/2308.15996v1)

§3 和 Table 5–7：直接视觉 patch 加语言初始化在受测英文场景文本可与独立 ViT 路径相当，受测中文略退；训练增强、真实数据和初始化仍重要。这个小型 OCR 范围内的正反条件不能签发移除通用多模态编码器。

### [PROOFREAD v1](https://arxiv.org/html/2308.15851v1)

Methodology、Tables 1–3：用冻结视觉答题器前后正确性变化标记生成知识的效用，控制纳入哪些答案投票。A-OKVQA 多选验证集优于无筛选而按最大置信取答，OKVQA 仍有更强对照。去筛选时同时改变聚合策略，不从差值推独立事实核验或净服务收益。

### [AnoVL v1](https://arxiv.org/abs/2308.15939v1)

Tables 1、3、5、7：同骨干多层局部读出减少重复滑窗；免训练分支 AUROC 和 F1Max 有不同方向，测试时学习又增加单图费用。两表的 WinCLIP PRO 不一致，不直接签发同质量加速或跨域能力。

### [ITERS v1](https://arxiv.org/abs/2308.15969v1)

§3–6：在高回报轨迹上标出反例片段，学习惩罚供后续训练。规则模拟反馈、少量种子与不同任务的最佳强度限制外推；反馈事件数不是人工时间，模拟行为变化不是安全证明。

### [多模态翻译的视觉反事实 v1](https://arxiv.org/pdf/2308.16075v1)

§5.4/Tables 8–9：保持视觉路径，推断时把配对图换成同数据集的随机图；部分设置仍好于纯文本、普通集与配对图接近，但挑战切片有分差。不把有图的增益直接解释为利用配对语义，也不反推视觉从未被使用。

### [Shatter and Gather v1](https://arxiv.org/abs/2308.15512v1)

§3、Tables 2–4：先从图像聚出多个槽，再由文字权重混合局部注意力。RefCOCO val 用同一 36 槽预算比较，实体先验槽、随机槽和固定 query 槽的 mIoU 分别为 34.76、30.15、18.16；只取最重槽为 19.54。说明候选组织与混合都影响读出，不说明槽具有稳定实例身份。训练仍消费配对图文，限受测掩码和数据人口。

### [LGCL v1](https://arxiv.org/abs/2308.15827v1)

§§3–5、Tables 1–3：在冻结 ViT 上分别用任务描述约束选中 prompt，用类别名文字特征约束分类特征。Split ImageNet-R 的 DualPrompt 从 68.13 到 69.46，遗忘指标从 4.68 到 4.20；Split CIFAR-100 的同法遗忘仅 5.16 到 5.10。无 rehearsal buffer 不等于无训练代价或不退化；不能推断任意连续域或 LLM 的遗忘界。

### [MMC-Det v1](https://arxiv.org/abs/2308.15846v1)

§III、Tables I、II、VI：训练教师以每个概念对候选框的注意力替代学生的弱图文匹配权重；推断保留类别文本嵌入而不输入逐图 caption。COCO 同 RN50-C4/COCO Base 候选框下 novel AP50 27.8 对 33.5；LVIS 同 RN50-FPN 的 rare AP 19.3 对 21.1。没有区域分离约束时，加入蒸馏的一组低于约束齐备版本，且长尾收益更小；不把全部增益归因于单个损失。

### [LAUDNet v1](https://arxiv.org/abs/2308.15949v1)

§III、§IV Table II：整块空间／通道 gating 以 gather 和 scatter 执行，预测器将访存、启动和分块调度计入选择。Faster R-CNN 的同类 ResNet-101 骨干从 141.2 到 90.7 GFLOPs 时，V100 计为 33.9 到 32.4 ms，RTX3090 却 29.8 到 36.8 ms；表是骨干延迟、不是端到端服务 SLO。保留针对设备与 batch 的质量／延迟对照和稠密回退。

### [Efficient Adaptive Ensembling v3](https://arxiv.org/abs/2206.07394v3)

对读 [v2](https://arxiv.org/pdf/2206.07394v2) §4 与 v3 §5：核心组合方式及 Tables 4–5 的原对照不是新贡献。本次新增两与五分支的反侧（CIFAR-100 96.808% 对 84.930%，另有传统投票参照）；五支时各支训练子集也更小，不能得出纯宽度因果或普遍的分支数阈值。

### [Prom-PATE v2](https://arxiv.org/abs/2303.12247v2)

对读 [v1](https://arxiv.org/pdf/2303.12247v1) §4.3/Table 4：v2 把样本相关估计与平滑后可报预算分列；首行方法自身的 1.019 与可报 1.209 不能混用。99.17% 对 v1 97.07% 还换了学生预训练与半监督训练，附录新 CIFAR-100 对照也必须用实际报告预算比。只保留防御性的预算审计与配平提醒，不当作同预算显著提升或默认保证。

### [Global Magnitude Pruning v2](https://arxiv.org/abs/2209.14624v2)

[v1 §IV-C/Table VIII](https://arxiv.org/pdf/2209.14624v1) 已有层坍塌反例：MobileNet-V2/CIFAR-10 在 98% 稀疏率下加入最低保留量，精度从 10% 恢复到 82.97%。[v2 §III-B、Algorithm 1 和附录 B/Fig. 4](https://arxiv.org/pdf/2209.14624v2#page=10) 新给 MobileNet-V1/ImageNet 的阈值扫描：图读约 0.20% 时 Top-1 为 63.7%，到 0.40% 时约 63.0%。全局幅值截点由目标稀疏率确定；每层的最低保留量另行设定，触底时把剪枝额度移到其他层，保底并非越高越好。图不证跨模型推荐值、匹配的重训成本或实测加速。[Ch49 的执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-必须联合逻辑稀疏tensor-lifetime-与硬件数据流)已经区分逻辑 mask 与物理执行；此 CNN 扫描仅报告，不改 LLM 剪枝默认。

### [Frequency Shortcut Perspective v2](https://arxiv.org/abs/2307.09829v2)

[v1 §3.2–4/Tables 2–3](https://arxiv.org/html/2307.09829v1#S3.SS2) 已用卷积模型和频域筛选测捷径；[v2 §3.2/Table 3](https://arxiv.org/html/2307.09829v2#S3.T3) 新增跨架构测试：用 ResNet18+SIN 按删频后的损失增量计算类别频图，保留指定类别的 top 5% 频点，对整份 ImageNet-10 测试集过滤后交给 ViT-B。该条件下 container ship 的 TPR/FPR 为 0.92/0.2467，wagon 的 TPR 为 0.02。保留的是上一架构选出的某些输入线索在另一架构也会诱发响应，不是权重、内部机制或全类性能迁移；Table 3 没有 ViT-B 未过滤结果，不能算其变化量。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已要求把线索干预、预处理与跨模型读数分开验收；此类条件测试仅报告，不据此重排模型或外推部署。

## 5. 缺口与下一步

- 本窗终态保留项：CL/LG/AI 当窗的主线 Cross/Replace 需要同期官方公告、邮件或含日期和组头的回放。Z.ai、MiniMax、DeepSeek、Moonshot 只凭本窗具名原件或技术日段重开对应机构；Seed 需 2023 同期档。现行分页、有效空分支和宽榜不能替历史覆盖；这些缺件不用于正面证据、不进入 Books、不支持无遗漏断言。混元按授权暂停。
- 本窗终态保留项：Jais 的 arXiv 事件已定，但缺窗前完整白皮书对照、只取得后期截断回放；CLIP 构成推理的合刊与接收页未证明同核心材料何时可公开阅读。凭有可信窗前出处的完整原文或可验证回放定点重开各自增量判断。SyViC 冻结方向只在有作者勘误或附配置的原始评测时重开，不将现有表文冲突作为方向证据。

## 6. 复核

复核者：Leibniz（前 17 项、Ch22 与 Ch31 实际段落），Hegel（第 18～33 项与 Ch26 实际段落），Codex（后两条修订、原榜与机构边界）；不复签自己执笔的材料。

结论：通过

- 前 17 项以具名 DOI、同期分栏或首方发布定日；RAFT 已修正 v2 附录与 v3 实验的归因，Ch22 不复写同一缓存机制。后一批保留 SyViC 的表文冲突、DREAM 的训练迭代口径、LAUDNet 的真实设备反侧；Ensembling 的分支数与分支数据子集不作因果分解。Peering 留同候选池与终评协议的证据，不重复书稿。
- 最后两条按 CV Replacement #117/#124 对读：幅值剪枝仅计新增阈值扫描、不是 v1 已有的层坍塌反例；频率捷径仅计 ViT-B 对被筛频率数据的反应，没未过滤 ViT 基线。三处实际书稿独立写后通过。
- 分层抽核日组边界、分支及早稿，代表排除含不变的 SegViT、Human Motion 修订、领域音效处理、窗外 RoboTAP/MMVP 修订、公开时间未证的 Jais 白皮书；不采用攻击操作或以未恢复的分页签无遗漏。V3 结构校验通过。
