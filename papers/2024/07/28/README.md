# Daily Research — 2024-07-28

**规范：** V3
**窗口：** 2024-07-27 ～ 2024-07-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:06:24+08:00

## 1. 结论

本窗确认 1 项版本化实现变化：llama.cpp `b3472` 将转换阶段计算的 Llama 3.1 分频段 RoPE 缩放因子写入 GGUF，再由推理的 Q/K 旋转实际读取。能加载旧产物不等于执行了新缩放。该构建和运行时边界仅留日报，未修改 Books。

arXiv 当日为周末，没有新常规公告；ICML 会期并不决定预印本首公开时间。两项有潜在方法贡献的 MI 工作坊稿，现有记录不能确定正文何时公开，隔离保留，不记作零命中或收录。

## 2. 来源覆盖

当日原始查询、日期交叉证据与停止点见[来源记录](../_sources/daily-20240728/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS 原条](https://openai.com/news/rss.xml)最近 07-24 规则奖励、07-25 SearchGPT；核目标日原 `pubDate`。 | 已检查 | Feed 有限时间切片无当日项。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当日限定，检查 [07-21 旧目录](https://web.archive.org/web/20240721121012/https://www.anthropic.com/research)与 [07-31 Circuits](https://www.anthropic.com/research/circuits-updates-july-2024)；工作坊不作新稿。 | 受阻 | 未恢复 07-27 历史目录。 |
| SRC-GOOGLE-AI | [DeepMind 论文页](https://deepmind.google/research/publications/page/4/)、[07 月 Blog](https://research.google/blog/2024/07/)查 07-25～29 日切片，及[当日本机构 ICML 列表](https://research.google/conferences-and-events/google-at-icml-2024/)。 | 已检查 | 仅已查目录、原件及具名活动，不是全量学术档。 |
| SRC-META-AI | [论文页 14](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14) 07-24→29 与 [07-23 Llama 3.1](https://ai.meta.com/blog/meta-llama-3-1/)的原件相邻切片。 | 已检查 | 不把机构日期标签当论文首次公开。 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml)原始 `pubDate` 查 06-07 至 08-08 发布段。 | 已检查 | 已查 Feed 没有当日项。 |
| SRC-DEEPSEEK | [API 发布日志](https://api-docs.deepseek.com/updates/#date-2024-07-25)及[作者组织](https://github.com/deepseek-ai)查相邻版本。 | 已检查 | 不等旧 Research 全档，已查范围无当日新增。 |
| SRC-MOONSHOT | [Kimi 平台日志](https://platform.kimi.com/blog/posts/changelog)相邻 07-10、07-31；[作者仓](https://github.com/MoonshotAI)限定长上下文和 Agent。 | 已检查 | 已查切片无当日新增。 |
| SRC-TENCENT-HUNYUAN | 整源及不可分割材料按用户指示暂停。 | 受阻 | 不访问、不计零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4 初稿](https://arxiv.org/abs/2406.12793v1)及[作者组织](https://github.com/zai-org)定日定位。 | 受阻 | 当日目录缺失。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)及[技术 Blog](https://seed.bytedance.com/en/research)按 2024 US/CN 游标查止点；[作者仓](https://github.com/ByteDance-Seed)限当日。 | 受阻 | 论文 US 47/52 可见，CN 空，现存 Blog 无当日原始条目。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)、[千帆 7 月变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B47%E6%9C%88)及作者仓。 | 受阻 | 旧技术目录缺失，服务日志不是替代。 |
| SRC-XIAOMI-MIMO | [首代官方模型仓](https://github.com/XiaomiMiMo/MiMo)创建于 2025-04-26。 | 不适用 | 本窗尚不适用。 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)、[作者仓](https://github.com/MiniMax-AI)，据具名模型和日期限定。 | 受阻 | 未恢复当日旧目录。 |
| SRC-ARXIV | [当窗 CS 回放](https://web.archive.org/web/20240726161543id_/https://arxiv.org/list/cs/new)与 07-26 正文 digest 一致；时代规则、CDX 和 v1 登记旁证相合。 | 已检查 | 无新常规公告，不表示其他平台无新稿。 |
| SRC-OPENREVIEW | 实际触发：ICML [MI](https://icml2024mi.pages.dev/) 与 [ICL](https://iclworkshop.github.io/) 具名条目，检查原文/版本、日期和主办方提交。 | 受阻 | 两个具名稿的最早公开正文日期未核；指定暂停对象未访问。 |
| SRC-LLAMA-CPP | 具名 GGUF 后发构建指向 [PR #8676](https://github.com/ggml-org/llama.cpp/pull/8676) 与 [b3472 发布](https://github.com/ggml-org/llama.cpp/releases/tag/b3472)，核 [合入快照](https://github.com/ggml-org/llama.cpp/commit/b5e95468b1676e1e5c9d80d1eeeb26f542a38f42)的转换及运行时差异。 | 已检查 | 只查这次兼容改动，不扫所有构建。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp b3472：Llama 3.1 RoPE 支持](https://github.com/ggml-org/llama.cpp/releases/tag/b3472) | 2024-07-27 | 将位置编码机制绑定到转换产物与运行时 Q/K 旋转；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体版本事实；[Ch13 `MODEL-POSITION-ENCODING`](../../../../books/part-02-model/13-position-encoding.md)已有匹配 checkpoint 与频率外推边界 |

## 4. 证据与知识整合

### [llama.cpp b3472：Llama 3.1 RoPE 支持](https://github.com/ggml-org/llama.cpp/releases/tag/b3472)

[PR #8676](https://github.com/ggml-org/llama.cpp/pull/8676) 创建于北京时间 07-25，[合并](https://github.com/ggml-org/llama.cpp/commit/b5e95468b1676e1e5c9d80d1eeeb26f542a38f42)与版本发布分别为 07-27 20:03:45、22:07:16。不是重新公开 Llama 3.1 架构：本次审阅的是它在指定版本的转换与执行契约。合入改动一端读取 `rope_type=llama3`，由波长区间生成频率除数并写入 GGUF 的可选 tensor；另一端取对应因子交给 `ggml_rope_ext`，供 Q/K 在同一约定下旋转。旧 GGUF 可缺该 tensor，因此读档成功不代表实际应用了分频段缩放。部署验收应绑定转换版本、GGUF 内的 `rope_freqs.weight` 张量和配置及实际执行的运行时，分别验证短窗和目标长窗；这不是模型新方法，也不承诺超过 8192 后的具体质量、跨后端一致或生产 SLO。未运行模型，作者 PR 中的定性描述不是独立测量。[Ch13](../../../../books/part-02-model/13-position-encoding.md)已有按 checkpoint 配置及有效长度验证的长期判断，未新增版本说明进 Books。

### 未计入本窗的工作坊活动

ICL 的三个 spotlight 已有 5 月同核心预印本；MI 的 Attention with Markov 同家族已于 2 月公开，主办方本日只改变海报所在场次。[当窗议程变更](https://github.com/apartresearch/ICML2024MI/commit/8a97d0a6019ed290155bd6cd9e7486301f4c6b95)与[初版论文](https://arxiv.org/abs/2402.04161v1)的证据角色不同。两个 MI 未定年日稿不以其后发论文补齐本窗。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言；只按以下条件定点重开：

- MI 的 [Circuit Hypothesis](https://openreview.net/forum?id=ibSNv9cldu)和 [SAE Board Games](https://openreview.net/forum?id=qzsDKwGJyB)：07-26 北京时间的[会议节目提交](https://github.com/apartresearch/ICML2024MI/commit/ee1503eb77f76e7537cdcb8b8d2f2a876b6fb27a)证明题名与链接，不证明公众可读时点；现行 forum 止于验证页、精确 note API 拒绝访问。可接受带可读原稿的当期快照、OpenReview 公众发布日期或作者带日期的原件；仅重开这两个家族和真实 owner 日，不写 Books、不计来源完整。
- Anthropic、Z.ai、Seed、ERNIE、MiniMax 缺 §2 所列当日技术切片：仅在恢复足以覆盖本窗的官方目录、完整分页或具名带日期原件时，定点重开对应来源。可见相邻记录不作无遗漏证据。
- 混元及不可分材料、指定 OpenReview 对象与替代路径按用户要求暂停；AI for Science 不在本次范围。前两项仅在用户明确恢复后重开，不因目录搜索扩大。

## 6. 复核

复核者：`/root/jul28_review`（非作者）。
结论：通过

核对 14 个日源及 2 个实际触发入口，复验原榜 digest、时代公告规则和本窗 v1 登记，确认仅为无新常规 arXiv 公告。核唯一入选项的 PR 与发布时点、精确合并 diff、Q/K 和 CPU 频率因子消费，以及 Ch13 既有配置边界。分层抽检 8 个窗外家族并核 ICL/MI 议程变更及 PMLR 正式放卷；两个未定日 MI 稿与五个机构历史档案缺口均独立隔离。未遍历整个会议论文目录、未访问暂停对象或其替代路径、未运行推理复现。候选标题/链接与证据对应问题已修，V3 和 diff 空白检查通过。
