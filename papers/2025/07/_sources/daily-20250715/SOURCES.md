# 本窗来源检查记录

2026-11-22 +0800，范围仅 2025-07-14 北京自然日。先到每日 14 个入口，再在主线上用官方域名、日期字符串（`July 14, 2025` / `2025-07-14` / 中文同日）、`after:2025-07-12 before:2025-07-17` 搜索近邻作定位。搜完返回的主题相关条目后止，不把搜索摘要当证据，不以未到日期的首页吞掉剩余分页。除已注明的触发源，没有扫描每周目录。执行中使用正常公开入口，无验证码绕过、代理或修改网络身份。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → [research index](https://openai.com/news/research/)；站内域限 07-14 日期/模型关键词；[GPT-4.1 发布](https://openai.com/index/gpt-4-1/)与[归档退役表](https://developers.openai.com/api/docs/deprecations)对读。 | 已检查 | 官方日级表显示 07-14 API 退役、04-14 已公告，替换建议不是兼容等价；未见新的研究机制或当日新公告。技术索引首页非完整历史。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 News；窄查 07-10～07-17 的 Claude、Agent、可靠性，原页核 07-09/11 更新及[07-15 研究](https://www.anthropic.com/research/claude-4-cyber)发布日期。 | 已检查 | 窗外安全记录只核日期，不采用操作内容；在该主题/日期限定内未定当日机制。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)、[Google Research](https://research.google/pubs/)、[ICML 当期议程](https://research.google/conferences-and-events/google-at-icml-2025/)；核 07-14 温哥华活动不是北京时间的首次公开；[Gemini 2.5 v2](https://arxiv.org/abs/2507.06261v2)按档案 #555 比较 v1/v2。 | 已检查 | Gemini v2 对照见 [D 批](REVIEWS.md#d--replacement-定点比较)；研究目录为现状页，会议的正式出版与预稿分开，无新刊期假定。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及[站内结果第 8 页](https://ai.meta.com/global_search/?page=8)到 07-01 附近；[第 7 页](https://ai.meta.com/global_search/?page=7)作者二次直开及主会话标准工具复核均超时，已有站域日期词的有界替代。 | 受阻 | 未读到覆盖 07-14 的历史目录片段；只以可访问且实际覆盖 07-14 的官方索引历史页或官方档案解封。不是确认零命中，不重复直开。 |
| SRC-QWEN | [Qwen Blog 第 2 页](https://qwenlm.github.io/blog/page/2/)按时间跨过 07-14（07-22 Qwen3-Coder、06-27 Qwen-TTS），并核官方站点日期搜索。 | 已检查 | 无本窗技术条目；仅 Blog 与该主题切片。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)和[官方更新记录](https://api-docs.deepseek.com/updates/)；更新记录按日期从 08-21 V3.1 读过窗到 05-28 R1。 | 已检查 | 未见 07-14 新技术事件；不以 changelog 证明论文全网穷尽。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[K2 项目](https://github.com/MoonshotAI/Kimi-K2)、[技术说明](https://moonshotai.github.io/Kimi-K2/)、[正式手稿 v1](https://arxiv.org/abs/2507.20534v1)；K2 commits 只查 07-13T16:00Z 至 07-14T15:59:59Z，响应无条目；[Playground](https://platform.kimi.com/blog/posts/kimi-playground)为 07-17。 | 已检查 | 仓库 created_at 是 07-03 12:28:22Z，不作上线日；07-28 的 arXiv 提交不在本日。未将旧模型或晚报告移入。 |
| SRC-TENCENT-HUNYUAN | 用户已有停查；本轮实际误发请求，见下方事实回执。即刻停止。 | 受阻 | 结果隔离，不参与候选、结论、Books 或覆盖；不经任何入口续查。 |
| SRC-ZAI | [官方 Research 首查](https://www.zhipuai.cn/zh/research)超时；看[发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-V 历史](https://github.com/zai-org/GLM-V)、[GLM-4.5](https://github.com/zai-org/GLM-4.5)。 | 受阻 | 研发目录 07-14 段未恢复。官方仓库 GLM-4.5 创建 07-20 UTC 仅证仓库日期，非模型首发。发布说明只见较新段；不可写无命中。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[论文目录](https://seed.bytedance.com/en/public_papers)的入口和原站限定 07-14 检索，读 [Seed ICML 同日稿](https://seed.bytedance.com/en/blog/meet-seed-at-icml-2025-25-papers-accepted)六件例子及项目指针。 | 已检查 | 纪要非新实验：五个主线预稿 ShadowKV、Phyworld、FlowAR、APT、DiTAR 在 2024-10/11/12、2025-01/02 已有正文。DPLM 领域暂缓；不扫其操作。另据会期触发 OpenReview。 |
| SRC-BAIDU-ERNIE | [中文 Blog](https://ernie.baidu.com/blog/zh/)、[研究目录](https://ernie.baidu.com/research/)到 06-30（上条技术工具消息为 08-14）、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)定点确认 4.5 家族。 | 已检查 | 未见当日新机制；技术报告封面 06-29 与博客 06-30 各自记录，不把版本正文迁入当天。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) Paper 尾部从 09-19 音频到 06-04 MiMo-VL、05-12 MiMo；[GitHub](https://github.com/XiaomiMiMo)点核旧模型身份。 | 已检查 | 该公开目录内没有 07-14 事件；仓库创建日期不是权重发布。 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)与同日域检；[07-14 M1 研讨会](https://www.minimax.io/news/minimax-m1-technical-seminar-2)对[六月 v1](https://arxiv.org/html/2506.13585v1)。 | 已检查 | 首批独核：FP32 输出头、CISPO、混合注意力已有，现场把对照概括为时间缩减不足以建立新墙钟证据。 |
| SRC-ARXIV | [官方日榜三栏](ARXIV_ARCHIVE.md)，[Advanced Search 六主题](ARXIV_DISCOVERY.md)，[精确 v1/DOI](ARXIV_DATES.md)。 | 已检查 | 有界主题 New、Cross 与具名强信号 Replacement 的作者筛选已到[实际停止位置](ARXIV_ARCHIVE.md#排除分层与普通续跑)。不逐项审 620 条，不使用 Catchup；仍待日级独立复核。 |
| SRC-OPENREVIEW | ICML 2025 触发：[会议主办方](https://icml.cc/Conferences/2025)、[PMLR 267](https://proceedings.mlr.press/v267/)正式发布 10-06；只定点 ShadowKV（oa7MYAO6h6）和 R3 MOSS（v2H3nOJepW），与先前预稿、当日日榜去重。 | 受阻 | OpenReview group 加载无条目，API 403、R3 forum/PDF 遇验证停止。不绕平台限制；已得 arXiv v1 支持 R3 正文，未得官方 forum 历史首次公开字段，不能用搜索日期或会期取代。 |
| SRC-LLAMA-CPP | OnePlus 论文触发：只核 [v1 §3–5](https://arxiv.org/html/2507.08505v1)与[官方项目](https://github.com/ggml-org/llama.cpp)，确认这是实验 runtime，不是当日源码发布证据。 | 已检查 | 论文未给支持精确重建的 commit；不臆定版本、不扫描普通日更；不妨碍局部实验报告。 |

注意：结果为“已检查”只覆盖实际查询切片；明确的必要上游不可恢复列“受阻”。暂不需要未触发的 MLCommons／HELM／lm-eval、MLSys／USENIX、JAX、TensorRT-LLM、TorchTitan、Kubeflow、llm-d、Inference Gateway、Kueue、DeepEP／DeepGEMM、A2A 历史扫描。按发布日期定点探测未出现本日重大触发，不把普通提交、论文用过库或同月其他版本当触发。检索词、核过的原稿及 分栏边界见 [arXiv 记录](ARXIV_ARCHIVE.md)。

## 混元停查事实回执

2026-11-22 +0800，本轮**实际新发**访问，不是模板或旧记录误写：web 打开 `hunyuan.tencent.com/research`、`github.com/Tencent-Hunyuan`、`github.com/Tencent/llm.hunyuan.T1`；执行过包含混元官方域名的组合搜索和定点日期搜索；另发 `api.github.com/repos/Tencent/llm.hunyuan.T1` 公共和只读元数据请求。Research 无可读正文；其余返回内容/字段一律隔离，未作为候选、日期、报告技术结论或 Books 证据，不据此声称源已检查、无命中或未发请求。此前“持续遵守”措辞错误。

按既有及本次重申的用户停查，后续不发任何与混元有关的官方站、GitHub、搜索、档案或替代入口请求，也不安排本源恢复。其他来源独立继续。

## 机构稿与正式会期去重

- OpenAI 04-14 公布 GPT-4.5-preview API 退役，官方表 07-14 为执行日，未披露精确执行时刻。API 变更不等 ChatGPT 退役，不从替代型号推出行为等价。没有新长期机制，未列候选。
- Seed 的当日题录各同核心稿件：[ShadowKV](https://arxiv.org/abs/2410.21465v1)、[Phyworld](https://arxiv.org/abs/2411.02385v1)、[FlowAR](https://arxiv.org/abs/2412.15205v1)、[APT](https://arxiv.org/abs/2501.08316v1)、[DiTAR](https://arxiv.org/abs/2502.03930v1)。同日稿描述已有稀疏 KV、物理外推反侧、VAE/flow-scale 接口、一步生成和语音 patch 生成；未见新的、可独立核验的实验协议。DPLM 仅作阶段范围排除；不下载领域材料。ICML 会期 07-13～19（Vancouver），PMLR 目录正式出版 10-06；两日期均不能改写上述材料首公开日。
- 机构来源的未命中只属于本窗主题切片；窗外材料不回填或更改旧日。
