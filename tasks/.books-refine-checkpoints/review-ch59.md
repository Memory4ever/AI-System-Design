# Ch59 第二轮独立实质语义复核

- Owner 依 ROADMAP 实际路径核为 `PLATFORM-MODEL-REGISTRY` / `books/part-06-ai-infrastructure/59-model-registry.md`。只写本章和本收据，不写共享 State/todo、其他章，不派 agent，不恢复 Research。
- fresh 完整重读 `AGENTS.md`、`ROADMAP.md`、`PROJECT_CONTEXT.md`、`LEARNING_PHILOSOPHY.md`、`WRITING_GUIDE.md`；State 只读顶部 Books 授权，不继承旧章或首轮通过结论。使用 documentation-and-adrs 的 why/约束/责任边界方法，不建立额外 ADR。
- 私有全章快照先于正文读取创建并与工作文件 SHA 核同：`/private/tmp/sem-ch59-20261117-kdQmTU/ch59-baseline.md`。
- Baseline SHA256：`fece7ce7c35cf92a288cab4230647216795871112cb2e30998af9a2164688092`（430 行）。
- Final SHA256：`82e9ec274db4fc47e90c75e428a8e0b8668456fb22ad19a8747bb043a5b75eb9`（434 行）。

## 实际读界与全文判断

正文按 baseline L1–160、L161–320、L321–376 连续实际读完；真正 `## Review notes` 在 baseline L377（final L381）。最后一次有界输出也覆盖证据尾，仅用于内容保全，不以旧通过结论授予本轮验收。必要邻章只读 Ch58 小结与 Ch60 开篇 L1–45。

本章先由 latest URI 的歧义引出稳定版本/可变别名，再把行为组成、store/metadata 分工、evidence 与 promotion 接起来；随后区分各种证明资格，应用到派生权重、可执行组成、producer/consumer 证据和物理共享。独立核的机制链包括：

- 路径不是内容身份，weights 之外的 tokenizer/template/adapter/quant/runtime 组合也会改变行为；artifact store 与被动 registry 分工明确。
- Stage 不替代评估与批准证据；发布权限不等 package presence，上传、alias promotion、撤回及在线引用要分别治理。
- 黑盒 challenge、query-varying 累积、私有行为 proof、白盒 refusal geometry 均是受限 sensors，不互相代签 digest、所有权或 attestation；byte/behavior integrity 联合准入保留误报与低风险退路。
- Adapter 的可命名 revision、CPU/GPU 驻留和 request readiness 分开；CRDT contribution set 与 deterministic numerical merge 分开，原标量不结合例子成立；merge 后的 held-out behavior、router calibration 与 quality gate 仍需独立验收。
- Weight-only sensor、permutation payload、remote code/graph、multimodal connector 各有不同攻击面，不从未报警推出未知风险不存在。
- Producer/consumer Model Card 与缺失状态、依赖边的 license evidence、水印归责不提升为法律裁决；物理 dedup/sketch/delta/browser broker 不改变逻辑 revision、授权或恢复完整性。

没有删去这些有效细节，也没有重审全部旧论文。具体最小修订只涉及下面两处核心语义层次。

## 两处解释补齐

1. 原 `ModelVersion 应不可变` 紧邻会持续新增 evaluation/approval/status 的模型，未解释“哪些东西不可变”。新增一段区分冻结 artifact 组合/content identity，与可追加、需带版本和历史的治理 metadata。行为组成改变生成新身份；补评估/批准不冒充新权重。产品存在版本号也不自动冻结 store bytes，仍须 digest/准入共同落实。
2. 原 registered→validated→approved→canary→serving→deprecated 流程容易被理解为 ModelVersion 的唯一全局状态，也与被动 registry 的边界产生歧义。新增环境作用域说明：同版本可在不同环境处于不同发布阶段；alias 移动只表示意图，实际加载/流量/排空由 deployment controller 与在线证据确认，Registry 保存其引用和 receipt。原 CAS/precondition 与删除引用检查仍完整承接。

## 定点 primary 与写后验证

- [MLflow Model Registry workflow](https://mlflow.org/docs/latest/ml/model-registry/workflow/)：实际读 UI 部署组织部分，版本 details 与可修改 aliases/tags/description 的区分；只作字段语义实例，不声称 MLflow 版本号本身强制 artifact bytes 不可变。
- [Kubeflow Model Registry architecture](https://www.kubeflow.org/docs/components/hub/reference/architecture/)：实际读 passive metadata repository、非 Control Plane、无 underlying Kubernetes action orchestration。用来核新环境状态段与原被动边界一致，不新造组件或当前 API 保证。
- 完整 baseline→final diff 已实际读过；第一个 insert 区 final L54–55 连同双侧 L35–80，第二个 insert 区 L112–113 连同双侧 L89–135 已实际读回。逻辑模型→行为组成、evidence→发布记录→并发/删除/权限的过渡自然。
- 只有两个纯 insert 区，共新增4行（2自然段）；430条 baseline 原行按序全部保留。Review notes 后7063 bytes、29个 HTML markers、9个完整 fenced blocks、11次旧 URL 逐字不变；原图示、合并标量例子、机制和证据尾未删改。本地 Markdown 目标无缺失，围栏配对不变。
- 限定本章 `git diff --check` 通过；本收据另做 no-index 空白检查。未 stage/commit/push、未变动其他 ownership、未恢复 Research。

结论限本章全文的独立语义复核及两处作用域解释，不授全部历史来源重审、实现/生产验证或法律判定。Ch59 ownership 已释放，等待 root 分配。
