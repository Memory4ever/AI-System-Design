# 4 月 1 日：差分、去重与具名保留

日期来源是 [当日原始 cs/new 榜](https://web.archive.org/web/20250401055524id_/https://arxiv.org/list/cs/new) Replacement 的固定 HTML 版本链接；各 abs 源的 submission history 仅佐证版本顺序。原家族以 arXiv ID 及原版表示，不依赖其他日报是否已有。差分只读影响结论的部分，不重复评分。

## 有实际贡献差额的修订

| 榜位 / 原版到当前 | 影响与证据 | Books 处置 |
| --- | --- | --- |
| #1009 [PQCache v1](https://arxiv.org/html/2407.12820v1#S4) → [v2 §4.2、表 2–6](https://arxiv.org/html/2407.12820v2#S4.SS2) | 原来是 Mistral/Llama2 的 LongBench 对照，本次增 Llama3.1-8B 及 70B/128K，另增问题前置、InfiniteBench 和 prefill sparse / decode PQ 联用。以表 5 的同表口径，均分 Full 47.63，PQC 47.31，MInference 41.04，联合 40.18；KV retrieval 55.60/54.60/13.60/13.40。粗检索仍不等精确重选；即使 top-k 命中完整，若稀疏 prefill 已改写状态，不能恢复原 dense 轨迹。聚类并行、核对比、迁移和两个阶段都算，不用表内固定点推出所有合并都失效。 | 已有覆盖：[INFER-KV-CACHE Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，已写压缩/索引与共享的统一状态身份，且对齐位置不能补回 producer 少掉的 conditioning；新差分保精确反侧。 |
| #1121 [DICE v1](https://arxiv.org/html/2411.16786v1#S5) → [v2 §5.3、表 2/3、§8](https://arxiv.org/html/2411.16786v2#S5.SS3) | 50 步实验外增加 10/20 步，交错先前已存在；有限短采样下质量与时延重新折衷。ImageNet 256²，10 步、2 步同步，DICE FID 15.13 / 1.20×，displaced EP 27.61 / 1.28×，同步 EP 10.24；20 步表为 DICE 8.60 / 1.24×、displaced 15.27 / 1.33×、同步 6.41。改进的是异步质量而非同时严格支配速度与质量；冷启动、同步频次、条件通信计费，不把少步和并行复用的收益相乘。 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 采样和执行边界；短步对照不授新普适调度原则。 |
| #1201 [On-device Sora v1](https://arxiv.org/html/2502.04363v1) → [v2 附录 B.3、表 7](https://arxiv.org/html/2502.04363v2#A2.SS3) | 基础三件套已经在 2 月旧版；新证据信号是 LPL 跨到 Pyramidal Flow/MiniFLUX 同类 rectified-flow 的试点。1280×768，270→159 DiT forward，表 7 三次均值 262.03→165.15s，正文把基线另写成 264.60s，按带配置的表锚点保两说；视频质量主要定性。没有把这组硬件、结果或兼容范围挂到 iPhone 的 Open-Sora 对照；其他模型、轨迹曲率、端到端开销仍未验。 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 少步采样与设备执行分账。附录外推试点不重写原则或生产性能。 |
| #1324 [UI-R1 v1](https://arxiv.org/html/2503.21620v1) → [v2 附录 B.2、图 6](https://arxiv.org/html/2503.21620v2#A2.SS2) | 不重记 March v1 的 reward/grounding；v2 补 reasoning-tag 对比，正文称约 6% 分差，图只绑定 Qwen2.5-VL-3B 与 ScreenSpot，不能拆成推理链忠实因果或跨任务等质。原 AndroidControl 动作类型与 grounding 分开，不能从 offline 定位推真实 UI state 或动作成功。选择/标注、额外输出及真实执行验证都算。 | 仅报告：`AGENT-PLATFORM` Ch84，外部提交权和动作验收不由一份 grounding 图改变。 |
| #993 [CARDS v1](https://arxiv.org/html/2406.16306v1) → [v2 附录 D.1 表 9](https://arxiv.org/html/2406.16306v2#A4) | 新增概率接受与确定阈值的直接消融；Llama-7B/HH-RLHF 中概率法 RM 8.71 vs 9.01，却 66.1 vs 105.9 分钟，模型和 RM 调用皆更少。不能将偏好分数、输出质量和费用合为一数；拒绝回滚、尝试和验证成本、选择器/奖励偏差仍需在目标分布验收。 | 仅报告：`MODEL-SAMPLING` Ch20；保预算与代理分数的历史运行点，不改长期选择规则。 |
| #1070 [PortLLM v2](https://arxiv.org/html/2410.10870v2) → [v3 附录 A/B](https://arxiv.org/html/2410.10870v3#A1) | 新增四次模型更新的连续验证和 rank 分析，不能从一次可移植假定重复升级都保持同尺度。在 T=4 GPT4-LLM 底模上附原 patch 的 GSM8K 31.77 高于无 patch 14.94，低于 T=2 带 patch 的 42.15；异训练更新不是同一模型随时间的单变量因果。基础 patch 制备、更新匹配、每轮精度回归继续收费；不是对任意闭源 API 可打补丁。 | 仅报告：`TRAIN-LORA` Ch30，实际 checkpoint 及更新序列特例不足以改变资产兼容合同。 |
| #1212 [PTQ benchmark v2 Table 6](https://arxiv.org/html/2502.13178v2#S4.T6) → [v3 Table 6、App. B.3/C](https://arxiv.org/html/2502.13178v3#S3.T6) | **2025-04-01 重要修订线索改判排除。** 初稿误将移动章节的极低位跨架构表当新增，实际旧表已含 Llama3.1-8B 的同组 35.28／33.27 与 Mixtral 的 56.28／45.26（PPL、Acc 也同口径）。v3 新给逐任务 FP16 参照及对旧失败的解释，包括低精度小 scale 可能落同格；后者没有独立消融，此处未形成新的同预算采用判断。 | 不再列候选。不重打分，不改旧版日期、不写 Books；仅在实际新对照改变同一设计判断时重开。见[独立回执](INDEPENDENT.md#七项重要修订独立回执)。 |

## 重复、无实质变动、以及安全信号

- #548 [2503.23796](https://arxiv.org/abs/2503.23796) 现在明确撤回，Comments 标 replicated submission，并指向 [2502.04363v2](https://arxiv.org/abs/2502.04363v2)。同题、同六作者、同三机制，候选只记 #1201 的有效家族差分，不给撤回的 New 条目评分或 Books。
- #995 [Cascading KV v3](https://arxiv.org/html/2406.17808v3) → [v4](https://arxiv.org/html/2406.17808v4)；#1242 [分时 DiT PTQ v1](https://arxiv.org/html/2503.06930v1) → [v2](https://arxiv.org/html/2503.06930v2)：HTML paragraph、table 的去标签空白归一文本分别完全一致，主节标题与指标也同；不等资源字节相同，但未见改变采纳结论的技术动作，均不入选。
- #1221 [DeltaBench v2](https://arxiv.org/html/2502.19361v2) → [v3](https://arxiv.org/html/2502.19361v3)：对比方法、表结构和差分；新文字清楚标明策略切换的注释字段并透露平均每单元约 15 美元的人工标注成本，保作可复核成本旁证，不是验证方法或主评测结论改变，不重列候选或推广到其他任务。
- #1077 [MIRAGE-Bench v1](https://arxiv.org/html/2410.13716v1) → [v2](https://arxiv.org/html/2410.13716v2)：定点核 §§3–6/8、表结构；榜上的 NAACL 接收与文稿改写不是新 RAG 实验。验证仍在 oracle passages 上、不覆盖检索错误，GPT-4o 作为教师不能做独立人标；不重复入池。#1252 [KV 压缩综述 v1 PDF](https://arxiv.org/pdf/2503.11816v1) → [v2 PDF](https://arxiv.org/pdf/2503.11816v2)：均七页，聚焦选法分类和固定实验的摘要与主结果，未见新的部署反证；邀请出版不等今日新技术。
- #711 [Output Constraints as an Attack Surface](https://arxiv.org/abs/2503.24191v1) 是应抽检的 **具名安全反证**；可保留的防守命题仅为“生成格式合规不等策略合规，调用者提供的输出约束须纳入不可信边界，与独立内容/执行授权分开核”。不整理利用细节、操作复现或面向目标的规避流程；该用法未作为部署结论或候选整合。[PLATFORM-SECURITY Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) 与 [AGENT-TOOL-CALLING Ch78](../../../../../books/part-07-agent/78-tool-calling.md) 的确定授权与不可信 metadata 边界已能解释，不把反证当整套防守有效性。
- 安全敏感 Replacement 的原榜精确身份为 #979 `2406.01637v2`（多 Agent 的漏洞能力）、#1094 `2411.01705v2`（RAG 数据泄漏）、#1230 `2503.00223v2`（外部搜索/检索的权限面）。仅供独立核身份、版本及排除用途；本次不审或复现攻击过程，不把版本更新、旧攻击结果或泄漏测试当已验证的新防守。不进入 Books 或正面证据。

## 续审的独立任务边界

七项具名修订中六项保留、一项改判。只核本次差分，不重审旧版：CARDS v2 比接受规则与总费，PQCache v2 比跨阶段并用，PortLLM v3 比不同继续训练基座，DICE v2 比有限步数，On-device Sora v2 比跨模型试点，UI-R1 v2 只采新增的同评测分项图。PTQ benchmark v3 的旧表与真实新材料已分开，保本窗排除记录。不冒充独立回执。

- 续读 [PQCache v2 §4.2.5](https://arxiv.org/html/2407.12820v2#S4.SS2.SSS5)：70B 使用 PP、4×A800 80GB、选 1/5 tokens；同等/一半 CPU 每 GPU 资源为该设定下的模拟对照，且限制聚类迭代。不能把它当任意模型或生产 CPU 消耗结论，也不与表 5 的 8B MInference 联合切片合并。
- 续读 [PortLLM v3 附录 A](https://arxiv.org/html/2410.10870v3#A1)：T=1–4 为同一 Mistral-7B 路径依次继续预训练，而非任意 vendor 发布，对照含无 patch 的同代；不把反复用原 patch 等同每轮 patch 零成本发布。[UI-R1 v2 B.2](https://arxiv.org/html/2503.21620v2#A2.SS2)只把 reasoning tag 与 ScreenSpot 关联，保其指标边界，不视作底层行动或过程可靠性验证。

## 公开归属仍有条件

- #751 [Open-Reasoner-Zero 精确 v1](https://arxiv.org/abs/2503.24290v1) 本窗 arXiv New；作者[官方项目 News](https://github.com/Open-Reasoner-Zero/Open-Reasoner-Zero#news) 明记 02-18 已公开 WIP、权重/代码，另记 03-31 更新论文、小模型设置及退火数据，不能把通用 ORZ recipe 重定本窗。03-31 未标时区，能改变归属的只是“该重大增量首次公开是否跨北京午夜”；arXiv v1 写 03-31 16:36:05 UTC，是提交而非公开。README 的窗口历史 API 返回正式限流，已停止。终态保留候选（不评分、无 Books）：如作者公告带时区存档、更新发版或独立公共事件时间锚出现，由本日作者/主协调重开差额，只比较 §2.2/3 和附录中早 WIP 不具备的部分。
