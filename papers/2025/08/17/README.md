# Daily Research — 2025-08-17

**规范：** V3
**窗口：** 2025-08-16 ～ 2025-08-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T21:03:20+08:00

## 1. 结论

常规 arXiv 公告空档不等于没有工程研究事件。**两家族通过独立复核，均仅报告**：Anthropic 区分拒绝一轮与终止对话，llama.cpp 则说明能加载某种权重、存在 kernel 代码和在目标后端实际选择这条路径是三个条件。没有把单产品安全选择、两种端侧芯片的基准或未接通的实现推成一般机制。历史来源限制见 §5，不作完整覆盖断言。

## 2. 来源覆盖

[本日取证和准入抽样](../_sources/daily-20250817/SOURCES.md)。下列历史目录只代表所能恢复的技术范围；保存回放日期与网页事件日期分开。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [08-15](https://web.archive.org/web/20250815021039id_/https://openai.com/news/research/) 与 [08-29 原 Research](https://web.archive.org/web/20250829020942id_/https://openai.com/news/research/)首屏，后者 08-22 与 08-07 夹窗；[RSS](https://openai.com/news/rss.xml) 08-13～20 仅有 08-18 BJT 对谈；[08-15 更新](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)说明默认语气与内部比较，无公开新训练机制或可核实验细节 | 已检查 | 不以语气更新推导训练方式或一般反谄媚保证 |
| SRC-ANTHROPIC | [08-20 研究索引](https://web.archive.org/web/20250820030918id_/https://www.anthropic.com/research)的 `publishedOn` 与 [具名历史正文](https://web.archive.org/web/20250816170711id_/https://www.anthropic.com/research/end-subset-conversations)；近窗最新相关原件为对话终止实验，后一日期项早于本窗 | 已检查 | 原厂仅公开产品行为与有限观察 |
| SRC-GOOGLE-AI | [Google Research 8 月归档](https://research.google/blog/2025/08/)实际 10 项，08-20→08-14 跨窗；[DeepMind News 第六页](https://deepmind.google/blog/page/6/)覆盖 August，核 [Gemma 3 270M](https://developers.googleblog.com/en/introducing-gemma-3-270m/) 08-14；另取 [Google Publications 近窗](https://web.archive.org/web/20250820084958id_/https://research.google/pubs/)及 [DeepMind Publications](https://deepmind.google/research/publications/) | 受阻 | 已查新闻；两个论文目录没有可用于本日判定的首公开截止页 |
| SRC-META-AI | [当期 Blog 回放](https://web.archive.org/web/20250821063950id_/https://ai.meta.com/blog/)和[官方论文目录第七页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=7)；DINOv3 08-14 与 Deep Think with Confidence 08-22 为刊物日期边界 | 已检查 | 限相关官方报道与刊物切片 |
| SRC-QWEN | [08-18 原 Blog](https://web.archive.org/web/20250818030125id_/https://qwenlm.github.io/blog/)至 08-04 Qwen-Image；[Image-Edit 原 Blog](https://qwenlm.github.io/blog/qwen-image-edit/) 08-19；定点检查[作者模型提交史](https://huggingface.co/Qwen/Qwen-Image-Edit/commits/main) | 已检查 | 博文非本窗；该仓首批权重上传已是 08-17 BJT，不能把上传时间当公开时间 |
| SRC-DEEPSEEK | [官方发布档](https://api-docs.deepseek.com/updates/)中 05-28 R1 到 08-21 V3.1 的相邻区间，核 [V3.1 日期和技术原文](https://api-docs.deepseek.com/news/news250821/) | 已检查 | 无窗内模型或运行机制更新 |
| SRC-MOONSHOT | [原域 Blog 历史回放](https://web.archive.org/web/20250914015706id_/https://platform.moonshot.cn/blog)产品技术内容跨 08-01 和 08-21/22；核 [K2 技术仓](https://github.com/MoonshotAI/Kimi-K2)，不把 changelog 页面日期代替各版本事件 | 已检查 | 限作者技术发布目录 |
| SRC-TENCENT-HUNYUAN | 延续访问停止，不访问、不改入口绕行 | 受阻 | 需获准提供当期相关研究切片后定点重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)的现有目录不跨本日；核 [GLM-V 作者仓](https://github.com/zai-org/GLM-V)及 [GLM-4.5V 作者版本流](https://huggingface.co/zai-org/GLM-4.5V/commits/main)，模型首发在 08-11 附近 | 受阻 | 未取得当期 Research 正文与直接入口的日期切片 |
| SRC-BYTEDANCE-SEED | [08-17T20:34Z 论文目录](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)最新 M3-Agent 08-13，下一 08-04；[基础模型 Blog](https://seed.bytedance.com/en/blog_list/foundation) 07-31 至 08-21、[Frontier](https://seed.bytedance.com/en/blog_list/frontier-research) 07-22 至 12-02、[AI Infra](https://seed.bytedance.com/en/blog_list/ai-infra)最晚 VeOmni 08-14 | 已检查 | 限主线论文与技术 Blog，不扩到 AI for Science |
| SRC-BAIDU-ERNIE | [中文旧入口](https://ernie.baidu.com/blog/zh/)现为产品首页；[现 Research](https://ernie.baidu.com/research/)的 08-14 FastDeploy 2.0 和 09-12 ERNIE 加速夹窗，另定点核 [FastDeploy 原文](https://ernie.baidu.com/research/posts/fastdeploy2.0/) | 受阻 | 改版目录不替代目标日旧专栏的新增或修订切片 |
| SRC-XIAOMI-MIMO | [MiMo](https://github.com/XiaomiMiMo/MiMo) 与 [MiMo-VL 作者仓](https://github.com/XiaomiMiMo/MiMo-VL)时间线及 [公开权重版本流](https://huggingface.co/XiaomiMiMo/MiMo-VL-7B-RL-2508/commits/main)，VL-2508 权重和卡在窗前；现官网不能按此日期列旧 Blog | 受阻 | 作者制品已核；需要当期旧 Blog 的日期切片，不能用制品时间线推断无技术文章 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://code.minimax.io/docs/techblog)；中文当前可见历史卡在 2025-10-27 和 01-15 间跳过八月；[M1 原仓](https://github.com/MiniMax-AI/MiniMax-M1)仅排已知模型身份 | 受阻 | 需当期中英文或 Agent 技术目录的日期切片 |
| SRC-ARXIV | [历史规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，[08-16 捕获仍为 08-15 批](https://web.archive.org/web/20250816140412id_/https://arxiv.org/list/cs/new)，08-18 恢复新批，检查方法及 DOI 辅助诊断在[本日原记录](../_sources/daily-20250817/SOURCES.md#arxiv-公告) | 已检查 | 约定 12 类共享常规公告窗口；不是全学科或外部预印本零事件声明 |
| SRC-LLAMA-CPP | [b6177](https://github.com/ggml-org/llama.cpp/releases/tag/b6177) 至 [b6181](https://github.com/ggml-org/llama.cpp/releases/tag/b6181) 五个窗内公开构建，按 F16 Attention、MXFP4、模板及 Vulkan 边界触发；检查 b6176、b6182 不落窗 | 已检查 | 只采用已核 release 或对应改动，不把 PR 开始日当已出构建 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude Opus 4 and 4.1 can end a rare subset of conversations](https://www.anthropic.com/research/end-subset-conversations) | 2025-08-16 | 从拒绝当前一轮增加对话级不再接收新消息的安全状态；2 + 2 + 2 = 6 | 深入完成 | 仅报告：单产品受限行为，不足以确立通用会话终止或恢复协议 |
| [llama.cpp b6177–b6181 runtime release events](https://github.com/ggml-org/llama.cpp/releases/tag/b6179) | 2025-08-16 | OpenCL 算子支持、模板边界纠错与 Vulkan 路径变化不等同全模型支持或通用加速；2 + 2 + 2 = 6 | 深入完成 | 仅报告：特定 tag 的执行支持和纠错范围，现有章节已经定义相应的验收和回退条件 |

## 4. 证据与知识整合

### [Claude Opus 4 and 4.1 can end a rare subset of conversations](https://www.anthropic.com/research/end-subset-conversations)

核对[当期研究目录与回放](../_sources/daily-20250817/SOURCES.md#首批准入校准)及原文实现说明、演示和终止后用户选项。该功能封闭当前对话的继续写入，不影响其他对话；用户可从历史编辑分支或新开对话并反馈。作者把它限于产品规定的少量场景，并为紧迫风险保留另外约束。演示是已授权请求下的一个会话转换，作者另述投放前模拟观察；没有对照验证持续风险率、误关比例、回溯数据或独立人工评估。前者可用来区分一轮拒绝、当前会话不可续写和会话外状态；后者不能用来推模型主观体验、临床效果、真实事故率或任务副作用已终止。

[Ch84 的运行状态机](../../../../books/part-07-agent/84-agent-platform.md#agent-runtime-state-machine)已经将拒绝与可重试故障、完整 run 状态及副作用回执分开；该发布未披露 host 强制、异常与分支前后状态隔离机制，无法建立更窄可验证的执行契约。按产品版本案例只保日报，不修改书稿。

### [llama.cpp b6177–b6181 runtime release events](https://github.com/ggml-org/llama.cpp/releases/tag/b6179)

五个事件的[原始发布字段](../_sources/daily-20250817/SOURCES.md#首批准入校准)均落窗；跟踪的是公开构建引入的路径，不把早期 PR 讨论或后代 tag 当作同一事件。

- **OpenCL**：[b6177 / PR #15270](https://github.com/ggml-org/llama.cpp/pull/15270)增加 MXFP4 的参考矩阵向量与索引执行，供后续迭代，不是面向所有形状的高吞吐矩阵乘。[b6179 / PR #14987](https://github.com/ggml-org/llama.cpp/pull/14987)接入有限 head dimension 的 FlashAttention：包括 F16/F16、全 F32 及 F32 Q/输出配 F16 K/V；带 sinks 的 Attention 不支持。作者对照是 Adreno 830/750、Llama 1.24B F16、`ngl=99`、FlashAttention 开关、`pp512` 与 `tg128`：两设备 prompt processing 吞吐提高，但 token generation 未同向改善。不是同一线上请求的 TTFT/TPOT，也未给并发、SLO、功耗及目标模型完整回归；多路径支持与回退本身需要测试成本。
- **模板与正确性**：[b6178 / PR #15326](https://github.com/ggml-org/llama.cpp/pull/15326)改用 chat template 路径自身的 `add_bos/add_eos` 以避免两处配置不一致，作者报告在重新转换的小范围样例上未再重现重复 BOS；不能推所有模板或 checkpoint 均与训练输入一致。[b6180](https://github.com/ggml-org/llama.cpp/releases/tag/b6180)仅保已发布的防御性边界检查修正，不从补丁推全 GPU 算子安全。[b6181 / PR #15337](https://github.com/ggml-org/llama.cpp/pull/15337)已放入 FP32 累加实现，但当时没有可供调度显式请求的通路，不能算用户可选能力。

[Ch11 的特殊 token 协议](../../../../books/part-02-model/11-tokenizer.md#special-tokens-是协议不是普通文本)要求明确模板添加责任；[Ch44 的 Decode](../../../../books/part-05-inference-system/44-decode.md#tpot-与-decode-cadence)已把 kernel、实际路径与服务级指标分开；[Ch49 的表示与 Kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)禁止由可存储格式外推后端支持。当前证据给的是这几个固定版本的实例，没有放宽任何长期条件，仅报告。

## 5. 缺口与下一步

- 本窗无未处理的可执行项。**本窗终态保留项**包括 §2 中 Google/DeepMind 两个论文目录、腾讯混元、Z.ai、百度旧专栏、小米旧 Blog、MiniMax 中英文或 Agent 技术目录。只接受当期可定年的正文/目录或获准提供的原发布，收到再定点重开对应行；不用于正面证据、Books 或无遗漏断言。Google/DeepMind 原目录的[实际停止点](../_sources/daily-20250817/SOURCES.md#机构目录的实际停止点)已经复核。

## 6. 复核

复核者：Schrodinger（独立）。

结论：通过

已分别核两家族的正式证据与 Books 理由，五次构建的日期及实际支持路径、Anthropic 历史正文、14 个每日来源及 llama.cpp 的按需触发。有界排除抽检：DINOv3/Gemma 两个窗外发布、Qwen 权重提交与可见性、窗外的运行时构建，以及 08-15、08-16、08-18 原榜对照；没有把普通样本当机构全目录复核。初稿漏写的 F32 路径已修正，Vulkan 只核防御边界。V3 一致性和本地引用检查通过，不代替语义验收。
