# Daily Research — 2023-10-08

**规范：** V3
**窗口：** 2023-10-07 ～ 2023-10-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:48:05+08:00

## 1. 结论

本窗验收一项工程事件：llama.cpp 的 KV 槽搜索修订明确了游标既是搜索提示，也是本批图的物理写入起点。改动修正回绕边界，但不会把零散空闲变成连续槽，也没有验证稳定提速。Ch47 已覆盖连续分配仍受碎片约束的结论，本次未改书。arXiv 查到的是周末常规停更窗，不把周五档搬进本窗；不能恢复的机构同期目录按 §5 保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)域检索；[官方 RSS](https://openai.com/news/rss.xml)共 1,481 个可解析日期条目，本窗空；前后为 10-03 DALL·E 3 card、10-11 合同案例 | 受阻 | RSS 切片已查；10-10 Research 历史回放 429，缺同期 Research 原目录 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)现目录及 10-05～10-09 官方域补检；字典学习 10-05，Sycophancy 10-23、Constitutional AI 10-24 均窗外 | 受阻 | 10-12 Research 近邻回放 429，缺同日索引或具名原公告 |
| SRC-GOOGLE-AI | [Pubs](https://research.google/pubs/)、[DeepMind](https://deepmind.google/research/)；[十月 Blog p2](https://research.google/blog/2023/10/?page=2)已跨窗；DeepMind 日期查得两张图算法题录，核确版及 OpenReview | 受阻 | Blog 命中边界与两条题录已处理；无同期 Pubs/DeepMind 整体目录 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[官方索引 p10](https://ai.meta.com/global_search/?page=10)及 [Stable Signature](https://ai.meta.com/blog/stable-signature-watermarking-generative-ai/)前邻 10-06 原公告 | 受阻 | 10-04 历史回放 429；无证据将该原公告归入 10-07，也不能由邻卡代当天 FAIR 清单 |
| SRC-QWEN | [Blog 末页](https://qwenlm.github.io/blog/page/9/)与[旧仓发布](https://github.com/QwenLM/Qwen)邻近边界 09-25 Qwen-14B、10-17 Int8，跨过目标窗 | 已检查 | 无：限公开题录与明确版本事件，不称全部 Git 日志已扫 |
| SRC-DEEPSEEK | [官方 News](https://www.deepseek.com/en/news/)现目录；历史锚的最近官网档为 2023-11-07 | 受阻 | 需本窗研究/模型发布原目录，后邻产品页不代 10-07 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)现目录；历史锚最近是 2026-03 | 受阻 | 需同期 Kimi/Moonshot 技术发布存档或具名模型项目的公开回执 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复后查，不作零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现目录与[官方沿革](https://www.zhipuai.cn/en/about) | 受阻 | 2023 已有 ChatGLM；现目录和年表不能证明 10-07 当日研究切片 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)最近存档 2025-08；官方团队历史仅确认 2023 年成立 | 受阻 | 缺 10-07 同期技术目录或具名公开制品，不把同名论文作机构发布 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)现入口，[三季度公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-third-quarter-2023-results)只就 ERNIE 4.0 给出 2023-10 月 | 受阻 | 缺同期博客或原发布的可核日期，不用月份代日 |
| SRC-XIAOMI-MIMO | [小米发行人中报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记 2025-04 引入首个开源推理模型 MiMo；与 [MiMo-7B-Base 仓记录](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base)对照 | 不适用 | 只针对注册的 MiMo 研究来源，不推断小米当时其它路线 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)现目录及早期具名新闻，历史锚无近邻 | 受阻 | 缺能定位目标日的早期官方研究发布 |
| SRC-ARXIV | 官方周末公告制度、[窗内 CS New 原榜存档](https://web.archive.org/web/20231007141030id_/https://arxiv.org/list/cs/new)和 AR/CL 分榜样本；DataCite 窗内新登记 0，邻批正控有结果；见[原始记录](../_sources/daily-20231008/DISCOVERY.md#arxiv-周末公告核验) | 已检查 | 未见常规当窗 New/Cross/Replacement；受限回放不用于断言不存在特别公告。若取得例外通知则定点重开 |
| SRC-LLAMA-CPP | [具名 KV 合入](https://github.com/ggml-org/llama.cpp/pull/3493)、10-06/07 相关提交邻段与 [LLaVA PR](https://github.com/ggml-org/llama.cpp/pull/3436) 的本窗/窗外事件；查精确差异与日期 | 已检查 | 限当窗触发的 KV 和多模态兼容性；无本窗独立性能复现、合入后完整回归或全仓 release 扫描 |
| SRC-OPENREVIEW | 定点核 DeepMind 两条同题 [General Graph Random Features](https://openreview.net/forum?id=viftsX50Rt) 和 [Repelling Random Walks](https://openreview.net/forum?id=31IOmrnoP4) 公开题录 | 已检查 | 同题 `odate` 均为 10-13 16:17:52.796Z，不将前期提交当公开 |
| 表外：[LLaVA 作者项目](https://github.com/haotian-liu/LLaVA) | 仅核 1.5 两个模型的确版提交记录、#480 和 v1.1.0 release；与 llama.cpp 移植分开 | 已检查 | 本窗无可证新 artifact；模型仓的提交不单独证明公开时刻 |
| 补检：[HF Papers](https://huggingface.co/papers/date/2023-10-07) | 历史日 API 返回空数组，仅作为辅助线索 | 已检查 | 不代 arXiv 或机构原始发布覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #3493：KV cache slot search improvements](https://github.com/ggml-org/llama.cpp/pull/3493#event-10577249731) | 2023-10-07 | 修正连续分配的回绕记账，并使游标复用与本批 K/V 写入起点共用明确边界；2 + 2 + 2 = 6，因正确性信号定点深入 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47：KV Cache 为什么会碎片化](../../../../books/part-05-inference-system/47-pagedattention.md#kv-cache-为什么会碎片化)；版本细节只留日报 |

## 4. 证据与知识整合

### [llama.cpp #3493：KV cache slot search improvements](https://github.com/ggml-org/llama.cpp/pull/3493#event-10577249731)

**日期与事件。** PR 原始页面数据把合入时间和 [SHA 补丁](https://github.com/ggml-org/llama.cpp/commit/9ca79d5cbbc8d43f2bff951404b6a40ff1ee3788.patch)绑定为 `2023-10-06T16:10:13Z`、`9ca79d5cbbc8d43f2bff951404b6a40ff1ee3788`；北京时间 10-07 00:10:13。合入前的 PR 提案在窗外，不能把它当同日首次公开机制，也不声称打包发布或部署。

**机制与正确性。** [确版 llama.cpp](https://github.com/ggml-org/llama.cpp/blob/9ca79d5cbbc8d43f2bff951404b6a40ff1ee3788/llama.cpp#L1347)的 `llama_kv_cache_find_slot` 仍需找出 `batch.n_tokens` 个相邻空 cell。尾部容不下整批时，补丁先把剩余尾段 `n_ctx - head` 记入扫描预算、再将 `head` 归零；旧执行顺序会清零后才算，误计为整个容量。例：8 cells、`head=6`、需要 3 格时，该段计 2 而不是 8，并继续用回绕后的边界检查。移除序列时仅在该槽已无其它序列引用时给搜索提示，`seq_cp` 只新增已有 cell 的归属且把提示归零；查找成功后的 `head` 在图构造时是写入地址，不可再任意改作搜索提示，完成 decode 才按本批数量推进并规范化末端。没有搬运已有 K/V，也没有改变逻辑序列位置、分块映射或算子。

**性能边界。** 原 PR 作者报告试过 main、parallel、batched 和 perplexity，并在 3B、生成 8,000 tokens 的单次对照报告 29.56 与 29.21 TPS，同时明确可能属于随机波动、parallel 提示与生成条件也不可严格配对。硬件、精度/量化、输入长度、batch/concurrency 和 SLO 未在这份小对照中完整披露（Not Disclosed）；结果不能证明更少碎片、稳定加速或生产兼容。作者侧只读代码与公开反馈，无本机复现。

**Books。** Ch47 正文已区分总空闲足够与存在可写连续区间，以及 block table 怎样解除多段物理邻接要求；Ch45 相邻段把逻辑载荷、位置生存与释放分开。此版本把前一类分配的具体失败边界变得可观察，但没有改写这条长期分界，不提议把单版本的 cursor 实现写成常规原则。No Change。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 中机构旧目录在已试现入口、明确日期或邻近公告查漏及历史快照后仍未恢复。缺口只指向该机构和 10-07 BJT，所缺原件及可接受替代见[发现记录](../_sources/daily-20231008/DISCOVERY.md#机构停点与可恢复材料)。缺件不用于正面证据，不进入 Books，不支持无遗漏断言；只在取得同期原目录或带可核时点的具体公开事件后定点重开。arXiv 只有发现异常公告或落窗版本回执才重开，不机械补常规无公告日的 12 份题摘队列。混元仅在用户明确解除暂停时恢复。
- **窗外：** LLaVA v1.1.0 和 llama.cpp 端到端移植作者评论是北京 10-08；FastGen/Analogical Reasoners 的周六提交不属于本公告窗。只留对应入口，不写邻日、不搬动候选。

## 6. 复核

复核者：Codex / root（非本日作者）。

结论：通过

复读本日窗口、可用来源切片与停止点；复取 10-07 14:10:30Z 官方榜回放，新稿、跨列、替换的三个日期头均为 10-06；与含 2023 假日表的同期周末规则一致。仅核已恢复分区和例外条件，不以 DOI 新登记替代修订榜。机构缺件逐行核恢复条件，补小米发行人中报的「不适用」原证。

独立重取 #3493 的合入时钟、固定 diff 和确版调用点，分别验证游标回绕前记账、释放时只给真正空槽生成提示、图用返回游标定位 K/V 写入、以及完成后推进。仍要求相邻槽，不声称消除碎片或改善速度；与 Ch47 的实际分页读写责任一致，不改 Books。排除抽核覆盖三类四项：#3515 只改依赖版本，LLaVA 项目 tag 和运行时发布证据均出窗，两条 DeepMind 图算法只闭图核/PageRank 这组主题范围，不将其页标当 arXiv 公开时钟。未展开其它普通改动、未重跑软件，外档不足与未枚举范围留 §2/§5。
