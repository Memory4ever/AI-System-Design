# Ch15 第二轮独立语义复核

## 范围与实际阅读

- Owner：`MODEL-MULTI-HEAD-ATTENTION`；仅写 `books/part-02-model/15-multi-head-attention.md` 与本收据。
- 已完整读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；LEARNING_STATE 仅采用顶部 Books 授权，不据研究历史恢复任务。
- 对启动时 Ch15 全部 550 行（包括机制正文与末尾来源注）逐段实读：单头瓶颈、QKV/concat/O shape、head 分化、MHA/MQA/GQA、参数与 KV、表示/归一化分支、head 宽度与执行预算、非对称 KV/联合低秩/静态 gate、TP/latent 分片/多执行路径、诊断/换基/剪枝/ensemble、恢复与条件 steering、结尾与所有 Review notes。未读取作者或旧复核收据/todo 作为判断依据。
- 必要接缝实际读到 Ch14 末尾机制与 879–913 的正文交接、Ch16 开篇至标准 FFN/扩维及小例子；Ch19 仅定点确认显式 KV/latent owner 接口，不改其他章节。

## 语义判断与最小修复

1. 开篇“head 数增加也增加投影/KV”混淆固定总宽与固定每头宽度。改为条件化表述，并补固定 `H*d_h=d_model` 下参数/缓存主项不增、dense 主乘加不增但逐 head softmax/物化 scores 与 kernel 成本仍变的推导。
2. 单头瓶颈不应被读成单头只能表示一种关系。补其仍合理的质量/读取条件，以及多头新增的是同一 Query 对不同 Value 子空间独立用权。
3. GQA 示例只有分组映射，缺读取算子与单步消费接口。补 `g(h)`、整除前提、每 Query 独立 softmax、Prefill/Decode 的逻辑 shape 和共享 KV 的物理复用边界；明确 KV 比例不等 QK/PV 或整层速度比例。
4. 后文反复比较 MLA/rank/矩阵吸收，却没有 MLA 前置机制。补最低限度的共同 latent、QK/VO 线性吸收与 RoPE 旁路；只读必要 primary：[DeepSeek-V2 v5 §2.1.2–2.1.3](https://arxiv.org/html/2405.04434v5#S2.SS1.SSS2)。未引入其性能宣传、全模型质量结论或新研究集成任务。

其余研究分支已分别交代改变的自由度、数学/消费接口、训练或近似条件、预算和反侧；本轮不因文段较密而删除有效机制或旧方案。Ch14 的单路由遗留问题能进入 Ch15 的并行读取；Ch15 合回 hidden 后进入 Ch16 的逐位置非线性，未发现需要跨 owner 写入的接缝冲突。

## 写后读回与机械证据

- 已实际读回全部修改段及前后完整自然单元：开篇/单头条件、head 成本→GQA→参数/KV→表达资源、非对称 KV→MLA 前置→Tucker/窄表示→静态 gate/TP，并核 14→15→16 交接。不是以格式校验替代语义实读。
- `git diff --check -- books/part-02-model/15-multi-head-attention.md` 通过。
- Markdown fence 共 38 行、成对；2 个本地 Markdown 链接目标存在。新增 primary 精确页面已实际打开并读到采用节；未全量刷新旧外链。
- Ruby 机械核验：全部 `source-family` 出现序列相对本轮快照完全一致；`## Review notes` 起至末尾逐字节一致。
- 示例独立重算：GQA 组映射 `[0,0,0,0,1,1,1,1]`；投影参数比 `0.625`、KV 比 `0.25`，保持原推导。无代码执行或 GPU benchmark 声称。
- 初次尝试 Node 检查因宿主无 `node` 未执行，已用 Ruby 完成同等只读检查；未安装依赖。

## 保全与验收限制

- 本轮启动 Ch15 与 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/15-multi-head-attention.md` SHA 均为 `28445535f5ef5f17e81b00bb39a9db112d52a8f35e3c611d6abe8b297a68951e`。
- 相对该快照，仅纠正开篇一行并增加前置/推导段落，原代码块、研究机制、来源与 notes 保留。首轮完整原始基线缺失，本收据不授首轮或更早历史“全无损”。
- 本轮是全章叙事与采用条件的独立语义复核；没有逐篇重查全部旧论文版本/证明、实现或实机复现，不将旧来源注的历史审阅状态当本轮重新取得的事实。
- 最终 Ch15：562 行；SHA-256 `9047848fd7cdbb36dd20956f593f65c38a735a690d5b0cd67b0d4c8c9da136a4`。
- 未改 State、todo、研究文件或其他章节；未 stage、commit、push；保留运行前索引及工作树修改。

结论：本章已完成本轮实际全章阅读及上述最小修复后的语义复核；未授其他章或全书通过。
