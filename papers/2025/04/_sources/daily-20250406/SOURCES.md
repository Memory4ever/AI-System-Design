# 04-06 Daily：日源与恢复停点

目标为北京 2025-04-05，UTC `[04-04 16:00, 04-05 16:00)`。以下是本窗实际重取的官方切片、具名事件与历史恢复，不把资料更新、仓创建或相邻日成果当本日候选。首批时钟及 arXiv 见 [DISCOVERY](DISCOVERY.md)。

## 已抽取的入口

| 来源 | 实际边界和筛选结果 |
| --- | --- |
| OpenAI | [04-13 Research Index 历史实页](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)解压 241,270 bytes，作者回读 9 张按发布时间倒序的卡：前两张 [BrowseComp](https://openai.com/index/browsecomp/) 04-10、[PaperBench](https://openai.com/index/paperbench/) 04-02，与官页相符；后七张为 03-25 至 02-27，所读切片无 04-05 卡。`Paperbench_1x1.png` 和 `Paperbench_Hero.png` 的 `updatedAt` 是图像素材元数据，不是文章技术修订。[官方 News RSS](https://openai.com/news/rss.xml)另实解析 1,434 个 `item/pubDate` 并转北京时，目标窗 0 条，邻接 04-02 20:00 咨询委员会、04-07 08:00 EU Economic Blueprint/Canva。相邻只作日期边界；不声称覆盖全站、所有商用更新或其他存档。另保留[具名 Vision 状态排除](#本窗真实事件和代表排除)。 |
| Anthropic | [04-06 Research 历史实页](https://web.archive.org/web/20250406110159id_/https://www.anthropic.com/research) 366,851 bytes，实际卡 `publishedOn` 最新为 04-03 14:32Z（北京 04-03 22:32，reasoning faithfulness），以下回落 03-27/28；截至该窗后捕获未见目标日研究卡。现 [News](https://www.anthropic.com/news) 内嵌 `publishedOn` 04-02 与 04-18 两界，所读切片没有目标日。 |
| Google | [Google Research 官方 4 月页](https://research.google/blog/2025/04/)当期 9 卡，可见 04-03 scientific problem solving 与 04-08 geospatial reasoning 夹窗，无 04-05 卡。[DeepMind 04-11](https://web.archive.org/web/20250411221903id_/https://deepmind.google/discover/blog/)与 [04-17](https://web.archive.org/web/20250417122847id_/https://deepmind.google/discover/blog/)原 Blog 卡实页：前者置顶仍 04-02，后者实际见 04-14/15 及 04-02；卡片是编辑选集，限其可读范围，不称整个论文库零命中。 |
| Meta | 实点 [Meta Blog p5](https://ai.meta.com/blog/?page=5) 至 Tavus/Llama 4 相邻具名入口，核原 Llama 4 英文、对应西语、官方卡和有版本时钟的合作产物。[CDX 04-04～06](https://web.archive.org/cdx/search/cdx?url=ai.meta.com%2Fblog%2Fllama-4-multimodal-intelligence%2F&from=20250404&to=20250406&output=json&fl=timestamp,original,statuscode,digest) 最早 200 为 04-05 18:51:32Z；[精确历史页](https://web.archive.org/web/20250405185132id_/https://ai.meta.com/blog/llama-4-multimodal-intelligence/) 191,239 bytes，有标题、下载措辞、Scout/Maverick 架构与 Behemoth 尚在训练，服务器请求字段与捕获时间相符。它是北京 04-06 02:51:32 已公开的上界，并非全球首发时刻，也不证明之前不存在。[新核的官方帖及日文回顾](DISCOVERY.md#首批具名对照)不提供英文原文下界。目标窗内若要准入，须找到 `04-05 16:00Z` 之前且在本窗的公开同版正文/同族官发，或能界定原发布时点的可靠一手字段。 |
| Qwen | [p2](https://qwenlm.github.io/blog/page/2/) 尾 Qwen3 04-29；[p3](https://qwenlm.github.io/blog/page/3/) 首项 QVQ-Max 03-28，夹住目标窗。停于 Blog 日期卡，不扫仓库。 |
| DeepSeek | [官方 API Change Log](https://api-docs.deepseek.com/updates/#date-2025-03-24) 的相邻日期标题 03-24 与 05-28 夹窗；限所列模型/服务更新。具名 MLA 实现提案归 llama.cpp，不当 DeepSeek 发布。 |
| Moonshot | [Kimi Blog](https://platform.kimi.com/blog) 的 04-07 调价通知/03-03 Muon 技术原卡夹窗；[Kimi-VL 原仓元数据](https://api.github.com/repos/MoonshotAI/Kimi-VL) 建档 04-09 08:34:29Z，只是对当前具名仓的窗外边界，不当模型发布时间，不重读邻窗技术正文。 |
| Seed | [04-27 原 Research 宽窗存档](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research) 160,890 bytes，实际日期段 04-10 Seed-Thinking-v1.5、04-03 Multi-SWE-bench、04-01 RoR-Bench，其间无 04-05 卡；仅所读 Research 目录切片，不当全仓检查。 |
| 小米 MiMo | [首代 MiMo 官方仓](https://api.github.com/repos/XiaomiMiMo/MiMo) 建档 04-26 09:31:17Z，官方 [README](https://github.com/XiaomiMiMo/MiMo) 是首代 7B 训练和发布入口；只用以限定窗外具名源，不把创建时间当首发或普查所有小米产品。 |

## 本窗真实事件和代表排除

- [OpenAI Status：Issue with ChatGPT vision](https://status.openai.com/incidents/01JR2HY5QDQ2Z0J0K54WCPFTFG) 原服务公告内嵌 `published_at=2025-04-05T08:44:05.74Z`，北京 16:44:05.74，结束更新 09:54:38.62Z（北京 17:54:38.62）。识别影响为非付费用户错误增加；只报缓解、监控和恢复，公开页 `write_up_contents`/`write_up_url` 都未着值，承诺后续 RCA 不等已发布。范围内但无可采用的故障机制、设计差额或可比人口，不推测容量/路由根因，排除该发布。若发现同窗正式根因稿，才按该稿单审，不用后来复盘倒填。

## 历史缺口与重开

- [智谱 Research](https://www.zhipuai.cn/zh/research) 现页实取 1,164,603 bytes 未见同窗字段；[向 04-06 请求的最近快照](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)实际为 2026-06-28，`z.ai/research` 可用性接口无近邻，现 [发布说明](https://docs.z.ai/release-notes/new-released)最早可读条目为 2025-09-30。限定官方域同窗日期定点补检无可复查新原件，结果不能作零命中；缺夹窗目录或带日技术原件。
- [百度 ERNIE Blog](https://ernie.baidu.com/blog/zh/) 现页与 [06-30 最近历史页](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/) 均不夹窗；英文根路由最近也为 06-30，官仓 Release 的历史邻接查询无结果。百度 [20-F 第 92 PDF 页](https://ir.baidu.com/static-files/f655f8c4-bfaa-41c5-872c-005087bce94f#page=92) 只证 ERNIE Bot 04-01 全量免费；[季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)只给三月首发、四月增强版的月份边界，不证明本日架构发布。缺当期技术目录或带精确日的技术原件。
- MiniMax [英文研究目录](https://www.minimax.io/blog)、[中文目录](https://www.minimax.cn/blog) 和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)均实际取现页；Agent 重定向 `code.minimax.io`。就近时间查询返回英文 2026-06-01、中文 2026-06-03、Agent 2026-07-27，不代表当日技术目录。另实读 [05-14 News 历史切片](https://web.archive.org/web/20250514214446id_/https://www.minimax.io/news)，含具名 [Speech-02 产品页](https://www.minimax.io/news/speech-02-series)（现原页官标 04-02，窗外），News 不代 Research 或 Agent 历史；缺夹窗技术卡或可读同窗具名正文。
- 混元按用户暂停，未请求任一入口，不作零命中判断，只在用户恢复授权后重开。其余外部缺口只有带日原件或实际历史邻接解开才定点重开，不循环检索。

## 按需停点

已触发 `SRC-TENSORRT-LLM`：除 [NVIDIA 官文时钟](DISCOVERY.md#首批具名对照)，核到 [#3302](https://github.com/NVIDIA/TensorRT-LLM/pull/3302) 开立 04-05 21:46:24Z、合入 04-08 19:35:22Z，[官方 0.19.0rc0](https://github.com/NVIDIA/TensorRT-LLM/discussions/3588) 公告是后续 04-15 周发布；不倒填为北京 04-05 的兼容性或性能事件。

vLLM 是表外具名触发。除 [DISCOVERY 的正式 release 与 PyPI](DISCOVERY.md#首批具名对照)，实际检查 [v0.8.3rc1](https://github.com/vllm-project/vllm/releases/tag/v0.8.3rc1)：页面发布 `relative-time=2025-04-05T19:46:14Z`（北京 04-06 03:46:14），另显示目标提交 `04-04 23:32:56 UTC`，两者不混用；包含 CPU MLA 条目不改变 rc 的日期。`rc0`/`rc2` 同名 Release URL 返回 404，不推断所有测试构建都不存在。[旧 vLLM Blog 原址实页](https://web.archive.org/web/20250406065320id_/https://blog.vllm.ai/2025/04/05/llama4.html) 的可见日期为 Apr 5，模板字段显示 `2025-04-05T00:00:00+00:00`，历史抓取 04-06 06:53:20Z；[同轮 Red Hat 参与方官文](https://developers.redhat.com/articles/2025/04/05/llama-4-herd-here-day-zero-inference-support-vllm) 的 Open Graph 与 JSON-LD 都是 04-05 19:30Z（北京 04-06 03:30）。只把 vLLM Blog 作为同 Llama 4 上线的配置/测试旁证，保留其日期精度和发布冲突供校准；未从模型适配说明或历史时钟推导本窗有可安装支持，不吸收窗外正确性修复。

已触发 `SRC-LLAMA-CPP`。实际停于三项原件，不扫描全仓 PR 或构建：

- [#12791 Llama 4 text-only](https://github.com/ggml-org/llama.cpp/pull/12791) 04-07 07:25:20Z 开立，04-07 21:06:45Z 合入；是窗外 Scout 文本适配，不等该库同窗发布或支持视觉。
- [#12772 DeepSeek V2/V3 MLA 提案](https://github.com/ggml-org/llama.cpp/pull/12772) 04-05 13:19:40Z（北京 21:19:40）开立；正文明确延续 [#12725](https://github.com/ggml-org/llama.cpp/pull/12725) 已公开的 `-mla` 路径和分开的 K/V 投影权重（04-02 22:04:14Z 开立）。#12772 本窗仍是讨论和重做量化，后关闭且 `mergeCommitSha=null`；最终实现的 [#12801](https://github.com/ggml-org/llama.cpp/pull/12801) 04-07 才开立，新增 GGUF 元数据和 legacy 兼容性不能倒填。当前提案未呈现相对前稿可独立成立的中心设计证据，不作新的 release/RFC 机制候选。
- [#12767 Vulkan 量化矩乘调参](https://github.com/ggml-org/llama.cpp/pull/12767) 原提案 04-05 07:34:31Z 当窗，合入 04-05 16:04:04Z（北京 **04-06 00:04:04**）。[精确 patch](https://github.com/ggml-org/llama.cpp/commit/6bf28f0111ff9f21b3c1b1eace20c590281e7ba6.patch) 是已有 DP4A 路径的 warp tile 配置和异步预热次数调整。四个实测设备为 RTX 3090、RX 6800 XT、Radeon Pro VII、Intel A770；以 Q4_0、pp512 的 `int dot master` 对 `int dot PR` 为例，3090 1928.35→1925.12 t/s 近持平，其他三卡分别 1284.95→1463.92、390.98→588.09、508.05→734.05。不同设备工作点不一，不把近持平叫统计显著回退，也不推导新点积/量化语义或跨设备稳定收益。前置正确性修复 [#12722](https://github.com/ggml-org/llama.cpp/pull/12722) 处理量化缓存尺寸不足导致溢出与 NaN，04-02 17:12:30Z 合入（北京 04-03 01:12:30，独立复核已交 04-04 作者）；它和本次调参不是同一个事件。本次不录为独立候选、不把 PR 当正式 release；`INFER-TENSORRT-LLM` Ch49 已持有 kernel 与 backend 工作点边界，不开 PRE。
