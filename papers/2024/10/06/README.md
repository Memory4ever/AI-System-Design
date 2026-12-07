# Daily Research — 2024-10-06

**规范：** V3
**窗口：** 2024-10-05 ～ 2024-10-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:08:12+08:00

## 1. 结论

本窗 1 个候选家族，CogVideoX I2V LoRA 示例的预处理增量已按精确合并代码深入审阅。首个提交沿用已公开的 Diffusers 开发稿。合并前新增矩形裁剪，还改了验证帧到 PIL 的转换路径。证据适用于该示例的具体模式，不认证训练结果或运行兼容性。Books 为仅报告。arXiv 期次与注册原件交叉校验后，本窗没有常规公告。整日报已独立验收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[新闻 RSS](https://openai.com/news/rss.xml) 10-02～10-10 段、[API 变更史](https://developers.openai.com/api/docs/changelog)，核对 DevDay、Canvas 与相邻工程条目。 | 受阻 | 窗内未见独立技术发布；未取得逐日 Research 完整索引。 |
| SRC-ANTHROPIC | [News 同期回放](https://web.archive.org/web/20241005154845id_/https://www.anthropic.com/news)、[News 当前档](https://www.anthropic.com/news)及 [API 变更史](https://platform.claude.com/docs/en/release-notes/overview) 10-04～10-08 邻项。 | 受阻 | 回放最新技术项仍是 Contextual Retrieval；独立 Research 历史日档不足。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[Blog 第 9 页](https://deepmind.google/blog/page/9/)、[Google Research 2024](https://research.google/pubs/?category=2024)、[Vertex 变更史](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)和 [Gemini 变更史](https://ai.google.dev/gemini-api/docs/changelog)。 | 受阻 | 相邻 Vertex 产品日期 10-04→10-09，逐日研究索引未得；已停止的 OpenReview 身份保持停止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Movie Gen 原文](https://ai.meta.com/blog/movie-gen-media-foundation-models-generative-ai-video/)、[10 月工程目录](https://engineering.fb.com/2024/10/)与 [llama-models 工件](https://pypi.org/project/llama-models/0.0.40/#files)。 | 受阻 | Movie Gen 属前窗；0.0.40 首件落窗但 47 个非元数据文件与 0.0.39 逐件相同；缺当期 FAIR 日级完整档。 |
| SRC-QWEN | [Blog 第 6 页](https://qwenlm.github.io/page/6/)、[Qwen2-VL 72B 工件](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)以及 [AWQ 工件](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)检查 9 月下旬至 10 月邻项。 | 已检查 | 两个精确工件历史未见本窗新动作。 |
| SRC-DEEPSEEK | [API 历史](https://api-docs.deepseek.com/updates/) 09-05→12-10 与 [V2.5 工件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)。 | 已检查 | API 无窗内条目，工件相邻更新 10-08 是元数据。 |
| SRC-MOONSHOT | [Kimi 开放平台历史](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04。 | 已检查 | 09-30 浏览与文件项已归前窗，本窗无独立变更。 |
| SRC-TENCENT-HUNYUAN | 用户指定整源及已识别同身份停止。 | 受阻 | 待用户解除停止再定点恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News 第 3 页](https://www.zhipuai.cn/zh/news?page=3)、[CogVideo PR 日期查询](https://github.com/zai-org/CogVideo/pulls?q=is%3Apr+created%3A2024-10-04..2024-10-06)及 [CogVideo #389](https://github.com/zai-org/CogVideo/pull/389)。 | 受阻 | 代码事件已逐提交核定；现可用智谱研究目录仍缺当期档。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)与[论文目录](https://seed.bytedance.com/en/public_papers)两分类 2024 查询至偏移 60，默认响应与 US locale 的实际页和停止标志。 | 受阻 | US locale 恢复论文 47／52、博客 2／31；所得论文日期字段在 10-03 与 10-09 跨过本窗，缺少其余记录及早期原日目录。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与 [ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)邻近年份及现存发布版本。 | 受阻 | 现有历史索引不足以确证 2024-10-05 旧博客。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)与[首份技术正文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 可核 MiMo 初始材料是 2025 年。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/api/news?page=9&locale=en)、[中文](https://www.minimax.cn/api/news?page=9&locale=zh)目录与项目原文。 | 受阻 | 第 9 页英文无法前推至 2024-10，中文早边 2024-10-23；缺本日旧表。 |
| SRC-ARXIV | [同期公开原榜](https://web.archive.org/web/20241005090330id_/https://arxiv.org/list/cs/new)及首尾共三次同实体回放、[目标窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-04T16%3A00%3A00Z+TO+2024-10-05T15%3A59%3A59.999Z%5D&page%5Bsize%5D=5)与下批日期。 | 已检查 | 三次均为上一 Friday 4 October 原榜 490/61/376；窗口落在周末，相关边界及停止位置见来源记录。 |
| 表外：[Diffusers #9482](https://github.com/huggingface/diffusers/pull/9482) | 定点比对已公开的 I2V LoRA 原稿与 #389 首提交及最后一个代码头。 | 已检查 | 只作家族去重和判断新增，不作为本窗第二个候选。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVideoX I2V LoRA 示例的矩形裁剪与验证接口](https://github.com/zai-org/CogVideo/pull/389) | 2024-10-05 | 已公开训练示例后续实现变化，关系到样本张量几何和验证输出的类型。2 + 1 + 1 = 4 | 深入完成 | 仅报告：特定脚本的兼容边界，未改变 I2V 的长期生成建模解释。 |

## 4. 证据与知识整合

### [CogVideoX I2V LoRA 示例的矩形裁剪与验证接口](https://github.com/zai-org/CogVideo/pull/389)

官方 PR 于 UTC 10-04T16:05:45Z 开启、10-05T14:14:52Z 合并，均落北京时间 10-05。首提交 `d9e75ce` 与此前公开的 [Diffusers 开发稿](https://github.com/huggingface/diffusers/pull/9482)的训练 Python 主文件只差两个空行。[三提交补丁的第 2 与第 3 段](https://patch-diff.githubusercontent.com/raw/zai-org/CogVideo/pull/389.patch)支持这份训练脚本的本日增量。GitHub 的 5 个提交还含两个分支合并对象；合并提交 `532f246` 的该脚本与代码头 `f28708d8` 逐字节一致。[前窗核对](../../09/29/README.md)

第 2 段添加矩形几何处理，读帧后按比例 resize 至覆盖目标，再裁出指定高度和宽度，默认 center；名称为 `none` 的选项也走随机裁剪。此 merge 的 Decord 已传指定宽高。读出已等于目标尺寸时两轴裁剪余量为零，原比例读取须有另一次代码更改。第 3 段使验证以张量取帧，经 NumPy 再统一到 PIL。最早脚本已经抽取实帧首帧变量，但送入 VAE 的条件张量公式只用它的噪声形状，合并时未有具名内容能够证明条件图像改变。未运行训练或验证，Books 不写入。

## 5. 缺口与下一步

- 无尚可执行的本窗工作。
- **本窗终态保留项。** OpenAI、Anthropic、Google、Meta、智谱、Seed、百度及 MiniMax 部分原日级目录或分页不可取得。各缺项只由能证明原目录覆盖或具体技术材料身份及日期的同期原件重开。混元整源与既停 OpenReview 身份保持停止。以上不用于正面证据、Books 或无遗漏断言。[逐源原件与停止点](../_sources/daily-20241006/SOURCE_EVIDENCE.md)

## 6. 复核

复核者：/root/weekly_projects（非作者，整日报复核）。

结论：通过

核同期三份 Friday 原榜的字节与 SHA、周末日界、当日全类 0 注册与下一批首 5 条，外部覆盖缺口逐源保留。复核 #389 的实际开启、合并 UTC 字段，区分页面 5 个提交与导出 patch 的 3 段。再核拟采用的两个提交、合并树脚本与头端实体同散列、首稿与 Diffusers 前稿只差两个空行、Decord 输入尺寸与 VAE 实际读取形状。仅有静态示例变化，未发现需要改入 Books 的新长期机制。复算 Meta 版本 47 个非元数据 wheel 文件与 5 个依赖字段，皆相同。Seed 用官方站语言参数恢复了可读切片并核相邻日期，缺量仍挂原源。V3 验证、仓库测试、内部链接与 Git 差分检查通过。
