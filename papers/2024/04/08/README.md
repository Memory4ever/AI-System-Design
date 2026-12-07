# Daily Research — 2024-04-08

**规范：** V3
**窗口：** 2024-04-07 ～ 2024-04-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:59:45+08:00

## 1. 结论

本窗收录并审阅 1 个工程家族。llama.cpp 的 SYCL 后端补上多种既有 IQ 量化格式的解量化、点积与执行分派，同时明确拒绝一种不满足原 kernel 假设的高维输入。变化在于哪些格式、算子和形状组合可以交给后端，不是新量化方法或多批次加速。Ch49 已覆盖这项发布验收原则，本次不改 Books；没有编译、实机或性能复现。

北京时间 04-07 无 arXiv 常规公开批。机构归档缺口单独隔离（§5）；不能由当前可见条目推出这些机构当天没有其他发布。

## 2. 来源覆盖

日期原件、筛选和停止范围见[发现记录](../_sources/daily-20240408/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及 [RSS](https://openai.com/news/rss.xml)；将 `pubDate` 转北京时间，可见 04-05 Klarna 与 04-14 OpenAI Japan 之间无条目。 | 已检查 | RSS 不作全站历史备份。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[新闻归档](https://www.anthropic.com/news?subjects=alignment)，补查限定日期的研究、模型和 Agent 线索；具名可靠性文章为 04-02，Circuits Updates 为 04-26。 | 已检查 | 仅覆盖可见档和有界属域检索。 |
| SRC-GOOGLE-AI | [DeepMind News p9](https://deepmind.google/blog/page/9/)的 3 月 SIMA 和 4 月 AI 助手研究；[Google Research 3 月](https://research.google/blog/2024/03/)／[4 月](https://research.google/blog/2024/04/)原档夹核，4 月可见最早条目为 04-09；出版目录仅补当窗主题线索。 | 已检查 | 新闻目录不是机构论文全集。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)和 [Blog p8](https://ai.meta.com/blog/?page=8)历史切片，03-20 SceneScript 与 04-11 OpenEQA 夹核；MTIA 原文为 04-10。 | 已检查 | 无具名本窗发布；不外推完整历史。 |
| SRC-QWEN | [官方 Blog p8](https://qwenlm.github.io/blog/page/8/)在 04-02 32B 至 04-16 的历史切片；复查 32B base/chat 官方工件的列表日期。 | 已检查 | 公告与工件提交分别判断；未见当窗事件。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[官方更新日志](https://api-docs.deepseek.com/updates/)及 VL/V2 具名工件，未恢复本窗历史公告段。 | 受阻 | 缺当日官方技术档。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)可见旧端未到 04-07；[官方组织](https://github.com/MoonshotAI)只补具名早期长上下文线索。 | 受阻 | 缺当日平台技术档。 |
| SRC-TENCENT-HUNYUAN | 用户既有暂停；未访问其站、仓或等价入口。 | 受阻 | 明确恢复授权后才查。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)“全部”、[发布说明](https://docs.z.ai/release-notes/new-released)以及 GLM-4、CogView3 具名锚点。 | 受阻 | 不能恢复本窗发布段。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及官方 2024 API；论文 token 0/20/40、博客 0/20 各查至 `has_more=false`，实返 49 条的 `PublishDate` 转北京均不在本窗。 | 受阻 | 论文实返 47/52、博客 2/31；差额不能记零。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓](https://github.com/PaddlePaddle/ERNIE)和季度官方披露只作有界线索。 | 受阻 | 缺当日技术目录；季度信息不能替代。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[首代项目仓](https://github.com/XiaomiMiMo/MiMo)和 2025-05 作者技术报告定界。 | 不适用 | 本窗尚无 MiMo 来源世代。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)／[英](https://www.minimax.io/blog)站、[组织](https://github.com/MiniMax-AI)与 [Agent 技术博客](https://agent.minimax.io/docs/techblog)，具名 [abab6.5](https://www.minimax.io/news/abab65-series)原文为 04-17。 | 受阻 | 缺当日官方技术历史档。 |
| SRC-ARXIV | [官方日程](https://info.arxiv.org/help/availability.html)及 [04-05](https://web.archive.org/web/20240405043353id_/https://arxiv.org/list/cs/new)／[04-08](https://web.archive.org/web/20240408225509id_/https://arxiv.org/list/cs/new) CS 原榜夹核。 | 已检查 | 仅判常规批；两侧条目不计入本窗。 |
| SRC-LLAMA-CPP | 触发：SYCL IQ 算子兼容性修订。[历史提交切片](https://github.com/ggml-org/llama.cpp/commits?after=22f281aa16f44d8f6ec2c180a0685ff27e04e714+804)只核该 PR 及关联的代表性兼容性/接口线索。 | 已检查 | 精确 PR、patch 和 commit 记录可核；不扫全部 tag。 |
| SRC-TENSORRT-LLM | 定点核 [#1413](https://github.com/NVIDIA/TensorRT-LLM/issues/1413)的 24.03 容器兼容线索；本窗只见用户报告，无受支持接口或发布变化证据。 | 已检查 | 不把 issue 日期当作 release 日期。 |
| 补检：[Hugging Face](https://huggingface.co/) | 定点回查 NeuralSynthesis-7B 的榜单修订与原卡，不扫描平台目录。 | 已检查 | 当窗修订不足以归因模型合并收益。 |

其余按需源未出现需扩开的当窗触发；未扫每周来源或使用 Catchup，未访问暂停的 OpenReview 路径及等价入口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #6521：SYCL IQ 算子兼容性](https://github.com/ggml-org/llama.cpp/pull/6521) | 2024-04-07 | 能读既有低比特格式不代表后端能执行 → 为具体 IQ 格式补解量化、点积分派和形状拒绝条件 → 按格式、实际算子与输入形状验收后端。2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantized-artifact-的-portability-必须包含-scale-semantics-与-kernel-path) |

## 4. 证据与知识整合

### [llama.cpp #6521：SYCL IQ 算子兼容性](https://github.com/ggml-org/llama.cpp/pull/6521)

以合入 [`d4f220a` 的最终差分](https://github.com/ggml-org/llama.cpp/commit/d4f220a5ccdc6308173c1a31fad21d7c3fbc96c1.patch)对照其父版本。旧 SYCL `supports_op` 对 `IQ4_NL / IQ2_S / IQ4_XS` 的相关矩阵乘直接返回 false；新版本为这些已有格式补 FP16/FP32 解量化分派与配对 `Q8_1` 的点积入口，也更新 `IQ1_S / IQ1_M` 等路径。接受条件不是读到类型名：[选择和拒绝逻辑](https://github.com/ggml-org/llama.cpp/blob/d4f220a5ccdc6308173c1a31fad21d7c3fbc96c1/ggml-sycl.cpp#L15773-L15811)在未强制 DMMV 的构建中，才在输入第二维为 1、内维对齐的分支给这些 IQ 类型选量化矩阵–向量路径；[后端资格检查](https://github.com/ggml-org/llama.cpp/blob/d4f220a5ccdc6308173c1a31fad21d7c3fbc96c1/ggml-sycl.cpp#L17630-L17656)对这组 IQ 的 `MUL_MAT / MUL_MAT_ID` 仍拒绝第二维为 1、但总行数大于 1 的输入。

这只能确认该提交里的执行分支和兼容性边界。补丁虽定义了 `MMVQ_MAX_BATCH_SIZE=8`，该版本未使用它，不能据此声称支持 8 路合批。另一个独立 hunk 让 bitonic argsort 将索引补到二次幂，并只写回真实列；不能把它归因给 IQ 量化。比较口径是同文件的父版本与合入版，没有可对照的设备实测、数值回归或吞吐结果；输入转 `Q8_1`、临时 buffer 和通用浮点回退的费用也不能从低位标签推出。没有编译、运行或验证具体 GPU。

已有覆盖：Ch49 的 “Quantized Artifact 的 Portability” 已要求把量化产物与实际 kernel、编译路径、目标硬件和行为回归绑定，并沿计算图核对逐算子类型与支持域。这个版本化例子印证而未改写该原则；不新增书稿或宣称跨硬件支持。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。当前可执行的本窗工作已收尾。

- **机构历史档**：只在能取得有日期的官方当天目录、原始技术正文或带公开日期的版本档时，定点重开 [DeepSeek](https://api-docs.deepseek.com/updates/)、[Kimi](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)或 [MiniMax](https://www.minimax.io/blog)在 §2 的对应行；目前的可见旧端、邻日工件和季度披露不能确定 04-07 的覆盖。
- **Seed 差额**：论文 [末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)差 5 条、博客 [末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)差 29 条。缺失条目的身份与公开日未知；取得补齐差额的官方分页原件或可核具名正文后，仅核该切片。
- **授权保留**：腾讯混元及指定 OpenReview 路径（含等价入口）维持暂停。只有明确恢复授权才定点重开，不计作覆盖。

窗外转接，不阻塞本窗：[llama.cpp #6513](https://github.com/ggml-org/llama.cpp/pull/6513) 和 [#6519](https://github.com/ggml-org/llama.cpp/pull/6519) 的最终合入均落北京时间 04-08，只给归属日作具名线索，未在本窗采纳结论。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

重核两侧 arXiv 原榜的榜头、分组条数与排程时区，常规发布没有落入北京 04-07；未把这个结论扩大为历史机构零发布。对唯一入选项重取 #6521 合入页与精确差分，核实当日归属及 IQ 路由和形状门槛。5 分按实际发布兼容性变化只加深该处：移除旧入口限制、扩充 dispatch、资格拒绝是不同层；宏定义不是实机支持。定点抽核 #6513 合入瞬间属于北京次日；其余文档/榜单邻例以发现记录审阅，不作无遗漏承诺。Ch49 实际正文已有逐算子支持域和跨后端验收，不重复写入。外部保留按 §5 隔离。V3、引用路径、Markdown 与空白检查通过。
