# 08-23 · 独立整日复核

复核者：主协调者（非作者）。2025-08-22 BJT；复用[首批证据及三个 Books 写后](INDEPENDENT_EVIDENCE_POST_20261123.md)、[后批九项实际证据](INDEPENDENT_TAIL_EVIDENCE_20261123.md)。不替代作者写回后的 FINAL。

## DAY 补查四项证据与处置：通过

- [#124 SafeLLM v1](https://arxiv.org/html/2508.15182v1#S5.T5)，表 V 同基座 Vicuna 两项 34.7→34.7、36.3→36.2；表 VI 仅定性个案。保持良性效用对照，不采用方法细节、不可逆性或统计等价。仅报告。
- [#189 IPIGuard v1](https://arxiv.org/html/2508.15310v1#S4.SS2.SSS1)，68.04%→67.01% 是良性任务总体，表 2 的 7.13s→13.88s 是不同受测设置的平均，不拼群体，不取风险构造。[Ch78](../../../../../books/part-07-agent/78-tool-calling.md#安全执行需要-preventive-gate-与-evidential-gate)真实承担合法权限与实际结果分工，已有覆盖。
- [#230 词表频率 v1](https://arxiv.org/html/2508.15390v1#S3.SS6)，top 2,500 高频词约降 0.1 nats，与低频反侧分列；控制的是具体语料、优化和非嵌入参数，不为整模型等 FLOPs 作证。与 [Ch11 计量边界](../../../../../books/part-02-model/11-tokenizer.md#当-token-进入-scaling-contract比较单位必须回到信息量)相比只留有条件的损失诊断，既不增书也不推出扩词表处方。
- [#341 SDGO v1](https://arxiv.org/html/2508.15648v1#S4.T2)，只复核良性 Table 2 与 XSTest 定义。Llama 6%→10%、Qwen 2%→6% 是样本拒答率；并列任务准确率反侧，不声称未拒就完成、任意防护有效或说明判分实现。按 [Ch72 同节](../../../../../books/part-06-ai-infrastructure/72-security.md#图文输入的控制通道与联合语义)分验实际任务质量、危险放行、良性误拒，已有覆盖。

## 覆盖、排除及完成边界

- 实际读取 [官方原榜](https://web.archive.org/web/20250822115302id_/https://arxiv.org/list/cs/new)的已取响应，独立 SHA-256 为 `a824da94ce9794f6c9f98b6173238b959e72bd23fc7960d54eca296f149af80c`，解析 725 不同 ID；版面 395 New、55 Cross、275 Replacement。只证明目标日原始列表，不当成逐项阅读。
- 未重复前三个已校准普通排除；额外独读 New #132/#269/#275/#307/#357（综述、临床专域、实际商品 A/B、人文制品、CLIP 长尾）；Cross #399/#409/#432（组合评测、传输格式、线性理论）；Replacement #618/#665/#694/#700（相邻版本的核心 DCAT 不变、编码理论/图论/地形领域）。以有界分层和题摘为分母；作者的更多样本、两对固定 PDF 校读与剩余列表均不冒充本次独立全文检查。
- 已比较更早 [IREE 峰会原件](https://riscv-europe.org/summit/2025/media/proceedings/2025-05-15-RISC-V-Summit-Europe-P1.4.01-AHMAD-abstract.pdf)同板实表与 v1、[Dream 官博](https://hkunlp.github.io/blog/2025/dream/)的 AR 初始及噪声权重已有点。#447 超出当前范围；#67 精确早版缺档，明示验证而停止，不将会期等同首公开，不正面入选。固定版官方明确 [#519](https://arxiv.org/abs/2502.00833v2)、[#614](https://arxiv.org/abs/2507.09105v2)、[#655](https://arxiv.org/abs/2508.09632v4) 撤回，#655 的目标 v4 为 08-21 15:14:20Z 提交、1 KB；不使用邻版补采用。#557 重要修订已在后批复核。#295 不取与风险生成耦合的结论，#664 只将样本 15→17 留作普通修订；其余具名安全排除按题摘、修订身份和分离范围边界，无需取不适用的实现或载荷。
- 抽检 [Meta DeepConf](https://ai.meta.com/research/publications/deep-think-with-confidence/)同 #164、[Google 月档](https://research.google/blog/2025/08/)夹 21/26、[Qwen 上新目录](https://help.aliyun.com/zh/model-studio/newly-released-models)日期 08-22 的托管服务不代同期 schema，以及 [OpenAI 产品日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)的 08-22 产品条目不代研究日流或确切 BJT 首公。其余按[有界机构原件与具体重开条件](SOURCES.md#机构终态与重开条件)：14 个日频身份均有处置，另有实际触发的 OpenReview 与三个具名表外查验；到手官方证据、缺档、停查明确分开。混元零访问，不用其它入口代它覆盖。无必要证据被计为完整覆盖，也没有待做的同日可执行台账项。
- 日报采用 21 项：15 仅报告、3 已有覆盖、3 实际整合并写后通过。不是 725 条全召回或来源零遗漏。作者仍须更新最终文本的已完成状态、来源表与交接表述；写回后校验、读回，追加 FINAL。

## FINAL：通过

非作者已回读实际[终稿](../../23/README.md)：21 个候选行与 21 个证据段，对账为三整合、三已有、十五仅报告。核对窗口仍为 08-22 BJT、§2 标明来源取证边界、§5 的历史缺口与具名停查只作终态保留、§6 复用了实际签收。SDGO 附件不再声称未确认的拒答识别实现。再运行 V3 与限定路径 `git diff --check`，均通过；没有将机器检查替代上述语义复核。
