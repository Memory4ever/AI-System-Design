# Daily Research — 2024-09-16

**规范：** V3
**窗口：** 2024-09-15 ～ 2024-09-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:15:22+08:00

## 1. 结论

北京时间 09-15 没有 arXiv 常规公告。当天两份完整回放与窗口开始前的 Friday 原榜逐字节一致，仍是 332 新稿、65 跨投和 222 替换。DataCite 当窗注册切片为空，后继普通批的榜面和注册结果已换新。

本窗有一个同族重要修订，已完成深入审阅，无新家族首发。CogVideoX 开发分支去除了 RIFE 插帧中的一处空列表访问，同时改变了输入与输出的补边处理。未对齐的帧可以在模型入口形成高宽不匹配。此版本的静态反例留在报告，没有改书。同族修订和终态保留项已独立复核。历史目录限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [本窗官方 News 原站回放](https://web.archive.org/web/20240915125408id_/https://openai.com/news/)及 [Research](https://openai.com/research/)、[官方 API 更新](https://developers.openai.com/api/docs/changelog)和 [SDK 历史](https://pypi.org/project/openai/#history)。 | 已检查 | 回放所见近期新公告为更早的 o1，SDK 邻接工件在窗外。Research 精选仅代表已见页面。 |
| SRC-ANTHROPIC | [本窗 News 原站回放](https://web.archive.org/web/20240915065440id_/https://www.anthropic.com/news)、[Research](https://www.anthropic.com/research)、[开发者发布说明](https://platform.claude.com/docs/en/release-notes/overview)和 [PyPI](https://pypi.org/project/anthropic/#history)。 | 已检查 | 可见最新产品条目 Enterprise 和 Workspaces 均早于本窗。SDK 切片无新工件。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[博客第 9 页](https://deepmind.google/blog/page/9/)、[Google Research 年筛](https://research.google/pubs/?category=2024)与 [Gemini API 日志](https://ai.google.dev/gemini-api/docs/changelog)。核较早 DataGemma 原件和同月邻接条目。 | 受阻 | 年筛 730 条，未给可靠日级定位，不能确认本日全部研究条目。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)及[邻接原站回放](https://web.archive.org/web/20240917181045id_/https://ai.meta.com/research/)、[AI Blog 第 10 页](https://ai.meta.com/blog/?page=10)、[Engineering 09 月目录](https://engineering.fb.com/2024/09/)和[开放模型工件](https://github.com/meta-llama/llama-models/releases)。 | 受阻 | 原站回放为 09-17 UTC 的精选，未恢复可枚举旧论文目录。博客仅支持可见条目。 |
| SRC-QWEN | [官方博客第 6 页](https://qwenlm.github.io/page/6/)、[Qwen2-VL 主仓切片](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-14&until=2024-09-16)与 [Qwen2.5-14B 作者工件历史](https://huggingface.co/Qwen/Qwen2.5-14B/commits/main)。 | 已检查 | 14B 本窗初始化只含属性文件，权重树在下窗，官方系列 09-19 发布。主仓切片为空，无其他分支断言。 |
| SRC-DEEPSEEK | [V2.5 正式发布](https://www.deepseek.com/en/news/deepseek-v2-5/)、[模型提交](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commits/main)、[API 日志](https://api-docs.deepseek.com/updates/)与 [V2 主干](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-09-14&until=2024-09-16)。 | 已检查 | 权重、tokenizer 与相邻 API 版本都在窗外，主干切片为空。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)与[发布记录](https://platform.kimi.com/blog/posts/changelog)的 08-28 至 09-30 段，[官方组织](https://github.com/MoonshotAI)与 [Mooncake 主干切片](https://github.com/kvcache-ai/Mooncake/commits/main/?since=2024-09-14&until=2024-09-16)。 | 已检查 | 平台有日期的可见日志未见当窗项目，Mooncake 主干切片为空。 |
| SRC-TENCENT-HUNYUAN | 沿用户既有整源停止。本窗未打开源入口或对应身份。 | 受阻 | 只在明确授权且原入口或授权原件可用时恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[API 发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4 主干](https://github.com/zai-org/GLM-4/commits/main/?since=2024-09-14&until=2024-09-16)、[CogVideo 历史](https://github.com/zai-org/CogVideo/commits/main/?since=2024-09-14&until=2024-09-16)，另核完整的 GH Archive 事件小时、确切补丁。 | 受阻 | CogVideo 两个具名公共事件已核。Z.ai 当日旧研究目录与旧产品版本流水未恢复。 |
| SRC-BYTEDANCE-SEED | [原论文目录](https://seed.bytedance.com/en/public_papers)、[Research/Blog](https://seed.bytedance.com/en/research)的 2024 切片，以及[官方组织](https://github.com/ByteDance-Seed)。从 47 论文与 2 博客可见记录定位邻接。 | 受阻 | 论文 47/52，博客 2/31。Seed-Music 目录标记不作首发。LightningDrag 目录在本窗右界，原 v1 更早。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[千帆模型历史](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)、[ERNIE 主干切片](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-09-14&until=2024-09-16)。 | 受阻 | 主干切片为空，当期技术目录未恢复。 |
| SRC-XIAOMI-MIMO | [第一份 MiMo 技术稿](https://arxiv.org/abs/2505.07608v1)和[官方组织](https://github.com/XiaomiMiMo)。 | 不适用 | MiMo 公开记录从 2025 年开始。 |
| SRC-MINIMAX | [英文新闻第 9 页](https://www.minimax.io/api/news?page=9&locale=en)、[中文第 9 页](https://www.minimax.cn/api/news?page=9&locale=zh)，分别核第 10 页，[Video-01 初代](https://www.minimax.io/news/video-01)、[视频 API 现页](https://www.minimax.io/news/video-generation-api)与[技术博客](https://agent.minimax.io/docs/techblog)。 | 受阻 | 分页可见下界分别为 2025-02、2024-10，早期海外接入与历史技术目录缺本窗原证。 |
| SRC-ARXIV | [原公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，窗前、窗内两份和下一批完整原榜及目标 DataCite 切片。 | 已检查 | 当日无新常规批，两份目标回放完全匹配已公开的 619 条，当日注册 0。日期和哈希见[原始筛选](../_sources/daily-20240916/SOURCE_EVIDENCE.md#arxiv-公告边界)。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVideoX 开发分支替换 RIFE 的帧形状处理](https://github.com/zai-org/CogVideo/commit/098640337dcff92bd26cff55d5b14a1a6bb547bf.patch) | 2024-09-15 | 消除空插帧列表的提前访问，同时改变补边与输出恢复，两帧可能以不同形状进入插帧模型。重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [CogVideoX 开发分支替换 RIFE 的帧形状处理](https://github.com/zai-org/CogVideo/commit/098640337dcff92bd26cff55d5b14a1a6bb547bf.patch)

GitHub 公共事件把该 SHA 锁定到北京时间 16:39:20、公开开发分支 CogVideoX_dev。前序 [09-15 日报的 #286](../15/README.md#cogvideox-i2v-转换插帧与-sat-lora-合入) 已确定旧版提早访问插帧列表首项与错误裁切反例。当日 00:02 的 #288 只把相同提交并入开发分支。当前补丁删除无条件读取首项的调试语句，exp=0 的空列表可以先与原帧合并。它同时切回 skvideo.io.vreader 解码，OpenCV 在此路径读取帧数。

插帧路径只 pad I1 就送比较和后续模型，F.pad 的最后两个参数用于高轴，却同时接到宽和高的补量，也去掉了输出端恢复原尺寸的插值。高 32、宽 54 且以 32 对齐时，I0 仍为 32×54，I1 变为 42×54。实际插帧分支中的[该版 RIFE 模型入口](https://github.com/zai-org/CogVideo/blob/098640337dcff92bd26cff55d5b14a1a6bb547bf/inference/gradio_composite_demo/rife/RIFE_HDv3.py#L53-L56)会沿通道拼接，输入因高不一致而不满足拼接条件。静态反例只证明该输入、版本及路径的失配，未测实际修复率、质量、Diffusers 兼容或生产性能。[公布事件、父子代码和依赖差分](../_sources/daily-20240916/SOURCE_EVIDENCE.md#cogvideo-开发分支的公开工件)

前序转换工件的张量形状和加载验证已有 [Ch35·TRAIN-CHECKPOINT](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-转换与发布)。本窗增量只改变 RIFE 版本判断，留在报告。公开开发分支、后继主干和模型权重各有独立工件日期。

## 5. 缺口与下一步

**本窗终态保留项。** 下列缺口不用于正面证据、Books 或无遗漏断言。

- **Google Research、FAIR 与 Z.ai。** 当前年筛、精选与现行日志不能给出当日完整研究条目。收到机构同期可读目录，或同时带可确认日期及实质正文的具名原始材料，定点重开该范围。
- **Seed、ERNIE 与 MiniMax。** Seed 可见论文差 5、博客差 29，ERNIE 当期技术博客断代，MiniMax 分页达不到当日。各源等待完整历史日期切片或具名技术原件。MiniMax 的现行 API 日期只在获得可以区分产品、正式接入和迁移页的原档或具名公开工件后重开。
- **整源与同身份停止。** 腾讯混元与已明确停止的 OpenReview 对应身份保留原限。各自只在获得明确授权、可正常访问的原件或责任方授权的同期同等材料后恢复。

## 6. 复核

复核者：Codex 主会话（非作者）。

结论：通过

复核目标窗两份 arXiv 回放与窗前同一 619 身份，复算 DataCite 0 及下一次批变更。唯一候选对读公开 PushEvent、父子 RIFE 代码、实际模型的通道拼接和依赖。事件 41938707871 对应 numeric repo 497512032、public=true 及完整 head，明确是北京时间 16:39:20 的开发分支；只 pad I1 的 32×54 与 42×54 反例可从实际写出的 padding 和入口静态得到。没有用该结论替代运行、主干合入或模型权重发布。Ch35 既有张量契约足，差额只留报告。

抽核排除和反证包括 #288 已公开的两项补丁、Qwen2.5-14B 本日初始空权重树、原期 Anthropic／OpenAI 新闻边界、Seed-Music 同族时间及尚未上传的 Diffusers 0.30.3。历史缺件按 §5 保留，宽榜未逐项回读。V3、相对锚点和工作树及 index diff 空白检查均通过。
