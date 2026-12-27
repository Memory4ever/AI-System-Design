# 2023-03-12 Daily：独立终审

复核者：Zeno（非日报作者、非 Books 写入者）

结论：通过。此处签的是 [3 月 12 日 Daily](../../12/README.md) 的语义验收；作者负责同步 §1、§5、§6 和完成状态。未编辑报告、代码或 Books，也未复现运行。

## 本窗和覆盖

- 窗口为北京时间 2023-03-11，UTC `[2023-03-10T16:00:00Z, 2023-03-11T16:00:00Z)`。独立重解析 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&output=json&filter=statuscode%3A200&from=20230310160000&to=20230311155959) 的实际 172 条与三组 digest，并用[首份](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new)、[中间份](https://web.archive.org/web/20230310175554id_/https://arxiv.org/list/cs/new)和[末份](https://web.archive.org/web/20230311155957id_/https://arxiv.org/list/cs/new)缓存原件重算。三份实际公告头都是 Fri 10 Mar，529 对「序号、arXiv ID」序列完全相同，New/Cross/Replace 起点为 1/286/329，未见下一页。只排除此旧批次，不逐项扫描。历史日历按纽约时区复算，03-10 09:00 与 03-13 08:00 北京时间分属 EST、EDT；周末无例行批次。[本窗 DOI 登记](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-10T16%3A00%3A00Z+TO+2023-03-11T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100)复查 `total=0`，不排除未恢复的非例行声明或更版。
- 对有影响的排除 [PaLM-E 后发博文](https://research.google/blog/palm-e-an-embodied-multimodal-language-model/)重算 Atom `2023-03-10T09:25:00.006-08:00` 为北京 03-11。跨日只按身份定点确认：[实际 03-07 公告](https://web.archive.org/web/20230307020249id_/https://arxiv.org/list/cs/new) #503 的 [v1](https://arxiv.org/abs/2303.03378v1) 已有混合连续输入、视觉/语言正迁移，及高层文本接低层策略的区分；博客示意和作者释义未新增可独立归因的对照，不重新计候选或修改 03-08 的状态。
- 分层抽查机构四种口径：OpenAI 可读 RSS 1,492 个可解析日期项中本窗 0；Meta Newsroom 有效空数组而 FAIR 无同期原目录，两个结论不互换；Seed 当前中文 API 四类别均 `total=0,has_more=false`，只限回填口径；GLM/ERNIE 具名仓响应为空，不能代替历史研究门户。另核 Anthropic、Google Pubs/DeepMind 的存档索引空并不等原站无条目；不声称校验这些目录无法访问的内容，也未恢复用户暂停来源。§5 对具名、同版本的新原件和非例行公告均给了定点重开条件；隔离不支持候选、书稿或无遗漏。

## 1 个家族：准入、确版和 Books

- 独立重读本仓 GH Archive 原事件记录与 GitHub commit/compare 原件：同一 repo ID `612354784`。建仓、建 `master` 为北京 02:58:01/02:58:30；push `27642928565` 为北京 03:47:47，`before=26c0846`、`head=7753280`，给初版和 README 的公开上界，不把 author time 当公告。push `27644878661` 为北京 05:46:59，公开 head 正是 `70bc0b8`；`27650537018` 为北京 18:27:04，head `f60fa9e` 的[实际比较页](https://github.com/ggml-org/llama.cpp/compare/007a8f6f459c6eb56678fdee4c09219ddb85b640...f60fa9e50afce35e7ebe1fedf34d4a9327353927)列 `ea977e8 → a5c5ae2 → 7211862 → f60fa9e` 四后继。因此 `007a8f6` 当窗已公开，18:27:04 只是这个证据提供的上界。
- 对读 [根版本](https://github.com/ggml-org/llama.cpp/commit/26c084662903ddaca19bef982831bfb0856e8257) `ggml.c`：`QK=32`，每组 16 bytes 码与 4 bytes float scale，等价 5 bits/值只计该张量表示。非转置支路先临时对 F32 输入量化，不代表 BLAS 也走低位点积；后者须编译启用 Accelerate/OpenBLAS、两输入连续且三个相关尺寸都至少 32，才解码权重后走 SGEMM。另有转置路径，本报告未把两个分支写成穷尽。早期 README 的 7B 自测没有等配置质量、吞吐或并发基线，不是验证结果。
- [RoPE 修订](https://github.com/ggml-org/llama.cpp/commit/70bc0b8b15b98dca23b28f0c8f5e34b27e424cda)对读 converter 与 `llama_eval`：从早期存入的固定维度转向 `n_embd / n_head`，同提交另有从 top-k/top-p 路径换为新 top-p 采样。[布局修订](https://github.com/ggml-org/llama.cpp/commit/007a8f6f459c6eb56678fdee4c09219ddb85b640)将每行连续 scale 区/码区改为块内交错，同时修改量化、反量化、dot/MAD 的字段定位，并给按张量归类选行/列的分片加载。支持「存储布局与计算路径是两份合同」；不证明旧制品可互读、输出变化单归因于 RoPE、或实机速度提高。2+2+2=6 有据；核心改动涉及正确性及兼容，按重要修订深入是恰当的。
- [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)正文已有 `b + m/g`、轴/组/物理布局联合约束；[共同消费者](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#格式字段与分组缩放必须有共同消费者)明确字段位置和算术路径不能由 checkpoint 名义位宽替代。现有论证已覆盖，无新书稿差异需要落实。若得到同条件实机对照或独立的新兼容证据，仅重开对应主张。

报告 V3 结构校验、关键本地链接与 scoped diff check 已复算通过；机器校验不作为上述判断的依据。
