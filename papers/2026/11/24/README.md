# Daily Research — 2026-11-24

**规范：** V3
**窗口：** 2026-11-23 ～ 2026-11-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-24T09:03:34+08:00

## 1. 结论

本窗保留 35 个材料家族：13 项标准审阅，22 项因评分、已证实的知识差额、发布/正确性变化或重要修订做定点深入。10 项已写入 9 个现有章节，3 项已有覆盖，22 项仅报告。三个共同的设计判断：工具语义上可裁的历史未必值得立即裁掉；原始 KV 前缀命中不等于派生稀疏索引已经可用；目标验证公式不变也不能代替实际路径的数值回放。两项论文日期/实质修订分歧及部分机构目录缺口已隔离，不以它们支撑这些判断。

## 2. 来源覆盖

按前一北京时间自然日筛选，无 Weekly 到期。本日 arXiv 批次、主题覆盖和近窗分歧见[发现记录](../_sources/daily-20261124/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)前沿 11-20，[新闻](https://openai.com/news/?display=list)11-23 Shirudo 后接 11-22 Perplexity；再核[ChatGPT 发布日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)与 11-23 chat 系统卡。 | 已检查 | Shirudo 合作公告不作为 AI 系统证据；系统卡是单独部署更新，不重计 11-17 的 Work/Codex 版本。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)降序查 11-23「Working with AI」至 11-17；[Engineering](https://www.anthropic.com/engineering)上沿 11-13，[新闻索引](https://www.anthropic.com/news)全列表上沿 11-20。 | 已检查 | 当日 58 家公司访谈研究岗位设计，不是新的系统机制或对照。 |
| SRC-GOOGLE-AI | [Google Research Blog](https://research.google/blog/)首项 11-23 DCA、下项 11-20；[DeepMind News](https://deepmind.google/blog/)首项 11-23 后到 11-18，[Publications](https://deepmind.google/research/publications/)查至可见 10-27；[Google Publications](https://research.google/pubs/)补主题与日期定点。 | 受阻 | 两个新闻榜已检查；Google 年度论文卡不提供日批次。DCA 是 ICML 2025 回顾，量子代理是已披露领域研究；停止的特定原件未访问。 |
| SRC-META-AI | [Research](https://research.meta.ai/)Muse 头条至 11-09，[论文索引](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=1)前两页各 24 项，目视上沿 11-12/10-14；再按官方域、日期和模型/训练主题定点。 | 受阻 | 目录混排旧年份且无按日边界；Meta 作者的 DepThink 按同一 arXiv 家族计一次，不用来证明机构全覆盖。 |
| SRC-QWEN | [Legacy Blog](https://qwenlm.github.io/)转新 Research；[模型发布](https://docs.qwencloud.com/changelog/models)核 11-23 到 11-20；[组织](https://github.com/QwenLM)定位当日活跃的 Qwen Code、FlashQLA 和 Live 插件，下一批越过窗口。 | 受阻 | 新 Research 首屏仅动态壳；Qwen Cloud、正式 PR/merge 与作者模型索引均已查，Research 日期切片仍不可证。 |
| SRC-DEEPSEEK | [研究与动态](https://www.deepseek.com/news/)可见论文上沿 06-24，[API 更新](https://api-docs.deepseek.com/zh-cn/updates/)上沿 11-13；[组织](https://github.com/deepseek-ai)本窗两仓后到 11-22。 | 已检查 | DeepJIT 当日提交是可选类型描述生成，未变 JIT 执行；chat-demo 最新 release 11-20。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)上沿 2025-11-07，[Kimi 研究](https://www.kimi.com/blog/)到 10-24，[组织](https://github.com/MoonshotAI)三仓本窗后到 11-18；[Kimi Code 发布](https://github.com/MoonshotAI/kimi-code/releases)核具名 canary、同提交桌面工件及相邻 stable。 | 已检查 | 同提交不重复；两个稳定版落北京时间 11-24，既有 verifier 的标签或分数更新无新协议。 |
| SRC-TENCENT-HUNYUAN | 遵守用户既有停查要求，不访问官网或替代渠道。 | 受阻 | 仅明确解除后重开；不得当作零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首项 GLM-5.4 后回到 08-26；[正式文档更新](https://docs.z.ai/release-notes/new-released)首项 08-26。中英文说明与 Coding Plan 同家族；ZCode 安装器 release 不证明模型工件发布。 | 已检查 | API 和模型权重未随公告公开，不能提供实现级验收。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)第 1 页 1–20/279，上沿 11-12；[Research](https://seed.bytedance.com/en/research)主题目录上沿不晚于 11-09；[组织](https://github.com/ByteDance-Seed)定点看 VeOmni 与 Triton-distributed 的相关公开活动。 | 已检查 | VeOmni #1472 的 registry 在前一日报覆盖的分支提交与主支合并逐字相同；#1418 正式合并但 CE 路径更早已公开，局部微基准未补框架级证据。Triton-distributed #221 是说明文档。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和 [Research](https://ernie.baidu.com/research/)前排日期 11-11、11-09、11-05；[ERNIE release](https://github.com/PaddlePaddle/ERNIE/releases)最新正式项为 2025-06-30，主分支日期查询本窗无条目。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [Research/Blog](https://mimo.xiaomi.com/)论文最新 06-29，博客首项回原文为 09-27；[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)查至 11-13，本窗主分支日期查询无条目。 | 已检查 | 首页博客卡片并非日期索引。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)日期上沿 11-20、中文站首屏可见日期至 11-10，[Agent Tech Blog](https://code.minimax.io/docs/techblog)上沿 11-05；定点核实组织新近工件。 | 已检查 | Provider Verifier 新记录是既有流程的新变体结果，未披露新协议或可比因果证据。 |
| SRC-ARXIV | 12 个约定分类的 [11-23 官方 catchup](https://arxiv.org/catchup/cs.CL/2026-11-23?abs=True)，均取 New、Cross、Replacement 单页并跨类去重；主题与定点修订见发现记录。 | 已检查 | 原始 896 个跨类 ID 不是候选。Multi-Client VLA 和 Model Carving 的跨平台归属/修订范围未能闭合，按 §5 隔离。 |
| SRC-LLAMA-CPP | 按具名端侧推理实现线索检查 [官方发布 API](https://api.github.com/repos/ggml-org/llama.cpp/releases?per_page=30)；本窗与上下沿可区分，回具名 PR 和 merge。 | 已检查 | 自动打包不等于所有 PR 获得同日首次公开，也不据此扩展至普通修复。 |
| 表外：[Sarvam AI](https://www.sarvam.ai/blogs/sarvam-105b-1711) | 公告日期 11-22；只核实际在窗口内的作者评估配置变更，从 11-21 `50d799f` 对到 11-23 `e8a53d1`。 | 已检查 | 不把原训练/服务报告移入本窗；配置文件不证明榜单重跑。 |
| 表外：[LlamaIndex](https://www.llamaindex.ai/blog/introducing-ocria-nano-1) | 只查 OCRia-nano-1 正式宣布和作者技术报告。 | 已检查 | 离线解析不是 RAG 最终事实正确性。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-6.2 ChatGPT 系统卡](https://deploymentsafety.openai.com/gpt-6-2-chatgpt) | 2026-11-23 | 对 chat 版分开评估裸模型行为和部署防护；测试信号不一致时仍可保守设置发布控制；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限制在当版产品和厂商评估，未改变通用发布或安全结论。 |
| [FlashQLA SM120 barrier 纠错](https://github.com/QwenLM/FlashQLA/pull/55) | 2026-11-23 | 首公开 PR 在前日；本窗主支接受关于编译器提升 shared load 的重要修订，不重复评分。 | 深入完成 | 仅报告：约束绑定所测 TileLang/CUDA 版本与 kernel；不把修补手段规定为通用实现。 |
| [Qwen Code：wake turn 崩溃恢复](https://github.com/QwenLM/qwen-code/pull/18172) | 2026-11-23 | 失败的 turn 已结算仍不能保证后续 wake 可推进；必须处理等待中的持久 Action 与 checkpoint；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限恢复分支和作者测试，未证明所有故障的工作流正确性。 |
| [Qwen Audio Live](https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live) | 2026-11-23 | 长处理请求不占语音回合，分别关联委派和应用工具结果；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) 的前台、后台与事件身份分工。 |
| [Kimi Code 当日 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.8.0-canary.20261123144244-c0e9faf) | 2026-11-23 | journal 分开原始工具参数与执行对象；MCP 子进程随实际使用权而不是元数据访问生存；2 + 2 + 2 = 6 | 深入完成 | 仅报告：公开 canary 的实现修订，不证明缓存收益或生产安全。 |
| [GLM-5.4](https://www.zhipuai.cn/zh/research/164) | 2026-11-23 | 以两次共享层前向换计算深度，按轮分摊全局索引/KV 与局部状态，而非直接加倍持久缓存；2 + 3 + 2 = 7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 固定上下文与逐轮状态分责](../../../../books/part-02-model/17-transformer-layer.md#固定上下文与逐轮状态分责)。 |
| [Contexture](https://arxiv.org/html/2611.26980v1) | 2026-11-23 | 工具覆盖关系决定可删资格，在线 KV 驻留决定什么时候向模型提交裁剪；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75 Context Identity 与 Cache](../../../../books/part-07-agent/75-context.md#context-identity-与-cache)。 |
| [LongCat Recall Sparse Attention](https://arxiv.org/html/2611.27233v1) | 2026-11-23 | 在 token Top-K 之前也限制搜索成本；让原始 KV、已发布桶索引、共享成员页有不同驻留身份；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Structured knowledge 与物理读取计划](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#structured-knowledge-只有进入-physical-access-plan-才改变-kv-成本)。 |
| [Vega-Fafnir](https://arxiv.org/pdf/2611.27554v1) | 2026-11-23 | 从单步 logit 近似推进到验证宽度和 KV 写入路径共同决定回放身份；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 数值回放](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约)。 |
| [Weave](https://arxiv.org/html/2611.27765v1) | 2026-11-23 | MoE 路由结果既决定每卡通信/计算比，也改变常驻 CTA 内不同时点的 warp 角色；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 常驻执行器](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从逐-kernel-launch-到-persistent-executor)。 |
| [Reinforcement Learning Unlearns Corrupted SFT Reasoning](https://arxiv.org/html/2611.26756v1) | 2026-11-23 | 单模型固定 clean GRPO 对照将坏 SFT 的性能损失与后续可恢复性分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型/合成扰动/单数学任务不支持普遍推理解释。 |
| [SkillPrivus](https://arxiv.org/html/2611.26747v1) | 2026-11-23 | 安装前把技能的声明用途和源材料可见的个人数据行为分开评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：审计输出是候选隐私风险，不是已证的真实运行流向。 |
| [Categorical vs. Continuous World Models](https://arxiv.org/html/2611.27870v1) | 2026-11-23 | 在同环境任务分开输出形式、生成调度和多步有效性、分布校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模拟器与度量，不外推真实世界模型策略。 |
| [Cannot Wait to Verify](https://arxiv.org/html/2611.27477v1) | 2026-11-23 | 用已提交隐藏状态预做 draft 层更新，避免把全部依赖恢复留在验证后；2 + 2 + 2 = 6 | 标准完成 | 仅报告：替代 draft 执行顺序，没有服务尾延迟或高并发验证。 |
| [Isonomy](https://arxiv.org/html/2611.27596v1) | 2026-11-23 | 明确区分授权可见的共享与物理 KV 复用的防御性边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限作者受控隔离对照和部署假设，不主张绝对隐私。 |
| [CreditFilter](https://arxiv.org/html/2611.27227v1) | 2026-11-23 | 同奖励内用近似信号给 token 分配更新，并与按步及等 token 预算对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：估计器不具因果归因保证，单基座结果未能推广。 |
| [Round-Trip Check](https://arxiv.org/html/2611.27124v1) | 2026-11-23 | 将可识别动作聚合的往返一致性从训练代理上移到规划候选排序，并直接观测求解反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需要独立执行验证，在稳定场景未显示相同收益。 |
| [LoCo-WAM](https://arxiv.org/html/2611.26853v1) | 2026-11-23 | 用本 episode 的真实画面更新视频预测器，异步训练能否省决策时间取决于更新能否在动作中并行完成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟实验不足以支持实机安全或一般在线学习。 |
| [MemOnce](https://arxiv.org/html/2611.27973v1) | 2026-11-23 | 分开共享压缩层状态、检索和消费层的临时 KV 生成；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 刷新、复用与地址状态](../../../../books/part-02-model/22-long-context.md#选择器的成本如何摊薄刷新复用与地址状态)。 |
| [CTRL](https://arxiv.org/html/2611.27119v1) | 2026-11-23 | 同卡训练与 rollout 可通过分离物理驻留和权重发布来约束策略年龄；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 可恢复 Rollout](../../../../books/part-04-training-system/36-distributed-training.md#agentic-rl-的弹性单位是可恢复-rollout)。 |
| [IsoMoE](https://arxiv.org/html/2611.27604v1) | 2026-11-23 | 同一 expert 的位置改变不必允许算术改变，需对齐算子和权重表示；3 + 2 + 2 = 7 | 深入完成 | 仅报告：是已有放置/数值身份原则的有限执行栈实证，特殊复算、无损流量不是独立通用合同。 |
| [DICE](https://arxiv.org/html/2611.27891v1) | 2026-11-23 | 提前可知的目标采样随机量可指导草稿预算，权威验证仍提交由目标选择的 token；3 + 2 + 2 = 7 | 深入完成 | 仅报告：同一随机耦合之外只新增受限草稿预算分配，结论不替代现有 Ch48 的采样/实现边界。 |
| [CoPyro](https://arxiv.org/html/2611.27217v1) | 2026-11-23 | 把可验证历史里的 n-gram 复制当可修改的并行草稿输入，而非更换 target；2 + 2 + 2 = 6 | 标准完成 | 仅报告：收益集中在有重复片段的代码及受测模型，未形成一般 drafter 选择规则。 |
| [PRISM](https://arxiv.org/html/2611.27578v1) | 2026-11-23 | 当前 batch 的预条件梯度用截断正射线覆盖来挑代表，不是离线 coreset；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论目标和实际 LoRA 时间成本分开，不替代一般训练优化。 |
| [cmHC](https://arxiv.org/html/2611.27193v1) | 2026-11-23 | 双随机可行性之外，carry 收缩的强度与层数共同限制差异传递，太弱也可能不够交互；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 多流混合几何](../../../../books/part-02-model/17-transformer-layer.md#多流混合还要保留哪些几何约束)。 |
| [Skill-JEPA](https://arxiv.org/html/2611.26825v1) | 2026-11-23 | 约束 learned action latent 与 planner 初始候选的条件支持域，让初次评估更接近训练所见；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 imagined-state owner](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#搜索价值与策略必须共享同一个-imagined-state-owner)。 |
| [Search-Native Pretraining](https://arxiv.org/html/2611.26809v1) | 2026-11-23 | 在预训练序列中学习请求并用外部证据续写；与同配置后训练对照而不是推理时的额外提示；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 预训练上下文与参数写入](../../../../books/part-04-training-system/28-pretraining.md#更多-context-可能降低知识写入参数的压力)。 |
| [DepThink](https://arxiv.org/html/2611.26752v1) | 2026-11-23 | 同次 prefill 的多个连续表示可在输出端学有序残差关联，不必再跑主干；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限多模态线性头和模型对照，未证明新的普适表示接口。 |
| [STICA v4](https://arxiv.org/html/2511.14262v4) | 2026-11-23 | 原稿家族本窗修正 Table 1 均值和 Table 3 结构，更新示例图；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 原采用机制未使用纠正数字。 |
| [dKV Forcing v2](https://arxiv.org/html/2611.01648v2) | 2026-11-23 | 新增可跑短序列的修复后可变缓存对照，最强核验不再是「可变即 OOM」；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已限定跨 clip 可重放的缓存身份，不报无条件 OOM。 |
| [Sarvam-105B-1711 评估配置修订](https://huggingface.co/sarvamai/sarvam-105b-1711/commit/e8a53d10330aa07c4ac007a9c3cb21524f0639e2) | 2026-11-23 | 原模型报告 11-22；本窗修正模型集合、测试域、harness 与生成预算，旧榜单不能不带版本沿用；重要修订，不重复评分。 | 深入完成 | 仅报告：配置已公开，不证明每项榜单已按修订重跑。 |
| [OCRia-nano-1](https://www.llamaindex.ai/blog/introducing-ocria-nano-1) | 2026-11-23 | 对输入拆分采集和结构：按需补 OCR、再对混合文本位置共同恢复表/版面；同一解析管线消融能区别两类容量预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部解析实测不等于独立验证 RAG 下游事实与召回。 |
| [llama.cpp OpenCL 验证内核](https://github.com/ggml-org/llama.cpp/pull/32716) | 2026-11-23 | PR 更早公开，本窗是默认分支/打包工件开放按验证宽度选内核；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实现说明中宽验证要核单独的算子跨点；不采用单试性能数字。 |
| [llama.cpp 共享专家权重搬运](https://github.com/ggml-org/llama.cpp/pull/32807) | 2026-11-23 | 循环层共享物理副本但多次路由集合不同，只按一个 consumer 按需拷贝会漏数据；2 + 2 + 2 = 6 | 深入完成 | 仅报告：所核版本保守拷贝，未证明跨设备统一取并集实现或收益。 |
| [llama.cpp GDN 快照对照纠错](https://github.com/ggml-org/llama.cpp/pull/32820) | 2026-11-23 | 比较输出张量的完整形状会误验未承诺的中间快照；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只核算子公开条件和固定测试，并非证明所有生产 rollback 正确。 |

## 4. 证据与知识整合

### [GPT-6.2 ChatGPT 系统卡](https://deploymentsafety.openai.com/gpt-6-2-chatgpt)

系统卡自身注明 11-23，[产品日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)明确本批只改变聊天标签页，不改变 Work/Codex 所用模型。读系统卡 §§3–4 的发布判断与评价条件：模型级行为试验关闭额外运行时防护，部署才使用监控与控制；多个筛查信号并不一致，发布方保守采用更严格的内外部控制，而不是等待某个单项指标跨线。挑战样本是有意选择，不代表实际请求发生率；部分较早模型的对照工件也不一定等于其上线时版本。没有采用操作性测试内容，也不等同实际环境效力或安全认证。

### [FlashQLA SM120 barrier 纠错](https://github.com/QwenLM/FlashQLA/pull/55)

前日公开 PR 与本窗 [main merge](https://github.com/QwenLM/FlashQLA/commit/6660bfb8e76bd00e85892a493550472a644e5d92) 分记。作者在 CUDA 12.8、TileLang 0.1.12 的 SM120 路径上观察到无初始状态的 specialization 把 shared 读取提升到循环外；运行时的同步等待没有自动在编译器端建立足够的内存顺序。合入差分保留原缓冲初始化和 fragment clear，在必要读取点补 compiler-visible 屏障，作者核 PTX 与 RTX 5090 有限正确性/性能小测。这里不声称扩大了同步域、所有后端一致或能够普遍删去显式初始化。

### [Qwen Code：wake turn 崩溃恢复](https://github.com/QwenLM/qwen-code/pull/18172)

同日主支修复及 Linux 回归：旧 wake turn 失败时，持久化阶段仍为 `await_action` 会挡住人或调度器的下一次输入。新恢复分支重读真实 checkpoint，仅取消尚在等待的旧动作，推进到可启动模型的阶段，再结算旧 turn；读不了状态就不推断安全可续。作者试验验证一个等待写操作的 legacy checkpoint 不触发实际工具效应且后继 turn 能进展；正常可恢复动作另由相邻 PR 处理，不能推广为重试幂等或外部操作已撤销。

### [Qwen Audio Live](https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live)

[模型发布日录](https://docs.qwencloud.com/changelog/models)与作者 guide 的 client/Responses 模式区分互动语音端点、独立选择的 voice model、长时后端工作、`delegation_id`/事件及独立 `call_id` 的前端工具请求。音频会话在后台结果返回前仍可交互；没有时延评价、exactly-once、可恢复性或内核/训练披露。Ch84 已把前台语音终止、后台工作和实际副作用分别标识；该服务是对应接口的有限验证，不需改书。

### [Kimi Code 当日 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.8.0-canary.20261123144244-c0e9faf)

工件 `c0e9faf` 在北京时间 11-23；同提交的桌面构建不是另一个技术事件。[#5268](https://github.com/MoonshotAI/kimi-code/pull/5268) 将服务端给的可选序列化参数与 parsed 执行对象分开，journal 续跑优先保留前者，旧记录回退已持久化对象；重新 stringify 不保证等价前缀。[#5203](https://github.com/MoonshotAI/kimi-code/pull/5203) 早期 PR 当日合入，并进入 canary；MCP 首位实际使用者启动、最后一个释放后停止，轮换等待退出，元数据读取不提前开进程。仅作者回归，未证明 provider 命中收益、Windows/真实 SSH 覆盖或权限隔离。

### [GLM-5.4](https://www.zhipuai.cn/zh/research/164)

中文发布原件 HTML `dateTime=2026-11-22T16:00:00.000Z` 映射到北京时间 11-23，视为页面日期，不推断精确公开时刻；[英文公告](https://z.ai/blog/glm-5.4)和[生态方接入](https://autoclaw.z.ai/cn/blog/model/GLM-5.4/)同日。架构节和图介绍从已有基座继续训练、同一 28 层共享块执行两次，按 token 和轮次对每次共享块结束后的残差更新门控；第二轮复用第一轮的稀疏选址及 KV，并在同一个 softmax 读取该全局分支及自己的本地窗口，避免第二套全量持久 KV，但并未省掉二轮的 Attention 与 FFN。作者 30B 控制是同参数不等训练总算力，未隔离继续训练每项，也不能证明 750B 的单因素收益。API、权重均称后续提供，不据少量输出长度或产品口径外推吞吐。

### [Contexture](https://arxiv.org/html/2611.26980v1)

精确 v1 §5.2–5.6：保留 harness 的完整记录；tracker 用后继工具操作标注已被覆盖的片段、经宽限期取得裁剪资格。actuator 检查删点后的驻留前缀：冷裁剪不损失可复用后缀；有后缀命中时，通常在池有压力、重算费用相对节省合算才提交；超窗另有策略。保留原前缀，裁剪后缀重新 prefill，原缓存靠正常回收而不是同步释放。§6.1–6.4 的负载回放固定轨迹，行为回归另测，完整在线对照只覆盖一个模型、harness 与任务配对。错误覆盖、异步坐标漂移及混合模型回到更早的 recurrent checkpoint 都能提高实际费用；不能把执行视图裁剪视为原日志删除或等价生成。

### [LongCat Recall Sparse Attention](https://arxiv.org/html/2611.27233v1)

精确 v1 §3–5：对可见键按时间桶增量索引，桶内用限容量方向组打包整组页、按多个组中心筛页，选中成员与 sink、滑窗、可见但未完成索引的位置共同精排。异步索引只有发布后才可消费；原始 KV 前缀命中不等于桶索引 ready。完整桶复用可跳过构建；重建后经内容和位置映射比对共享成员页只能省重复驻留。§6 对 H20/SGLang 的有限模型与任务做同 Top-K 预算对照；近似召回与 task 质量不能互签，建索引、保留额外页和 rebuild 都入账。前缀保留派生索引会挤压原始池，不能以保存更多为普遍最优。

### [Vega-Fafnir](https://arxiv.org/pdf/2611.27554v1)

精确 v1 §3–7、表 2/4、固定宽度与变分布对照：单请求 width-1、DynamicCache 的 BF16 greedy 是选定参照，不是实数计算真值。对 Qwen3-0.6B，padding、batch 和多 token 验证都有可能翻转近并列 logits；将缓存生成与读端分开对照后，单步 fallback 继续消费宽块写入的 KV，不能恢复参照。实验中重建已生成前缀的 KV 改善匹配但需额外 forward；对齐执行宽度则匹配另一个固定宽度基线，不等价恢复原 width-1，也不是生产时延验证。校准阈值只在所测 GPU/模型/样本范围有证，不替任意精度、内核和部署保证。

### [Weave](https://arxiv.org/html/2611.27765v1)

精确 v1 §II–IV：同一目的卡多个 expert 可共用同一 token 的输入搬运，但各 expert 仍有各自 GEMM，不能用总接收 token 同时代理通信与计算。设备内在 routing 后按每卡状态选 SM 和 warp 配比；角色随初始拉取、主段计算/散射、最终归约切换，保留 tile 就绪与可见性依赖。SM103/SM90 与 CDNA3 的层级消融并不等于端到端收益，披露的端到端只测部分 SM90 设置；EPLB 可减少跨卡不平衡同时缩薄 expert token 批次，反增 padding 和加载，故不是叠加必然增益。

### [Reinforcement Learning Unlearns Corrupted SFT Reasoning](https://arxiv.org/html/2611.26756v1)

v1 §3.1、§§4–5：同 OLMo-2-1B，同 GSM8K 的 clean GRPO，改变先前 SFT 的示例、格式与人为推理扰动。固定测试 pass@2 时，SFT 在最强扰动下明显下降，继续 GRPO 多组接近 clean 对照，独立 GRPO-only 也不同于两段组合。这表明所测失能可恢复，不表明模型内部抹除错误表征，也不能推广到其他 reward、数据或任务。

### [SkillPrivus](https://arxiv.org/html/2611.26747v1)

v1 §3、§4、§8 和附录 H：安装前审视技能声明、来源中的可见数据处理描述及可审计证据，对风险做需人工核查的提示；作者从 726 项中筛去不涉及个人数据及材料不全的项目，纳入分析 563 项。人工对有限技能子集中的候选行为做盲标注，与自动结果存在分歧；绝不由静态出处证实实际数据流、违规率或已修复问题。所采是审核职责与证据边界，不依赖测试中的攻击步骤。

### [Categorical vs. Continuous World Models](https://arxiv.org/html/2611.27870v1)

v1 §§3–4、图 1/3/4/6、附录 A2：同任务交叉比较离散/连续输出和下一 token/迭代生成；头部和单项费用不同，不包括共同 encoder 的训练。2D Pac-Man 可用精确环境判多步轨迹是否合法，同时另测采样分布；更常给出合法单轨并不等于分布校准好。3D Maze 只用视觉/语义代理，且更多计算可缩小连续分支差异；不推出普遍范式优先级。

### [Cannot Wait to Verify](https://arxiv.org/html/2611.27477v1)

v1 §§4–5、表 1–2、附录 A.7–A.9：并行更新 draft 层时只使用最后已提交的 hidden，按相似度限制 look-ahead，目标验证完成后计入 draft/KV 追赶。作者在四张 RTX A6000、固定六草稿 token、两模型配对中对照；接受率略低的一组仍可降低端到端执行时间，而更激进的跳层让接受下降，局部 draft 更快却未必合算。不外推生产并发、输出质量合同或跨后端。

### [Isonomy](https://arxiv.org/html/2611.27596v1)

v1 §§2–4、§§7–8 与附录 S5：防御目标是不把实际用到的跨租户物理复用，当成请求者可见与授权的一部分。主要延迟隔离结论绑定所标共享组、可信控制面、受控负载可见性与 Llama-3.1-8B-Instruct/L40S；静态隔离和开放共享是不同对照。作者还发现所测内容相关 MoE 路径会破坏原简单假设，并补做有限防御和单节点 TP 对照；不证明任意内容、流水或跨节点拓扑，轻负载也有明显成本。这里不展开攻击过程，不把受控对照当一般安全或生产尾延迟保证。

### [CreditFilter](https://arxiv.org/html/2611.27227v1)

v1 §§3–5、表 1–3、附录 F.1：推导把 token 信用与奖励方差相关性分开，实际估计则用响应内 entropy 排序的代理；阻尼和回退会影响结果。Qwen3-8B/DAPO-17k 的同训练步益处花了额外训练 token；作者另给等 token 预算但单配置/有限重复，短最大输出条件还出现反退。只支持在相同预算下检查偏差和费用，不提供 token 因果信用或更高普遍效率保证。

### [Round-Trip Check](https://arxiv.org/html/2611.27124v1)

v1 §3 表 3、§4、§5 表 4–6：规划迭代即使曾找到可通过的动作，模型误差仍能使后续评分偏爱会失败的动作。把可识别的动作块聚合做往返校验、参与在线排序，再由 simulator 判真实任务成功；不是从两个 latent 唯一恢复所有动作。收益集中在基线不稳定的设置，稳定场景未显著改善；反向预测和规划搜索都计费，仍不是实机安全验证。

### [LoCo-WAM](https://arxiv.org/html/2611.26853v1)

v1 §§3.2–3.3、§4、表 1/5–7：用本 episode 获取的图像微调视频预测支路，适配在不同 episode 重置，不需要给观察补动作标签；动作改善主要经更合适的未来观测预测间接获得。在所测 RoboCasa/GR-1 等模拟组合里，较少历史可以匹配原模型的局部成功率；异步重叠能减少等待，但计算更多且更新必须赶在当前动作块结束前。没有实机、跨域或控制稳定性结果。

### [MemOnce](https://arxiv.org/html/2611.27973v1)

v1 §§3.1–3.3、§§4–5、附录 B/E：共享历史压缩存为较少的 hidden states；每个 query turn 取短窗口和相关长历史，再为各全 Attention 层投影自己的临时 KV。作者在百万 token 条件分别记活跃历史状态、卸载历史与生成费，活跃缓存不等于 GPU 总占用；索引和 bank 仍增长，32K 窗时 prefill 反退。该路径支付检索/搬运/逐层投影，没证明开放任务的完整事实召回或工具执行可靠性；Ch22 新段落把共享 bank 与全层不同的 KV producer 明确区分。

### [CTRL](https://arxiv.org/html/2611.27119v1)

v1 §§3.2–3.3、§4 表 3/5/6：同一组 GPU 上保 rollout 与 learner，后者可用 host 侧状态和有界 layer staging；不可变版本与租约保护旧快照。消费侧按最早实际 behavior 版本验年龄；发布侧是另一道门，先完成更新，等即将触限界的 cohort 后才发布。已生成 token/行为记录保留，未完请求用新版本重做 prefill，零容差须排空。作者同 learner 的 time-share 对照与不同执行栈的系统对照不混算；内存占用与短质量检查不能证明等质量收敛。Ch36 只吸收延后发布的依赖与费用，不把吞吐当通用训练结论。

### [IsoMoE](https://arxiv.org/html/2611.27604v1)

v1 §§III–IV、§VI 表 I 与图 6：改变 expert 的 CPU/GPU 放置时，准确路径要求匹配运算顺序与部分操作的实现语义；运送无损编码的 BF16 权重不是把权重重新量化。固定机器、软件及 batch 的对照中，作者同时检查 token、logit 或层输出而非只看最后答案。快速路径会变行为，准确路径增加专用算术和数据移动；所测效率联合了压缩、驻留和流水，不能单独归给某一项或认证跨机器和跨批次 exactness。

### [DICE](https://arxiv.org/html/2611.27891v1)

v1 §3–4、附录 B：树分支按绝对 output position 绑定 Gumbel 随机向量，draft 用它来分配候选；验证对同一 logical prefix 仍由 target 和同一随机量选 token，不在树中也提交它再停止，等价到所定义的同条件 logit 参照。异步预取分支则仍要求 proposal 独立地从原先 draft 分布抽样，不能用提高命中率替换采样条件。所测 H200 的采样有收益；没有由随机信号推断确定性解码的收益。小批与实际服务竞争另验；该概率结论也不消除验证宽度/写 KV 的浮点差别。

### [CoPyro](https://arxiv.org/html/2611.27217v1)

v1 §§4–5、表 1–7：只从 committed prefix 查历史，将匹配 token 的 embedding 和长度/位置线索填到 draft 的一部分 mask；其余位置仍由同一 draft 预测，验证后才更新索引，target 仍裁决。Qwen3-4B/8B BF16 同配方对照下平均端到端提升小且多在代码，部分数学设置反退；回读索引和组装都有成本。所测服务并发不提供泛任务、SLO 或跨算子 exactness。

### [PRISM](https://arxiv.org/html/2611.27578v1)

v1 §§4–6、表 1–2：用历史因子的二阶矩近似预条件度量，再在该度量下以样本激活/反向统计精确计算当前 batch 的 ghost Gram；用正射线的截断覆盖改变选样，再用权重合并被代表的梯度。近似保证只覆盖给定批的目标；收敛论证是受限预条件 SGD，不等实际 AdamW。所测 LoRA 相同步数下部分任务更好，但较 full batch 每步更慢，换格式有反退，逐样本 materialization 的节省也不是全训练速度。

### [cmHC](https://arxiv.org/html/2611.27193v1)

v1 §2.2、§3、§4、附录 D/E：给双随机乘法的一份均匀混合下限，同时收窄可达 mixer 集。仅在纯 carry、均值零差异下，逐层收缩系数乘积可界定差异；不能移给包括子层写回、训练梯度和 BF16 的整网。中等强度、局部层数比极端值得对照，浅层选择只是作者经验，若干对照有反退；大模型段非完整等预算训练。Ch17 保留可行性、表达力、混合和差异保留是不同指标。

### [Skill-JEPA](https://arxiv.org/html/2611.26825v1)

v1 §3、§4、附录 A/D/E：状态条件下用四步动作的编码变量训练预测器，初始化规划候选的 prior 要与训练编码分布相容，执行才经 decoder 回到动作。上界只比较给定状态和有界一步误差下的初选差异，不授予多步、后续 CEM 或实机保证。固定动作跨度和规划预算的仿真对照支持部分长目标，Reacher+CEM 存在反退；样本数量相同不等实际时间。Ch25 将其与已有「预测器读解码后动作、只在噪声上搜索」明确区分。[早期 README](https://raw.githubusercontent.com/tcouso/Skill-JEPA/5e9a4504a0f5f3f02e01174fa47c41ea7d5ee021/README.md) 已带方法和部分结果，早期提交字段不能独自证明当时公开；本条以本窗官方论文公告及完整的理论、对照证据为公开事件，不主张整个家族全球首发。

### [Search-Native Pretraining](https://arxiv.org/html/2611.26809v1)

v1 §§3–6、附录 A.2–A.4：请求和原始原文受预测监督，搜索响应是条件而非 target；训练造料时可用后文筛选证据，但生成请求只见左文。以同尺寸控制和双方相同 SFT 核问答/grounding，不把不同尺寸硬写等 FLOPs；评测给启动标记，闭卷与部分 retrieval 配置还有反退。作者权重卡早期提交已留方法，尚无正式完整结果；这里采用本窗精确论文的配对实验，不把权重与整个家族都日期挪来。Ch28 只纳入请求/证据/正文三者的监督分工和边界。

### [DepThink](https://arxiv.org/html/2611.26752v1)

v1 §3.2、§4、§5、附录 E.3：在同一次 causal prefill 追加若干 learned registers，线性递推把上一个输出与当前表示合成；不重复执行 backbone，文本 decoder 仍自回归。作者在该 Qwen3-VL 家族报告若干任务收益，但不是所有 retrieval 切片都超过 loop；严格一步 InfoNCE 下降限所设步长与梯度条件，不能推广到生成或收敛。增加 registers 也占 token、KV 与执行预算；GPU 评估步时间不等在线 decode 或 SLO。

### [STICA v4](https://arxiv.org/html/2511.14262v4)

作者公开的 v4 替换事件，必要对照为表 1、表 3 与图 7。表 1 的八项未变，纠正其 raw 平均；归一均值和排名未变。表 3 改正关系预测器的配置，更新的图仍是示例，不是行为安全验证。Ch25 保留对象化 slots、动态预测和决策的角色区分，不依赖被改的平均或隐藏层大小。

### [dKV Forcing v2](https://arxiv.org/html/2611.01648v2)

从现有 v1 的拟采用结论出发，定点核 v2 表 3 与附录表 8 的可变写缓存对照。修复 replay/write 的同短序列能跑，但在作者四张 H100、BF16 的生成器更新测法中，比默认一次写入页更费时间和峰值显存。更长片段仍有 OOM，包括部分默认路径；多阶段质量对照也未给一般生产结论。Ch24 维护的是 forward/replay 需要一致的历史身份，未声称任何可变实现必然 OOM，不改原证据等级。

### [Sarvam-105B-1711 评估配置修订](https://huggingface.co/sarvamai/sarvam-105b-1711/commit/e8a53d10330aa07c4ac007a9c3cb21524f0639e2)

作者[原公告](https://www.sarvam.ai/blogs/sarvam-105b-1711)的 `time` 与 `datePublished` 均是 11-22，不移入本日报。对比精确 HF 文件变更：加入 Qwen3.8-27B、退出旧 API 对照；银行任务单列为 tau3 fixture，tau2 只留 airline/retail/telecom；GDPval-S 的 harness 由 `nemo-gym` 改为 `cowork`，BFCL 增加每步输出限制。这些不是等价重排，应用旧评分必须保留原始 evaluator/harness 和任务集合；源只证明配置发布，不证明报告的所有数字已重跑或可跨设置直接比较。不会把已有 Ch66 的评价版本原则改成厂商推荐流程。

### [OCRia-nano-1](https://www.llamaindex.ai/blog/introducing-ocria-nano-1)

按作者 11-23 公告和[技术报告](https://www.llamaindex.ai/ocria/ocria-nano-1-report.pdf) §2、§4.3–4.4 核实：先取 native text 和几何，缺失或乱码才 OCR；混合页保护已有文本，合并后让 LayoutNet 预测行列/单元格、块和类别。教师产生的结构在训练中要再与实际 text unit 对齐。ParseBench-2 的作者消融表明所测 CPU 管线中结构模型贡献明显，换更大 OCR 不是同等增益；没有可靠外推到图表、手写或回读后的回答真实性。未引用没有共同设备、页分布和并发约束的提速宣传。

### [llama.cpp OpenCL 验证内核](https://github.com/ggml-org/llama.cpp/pull/32716)

本窗主支工件 `44d5087` 与 [b12648 release](https://github.com/ggml-org/llama.cpp/releases/tag/b12648) 区分更早公开 PR。新增 cooperative K 的 Q4_K/Q8_1 路径默认处理 5–8 个验证 token，部分 Adreno 型号下限为 2，仍有形状、布局和实际开关检查；它修改的是后端 GEMM 发派，不是接受法则。作者对 Gemma 4 的一次测试两个路径的生成长度、接受率并不完全相同，无法把报告的 TPS 差单独归给实现；既不认证形状之外，也不称生产 SLO。

### [llama.cpp 共享专家权重搬运](https://github.com/ggml-org/llama.cpp/pull/32807)

[合并 `5bacb7c`](https://github.com/ggml-org/llama.cpp/commit/5bacb7c868a2bc98682de15f447fc1ce17c9c49c) 的 UTC 11-22 19:04 是北京时间 11-23；代码不是通用共享检测，而是在已有 guard 后，对 `INKLING2_LOOP` 返回到默认全量复制路径。原因是后续访问同份权重副本的 consumer 可能需要另一些专家。这里以全量传输换正确性，不实现逐 consumer 并集；作者复现只在固定设备/配置证明该故障，不能泛化至所有循环模型或其他内存和并发。

### [llama.cpp GDN 快照对照纠错](https://github.com/ggml-org/llama.cpp/pull/32820)

[合并 `7778de0`](https://github.com/ggml-org/llama.cpp/commit/7778de0c3fe4c4b05857d0abaad6195e470b6515) 在 `K>1, n_tokens>K` 的模式只比较 attention scores 与 slot 0 终态；接口允许后端不写其他 slots。继续把 slot 1 加回所测 chunked 路径会再失败，不能把裁剪 test compare 当全缓存已相同；作者在其 GPU 路径的回归支持这一 API 定义，不是新写入语义或其他 runtime 回滚测试。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或覆盖无遗漏：

- 腾讯混元及明确停止的特定旧原件与替代路径继续隔离；仅用户改授权时定点重开。Google 与 Meta 缺少可按天核对的论文目录，Qwen 动态 Research 首屏未取得日期边界；已用可查的机构发布、作者工件与定点检索补回已见事件。取得同日可分页目录、可信快照或具名原文时，只重开该来源的窗内切片。
- [Multi-Client VLA](https://arxiv.org/abs/2611.26944v1) 的短动作服务对照有设计价值，11-23 arXiv New 可证。但 [IEEE DOI](https://doi.org/10.1109/IISWC71020.2026.00064) 已有 9 月会议/较早登记，同题、同作者；未取到带首公开日的 IEEE 正文或档案，不能证明这次是首发或增加了同题实质对照，暂不计候选。只在取得对应可核正文与公开时间时重开本家族。
- [Model Carving](https://arxiv.org/abs/2611.27962v1) 有 [OpenReview 更早公开同核心稿](https://openreview.net/forum?id=AI6HJpsgKP)，现有元数据足以排除本窗首发，但 `PDF`/附件/历史路径未返回必要的早期正文，暂不能确定 arXiv 是否新增计算价格控制或可比较的结果。只在取得这份旧正文或作者逐项修订说明时定点重开；不抹掉旧归属或宣称没有任何改动。

## 6. 复核

复核者：`/root/nov24_day_audit`（非作者）；Books 写后分别由 `/root/nov24_cn`、`/root/nov24_evidence_audit`、`/root/nov24_arxiv_tail` 核对。
结论：通过

独立首批及日级复核覆盖 35 个入选家族的日期、准入、必要证据与处置，并核 12 页 arXiv 来源记录，其中实证复查 9 页的总条数；未声称重新逐页枚举 896 个原始身份。负项按主题及理由抽取 3 个普通案例，再定点核 MemT、DCA、VeOmni 合并和日界分歧等高信号。补出 OpenAI ChatGPT 系统卡；更正 Sarvam 发布与评估修订的归属、llama.cpp 的发派与适用型号、Isonomy 的补实验、DICE 的概率对照和 PRISM 的度量定义。没有把未披露原件或明确停止项当负命中。

10 个 Books 增量逐项核对了实际落盘、相邻论述和限制，修正了 Contexture 的持续过滤、Weave 角色切换、Vega 的 argmax、CTRL 的续跑版本，以及 Skill-JEPA 和 QueryLM 的评价口径。未复现实验。V3、内部链接及空白检查通过；安排内独立复核已完成，定时运行未做跨模型第二意见。
