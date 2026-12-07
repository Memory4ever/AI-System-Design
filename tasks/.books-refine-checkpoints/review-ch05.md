# Ch05 独立语义复核

- Owner：`WORLDVIEW-REPRESENTATION`；范围仅 `books/part-01-worldview/05-what-neural-networks-learn.md` 与本收据。
- 已完整重读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只读顶部本轮授权与研究暂停。不读首轮收据/todo 通过结论，不恢复研究。
- 真实实读停点：机制正文 1–1365 全部逐段完成；按表示/监督→不变与组合→概念接口/消费几何→分布/归纳偏置→记忆/泛化→superposition/SAE→读出/机制证据→坐标与解释预算→上下文绑定→干预→知识更新→工程验证→交接连续审读。首次工具输出截断区域已以 139–275、194–226 的补读闭合，未用标题或计数替代正文。
- 邻章交接：Ch04 666–694（知识树、自检、小结）；Ch06 1–60（序列压力、递归/窗口的原条件与内容路由）。Ch05 接 Ch04 参数更新，交给 Ch06 上下文化交换，目标/表示/记忆/泛化/机制证据未混为同一命题。
- 发现并修复一处机制解释缺口：原 1030–1035 的 2605.21849 OOD 解释器段只说重新适配几何；现 1033 补入二阶矩估计、截断子空间 Procrustes、冻结 encoder/codes 后重拟合 decoder/bias 的动作链，区分软正则与严格子空间约束，保留计算/版本费用；原“在线适配”改成“这类适配”，不无据限定在线工作流。仅定点重核 [exact-v1 §4.2](https://arxiv.org/html/2605.21849v1#S4.SS2)、Algorithm 1 与推理接口，未全审旧论文或新增 benchmark。补丁及相邻上下文已实际读回。
- 语义结论：表示服务目标、有限数据需要偏好、记忆与泛化共存、共享容量带串扰、解释器读写分责、读出/自然使用/可控性分责，以及状态干预与持久更新分责的主线可顺读。多数论文分支已有具体构造/受限条件/反例和费用，未为审阅而强改；不把受限理论当现代 LLM 的普遍定律。
- Git index 实际差额：读取真实 working-vs-index hunk，精确匹配迁移段后实读非匹配增删。原 index 仅两项非匹配删除为“尤其要区分三种结论：”这一引句与参数更新标题 `###`→`##`；三种证据及更新论证都在当前正文中实际读到，旧机制/条件/反例没有因此消失。本次另有“在线适配”→“这类适配”，其余原句保留。机械迁移匹配辅助定位，语义判断来自全正文实读，不从数量直接判通过。
- 最终 QA：相对本轮快照只有上述 OOD 段一处增补/措辞修正；Review notes 后缀逐字节保全（151936 bytes，SHA-256 `81566de5d9a1e2d64e9e1d9fa7c208f01cc85fc23a4e08f35d3bb8525e441b72`）；source-family 注记集合保全；本章 1 个本地文件链接无缺失、24 个代码围栏成对；限定 `git diff --check` 通过。XOR 四输入与二维 superposition 冲突的说明例另做数值核对通过。没有改邻章、State/todo、index 或研究队列，没有 stage/commit/push。
- 完成产物：1932 行、537821 bytes；SHA-256 `caa6a257b7e345ec4a5c1269dbdea5e386996ed2f3002776da24409cff0793be`。实读后实际正文为 1367 行，Review notes 从 1368 开始。Index blob 复核仍为 `2acd65038c6653ef660320804128e55a4fa04906`。
- 基线：`/private/tmp/books-semantic-review-20261117-rNcFM5/books`，只证明本轮差额保全；Git index 另作现存参照，不冒充已失的首轮完整原稿。Review notes 来源后缀只保全，不全量重审旧论文。
