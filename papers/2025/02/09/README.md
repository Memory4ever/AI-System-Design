# Daily Research — 2025-02-09

**规范：** V3
**窗口：** 2025-02-08 ～ 2025-02-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:23:00+08:00

## 1. 结论

北京时间周六没有 arXiv 常规公告批次，但不等于没有技术发布。本窗收录 2 个独立家族，均已完成关闭判断，均仅报告：R1-Vision 把文本教师的推理接到多模态冷启动数据，不证明训练后的视觉能力；Video Depth Anything 将 CUDA autocast 变为默认执行路径，但为末端卷积保留 FP32，并提供全局 FP32 回退，不证明质量等价或端到端收益。Books 无改动。Meta 的同窗 PyPI 包与 PARTNR 安装文档更新已识别并排除，不当作新论文或新评价机制。

## 2. 来源覆盖

入口、时间换算、精确版本及排除依据见[本日原始来源记录](../_sources/daily-20250209/SOURCES.md)。仅检查项目主线、日报到期来源和本窗具名信号；不检查 Weekly 来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research / 新闻研究索引](https://openai.com/news/research/)及 [ChatGPT 发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)；日期切片复核 o3-mini 摘要展示及巴黎峰会公告，均未形成当窗技术候选 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及定点新闻检索，按发布日期而非比赛日核查 2 月 8 日 CCDC 与邻近研究发布；未见当窗正文 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind 论文目录第 3 页](https://deepmind.google/research/publications/page/3/)覆盖 2 月 6～11 日节点；[Google Research Publications](https://research.google/pubs/)作日期、主题定点补查，Gemini 2.0 发布在窗外；遵守用户指定的单一家族排除 | 已检查 | 无 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)定位 FAIR 当周发布，复核 PARTNR、Audiobox Aesthetics、语言技术与语音转录；单独识别当窗 PyPI、代码与文档事件，未入选 | 已检查 | 无 |
| SRC-QWEN | [官方 Blog 第 4 页](https://qwenlm.github.io/blog/page/4/)和 [Qwen2.5-VL 仓库日期切片](https://github.com/QwenLM/Qwen2.5-VL/commits/main/?since=2025-02-07&until=2025-02-09)；Docker/README 变更在北京时间 2 月 7 日，未发现当窗官方模型发布 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方公告与 API 更新](https://api-docs.deepseek.com/updates/)及 [R1 仓库日期切片](https://github.com/deepseek-ai/DeepSeek-R1/commits/main/?since=2025-02-07&until=2025-02-09)；只见既有促销截止线索、README 排版及 issue 管理工作流，无系统增量 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi 官方 Blog](https://platform.kimi.com/blog)及 [Kimi k1.5 仓库日期切片](https://github.com/MoonshotAI/Kimi-k1.5/commits/?since=2025-02-07&until=2025-02-09)，未发现当窗新长上下文／模型／Agent 机制 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停该来源及其关联材料；保留到期清单项，未访问、补搜或镜像恢复 | 受阻 | 用户授权范围不包含该来源 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)未恢复当日旧目录；[GLM-4 具名仓库日期切片](https://github.com/zai-org/GLM-4/commits/?since=2025-02-07&until=2025-02-09)无当窗提交，但不能替代 Research 发布史 | 受阻 | 缺 2025-02-08 旧 Research 列表或当日作者发布目录 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及 Video Depth Anything 精确变更，1 项合格工程发布，不重复计算原论文 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [文心技术 Blog](https://ernie.baidu.com/blog/zh/)及 [ERNIE 具名仓库日期切片](https://github.com/PaddlePaddle/ERNIE/commits/?since=2025-02-07&until=2025-02-09)，未见当窗训练、推理或模型研究 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo)的首个公开推理模型里程碑为 2025-04-26，早期窗口尚无此 MiMo 研究系列 | 不适用 | 无 |
| SRC-MINIMAX | [技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)与 [MiniMax-01 仓库日期切片](https://github.com/MiniMax-AI/MiniMax-01/commits/?since=2025-02-07&until=2025-02-09)，首发与当窗区分，未见新机制 | 已检查 | 无 |
| SRC-ARXIV | [2025 年官方公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、[历史 CS 总表](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0)及 [cs.CL 历史榜](https://web.archive.org/web/20250207123318id_/https://arxiv.org/list/cs.CL/new)核对本窗公告切面：无常规批次，不以提交时间或前一榜填充 | 已检查 | 无 |
| 表外：[R1-Vision 作者项目](https://github.com/yuyq96/R1-Vision) | 通过有界日期／主题补检发现，回到作者精确版本与 Hugging Face 首发数据历史，1 项当窗 artifact | 已检查 | 无 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2025-02-08) | 周六请求回落到 2 月 7 日索引，仅用来交叉识别日期口径；其他定点检索按本日来源记录停止，均不作正面证据 | 已检查 | 无 |

本窗无合格的会议批次、评测规则或注册表按需版本触发；仅定点检查已出现的作者仓库、数据托管和发行包证据。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [R1-Vision: Let's first take a look at the image — 冷启动数据首发](https://github.com/yuyq96/R1-Vision/blob/66da7195a6dcf0f6dbc1741951602c35c7b0258d/README.md) | 2025-02-08 | 文本教师不能读像素；该版本把图像描述变成教师侧条件，并发布视觉任务和文本渲染的监督数据，让冷启动语料可在不更换教师的条件下构造；1 + 2 + 1 = 4 | 已关闭 | 仅报告：发布的是数据，不是蒸馏效果 |
| [Video Depth Anything — autocast inference (#23)](https://github.com/DepthAnything/Video-Depth-Anything/commit/dc0f951d630e821c7e0d9c839ce0ffd311c52c6b) | 2025-02-08 | 既有视频深度模型默认走 CUDA autocast；输出头保留局部 FP32，同时提供 FP32 回退，部署时不必在全程低精度和全程 FP32 之间二选一；1 + 1 + 2 = 4 | 已关闭 | 仅报告：单模型的精度路径，不构成经过质量验收的通用方案 |

## 4. 证据与知识整合

### [R1-Vision: Let's first take a look at the image — 冷启动数据首发](https://github.com/yuyq96/R1-Vision/blob/66da7195a6dcf0f6dbc1741951602c35c7b0258d/README.md)

作者当日 README 的 `News` 界定为初版冷启动数据：GPT-4o-mini 负责图像描述与排版，DeepSeek-R1-Distill-Qwen-32B 产生推理监督。`Stage1` 的 `Caption-Prefixing` 将图像的文本转述交给教师；`Text Rendering` 则把原来只有文本的问题排版成图像。作者托管页中 [Rendered-Stratos-17k 首次数据上传](https://huggingface.co/datasets/yuyq96/R1-Vision-Rendered-Stratos-17k/commit/2612596e38d304bc2c80832b37b9c2a1b8e7371d)与 [AI2D 首次数据上传](https://huggingface.co/datasets/yuyq96/R1-Vision-AI2D/commit/1df3d0071414298f874af30e64794ee9f9389eb9)均落在北京时间 2 月 8 日。输入桥接不等于教师看到了图像；描述丢失的细节也不会从教师轨迹重新出现。`Performance` 和 `Stage2: RL` 当时都是 TODO，因此不声称学生学到了视觉 grounding、跨模态一致性或 RL 收益。归属 `TRAIN-DATA`（Ch27，[Synthetic data](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)）；这是可检查的数据变换实例，不改变对训练监督有效性的现有判断。

### [Video Depth Anything — autocast inference (#23)](https://github.com/DepthAnything/Video-Depth-Anything/commit/dc0f951d630e821c7e0d9c839ce0ffd311c52c6b)

作者已在 1 月公开[原论文与项目](https://seed.bytedance.com/en/public_papers/video-depth-anything-consistent-depth-estimation-for-super-long-videos)；本次只采用 2 月 8 日变更。`video_depth.py` 将模型 forward 放入受 `--fp32` 控制的 autocast 区域，输出按输入 dtype 转换后再做外部 resize。`dpt_temporal.py` 在 `output_conv2` 处显式关闭 CUDA autocast、转换输入为 FP32，再还原先前 dtype；这不是所有算子一律 FP16，也不是新量化模型。公开材料没有证明为何这个卷积需要 FP32、深度及时间一致性是否等价、或在端到端请求和 SLO 下是否受益；不采用 README 的单配置性能数字。归属 `INFER-TENSORRT-LLM`（Ch49，[低精度执行的回归边界](../../../../books/part-05-inference-system/49-tensorrt-llm.md#lowering-与低精度执行都需要可回归的-commit-boundary)）；此处归属的是执行精度问题，不表示该项目使用 TensorRT-LLM。

## 5. 缺口与下一步

无尚可继续执行的当窗工作。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言：

- 腾讯混元及关联材料按用户授权暂停；不访问、不补检，只有用户明确恢复该来源时才定点重开。
- [智谱 Research](https://www.zhipuai.cn/zh/research)的当日历史目录无法从当前目录、API 发布说明或具名仓库恢复。只有原发布目录的当日快照或带北京时间可归属日期的作者发布原件可用于定点重开；仓库无提交不等于机构研究零命中。

冷启动学生效果和视频深度的等质量执行比较，是上述两项技术的证据限界，不是本窗已公开但缺失的必要材料。若后续真正发布，对对应新事件重开，不追填本窗。

## 6. 复核

复核者：主智能体（独立于本日作者）
结论：通过

复核全部 2 项：对照首版作者说明和数据上传记录，确认 R1-Vision 的发布对象是冷启动语料；对照 #23 合并补丁，确认默认 autocast 与末端卷积的 FP32 边界。不把两项 artifact 外推为模型质量或服务成绩，核对 Ch27、Ch49 后均仅留日报。分层复查 arXiv 停更日程、Meta 的独立包与旧论文身份、DeepSeek/VL 目录边界；这些是具名抽查而非全目录重读。混元未恢复，智谱缺当日原目录，不将限制写成零命中。V3 结构校验与 `git diff --check` 通过。
