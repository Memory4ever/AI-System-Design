# 2023-12-09 Daily：首批准入与代表排除

来源窗北京 2023-12-08，UTC `[2023-12-07 16:00Z, 2023-12-08 16:00Z)`。2026-12-09 22:37–22:39 +08:00 启动。未用 Catchup、未访问混元，不以其他日报或 Weekly 的候选作输入。

[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231208&to=20231208&output=json&filter=statuscode:200)实际重放 [04:48:49Z](https://web.archive.org/web/20231208044849id_/https://arxiv.org/list/cs/new) 和 [15:58:41Z](https://web.archive.org/web/20231208155841id_/https://arxiv.org/list/cs/new)，两份 HTTP 200，1290824 bytes，SHA-256 均 `beecb641ead935b6473915bc291d1a6441dd2c76295cedd95b328fa54eba8290`。Fri 8 Dec 23 新 384（#1–384）、交叉 40（#385–424）、替换 212（#425–636），序列同一；不是 636 篇项目题摘已查。[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)名义为 12-07 20:00 EST；单篇优先用实际已公开的 New 栏，不以提交日替代。

主题仅 12 个约定 CS 类别的模型、内核/GPU、并行/部署、上下文、评估、多模态/生成和 Agent/RAG。完成将有关标题定位到日榜编号，本批下列项目已读完整当期题摘。代码发布或后续评估项目只有具名信号才另触发。

| New 项原件 | 拟入理由与定点任务 |
| --- | --- |
| #23 [rsLoRA](https://arxiv.org/abs/2312.03732v1) | 高 rank 时原缩放可能弱化训练信号 → 按 rank 平方根重标，使训练激活和梯度不随高 rank 消失 → 核理论条件、rank/alpha 组合及部署需要合并或低秩执行的区别。Owner TRAIN-LORA。v1 提交 11-28、同窗 New；[作者 blog 仓](https://github.com/Damjan-Kalajdzievski/rsLoRA_Blog)须核有无早于日榜的同核心正文。 |
| #67 [SmoothQuant+](https://arxiv.org/abs/2312.03788v1) | 单纯 W4A16 仍受权重对输入异常放大误差影响 → 先做通道互逆平滑再 group-wise W4、特定内核消费 → 核等价只在量化前，并将 1 卡 W4 及 2 卡 FP16 的吞吐分母分别报告，不能宣称同卡或普遍无损。Owner INFER-TENSORRT-LLM。 |
| #143 [KOALA](https://arxiv.org/abs/2312.04005v1) | 缩小扩散 U-Net 不保证保持高分辨率质量 → 有针对性的网络裁缩加自注意力蒸馏 → 核自注意力消融、生成条件和同质量速度，区分架构与 KD 的独立影响。Owner MULTIMODAL-GENERATIVE-PARADIGMS。 |
| #151 [Moirai](https://arxiv.org/abs/2312.04025v1) | 设备分割可能切断运行时本可 fusion 的算子 → 以融合保持的粗图做异构设备放置搜索 → 核图缩减是否保延迟最优可能、非均匀设备与端到端分母。Owner INFER-TENSORRT-LLM；与同名时序基础模型区分。 |
| #294 [CLadder](https://arxiv.org/abs/2312.04350v1) | 常识因果题不能区分关联、干预、反事实推断 → 用图结构与 oracle 先构可验真值再翻译文本 → 核语言翻译、闭世界和 oracle 假设。Owner PLATFORM-EVALUATION-SYSTEM；同 [NeurIPS 会稿](https://papers.neurips.cc/paper_files/paper/2023/hash/631bb9434d718ea309af82566347d607-Abstract-Conference.html) 身份已知，待核是否更早正文，不套用会期。 |
| #320 [Approximate Caching / Nirvana](https://arxiv.org/abs/2312.04429v1) | 同次去噪间缓存与跨请求复用不是一回事 → 按 prompt 相似度重用另一请求的中间噪声态并用预期算力收益/频率淘汰 → 核语义失配、阈值、预热/淘汰、真实流量与端到端。原榜摘要有不完整 GPU 百分比，不补数，回原版表。Owner MULTIMODAL-GENERATIVE-PARADIGMS。 |
| #327 [Attention Buckets](https://arxiv.org/abs/2312.04455v1) | 工具信息的位置可能改变读取 → 变 RoPE base 的多次推理缓解某一位置下界 → 核位置干预与额外 forward/选择成本，是否只是多采样带来的收益。Owner MODEL-POSITION-ENCODING。 |
| #335 [Chain of Code](https://arxiv.org/abs/2312.04474v1) | 整段仅用解释器难以执行未定义的语义判断，整段手推又丢确定计算 → 运行可执行段而模型填补不可执行语义返回 → 核错误处理及模拟产物不等于真实工具结果，限正常推理，实际执行不可由建议越权。Owner AGENT-TOOL-CALLING。 |
| #346 [LLMCompiler](https://arxiv.org/abs/2312.04511v1) | 串行工具循环让可并行调用等待 → 显式依赖、解开参数后分发、根据中间结果重规划 → 核实际可并行性、依赖正确性、开销与可执行工具权限，不把生成图当正确/安全认证。只查正常工作流机制，不引入攻击用途。Owner AGENT-WORKFLOW。 |

代表排除：

- #2 [Sarcasm Detection](https://arxiv.org/abs/2312.03706v1)完整题摘是 Reddit 领域语义检测的 BERT/既有语境模型比较，未给通用学习、推理系统或评估可转移的边界。#84 [LLM as OS](https://arxiv.org/abs/2312.03815v1)完整题摘以角色和系统隐喻为主，未证新资源、状态、权限或执行接口。
- [DeepMind 12-08 POMRL 页](https://deepmind.google/research/publications/53605/)的跨任务适应与规划 horizon 有研究内容，但同核心结果早见 [2022 arXiv](https://arxiv.org/abs/2212.14530)及 [2023 年 6 月 TMLR 原文](https://openreview.net/pdf/3387d5df6fa115e1dc6b97c3324b96bf4b7c99df.pdf)；这次 workshop 索引暂不重收，如有能改变当前置信的当窗实质新增再定点打开。[DeepMind 会前介绍](https://deepmind.google/blog/google-deepmind-at-neurips-2023/)是活动线索，不按日期给 180 篇论文统一赋首发。OpenReview 仅定点触发已具名 POMRL/CLadder。

恢复点：以上先送非作者。下一轮查 #24、#25、#31、#54/55、#71、#83、#85、#88、#101、#127、#188、#260、#273、#312、#340、#349、#353、#356、#369、#375/381 中与主线确相关的歧义，及 #59/#209 防御边界与具名高信号修订；不做逐条攻击细节复现或扫整类。机构逐项补 12-08 原始入口；尤其本日千帆日志模型评估 SDK 只是一层产品事件，需验证是否另有改变运行/评估合同的原说明。未收齐，不计零或完成。

## 补检：权重交付与日期

- [Mistral AI 原帖](https://twitter.com/MistralAI/status/1733150512395038967)由官方 X syndication 实返 `screen_name=MistralAI`、`created_at=2023-12-08T15:44:17.000Z`，即本窗 BJT 23:44:17；status ID 时间复算 15:44:17.191Z。只拟作当日可观察的权重交付边界，待非作者判断是否仅留源记录。帖文无可用架构、许可或实跑与对照；[12-11 后到的详细披露](https://mistral.ai/news/mixtral-of-experts/)不倒填，也不将后来的 GGUF 支持写成本窗。
