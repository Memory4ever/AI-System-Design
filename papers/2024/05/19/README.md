# Daily Research — 2024-05-19

**规范：** V3
**窗口：** 2024-05-18 ～ 2024-05-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:42:12+08:00

## 1. 结论

本窗保留一个工程家族，完成一项深入审阅。Llama Recipes 0.0.2 的 wheel 让默认训练路径消费拼接后的固定长度块，也保留分桶 padding 路径。对照实际包内代码和小输入，切块器只在缓冲长度严格大于块长时输出，末尾恰好一个完整块也不会送入训练。当天另有 Chatbot 示例分支的输入字段大小写更正，公开时间晚于 wheel，两个事件各有证据边界。均作版本事实留报告。

本窗三次 arXiv 实际回放均沿用前一天的 Friday 公告，共 550 个独立 ID。DataCite 日块无登记，OAI 的一条更新时间属于既有论文；未把它们计为 Saturday 新公告。外部来源的保留范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API changelog](https://developers.openai.com/api/docs/changelog)、[PyPI 公共包](https://pypi.org/pypi/openai/json)，限定本日 UTC；Research 带尾斜线及不带尾斜线的 CDX 05-17～19。 | 受阻 | 无 SDK 新文件。Research CDX 无历史回放，现代门户不能复原当日目录；具名 Reddit 公告只述合作范围，未提供新技术机制。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[近邻 News 05-17T01:49Z 回放](https://web.archive.org/web/20240517014920id_/https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)、[SDK](https://pypi.org/pypi/anthropic/json)；原 Research/News CDX 05-17～19。 | 受阻 | SDK 无本日新文件，已具名 v0.26.0 的 Beta 工具接口早于本窗。Research 当日原目录未恢复，近邻回放不补该缺口。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)～p5、[Blog p9](https://deepmind.google/blog/page/9/)～p10、[Google Research 2024](https://research.google/pubs/?category=2024)与[五月 Blog](https://research.google/blog/2024/05/)，另查 [Gemini API](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)和 Gemini Python 包。 | 受阻 | 无本窗 SDK 文件。当期的具名 DP 合成分类原件在窗前已可见；当日完整 Research 日录未恢复。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[Blog p13](https://ai.meta.com/blog/?page=13)～p14、[工程 05 月索引](https://engineering.fb.com/2024/05/)、Llama3 和 Cookbook 目标 Git 切片，精确 [PyPI wheel](https://pypi.org/pypi/llama-recipes/0.0.2/json) 与 [公开小时档](https://data.gharchive.org/2024-05-17-21.json.gz)。 | 受阻 | 可确定 wheel 与两种 Git 事件，FAIR 研究网站当日独立历史目录仍缺。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 的 05-11 Qwen-Max 至 06-06 1M 上下文，p8 早侧及 [Qwen1.5 迁移仓](https://github.com/QwenLM/Qwen1.5) 目标时段。 | 已检查 | 源博客的这段无当日首发。当前迁移仓的空可见提交不扩大为所有历史分支结论。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/)最早 05-17 条，[DeepSeek-V2 Git 日期片](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-05-17&until=2024-05-19)，HF [Lite](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite/commits/main)与 [Lite-Chat](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat/commits/main)，定点区分公开仓与早对象。 | 已检查 | 05-18 HF 缓存有旧模型页面，不独立构成新 release。本窗两个已知主分支近邻都在 BJT 05-17，所查变更无当日新模型。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[日志](https://platform.kimi.com/blog/posts/changelog)、[MoonshotAI](https://github.com/MoonshotAI)、[近邻品牌站 05-19T10:25Z 回放](https://web.archive.org/web/20240519102518id_/https://www.moonshot.cn/) 类比 05-17 同 digest，检索停止在 05-17～19。 | 受阻 | 早期主页是脚本壳，现代 Kimi 日志不提供当日日录。 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停的整组来源和已识别同身份，维持访问停点。 | 受阻 | 用户明确恢复对应范围或提供可处理的精确原件时定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p4](https://www.zhipuai.cn/zh/news?page=4)、[发布说明](https://docs.z.ai/release-notes/new-released)，GLM-4/CogVideo/CogVLM 目标时段。 | 受阻 | 同站 Research CDX 05-17～19 无历史原目录；当前发布说明和仓库局部历史不能代替完整日期切片。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及官方 2024 年 API，论文和 Blog 分别查 0/20/40 页标。 | 受阻 | 实返论文 47/52、Blog 2/31。可见条目无本窗新项，未返回段维持缺口。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)、[千帆 2024 年 5 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[ERNIE develop 历史片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-05-17&until=2024-05-19)与发布页。 | 受阻 | 同站 Blog CDX 无有效当期回放。可读技术日志的 05-16 模型条与 05-21 API 变更夹本窗，未回填现行内容为历史。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)及[首代论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 本次窗口早于 2025 年的 MiMo 项目。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)／[中文 Blog](https://www.minimaxi.com/blog)、[Agent 研究](https://agent.minimax.io/docs/techblog)、[组织仓](https://github.com/MiniMax-AI)、双语 News p9 与旧中文域目标 CDX。 | 受阻 | 返回现代目录、页参数和档案请求都未给 2024-05-18 技术日段，未作零命中结论。 |
| SRC-ARXIV | [Saturday 04:23Z 回放](https://web.archive.org/web/20240518042316id_/https://arxiv.org/list/cs/new)、窗初尾及 Monday 邻榜；[精确日登记和更新样本](../_sources/daily-20240519/SOURCE_EVIDENCE.md)。 | 已检查 | 本窗三次回放实际保留 Friday 17 May 的同一公告位置 283/72/195。一条 OAI 元数据更新不对应本窗的新正文。 |

只查具名候选及实际版本工件，归上表 Meta。已有会议原日和产品定点差额未触发新系列检查。

[来源原始记录和日期接点](../_sources/daily-20240519/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Llama Recipes 0.0.2](https://pypi.org/pypi/llama-recipes/0.0.2/json) | 2024-05-18 | 安装包新增固定块 packing 和按长度 padding 的消费路径，固定块的输出条件实际改变数据覆盖。2+2+1=5 | 深入完成 | 仅报告 · 具体版本和分支的兼容性证据。 |

## 4. 证据与知识整合

### [Llama Recipes 0.0.2](https://pypi.org/pypi/llama-recipes/0.0.2/json)

同一项目的两项公开事件分别有可直接复查的工件。

- **安装包。** wheel 首次上传 `2024-05-17T21:12:29.629501Z`，即北京时间 05-18。将它与 0.0.1 wheel 逐件对照，实际命名空间文件从 31 到 45，旧源码有 20 路径改内容。0.0.2 的 `finetuning.py` 在训练及启用的验证对默认 `packing` 使用 `ConcatDataset`。代码沿顺序拼接原 input IDs、attention mask、labels，再切固定长度；没有额外生成样本间隔离 mask。用包内实际类体作隔离小输入检查，块长 4 时总输入 4、8、9 分别输出 0、1、2 块，定位到严格 `>` 与结束后不冲刷。原 `padding` 分支按分桶/分片选择 sampler 并以 Seq2Seq collator 对齐。结果只说明那个 wheel 的代码和有限输入，不是完整训练或质量／吞吐证据。Ch27 [切分与 Packing](../../../../books/part-04-training-system/27-data.md#tokenizer切分与-packing-的边界)已有边界、mask 和截断资格。早期 Git 中同机制与本日可安装交付分属不同事件，[#529](https://github.com/meta-llama/llama-cookbook/pull/529) 只抬版本号。
- **同日示例分支。** 公开 PushEvent `38487970799` 在 UTC 21:19:56 指向 `refs/heads/chatbot-e2e` 的 [`40c03dab` 精确 patch](https://github.com/meta-llama/llama-cookbook/commit/40c03dab5e37f5f2246561db55c8c736a5ee989b.patch)。两处 mapper 和 tokenizer 按同一大小写读 `Question/Answer`，不再读 `question/answer`；原 prompt label 屏蔽未变。独立比较父对象与落盘代码，公开分支生效晚于 wheel，未进入默认主分支或该 wheel。该更正只表示输入字段兼容，实际数据文件、训练结果和自动迁移均无新证据。保同项目一次家族判断。

## 5. 缺口与下一步

以下是本窗终态保留项，不支持正面证据、Books 或无遗漏断言。得到原件后按实际材料定点重开。

- OpenAI、Anthropic、Google Research、FAIR、Moonshot、智谱、Seed、百度 Blog、MiniMax 的完整日级原目录尚不可得。正本 §2 所列已查办法到达各自实际边界，缺的是能绑定北京时间 05-18 的一手原文或同期有效目录。Seed 需要实际未返回的原 API 记录。已证实的包、公开分支和持续可见旧公告保持独立处置。
- 腾讯混元及已识别同身份维持用户要求的访问停点；恢复授权或提供允许处理的具名原件才定点重开。

## 6. 复核

复核者：/root（非本报告作者）

结论：通过

核对 14 个每日源的真实日期段、三次窗内原榜与 Monday 版本边界，区分零登记与既有论文的 OAI 更新时间。核实唯一候选的两份实际 wheel、默认数据消费路径、精确尺寸边界和样本掩码；同日公开分支与晚于 wheel 的 Git 事件分别定位。检查平台目录不完整和其它无新差额的样本。Books 的数据组织原则已有，未改动。V3、本地链接与 Git 空白检查通过。
