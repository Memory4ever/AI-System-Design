# Ch25 独立语义复核 A（部分完成）

- Owner：`MULTIMODAL-WORLD-MODELS`；仅写本章与本收据。研究队列未恢复，无 stage/commit/push。
- 已完整重读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 与当前 plan；State 采用顶部 Books 授权，未据研究停点开展任务，不继承作者/旧收据通过结论。
- 连续实读：当前 Ch25 L1–627，覆盖开篇三种契约、最小闭环、条件/支持域、时间单位与消费位置、环境载体及其 symbolic/filter/Reason–Execute–Render 全部自然单元。不是全章通过；后半章及 Review notes 尚未审读。
- 邻接实际读：Ch24 L5300–5368 的加速/commit 收尾与知识树交接；Ch26 L1–65 的开篇及 policy/controller/environment 公式。只作本段接口依据，不授邻章全文通过。

## 判断与最小修正

1. 原 `Imagined rollout` 写 `error_H ≠ H × one_step_error`，把“不普遍线性”写成绝对不等，且没有解释误差如何传播。改为同初态、同 action 序列的有限确定性示例，先解释 Lipschitz 放大因子，再给 `e_{k+1} <= L e_k + epsilon` 及几何和界，说明线性、收缩、放大与支持外/随机限制。保留原 uncertainty、短 horizon、真实刷新、robust objective 以及推杯子/MPC/actor 两种消费者。
2. 原 persistent 图让 imagined branch 回流 reconcile，但没有新 observation 入口，易被读成预测自证。改成新观测与 prior belief 进入校正，再分出想象；明确观测校正须有真实证据，同时保留已执行动作推进的未确认预测 belief，避免错误禁止预测性滤波。
3. 条件/支持域的联合预测、动作支持与反事实、逆动力训练代理、探索取样、chunk 时钟和训练/在线消费者有具体因果解释，保持。环境载体已区分物性校准、资产/几何、观测条件预测、程序假设、belief 更新与渲染责任，并在对应机制旁保留失败/成本/回退；此次未发现需要局部纠正的新增断点，保持原段。

未新增论文结论或版本事实；新增的是明示假设的三角不等式递推示例，不展开旧论文/版本研究，未声称实验复现。

## 双侧读回与保全

- 写前快照：`/private/tmp/ch25a-semantic-20261117-xwjOzI/25-multimodal-world-models.md`，SHA256 `96cdc8db888985fc7f334bbe8aa9b0b4a2d05d2075a471195fdfd773b589bdad`；与本轮起始 `/private/tmp/books-semantic-review-20261117-rNcFM5/books` 中本章逐字节相同。本轮持久归档位置见 plan；首轮完整原稿缺失，不作首轮全无损保证。
- 已实际双侧读回旧 L78–192/新 L78–194（最终再读旧 L95–144/新 L95–145），检查 RSSM prior/posterior → rollout → persistent → ownership 的因果衔接；亦读回本段末尾到下一单元导语。
- 全章除上述两个自然单元外逐字节相同；其中原推杯子/MPC/actor 段也逐字节相同。原 URL 589、HTML/source 注释 560、标题 110 的完整有序序列一致；仅纠正上述错误等式与图示，不以计数代替语义保全。
- 围栏 29 组平衡，本地引用/锚点 4 个缺失 0；限定 working/cached `git diff --check` 通过。实际 diff 仅两处开篇修正；既有 staged/无关修改保留。
- 最终章 SHA256：`f40738dcd1e1615433e9875fbe49a12aebac17a3051cd085b1857807d5f38853`。

## 下一续读单元

`## Action 接口：从命令条件到可验证后果`（当前 L628）。仅预读标题与导语，机制正文尚未审读；续跑从此单元开始，不将其计入本批已完成范围。
