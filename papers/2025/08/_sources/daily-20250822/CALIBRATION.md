# 08-22 Daily：首批独立准入请求

仅 2025-08-21 BJT。[官方 CS 当日公告定位、实取与列分母](SOURCE.md#arxiv-官方公告实取)。下列六项 New 与两个代表排除都实际读过榜上完整题摘；四条机构提议读过具名发布正文。仅送准入/评分校准，不作证据阶段或 Books 签字。

## arXiv 六项

| 原榜／固定版本 | 拟分、改变的选择及待核边界 |
| --- | --- |
| New #41 [DLLMQuant v1](https://arxiv.org/html/2508.14090v1) | `2+2+2=6`，暂指 `INFER-TENSORRT-LLM` Ch49。把时间步与 mask 状态纳入 PTQ 校准、以交互分配激活精度、用置信代理加权补偿，改变沿用 AR 校准分布的选择。必核 LLaDA/Dream、权重与激活设置、校准成本、消融与实测 kernel 口径。 |
| New #45 [Hard Examples / GRPO v1](https://arxiv.org/html/2508.14094v1) | `2+2+2=6`，`TRAIN-GRPO` Ch33。同一池、固定获取预算下按基座多样本难度选 easy/mid/hard/random，改变题目入组而非更新式。需核可解下限、零对比组、等标注≠等 rollout/估难花费，不从摘要的相对收益授通用最难优先。 |
| New #79 [DPad v1](https://arxiv.org/html/2508.14148v1) | `2+2+2=6`，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。只让近邻未定 suffix 占注意力支集，改变 dLLM 每步的未定区域；不是普通 AR 上下文窗或 KV 淘汰。核对原版、并行/缓存对照、相同 output cap 与长窗质量；不以摘要峰值当实际服务。 |
| New #201 [Disentanglement in T-space v1](https://arxiv.org/html/2508.14413v1) | `2+2+2=6`，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。区分少潜状态的噪声日程与跨时段独立训练后组合的做法；要核组合兼容、相同训练/采样成本和有限图片任务，不把各模型局部节点少当整条链少算。 |
| New #332 [MCP-Universe v1](https://arxiv.org/html/2508.14704v1) | `2+2+2=6`，`PLATFORM-EVALUATION-SYSTEM` Ch66。把固定格式、静态状态、时变真值的 evaluator 分开，改变 MCP benchmark 的正确性与可比边界。仅良性公开只读/无副作用切片，分开工具服务器版本、时效、历史长度和代理壳；不提供真实端点入侵或操作。作者 [Salesforce Blog](https://www.salesforce.com/blog/mcp-universe/)展示日 08-22，不提前当 08-21 原件；若发现具名更早同核心正文才重开日期。 |
| New #405 [Quantization Meets dLLMs v1](https://arxiv.org/html/2508.14896v1) | `2+1+2=5`，`INFER-TENSORRT-LLM` Ch49。与 #41 是不同论文，只拟采用跨位宽、方法、任务和模型的独立比较，以及 activation outlier 的失败边界，不重复收一条「AR 校准不能直接迁移」口号；必须能点到相同配置下的反例或有效边界，否则回校准。 |

代表排除：New #18 [RAG in Industry](https://arxiv.org/abs/2508.14066v1)（13 位从业者访谈能说明构建与评价实践，题摘未给能改变本项目检索/验收选择的机制或受控对照）；New #135 [Tokens with Meaning](https://arxiv.org/abs/2508.14292v1)（有土耳其语形态规则＋BPE 的实际方案，但目前比较只支持该人口的分词构成指标，未核通用 tokenizer compute/语义或下游取舍；若原文有实质受控读数仅本项重开）。二者不作整层范围证明。

## 机构四项拟收

| 具名原件 | 拟分、技术差额及待核边界 |
| --- | --- |
| [DeepSeek V3.1 官方公告](https://api-docs.deepseek.com/news/news250821/) | `2+2+2=6`，暂指 `TRAIN-RLHF` Ch31 的混合目标／控制介面，证据后定唯一 owner。08-21 官方发布同模型的 Think/Non-Think、续训 Base、模板更改与 API 模式，限交付约束而非推测训练选择器。核 Base/Instruct 及两个 API 别名不重计、评价人口、128K 与后来的版本分开。 |
| [Seed-OSS 官方公告](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release) | `2+2+2=6`，`MODEL-SAMPLING` Ch20 的预算控制接口（与长窗训练另分）。08-21 站方 Blog/目录同日；只取预算控制如何进入生成路径及 512K 是训练/配置的哪一项。核三种制品的用途、精确模型卡/模板、两种长度的分母，不以可配置长度当长上下文质量或固定延迟。 |
| [OpenAI Responses API connectors](https://developers.openai.com/api/docs/changelog) | `2+1+2=5`，暂指 `AGENT-RAG` 的外部读取接入，标准审阅时复查工具集成 owner。08-21 条目由厂商提供具名连接服务的 MCP 包装，和先前 remote MCP 或 ChatGPT 产品不是同一交付对象；只核授权、服务角色、支持集及版本，绝不当新协议或攻击场景。若早公开正文已经给同一 Responses 托管包装，只保日期去重。 |
| [Google Research 端侧生成披露](https://research.google/blog/from-massive-models-to-mobile-magic-the-tech-behind-youtube-real-time-generative-ai-effects/) | `2+1+2=5`，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。08-21 技术披露而非把已有应用当新上线；单任务 student 与端侧视频分阶段约束为窄差额。只取良性、非身份的结构/时延资源条件，不取仿冒、身份复制或生成操作；若只是既有机制重新叙述或缺可核边界，回校准。 |

后批与机构其余子流继续推进；准入前不把这些提议转为已完成候选。零混元请求，不用 Catchup。
