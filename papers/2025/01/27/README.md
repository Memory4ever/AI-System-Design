# Daily Research — 2025-01-27

**规范：** V3
**窗口：** 2025-01-26 ～ 2025-01-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:38:12+08:00

## 1. 结论

本窗确认 1 个入选家族，已完成标准审阅，0 个待证据审阅、0 个 Books 改动。Qwen2.5-VL 的重点不是单纯输入更多帧：它把视频位置编码的时间轴从采样顺序改为实际时间尺度，并让视觉编码器的大部分层只在窗口内计算，保留少数全局层。前者为不同采样率下的事件定位提供可比较的时间坐标；后者减轻视觉编码成本，不限制后续 LLM 读取的视觉 token 数，也不保证端到端加速。

北京时间周日没有常规 arXiv 公告；Qwen 的作者发布落在周日。Qwen2.5-1M 和 DeepSeek Janus-Pro 的发布归到次日，不按本报告标题上的日号搬入。查询、归并和边界详见[发现记录](../_sources/daily-20250127/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) 当前入口及 [官网 RSS](https://openai.com/news/rss.xml) 的 2025 年 1 月 XML；从 1/23 Operator、CUA、System Card 至 1/30 新闻和 1/31 o3-mini，未定位本窗条目。 | 已检查 | RSS 不是全站版本史。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News 历史切片](https://www.anthropic.com/news?subjects=alignment) 的 1/23 API Citations 至 2/6 新闻、[Alignment Science](https://alignment.anthropic.com/) 2025 年 1 月两项。 | 已检查 | 迁移后的 Citations 文章日期不覆盖原发布；当前 News 不是逐日档案。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 1/22 至 2/2、[Google Research 1 月博客](https://research.google/blog/2025/01/) 全页 3 项至 1/23；[Publications](https://research.google/pubs/) 辅以近窗主题补检。 | 已检查 | 无完整按天的首公开索引；用户指定家族未查、不替代。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Meta AI Blog 第 12 页](https://ai.meta.com/blog/?page=12) 核 1/22、1/23、1/30 至 2/7 的日期切片，[Llama Models Releases](https://github.com/meta-llama/llama-models/releases) 和近窗主线补检。 | 已检查 | Blog 非严格按日排序，发布页不代表全部 FAIR 通道。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 定点核相邻的 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/) 与 [Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/)；公开字段分别为北京时间 1/26 和 1/27，入选前者 1 个家族。 | 已检查 | 公告与各仓工件的创建、可见、权重到齐是不同事件。 |
| SRC-DEEPSEEK | [R1 作者公告](https://deepseek.com/en/news/deepseek-r1/) 和 [API 日志](https://api-docs.deepseek.com/updates/) 核 1/20 至下一日志项 3/24；[Janus 作者仓](https://github.com/deepseek-ai/Janus#news) 及用来对照的首个工件，核清 Janus-Pro 1/26 占位与 1/27 发布。 | 已检查 | 不据日志和下载量判定 App 当日开关或功能首发；限明确原件。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 读到 2/17 与 2024/09/02 相邻；定点核 [Kimi k1.5 作者仓](https://github.com/MoonshotAI/Kimi-k1.5)、[v1](https://arxiv.org/abs/2501.12599v1) 和 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.12599) 的窗前身份。 | 已检查 | 该博客不穷尽产品更新；日期限定的仓库 API 未取得可用返回。 |
| SRC-TENCENT-HUNYUAN | 用户排除整个来源，没有访问或使用替代入口。 | 不适用 | 用户限定范围，不推断该源无公开。 |
| SRC-ZAI | [官网 Research](https://www.zhipuai.cn/zh/research) 当前可见首批至 2025/12/09；定点回查 [CogAgent 作者仓](https://github.com/zai-org/CogAgent) 2024 年 12 月发布与 [官方发布索引](https://docs.z.ai/release-notes/new-released)，并做近窗补检。 | 已检查 | 未恢复官网完整的 2025 年 1 月索引；不从当前目录倒推。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 可见首屏；核 [Seed1.5 模型目录](https://seed.bytedance.com/en/seed_model_portfolio) 1/22 和 [Seed Edge](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program) 1/23，并补检 1/25–27。 | 已检查 | 当前论文目录未显示目标月切片；依日期锚与近窗官方补检。 |
| SRC-BAIDU-ERNIE | [技术入口](https://ernie.baidu.com/blog/zh/)、[研究当前目录](https://ernie.baidu.com/zh/research/) 首批至 2025/06/30、[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)、[千帆公开模型列表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/om5aq2brc) 日期锚及近窗主题补检。 | 已检查 | 目标月技术目录未恢复，千帆历史模型动态页超时；未发现需要该页确认的具体当窗候选。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[首代作者仓](https://github.com/XiaomiMiMo/MiMo) 与 [首代技术报告](https://arxiv.org/abs/2505.07608v1) 对应的公开研究批次晚于目标窗。 | 不适用 | 来源家族尚未开始公开发布。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog)、[Agent 技术页](https://agent.minimax.io/docs/techblog) 可见片段；定点核 [S2V-01](https://www.minimax.cn/news/s2v-01%E5%8F%91%E5%B8%83) 1/10、[MiniMax-01](https://huggingface.co/blog/MiniMax-AI/minimax01) 1/15、[Director](https://www.minimax.io/news/01-director) 3/3。 | 已检查 | 公开索引非全量历史产品变更日志。 |
| SRC-ARXIV | [周日快照](https://web.archive.org/web/20250126120409id_/https://arxiv.org/list/cs/new) 停在 1/24，[周一快照](https://web.archive.org/web/20250127115059id_/https://arxiv.org/list/cs/new) 切到 1/27；[DataCite](https://api.datacite.org/dois) 本窗登记为 0、次日正控有返回，与历史公告时制一致。 | 已检查 | 无当窗常规公告；不覆盖作者预稿发布、独立工件或特殊公告。 |
| 表外：[Hugging Face Open-R1](https://github.com/huggingface/open-r1) | 由定点补检触发；核 [公开讨论 #36](https://github.com/huggingface/open-r1/discussions/36) 北京时间 1/26 的发帖与回帖，并对照窗前的早期工件及 [作者博客](https://huggingface.co/blog/open-r1) 1/28。 | 已检查 | 仅判定具名讨论不是新机制/结果；当日仓库时间过滤未取得可用返回，不断言零提交。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen2.5 VL! Qwen2.5 VL! Qwen2.5 VL!](https://qwenlm.github.io/blog/qwen2.5-vl/) | 2025-01-26 | 在原生动态分辨率基础上，用实际时间尺度解释跨帧位置，用局部为主、少量全局层的 ViT 降低高分辨率编码的全局计算比例；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Qwen2.5 VL! Qwen2.5 VL! Qwen2.5 VL!](https://qwenlm.github.io/blog/qwen2.5-vl/)

**机制。** [Qwen2-VL v1 §2.1](https://arxiv.org/html/2409.12191v1#S2) 已按图像分辨率分配视觉 token，并用三轴 M-RoPE 表示时间、高度和宽度；训练使用固定的 2 FPS，视频时间 ID 随时间单元顺序前进。在固定采样下，序号就能间接表示时间；采样率改变后，同样相隔 1 秒的事件却可能相差不同数量的时间单元。Qwen2.5-VL 首发的 [Model Updates](https://qwenlm.github.io/blog/qwen2.5-vl/#model-updates) 把可变 FPS 训练与按实际时间尺度构造 mRoPE 时间 ID 配套，使位置差不再只解释为采样步数。它不补回被跳过的帧，也不自动保住所有长视频事件。公告同时说明框、点使用图像尺寸尺度而非通用归一化坐标；这不等于任意预处理后的输出天然对应原传感器像素，消费者仍要核对图像和坐标变换。

**计算取舍。** 视觉编码器仍让不同分辨率的图像产生可变长度；大部分 ViT 层在不超过 `8×8` 的空间窗口内计算，边界小窗口不填到整窗，另保留 4 层全注意力。给定视觉序列长度 `N` 与每窗 token 上限 `w`，窗口层成对交互的量级随 `N·w` 增长，而全局层仍有 `N²` 项；这是拓扑推论，不是测速。局部层不直接跨窗口，保留全局层让远距离区域仍可交换信息，同时也留下高分辨率的二次成本。局部化不等于删掉视觉 token，解码器前缀、KV 和视频采样成本仍要另算。

**证据边界。** 采用首发 [Performance 的 72B 对比图](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen2.5-VL/qwen2.5vl-tab1.jpg) 和事件片段示例：作者列出 VideoMME、文档读取与时间定位等任务，VideoMME 较前代同规模对照 Qwen2-VL 72B 上升，DocVQA 基本持平；示例只证明作者展示了秒级区间格式，不代表秒级误差保证。首发图未提供受控的同视频、同帧/视觉 token 预算、同训练数据、只改时间轴或窗口层的对照；具体 evaluator 配置、指标所用帧率/分辨率、硬件、精度、batch、concurrency 与 SLO 为 `Not Disclosed`（首发评测图及说明）。不把整包模型指标归因给单模块、不推定收益显著或达到生产吞吐，不将截图定位/输出格式视为闭环动作的可靠性证明。2 月 [技术报告 v1](https://arxiv.org/abs/2502.13923v1) 只作事件去重，不将后续评测回填到本日。

**Books 处置：仅报告。** [MULTIMODAL-REPRESENTATION / Ch23 的时间、空间与 provenance](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) 已将采集时间、到达时间、交付时间、帧间隔及空间变换分开，并说明时间戳不能代替缺失观测。这次公告给出可复用的模型设计实例，但不足以新增一个受控的“改用物理时间轴或局部 ViT 后，在同预算下取得净收益”的长期结论。保留该次发布与实证边界，不修改 Books。

## 5. 缺口与下一步

- **可执行：** 无待审候选；Books 无写后复核项。按 §2 所列历史覆盖边界关闭本窗。
- **本窗终态保留项：** §2 中未恢复的机构日期索引、不可用的辅助提交查询与用户排除范围，不用于正面证据、Books 或无遗漏断言。若取得具体当窗官方条目或日期索引，仅对所涉身份定点重开；不重开用户排除的来源和家族。
- **证据限制：** 只有具名候选取得同数据、同帧和视觉 token 预算的时间轴/窗口隔离消融，或者同质量目标下的端到端成本证据，才重开对应的归因或系统判断；不以现有对比图支撑该结论。非日期型历史索引、辅助提交查询和用户排除项的覆盖边界见 §2；不据此声称无遗漏。

窗外线索（不阻塞本窗）：北京时间 1/27 的 [Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/) 和 [Janus-Pro](https://github.com/deepseek-ai/Janus#news) 交 2025-01-28 Daily 从作者发布独立判断；后者不能以较晚 arXiv 提交日期替代作者发布。

## 6. 复核

复核者：独立复核（主智能体，非报告作者）

结论：通过

核对作者发布字段、首发模型更新和作者对比图；时间坐标与窗口结构的解释没有外推到端到端吞吐、时间误差或单机制归因。抽核相邻 arXiv 公告、Janus-Pro 占位仓、Qwen2.5-1M 日期和 Open-R1 具名讨论，不用当前索引的空结果推断历史全量覆盖。Ch23 已覆盖时间尺度与缺失观测的边界，6 分标准审阅不触发 Books 改写。
