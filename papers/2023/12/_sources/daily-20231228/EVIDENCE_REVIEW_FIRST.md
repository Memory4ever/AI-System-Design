# 2023-12-28 Daily：首批七项独立证据复核

复核者：主对话，非当日作者。直接取得下列七项精确 v1；公开日沿 [独立准入](CALIBRATION.md) 已核身份和当日原榜，SOLAR 早期资料只用于同家族差分。只核已成稿首批，不签整日，后续七项和其他入口另核。

| 精确原件 | 核对与限制 |
| --- | --- |
| [U-Net Temporal Dynamics](https://arxiv.org/html/2312.14965v1) | §3，Fig. 4、7–9：GLIDE/iDDPM 64²，100 个类别提示各一图、100 个时步，干预和参照共享噪声种子；零填干预是不同阶段的诊断，不验证删掉组件后仍维持生产质量，不外推 DiT 或测算速度。正文合格，Ch24 已分步数与步内代价，保局部实证。 |
| [Spatial FPGA](https://arxiv.org/html/2312.15159v1) | §2.1/§3–5：U280 的空间单元和 FIFO 解释跨算子中间数据路径；嵌入及输出采样不在核心 FPGA Transformer 对照内。DFX 的 GPT-2 prefill、DFX 的 decode、A100 的 decode 和 BERT 均不能合并；作者简化为 batch=1，未证 LLM Serving 泛化。Ch54 现有带宽/容量边界不改。 |
| [PERP](https://arxiv.org/html/2312.15230v1) | §2.2–2.3/§3/Fig. 2/App. A：稀疏底座上的参数高效重训与全量重训对照；C4 重训和 WikiText 困惑度不同数据，ResNet-50/ImageNet 为另一协议。非结构化 `B A` 合并会损害稀疏掩码，不能由单 A100 可训推出部署提速；Ch30 已有训练与可消费产物分界。 |
| [Automatic Dialogue Evaluators](https://arxiv.org/html/2312.15407v1) | Tables 6–8：Table 7 对 FED 的 32 个系统排名作 Spearman，FED-Turn specificity 0.551、overall 0.971；同值 0.551 在 Table 6 是另一量尺，不能串用。缺标 GPT-4 补全不能当人标；Ch66 现有排序、粒度和参考人口已承载。 |
| [A-SDM](https://arxiv.org/html/2312.15516v1) | §2.2–2.5/§3.2：重组、条件卷积、语义监督共同改变，Fig. 2 手机块 profile 与 32 张 V100 重训不是同次测量。除另注，30 去噪步、CFG 8；不把局部 profile 或作者结论的总百分比冒充同设备/质量的服务结果。Ch24 无需复建训练配方。 |
| [LLM Simulation of Human Behavior](https://arxiv.org/html/2312.15524v1) | §§2–4、Figs. 2–3、7–10：固定 `gpt4-0613`，改变焦点商品价格时模型补出的竞品价格也变；40 类聚合与单品多次调用不是同一总体。说明随机实验可降低代理共变，却仍随声明的采样范围而变，不证明所有背景稳定。竞品记录是模型回答，而非对真实竞争价格或未观测内部状态的确认。批准下列窄 Books 差额。 |
| [SOLAR v1](https://arxiv.org/html/2312.15166v1) | §2/Fig. 1 与 §4.3/Tables 3–5：两份 32 层分别去末 8、首 8，接点 24→9（按 1 起始编号）。继续预训练不等于原深度扩展瞬时无损，后训练/合并的多个设置不隔离深度作用；保本窗确版差额，不重计模型发布，不为专用版本工艺写 Books。 |

## Ch66 写前决定

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的「用模型模拟 survey 用户」段已分整体分布、逐人正确与真实人口效度，未单独解释同一个受控反事实里的非目标背景被模型随处理一并补全。接一段，只采用可检查的反例及“评估者独立冻结测试场景 / 另验非目标条件”的设计区别，不能从试验措辞、模型自报或更多 prompt 条件认证同一个体、无混杂、真实因果。保明确指定的背景、情景敏感性分析与真实实验对照；不发布模拟需求数值或市场建议。实际写入后，由未修改该处的人核正文、前后衔接和反侧。
