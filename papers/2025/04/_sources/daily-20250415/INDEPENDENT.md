# 04/15 首批非作者准入校准

复核者：Mencius（Codex，本日非作者）。只核[首批七个家族和两项代表排除](DISCOVERY.md#首批独立校准)。落盘前复查日报 §6 和本日目录，未见其他认领或首批独立回执；不替代正式审阅、Books 或整日验收。

北京时间 2025-04-14，UTC `[2025-04-13T16:00Z,2025-04-14T16:00Z)`。[04-14 原始 CS 榜](https://web.archive.org/web/20250414020300id_/https://arxiv.org/list/cs/new)实解 1,906,769 B、SHA-256 `1ccb44e7d822f9187d58a686662692cf30ba71418cdeb1a7d12b2469eac5dee3`，榜头 Monday, 14 April 2025，335 New／51 Cross／261 Replacement；纽约周日 20:00 EDT 对北京周一 08:00。逐读 #28/#177/#186/#306/#335 完整榜摘，核四篇候选精确 v1 及三个官网发布；不以 arXiv Submitted、索引收录或文件上传猜首发，不逐扫宽榜。

## 七项准入

| 身份与日期证据 | 校准及正式审阅边界 |
| --- | --- |
| [GPT-4.1 API 家族](https://openai.com/index/gpt-4-1/) | **2+2+2=6，标准准入。** 重解析 [RSS](https://openai.com/news/rss.xml) 1,434 条，在本窗命中本公告 `04-14 10:00Z`，北京 18:00，4.1、mini、nano 同一家族。官网 Long Context 分单针位置/长度、MRCR 的 2/4/8 组相似请求消歧，以及 Graphwalks 的跨位置多跳；明确是三种任务，不用输入上限、单针命中或营销榜给多跳质量担保。正式核各长度、评价条件、公开集与内部集，Vision 和 TTFT 另计，不从接口上限推训练或推理实现。 |
| [GLM-4-0414 官方系列](https://github.com/zai-org/GLM-4#project-updates) | **2+2+2=6，标准准入，仅 04-14 这一开放模型系列。** 官方日级 Project Updates 与 Model Introduction 具名 base、dialogue、Z1 reasoning、Z1-Rumination；同一模型族把一般对话偏好、冷启动加持续 RL 的推理任务，以及搜索辅助开放任务分成不同分支，有实际训练分工与可检查的发布接口，不只是排行榜。已读[沉思版固定卡](https://huggingface.co/zai-org/GLM-Z1-Rumination-32B-0414/blob/f6f6dfc8f25fe688f0a69fa12d5104845588420c/README.md)及[提交记录](https://huggingface.co/api/models/zai-org/GLM-Z1-Rumination-32B-0414/commits/main)：`f6f6dfc...` 的 release commit 为 `04-14 15:59:09Z`，是文件锚，不是精确公众首发时分。Base/chat/Z1/沉思仓都有较早准备提交，不能就此提早作者公告；既有 AutoGLM 沉思产品也不能当作同一固定权重。作者英文通稿的 04-15 日期不替代 04-14。正式分作者披露、固定卡实际接口与未公开的训练/奖励细节，禁止把同族分数比较当单项干预归因。 |
| [vLLM v0.8.4 GitHub release](https://github.com/vllm-project/vllm/releases/tag/v0.8.4) | **3+2+2=7，深入准入，限 Llama 4 正确性差额。** 原 release `relative-time=04-14T06:14:20Z`（北京 14:14:20）；[PyPI](https://pypi.org/pypi/vllm/0.8.4/json)最早上传 `04-15T00:30:02.293100Z`（北京 08:30），不是本窗渠道。跳读精确 [v0.8.3](https://github.com/vllm-project/vllm/blob/v0.8.3/vllm/model_executor/models/llama4.py) 与 [v0.8.4](https://github.com/vllm-project/vllm/blob/v0.8.4/vllm/model_executor/models/llama4.py)：#16311 从各自按拼接的 `q_size/kv_size` 归一化，改为 reshape 后沿 `head_dim` 逐头统计；两版无可学 norm 权重，不写成“为每个头新增独立参数”。#16439 改的是未显式配置时、**引擎配置** `max_model_len > 32768` 的默认开关，实际 Q 温度缩放在 **NoPE 层**、attention 前，显式 generation 配置仍优先。旧版已有该计算分支，不写成 v0.8.4 新增所有 RoPE 层算法或按单请求过 32K 才启用。正式再核配置/算子等价及受测正确性，未运行复现或审全 release。 |
| New #177 [ActiveFlow v1](https://arxiv.org/abs/2504.08378v1) | **2+3+2=7，深入准入。** 用当前层预测多个未来层的活跃权重，把大块 flash 预读和计算交叠，并在 DRAM 的热缓存、预载、当步计算区分容量；稀疏自蒸馏另用于补偿近似输出。与只做低位权重或按层整块搬运不同。正式分预测覆盖/错读、当前缺失实际处理、重叠与容量/质量，绑定 I/O、峰值及硬件对照。4 月 11 日是提交，9 月 v2 不回填；定点查未见窗前同核原件。 |
| New #186 [MixDiT v1](https://arxiv.org/abs/2504.08398v1) | **2+2+2=6，标准准入。** 大值离群激活升精度会产生混合 MX GEMM；新增的执行选择是硬件支持混合乘加与精度格式转换，不是单纯让量化仿真变准。正式分激活/权重、格式转换、比较口径、模拟 ASIC 与实测 GPU，不把对 RTX 3090 数字当同硬件 speedup 或普遍无质量损失。[IEEE 同核论文](https://ieeexplore.ieee.org/abstract/document/10964526)明确发表 04-15，卷期为 Jan.–June 不证早稿，不反移 arXiv 公告。 |
| New #306 [Genius v1](https://arxiv.org/html/2504.08672v1#S2) | **2+2+2=6，标准准入。** 用后续 rollout 的平均 log-prob 构造步骤代理分布，分别用于继续探索和造偏好对，再用 ACO 对付代理与优势的估计不一致；不是用外部真值/判题器给这一步打分，也不是把模型自己的置信当真实正确率。§4 的采样与优化消融分责，正式核 rollout 预算、共用采样的损失比较及主观/客观分数反侧。作者仓后来的权重事件和 ACL 版本不换日。 |
| New #335 [GigaTok v1](https://arxiv.org/abs/2504.08736v1) | **2+2+2=6，标准准入。** 扩容时用预训练视觉表示约束 tokenizer latent，要求同时验重建、同配置下游 AR 生成和表示；decoder 优先、1D/2D 与 entropy loss 是各自设计选择，不由单个 rFID 或 3B 规模推出结论。精确原榜和[作者仓](https://github.com/silentview/gigatok#news)明确的 04-14 论文/代码/模型发布同向；不计成三个家族，也不搬 8 月 v2 或后发 ICCV。正式须绑定 token 预算、下游 AR 规模和采样设置。 |

## 两项代表排除

- **New #28 [Clinical Document Classification v1](https://arxiv.org/abs/2504.08040v1)：维持技术排除。** 完整题摘明确用 cTAKES 结构化 MIMIC-IV 出院摘要，八种模型各三次运行并以多数投票判 ICD-10；确实报告了准确性与一致性的不同方向。组间模型身份、大小、训练与推理配置并未单独配平，不是推理预算的受控对照，也没有新可迁移计分/运行机制。只据 v1，未为排除扩读临床内容。
- **[DolphinGemma 原公告](https://blog.google/innovation-and-ai/products/dolphingemma/)：维持领域排除，不是日期受阻。** 实取 JSON-LD `datePublished=04-14T13:00:00+00:00`，北京 21:00。原件是 SoundStream 与 Gemma 相关模型用于动物发声的序列预测，文中的 Pixel 6 实时处理、面向夏季的 Pixel 9 CHAT 及 DolphinGemma 后续开放不是同一项已验证的部署结果。没有可迁移端侧成本的受控比较，且项目本阶段暂缓 AI for Science。

七项均可进正式审阅（五标准、两深入）；两排不计候选。只写本回执，未审 #412/#583 或其它后续材料、未改主稿、其它日期、Books 或 State，也未签全天。

## 首批正式证据与两处逐字 Books PRE

复核者：主会话（本日报、证据、拟稿的非作者）。实际对读 [日报 §3–4](../../15/README.md)、[作者 EVIDENCE](EVIDENCE.md) 和下列精确来源；复用既签日期身份，不重定日期、不读无影响的后版或整份发布。材料均未复现。

- **GPT-4.1，6 标准，通过，已有覆盖。** [原文 Long Context / 公开评测附表](https://openai.com/index/gpt-4-1/#long-context)把单针与 MRCR 多相似请求、Graphwalks 分开。表中 2-needle 的 57.2→46.3% 只属 GPT-4.1 特定长度两点；GPT-4o 的 31.9% 对应 128K，1M 无该项。BFS 61.7/19.0 是前后长度桶，不能当 128K/1M 单因素或生产耗时。实际 Ch22 已按声明长度、检索和组合对照验证，不新写。
- **GLM-4-0414，6 标准，通过，仅报告。** [原项目](https://github.com/zai-org/GLM-4)的 15T 指 base 训练，普通对话、Z1、沉思的奖励和检索权限须分开。[沉思固定原卡](https://huggingface.co/zai-org/GLM-Z1-Rumination-32B-0414/raw/f6f6dfc8f25fe688f0a69fa12d5104845588420c/README.md)的 `mock_search_res`、`mock_click_res`、`mock_open_res` 不证明检索质量，温度仅该示例。缺等预算因果，保具体发布而不加通用工具/训练规则。
- **vLLM v0.8.4，7 深入，通过，Ch50 窄差额。** 实取 [v0.8.3](https://raw.githubusercontent.com/vllm-project/vllm/v0.8.3/vllm/model_executor/models/llama4.py) 与 [v0.8.4](https://raw.githubusercontent.com/vllm-project/vllm/v0.8.4/vllm/model_executor/models/llama4.py) 的固定原码。该模块确以 `use_qk_norm and not nope` 受限；旧 Q/K 各用本 rank 拼接宽度统计，新版 Q 与 KV 数各拆、以 `head_dim` 逐头，使用同一个 `has_weight=False` 算子不共享方差。实比 [#16439](https://github.com/vllm-project/vllm/pull/16439) 放置默认阈值的差分，显式 generation 配置优先于 `max_model_len > 32768` fallback，单请求位置只决定已开启 NoPE 路径中的实际缩放。局部分页的 v0/v1 路径和后端边界不能代模型整体一致性，不把本 tag 全部变化或旧 PR 当新家族。Ch50 本身以加载/运行时职责切开，却没写实际 checkpoint 的归约维、配置优先级与短长输入回归的联合判据。
- **ActiveFlow，7 深入，通过，Ch54 窄差额。** [v1 §§3–4/Figs. 8–11、Eqs. 5–9](https://arxiv.org/html/2504.08378v1#S4)确由当前 activation 预测后继层组，flash 重排换大块读，miss 在真实 Top-K 就绪后单算小块补读；作者模型只将预取与 compute 取 max，KV 为所测固定规模，不证明任意缓存并发预算。§7 Fig.14 的 Q4_0 手机上 60% 是对全量内存比例，OnePlus 12 慢 54% 不能和 Fig.15 的 60% 稀疏或 Fig.16 八层消融混写。稀疏训练、驻留与读路径成本分开。Ch54 已有按层定序、通道窗口和 MoE 预取，但实际 Top-K 的 demand 读取与未来组大块预取共用的预算/等待公式尚未在该段表达。
- **MixDiT，6 标准，通过，仅报告。** [v1 §III/V，Tables II/III](https://arxiv.org/html/2504.08398v1#S5)的线性通道重排与 activation×activation 的 per-head 选择不混同。SD3-1024 FID 72.48/74.07 与 CLIP 29.34/29.56 分向，2.10–5.32× 为定制模拟器对 RTX 3090 的异构对照；不给通用 GPU 加速或实硅结论。
- **Genius，6 标准，通过，仅报告。** [v1 §2、§4 Tables 3–4](https://arxiv.org/html/2504.08672v1#S4)区分续写代理驱动采样与训练损失；Table 4 同组过程的 ACO 57.08 与 DPO 55.51，Table 3 换探索也改变可见 rollout。没有外部判题不等序列自分是真反馈，额外采样费用保留，不写自我改进保证。
- **GigaTok，6 标准，通过，已有覆盖。** [v1 Tables 2–4](https://arxiv.org/html/2504.08736v1#S4)的 S/B 配置 gFID 可更好而线性 probe 反退；同 111M AR 的 tokenizer 扩大曲线不能跨 AR/采样预算比较。32.4% / 9.9% 都是 XXL decoder 在不同 AR 配置的比例，分母不同。实读 Ch23 三类消费者的现有分工与讨论，不重写。

### 实际 PRE 与位置

- **Ch50 逐字拟段通过，插位应前移一段。** 保 [现文 L26「用户看到的 stream 是否稳定」](../../../../../books/part-05-inference-system/50-vllm.md#L26)和 L28 的「vLLM 的系统切入点是」原句，把已签 EVIDENCE 中的兼容性一段放在二者之间：接 loader/运行职责，之后仍以 GPU 容量承接紧邻 PagedAttention 标题。不要在容量段与 PagedAttention 两者之间另打断。章当前 SHA-256 `e868e7741c44572850008c3f6f342053771bbb52c7cfb111ff3ece79a224db65`，确无 `SF-2025-VLLM-0-8-4`，只批准该段。
- **Ch54 逐字拟段与原写位通过。** 按 [现文 L447 Pie](../../../../../books/part-05-inference-system/54-gpu-memory.md#L447)后、L449「权重下沉到 flash 后」前落入已签段；L449/451 的逐帧 VLM 两段不拆、不改。Pie 是已知 KV 访问顺序，ActiveFlow 的跨层集合先预测、同层 Top-K 后证实；逐帧 VLM 在另一个目标下选近似通道窗口，不合并语义或费用。当前章 SHA-256 `919a5deb99989649acdc5a2125fef43703abb7afdbbb9bdcc84e3687f5f7c8f6`，无 `SF-2025-ARXIV-2504-08378`，只批准该段。

通过的是正式分项证据和两段 exact PRE（EVIDENCE.md SHA-256 `fff8a2ba7b614b684943963cc9beed24f4f320961499e275684f0f07d704f7a0`）。请协调当前相邻写位；写入必须回读实际稿并由非作者写后复核，未预签 POST 或 DAY。

## Ch50 vLLM 与 Ch54 ActiveFlow 实际写后

复核者：主会话（本日报及两处写入的非作者）。实际读入两章和两侧，逐字比已签 EVIDENCE，源标记均只一次。以下写后 SHA 及删除新增段与随后的空行所恢复的整章 SHA 互相核对，证明两侧未被这次写入改动：

- **Ch50 通过**：[实际 L28](../../../../../books/part-05-inference-system/50-vllm.md#L28)在 loader / serving 职责条目之后、容量过渡前；PagedAttention 的承接仍在。写后 `f36f1f6982d7e1ab955f854d850b0fa97b9a8f3018bae2b0fbbf9a66c8fcc8af`，逆向恢复 `e868e7741c44572850008c3f6f342053771bbb52c7cfb111ff3ece79a224db65`，源标 `SF-2025-VLLM-0-8-4`。只说明两条固定版本的算子／默认配置条件，保参考后端和逐设置回归，不作 V1 全部后端/模型保证。
- **Ch54 通过**：[实际 L449](../../../../../books/part-05-inference-system/54-gpu-memory.md#L449)紧随 Pie、在逐帧 VLM 的完整相邻两段之前。写后 `439ce38d65c12ed31c28771b5ff26298dd6ccdcc03ede59202aab6791c7e4bf7`，逆向恢复 `919a5deb99989649acdc5a2125fef43703abb7afdbbb9bdcc84e3687f5f7c8f6`，源标 `SF-2025-ARXIV-2504-08378`。有实际需求的补读与提早预载仍分开计，Q4_0 手机反侧和 budget 回退不删。

实跑 `git diff --check HEAD` 通过；两项可同步实际整合。该回执只针对 Books POST，不预签后批或整日。
## 日级独立验收

复核者：主会话（非该日报或书稿作者），合并 Harvey 的[后批独立复核](INDEPENDENT_BATCH2.md)。实盘候选 20 项、证据 20 段，16 标准、4 深入（其中 1 重要修订不重复评分），14 仅报告、4 已有覆盖、2 已实际整合，两处延用前节实际 POST。两批未变项沿用，不重读全文。

五处修后核定：对照 [实际 EVIDENCE_2](EVIDENCE_2.md) 与 [实际日报 §3/4](../../15/README.md#3-候选与判断)。SEAL 已明确训练 MATH 与测试 MATH-500，未知重合不补证；DocAgent 只保正文／Table 4 方向一致性，不采 Table 5 的存在率方向；Block Verification 的两组新增对照与 v2 已有的 LM1B greedy 反侧已拆。附证的 SWE-PolyBench 将原 Agentless 的 Python 约束与四语 Agentless-PB 分开，ModernBERT 将同 tokenizer 列回控制项。五处均通过，不改变原日期、分数、评审级别或 Books 处置。

来源复核：对读 [官方 CS 日期原件、三个榜段及两轮查询](DISCOVERY.md#原榜与实际查询)和 Harvey 原榜哈希、20 条中适用的榜位与版本；主题检索覆盖模型、训练、系统、模态与 Agent，647 只表示原榜规模，不是逐篇筛完或候选数。对读 [各日常入口实际范围](SOURCES.md#已取得的范围)，抽核 Meta p9 ARD/Locate3D 两卡、Google Publications 非日序首屏与明确不同的月档、MiniMax 旧 News 新卡及 PyPI 0.0.8/0.0.9 的日期边界；不靠现行目录清零。两项 GitHub 限流没重试、没换路，用户暂停来源不作判断。vLLM 仅核已触发的 v0.8.4；不是另跑周源。

明确排除抽核：#3 比对实取的 17 页 03-14 作者 PDF（ScreenSeekeR pp.5–6、48.1 p.8、中文 pp.11–12）与 [arXiv v1](https://arxiv.org/html/2504.07981v1#S4.SS2)，本窗不是这两项的首次公开；#577 的旧/新原件仅核防守评估和修复保证，TeX 清理不重列为防守新证据；#583 对读相邻 v2/v3 §§2–6，§§2、3、5 文本一致，§4 和 §6 是 value-model 命名澄清，无实验、方程或目标变化。#40 用原作者较早发布及项目范围排除；#233 [§5 的 899 对 725 tokens](https://arxiv.org/html/2504.08525v1#S5)不是广泛模型、恢复或运行时实证；Meta [欧洲公告](https://about.fb.com/news/2025/04/making-ai-work-harder-for-europeans/)属策略与资料来源通告，不披露训练新机制；MiniMax [4 月 14 日公告](https://www.minimax.cn/news/minimax-mcp)与当日之前的 0.0.8 wheel 工具声明重复，不计同能力第二次；#283 定点按防御要求／局限维持设计建议，不采用进攻复现。继承原 #28 和 DolphinGemma 两种范围抽样；未把未抽中的宽榜无信号材料说成已全量排除。未发现同类错误需扩大样本。

**通过。** 在日报明确列出 [来源停点中的外部名录缺口](SOURCES.md#尚未关闭)，要求足以恢复特定日段的原始证据；这些本窗终态保留项不支持正面证据、Books 或无遗漏断言。日级独审已结束；最终 §6 保机器校验与语义复核分开。
