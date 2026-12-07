# Daily Research — 2024-10-26

**规范：** V3
**窗口：** 2024-10-25 ～ 2024-10-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:06:06+08:00

## 1. 结论

- 调度要把有效运行和占用状态一起算。LAMPS 在迭代中按预测的工具等待与 KV 驻留处理重排 runnable 请求，预测错误可阻挡邻居，等待者提权只缓解尾延迟。GLM-4-Voice 的公开实现说明了小首块与后续音频拼接的边界，尚未证明首响时间。
- 草稿接受与成本使用不同分母。AdaEDL 改变草稿停止，双草稿优化改变候选分布，目标验证及 residual 语义仍须保留。异步 RLHF 的速度还取决于旧策略延迟和所选目标，不能只对比 GPU 利用率。
- 评价需要分别确定所测对象。Skywork 的历史重训改了训练集合，污染检测的域交叉又会改变成员性判断。MLE-bench 更正的是人类奖牌参照数量，BRIGHT 修改了问答评分档位，并给定理／数学问答表增加一行 Qwen 检索结果，旧的 agent 试验和检索得分仍各自保留。

同期 cs 榜为 New 411、Cross 52、Replacement 279。共 95 项候选与修订，其中 72 个 exact v1、18 个旧版的重要修订、5 个机构及工程事件。证据 48 深入、47 标准。Books 1 整合、8 已有覆盖、86 仅报告。[来源原证](../_sources/daily-20241026/SOURCE_EVIDENCE.md)、[精确版本与原榜位置](../_sources/daily-20241026/PAPER_NOTES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)与 Python 上传。 | 受阻 | RSS 可见 10-23→29 夹界，未见目标技术项，完整旧研究日档未恢复。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API changes](https://platform.claude.com/docs/en/release-notes/overview)及 [PyPI](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 10-22 技术公告属前窗，未见本日 SDK 新交付，历史研究日目录缺失。 |
| SRC-GOOGLE-AI | [DeepMind 研究 p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)，Gemini／Vertex 原历史。 | 受阻 | Google Research 完整日档缺。Vertex Search 具名 10-25 版本只有日标，发布归属时区待证。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[Blog p10](https://ai.meta.com/blog/?page=10)、工程月目录、Stack/Models wheel 和具名主线版本。 | 受阻 | 核实 .45 与后到 3 个不同代码变更，前日量化报告不重计，旧目录缺。量化 HF 工件身份受限且停止。 |
| SRC-QWEN | [Qwen p6](https://qwenlm.github.io/page/6/)、Qwen2.5、Qwen2-VL 主线及现有制品历史。 | 已检查 | 所见夹界与版本路径无本窗技术增量。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、V2／Janus 两仓日期切片。 | 已检查 | 两指定主线日期切片空，已公开早 Janus 身份不重计。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[更新日志](https://platform.kimi.com/blog/posts/changelog)09-30→11-04、[作者仓](https://github.com/MoonshotAI)。 | 受阻 | 所见夹界没有新机制，旧技术日档未恢复。 |
| SRC-TENCENT-HUNYUAN | 用户停止整源与已识别同身份。 | 受阻 | 未访问。待用户明确解除对应范围才定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) p1–2、News p3、[官方 Release](https://docs.z.ai/release-notes/new-released)、GLM-4／CogVideo 主线、GLM-4-Voice 原树和公共事件。 | 受阻 | GLM-4-Voice 原发布角色可采。AutoGLM 同期入口验证停止，历史完整研究日目录缺。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、2024 类别页 0/20/40/60 与具名仓。 | 受阻 | 接口总数和实返不一致，日期切片无法复原。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者 Releases](https://github.com/PaddlePaddle/ERNIE/releases)和 release/v1.5 默认支。 | 受阻 | 真实日期条件下分支无事件，旧目录缺。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[官方仓](https://github.com/XiaomiMiMo)、首份原报告。 | 不适用 | 该源当时尚未发布。 |
| SRC-MINIMAX | [英语](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、Agent 技术页、双语 News p8–10。 | 受阻 | 旧目录未恢复，可见中文 10-23→30 相邻不支持本日技术报告。 |
| SRC-ARXIV | [同期原 cs 原榜](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new)、同期前后控制、指定类题摘、精确 v1 和必要旧新版。 | 已检查 | New 411、Cross 52、Replacement 279。按类／主题取实际材料，不按全集做审阅队列。 |
| SRC-OPENREVIEW | 只识别 arXiv 当前轮的出版角色；既有停止照旧。 | 未触发 | 已知停止及用户停源条件保留。 |
| 补检：[DataCite](https://api.datacite.org/dois) | arxiv.content 9 页注册与 OAI 1 页，定点查原榜分歧。 | 已检查 | 373 个指定类 DOI 皆可和原榜对齐。登记和 OAI datestamp 不当公告时点。 |
| 表外：[Runway](https://runway.com/changelog) | Act-One 原公告和逐步开放日志。 | 受阻 | 原公告在前窗，10-25 日标未定时区，且只有逐步交付，未作技术入选。 |
| 表外：[Skywork](https://huggingface.co/Skywork/Skywork-Reward-Gemma-2-27B-v0.2) | 已见同核时按 9/10 月原模型、数据制品历史和当前窗口正式技术稿对照。 | 已检查 | 本日仅新实验和污染对照，去重公开工件，不额外计家族。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [排序蒸馏对比术语控制与解释生成](https://arxiv.org/html/2410.18097v1) | 2024-10-25 | 排序蒸馏对比术语控制与解释生成。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [直接优化候选排序的折损和两两偏好不同](https://arxiv.org/html/2410.18127v1) | 2024-10-25 | 直接优化候选排序的折损和两两偏好不同。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [检索花费与答案反馈联合改变检索动作](https://arxiv.org/html/2410.18141v1) | 2024-10-25 | 检索花费与答案反馈联合改变检索动作。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [结构化生成中类型说明、解析和重试各付费](https://arxiv.org/html/2410.18146v1) | 2024-10-25 | 结构化生成中类型说明、解析和重试各付费。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [未来多 token 目标通过单位置表示瓶颈传递](https://arxiv.org/pdf/2410.18160v1) | 2024-10-25 | 未来多 token 目标通过单位置表示瓶颈传递。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [表格基础模型训练时只拟合可支付的局部检索](https://arxiv.org/html/2410.18164v1) | 2024-10-25 | 表格基础模型训练时只拟合可支付的局部检索。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [对比学习的正例关系可按特征门控变化](https://arxiv.org/html/2410.18200v1) | 2024-10-25 | 对比学习的正例关系可按特征门控变化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [暴露一种句法位置并不保证另一位置迁移](https://arxiv.org/html/2410.18225v1) | 2024-10-25 | 暴露一种句法位置并不保证另一位置迁移。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [多草稿最优接受与可执行选择分开算](https://arxiv.org/html/2410.18234v1) | 2024-10-25 | 多草稿最优接受与可执行选择分开算。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#接受规则为什么不能只是两个模型输出相同) |
| [多步意图调度在部分观察游戏与动作切换间折中](https://arxiv.org/html/2410.18242v1) | 2024-10-25 | 多步意图调度在部分观察游戏与动作切换间折中。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [外部调用等待的 KV 驻留计入迭代排队](https://arxiv.org/html/2410.18248v1) | 2024-10-25 | 外部调用等待的 KV 驻留计入迭代排队。3 + 2 + 2 = 7 | 深入完成 | 整合 `INFER-CONTINUOUS-BATCHING` [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md#trade-off) |
| [异步生成要对旧策略步数与目标配对](https://arxiv.org/html/2410.18252v1) | 2024-10-25 | 异步生成要对旧策略步数与目标配对。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [语言差距与事实核对资源并非同量尺](https://arxiv.org/html/2410.18270v1) | 2024-10-25 | 语言差距与事实核对资源并非同量尺。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [异形剪枝块可聚合适配器的交叠坐标](https://arxiv.org/html/2410.18287v1) | 2024-10-25 | 异形剪枝块可聚合适配器的交叠坐标。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [按整句冻结稀疏神经元可省逐 token 路由](https://arxiv.org/html/2410.18311v1) | 2024-10-25 | 按整句冻结稀疏神经元可省逐 token 路由。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [跨模态错配和生成描述分别测量](https://arxiv.org/html/2410.18325v1) | 2024-10-25 | 跨模态错配和生成描述分别测量。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [草稿熵改变何时停止而由原 target 验证](https://arxiv.org/html/2410.18351v1) | 2024-10-25 | 草稿熵改变何时停止而由原 target 验证。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标) |
| [事实核对训练把单句错误和长回答聚合分开](https://arxiv.org/html/2410.18359v1) | 2024-10-25 | 事实核对训练把单句错误和长回答聚合分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [分辨率和频带同时分阶段重分配采样](https://arxiv.org/html/2410.18410v1) | 2024-10-25 | 分辨率和频带同时分阶段重分配采样。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图语法封闭已检索子图的候选链](https://arxiv.org/html/2410.18415v1) | 2024-10-25 | 图语法封闭已检索子图的候选链。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [局部因素依赖能限制探索技能的作用集合](https://arxiv.org/html/2410.18416v1) | 2024-10-25 | 局部因素依赖能限制探索技能的作用集合。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [工具共现拓扑和回合计划分别改变合成对话](https://arxiv.org/html/2410.18447v1) | 2024-10-25 | 工具共现拓扑和回合计划分别改变合成对话。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [奖励模型筛选收益要重跑去重后的同一评测](https://arxiv.org/html/2410.18451v1) | 2024-10-25 | 奖励模型筛选收益要重跑去重后的同一评测。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#污染校正需要主动干预而不是事后猜测) |
| [防御评价依赖回答生成与概率评分口径](https://arxiv.org/html/2410.18491v1) | 2024-10-25 | 防御评价依赖回答生成与概率评分口径。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [固定预训练规模用于核验中文质量筛选](https://arxiv.org/html/2410.18505v1) | 2024-10-25 | 固定预训练规模用于核验中文质量筛选。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [masked diffusion 在预训练算力与采样预算间切换](https://arxiv.org/html/2410.18514v1) | 2024-10-25 | masked diffusion 在预训练算力与采样预算间切换。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态) |
| [跨层 KV 压缩先近似验证再选候选层对](https://arxiv.org/html/2410.18517v1) | 2024-10-25 | 跨层 KV 压缩先近似验证再选候选层对。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) |
| [排序中可解码的词面信号需跨场景复验证](https://arxiv.org/html/2410.18527v1) | 2024-10-25 | 排序中可解码的词面信号需跨场景复验证。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [轨迹反思更新长期规则和实际动作各验](https://arxiv.org/html/2410.18528v1) | 2024-10-25 | 轨迹反思更新长期规则和实际动作各验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [长上下文对齐将多种错误候选和位置覆盖分列](https://arxiv.org/html/2410.18533v1) | 2024-10-25 | 长上下文对齐将多种错误候选和位置覆盖分列。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [注意力矩阵非唯一时可投影有效部分](https://arxiv.org/html/2410.18541v1) | 2024-10-25 | 注意力矩阵非唯一时可投影有效部分。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [状态空间混合层仅按预算选择部分 attention 路径](https://arxiv.org/html/2410.18572v1) | 2024-10-25 | 状态空间混合层仅按预算选择部分 attention 路径。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [迭代蒸馏既保推理策略多样又根据学生表现重配](https://arxiv.org/html/2410.18574v1) | 2024-10-25 | 迭代蒸馏既保推理策略多样又根据学生表现重配。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [开放教师蒸馏的跨域效果与成本对照](https://arxiv.org/html/2410.18588v1) | 2024-10-25 | 开放教师蒸馏的跨域效果与成本对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [选择专用 Agent 的路由表示和真实外部任务分开验](https://arxiv.org/html/2410.18603v1) | 2024-10-25 | 选择专用 Agent 的路由表示和真实外部任务分开验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [听说任务共享干路但解码损失须按任务融合](https://arxiv.org/html/2410.18607v1) | 2024-10-25 | 听说任务共享干路但解码损失须按任务融合。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [注意力概率归一化和矩阵范数约束分开对照](https://arxiv.org/html/2410.18613v1) | 2024-10-25 | 注意力概率归一化和矩阵范数约束分开对照。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [数据归因改用去噪输出误差的参照](https://arxiv.org/html/2410.18639v1) | 2024-10-25 | 数据归因改用去噪输出误差的参照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [弱对齐模型的相对似然只提供可检验代理奖励](https://arxiv.org/html/2410.18640v1) | 2024-10-25 | 弱对齐模型的相对似然只提供可检验代理奖励。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [示范数量与独立环境和对象的覆盖并非同尺度](https://arxiv.org/html/2410.18647v1) | 2024-10-25 | 示范数量与独立环境和对象的覆盖并非同尺度。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [缺参考图时图表反馈仍须对照评价器](https://arxiv.org/html/2410.18652v1) | 2024-10-25 | 缺参考图时图表反馈仍须对照评价器。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多指标生成评价会因聚合规则改变排序](https://arxiv.org/html/2410.18653v1) | 2024-10-25 | 多指标生成评价会因聚合规则改变排序。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [从零产题的可解性和难度要独立对照](https://arxiv.org/html/2410.18693v1) | 2024-10-25 | 从零产题的可解性和难度要独立对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [插入连续 batch 要保持 KV 行身份与 mask](https://arxiv.org/html/2410.18701v1) | 2024-10-25 | 插入连续 batch 要保持 KV 行身份与 mask。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [重新定义 CFG 系数须绑定偏移成立条件](https://arxiv.org/html/2410.18737v1) | 2024-10-25 | 重新定义 CFG 系数须绑定偏移成立条件。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [位置样本发生率影响有效窗口内的重索引选择](https://arxiv.org/html/2410.18745v1) | 2024-10-25 | 位置样本发生率影响有效窗口内的重索引选择。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [反演误差可由近端点的噪声日程放大](https://arxiv.org/html/2410.18756v1) | 2024-10-25 | 反演误差可由近端点的噪声日程放大。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [任务校准用部分输入诊断标签偏差](https://arxiv.org/html/2410.18764v1) | 2024-10-25 | 任务校准用部分输入诊断标签偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [小教师既能给软标签也能挑选训练样本](https://arxiv.org/html/2410.18779v1) | 2024-10-25 | 小教师既能给软标签也能挑选训练样本。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [DDPM 收敛界可依支撑的内在维度](https://arxiv.org/html/2410.18784v1) | 2024-10-25 | DDPM 收敛界可依支撑的内在维度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [局部模型编辑成功仍须回归通用任务](https://arxiv.org/html/2410.18785v1) | 2024-10-25 | 局部模型编辑成功仍须回归通用任务。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [视觉图表生成用可核目录的代码做中介](https://arxiv.org/html/2410.18798v1) | 2024-10-25 | 视觉图表生成用可核目录的代码做中介。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [有约束扩散可用逆函数局部修正](https://arxiv.org/html/2410.18804v1) | 2024-10-25 | 有约束扩散可用逆函数局部修正。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [反转问法与多选协议信号可分离](https://arxiv.org/html/2410.18808v1) | 2024-10-25 | 反转问法与多选协议信号可分离。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [扩词表收益要同时支付嵌入适配与再训练](https://arxiv.org/html/2410.18836v1) | 2024-10-25 | 扩词表收益要同时支付嵌入适配与再训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图文歧义可作为表示分布与包含关系](https://arxiv.org/html/2410.18857v1) | 2024-10-25 | 图文歧义可作为表示分布与包含关系。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [单步文生图把偏好和生成分布变化正则分开](https://arxiv.org/html/2410.18881v1) | 2024-10-25 | 单步文生图把偏好和生成分布变化正则分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [用独立专家复核模型间评价标签不一致](https://arxiv.org/html/2410.18889v1) | 2024-10-25 | 用独立专家复核模型间评价标签不一致。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [机器人示范分段后要验证连接与启动区间](https://arxiv.org/html/2410.18907v1) | 2024-10-25 | 机器人示范分段后要验证连接与启动区间。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [答案正确率不能掩盖无效题目辨别](https://arxiv.org/html/2410.18921v1) | 2024-10-25 | 答案正确率不能掩盖无效题目辨别。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [分割中把前一轮 mask 作为可指称输入](https://arxiv.org/html/2410.18923v1) | 2024-10-25 | 分割中把前一轮 mask 作为可指称输入。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [早退前后用收缩词表减少反复评分](https://arxiv.org/html/2410.18952v1) | 2024-10-25 | 早退前后用收缩词表减少反复评分。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [无位姿输入先预测局部三维再汇聚层级语义](https://arxiv.org/html/2410.18956v1) | 2024-10-25 | 无位姿输入先预测局部三维再汇聚层级语义。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [一致性微调把方差、离散误差和推理分段拆开](https://arxiv.org/html/2410.18958v1) | 2024-10-25 | 一致性微调把方差、离散误差和推理分段拆开。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [相机位姿和未来视图作为可联合建模的 token](https://arxiv.org/html/2410.18962v1) | 2024-10-25 | 相机位姿和未来视图作为可联合建模的 token。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [观察的状态机只管台架重计划资格](https://arxiv.org/html/2410.18963v1) | 2024-10-25 | 观察的状态机只管台架重计划资格。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [训练数据污染检测可把域差异误作成员性](https://arxiv.org/html/2410.18966v1) | 2024-10-25 | 训练数据污染检测可把域差异误作成员性。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [把多视角去噪中间态投回一致 3D 约束](https://arxiv.org/html/2410.18974v1) | 2024-10-25 | 把多视角去噪中间态投回一致 3D 约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [运动生成分别检查跨模态和时序注意边](https://arxiv.org/html/2410.18977v1) | 2024-10-25 | 运动生成分别检查跨模态和时序注意边。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [弱到强蒸馏可在特定回归机制下改善固定预算](https://arxiv.org/html/2410.18837v1) | 2024-10-25 | 弱到强蒸馏可在特定回归机制下改善固定预算。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [双线性序列回归将 token 形状和样本规模一起分析](https://arxiv.org/html/2410.18858v1) | 2024-10-25 | 双线性序列回归将 token 形状和样本规模一起分析。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [一次梯度更新的学习表示谱受初始化和步幅约束](https://arxiv.org/html/2410.18938v1) | 2024-10-25 | 一次梯度更新的学习表示谱受初始化和步幅约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Transformer 逼近分析新增目标关系表示定理](https://arxiv.org/html/2305.18475v3) | 2024-10-25 | Transformer 逼近分析新增目标关系表示定理。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [梯度 sketch 新增全层选择与误差成本对照](https://arxiv.org/html/2402.03994v2) | 2024-10-25 | 梯度 sketch 新增全层选择与误差成本对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [密集感知版本扩大确定性单步的噪声与数据对照](https://arxiv.org/html/2403.06090v3) | 2024-10-25 | 密集感知版本扩大确定性单步的噪声与数据对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [缓存编码提前看见问题的收益会损失重用身份](https://arxiv.org/html/2404.15420v2) | 2024-10-25 | 缓存编码提前看见问题的收益会损失重用身份。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [扩散桥高阶数值求解新增步数与质量对照](https://arxiv.org/html/2405.15885v2) | 2024-10-25 | 扩散桥高阶数值求解新增步数与质量对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [输入归一化 bug 改写 PixOOD 指定表结果](https://arxiv.org/html/2405.19882v3) | 2024-10-25 | 输入归一化 bug 改写 PixOOD 指定表结果。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [相关性估计器修订加入未见检索集转用验证](https://arxiv.org/html/2406.05794v3) | 2024-10-25 | 相关性估计器修订加入未见检索集转用验证。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [合成长视频探针新增帧数和视觉预算对照](https://arxiv.org/html/2406.09367v2) | 2024-10-25 | 合成长视频探针新增帧数和视觉预算对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [局部奖励标签更新的证据区分轨迹是否重复](https://arxiv.org/html/2406.10445v3) | 2024-10-25 | 局部奖励标签更新的证据区分轨迹是否重复。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [音频数据重写细化筛选和分布外评价](https://arxiv.org/html/2406.19388v2) | 2024-10-25 | 音频数据重写细化筛选和分布外评价。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [规划启发式修订把近目标采样与壁钟成本配对](https://arxiv.org/html/2407.09985v2) | 2024-10-25 | 规划启发式修订把近目标采样与壁钟成本配对。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [BRIGHT 问答评价披露分档并新增 Qwen 下游行](https://arxiv.org/html/2407.12883v3) | 2024-10-25 | BRIGHT 问答评价披露分档并新增 Qwen 下游行。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [特定防御随规模的泛化依赖测试分布](https://arxiv.org/html/2407.18213v3) | 2024-10-25 | 特定防御随规模的泛化依赖测试分布。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [学习率退火拟合新增跨路径和 MoE 反证范围](https://arxiv.org/html/2408.11029v2) | 2024-10-25 | 学习率退火拟合新增跨路径和 MoE 反证范围。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [修正 MLE-bench 人类奖牌背景统计](https://arxiv.org/html/2410.07095v2) | 2024-10-25 | 修正 MLE-bench 人类奖牌背景统计。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [HumanEval-V 将代码可解析比例与通过率分列](https://arxiv.org/html/2410.12381v2) | 2024-10-25 | HumanEval-V 将代码可解析比例与通过率分列。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [可生成与极限可识别的分离证明换见证](https://arxiv.org/html/2410.13714v3) | 2024-10-25 | 可生成与极限可识别的分离证明换见证。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [单步超分修订分开微调 VAE 编码和解码的贡献](https://arxiv.org/html/2406.08177v3) | 2024-10-25 | 单步超分修订分开微调 VAE 编码和解码的贡献。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [公开参考包修正调用签名与 INT4 默认身份](https://pypi.org/project/llama-stack/0.0.45/) | 2024-10-25 | 公开参考包修正调用签名与 INT4 默认身份。2 + 2 + 1 = 5 | 深入完成 | 仅报告 |
| [评分服务的 schema 资格与结果保存分开](https://github.com/meta-llama/llama-stack/pull/296) | 2024-10-25 | 评分服务的 schema 资格与结果保存分开。2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [TGI 补全开始区分流式事件与非流响应](https://github.com/meta-llama/llama-stack/pull/295) | 2024-10-25 | TGI 补全开始区分流式事件与非流响应。2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [恢复会话先构造合法空 turns 再装载持久记录](https://github.com/meta-llama/llama-stack/pull/300) | 2024-10-25 | 恢复会话先构造合法空 turns 再装载持久记录。1 + 2 + 1 = 4 | 深入完成 | 仅报告 |
| [离散语音双向接口用小首块串接音频渲染](https://github.com/zai-org/GLM-4-Voice/tree/a4a3afece5190c531a1a9b36bc4af9774c3cfd48) | 2024-10-25 | 离散语音双向接口用小首块串接音频渲染。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [排序蒸馏对比术语控制与解释生成](https://arxiv.org/html/2410.18097v1)

[原榜 New #8](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item8)。§§2.1–2.3、3.1 和 T1–3 把文档重排序监督投给 BERT 的术语选择/控制或 GPT 的排序头及分类/解释，部署时后者不必生成解释。NAVER 长尾样本与公开集分别计，教师合成标签与完全无关负例的构造限制了外推，解释本身也不是因果证明。

### [直接优化候选排序的折损和两两偏好不同](https://arxiv.org/html/2410.18127v1)

[原榜 New #29](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item29)。§§3.1–3.3/Fig2 对整组候选用可微 sorting network 近似折损增益，§4 T2–3拆排名分数、损失和既有目标组合。该条件下目标排名的改善不代人类偏好，候选池、教师反馈与相对次序不能任意移用。

### [检索花费与答案反馈联合改变检索动作](https://arxiv.org/html/2410.18141v1)

[原榜 New #35](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item35)。§3.1–3.2、Alg1、Fig2 和 T2–4 让同一 policy 决定检索、改写 query 和回答。通过替换改写与替换 PPO 前生成器分别检查两种贡献；反馈用 EM/F1 和固定检索罚项，学习的是当时检索家族和代价，不保证可靠判断知识缺失；无目标证据的对照仍可少检索。

### [结构化生成中类型说明、解析和重试各付费](https://arxiv.org/html/2410.18146v1)

[原榜 New #37](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item37)。§§3–5 Fig4/T2 让代码类型附上语义并产成提示，模型返回后仍要解析、校验和处理错误。多标签、NER、合成数据分别比较 0 与 2 次重试。生成匹配指标与结构有效性不等外部执行成功，同一 retry 次数也不等相同模型调用成本。

### [未来多 token 目标通过单位置表示瓶颈传递](https://arxiv.org/pdf/2410.18160v1)

[原榜 New #45](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item45)。精确 PDF §§3–5/T1–3 将单一历史表示投影成供短 decoder cross-attend 的伪序列，输出学习多位置而不访问原完整历史。与 GPT baseline 的自由生成和冻结表征分类分看，FTP decoder 及投影增加参数和训练成本，不能当普通逐位多头或准确验证的 speculative decoder。

### [表格基础模型训练时只拟合可支付的局部检索](https://arxiv.org/html/2410.18164v1)

[原榜 New #47](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item47)。§3.3/Fig2 对每点准确 kNN 的各自支持上下文比实际受限共用 context，以原特征距离取近邻，§4.3检查 OpenML 训练/评测近重复。上下文算力、相关邻居和污染风险要同时记，不能授领域无关模型可比较或无需 OOD 复验。

### [对比学习的正例关系可按特征门控变化](https://arxiv.org/html/2410.18200v1)

[原榜 New #50](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item50)。§3.1–3.3/Fig2 对任意类对学习 gate，使样本在一部分特征相近而其余区分，§4 T1–2以若干 transfer 与 kNN 任务对照。类标签和 gate 条件须保，类别对内的高分并非可解释语义划分。

### [暴露一种句法位置并不保证另一位置迁移](https://arxiv.org/html/2410.18225v1)

[原榜 New #63](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item63)。§§3–5 Figs2–3 对同一预训练 RNN 分别增加 clefting 和 topicalization 的受控暴露，依据同构句的 surprisal 差检查 filler-gap 及 island 抑制。两种训练呈不同迁移，反例局限英语受控模板与该 RNN，不用概率信号替代句法因果结构或更大 Transformer 的结论。

### [多草稿最优接受与可执行选择分开算](https://arxiv.org/html/2410.18234v1)

[原榜 New #67](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item67)。§3 先选择再做接纳，在独立候选和已知目标分布下给两相同 drafter 的最优值，更多候选的解析式外推在 v1 是猜想；§4–5 T1/T2 重要性选择用成对启发并裁 LP/词表计算。A100 80GB上 OPT125M/13B 指定温度下 acceptance 与 token rate 要分账，接受率不消除额外草稿成本。 选择改变 proposal 分布再由 target 验证与纠正已覆盖，本文只补特定双草稿定理。

### [多步意图调度在部分观察游戏与动作切换间折中](https://arxiv.org/html/2410.18242v1)

[原榜 New #71](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item71)。§4.1–4.2 给障碍图的潜变量维护概率信念，并在受控迷宫把多步人类意图变成 MCTS reward bonus。§5.2–5.3及§6 Figs2–4/T1–2 分别比较步数、切换数和用户体验；已知地图、受控游戏启发式与真实人机协作不同。

### [外部调用等待的 KV 驻留计入迭代排队](https://arxiv.org/html/2410.18248v1)

[原榜 New #72](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item72)。§§3.2、4.2–4.4 Fig4/Alg1 用 pre-tool 输出和 API 时长估 GPU KV 占用随时间的面积，从保留、重算、swap 中选估计等待代价小的分支，重排 runnable 请求；多工具返回后按下一段重估，独立老化等待请求。§§5–6 指定 GPT-J 6B/Vicuna 13B、两 A100 80GB 各限 40GB，已知轨迹长度与只在 ToolBench 使用的学习预测分开。长调用被看短可拖累系统，低负载相对收益变小。 在 POD 下、当前工具重入段前加入估计 KV 驻留面积改变迭代排队及等待者提权的条件，写入和写后见 §6。

### [异步生成要对旧策略步数与目标配对](https://arxiv.org/html/2410.18252v1)

[原榜 New #74](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item74)。§3.1–3.5 Figs4–7 分开训练／生成瓶颈，比较 policy lag、参考 KL 与不同 RLHF 目标；作者测试的 online DPO 更耐部分旧轨迹，复用加多步更新也会牺牲质量。Llama3.1 8B 指令实验约 40% 壁钟改善仅是该研究设定且终点接近，须重新做 rollout/version、采样预算和质量对账。 具体已有 behavior identity、staleness 和工作量/效果分账；这里多了论文模型和算法的局部量尺。

### [语言差距与事实核对资源并非同量尺](https://arxiv.org/html/2410.18270v1)

[原榜 New #78](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item78)。§§3–5 Fig3–4、T1 把目标语言正确率、逐事实支持度和生成事实数拆开，对不同检索／核验语言路径观察 FActScore 落差。低资源共同影响维基证据和抽取核验器，分数差不能全部归因模型知识。目录缺项、不同参考页和不同长度应分报。

### [异形剪枝块可聚合适配器的交叠坐标](https://arxiv.org/html/2410.18287v1)

[原榜 New #84](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item84)。§3.1–3.2 Fig2 由公共模型剪出异形子模型，只在对应参数位汇聚 LoRA 贡献，之后可组合更大形状。§4.1–4.3 T1–2 比较剪枝、局部和聚合的阶段，保持坐标元数据；合作任务及同公共母模型不能推广到任意异构 checkpoint 或隐私保证。

### [按整句冻结稀疏神经元可省逐 token 路由](https://arxiv.org/html/2410.18311v1)

[原榜 New #95](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item95)。§§3.2、4.1–4.2以及§5 Fig5/T2 比较 prefill 直接选择与主题相似性候选，decode 复用固定子集，说明稳定性不足时为何需要另一路径。与原模型生成可能不同；作者 TITAN XP、具体模型和稀疏阈值的速度口径不能推广，长段主题切换需要重新对照。

### [跨模态错配和生成描述分别测量](https://arxiv.org/html/2410.18325v1)

[原榜 New #101](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item101)。§3.1–3.2 Figs2–3 将音画内容判定、两种跨模态错配和描述任务分开，§4 T1 用不同 Yes 偏置与准确率观察混淆，描述质量单列。可证明选定集合上的证据落差依赖任务，不能把交换素材后的诊断当任意自然视频真值。

### [草稿熵改变何时停止而由原 target 验证](https://arxiv.org/html/2410.18351v1)

[原榜 New #112](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item112)。§3 Fig2 的界在论文概率条件和辅助近似下从 draft logits 构造；以该分数停止继续起草，不替换 target rejection verifier。§4 T1/Figs3–6 分开模型尺寸比、草稿成本、采样温度和停止阈值，试验不证全模型严格等同接受概率或净吞吐。 章中已有 proposal 的动态预算、放宽判断及 target 授权分账，本文保 draft entropy 的受限适用域。

### [事实核对训练把单句错误和长回答聚合分开](https://arxiv.org/html/2410.18359v1)

[原榜 New #120](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item120)。§2/Fig2–3 将短句细粒度评估器训练和长回答诊断生成反馈分开。§3 T1–2 与§4比较已有数据、合成反馈及修订，评价器一致不能当独立真值；给错误定位可支持局部修正，不自动证明所有声明有据。

### [分辨率和频带同时分阶段重分配采样](https://arxiv.org/html/2410.18410v1)

[原榜 New #150](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item150)。§3.2–3.4 逐段上采样并修订频率条件和 cross-attention maps，§4 T1 分 SD2.1/SDXL、4倍/16倍生成与物体重叠副作用。省高频阶段的计算依赖配置，低频结构和质量分工不能由同一省步率证明。

### [图语法封闭已检索子图的候选链](https://arxiv.org/html/2410.18415v1)

[原榜 New #153](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item153)。§§2.2–2.4 和§5.1–5.3 F2/T3–4 用可遍历三元组限制生成，再保 beam 截断差异；图视野调小会损伤可达性，合法链不是题意精确或事实正确，子图查全和选择仍需独立验。

### [局部因素依赖能限制探索技能的作用集合](https://arxiv.org/html/2410.18416v1)

[原榜 New #154](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item154)。§§2.2、3.1–3.4/Fig2 估计局部状态转移的影响条件，分高层图选择及低层技能作用对象。§4 受控因子化 MDP 的技能复用和下游样本效果不证明真实因果结构全可识别，观测不全或关系变动仍需重估。

### [工具共现拓扑和回合计划分别改变合成对话](https://arxiv.org/html/2410.18447v1)

[原榜 New #167](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item167)。§§3.1–3.3 先按工具关系图采样再独立生成对话计划，原任务可执行性和 LLM 标注一致性分开。§§4–5 图采样及计划消融绑定已知工具集合与自合成样本；对话流畅或模拟调用成功不签运行时授权、实参正确和副作用。

### [奖励模型筛选收益要重跑去重后的同一评测](https://arxiv.org/html/2410.18451v1)

[原榜 New #169](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item169)。正式技术报告 §§3–4.3 T1–5，早制品并非本日首发。按来源、得分和任务范围筛 80K 偏好对，另从 Magpie Ultra 移除匹配 RewardBench 的提示所对应的偏好对，再按原超参数重训。T4 的匹配训练提示数从 5,402 降至 445，该差值表示提示检测计数变化，删除的偏好对数不据此推算。作者仍承认其它子集可能残余重叠。只保共同评估条件下所报告结果和早制品分账；排行榜第一不是所有评估分布或普遍错误归因。 已有污染的主动干预与更新后的复验原则，具体分类分数在本报告保留。

### [防御评价依赖回答生成与概率评分口径](https://arxiv.org/html/2410.18491v1)

[原榜 New #188](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item188)。§3.1–3.3 及§4 T2–3 提供中文防护评价中的生成和 perplexity 两种路径，原有标注分类与比较归一化分开。不同格式、条件和 judge 行为会改变模型排名，不证明系统整体防护，也不采任何绕过素材或复现办法。

### [固定预训练规模用于核验中文质量筛选](https://arxiv.org/html/2410.18505v1)

[原榜 New #195](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item195)。§§2.2–3.4/Fig2/T2–4 分基础清洗和质量模型，用相同 0.5B、100B token 预算对比中文语料及固定比例中英混合，质量标注/分类器又各比较。样本构成和教师标注成本仍需记录，数据集整体比较不等每个过滤因素都因果成立。

### [masked diffusion 在预训练算力与采样预算间切换](https://arxiv.org/html/2410.18514v1)

[原榜 New #199](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item199)。§3 Figs1–2 的 IsoFLOP 看验证损失，§4–6 T1/T4–5 的无监督 CFG 与条件生成分别看配对预算和采样步路，A100 40GB 单卡 AR 对照有 KV。§7 双向小题表支持特定反转对照，不能把 1.1B、限定任务与固定 NFE 的改善授予所有推理质量或更大模型。 章中已有 AR 逐 token 与掩码联合更新的算力、协议和质量分账。

### [跨层 KV 压缩先近似验证再选候选层对](https://arxiv.org/html/2410.18517v1)

[原榜 New #200](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item200)。§3.1–3.2 的层间距离优先级、末层表示保真筛查和实际共享角色分开。§5.1 Fig6 保持其他搜索步骤对照距离升／降序，另有随机与基座对照；只采相近并非一定好、校准分布内保任务验证，不能把所有不相似层当可替换。 现有深度共享段已区分层表示坐标、近似替换与 retrieval-sensitive 状态，保本次距离排序的反例证据。

### [排序中可解码的词面信号需跨场景复验证](https://arxiv.org/html/2410.18527v1)

[原榜 New #204](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item204)。§§4.1–4.3 Figs2–4/T1 用 sparse probes 的 rank/相关性安排 MSLR 与跨查询／文档分布，再做有限 Shapley 校验。可解码与相关特征存在不能认作全部重排序因果，单 RankLlama 7B 与候选 feature 组限制结论。

### [轨迹反思更新长期规则和实际动作各验](https://arxiv.org/html/2410.18528v1)

[原榜 New #205](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item205)。§2.2 Fig2 和§3 T1/T2/Fig3 分执行、反思、原则优化，用轨迹与 batch 两种反馈对照受控数据。新原则只是下一步动作建议，合成 feedback 可共同错；Webshop／Academic 同环境的多次 seed 不证明权限或真实执行成功。

### [长上下文对齐将多种错误候选和位置覆盖分列](https://arxiv.org/html/2410.18533v1)

[原榜 New #207](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item207)。§3.2 Eq2–3/Fig2 以 SimPO 派生目标聚合多个 dispreferred sample，另保 SFT 约束和合成长位置。§4 T1/Fig3 让对齐结果与只增加位置范围分见，合成长位置不是增加真实 token，证据分布和弱 evaluator 决定误差。

### [注意力矩阵非唯一时可投影有效部分](https://arxiv.org/html/2410.18541v1)

[原榜 New #213](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item213)。§§3.1–4.3 显式区分为输出零空间和保行和的约束，§5 T1–4 检查投影前后断言与有限解释。相同局部 attention 输出能来自不同权重，投影可限制等价类但不能直接宣称模型全局因果解释，维度及数值约束要带上。

### [状态空间混合层仅按预算选择部分 attention 路径](https://arxiv.org/html/2410.18572v1)

[原榜 New #225](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item225)。§§3.1–3.3分别对 query/key/value 路径做 token 选择、SWA 和训练预算项，§4 Figs1/4及 ablation 分预训练 1.3B 以下与极长测试 perplexity/retrieval。预算是训练目标与运行策略，稀疏收益既依赖受限集合也依赖真实 kernel，1M 不等自然文本长程质量或密集 attention 等价。

### [迭代蒸馏既保推理策略多样又根据学生表现重配](https://arxiv.org/html/2410.18574v1)

[原榜 New #227](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item227)。§3.1/Fig2 从不同解题表示教师采样，先筛后按学生易掌握方向调混合并重做自训练。§5 T1/Figs3–4比简单拼接、多轮与停止，数学解答标签及采样预算会改变上下轮，不能把在选中数据集某条路线较优自动推广。

### [开放教师蒸馏的跨域效果与成本对照](https://arxiv.org/html/2410.18588v1)

[原榜 New #234](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item234)。§§3–4 分 prompt、合成训练与摘要/对话评估，T1–2 对照 teacher 的 zero-shot 生成可用性和 student 推理估价；跨域未处处复制 teacher，token 计价不是所有生成协议的费用，模型规模和教师生成预算不能省略。

### [选择专用 Agent 的路由表示和真实外部任务分开验](https://arxiv.org/html/2410.18603v1)

[原榜 New #238](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item238)。§§3.2–3.3 用各专用工具角色 token 和 instruction-synthesis 让上层在候选 agent 间选择；§4 T1及消融只看测试沙箱任务和切换。任务分配不是业务权限、设备隔离或任意 Agent 接口兼容证明，不引入执行外部行为的步骤。

### [听说任务共享干路但解码损失须按任务融合](https://arxiv.org/html/2410.18607v1)

[原榜 New #240](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item240)。§§3.1–3.3/Fig2 以 SpeechT5 的共享干路对比双路线和 task fusion，§4–5 分 ASR WER、语音合成指标和语言。共同优化改了对比预算与模块，不由单语表现判定联合训练总优或实时语音无损。

### [注意力概率归一化和矩阵范数约束分开对照](https://arxiv.org/html/2410.18613v1)

[原榜 New #244](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item244)。§4.1–4.2 讨论 softmax 与权矩阵 Frobenius 范数的理论联系，在特定缩放和分布假设下探索多项式替代；§5/Fig2/T1 小 ViT 固定实验有约束／无约束对照。训练稳定、准确度与跨长度良性近似分别计，不能把现有 softmax 任意换掉。

### [数据归因改用去噪输出误差的参照](https://arxiv.org/html/2410.18639v1)

[原榜 New #258](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item258)。§3.1–3.3 从校准固定轨迹的输出度量构建扩散归因并简化大扩散调用，§4 T1–2 比不同抽样时间步和 retrain-correlated proxy。单一训练配置的分布相关性不是作品创作权或逐样本因果结论，单个归因不能决定删除责任。

### [弱对齐模型的相对似然只提供可检验代理奖励](https://arxiv.org/html/2410.18640v1)

[原榜 New #259](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item259)。§§3.1–3.2重新利用 weak-aligned/reference 间的相对倾向，§4 Figs2–3分长度可控的代理奖励、对话与更复杂评价。目标只是带前提的迁移信号，温度、reference 与 reward scaling 单验，不能把相近模型偏好当真用户目标。

### [示范数量与独立环境和对象的覆盖并非同尺度](https://arxiv.org/html/2410.18647v1)

[原榜 New #262](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item262)。§§4.1–4.3 Figs2–5 将固定总示范下的对象与环境轴分别测试，固定种类时，更多示范增益趋缓，跨对象/跨环境有限点拟合不构成普适 scaling law。§5正例仅为受控倒水和桌面摆放等，保持 trial、实物设置和变因，不泛化事故风险。

### [缺参考图时图表反馈仍须对照评价器](https://arxiv.org/html/2410.18652v1)

[原榜 New #265](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item265)。§2 Fig2 分规范结构与图像反馈路径，§3和§4区分训练集扩容和质量评估。用作者受控人工/自动对照给图表脚本的局部反馈价值，输出 code 可渲染仍需核数据、图例与规范，模型评分不代用户需求。

### [多指标生成评价会因聚合规则改变排序](https://arxiv.org/html/2410.18653v1)

[原榜 New #266](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item266)。§§3–5 固定采样策略和模型集，比较 Bradley–Terry、depth 与折叠单一指标对文本生成排序的变化。同一质量侧面或不同分母可形成冲突，偏序的综合排序也受指标选择限制，不能授全任务通用榜单。

### [从零产题的可解性和难度要独立对照](https://arxiv.org/html/2410.18693v1)

[原榜 New #284](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item284)。§2.1–2.5 Figs3–4 区分题目生成与筛难、可回答性判别和回答过滤。§3 T1 的模型/训练数据有不同先验，难度收益只能跟已核对照一起引用；奖励器过滤不证明自生题数学有效，迭代验证成本另计。

### [插入连续 batch 要保持 KV 行身份与 mask](https://arxiv.org/html/2410.18701v1)

[原榜 New #287](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item287)。机制 Fig4 和两组查询完成时间 T1–2 对照先独立 prefill 后把新请求的 KV 插入原批，调整形状和 mask 以保位置。作者对 Orca 的小规模对照区分时间和算力，预填本身仍付费，不能用查询完成倍率替代并发 P99 或全系统效率。

### [重新定义 CFG 系数须绑定偏移成立条件](https://arxiv.org/html/2410.18737v1)

[原榜 New #301](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item301)。§3.2–3.3 对受控条件分布的均值偏移从 toy 模型推出校正，§4 分 toy、一阶采样与真实扩散模型的指标；遥测质量、引导强度和采样顺序各验。复合分数的改法不是任何真实模型的边缘分布保证，也不据个别指标替代普通 CFG。

### [位置样本发生率影响有效窗口内的重索引选择](https://arxiv.org/html/2410.18745v1)

[原榜 New #305](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item305)。§§2–4 Figs1–6 和 T1–3 对照相对位置训练频度、探针和 StRing 推理中重映射位置，RULER/InfiniteBench/NIAH 是不同测量。位置分布机制受到有限实验支持，不是所有瓶颈唯一因果；只在原训练长度和已核 kernel/模型适用性下说改进。

### [反演误差可由近端点的噪声日程放大](https://arxiv.org/html/2410.18756v1)

[原榜 New #308](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item308)。§3.1–3.2 与§4 Figs3–4 定位 DDIM 反演离散误差和近端点不稳定，改 scheduler 后用重建与局部编辑对照。效果需把权重、噪声空间、步数与编辑强度固定，相机图像的保真不能外推到任意注入分支。

### [任务校准用部分输入诊断标签偏差](https://arxiv.org/html/2410.18764v1)

[原榜 New #309](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item309)。§§4–5 Figs2–3/T1 比 premise-only/hypothesis-only 相对全证据的标签倾向，以互信息形式校准已知推断任务；效果随可用替代输入和分布而变。偏差减少不等可靠知识概率或任何 token 级评分可转。

### [小教师既能给软标签也能挑选训练样本](https://arxiv.org/html/2410.18779v1)

[原榜 New #316](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item316)。§3.1–3.3 的蒸馏风险推导带样本与教师近似假设。§4–5 Fig2 和 T1 区分软目标的早训练、多样本标记与有限 teacher 阶段，按总 token 与墙钟或 FLOPs 分开比较。教师自身耗费、教师偏差和长尾覆盖不能从 faster learning 单独推出。

### [DDPM 收敛界可依支撑的内在维度](https://arxiv.org/html/2410.18784v1)

[原榜 New #318](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item318)。§§3–5 将 DDPM 写作自适应离散并比较迭代界内在维度项，原 covering-number 与 score approximation 约束随模型/误差改变。定理给条件收敛结论，不授实测推理速度或任意高维生成质量。

### [局部模型编辑成功仍须回归通用任务](https://arxiv.org/html/2410.18785v1)

[原榜 New #319](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item319)。§§3–4 Figs2–4 对六种编辑方法比较次数、base/chat 与模型规模，预期知识替换成功和通用基准会不同向。需要保持多次编辑后任务族、不变事实与宽能力三类回归，作者配对支撑风险，不证明所有权重编辑失效。

### [视觉图表生成用可核目录的代码做中介](https://arxiv.org/html/2410.18798v1)

[原榜 New #326](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item326)。§2.2/T2 与 §§3.1–3.3 Fig2 将图像、描述／代码三类输入区分，合成图问答时借程序结构来质检生成，而保模型是否真正读图的对照。公开图案、生成程序和答案可能同时偏错，代理不替代跨来源真实图测。

### [有约束扩散可用逆函数局部修正](https://arxiv.org/html/2410.18804v1)

[原榜 New #330](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item330)。§3.1–3.2 Figs2–3 对照 denoiser Jacobian 的近似及局部 Newton 方向与反传方向，§4 对 inverse problem 的变化只能和原配置相看。预训练模型适用，近似对称、活跃约束及收敛失败条件须复验，不能用少步包揽可行域。

### [反转问法与多选协议信号可分离](https://arxiv.org/html/2410.18808v1)

[原榜 New #332](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item332)。§2.2 T1 分开放问答、正反向与选择题，§3 Figs2–3/T2 参考 prompt 变化和显著性代理，部分协议给机会而非全部逆向知识出现。任务设计改变不能当模型统一学会反转，内注意力相关和外答因果不混用。

### [扩词表收益要同时支付嵌入适配与再训练](https://arxiv.org/html/2410.18836v1)

[原榜 New #344](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item344)。§3.1–3.3 和§§5–7 分别给新 token 初始化、继续预训练和多语言 fertility 等测量。乌克兰语、阿拉伯语和格鲁吉亚语固定实验的上下文压缩与生成表现是不同量尺，不能把参数和语料同时改变的结果当词表的唯一效果或热替换证据。

### [图文歧义可作为表示分布与包含关系](https://arxiv.org/html/2410.18857v1)

[原榜 New #352](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item352)。§§3.1–3.4 Figs2–3 将 CLS 均值和独立不确定 token 的 log variance、成对概率对比、包含损失拆开；§4 分零样本分类和少样本不确定提示调优。置信量要在不同任务验证，ImageNet 单一提升和遮盖受控代理不证明是真实分布不确定性。

### [单步文生图把偏好和生成分布变化正则分开](https://arxiv.org/html/2410.18881v1)

[原榜 New #363](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item363)。§§3.1–3.3 将 score/偏好目标加在单步生成器并单独限制分布偏移，§5/T1–2 的 HPS 和质量结果区分同基座对照与跨架构统计。付训练和蒸馏成本，HPS 代理不能代表人的全目标或真实图像生成吞吐。

### [用独立专家复核模型间评价标签不一致](https://arxiv.org/html/2410.18889v1)

[原榜 New #366](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item366)。§3.2 和§4 T1–2 区分模型先找标签分歧、独立专家复标及剩余基准表现变化。错误率依抽样、一致组的回查和人工定义，不能将模型同意当真标签；重新评分与改变评估对象要同时留账。

### [机器人示范分段后要验证连接与启动区间](https://arxiv.org/html/2410.18907v1)

[原榜 New #374](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item374)。§4.1–4.6/Fig2 由受控示范段组合出新轨迹，并分别验证段技能、free-space 过渡与初始化增强。仿真／实物台架须分报，动作组合成功不授权在真实场景无监护执行，也不证明所有跨任务安全。

### [答案正确率不能掩盖无效题目辨别](https://arxiv.org/html/2410.18921v1)

[原榜 New #379](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item379)。§3/Fig2 以作者生成、自检再人工核验构造 363 道错误题，§§4–5/T1–2 比有无提示和人审一致性、对照正常题。提示的恢复改善需带条件，同源生成和核分会改变样本，不能签全数学题识错率。

### [分割中把前一轮 mask 作为可指称输入](https://arxiv.org/html/2410.18923v1)

[原榜 New #380](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item380)。§4/Fig2 分联合构造多轮指称数据、mask-aware 输入与状态交接，§5 按关系从前一轮实例反馈来对照。前一 mask 可错并影响后轮，离线关系选择与真实交互的纠错及拒绝路径各验。

### [早退前后用收缩词表减少反复评分](https://arxiv.org/html/2410.18952v1)

[原榜 New #390](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item390)。§3 Figs1–2 在前 p 个退出点投影全词表，对每个生成 token 从第 p 个退出点的 logits 选前 K，后续候选层在这 K 个词表行上计算置信度与输出。§4 T1 对 CALM 同任务阈值的投影与整体时延口径，原正确 token 未入候选便不会回来，小任务下结果不能签分布等价和一般加速。

### [无位姿输入先预测局部三维再汇聚层级语义](https://arxiv.org/html/2410.18956v1)

[原榜 New #393](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item393)。§3.1–3.4/Fig2 从输入图预测 pixel-aligned point map 再做逐点聚合和语义层级表示，§4/T1 分 novel view、depth、语义。投影和多视角重建成本需计，输出一致不证明一般几何或完全未见场景语义。

### [一致性微调把方差、离散误差和推理分段拆开](https://arxiv.org/html/2410.18958v1)

[原榜 New #395](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item395)。§§4.1–4.4 将方差来源、步距及局部概率流分段各作处理，先验微调和推理 NFE 分开。§5/Fig3固定基座/步协议看受控收敛和图像指标，局部方差缩小、修正采样都不授通用精确 score 或总体加速。

### [相机位姿和未来视图作为可联合建模的 token](https://arxiv.org/html/2410.18962v1)

[原榜 New #397](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item397)。§§3.1–3.2 Figs3–4 将坐标/姿态与图像 token 区分并联合 AR 生成，§4 将相对姿态与新视图评价分开。模型预测的坐标系须对齐、序列错误仍会级联；视觉合理单帧不能当实地定位。

### [观察的状态机只管台架重计划资格](https://arxiv.org/html/2410.18963v1)

[原榜 New #398](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item398)。§§2.1–2.3 Figs2–4把 GUI 观察身份、重计划和动作执行状态分开，§3 T1 的 GAIA 按答案精确匹配，T2–3 的 OSWorld／AndroidWorld 按交互任务成功率，三者分别处理。本文只采反馈后重计划的对照与测量局限，计划可用不构成执行外部动作的授权。

### [训练数据污染检测可把域差异误作成员性](https://arxiv.org/html/2410.18966v1)

[原榜 New #401](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item401)。§§2–4 和§6各实验分 47 篇的假设归纳、受控已见／未见的三类测试及域混合；同域时若干 score 近随机，跨域高 AUC 要查域本身。Pythia 标记和预训练实例范围有限，不反证所有泄漏或任何模型均无个例记忆。 章中已将训练覆盖、成员性、行为证据和运行时泄漏拆为独立证据，本例限制风险反推。

### [把多视角去噪中间态投回一致 3D 约束](https://arxiv.org/html/2410.18974v1)

[原榜 New #406](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item406)。§4.1–4.3 分每步三维反馈、前馈模型和优化/反投影分支，§5 T1–2 分模型和重建视角条件。额外表示与重渲染付费，视角一致性不等真实物体几何或通用世界状态。

### [运动生成分别检查跨模态和时序注意边](https://arxiv.org/html/2410.18977v1)

[原榜 New #409](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item409)。§3.1–3.4 Figs2–3 区分词—运动和帧—帧的响应，§§4–5 给有限推理期编辑/注意干预及原模型结果。可支持此模型的控制分支，注意热图与局部改变不证明完整因果或任意运动可编辑。

### [弱到强蒸馏可在特定回归机制下改善固定预算](https://arxiv.org/html/2410.18837v1)

[原榜 Cross #451](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item451)。§§2–5 分 model shift/distribution shift 的高维无正则回归，刻画替代监督筛去一类弱特征时固定预算可减风险，但同类假设下不改善 asymptotic scaling；Fig2的 ResNet 窄示例与理论非同一证明，不能外推到任意两基座的蒸馏。

### [双线性序列回归将 token 形状和样本规模一起分析](https://arxiv.org/html/2410.18858v1)

[原榜 Cross #452](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item452)。理论模型和 Fig2–4 分 token 数、宽度、teacher projection 与 ridge/估计器误差，在作者高维极限给特定 message-passing 达到界；受控合成与真实模型 skip connection 仅作适用线索，不能等同其端到端学习律。

### [一次梯度更新的学习表示谱受初始化和步幅约束](https://arxiv.org/html/2410.18938v1)

[原榜 Cross #461](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item461)。§§2–5 把大 batch、两层网络一次特定尺度的大梯度步下的 learned features 映到 spiked random features，分别核协方差谱、初始二层分布和渐近 risk。结论不推广到深模型的多步训练或任意最大 LR。

### [Transformer 逼近分析新增目标关系表示定理](https://arxiv.org/html/2305.18475v3)

[原榜 Replacement #482](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item482)。[前一精确版](https://arxiv.org/html/2305.18475v2) → `2305.18475v3`。v2 已有单层单头 Jackson 型逼近率。v3 §4.2/Thm4.1 显式提出等变目标如何以成对权关系和逐点映射表示，再用谱尾条件构造 Thm4.2。可作为受限目标类的结构信号，假设是否适用于已训练语言模型要另验，不由合成逼近验证真实学习律。

### [梯度 sketch 新增全层选择与误差成本对照](https://arxiv.org/html/2402.03994v2)

[原榜 Replacement #526](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item526)。[前一精确版](https://arxiv.org/html/2402.03994v1) → `2402.03994v2`。现版 §§3–5 T1–4及附录种子新增对 layer selection、稠密投影、sketch 峰值与 runtime 的分列。对照只支持特定模型输出、子空间维度和影响代理，估出来的近似影响不是真实数据移除因果；保输入、投影与硬件成本。

### [密集感知版本扩大确定性单步的噪声与数据对照](https://arxiv.org/html/2403.06090v3)

[原榜 Replacement #543](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item543)。[前一精确版](https://arxiv.org/html/2403.06090v2) → `2403.06090v3`。v2 已有 GenPercept 单步和感知解码头，v3 §§3.1–3.6 T1–5分别给不同噪声形状、训练质量与 prior 冻结选择的成组设计，另外扩视觉任务实验。保相同起始权重、数据量、模型与损失，不能把旧单步记作新机制或用不同配置归因。

### [缓存编码提前看见问题的收益会损失重用身份](https://arxiv.org/html/2404.15420v2)

[原榜 Replacement #559](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item559)。[前一精确版](https://arxiv.org/html/2404.15420v1) → `2404.15420v2`。v1 已分离 context encoder 和 decoder，v2 §5.3 T3 新的 NQ 对照让问题参与 context 编码，Appendix B/T4另量磁盘到设备载入时间。更高 QA 结果与较低可跨题复用性分属两账，固定问题才能重用此版本编码，输入样本及 encoder 代价不能混用。

### [扩散桥高阶数值求解新增步数与质量对照](https://arxiv.org/html/2405.15885v2)

[原榜 Replacement #575](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item575)。[前一精确版](https://arxiv.org/html/2405.15885v1) → `2405.15885v2`。v2 §4.3/T6 与 AppD 给高阶解及同样桥上的 FID 与 NFE 折中。早版已有隐式桥，保固定初始分布、同间隔与模型误差边界；高阶数值式本身不保证所有强引导任务更好，也不凭 NFE 签端到端。

### [输入归一化 bug 改写 PixOOD 指定表结果](https://arxiv.org/html/2405.19882v3)

[原榜 Replacement #580](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item580)。[前一精确版](https://arxiv.org/html/2405.19882v2) → `2405.19882v3`。作者在当期 Replacement 明确原输入图归一化修正，逐读 §4/T1–2 旧新变体及新增 Table5 路面诊断。按修复后模型输入 pipeline 解释数值，局部改变仅在作者记录的像素级 OOD 基准，不能套到任意视觉检测器或错误输入。

### [相关性估计器修订加入未见检索集转用验证](https://arxiv.org/html/2406.05794v3)

[原榜 Replacement #584](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item584)。[前一精确版](https://arxiv.org/html/2406.05794v2) → `2406.05794v3`。v2 已有 RE 辅助用于拒答的实验。v3 §5.2/T7–8 新测 reranking 与 Llama3 8B 答案两个结果，底层检索器迁移和拒答阈值分开。少数未见 QA 集不能证真的无答案或泛域可靠度。

### [合成长视频探针新增帧数和视觉预算对照](https://arxiv.org/html/2406.09367v2)

[原榜 Replacement #592](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item592)。[前一精确版](https://arxiv.org/html/2406.09367v1) → `2406.09367v2`。v1 已有 VideoNIAH，v2 §6 Figs9–11/T3 分模型大小、每帧 token、帧数和时间提示。插入针命中与真实时序推理不同，须保时间比例、随机插入样本与固定视觉预算；不是新的通用长视频模型。

### [局部奖励标签更新的证据区分轨迹是否重复](https://arxiv.org/html/2406.10445v3)

[原榜 Replacement #595](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item595)。[前一精确版](https://arxiv.org/html/2406.10445v2) → `2406.10445v3`。v3 §§5.2–5.3 T1/Figs2–4 把无重叠、部分重叠和多标注的数据条件分列评估，旧 v2 已有 binary labeling 思路。受约束连续控制/旧数据与偏好标签统计不能移植成开放 LLM 在线奖励办法。

### [音频数据重写细化筛选和分布外评价](https://arxiv.org/html/2406.19388v2)

[原榜 Replacement #608](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item608)。[前一精确版](https://arxiv.org/html/2406.19388v1) → `2406.19388v2`。v2 §§3.2–4 Fig2/T1–5 补写来自转写的候选非语音切片、重写后的分布、caption 及分布外音频的对照。v1 已有生成 transformer 和重写主设定；保持原训练集、听评协议和合成 caption 的依赖，不能据人评代表通用音质。

### [规划启发式修订把近目标采样与壁钟成本配对](https://arxiv.org/html/2407.09985v2)

[原榜 Replacement #617](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item617)。[前一精确版](https://arxiv.org/html/2407.09985v1) → `2407.09985v2`。v2 §§3.2/4.1–4.2 T1–5 新分目标前／中／后状态，增加 planner-aware 数据及相同 A* 解集下的时钟。真正启发式近似与扩展节点少各验，受控迷宫、Sokoban 和滑块不保证工程任务可解或全局最优。

### [BRIGHT 问答评价披露分档并新增 Qwen 下游行](https://arxiv.org/html/2407.12883v3)

[原榜 Replacement #622](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item622)。[前一精确版](https://arxiv.org/html/2407.12883v2) → `2407.12883v3`。10-23 原榜 R645 已见 v2 检索接到问答，本日只取两处差额。附录 T46 将五项合评改成每 10 分衡量参考答案内容覆盖。该公开模板在问题和学生答案两处均显示 `{predicted_answer}`，实际送评请求未核实。Appendix D/T48 用 GPT-4o 在三项定理／数学任务中新增 Qwen 检索行，三项均略低于该表随机资料对照。T47 的 StackExchange 结果和生成器／评分者保持原样。模型、题集、评分协议与理想证据的可得性分别核验。

### [特定防御随规模的泛化依赖测试分布](https://arxiv.org/html/2407.18213v3)

[原榜 Replacement #626](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item626)。[前一精确版](https://arxiv.org/html/2407.18213v2) → `2407.18213v3`。v3 正文 §4–5 的修订新增不同任务和防御泛化的对比。只保结论侧反证，不同模型尺寸和不同防护评估场景不共用一条趋势，较大参数不天然构成稳健性承诺。公开条件、负载及报告中重复配置须分开，不记录攻击构造或操作。

### [学习率退火拟合新增跨路径和 MoE 反证范围](https://arxiv.org/html/2408.11029v2)

[原榜 Replacement #633](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item633)。[前一精确版](https://arxiv.org/html/2408.11029v1) → `2408.11029v2`。v2 Appendix C Figs23–26 新列 MoE 与不同退火模板的拟合或外推，§4.6–4.7 保再预热高点和实际曲线。早版已有累积 LR 与历史效应；只在作者损失、训练跨度、模型与读数下主张配对，不能当优化器动力学的证明。

### [修正 MLE-bench 人类奖牌背景统计](https://arxiv.org/html/2410.07095v2)

[原榜 Replacement #661](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item661)。[前一精确版](https://arxiv.org/html/2410.07095v1) → `2410.07095v2`。第2节脚注4和正文由截至 10-09 Kaggle Rankings 的两人更新成截至 10-23 Meta Kaggle 数据的九人，同时更换数据源。75 题与报告中的 Agent 奖牌表没有随这个脚注重做。人类辅助坐标可纠错但不将两个榜单合并做人机强度标定。 具体人类参考人群和模型测量应分开，榜源纠正留本报告。

### [HumanEval-V 将代码可解析比例与通过率分列](https://arxiv.org/html/2410.12381v2)

[原榜 Replacement #678](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item678)。[前一精确版](https://arxiv.org/html/2410.12381v1) → `2410.12381v2`。v2 §3–4/T2 加 19 模型各在 k=1/10 的解析成功率列，原 108 道题和主要实验延续。代码块能被解析不同于执行测试全通过，二者分母须留在评价协议里，既有文本与图像输入消融不能另算本日增量。

### [可生成与极限可识别的分离证明换见证](https://arxiv.org/html/2410.13714v3)

[原榜 Replacement #683](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item683)。[前一精确版](https://arxiv.org/html/2410.13714v2) → `2410.13714v3`。v2 Lemma11 用两个嵌套支持的有限例，v3 改为可数无穷类，共同含全体非正整数、正半轴为任意有限集，另含全支持假设。有限正观察始终可与有限正集成员相容；共同无穷支持可继续生成新元素。比较只在作者正样本信息模型，不能推现实生成器有社会或统计保证。

### [单步超分修订分开微调 VAE 编码和解码的贡献](https://arxiv.org/html/2406.08177v3)

[原榜 Replacement #732](https://web.archive.org/web/20241025020215id_/https://arxiv.org/list/cs/new#item732)。[前一精确版](https://arxiv.org/html/2406.08177v2) → `2406.08177v3`。v3 T7 给真实低质集上的 encoder/decoder 对照，T8 补 GAN 基准；v2 已有单步生成器，新边界是固定 VAE 分支微调与图像感知、纹理指标出现不同方向。不能把跨数据与便于推理的模型大小算进纯单步收益。

### [公开参考包修正调用签名与 INT4 默认身份](https://pypi.org/project/llama-stack/0.0.45/)

0.0.44→0.0.45 的两个实包对照。Stack 的 FAISS 实现接收已由调用方传入的 score_threshold，但同版 query 体没有使用阈值，仍返回按 L2 距离转换的分数，属于调用签名兼容，不能当筛选修正。另 Int4QuantizationConfig 默认从空改成 int4_weight_int8_dynamic_activation，Models 0.0.45 只有量化 SKU 名称变更。公开 wheel 的能力不包括之后才合入的 scorer 或 TGI 变更，不能证明 gated 权重首交付、速度或运行成功。

### [评分服务的 schema 资格与结果保存分开](https://github.com/meta-llama/llama-stack/pull/296)

公开合入 cb84034567c… 只对该 PR 对照实现，meta-reference score_batch 先验 dataset 的 generated_answer、expected_answer、input_query 为 string，按支持的 scoring ID 分出行级和聚合结果。批次一次要求所有行，save_results_dataset 明确 NotImplemented，动态 scorer 注册也未启用。已有本地测试代码不等实际部署通量，评分也不是外部用户或任务真值。

### [TGI 补全开始区分流式事件与非流响应](https://github.com/meta-llama/llama-stack/pull/295)

公开合入 3e1c3fdb3f…，TGI completion 原入口未实现，补普通与 streaming 分支，经实际 tokenizer 估输入长度并限制可生成剩余预算；结构化输出有单独适配和源码测试。通用 provider 并未统一支持，采样 option、响应 format 与原 tokenizer 必须逐一验证，当前只读 patch，未运行。

### [恢复会话先构造合法空 turns 再装载持久记录](https://github.com/meta-llama/llama-stack/pull/300)

公开合入 df141b6ef3…，当时 Session 读出在 JSON 组装时显式补空 turns，然后从原持久路径按请求 IDs 组装。只修 shape 与装载顺序的对应，在此不认证旧数据已迁移、跨请求隔离、持久一致性或任何运行结果。

### [离散语音双向接口用小首块串接音频渲染](https://github.com/zai-org/GLM-4-Voice/tree/a4a3afece5190c531a1a9b36bc4af9774c3cfd48)

[GH Archive public main](https://data.gharchive.org/2024-10-25-4.json.gz) 证北京时间 10-25 的公开实现身份。Whisper encoder 量化到 12.5 音频 token/s，GLM4-9B 在离散空间理解／生成，CosyVoice 派生 decoder 另收离散音频、用历史特征继续生成。原 demo 累积 10 个音频 token 触发首块，后续阈值为 20，EOS 可刷剩余音频；属代码条件，不能换算首包延迟、打断表现或 full-duplex。12 月正式论文和本窗工件交付分开。

## 5. 缺口与下一步

- **本窗终态保留项。** 保留 §2 具名机构的缺失历史目录。Google Agent Search 的逐 claim/聚合接地评分与抑制入口、Runway Act-One 的逐步开放，只凭二者日标签不能定北京时间。只有收到明确时区的同时发布、官方旧快照或原交付记录才恢复相应事件。
- 腾讯混元整源与已识别身份停用。Meta gated QAT/SpinQuant 权重历史 401，AutoGLM 同期内容遇交互验证，以及已知 OpenReview 验证入口，均在当前边界停止。只有授权恢复或材料原提供方给出可用原件，才重开对应条。这些终态保留项不用于正面证据、Books 或无遗漏断言。收到相应原件、明确公开日期或用户解除停止后，只定点重开受影响的来源行和相关判断。
- 窗外线索单独处理。BRIGHT v2 已定位 10-23 原公告，已交 [10-24 日报](../24/README.md) 定点核；GLM-4-Voice 和 AutoGLM 的技术论文晚于本窗，分别按自身公告日期处理，不能给产品预告补证。
- 候选、证据和 Books 均已取得处置，论文排除与定点重开见[论文具名关闭与重开](../_sources/daily-20241026/PAPER_NOTES.md#具名关闭与重开)和[来源原证](../_sources/daily-20241026/SOURCE_EVIDENCE.md)。

## 6. 复核

复核者：`/root/weekly_org`（非作者）
结论：通过

`/root` 已完成首批准入与代表排除校准。

`INFER-CONTINUOUS-BATCHING` Ch46 `Trade-off` 在 POD-Attention 和工具重入原段之间由作者新增一个段落。独立 `/root` 按 LAMPS v1 §§4.2–4.4 与实际邻接做 PRE 和 POST，均通过。前后 SHA256 `082a8209fefc…` → `e5f2cd272327…`，只新增本段与空行，暂存 `23e66186423e…` 保持，原重入策略与 Ch56 session 驻留职责保留。

- 独立复算当窗三份 2,191,277 B 的原榜回放同 SHA、742 个唯一身份，以及 426 条 OAI 与 896 条 DataCite 的补充角色。核 95 对候选／证据的窗口、身份、采用边界和处置，其中 72 篇 exact v1（69 New、3 Cross）和 18 个版本差分，另有 5 项工程事件。核实 BRIGHT T46/T48、Skywork T4 的提示分母、词表投影和普通 GUI 台架措辞，已定点改正。
- 复核 14 个固定源和具名按需入口的日期、分发角色与停点，回读两个包的相邻 wheel、三个精确补丁及 GLM-4-Voice 主线公开事件和原 demo。版本排除检查 R464、R467、R483、R533、R591、R651、R666、R696、R699、R707、R729 的差分或撤回证据。N56、N58、N77、N175、N190、N263、R528 仅核安全相关身份与范围，另按主题抽检 N1、N12、N27、N28、N136、C413、C423；普通排除抽检不作全榜逐项全文结论。
- 对照八项已有覆盖，确认 Ch46 的实际插入、相邻论点与 Git index。已通过 V3、正本与侧记的相对链接及锚点、173 项研究单测和两侧空白检查。
