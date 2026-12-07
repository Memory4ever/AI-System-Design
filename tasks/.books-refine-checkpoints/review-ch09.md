# Ch09 独立实读语义复核

## 范围与独立性

- Owner：`WORLDVIEW-SYSTEM-EVOLUTION`；仅修改 `books/part-01-worldview/09-ai-system-evolution.md` 和本收据。
- 已先完整读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只采用顶部当前 Books 授权，不以旧研究任务恢复为授权。
- 初始正文 270 行逐段实读，包含开篇、系统考古、七阶段、Ops 边界、瓶颈表、五条横轴、控制闭环、知识树接口、自检、小结；来源尾 259–270 行也已读取，未继承其中旧 Review 的通过结论。未读取旧作者/审读收据或 todo 的通过结论。
- 邻章只定点读取 Ch08 411–462 行（工程含义、知识树接口、自检与小结）及 Ch10 1–69 行（开篇、方法和长期约束）；不声称实读两相邻整章。
- 本章没有剩余未读机制段。修后读回开篇/系统考古、Serving→LLM Runtime→治理接口及小结/来源尾；其他未改段已在修改前完整实读。

## 具体语义判断与窄修

1. 原文已声明阶段不是必经阶梯，但开篇“随后依次”、总结“复现之后需要扩展计算”和系统考古四轴箭头仍暗示线性接替。现将瓶颈条件化，把四轴改为共存对象/身份/责任的枚举，并明确在线交付不要求先有分布式训练集群。七阶段、所有对象和后文适用边界保留。
2. 原 Direct Evolution 例子把离线与在线交付普遍当作直接演进，实际二者可以长期共存；换成一个明确保留原处理逻辑、将同一训练长脚本扩展为显式 Pipeline 的局部设计例子。它不是厂商或技术谱系的历史断言。
3. LLM Runtime 的原段落主要列调度/内存技术名。补一段最小机制链：迭代边界进出 batch → 并发仍受 KV 容量约束 → 逻辑 KV 与物理块映射和按需分配 → 块表/kernel 管理代价 → 并发收益不等于延迟保证；开头限定自回归 Transformer，避免把 KV/Prefill-Decode 形态泛化到所有生成路线。原有 prefix reuse、speculation、parallelism、admission control 名称全部保留，完整机制 owner 仍在 Ch46/47 等后续章节。

## 未改段的实读结论

- 单机→Pipeline：旧脚本在探索时反馈快；复现/协作要求显化输入身份、产物和执行记录；原有路径缓存失效反例有效，保留。
- 分布式：先给装不下/期限不足的压力，再列 DP/TP/PP/ZeRO 切分对象，接优化语义、通信/恢复和集群调度责任。这里是世界观层的责任说明，不重复后续分布式训练推导，也没有用无条件速度收益代替代价。
- Serving：先区分离线任务与在线 SLO，再讲生命周期、skew、线上质量反馈；未把 HTTP 200 写成质量验收。
- 治理：多团队策略冲突引出稳定控制对象，再给抽象过薄/过厚的两侧代价；并非“工具 Portal = 平台”。
- Agent：文本发布与真实工具调用边界分开；受执行器强制的 policy、权限和 durable state 才是运行约束。控制闭环末尾区分回滚、补偿与不可逆损失，未把外部行动静默套用部署回滚。
- Ops 边界及横轴表保持分层/复用而非三代替代；Ch08 能力组合→本章生产交付责任→Ch10 约束驱动情景的交接成立。本章不需要独立公式；关键是计算/内存/状态约束、实现对象及取舍同链，详细数学由既有机制 owner 承接。

## 定点来源核验

仅为新增 LLM 概述核验 [PagedAttention 原始论文](https://arxiv.org/html/2309.06180v1) §2.3、§3、§4.1–4.3：iteration-level 进出 batch、KV 限制 batch、非连续物理 KV 块、block table、按需分配及配套 kernel。未引用论文 benchmark 数值，未声称当前 vLLM 各版本实现或收益相同；不是旧论文全量重审或 Research 恢复。

## 保全与验证

- 本轮修改前 SHA-256：`feb2c95251d3ecbac00efaa698420ae3e7d12154af370cef9422e9407a3f9aa7`，与 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-01-worldview/09-ai-system-evolution.md` 字节一致。
- 对当前快照的逐差异读回完成：仅上述语义替换和一段新增；不存在整节删除。原有 8 个 fenced blocks 全保留，只有“系统考古”一个块把不当时间箭头改为并列并重命名身份维度；其他 7 块逐字相同。
- 对实际 git index 内容也已读取和比较：现存全部标题保留，原来源尾逐字保留。相对 index 的 diff 还含本轮启动前已有修改，不能都归到本审读名下。
- 脚本核对：snapshot/index 标题序列一致；metadata 前 9 行与 snapshot 一致；Review notes 全尾与 snapshot/index 均逐字相同，六个原来源保留；16 条 fence 配对，3 个 Markdown 本地链接目标均存在；无机制正文置于 Review notes 后。
- `git diff --check -- books/part-01-worldview/09-ai-system-evolution.md` 通过。初次只读脚本因环境无 `node` 未运行，随后改用已有 Ruby 完成上述核对，未安装依赖或改项目环境；不把失败的 node 调用当校验通过。
- 只做本章限定 Markdown/链接/diff 核对，没有宣称全库检查或运行性能验证。没有 stage、commit、push，也没有修改相邻章、State、todo 或 plan。
- 最终正文 272 行；SHA-256：`d000a026d2f4a08efca1044b5cfabe47318b127b545b26177e8d48412dc091ba`。

限制：首轮最初原始全文基线已丢失。本收据只证明相对本轮当前快照及可见 index 的具体差异与保留事实，不能证明首轮此前绝对无损，也不据格式、链接、行数或标题不变推出语义通过。本章语义结论来自上述实际阅读。
