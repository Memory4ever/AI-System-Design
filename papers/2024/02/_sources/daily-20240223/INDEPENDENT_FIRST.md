# 2024-02-23：七项首批准入与证据独立复核

复核者：主协调者（不同于本日作者）。只核北京时间 2024-02-22 本窗的七项已列候选、三项来源排除和原榜界线，不代替剩余主题、替换稿、机构覆盖或 Books 终审。复算 [02:26:56Z CS 原榜](https://web.archive.org/web/20240222022656id_/https://arxiv.org/list/cs/new) 的 SHA-256 `5a5f936247625fe758009b2d83e82ea5cdbff06fb8da78d9d36e5ca7b0fb1048`，三个栏目均标 Thu, 22 Feb 24；六项论文均在 New，不以作者提交时间给日期。

| 候选和精确版本 | 实际审阅与作者续办 |
| --- | --- |
| N91 · [ProPD v1](https://arxiv.org/html/2402.13485v1#S4) | §§4.1–4.2、Fig. 5、§5/ Table 2：中间层 head 的 top-k 只移除后半段的验证候选，最终仍由 target 验剩余路径，非中间层直接接受。剪错可能减少一次能提交的草稿前缀，选择层和 k 同时影响后层费用、接受长度及 mask 开销；作者缓存并切片 mask，并因 CPU/GPU 通信成本选 top-k 而非逐序列概率。主表 greedy，7B/A6000、13B 与 33B/A100，33B 在 batch 4/8 为 4 bit；不能外推随机采样、KV 等价或 SLO。准入成立；Ch48 要查真正区别于已写 proposal 裁剪的，是同一次 verification 内跨层剪枝与状态边界。 |
| N218 · [Ouroboros v1](https://arxiv.org/html/2402.13720v1#S2.SS6) | §§2.2–2.6、Tables 2–4、Fig. 5：目标拒绝当轮的分支不成为可提交输出，可进入有界 phrase 候选池；读池候选还要按当前前缀验证。作者 warm 共享全部数据项，cold 每样本重新初始化；Yi-34B/6B、HumanEval、候选池 20 的宽度对照非单调。warm 增量与当前草稿机制分开，预热成本、跨请求数据权限和真实混合流量未验证。准入成立，不把共享候选写成 KV 或同分布缓存有效。 |
| N236 · [LongRoPE v1](https://arxiv.org/html/2402.13753v1#S3.SS3) | §§3.2–3.4、Table 6、Tables 9–11：LLaMA2 示例先 128k 400 步、再 256k 600 步；冻结这个长训 checkpoint 搜第二层表，短窗用另一次缩放搜索。Books3 的 20 本书和 256k 滑步是 PPL 评价条件；短窗回调与 passkey 是其它对照。Table 11 中 token 位置不均匀性在 16k/32k 的收益不能外推 2048k，两个模型和任务也不能合并。准入成立。Ch13 可核频率维与位置的变换，能接收多长、长距证据和推理内存归 Ch22，不写一个统一长上下文性能倍率。 |
| N101 · [Hopper v1](https://arxiv.org/html/2402.13499v1) | §III-B 区分指令层、库层与应用层；§III-D.3 的跨 SM DSM 测试不是 §III-C，也不是 GPU 间通信。结果 Fig. 8 的同 GPU cluster=2/4 带宽差属作者 ring-based copy 微基准，Fig. 9 histogram 的最佳 cluster 随 block 大小变，不能混为 layer 稳定吞吐。受载时还受资源竞争与同步。核作者的 hardware/shape，不把官方标称或微基准峰值当服务收益。准入成立；硬件工作点按现有 owner 判断是否有新增的跨 SM 容量/访问约束。 |
| N110 · [ProSparse v1](https://arxiv.org/html/2402.13516v1#S3.SS3) | §§3.1–3.3、4.3/Table 2、附录 B：换激活、渐增稀疏正则、阈值移动是不同动作；阈值版当时不受 PowerInfer 支持。预测非零召回、预测稀疏度、PowerInfer tokens/s 与作者两阶段 GPU kernel 微测不共享一个速度分母，且漏掉活跃值是近似质量风险。准入成立；与 Ch16 已有激活和计算边界定点对照，不能因算出零比例便宣称加速或零精度损失。 |
| N95 · [Retrieval Helps or Hurts v1](https://arxiv.org/html/2402.13492v1#S4) | §§3.1、4.1–4.4、Fig. 6：实体及实体—关系的统计来自 Wikipedia/Wikidata 取样，非任意模型真实预训。BM25/Contriever/BGE 与 GenRead、Oracle 是不同依据；Oracle 支持段是按 entailment 构造，不是部署检索总能拿到。比较 actual passage 与提供支持时的能力，小模型收益较大或大模型部分退化只属本评测，不能据某个频次切片固定关闭检索。Ch76 已区分候选与支持，准入成立。 |
| [OpenAI 状态事件事后说明](https://status.openai.com/incidents/01JMYB5NB6F20YWVCM96ABDTC1/write-up) | 官方说特定 GPU 配置的推理 kernel 给了不正确数值，再传导到生成；恢复是运营方披露，不是独立定位或修复验证。窗口以机器可见 write-up 更新归属，初次故障公告北京时间 02-21，不重复收录。未披露 GPU、kernel、precision、复现矩阵和数据，不能写具体缺陷或结果复现；仅建议报告、保独立数值回归这一原有原则。 |

- 核原榜 N130 的充电负载预测与 N292 的会计续训确属应用任务，标准排除不是因扩散/微调技术类型。Meta 的 [Toolformer 精确 v1](https://arxiv.org/abs/2302.04761v1)在 2023 年先有同核心稿，[2024 机构目录](https://ai.meta.com/research/publications/toolformer-language-models-can-teach-themselves-to-use-tools/)不使正文再次首发。没有遍历宽榜或处理攻击构造。
- 七项准入及以上证据边界可复用；仍需作者把受影响描述、审阅和 Books 决议投影进日报，并继续未处理来源与主题，之后再作日级验收。
