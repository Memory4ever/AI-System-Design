# Daily Research — 2025-04-15

**规范：** V3
**窗口：** 2025-04-14 ～ 2025-04-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:38:34+08:00

## 1. 结论

本窗 20 个材料家族均完成审阅并通过日级独立验收：16 项标准、4 项深入（含不重复评分的 Block Verification v3 重要修订）。百万 token 接口不等于多跳有效容量；模型可加载不保证 Q/K 归约轴和 NoPE 温度默认一致；接受更多草稿也不保证真实墙钟更短。

Books：4 项已有覆盖、14 项仅报告、2 项已实际整合并通过独立写后复核。来源核至 §2 所列范围，§5 的外部保留不作零命中或无遗漏依据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [04-18 Research Index 历史实页](https://web.archive.org/web/20250418230101id_/https://openai.com/research/index/)九张卡、[News RSS](https://openai.com/news/rss.xml) 1,434 条夹窗相核；仅 GPT-4.1 在窗。 | 已检查 | 限这两个发布切片。 |
| SRC-ANTHROPIC | Research 04-12/04-19 历史实页、News 04-20 与 Engineering 04-07/04-25 实页均已读；按各自 `publishedOn` 夹窗无当窗卡，见[原始停点](../_sources/daily-20250415/SOURCES.md#已取得的范围)。 | 已检查 | 限这三个目录切片，不外推其它渠道。 |
| SRC-GOOGLE-AI | DeepMind Blog p8/Publications p3、[Google Research Blog 月档](https://research.google/blog/2025/04/)实查；DolphinGemma 排除、Veo 2 转北京 04-16。Google Research Publications 04-02/04-20 回放各 15 卡，具名核较早正文。 | 受阻 | 两张首屏非逐日有序，缺该 Publications 当期可按日的列表。 |
| SRC-META-AI | [Newsroom 04 月目录](https://about.fb.com/news/?m=202504)两篇政策/公司新闻排除；[FAIR 日期卡 p9](https://ai.meta.com/global_search/?page=9) 12 篇，04-16/04-04 之间唯一 [ARD 04-14 原卡](https://ai.meta.com/research/publications/autoregressive-distillation-of-diffusion-transformers/)。 | 已检查 | 限实际 Newsroom 与 FAIR 日期目录，不外推其它发布渠道。 |
| SRC-QWEN | [官方 Blog 第 2 页](https://qwenlm.github.io/blog/page/2/)末 Qwen3 04-29 / [第 3 页](https://qwenlm.github.io/blog/page/3/)首 QVQ-Max 03-28，页间夹窗。 | 已检查 | 仅官方技术博客所载内容；不从 vLLM 已支持 Qwen3 倒推其发布。 |
| SRC-DEEPSEEK | [官网当窗历史实页](https://web.archive.org/web/20250414093219id_/https://www.deepseek.com/)仍指向 0324 V3 更新；[API Change Log](https://api-docs.deepseek.com/updates/) 03-24/05-28 相邻。 | 已检查 | 限官网实页与 API 日志，不外推独立仓库；vLLM 的 MLA 变更不是 DeepSeek 发布。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog) 26 张日期卡，04-07 价格和 05-06 长思考 API 相邻；官方 GitHub 组织列表请求返回限流。 | 受阻 | Blog 切片已核，缺项目发布历史，不作零命中判断。 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停混元研究页及同线入口，不访问。 | 受阻 | 用户暂停；不作零命中判断。 |
| SRC-ZAI | [官方项目记录](https://github.com/zai-org/GLM-4#project-updates)及固定模型卡支持 04-14；中文 Research 实页无日期列表，当期 CDX 空，当前 release notes 没夹到本窗。 | 受阻 | 仅确证 GLM-4-0414，缺当期带日期 Research 条目。 |
| SRC-BYTEDANCE-SEED | 官方论文 API type=1 token 40 得 19 条，技术 type=2 token 0 得 17 条；三条当窗卡、原件及 SWE-RL 版本史交叉，详[实际目录与去重](../_sources/daily-20250415/SOURCES.md#已取得的范围)。 | 已检查 | 仅论文、技术目录及当窗卡回指材料；Seaweed 从 arXiv 按同族处理。 |
| SRC-BAIDU-ERNIE | [中文博客](https://ernie.baidu.com/blog/zh/)最旧 2026-04-15，[中文 Research](https://ernie.baidu.com/zh/research/)最早 2025-06-30；当月旧路径 CDX 空，GitHub releases API 限流。 | 受阻 | 可见目录不覆盖本窗，缺旧博客/发布历史。 |
| SRC-XIAOMI-MIMO | 注册系列首代 MiMo 在窗口后；[小米首代说明与模型元数据](../_sources/daily-20250415/SOURCES.md#已取得的范围)。 | 不适用 | 模型档案创建时间不是实际发布日期。 |
| SRC-MINIMAX | [中文 News 两份原档与固定包](../_sources/daily-20250415/SOURCES.md#已取得的范围)恢复当窗 MCP 官发；0.0.8 已实现对应工具，非当日新技术。中文/英文技术现页及 Agent Tech Blog 当期 CDX 已核。 | 受阻 | 限 News 与具名包，缺当期中文技术和 Agent Tech Blog 历史。 |
| SRC-ARXIV | [04-14 CS 原榜](https://web.archive.org/web/20250414020300id_/https://arxiv.org/list/cs/new)，New 335 / Cross 51 / Replacement 261；[主题与具名停点](../_sources/daily-20250415/DISCOVERY.md#后批定点准入与排除)，定点核 ScreenSpot-Pro、Block Verification、MCP Audit、VAPO。 | 已检查 | 原榜、主题范围与具名停止点已独立回核；647 是榜量，不是逐项审阅数。 |
| SRC-VLLM | 当窗 [v0.8.4 release](https://github.com/vllm-project/vllm/releases/tag/v0.8.4)触发 Llama 4 注意力正确性；核两版 #16311/#16439、同 tag #16209/#16212/#16198 的后端边界和 PyPI 窗次。 | 已检查 | 只核具名注意力变更；早合入 PR 不另作当窗候选。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing GPT-4.1 in the API](https://openai.com/index/gpt-4-1/) | 2025-04-14 | 分开接口容量、单针检索、相似请求消歧和跨位置组合；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#生产评估不能只看最大长度)。 |
| [GLM-4-0414 Model Series](https://github.com/zai-org/GLM-4#project-updates) | 2025-04-14 | 同族分开普通对话、强化推理和搜索式沉思；2 + 2 + 2 = 6 | 标准完成 | 仅报告：真实发布分支，未公开足以归因的奖励/搜索消融。 |
| [vLLM v0.8.4](https://github.com/vllm-project/vllm/releases/tag/v0.8.4) | 2025-04-14 | Llama 4 按头 Q/K 归一化与 NoPE 温度 fallback 改变模型语义；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-VLLM` [Ch50 模型兼容性与配置回归](../../../../books/part-05-inference-system/50-vllm.md#L28)，独立写后通过。 |
| [Scaling Up On-Device LLMs via Active-Weight Swapping Between DRAM and Flash](https://arxiv.org/abs/2504.08378v1) | 2025-04-14 | 跨层活跃权重预测、DRAM 驻留、按需补读与稀疏蒸馏分责；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 组预取、按需补读与快层预算](../../../../books/part-05-inference-system/54-gpu-memory.md#L449)，独立写后通过。 |
| [MixDiT: Accelerating Image Diffusion Transformer Inference with Mixed-Precision MX Quantization](https://arxiv.org/abs/2504.08398v1) | 2025-04-14 | 小部分离群激活升 MX 精度，硬件同时支持混合 GEMM 和格式转换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ASIC 模拟和 RTX 3090 异构对照不改变通用 GPU 部署判断。 |
| [Genius: A Generalizable and Purely Unsupervised Self-Training Framework For Advanced Reasoning](https://arxiv.org/abs/2504.08672v1) | 2025-04-14 | 用未来续写估计步骤代理值，用优势校准负例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同采样损失差额，不把自评分当真实正确性。 |
| [GigaTok: Scaling Visual Tokenizers to 3 Billion Parameters for Autoregressive Image Generation](https://arxiv.org/abs/2504.08736v1) | 2025-04-14 | 预训练语义约束 tokenizer 中间层，独立量重建、AR 生成与表征；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量)。 |
| [SEAL v1](https://arxiv.org/html/2504.07986v1) | 2025-04-14 | 在生成轨迹边界施加隐藏方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限方向、层和生成条件。 |
| [CDM-QTA v1](https://arxiv.org/html/2504.07998v1) | 2025-04-14 | LoRA 低位前反向与异形 GEMM 映射；2 + 2 + 2 = 6 | 标准完成 | 仅报告：域内综合/模拟，非端侧实硅。 |
| [Reasoning LLMs as MT and Summarization Evaluators v1](https://arxiv.org/html/2504.08120v1) | 2025-04-14 | 推理等级、评价任务和粒度可反向；1 + 2 + 2 = 5 | 标准完成 | 仅报告：固定评审任务的人工评价对照。 |
| [Harnessing the Unseen v1](https://arxiv.org/html/2504.08202v1) | 2025-04-14 | 内部知识代理与外部检索的干扰及组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成任务不证知识溯源。 |
| [Jupiter v1](https://arxiv.org/html/2504.08242v1) | 2025-04-14 | Prefill 因果流水，decode 分段估计收益和质量；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 成本分账](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本)，提纲另受现有 Ch76 分段约束。 |
| [Seaweed-7B v1](https://arxiv.org/html/2504.08685v1) | 2025-04-14 | 图/视频混训画像与首帧偏好边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：整套配方未隔离独立因果。 |
| [SWE-PolyBench v1](https://arxiv.org/html/2504.08703v1) | 2025-04-14 | 执行通过与 patch 触及文件/CST 节点分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：参考补丁切片为诊断，非普适正确性门。 |
| [ModernBERT vs DeBERTaV3 v1](https://arxiv.org/html/2504.08716v1) | 2025-04-14 | 共享语料仍见样本效率与运行费分离；1 + 2 + 2 = 5 | 标准完成 | 仅报告：目标和实现变量未完全配平。 |
| [SWAN-GPT v1](https://arxiv.org/html/2504.08719v1) | 2025-04-14 | 局部 RoPE/全局 NoPE 布置和推理缩放分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有效容量、配方与单针消融不互代。 |
| [DocAgent v1](https://arxiv.org/html/2504.08725v1) | 2025-04-14 | 按依赖产注释入下游，并有乱序对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文档顺序与有限代理评分。 |
| [Steering CLIP with SAEs v1](https://arxiv.org/html/2504.08729v1) | 2025-04-14 | 字典的层级、位置与干预可控性分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限具名字典、概念和任务。 |
| [ARD 官方技术公开](https://ai.meta.com/research/publications/autoregressive-distillation-of-diffusion-transformers/) | 2025-04-14 | 同图轨迹历史进入早层并独立计费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限反事实，不改跨帧历史 owner。 |
| [Block Verification v3](https://arxiv.org/html/2403.10444v3) | 2025-04-14 | 重要修订（原榜 Replacement）：新增 Vicuna 和 batch 8 多草稿对照，逐轮 greedy 反侧沿用 v2；不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 已分块推进与验证费用、条件最优与完整执行。 |

## 4. 证据与知识整合

首批实读细节、对照边界见[正式证据](../_sources/daily-20250415/EVIDENCE.md)；两处整合见 [Ch50/Ch54 独立写后回执](../_sources/daily-20250415/INDEPENDENT.md#ch50-vllm-与-ch54-activeflow-实际写后)。核窗与代表排除见[发现记录](../_sources/daily-20250415/DISCOVERY.md#首批独立校准)。

### [Introducing GPT-4.1 in the API](https://openai.com/index/gpt-4-1/)

官方 RSS 10:00Z，北京 18:00。Appendix 同一两针 MRCR 行，4.1 从 128K 的 57.2% 到 1M 的 46.3%；Graphwalks BFS 是低于 128K 61.7% 与高于 128K 19.0% 的分桶，不是正好在 1M 测的同一对照。内部单针可取到 1M 不替代上述两项；TTFT 或 Vision 也不与之混用。Ch22 已要求测位置、任务和资源曲线，本次只留发布实证。

### [GLM-4-0414 Model Series](https://github.com/zai-org/GLM-4#project-updates)

官方 Project Updates 写 04-14；据发布与固定沉思卡区分了 Base、对话、Z1 与搜索沉思。卡给出搜索/查看/结束收集接口，但示例的观察由 mock 返回；同族评测没有等训练预算、规则奖励或实际工具协议的单变量对照。仅报告公开的分支，不从结果倒推训练细节。

### [vLLM v0.8.4](https://github.com/vllm-project/vllm/releases/tag/v0.8.4)

GitHub 正式发布 06:14:20Z，北京 14:14:20；PyPI 首上传在北京 04-15。tag diff 中 [#16311](https://github.com/vllm-project/vllm/pull/16311)改归约到各 head 内、未增权重；[#16439](https://github.com/vllm-project/vllm/pull/16439)在缺省配置时用引擎 `max_model_len > 32768` 选 NoPE 层既有温度分支，不按单请求长度切换，显式配置优先。另核 RoPE 侧局部注意力：V1 FlashAttention 修的是局部页表索引；该 tag 的 V0 FlashInfer 与 V0 ROCm FlashAttention 对 iRoPE 告警并使用全局注意力。二者不是 NoPE 温度调整，不承诺后端等价。[Ch50 实稿](../../../../books/part-05-inference-system/50-vllm.md#L28)把归约轴、显式配置与短长输入回归放进同一个兼容性判断，保留参考后端回退，已通过独立 POST。

### [Scaling Up On-Device LLMs via Active-Weight Swapping Between DRAM and Flash](https://arxiv.org/abs/2504.08378v1)

原榜 New #177，v1 §§3–7：用较大读预取未来多层，再以真正 Top-K 的 miss 按需补读；只有预取能与计算重叠，蒸馏对冲的是稀疏近似，不是 I/O miss。Fig.14 的 60% 是相对全量驻留内存，不是 Fig.15 的稀疏率；作者 Q4_0 Llama-2-7B 在该内存工作点，Pixel 6/Infinix 解码与全权重驻留近似，OnePlus 12 反而慢 54%，不能推广到完整请求。[Ch54 实稿](../../../../books/part-05-inference-system/54-gpu-memory.md#L449)将真实补读留在暴露时延，并把组深与同一快层容量预算绑定，保留按需读或增驻留的回退，已通过独立 POST。

### [MixDiT: Accelerating Image Diffusion Transformer Inference with Mixed-Precision MX Quantization](https://arxiv.org/abs/2504.08398v1)

原榜 New #186，v1 §§III–V。线性层按 channel、attention 点积按 head 给离群激活 MX9，其余用 MX6；混合乘加和重排转换由定制流水支持。Table III 的 SD3-1024 FID 改善而 CLIP 略退；Fig.11 的 2.10–5.32× 是 batch 1/25 steps 下的 ASIC 模拟对 RTX 3090，非同 GPU 实测。仅报告。

### [Genius: A Generalizable and Purely Unsupervised Self-Training Framework For Advanced Reasoning](https://arxiv.org/abs/2504.08672v1)

原榜 New #306，v1 §§2–4。未来续写 log-prob 是代理，采样和 ACO 的影响分别由 Table 3/4 约束：Magpie 25K 上七任务均分 57.08，去 foresight 53.91；同 foresight 换 DPO 55.51。多轮生成/重采样付费，客观 MMLU-Pro 并非全涨。只报告这组比较，不把自学习代理当真值。

### [GigaTok: Scaling Visual Tokenizers to 3 Billion Parameters for Autoregressive Image Generation](https://arxiv.org/abs/2504.08736v1)

原榜 New #335，并有[作者项目 04-14 发布记录](https://github.com/silentview/gigatok)。v1 Table 3 同 256 tokens、111M AR 的 S-S→XL-XXL 行，rFID/gFID 1.01/4.05→0.79/3.15；Table 2 换 decoder 优先分配虽改善生成，线性探针却退。训练 teacher 和生成阶段不能省算。Ch23 已要求按重建、生成和理解的消费者分头验收，不另写。

### [SEAL v1](https://arxiv.org/html/2504.07986v1)

§§2–5 在段边界 hidden 施加方向。§4.1 报默认从 MATH 训练集抽 1,000 例提取方向，MATH-500 是同域测试；Table 1 表注未澄清样本关系，不断言测试子集参与或两者无重合。该表的 1.5B 对照为 67.0%/4,526 tokens 到 78.0%/3,154；墙钟另见 Table 3，不由 token 数换算，也不把线性可分当根因。

### [CDM-QTA v1](https://arxiv.org/html/2504.07998v1)

§§II–IV 冻结块仍参与反传；低比特梯度与短文本/长图块/窄 LoRA 的 dataflow 联合设计。45 nm RTL 综合、估算和周期模拟不同于端侧物理测量。

### [Reasoning LLMs as MT and Summarization Evaluators v1](https://arxiv.org/html/2504.08120v1)

Tables 1–2 中 R1 的 SummEval 一致性提高、平均 τ 反退，MT 段级与系统排名也不同；o3-mini 同族 effort 才是另一组对照。不把模型改变与增加推理 token 混作单因素。

### [Harnessing the Unseen v1](https://arxiv.org/html/2504.08202v1)

§§4–5 先拆证据支持/相似但不支持，再以 Hybrid NIAH 同时要求调用内部知识代理与上下文事实，保输出上限影响。单针高分并不代表组合或溯源能力。

### [Jupiter v1](https://arxiv.org/html/2504.08242v1)

§§IV–VI prefill 做同序列因果分块，decode 另生成提纲、拆请求并用 Medusa。3.9× 为受测同质边缘环境的 Llama2-13B 解码消融，不拼端到端基线；提纲拼接不继承单分支验证，长逻辑依赖可回到顺序生成。

### [Seaweed-7B v1](https://arxiv.org/html/2504.08685v1)

[同日作者 PDF](https://web.archive.org/web/20250414030150id_/https://seaweed.video/seaweed.pdf)实取。§3.4 按实际时间画像配平图/视频形状；§3.3.2 给 I2V 共用首帧保 diffusion loss，把 DPO 留在后续 latent。Table 4 的单 H100 比较同时换模型和 NFE。

### [SWE-PolyBench v1](https://arxiv.org/html/2504.08703v1)

§5.2/T6 的文件和最深 CST 路径是最终改动对参考补丁的比较，不是导航日志、可维护性或功能证书；Java recall 与 precision 排名可相反，等价补丁可能低重合。

### [ModernBERT vs DeBERTaV3 v1](https://arxiv.org/html/2504.08716v1)

§§3–4 的同法语语料控制下，ModernBERT-CV2 QA F1 81.34，CamemBERTaV2 83.04；样本与 GPU 小时各计，MLM/RTD、训练量和实现组合未配平。

### [SWAN-GPT v1](https://arxiv.org/html/2504.08719v1)

§2/T2 把局部 SWA-RoPE、全局 NoPE 与后者的 logits scale 分成条件。RULER 256K 的 14.9 不是单针 0.702 的实验，RoPE 对照的超窗单元为 NA，不补零。

### [DocAgent v1](https://arxiv.org/html/2504.08725v1)

§2.1/§4.4 对照依赖顺序与随机顺序。按 Table 4 的 Overall，GPT helpfulness 为 3.88/3.44、CodeLlama 为 2.35/2.18；§4.4.1 的有序组正文值与表不一致，只保方向一致的有限 helpfulness 对照。Table 5 的展示计数无法复得表列比例，GPT 相除甚至反向，故不采纳存在率提升方向，也不以自行还原的分母替代原定义。实体可找到不等描述真实。

### [Steering CLIP with SAEs v1](https://arxiv.org/html/2504.08729v1)

§§4–7 按层/token 与字典训练人口核定向作用，不以特征稀疏、少量任务可操纵或有限防守结果认证一般概念归因。

### [ARD 官方技术公开](https://ai.meta.com/research/publications/autoregressive-distillation-of-diffusion-transformers/)

以官方 04-14 日期计，不以次窗的 arXiv v1 提交计日。[固定论文](https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Autoregressive_Distillation_of_Diffusion_Transformers_CVPR_2025_paper.pdf) §§3–4/T1 偏向让早层读取同图的历史噪声状态；同 4 步回归损失 FID 10.25→4.32，1.84 另有判别器训练，历史驻留和轨迹制备仍收费。

### [Block Verification v3](https://arxiv.org/html/2403.10444v3)

新增实证为 §6.2 单 H100/batch 1 的 Vicuna-7B/68M，以及 App. D.1 Table 5 的 PALM-2/batch 8 多草稿对照：GPT Prompt 上 SpecTr 每块推进 3.898 大于 BlockV 3.715，墙钟倍率却 1.290 小于 1.381。LM1B 的逐轮 greedy 反侧从 v2 App. C.1 Table 3 沿用至 v3 Table 4，不是本次新增；单轮最贪心不能承诺多轮更优。旧机制和归属不变，Ch48 已分进度和实付成本。

详见[后批正式证据与 Books 比较](../_sources/daily-20250415/EVIDENCE_2.md)；ScreenSpot-Pro、VAPO、MCP Audit 的版本排除见[具名发现记录](../_sources/daily-20250415/DISCOVERY.md#后续具名入口)。

## 5. 缺口与下一步

- **本窗终态保留项：** [Google Research Publications、Z.ai Research、MiniMax](../_sources/daily-20250415/SOURCES.md#尚未关闭)分别缺当窗可定日的出版目录、Research 日级目录、中文技术博客及 Agent Tech Blog 列表。只在取得各机构带日期的当期列表、归档或可定日技术原件后重开 §2 对应切片；不由该缺口否定已核的 ARD、GLM 或 MiniMax MCP 原件。
- **本窗终态保留项：** Moonshot 官方 GitHub 组织列表、ERNIE releases API 限流且未换路重试，ERNIE 旧博客当期 CDX 空；取得可核的项目发布史、旧博客档或同族固定公告才定点重开。混元维持用户暂停，仅获用户授权才重开。以上保留均不用于正面证据或 Books，也不支持零命中或无遗漏断言。

## 6. 复核

复核者：主会话（非本日报或书稿作者），合并 Harvey 的[后批独立复核](../_sources/daily-20250415/INDEPENDENT_BATCH2.md)。

结论：通过

[日级独立验收](../_sources/daily-20250415/INDEPENDENT.md#日级独立验收)核定 20 项候选证据、五处修正实稿、两处 Books 实际 POST、每日与实际触发来源的停止范围，以及具名修订和分层代表排除。外部保留按 §5 隔离，不扩大为全源无遗漏。

机器校验：V3 和限定路径的 `git diff --check` 通过；只核格式及可判定的一致性，语义结论以上述独立回执为准。
