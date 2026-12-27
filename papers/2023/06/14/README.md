# Daily Research — 2023-06-14

**规范：** V3
**窗口：** 2023-06-13 ～ 2023-06-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T17:42:59+08:00

## 1. 结论

二十二个入选家族均完成独立复核：十五项标准首发或工件、两项深入首发、五项重要修订（深入，不重复评分）。LongMem 已整合至 Ch22，区分历史 K/V 的冻结写者、可训读者和寻址粒度；IFactor 已整合至 Ch25，区分世界模型保存的状态与策略需要读取的状态。两处实际 Books 写后均通过。本窗无剩余可执行工作；旧目录、日期与授权限制按 §5 隔离，不声称来源完整无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,481 条，本窗日期字段命中一条 [Function calling](https://openai.com/index/function-calling-and-other-api-updates/)；实取[旧页回放](https://web.archive.org/web/20230613171039id_/https://openai.com/blog/function-calling-and-other-api-updates)为 17:10:39Z，[官号公告](https://x.com/OpenAI/status/1668668732347129856)为 17:16:42Z，均在北京 06-14。 | 已检查 | 不把 RSS 07:00Z（PDT 午夜）当确时或 API 可用时间，未证实该技术事件落窗；只有窗内官方发布或可用原件才重开。 |
| SRC-ANTHROPIC | [News 邻接](https://www.anthropic.com/news?subjects=alignment)见 [AI accountability](https://www.anthropic.com/news/charting-a-path-to-ai-accountability)，公开字段 06-13 00:00Z，正文是 NTIA 政策回应，不是新模型、实现或实证评测。 | 受阻 | 当期 Research 精确 CDX 为空；现有主题列表非全量 Research 日索引，如获按日研究索引再重开。 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2023/06/)的 06-13 [视觉注意](https://research.google/blog/enabling-delightful-user-experiences-via-predictive-models-of-human-attention/)是专用图像显著性/注视预测与界面编辑，范围排除；比对 DeepMind [06-12](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems/)/[06-14](https://deepmind.google/blog/google-cloud-driving-digital-transformation/)官方日期锚。 | 受阻 | DeepMind 三种 blog 历史键、Publications 精确 CDX 均无当期回放；如取得具日刊表才补缺，不以邻接证明全量。 |
| SRC-META-AI | [06-13 14:52 UTC FAIR 旧页](https://web.archive.org/web/20230613145231id_/https://ai.facebook.com/blog/yann-lecun-ai-model-i-jepa/)实取 I-JEPA 工件发布；Newsroom API 同窗一条区域研发中心介绍；FAIR Research 网关同窗可见。 | 受阻 | FAIR 同日 Blog/Publication 列表的精确 CDX 空；工件事件已证实，不以这项或 Newsroom 代完整 FAIR 列表。 |
| SRC-QWEN | [阿里云同期刊表](https://www.alibabacloud.com/es/press-room?_p_lc=1)的 06-13 为普通云客户公告；[通义千问官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11，[Qwen 作者仓](https://github.com/QwenLM/Qwen)的 7B / Chat 首开源 News 在 08-03。 | 已检查 | 限通义、开源仓与刊表切片，不把晚期开源仓当六月全集。 |
| SRC-DEEPSEEK | [官方 Research/News](https://www.deepseek.com/en/news/)与[透明度目录](https://www.deepseek.com/en/transparency/)不回填本窗；[DeepSeek-Coder 仓](https://github.com/deepseek-ai/DeepSeek-Coder)创建在 2023-10-20，[作者版论文](https://arxiv.org/abs/2401.14196v1)提交在 2024-01-25。 | 受阻 | 早期具日档/作者工件若可恢复再核，不用晚期版本充当当窗无事证据。 |
| SRC-MOONSHOT | [官方站](https://www.moonshot.cn/)与[平台文档](https://platform.moonshot.cn/docs/intro)可访问，无本窗可定日工件；Kimi-K2 作者仓本窗 API 403。 | 受阻 | 当前页无逐日早期目录，只有具日早期作者原件才重开。 |
| SRC-TENCENT-HUNYUAN | 既有暂停继续有效，未派发备用入口。 | 受阻 | 用户授权前不访问、不宣称覆盖。 |
| SRC-ZAI | [ChatGLM-6B main 作者网页](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-06-12&until=2023-06-14)两条 WebGLM 相关更改均北京 06-14 下午；[作者仓 News](https://github.com/THUDM/WebGLM#news)同标 06-14，[论文 v1](https://arxiv.org/abs/2306.07906v1)提交 06-13 16:57:53Z，已在窗后。 | 已检查 | 可见作者发布和主要仓切片未见当窗具名事件，不外推到非公开/缺档记录；不把 HF 显示题录或早期提交当窗内发布。 |
| SRC-BYTEDANCE-SEED | [官站论文目录](https://seed.bytedance.com/en/public_papers)的回填 API 按站点调用用 `x-tt-locale: US`，2023 论文 10+1 到终页；本窗一条题录指向 `2306.02982`，非首发证明，按范围隔离不计。 | 已检查 | CN 同款及 US/CN 其他 article type 返回空；仅说明当前切片，若获独立当期技术博客目录再补，不称中文全量。 |
| SRC-BAIDU-ERNIE | [作者网页 develop 提交](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-06-12&until=2023-06-14)在查询窗无结果；[文心产品史](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)给出 3.5 的五月内测，[千帆变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 2023 年六月只列月级接口变更。 | 受阻 | 六月变更不采作 06-13 证据；需具日的官方部署/发布记录或可定时的同时期页面。 |
| SRC-XIAOMI-MIMO | [MiMo 官站](https://mimo.xiaomi.com/)与[作者仓](https://github.com/XiaomiMiMo/MiMo)，仓创建 2025-04-26T09:31:17Z。 | 不适用 | 仅清单 MiMo 家族，不对小米所有研究作结论。 |
| SRC-MINIMAX | [官网 News](https://www.minimax.io/news)当前未见具日早档，[发行人里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf#page=204)仅把相近事件细化到月，MiniMax Text 01 在 2025 年；作者仓本窗 API 403。 | 受阻 | 六月月级记录不能归到 06-13；需具体作者发布、技术原件与当日归属。 |
| SRC-ARXIV | [同期 CS 原榜](../_sources/daily-20230614/ARXIV_CS_NEW_20230613005933.html.gz)与[15:50 回放](https://web.archive.org/web/20230613155005id_/https://arxiv.org/list/cs/new)同序；543 New、79 Cross、400 Replace，一页 1,022 个唯一 ID。以首/副类完成约定四组主题筛选、语义查漏及具名父子版比较。 | 已检查 | [具名处置及专类停点](../_sources/daily-20230614/DISCOVERY.md#arxiv-实际停点)与[独立三组抽核](../_sources/daily-20230614/DAY_REVIEW.md#四类主题公告与排除)已记录；限实际主题及路由，不外推专类全量或主类首发。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FasterViT v1](https://arxiv.org/html/2306.06189v1#S3) | 2023-06-13 | 用可反复交换的载体 token 分离视觉跨窗访问与局部读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：二维视觉质量/固定批吞吐不代一般 Attention 或 LLM 执行 |
| [LongMem v1](https://arxiv.org/html/2306.07174v1#S2) | 2023-06-13 | 拆开历史 KV 的冻结写者、可训读者及检索粒度，阻断训练写者变化导致的编码漂移；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 State continuity](../../../../books/part-02-model/22-long-context.md#state-continuity历史可访问与计算连续性不是同一问题)；[Dalton 独立 POST 已关闭](../_sources/daily-20230614/FIRST_BATCH_REVIEW.md#longmem-review-notes-差额闭环) |
| [I-JEPA 工件发布](https://ai.meta.com/blog/yann-lecun-ai-model-i-jepa/) | 2023-06-13 | 旧论文外新公开训练代码和 checkpoint，使重训与验证冻结表示可以分别检查；1 + 2 + 2 = 5 | 标准完成 | 仅报告：工件事件不改变旧论文目标，不作动作条件世界模型证据 |
| [GKD v1](https://arxiv.org/html/2306.06629v1#S3) | 2023-06-13 | 师生匹配参数配对分片并保留中间特征损失，用 hook 区分提取与运算干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实现和容量工作点，不改变 Ch37 分片/重分布职责或 Ch29 监督合同 |
| [2-D SSM v1](https://arxiv.org/html/2306.06635v1#S3) | 2023-06-13 | 二维状态由相邻轴共同推进，非只独立轴卷积相乘；2 + 2 + 2 = 6 | 标准完成 | 仅报告：二维非因果视觉归纳偏置不是 Ch22 长序列的运行态替换 |
| [Fast Diffusion Model v1](https://arxiv.org/html/2306.06991v1#S4) | 2023-06-13 | 改变前向扰动核并随之训练去噪器，同采样器分开比较训练暴露量与 NFE；2 + 2 + 2 = 6 | 标准完成 | 仅报告：维持 Ch24 正向目标/反向求解分账，不以受限图像曲线推广通用 sampler |
| [GAP v1](https://arxiv.org/html/2306.07052v1#S3) | 2023-06-13 | 在无任务训练标签的文本上短步最大化原语言建模损失，依赖分任务留出评价选点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：OPT 的选点信号与分类反例不足以改变 Ch29 目标或引入默认 recipe |
| [LAMM v1](https://arxiv.org/html/2306.06687v1#S4) | 2023-06-13 | 分开 2D/点云输入的适配与开放语言输出验收，明确哪一层由解析器/位置判据决定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评测口径和已测反侧，不把图文/点云共用 LLM 改称 Ch25/26 动作模型 |
| [Recursion of Thought v1](https://arxiv.org/html/2306.06891v1#S3) | 2023-06-13 | 让模型用训练过的标记创建局部上下文、由运行器返回子结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成算术/算法协议，不能代 Agent 分解验证或 Ch22 历史访问 |
| [QAT Adaptive Coreset Selection v1](https://arxiv.org/html/2306.07215v1#S4) | 2023-06-13 | 按量化模型当前误差与师生分歧定期重选训练样本，比较评分周期与实际训练费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种小视觉分类器，不以同子集分数改 Ch49 的目标模型量化与执行验收 |
| [Chain-of-Knowledge v1](https://arxiv.org/html/2306.06427v1#S3) | 2023-06-13 | 区分证据三元组与解释，并用知识库加一致性评分触发有限重答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：没有证明解释因果忠实或外证可靠性，不改变 Ch80 修复和独立结果门 |
| [IFactor v1](https://arxiv.org/html/2306.06561v1#S3) | 2023-06-13 | 分别用单步动作直接性和未来回报相关性划分潜状态，区分世界模型更新和 policy 消费；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 Latent dynamics](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-dynamics)，模型与策略读取范围分开 |
| [RestGPT v1](https://arxiv.org/html/2306.06624v1#S3) | 2023-06-13 | 将 OAS 的目录、参数和响应契约分给不同消费阶段并按工具结果再决策；2 + 2 + 1 = 5 | 标准完成 | 仅报告：普通查询演示；不替 Ch78 的独立参数校验、动作授权和结果核验 |
| [N-gram Approximation v1](https://arxiv.org/html/2306.06892v1#S3) | 2023-06-13 | 用 GPT-2 生成域内文本给旧三元 LM 做插值，显式比较有限词表与直接概率近似；2 + 2 + 2 = 6 | 标准完成 | 仅报告：旧 ASR 语言分量可共存，不改变 Ch11 词表/概率的真实支持或全链评价 |
| [Gradual Rank Increase v1](https://arxiv.org/html/2306.07042v1#S4) | 2023-06-13 | 比较小初始化对角模型的分阶段秩增加与非对角 ViT 的谱；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把 attention 乘积谱变成 Ch30 的全参低秩定理或 LoRA 秩选择 |
| [GLSCL v1](https://arxiv.org/pdf/2306.07096v1) | 2023-06-13 | 视觉语言补全分离全局表示与局部 token 特征监督，实际设置用不同遮挡强度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务级特征补全不改 Ch23 的对齐、可读出与真实检索权限 |
| [Orthogonal Finetuning v1](https://arxiv.org/html/2306.07280v1#S3) | 2023-06-13 | 给同层冻结列向量乘共享正交变换，区分保持列间几何与约束偏离原参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30 是模型适配的唯一关联，所测生成代理不能证明原功能保持，不提写回 |
| [Lazy Neuron v1→v2](https://arxiv.org/html/2210.06313v2#A2.SS3) | 2023-06-13 | 重要修订：新增微调前后非零率对照及训练曲线；不重复评分 | 深入完成 | 仅报告：Ch16 已分激活形态、真实执行与任务回归；没有跨输入 active set 稳定性或新增 runtime 保证 |
| [FITCompress v1→v2](https://arxiv.org/html/2302.07612v2#S4) | 2023-06-13 | 重要修订：扩大模型/任务对照，新增独立硬件微测及更完整恢复配置；不重复评分 | 深入完成 | 仅报告：Ch49 按真实 layout、算子和全链重验；新硬件曲线没有测 FITCompress 模型端到端 |
| [FlexGen v1→v2](https://arxiv.org/html/2303.06865v2#A1.SS4) | 2023-06-13 | 重要修订：新增变长批有效 token 计量及 SSD 状态对照；不重复评分 | 深入完成 | 仅报告：在 Ch56 现有调度/真实负载计量下作为离线配置对照，不更改在线 SLO |
| [LLM-Blender v1→v2](https://arxiv.org/html/2306.02561v2#A3.SS3) | 2023-06-13 | 重要修订：新增在未见训练折生成 reranker 候选及普通 NLG 验证；不重复评分 | 深入完成 | 仅报告：保留此候选制备协议，不以三任务 BLEU/ROUGE 取代 Ch80 的选择器外证或 Ch27 数据分割原则 |
| [Multimodal C4 v1→v2](https://arxiv.org/html/2304.06939v2#S4) | 2023-06-13 | 重要修订：重抽人工抽样的口径并新增文本页面/图像宿主两个来源分布；不重复评分 | 深入完成 | 仅报告：保留数据版本和来源分母，不用采集域计数签图像归属、许可或训练收益 |

## 4. 证据与知识整合

### [FasterViT v1](https://arxiv.org/html/2306.06189v1#S3)

New #36。§3 Fig.4/Eqs.3–7 每个分辨率 stage 初始化各窗的载体，载体跨窗注意，再与各自局部 patch 合并读写并拆回，不是 patch 全局注意。§6.1 Table 9 同 FasterViT-2 去 CT attention，从头训练损失 0.13 点、训练后拿掉损失 3.85 点，所列吞吐比 1.00；两种干预不是同一结果。Table 1 的 224px FasterViT-0 / Swin-T 为 5802/2758 img/s、82.1/81.3 top-1，绑定 A100、batch 128、主文 PyTorch 1.13；该计时精度及在线 SLO 未从表中确定，整模型差异不单归 HAT。Appendix D TensorRT batch 1 是另一协议。载体池化、二级注意力与质量回归有成本，不授语言 causal cache 或服务提速。

### [LongMem v1](https://arxiv.org/html/2306.07174v1#S2)

New #489。§2.1–2.3 冻结 24 层 GPT-2*，缓存其第 18 层 KV；另训有主干残差的 12 层 SideNet。每 query 用块均值 key 提名，再展开原 token 级 KV，local/memory 分别归一后按头门控组合，块均值不当最终 value。§3.1–3.2 主干 407M，整模型 558M，适配 26B tokens；Table 2 本地 1k、库 65k 的 arXiv PPL 为 LongMem 10.05、MemTRM 10.81，裸 GPT-2* 为 11.05。该长文本工作点每 query 取 16 个四 token 块；作者 exact FAISS 检索约 15ms/1k tokens，约主干前向的 55%，不是双网总墙钟，该数字旁未注明硬件型号与精度。结构/参数与适配路径有别，不把全部收益归冻结；ChapterBreak 表中的无界不是任意长度实测（前缀 4/6/8k）。

主协调已将唯一家族段 `SF-2023-ARXIV-2306-07174` 写入 [Ch22 State continuity](../../../../books/part-02-model/22-long-context.md#state-continuity历史可访问与计算连续性不是同一问题)，位于显式原文检索与有损递归的对照之后、在线 latent context 段之前。新增的是冻结历史 K/V 写者、另训读者、块寻址与原 token 读取的分工；不授精确回放、跨编码版本默认复用或部署净加速。[Review notes](../../../../books/part-02-model/22-long-context.md#review-notes)已链接独立回执，并写明更换编码版本须先验证兼容性或重建；[Dalton 的实际 POST](../_sources/daily-20230614/FIRST_BATCH_REVIEW.md#longmem-ch22-窄范围实际-post)及[差额闭环](../_sources/daily-20230614/FIRST_BATCH_REVIEW.md#longmem-review-notes-差额闭环)仅覆盖本处。

### [I-JEPA 工件发布](https://ai.meta.com/blog/yann-lecun-ai-model-i-jepa/)

2023-06-13 14:52:31 UTC [作者旧页回放](https://web.archive.org/web/20230613145231id_/https://ai.facebook.com/blog/yann-lecun-ai-model-i-jepa/)已经写明公开训练代码及 checkpoint，是窗内可见证据，不是时刻证明；[论文 v1](https://arxiv.org/abs/2301.08243v1)是 1 月旧论文。[作者现行仓](https://github.com/facebookresearch/ijepa#pretrained-models)分别列测试架构、patch/分辨率、checkpoint、日志、配置，例如 H/14 224 与 H/16 448 均标 300 epochs、ImageNet-1K；不倒推上线当刻逐文件齐备。已有工件让 checkpoint 下游验证和按配置重训可分别进行；本次未执行，不作为重训复现、净收益或真实行动证据，不写 Books。

### [GKD v1](https://arxiv.org/html/2306.06629v1#S3)

New #252。§3.2 Fig.2 同卡放师生配对参数片以保留中间特征比较，减少全模型逐卡复制造成的驻留；§3.3 Fig.3 的提取 hook 与改变前向的运算 hook 不等同，辅助模型按配置计算 loss。§4.2 Table 3 是 TinyBERT 预训练蒸馏、8×A100 40GB、microbatch 1、梯度累积 1；旧策略 6B→1.2B OOM，配对策略该档 GPU CA 21.40 GB、85.61 ms/样本。100B→20B 至 36.88 GB CA、9,081.97 ms/样本与 410.83 GB CPU 内存，使用 MP 8、ZeRO 与 offload，下一档 110B→22B 仍 OOM。表 2 的 SuperGLUE 验证是另一批尺度的三种子实验，不替百 B 能力或速度；精度未绑定到该表。由此选容量落点时同时算两模型的激活、通信和 offload，不把承载变成训练净加速。

### [2-D SSM v1](https://arxiv.org/html/2306.06635v1#S3)

New #255。§3.3–4.1 用交叉状态矩阵让两个轴相互影响；受限参数下可回到独立轴的 S4ND；实际在视觉块前以核及二维 FFT 读入空间偏置，不移除后续 Attention。§5 Table 1 同一 Swin 骨架复现基线 T-IN 61.29，SSM-r 65.77、所列训练时长 2.16×，复杂参数 SSM-c 则 12.76、2.18×；训练时长以无附加层的 Swin 为单位，不当服务时延。近似的参数量不替 FFT/物化或训练成本，单一视觉协议不移植到语言 causal 状态。

### [Fast Diffusion Model v1](https://arxiv.org/html/2306.06991v1#S4)

New #414。§4 正向引入动量状态并改边缘扰动核，反向去噪器用改后的扰动输入/损失训练；沿用 Heun 不是对旧 checkpoint 免费换 solver。§5 Table 3，AFHQv2 64²、各训练暴露 200M 图像样本、报告合成 50k 图，25 NFE 下 EDM-FDM FID 2.32 vs EDM 2.78；原 EDM 79 NFE 为 2.37。§5 Table 2 的同数据早期反例：50M 暴露时 VP-FDM 25.70 vs VP 3.46。NFE 比和训练样本数分别计，不当显卡墙钟或服务加速；重训、回归和具体各步成本不能省。

### [GAP v1](https://arxiv.org/html/2306.07052v1#S3)

New #444。§3 直接对原 next-token NLL 作梯度上升，不是先上升再下降的 SAM，也不是用任务训练标签优化。§4 在 OPT 上采无标签文本做少步试验，同模型尺度对照；Table 1 的 1.3B 对话平均 F1 13.5→14.0、MAUVE 48.2→69.5，系四套对话题选过的验证 checkpoint 且排 outliers，不能当随机运行中位数。Fig.2 / §4.3 的 8 个分类任务，350M 和 2.7B 中位数反而较基线差；单 run 40GB A100 不等 300-run 预算。落点需要固定独立留出集与回归任务，比较选点费用、生成长度漂移和分类反退，不据此批准通用泛化。

### [Lazy Neuron v1→v2](https://arxiv.org/html/2210.06313v2#A2.SS3)

Replace #742。父版 [§4.2/Fig.7](https://arxiv.org/html/2210.06313v1#S4.SS2)已有 TPUv4 单流贪心 decoder 的按 token 计时，新版约 10% 的叙述不是新运行实验。v2 新增 App.B.3/Fig.B.12：同 T5 的 C4 预训练后与 NQ 微调后比较编码器/解码器中间层非零率，使用外部 DPR 所取的同组 20 段落，两个分支均不计 padding；图示未见大幅改变量，不作精确测值、同 neuron 重合或跨任务不变。App.C.1 是 ImageNet-21K 的 ViT 训练曲线，较大 k 的曲线接近，非训练墙钟。保留 Ch16 的按实际激活和算子重验，不从跨阶段非零比例签无损或部署速度。

父版已测 T5-11B 的 k≤128 约 10% wall-time 减少、k=256 降幅较小；同口径下仍先算第一层再由近似 top-k（目标 recall 0.95）缩第二层，不能把新图的高稀疏或训练曲线当作此收益的独立实证。部署前分测变化后的 active-set、质量、真实 kernel 与索引费用，非零率保持但集合或负载失配时回到密集执行。

### [FlexGen v1→v2](https://arxiv.org/html/2303.06865v2#A1.SS4)

Replace #853。[父版 §4–6](https://arxiv.org/html/2303.06865v1#S4)已有分块卸载、放置搜索和定长吞吐；v2 App.A.4 Table 24 新增 SSD 对照，1×T4、OPT-175B、512/32，其中同样开启 PageCacheManagement 时，1.6 GB/s 读的本地盘为 0.49 生成 token/s，0.5 GB/s 读的持久盘为 0.292；OPT-30B 不用盘，两者皆 7.32。不开该工具的两行是另一口径。Table 25 的 MMLU 代数为 padded 251.5 vs non-padding 188.6 token/s（输入及输出同算），不同于 Table 24 的生成 token/s；该表未逐行绑定模型大小/精度，不能拼成单一配置，也不测请求尾延迟。报告该离线测量边界，不将更大批或更快盘批准成单请求收益。

同附录 Table 12 的 1×3090/125GB DRAM/1TB SSD、512/32 下，OPT-6.7B 未压缩 233.756、4 bit 120.178 生成 token/s，175B 则 0.384→1.114；各行 batch/放置也改变，不能做纯压缩因果估计。应把 tier 容量、page cache、读写吞吐、padding 后真实 token 与总墙钟分账；IO 不节省或任务质量退时保原精度/较小模型或已验的驻留路径。

### [LLM-Blender v1→v2](https://arxiv.org/html/2306.02561v2#A3.SS3)

Replace #970。[父版 §3–5](https://arxiv.org/html/2306.02561v1#S3)已有 PairRanker/GenFuser；v2 App.C.3 将任务训练集切成两半，各自产生另一半候选，推理则用公开全量微调 checkpoint 生成验证/测试候选，不能拿 generator 的 in-sample 答案训练排序器后当部署候选。App.C.4/Table 6 的 WMT18 中英，Opus-MT 19.29 BLEU，pair max-logits 20.47、逐候选 MLM 16.35；这些是候选排序结果，不是新增 GenFuser 设置、跨任务保证或独立人工质量。比较数、生成多候选和两个半折模型均计费；App.C.5 的排序置换一致率只在其协议下，不能代目标评估。

§C.3 的两个解码法各 15 候选；Table 5 T5-large/CommonGen 中，bubble 的 CIDEr 15.93 略高于 max-logits 15.86，BLEU 则 15.30 低于 15.40。Fig.6 的比较次数不是真实墙钟，选法按任务和目标调整；同任务迁移到 GPT-3 候选不等无适配跨任务泛化。保留原生成/便宜 reranker 作成本边界；产物需保存候选 checkpoint、未见折与原指标，防止排序器在新候选人口失配。

### [LAMM v1](https://arxiv.org/html/2306.06687v1#S4)

New #279。§4 Fig.2 用任务定义、输出格式与实体提取将自由输出转为可核对象；框内点的二元命中率不是框 IoU，GPT 排序也不是外部真值。§5.1 图像和点云用各自编码与投影/LoRA，共用 Vicuna-13B；原文称在 4×A100 训练。§5 Table 2 VOC2012 mAP@0.5 为零样本 4.82、任务微调 13.48；Table 3 ScanRefer 零样本失败、微调 3.38，ScanQA 改成多选，99.89 对 26.54 作者自己提示可能过拟合。接口改造与训练数据同时变，比较必须冻结输出解析、问题格式和评测人口；不将共享解码和演示用作文/点云任意迁移或控制依据。

### [Recursion of Thought v1](https://arxiv.org/html/2306.06891v1#S3)

New #370。§3/App.B 的递归标记由监督轨迹教出，运行器保留父上下文，子问题单开上下文，返回答案替掉触发标记；尾调用直接继承结果，不等无上限总工作。§4.3 的 GPT-3 使用 2048 上下文、每任务微调 10K 步、batch 256、每设置测 1K 随机题；48 位加减、16 位乘除的图中高分只属合成题，越过上下文处 CoT 不能跑，不称等预算败给 RoT。§4.4 536K/272K 的随机初始化模型每设置八次另测，非 GPT-3 对照；Limitations 明确 8 位乘法训练不外推 16 位。需另计全部叶子 token、调用栈/回写和监督制备，运行器也不是外部 oracle。

### [QAT Adaptive Coreset Selection v1](https://arxiv.org/html/2306.07215v1#S4)

New #515。§3–4 Alg.1 以量化预测对真实标签的距离和全精度 teacher 的分歧调权选样，每 R 轮对完整训练池重新前向及排序；训练 loss 另由蒸馏定义，不能把选样信号等同优化标签。§5 Table 2 ResNet-18 / ImageNet-1K / W4A4，10% 子集 ACS 68.39 vs 随机 64.15、全量 72.46 top-1；单设置一次、2×RTX3090，Table 3 同子集 R=5 12.7h/68.8、R=20 11.0h/67.58，速度和质量不共单调，且 R=10 不是所有点最佳。必须把双前向、排序及刷新计入训练成本，不从子集大小或旧分类工作点推生产 LLM 精度与速度。

### [Chain-of-Knowledge v1](https://arxiv.org/html/2306.06427v1#S3)

New #150。§3.3–3.4 将关系空间的知识库分数与 SimCSE 的三元组/解释一致性代理分开，低分注入候选知识再重答，设轮次上限；两个代理分数都不直接验答案真值或解释的因果作用。§4.1 Table 1 固定 text-davinci-002 主设置下，ARC-c CoK 71.1、加 F²-V 73.0；BoolQ 为 56.8 和 59.9。§4.3 Table 3 另用无关 GSM8K 演示，StrategyQA 66.6→61.4。算术 Table 2 没有外部 KB 验证/重答，不把收益归 F²-V；上下游还需计知识库构建、补证和重生成，不能把样本成功当外证充分。

### [IFactor v1](https://arxiv.org/html/2306.06561v1#S3)

New #218。§2/App.C 将一步动作直接性与未来累积回报相关性分开，不可一步控制的量仍可能影响奖励；§3 Thm.1/App.A.4 只保证在作者时滞图、平滑可逆联合观察映射及 Jacobian 支撑/秩条件下的块可辨识，块内可逆换坐标，并非单坐标或可从任意视频恢复。§4 Eqs.9–11 用神经互信息的近似与世界模型目标交替优化，估计器不验证假设；四块联合建模，policy 消费两个与回报相关的块。App.E 对比 Denoised MDP 的三块/不同依赖并明确 IFactor 不准同刻因果。§5.1/Fig.3 的双向核岭回归 R²>0.9 来自按条件合成的已知 latent；§5.2/Fig.5 在模拟 RoboDesk 的 policy 输入再训对照只看特定奖励任务，IFactor 总体与 Denoised MDP 可比，后者图上缺同口径误差条。改奖励、时间粒度或观测须重验；估计、重训、rollout 与独立行动验证都计费，不签实机、未见任务或因果识别保证。

[Ch25 Latent dynamics](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-dynamics)已在 RSSM 段后区分世界模型应维持的状态与策略为实现当前目标而实际读取的状态，保留动作直接性、回报因果路径、联合映射及块内等价的条件。[实际独立写后](../_sources/daily-20230614/NEXT_BATCH_REVIEW.md#ifactor-ch25-局部实际-post)通过，不影响 Ch26 的动作与真机执行分责。

### [RestGPT v1](https://arxiv.org/html/2306.06624v1#S3)

New #249。§3/Fig.2 分别消费接口目录、选定端点参数及响应 schema；任务层只消费本轮结果，不让目录描述直接批准动作。§4.3/Fig.4 的电影查询中，同以 text-davinci-003 做案例，静态计划把尚未知的实体 ID 当输入，交互版拿到查询结果后再作后续判断；是固定 API 案例而非成功率。§5 每轮至少四次模型交互，有限上下文只能塞有限端点，不能推广新的工具权能或恢复保证。本次只读普通查询/接口层，不采用外部状态变更示例作证据；独立验证、失败后保守退出和权限仍另验。

### [N-gram Approximation v1](https://arxiv.org/html/2306.06892v1#S3)

New #371。§3–4 对 124M GPT-2 做域内适配后采样约训练语料量的 100 倍，构造 Kneser–Ney 平滑三元 LM；限制采样词表和把生成三元模型同真实数据模型插值是两件事。§4.2/Table 3 特意将测试词表并入并令 OOV 为零，HUB4 的 GPT-2/采样近似/直接概率近似分别为 189.91/369.90/632.92 PPL，不能登录为无测试信息的部署比较。Table 2 普通混合词表下，纯受限采样的 HUB4 342.72 劣于原 KN3 275.19，而 KN3+随机采样为 207.16。收益绑定领域与词表，适配/采样全费，没测同口径 WER 或实际语音解码延迟。

### [Gradual Rank Increase v1](https://arxiv.org/html/2306.07042v1#S4)

New #439。§4.2 Thm.4.5/Ex.4.6 的一次至多新增一维属于对角权重、梯度流、小初始化极限及非退化/局部稳定/噪声鲁棒等假设，不是任意 SGD 的秩定理。§5 Fig.3–4 改初始化规模，在 CIFAR-10 的 Adam ViT 上追踪同一 head 的 attention 乘积相对初始化的差，再报不同层八个 head 的稳定秩，不是底模每个参数增量的 algebraic rank。作者 §6 明示非平滑激活和不收敛至有限参数时理论覆盖不足；谱、最终损失、资源与目标任务需分验，不能从图反推普遍 LoRA rank。

### [GLSCL v1](https://arxiv.org/pdf/2306.07096v1)

New #460。确版 §3/Eqs.5–9 分别给一模态遮挡、另一模态完整的两份视图；全局用恢复与停止梯度的完整同模态特征对比，局部监督目标也是特征而非还原像素/词 ID。§4.3 COCO/VG 小规模消融 Table 6，Flickr30K-ZS IR@1 全项 70.4、去 MGSC 67.0；去 VTM 的推理不作特征融合，不能作同口径对照。§4.2 Table 5 的图文预训练权重上，新增 MLTC 后 MSRVTT R@1 27.2→30.2，LSMDC R@10 39.4→39.2；§4.3.3 的 MLTC 消融分组使用更小 batch 和更多步，不能把 0.8 全局影像遮挡通用于局部目标。对齐、再排序、训练和跨域反退须分别验收，图示不认证可解释因果。

### [Multimodal C4 v1→v2](https://arxiv.org/html/2304.06939v2#S4)

Replace #879。[父版 §4/Table 3](https://arxiv.org/html/2304.06939v1#S4) 的 200 文档/799 图为 89.5% 主题相关、77.6% 句对齐；v2 的 200 文档/836 图为 87.7% 与 80.4%。这是不同抽样分母，不能签真实质量升降。v2 §4 Fig.5/App.C Tables 5–6 新增文档域与图像宿主分开统计，各自域频率前 10% 对应约 77% 文档、89% 图像，聚类合并了部分子域形式；不能把 6.0M/4.9M 域数当独立数据供给者或许可。v2 §5 Fig.6 原训练明确绑 preliminary v1 corpus，非 v2 文档抽查所用子样本的新训练对照。实际纳入数据需另保存下载快照、供应/删除和复验责任，不以来源频数签发许可或污染零风险。

### [Orthogonal Finetuning v1](https://arxiv.org/html/2306.07280v1#S3)

New #541，只采用普通生成适配的参数几何。§3.2–3.4 用共享正交变换保持同层列向量范数和两两夹角，分块/共享减少可训练自由度，但允许全秩变换，也不等低秩加性增量。保 Gram 不代表输出函数不变；COFT 的偏离尺度经 Cayley 参数近似约束，不把线性近似当精确空间半径。§5.1 Table 1 的同一提示集，OFT vs LoRA 的 DINO 为 0.632/0.613，而 CLIP-T 同为 0.237；COFT 的 CLIP-T 0.235，不能推所有指标更好。该表是生成代理分数，不是原任务独立留出回归；需算变换、训练与合并后回归，不以角度不变签通用语义保持。

### [FITCompress v1→v2](https://arxiv.org/html/2302.07612v2#S4)

Replace #829。[父版 §3–4](https://arxiv.org/html/2302.07612v1#S3) 已有在 Fisher 近似下搜索逐层混精与非结构剪枝的交替路径，以及 ResNet-18/单项 BERT 证据。v2 §4 扩到 ResNet-34/50、多项 BERT 与检测 PTQ/QAT；Table 3 的 BERT/SQuAD F1 相对 FP 为 +0.33，MNLI-m 则 −0.13（3 次、相对 BOPs 约 3.10%，嵌入/激活 8 bit、蒸馏恢复），不能把不同任务指标互换，也不称无训练。App.B 的 ImageNet/ResNet-18 两种顺序是指定 FIT/手设稀疏率的比较，不给全局最优。App.E 新 NeuPro-M 结果是卷积微测，随机布零的合成权重并非本方法输出的真实 mask；BOPs 比例、硬件实测和完整模型净时延不能串接。目标格式、真实 mask、恢复训练或质量失配时保成熟量化/剪枝分支，计全链费用。

## 5. 缺口与下一步

- 无剩余可执行的本窗工作。New/Cross/Replace 已按[主题停点](../_sources/daily-20230614/DISCOVERY.md#arxiv-实际停点)及[独立分层抽核](../_sources/daily-20230614/DAY_REVIEW.md#四类主题公告与排除)处理，不将 Cross 题录当主类公告，不把 1,022 条宽榜题录当候选。
- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言。** Anthropic Research、DeepMind/Google Publications、FAIR 缺同期具日刊表；Qwen、DeepSeek、Moonshot、Seed 等历史或回填盲区仅在取得具日目录或具名作者材料后重开。百度、MiniMax 月级记录须有具日官方发布或部署原件；I-JEPA 工件不受 FAIR 日刊表缺口影响。OpenAI 只在取得本窗发布或可用原件时重开。腾讯是授权保留，只在用户解除暂停后恢复，不使用 Catchup。[逐源重开位置](../_sources/daily-20230614/DAY_REVIEW.md#按来源核定的关闭与保留)。

## 6. 复核

复核者：Dalton（非作者）
结论：通过

[日级独立回执](../_sources/daily-20230614/DAY_REVIEW.md)已核 14 行来源、两份同期榜、主题停止点和外部保留，未留下可执行的窗内工作。[首批](../_sources/daily-20230614/FIRST_BATCH_REVIEW.md)与[后续实审](../_sources/daily-20230614/NEXT_BATCH_REVIEW.md)合计 22 个入选家族；[LongMem Ch22](../_sources/daily-20230614/FIRST_BATCH_REVIEW.md#longmem-review-notes-差额闭环)与[IFactor Ch25](../_sources/daily-20230614/NEXT_BATCH_REVIEW.md#ifactor-ch25-局部实际-post)实际写后均通过。V3 校验只检查结构与一致性，不代签语义或扩大实际覆盖。
