# 2023-12-10 Daily：日级独立复核

复核者：Codex `01a25b21-8dc4-7211-8437-fa0c96534b52`，未参与本日作者工作。初核发现一项遗漏，作者已补正；最终差额复验见末节。

## 待作者处理：当窗 Mixtral 移植的路由语义

- [上游请求 #4381](https://github.com/ggml-org/llama.cpp/issues/4381) 的 GitHub API `created_at=2023-12-08T18:20:09Z`，落在 12-09 BJT。它只是请求而非实现。定向读完该窗内讨论：[转换脚本链接](https://github.com/ggml-org/llama.cpp/issues/4381#issuecomment-1847948494) 发布 `22:58:01Z`，其后 `23:06:58Z` 已复引相同 SHA；[实际 `2dd8944` 差分](https://api.github.com/repos/lxe/llama.cpp/commits/2dd894447e20af49f3f07b78136ecc6051e01fcb)只做转换、架构常量和张量映射，不提供运行时支持。同 issue 的 fork 链接所在评论在窗后编辑，不能拿其首发时间证明 fork 链接当时已公开。
- 独立的公开证据是 [DiscoResearch PR #1](https://huggingface.co/DiscoResearch/mixtral-7b-8expert/discussions/1) 及其[原始事件 API](https://huggingface.co/api/models/DiscoResearch/mixtral-7b-8expert/discussions/1)：12-09 `01:28:44Z` 打开，`01:28:45Z` 记录提交 `36895657ceb8b36d400804a084468668deee6686`，`01:43:05Z` fork 作者回复确认原方案及不确定性，`01:52:13Z` PR 作者发初测并合并。逐行比对该 SHA 与父版 `b69447778ffac5a22f6342d48f9453e6af3389b7` 的 `modeling_moe_mistral.py`：路由从全专家 softmax 后取 top-k 改为先取 top-k、仅对入选分数 softmax；同一 PR 还移除了专家 forward 的设备搬移。固定 logits 且忽略并列/数值细节时排序不是增量，入选权重总质量与输出缩放才是差别。三项社区初测没有完整评估协议，不能当受控收益、官方路由复现或端到端性能。
- [独立 fork 精确差分](https://api.github.com/repos/dzhulgakov/llama-mistral/commits/00ab193ec4a8f7702f952d3438951765063eb00f) 的 committer 为 `12-09T02:26:39Z`，这一差分只变归一化位置；不把提交字段本身当公开时钟。其作者[公开回应](https://twitter.com/dzhulgakov/status/1733330954348085439)经官方 syndication 查得 `12-09T03:41:17.000Z`，说明当时仍存在相反实现线索及输入格式敏感性。推荐准入的只是「移植中选中专家集合与混合归一化应分别核验」这一可证设计边界；请作者按合同给出筛选、证据、Books 处置，若关闭也须给出具体重复或贡献理由。此线索不是 Mistral 的正式 12-11 发布，也不把社区实验记为官方 llama.cpp 支持。普通转换脚本及功能请求可排除。

## 已核范围，不需重做

- 两份[日内旧榜](https://web.archive.org/web/20231209050809id_/https://arxiv.org/list/cs/new)和[右界旧榜](https://web.archive.org/web/20231209154733id_/https://arxiv.org/list/cs/new)重放均 200；三个栏头为 Fri, 8 Dec，解析出的 636 对 `(编号, arXiv ID)` 匹配相同顺序。重做精确 DataCite 查询，目标窗 0、邻居阳性 864（抽取的五项均 `arxiv.content`）；只支持常规 CS 批次与指定登记谓词，不扫 636 条旧名单或宣称其它分发为零。
- 两组主线日期：Mistral 原帖的官方 syndication 重取 `2023-12-08T15:44:17.000Z`，即 12-08 BJT 23:44:17；[正式 llama.cpp PR #4406](https://github.com/ggml-org/llama.cpp/pull/4406) API 确认 `12-11T10:35:42Z` 开、`12-13T12:04:25Z` 合并；同名定点搜索的 #4428 也在窗后。Bellman 的 DeepMind 目录确标 12-09 且只链 arXiv；独立重放 12-13 CS Cross-list #409，并重取 DOI 登记 `12-13T02:39:31.000Z`、`arxiv.content` / `findable`，没有本窗可证独立正文。保留作者精确重开条件，不将目录标签升级为公开全文。
- 通读[机构实际停点](INSTITUTIONS.md)，按来源形态重取抽样：历史 OpenAI Research 331,354 bytes 和 Meta Research 244,977 bytes 均确为索引但非逐日全集；Anthropic Index 确为窗前；Google 月博客 12-08/12-10 夹界；Seed US API 确为 `total=12` 而返回 11 项、无次页；MiniMax 近现代尾页不替 2023 研究档。分支、日志和年表边界按作者原件与停点保留，未逐一重跑所有历史入口；混元未访问。没有 Books 写入可验收；不将机构缺口用作负面事实。

## 作者补正后的差额复验

- 回读 [§3](../../10/README.md#3-候选与判断) 和 [§4](../../10/README.md#4-证据与知识整合)，本窗唯一候选是 DiscoResearch 公开 PR #1，12-09 BJT 归属与上述已核原件一致。父/子版本、同 logits 下集合不变但所选权重总量及混合尺度不同、设备搬移混杂和既有日期边界均保留；6 分材料因本次设计反例加深，不提高分数。没有采社区初测为归一化因果或官方实现。
- 核实际 [Ch21 路由定义](../../../../../books/part-02-model/21-moe.md#router-的-tensor-shape)、[top-2 数值例](../../../../../books/part-02-model/21-moe.md#一个-top-2-小例子)和[尺度验收](../../../../../books/part-02-model/21-moe.md#裁剪-expert-后剩余贡献的尺度与覆盖仍须验收)：从全专家概率 `0.60 + 0.20 = 0.80` 到集内权重 `0.75 + 0.25 = 1`，明确区分集合、混合权重及输出尺度，不需要再写 Books。§5 仅保留外部终态限制；复用初核实证，不重跑来源。
