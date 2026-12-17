# Daily Research — 2023-12-10

**规范：** V3
**窗口：** 2023-12-09 ～ 2023-12-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:45:00+08:00

## 1. 结论

本窗为北京时间周六，常规 CS 榜仍为周五旧榜。独立复核从 Mixtral 具名线索补出一项社区移植，精确补丁改变了选中专家的归一化而非其数学排序。它不等于官方实现，也未证实评测提升归因；Ch21 已解释该边界。更早的权重和更晚的 llama.cpp 上游 PR 分开，Bellman 目录日期不足以确认本窗首公开正文。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | RSS 与[本窗历史 Research 实页](https://web.archive.org/web/20231208191435id_/https://openai.com/research) | 受阻 | 未取到可按日枚举的该日研究全集，实际卡片和 RSS 限定 |
| SRC-ANTHROPIC | 旧 Index CDX 只恢复早侧 12-07 页、具名官文也属窗外 | 受阻 | 需本窗日期化 Research 或本窗具名原件 |
| SRC-GOOGLE-AI | [月份 Blog](https://research.google/blog/2023/12/)夹窗相邻日期，无 12-09 条目；[Bellman 目录](https://deepmind.google/research/publications/42395/)本日标签早于其原榜 | 受阻 | 旧论文索引晚于窗，缺当窗可定原稿 |
| SRC-META-AI | [本窗 Research 快照](https://web.archive.org/web/20231208220847id_/https://ai.meta.com/research/)为实际精选卡，不可按日枚举；工程月档夹窗 | 受阻 | 缺同期研究记录 |
| SRC-QWEN | 官网旧博客夹窗，Qwen、Qwen-VL 指定分支无此段提交 | 已检查 | 限可见博客与项目路径 |
| SRC-DEEPSEEK | LLM 主线日切无提交 | 受阻 | 需同期研究正文或具名模型发布 |
| SRC-MOONSHOT | 现 changelog 晚于当期，旧根只有窗后 CDX | 受阻 | 需同期发布目录或原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复授权再开 |
| SRC-ZAI | ChatGLM3 指定主线日切实空；Research exact CDX 200 空 | 受阻 | 需同期研究正文或目录 |
| SRC-BYTEDANCE-SEED | US 2023 论文 11/12；可见相邻为 12-04、12-12 | 受阻 | 需未返回对象日期及同期 CN/博客原件 |
| SRC-BAIDU-ERNIE | [2023-12 千帆平台日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)12-08 后下一列 12-13；开发分支日切与旧研究 CDX 均空 | 受阻 | 需独立于平台表的旧研究目录 |
| SRC-XIAOMI-MIMO | 小米正式披露初代 MiMo 发布在 2025-04 | 不适用 | 仅此命名产品线 |
| SRC-MINIMAX | 中文末页最早 2024-10-23；目标期旧 Blog CDX 为空 | 受阻 | 需同期日期化旧目录或具名发布 |
| SRC-ARXIV | [05:08:09Z](https://web.archive.org/web/20231209050809id_/https://arxiv.org/list/cs/new) 与 [15:47:33Z](https://web.archive.org/web/20231209154733id_/https://arxiv.org/list/cs/new)实际均为周五旧榜，无本窗 CS 常规公告；同期规则和精确登记邻窗阳性对照见发现记录 | 已检查 | 结论仅约定 CS 常规榜；具名其它分发另按实际公开证据检查 |
| SRC-LLAMA-CPP | [Mixtral #4406](https://github.com/ggml-org/llama.cpp/pull/4406) 12-11 打开、12-13 合并；窗外 | 已检查 | 限本次具名移植；不将权重事件倒填为实现 |
| 表外：[DiscoResearch](https://huggingface.co/DiscoResearch/mixtral-7b-8expert/discussions/1) | 由本窗移植请求定点跟进；公开 PR 时钟和父子版均可查 | 已检查 | 只核社区移植，非上游正式发布或官方模型验证 |

入口、题摘和实际停止位置见 [发现记录](../_sources/daily-20231210/DISCOVERY.md)及[当窗机构补检](../_sources/daily-20231210/INSTITUTIONS.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DiscoResearch Mixtral 社区移植 PR #1](https://huggingface.co/DiscoResearch/mixtral-7b-8expert/discussions/1) | 2023-12-09 | 入选专家身份相同时，改变打分分母会改变其聚合；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 路由与合并](../../../../books/part-02-model/21-moe.md) |

## 4. 证据与知识整合

### [DiscoResearch Mixtral 社区移植 PR #1](https://huggingface.co/DiscoResearch/mixtral-7b-8expert/discussions/1)

[公开事件](https://huggingface.co/api/models/DiscoResearch/mixtral-7b-8expert/discussions/1)给出 12-09 01:28:44Z 的打开、次秒的确版代码和 01:52:13Z 初测/合并，与更早权重发布、窗外上游合入不重计。对比[精确父版](https://huggingface.co/DiscoResearch/mixtral-7b-8expert/blob/b69447778ffac5a22f6342d48f9453e6af3389b7/modeling_moe_mistral.py)、[补丁版](https://huggingface.co/DiscoResearch/mixtral-7b-8expert/blob/36895657ceb8b36d400804a084468668deee6686/modeling_moe_mistral.py)，先对全体专家 softmax 再取 top-k，被选权重之和可能小于 1；先取前 k 个 logits 再在集合内 softmax 的和为 1。在同一 logits、忽略并列和有限精度的条件下，专家集合不变，但加权输出的尺度会变。不能用「两边都是 top-2」判断迁移等价。

补丁同时去掉各 expert forward 的设备搬移，讨论的三项初测缺控制和完整协议，不能归因于 softmax、哪个路由一定正确、不同硬件上的性能或线上 SLO。不得将此实现称为官方 Mixtral 或 llama.cpp；[上游请求](https://github.com/ggml-org/llama.cpp/issues/4381)和仅转换张量的脚本不另作运行时成果。[Ch21](../../../../books/part-02-model/21-moe.md)已分开选中集合、权重、负载，并用计算例解释在集合内归一化；该历史移植例验证为何要核这一接口，不改变现有推导和训练语义，不写书。

## 5. 缺口与下一步

- **本窗终态保留项**：[机构日期、原件和定点重开条件](../_sources/daily-20231210/INSTITUTIONS.md)分源记录；Google 的 Bellman 需当窗可证公开的同版正文，Seed 需缺失条目，混元维持暂停。以上不支持正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Codex `01a25b21-8dc4-7211-8437-fa0c96534b52`，非本日报告作者。

结论：通过

[独立回执](../_sources/daily-20231210/REVIEW.md)记录本窗两份 CS 旧榜、登记邻窗阳性对照、机构分层抽样和具名事件边界，不主张无遗漏。初核遗漏的 Mixtral 社区 PR 已补；[差额复验](../_sources/daily-20231210/REVIEW.md#作者补正后的差额复验)确认唯一候选的精确父子版本、路由机制和评价边界，Ch21 已实际覆盖，无 Books 写入。窗外事件归属不变，机构缺口按 §5 隔离。V3 结构与一致性校验通过，不代上述语义复核。
