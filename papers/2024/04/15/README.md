# Daily Research — 2024-04-15

**规范：** V3
**窗口：** 2024-04-14 ～ 2024-04-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:43:12+08:00

## 1. 结论

本窗无通过准入的候选（0 个家族，0 个达到证据审阅；Books 无整合）。OpenAI 当天宣布日语定制 GPT‑4，但没有公开足以解释其速度或质量差异的机制和对照。Idefics2 的生成配置及 llama.cpp 的 FlashAttention 竞态均有具名技术线索，但本日公开记录不能与相应精确版本充分绑定；作为 §5 保留项，而不是已审论文或已发布修复。

北京时间周日 04-14 无 arXiv 常规公告。美东周日晚的公告按北京时间属 04-15，不能因报告日为 04-15 就收进前一日窗口。这不意味着周日没有其他公开发布，也不覆盖不可恢复的机构历史段。

## 2. 来源覆盖

日期字段、原榜捕获与筛选依据见[发现记录](../_sources/daily-20240415/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 RSS](https://openai.com/news/rss.xml)按北京时间 04-11～04-18 过滤；唯一该段条目 [Introducing OpenAI Japan](https://openai.com/index/introducing-openai-japan/)正文与 RSS 同属 04-14。 | 已检查 | RSS 不作全站历史备份；厂商未披露日语版加速机制或可比对照。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment 新闻归档](https://www.anthropic.com/news?subjects=alignment)及限域当日模型、训练、可靠性线索；[Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024)页面日期 04-26。 | 已检查 | 仅可见目录和限域补检。 |
| SRC-GOOGLE-AI | [DeepMind 新闻 p9](https://deepmind.google/blog/page/9/)用 SIMA 与 04-19 AI 助手研究定界；[Google Research 四月档](https://research.google/blog/2024/04/)邻接 04-12、04-16，主题线索定点回原页。 | 已检查 | 所核新闻/发布切片不是论文全集。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)和 [Blog p8](https://ai.meta.com/blog/?page=8)的 OpenEQA（04-11）及后续 Llama 2 行业案例（04-15）夹核；两条标 04-14 的语音研究卡回查更早的原稿。 | 已检查 | 不把作者站收录日和 ICASSP 会期当首公开。 |
| SRC-QWEN | [官方 Blog p8](https://qwenlm.github.io/blog/page/8/)的 04-02 Qwen1.5-32B 至 04-16 CodeQwen1.5；只判断可见公告切片。 | 已检查 | 未将本窗之后的 CodeQwen 公告前移。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新日志](https://api-docs.deepseek.com/updates/)及 VL、V2 具名原件。 | 受阻 | 无法恢复覆盖本日的技术发布段。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)可见旧端 05-29；[MoonshotAI](https://github.com/MoonshotAI)只补具名长上下文与 API 线索。 | 受阻 | 缺本日官方技术历史档。 |
| SRC-TENCENT-HUNYUAN | 按既有暂停约定，未访问官方站、仓库或等价入口。 | 受阻 | 须有明确恢复授权，不计覆盖。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)与[发布说明](https://docs.z.ai/release-notes/new-released)，回查具名 GLM-4/CogView3。 | 受阻 | 无法恢复本日技术目录。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)及官方 2024 API；论文 token 0/20/40、博客 0/20，均到 `has_more=false`；实返 49 条 `PublishDate` 转北京时间不在本窗。 | 受阻 | 论文实返 47/52、博客 2/31；差额未知。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)，以季度官方披露作具名线索。 | 受阻 | 发布档缺失；季度披露不能替代日档。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[首代仓](https://github.com/XiaomiMiMo/MiMo)及 [2025-05 作者报告](https://arxiv.org/abs/2505.07608)定界。 | 不适用 | 2024 年本窗早于该来源。 |
| SRC-MINIMAX | [英文站](https://www.minimax.io/blog)、[中文站](https://www.minimaxi.com/blog)、[仓库组织](https://github.com/MiniMax-AI)与 [Agent 技术博客](https://agent.minimax.io/docs/techblog)定点查模型技术稿；[abab6.5](https://www.minimax.io/news/abab65-series)为 04-17。 | 受阻 | 缺当日官方技术历史档。 |
| SRC-ARXIV | [官方公告表](https://info.arxiv.org/help/availability.html#announcement-schedule)，以 [Fri 04-12 原榜](https://web.archive.org/web/20240412193638id_/https://arxiv.org/list/cs/new)／[Mon 04-15 原榜](https://web.archive.org/web/20240415045515id_/https://arxiv.org/list/cs/new)夹核；12 个合同分类共享常规公告时间边界。 | 已检查 | 两侧榜只作日期定界；Inheritune 命中定点验榜，不扫描邻日题摘。 |
| SRC-LLAMA-CPP | 定点核 [#6646](https://github.com/ggml-org/llama.cpp/pull/6646)的竞争条件与原分支、[#6670](https://github.com/ggml-org/llama.cpp/issues/6670)的 hipBLAS/Mixtral 正确性线索及相邻具体证据。 | 受阻 | #6646 当窗已公开的修复描述不能绑定后续重写 SHA，早版本差分未恢复；不影响其他线索处置。 |
| SRC-JAX | 定点核 [jax-metal #20750](https://github.com/jax-ml/jax/issues/20750)兼容性线索的原始事件字段。 | 已检查 | 首帖在北京时间 04-15；不是 JAX 发布或稳定性修复。 |
| 表外：[Hugging Face M4](https://huggingface.co/HuggingFaceM4/idefics2-8b) | 定点核 Idefics2 的作者发布与 [commit 元数据](https://huggingface.co/api/models/HuggingFaceM4/idefics2-8b/commits/main)及三个精确工件树。 | 受阻 | 04-14 生成配置的提交日期可证，当日公开可用性未证。 |

其余按需来源无本窗具名触发；未扫描每周来源，未使用 Catchup，未访问暂停的 OpenReview 记录或其等价入口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。日期或原版本证据尚未闭合的技术线索在 §5 单列；不评分或计为候选。

## 4. 证据与知识整合

无候选证据采用；不改 Books。关于编译路径的证据边界，[`INFER-TENSORRT-LLM` Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#overlap-的上限仍是资源和生命周期)已有等待各消费者结束后才能复用缓冲区、以及将同步与数值正确性分开验收的论点。本日线索不向其追加未经证实的实现归属或性能结论。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **FlashAttention 早期分支**：[llama.cpp #6646 的 04-14 北京时间评论](https://github.com/ggml-org/llama.cpp/pull/6646#issuecomment-2053746243)提到修复竞争条件，但 [当前可取的精确差分](https://github.com/ggml-org/llama.cpp/commit/359d0f565e63b1d1527e18919d68e23e83a9c1aa.patch)的 `committedDate` 是 04-17；原分支头 `7999f78` 精确工件在项目及作者 fork 均不可取，当前 CI 评论正文也经邻日编辑。只有能取回与该评论吻合且有本日公开记录的旧 PR head、推送事件附 patch、或旧 diff 的带日期存档时，才定点恢复本窗修订判断；不以 `authoredDate`、最终合入或修订后 CI 填补。
- **Idefics2 早期生成配置**：[3392312](https://huggingface.co/HuggingFaceM4/idefics2-8b/raw/3392312bb6134cef532fa72f57e27e9f9296a231/generation_config.json)的精确工件仍可读；提交时间属本窗，却不能从现在可访问推出当日已公开。取得当日作者公开链接、带捕获日期的 Hub 快照或对应可见性事件，且能绑定这一版本后，才重开模型工件事件；[04-15 作者发布](https://huggingface.co/blog/idefics2)和之后的论文不补写本窗。
- **机构历史切片**：[DeepSeek](https://api-docs.deepseek.com/updates/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)与 [MiniMax](https://www.minimax.io/blog)只在拿到具体 04-14 官方目录、带日期技术原文或相应官方发布快照时重查该段，不从邻日前后变化推测当日事件。
- **Seed 缺页**：官方 [论文 API 末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)缺 5 条、[博客 API 末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)缺 29 条，返回已终止但缺失身份不明；用官方缺页原件或精确具名正文定点恢复。
- **授权保留**：混元及指定 OpenReview 路径（含等价入口）未访问，只有明确恢复授权才重开，不算已覆盖。

窗外线索，不阻塞本窗：Mon 04-15 原榜中的 [Inheritune](https://arxiv.org/abs/2404.08634v1)、本窗之后的 [Idefics2 作者发布](https://huggingface.co/blog/idefics2)仅交真实归属日；没有搬动既有候选或在此采用结论。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

复核了两侧原榜与美东周日批到北京周一的边界、OpenAI 日语版本原公告的证据上限，以及 Meta 收录事件与更早原稿的身份区分。Idefics2 的精确配置确实可读，缺的是当日公开证据；llama.cpp 早期评论存在，但重写后的 patch 和 CI 不能证明本窗旧版本。反查工程失败报告的负对照及 Ch49 现有论点，未发现应纳入本窗的可证候选；修正了该论点的章节锚点。Seed 实返与声明计数差及其他未恢复目录保留在 §5，0 个候选不是零发布或全来源无遗漏。
