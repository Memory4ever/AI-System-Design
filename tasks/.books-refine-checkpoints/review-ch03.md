# Ch03 第二轮独立语义复核

- Owner：`WORLDVIEW-KNOWLEDGE-TREE`；仅写 Ch03 与本收据，未读首轮作者收据、todo 或通过结论。
- 实读：完整 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅顶部授权/研究暂停相关段落；Ch03 全文（改前326行）；Ch02「几条容易误读的历史线索」至章末；Ch04 开篇至「为什么非线性不可缺少」标题。研究保持暂停，不扩展来源研究。

## 问题与最小修复

- Ch03「第二类系统责任」原交付图箭头 `Registry -> Runtime -> Serving -> Gateway -> Client` 没有区分交付依赖与请求方向，容易把 Registry 当成逐请求 hop。仅在图后新增一段（现第66行）：说明请求通常反向进入，Registry 主要参与版本选择、加载和发布，不必进入每请求热路径。已读回第51～96行确认与四项职责、运行时状态及后续控制闭环衔接。

## 保留的具体逻辑

- 从模型/API 图无法定位质量、延迟、成本和副作用故障，推导生产、交付、控制、行动四类责任；没有把旧图说成错误。
- 生产链先区分数据/目标/参数更新，再把 Evaluation 作为能力判据；Ch04 接手参数化函数、经验风险与优化，不在导航章复制数学推导。
- Registry/Runtime/Serving/Gateway 的对象与生命周期不同；Agent 由行动副作用推导权限、状态、幂等、补偿和终止条件，非简单 UI 叠层。
- 七 Part 为唯一 owner 轴，五系统原语为横向约束；Memory 与 State 分清放置/迁移和身份/有效性；跨层通信不是一套无差别平台。
- PagedAttention/KServe/Kubeflow 与 Prompt/RAG/Fine-tuning 只用于对象与 owner 定位；保留具体机制 owner 和共存边界，不把本章改成论文推导或框架手册。未新增论文结论、版本或 benchmark。

## 保全、缺口与 QA

- 本轮基线：`/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-01-worldview/03-global-knowledge-tree.md`，SHA256 `8c9b2396be1c839198674d8c49b459eec83cfd406515963c2fd16e8b03c1d31a`。本轮差额仅新增上述一段；移除该新增段后与快照字节完全一致，原五个来源链接同序完整保留。
- 逐 hunk 阅读当前 Git index 与工作树有限旧稿差额：开篇双轴、Part III 补入生产链、五类技术关系及问答/小结同步，原问题/约束/owner 含义未见被删。首轮完整起始快照已丢失，Git index 不是该快照，不能据此声称完整旧轮无损。
- QA：完整正文逐段实读；修改上下文读回；本轮 diff 仅增加2行；Markdown fence 成对、原5来源 URL 不变、无新增链接；限定 `git diff --check` 通过。来源为既有入口，未声称本轮重新联网核验。未 stage/commit/push，未写邻章、State、todo 或其他共享文件。
- 当前 Ch03 SHA256：`745bb21c96eacff760ab6468d12ef2315d9f17466785ef4b862d5cb0476e1f6d`。
