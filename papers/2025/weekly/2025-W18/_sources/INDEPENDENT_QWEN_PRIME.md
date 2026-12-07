# 2025-W18 · Qwen3、Prime Intellect 与 Anthropic 样本复核

复核者 `/root/weekly_projects`。由 `/root` 提请独立检查首批准入和 Books。复核范围只含以下三项，与本复核者负责的工程来源包分开。

## Qwen3 发布

核对 [4 月 29 日官方发布](https://qwenlm.github.io/blog/qwen3/) 的 `Key Features`、`Post-training`、`Develop with Qwen3` 和 `Switching Between Thinking and Non-Thinking Mode`。准入通过，维持 `2+2+3=7`。同一权重交付思考和直接回答的可用选择，配置、模板、reasoning 格式和预算进入服务身份。`enable_thinking=False` 的 hard switch 与保留 `enable_thinking=True` 后用 `/no_think` 的 soft switch 影响模板和解析，记录中的二者不能折成同一种控制。

原公告交代长 CoT cold start、基于规则的 reasoning RL、长短样本混合的 mode fusion SFT 与 general RL。这支持作者采用的训练分工。缺少同预算的独立阶段消融，不能据整体结果归因于 fusion，或证明模式没有干扰。预算曲线只支持作者所列条件。达到某个预算没有指定本地硬件、负载、并发或尾时延。5 月技术报告保留其实际公开时间。

Books 复核查到 `INFER-SCHEDULING` [Ch56 的 Reasoning Budget](../../../../../books/part-05-inference-system/56-inference-scheduling.md#reasoning-budget-必须进入调度与评估身份) 已列 checkpoint/tokenizer、route/effort、reasoning token budget/stop、harness 和 trace。Ch31 的现有 pipeline 能容纳分阶段后训练的例子，此次公告不足以采纳超出上述作者实例的训练取舍。建议已有覆盖，阶段融合保留在报告证据。

## Prime Intellect · Planetary-Scale Inference

核对 [4 月 28 日作者预览](https://www.primeintellect.ai/blog/inference) 的 `Today's Releases`、`Synchronous Pipelining`、`Trading-Off Memory and Latency`、`Asynchronous Pipelining` 与 `Research Roadmap`。准入与证据通过，维持 `2+2+2=6`。在近似均衡的 N 级、忽略传输字节项且 N 次串行传输（含下一步发送）中，将最大 batch 扩到 N 倍并假定本地合计步长仍为旧 `T_step`，才推得 `(N−1) T_step > N L`。KV 随 batch 增长时，这个步长假设须重验。两级、单序列、作者假定每次链路 100ms 且忽略处理时间的 5 token/s 是理论示例。

微批反例独立使用忽略链路时延的模型。若同一模型在给定带宽受限区间内，整批和单个微批耗时都约为 `T`，并行 N 个 stage 的重叠不能省掉 N 次局部权重搬运。两段模型各有成立条件。文章给出代码角色和研究路线，缺少将公网同模型同负载对照、硬件阶段失衡、节点故障与 tail SLO 一并验证的结果。

Books 复核查到 `INFER-SCHEDULING` [Ch56 的低带宽拓扑段](../../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps) 已把每步串行 hop、每跳字节、decode 步数、microbatch overlap 和 KV residency 纳入同一选择。建议已有覆盖，数字和近似只用于本周的受限例证。

## Anthropic Economic Index · AI’s impact on software development

核对 [4 月 28 日作者报告](https://www.anthropic.com/research/impact-software-development) 的抽样方法、子类型结果、限制、附录和脚注 1。排除决定通过。4 月 6–13 日的两个产品样本有不同用户与任务人口，且合并的 `automation` 同时纳入人类提供验证的 feedback loop。作者未测合并代码后的真实输出、质量或生产率。可在来源说明保留该分类事实，当前不足以作为自治能力或 Agent 执行机制候选。原文导语与正文的企业占比口径不一致，不采用该数字。
