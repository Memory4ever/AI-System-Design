# Daily Research — 2024-02-22

**规范：** V3
**窗口：** 2024-02-21 ～ 2024-02-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T09:10:13+08:00

## 1. 结论

70 个候选家族已通过独立复核（22 项深入、48 项标准）；Books 已有覆盖 14 项、仅报告 56 项，没有书稿改动。Gemma 报告与同家族的 llama.cpp 实现不重计；补丁不作运行验证。替换版本只收确版差额，机构历史缺档不当零产出。

## 2. 来源覆盖

[当日发现及源件](../_sources/daily-20240222/DISCOVERY.md)包含查询、回放哈希、复核样本和主张边界。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗 Research 原样回放](https://web.archive.org/web/20240221065126id_/https://openai.com/research)首项 Sora 标 02-15；官方 RSS 1,441 条对窗为零；状态记录的事后归因次日才公开 | 已检查 | 仅可见研究索引、RSS 和具名事故；不等于所有公开渠道的完整快照 |
| SRC-ANTHROPIC | 02-10、03-02 两份 Research 原档各有 28 个可见发布日期，均无本窗条目；另查 News 及具名研究 | 受阻 | 有窗前后回放不等条目完整；仍缺同期 News/独立发布切片 |
| SRC-GOOGLE-AI | Gemma 首发及同日原报告、Google Research 官方 2 月月档，Gboard 正文；DeepMind 第 6 页、VideoPrism 原榜与项目版本 | 受阻 | 博客月档与现有具名原件已核；普通论文目录缺按天可核切片，不以此阻断具名材料审阅 |
| SRC-META-AI | 机构水印目录标 02-21；[实际 arXiv New #60](https://web.archive.org/web/20240226023457id_/https://arxiv.org/list/cs/new#item60) 是 02-26，不按机构目录回填 | 受阻 | 缺同期 Meta 可读全文或可区别于站外 arXiv 事件的实质披露 |
| SRC-QWEN | 官方历史博客第 8 页按日期降序覆盖 02-21，无本日条目；模型主题定点回原文 | 已检查 | 仅为注册博客和具名回源范围，不代表所有存档发布 |
| SRC-DEEPSEEK | 02-22 UTC 同期官网回放是项目入口，具名 DeepSeekMath/LLM 稿回源非本窗首发 | 受阻 | 缺可按窗核对的正式研究列表或具名同期版本 |
| SRC-MOONSHOT | 窗前的 02-20 13:49:23Z Kimi 回放为产品入口；现平台、官方组织只作边界核对 | 受阻 | 缺同期技术正文或发布目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不扫描或采用等价材料 | 受阻 | 仅用户明确恢复后重开 |
| SRC-ZAI | Research 当前 HTTP 200，最接近的可定位历史回放为 2026；回查发布说明和具名 ChatGLM 版本，无当窗原件 | 受阻 | 缺 2024 年 2 月 Research 可读切片或具名同日机制稿 |
| SRC-BYTEDANCE-SEED | 2024 公开论文 API，US 正反排序均到 token 40 终页，实返为同一批 47 个唯一实体；目录日期邻项为 01-19、02-23。CN 无实体，博客两语言各可见两条均窗外 | 受阻 | US 声明总数 52；不可用差额补足覆盖，也不以现目录日期断定当窗无独立发布 |
| SRC-BAIDU-ERNIE | 千帆官方月度更新表 02-05 与 02-27 之间无条，研究页和已注册仓库发行记录不覆盖 2024-02 | 受阻 | API 更新表仅限产品；缺同期 ERNIE 机制稿或技术博客 |
| SRC-XIAOMI-MIMO | [小米 2025Q1 业绩报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 于 2025-04 引入 | 不适用 | 此 MiMo 来源尚未存在 |
| SRC-MINIMAX | 中文发布 API 到末页 5 条，最早 2024-10-23；现英文/Agent 博客和当窗定点未得同期正文 | 受阻 | 已穷尽中文 API 可见日期段，不覆盖本窗；仍需同期模型技术稿或历史目录 |
| SRC-ARXIV | [02-21 原榜](https://web.archive.org/web/20240221062820id_/https://arxiv.org/list/cs/new)三段止于 #404/#455/#748（404 New/51 Cross/293 Replace）；按模型、训练、推理、评估/Agent 和多模态补漏，定点核 Cross 原类与重要 Replace 确版；后续 33 个 New 已独核完整题摘 | 已检查 | 仅限记录的主题与补检范围；实际范围及排除样本见 §6，不作全榜逐项覆盖声明 |
| SRC-OPENREVIEW | CoT #227 精确论坛原样回放，核公开权限、论坛时间与 arXiv v1 | 受阻 | 可证早于本窗公开论坛；10 月逐版正文尚未恢复，无法证明本窗实质增量 |
| SRC-LLAMA-CPP | [实际触发](../_sources/daily-20240222/DISCOVERY.md#llamacpp-当窗实际触发)：官方日期页 35 个唯一提交，按 UTC 边界复算 13 条落窗，双侧有近邻；7 份最终补丁归为六组，另六条不另立候选 | 已检查 | 来源与准入已独立复算；证据限主线合入和补丁，不含编译、运行、部署或发布包 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemma 首发技术报告](https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf) | 2024-02-21 | 2B/7B 的 Q:KV 分别 8:1、16:16，训练分片配置也不同；当窗同家族的 [#5631](https://github.com/ggml-org/llama.cpp/commit/580111d42b3b6ad0a390bfb267d6e3077506eb31) 核 GGUF 至执行图的静态接口；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 MHA、MQA、GQA 为什么出现](../../../../books/part-02-model/15-multi-head-attention.md#mhamqagqa-为什么出现)；具体发布与支持矩阵仅留报告 |
| [Gboard 生产差分隐私训练](https://research.google/blog/advances-in-private-training-for-production-on-device-language-models/) | 2024-02-21 | 区分扩大每轮聚合参与与在固定聚合规模下更换 DP 聚合算法的生产证据；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 保护单位与会计](../../../../books/part-06-ai-infrastructure/72-security.md#L1506)；具体人群与预算仅留报告 |
| [GenAudit v1](https://arxiv.org/abs/2402.12566v1) | 2024-02-21 | 在文档支持约束下同时返回证据和针对不受支持断言的修改建议；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 引用交付、支持跨度与实际消费分验](../../../../books/part-07-agent/76-rag.md#L1782)；审校辅助实验留报告 |
| [Soft Self-Consistency v1](https://arxiv.org/abs/2402.13212v1) | 2024-02-21 | 低重复率交互动作下用连续模型似然替代精确票数，待核样本预算与收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定样本的离线工作点，不作成功率或成本标定 |
| [Self-Filter v1](https://arxiv.org/abs/2402.12501v1) | 2024-02-21 | 从单一外置分数转向与 VLM 共训的指令难度打分器，需要把打分器训练也计入预算；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 筛选与训练的全部成本](../../../../books/part-04-training-system/27-data.md#L351)；特征方案留报告 |
| [VideoPrism v1](https://arxiv.org/html/2402.13217v1) | 2024-02-21 | 将文本语义监督和视频掩码建模分为两阶段，局部/全局蒸馏与 token shuffling 分测；2 + 2 + 3 = 7 | 深入完成 | 仅报告：短 clip 冻结读出的具体组件对照，不决定统一编码器或长视频取舍 |
| [Cherry v4：自引导 SFT 数据筛选](https://arxiv.org/pdf/2308.12032v4) | 2024-02-21 | 重要修订，不重复评分：新增在未单训打分器的 LLaMA2 基座上直接用 IFD 的证据及子项反退 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 筛选和下游比较](../../../../books/part-04-training-system/27-data.md#L339)；基座与分项结果留报告 |
| [EBFT v1](https://arxiv.org/abs/2402.12419v1) | 2024-02-21 | 本窗论文新增固定稀疏度、分块重建的资源和精度证据，不把窗前同机制代码当新发布；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 压缩产物、驻留与后端成本分验](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L224)；恢复墙钟留报告 |
| [Tables as Images? v1](https://arxiv.org/abs/2402.12424v1) | 2024-02-21 | 同一表格任务对比文本序列与渲染图，单调改变视觉行区分时效果随模型而变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 下的有限渲染与提示交互，不规定同一输入表示 |
| [Artifacts or Abduction v1](https://arxiv.org/abs/2402.12483v1) | 2024-02-21 | 去掉题干仍可超过多数基线，候选集合效应挑战把 MCQA 正确率全归于题目求解；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的榜单特定条件分母，不纳题目或操作 |
| [Confidence Matters v1](https://arxiv.org/abs/2402.12563v1) | 2024-02-21 | 先判断是否值得修改再自纠，针对无门控重试把原正确答案改坏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的受测提示门控，不当校准或生产阈值 |
| [Tree-Planted Transformers v1](https://arxiv.org/abs/2402.12691v1) | 2024-02-21 | 以小树库约束部分注意力模式再继续训练，与全程显式句法模型形成结构监督预算的对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MODEL-MULTI-HEAD-ATTENTION` 下的小树库结构监督，不改变通用推理机制 |
| [Model Composition v1](https://arxiv.org/abs/2402.12750v1) | 2024-02-21 | 组合已有编码器和语言骨干，正面对照参数干扰与简单合并的损失，改变联合训练是否必需的判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的模块依赖及普通音视频问答对照，不授任意可组合性 |
| [MoELoRA v1](https://arxiv.org/abs/2402.12851v1) | 2024-02-21 | 针对专家随机路由担忧，在低秩专家中加对比式分化信号而非只加参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-LORA` 的六任务专家分化消融，不作默认路由或执行建议 |
| [GumbelSoft v1](https://arxiv.org/abs/2402.12948v1) | 2024-02-21 | 合法生成溯源增加输出多样性后仍需权衡检出质量，原文比较多个多样性条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-SECURITY` 的合法溯源评估工作点，不形成生成、检测或规避操作 |
| [Learning to Check v1](https://arxiv.org/abs/2402.13035v1) | 2024-02-21 | 将检查和改写监督并入训练，改变纯提示自纠的能力和成本分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的检查训练与普通数学评估，不把模型自评当权限 |
| [GLAN v1](https://arxiv.org/abs/2402.13064v1) | 2024-02-21 | 以课程式知识和技能目录控制合成指令覆盖，不靠原任务样本启动；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 合成生产、完整成本与独立下游](../../../../books/part-04-training-system/27-data.md#L345)；课程树与数据异质性留报告 |
| [Bayesian Reward Models v1](https://arxiv.org/abs/2402.13210v1) | 2024-02-21 | 将奖励预测不确定性纳入 best-of-n，限制选中高预测分但实际低偏好输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-RLHF` 的离线不确定性惩罚工作点，不证明人评或策略训练改进 |
| [Softmax Probabilities v1](https://arxiv.org/abs/2402.13213v1) | 2024-02-21 | 比较只读单次选择题分数的拒答收益，并保留弱模型不具同等排序能力的适用边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的多选拒答工作点，不赋任意输出置信度 |
| [DRAG v2](https://arxiv.org/pdf/2312.08976v2) | 2024-02-21 | 重要修订，不重复评分：新增同生成器和检索输入的仓内补全对照、联合与生成器训练分解 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 交付与消费分验](../../../../books/part-07-agent/76-rag.md#L1782)；普通补全离线表值留报告 |
| [SelectLLM v2](https://arxiv.org/pdf/2401.16553v2) | 2024-02-21 | 重要修订，不重复评分：新增 Dolly 3k 对 15k 的全池参照；另一表未获采用 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 匹配下游与全量回退](../../../../books/part-04-training-system/27-data.md#L339)；只留当窗 Dolly 表 |
| [Humans or LLMs as the Judge? v2](https://arxiv.org/pdf/2402.10669v2) | 2024-02-21 | 重要修订，不重复评分：修正附录人评入选人口，旧评价任务总数不迁入 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 把评委、受测人口和比较统计绑定](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L383)；具体两版出处留报告 |
| [llama.cpp #5553：LLaVA 1.6 服务图像交付](https://github.com/ggml-org/llama.cpp/commit/6560bed3f066c876682464762cad90f1e28e3f1b) | 2024-02-21 | 用共享嵌入器的实际视觉 token 数替代服务端固定 patch 推算；#5632 为同组产物转换配套；2 + 2 + 2 = 6 | 深入完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 下的特定服务接口与历史产物变更，不改变通用视觉表示选择 |
| [llama.cpp #5590：IQ4_NL](https://github.com/ggml-org/llama.cpp/commit/a14679cc30c785e75d38028bae6ec39c6209ddef) | 2024-02-21 | 32 元素非线性量化块增加独立类型及有限后端入口，存储格式与支持矩阵分验；2 + 2 + 2 = 6 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` 下的版本限定格式与派发，不作通用位宽、质量或性能建议 |
| [llama.cpp #5634：健康探针聚合读取纠错](https://github.com/ggml-org/llama.cpp/commit/1ecea255ebb70750b52688393f37a63606b90e3f) | 2024-02-21 | 由负责槽位状态的执行循环返回聚合快照，取代请求侧的直接读；3 + 1 + 2 = 6 | 深入完成 | 仅报告：`PLATFORM-MONITORING` 下的一处聚合读一致性纠错，不改变健康、容量与准入责任 |
| [llama.cpp #5622：上下文移动的 BOS 纠错](https://github.com/ggml-org/llama.cpp/commit/89febfed9322c8849520dc63c93ee4f5fd72556e) | 2024-02-21 | 删除硬编码 BOS 偏移，让实际添加策略统一 KV 删除、位置移动和服务端 token 副本边界；3 + 2 + 2 = 7 | 深入完成 | 仅报告：`INFER-KV-CACHE` 下的特定 tokenizer 与移位纠错，不把局部修复当新窗口策略 |
| [llama.cpp #5633：卷积输出 batch 轴纠错](https://github.com/ggml-org/llama.cpp/commit/eccd7a26ddbff19e4b8805648f5f14c501957859) | 2024-02-21 | 卷积矩乘结果先按实际布局恢复，再交换 batch/输出通道并连续化；3 + 1 + 2 = 6 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` 下的旧 GGML 卷积输出契约；无新算子、后端矩阵或复制成本实测 |
| [Plugin-SE v1](https://arxiv.org/html/2402.12746v1) | 2024-02-21 | 共享增强主干和按下游任务配置的输入混合分开，评价增强质量与 ASR 不能互代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的受限语音交付对照，不改变通用音频前端 |
| [SGD with Clipping v1](https://arxiv.org/html/2402.12828v1) | 2024-02-21 | 样本中位数与跨步稳健梯度跟踪不是同一估计问题，裁剪形式须随噪声与状态假设解释；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`TRAIN-PRETRAINING` 的局部理论与有限训练反侧，不把理论条件写成默认阈值 |
| [Codec-SUPERB v1](https://arxiv.org/html/2402.13071v1) | 2024-02-21 | 码率、重建代理和固定下游读出改变 codec 取舍，评估三者不可互换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的窄评估条件，不据此挑选任意 codec 或 tokenizer |
| [GeM-CoT v3](https://arxiv.org/html/2310.06692v3) | 2024-02-21 | 重要修订，不重复评分：新增流批演示缓存评估及类型匹配的离线参照 | 深入完成 | 仅报告：`AGENT-CONTEXT` 的普通演示选择，不将批序收益变成通用线上保证 |
| [DTR v2](https://arxiv.org/html/2310.07138v2) | 2024-02-21 | 重要修订，不重复评分：新增训练长度、模型规模和 FID 的交叉工作点 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的普通图像训练对照，不称等预算更优 |
| [Context Utilization v3](https://arxiv.org/html/2310.10570v3) | 2024-02-21 | 重要修订，不重复评分：固定相关文档的位置干预新增分项评价 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 固定证据并拆交付、消费与评价](../../../../books/part-07-agent/76-rag.md#L1782)；当窗图的分项留报告 |
| [Fakepedia v2](https://arxiv.org/html/2312.02073v2) | 2024-02-21 | 重要修订，不重复评分：附录新增受限样本的分模型 grounding 聚合 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 证据实际消费与评价人口分验](../../../../books/part-07-agent/76-rag.md#L1782)；仅留窄防御聚合 |
| [BOSS v3](https://arxiv.org/html/2312.16414v3) | 2024-02-21 | 重要修订，不重复评分：新增固定原速度场时的低秩重训可训练参数账 | 深入完成 | 仅报告：`TRAIN-LORA` 下的版本限定参数对照，不采人物验证结果或宣称推理节约 |
| [MAPLE v2](https://arxiv.org/html/2401.07598v2) | 2024-02-21 | 重要修订，不重复评分：扩展训练语种覆盖与多语评测切片，区分选后分数与匹配对照 | 深入完成 | 仅报告：`TRAIN-LORA` 下的训练集与评测语种对照，不改 LoRA 默认配置 |
| [FedMeZO v2](https://arxiv.org/html/2402.05926v2) | 2024-02-21 | 重要修订，不重复评分：显存表的反向传播基线标签修正为联邦 FedAvg，数字未变 | 深入完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` 的比较对象更正，不将旧显存表写成新增测量或吞吐定律 |
| [TA-DFKD v1](https://arxiv.org/html/2402.12406v1) | 2024-02-21 | 先筛教师能用的合成样本而非把教师输出先验硬写进生成器，比较收敛尾部和峰值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通视觉蒸馏的教师依赖，不推 LLM 蒸馏 |
| [DUST v1](https://arxiv.org/html/2402.12486v1) | 2024-02-21 | 区分欠定识别与解释是否匹配，不把偏好得分当自动澄清能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的有限题型和提示诊断 |
| [Parallel Structures v1](https://arxiv.org/html/2402.12530v1) | 2024-02-21 | 定向去掉预训练数据的平行结构，对照随机消融和局部重复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` 的受控语料消融，不写普遍 ICL 成因 |
| [TrustScore v1](https://arxiv.org/html/2402.12545v1) | 2024-02-21 | 自我一致性与外部证据分别对齐人评，防止把内部协调代作事实真值；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 支持与实际消费分验](../../../../books/part-07-agent/76-rag.md#L1782)；代理指标保报告 |
| [Multilinear MoE v1](https://arxiv.org/html/2402.12550v1) | 2024-02-21 | 以因式张量计算专家加权而非显式实例化全部投影；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-MOE` 下的冻结视觉骨干适配边界，不作通用路由替换 |
| [Reflect-RL v1](https://arxiv.org/html/2402.12621v1) | 2024-02-21 | 区分在线策略训练与外部反思器辅助，审有限模拟成功率与调用费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限离线验收，不批准自主执行或上线 |
| [RUTEd Evaluation v1](https://arxiv.org/html/2402.12649v1) | 2024-02-21 | 对同家族比较简短代理与带场景长生成下的模型排序迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的受测评估迁移，不纳任何人群判断 |
| [HyperMoE v1](https://arxiv.org/html/2402.12656v1) | 2024-02-21 | 用未选专家的选择信息调节补充分支，与实际稀疏派发和额外参数分别核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-MOE` 的工作点与消融，不由稀疏 expert 名义推净速 |
| [SoftQE v1](https://arxiv.org/html/2402.12663v1) | 2024-02-21 | 将查询扩写信号蒸馏进表示，在线生成与离线制样/训练分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 的有限召回工作点，不承诺所有域净省 |
| [MVDiffusion++ v1](https://arxiv.org/html/2402.12712v1) | 2024-02-21 | 多视图共享特征与限制训练中同时生成的视图数分开评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的普通物体结果，不认证几何或净显存 |
| [Diffusion Posterior Sampling v1](https://arxiv.org/html/2402.12727v1) | 2024-02-21 | 无条件采样可行不推出带观测条件的后验可高效采样，限制最坏例结论；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的条件理论界，不规定实际恢复性能 |
| [MuLan v1](https://arxiv.org/html/2402.12741v1) | 2024-02-21 | 逐物体生成中拆开约束交付与视觉反馈重试，分报对象、属性、空间关系；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通物体生成有限聚合，不变更扩散架构默认 |
| [SymBa v1](https://arxiv.org/html/2402.12806v1) | 2024-02-21 | 符号搜索器持有证明状态，模型提出候选，解率与证明有效率分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING` 下的受限普通逻辑，不授外部执行权限 |
| [Labelled Sample Break-even v1](https://arxiv.org/html/2402.12819v1) | 2024-02-21 | 按任务、对标方法和方差测小模型微调的样本交叉点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-SFT` 的有限标注—质量曲线，不采用全局样本阈值 |
| [ASCEND v1](https://arxiv.org/html/2402.12820v1) | 2024-02-21 | 非线性电路近似需与低精度训练共同评，局部电路与整机三种分母；2 + 2 + 3 = 7 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` 的模拟硬件与小 ViT 取舍，不作服务性能判断 |
| [PromptKD v1](https://arxiv.org/html/2402.12842v1) | 2024-02-21 | 教师侧软提示适配学生分布，分离学生质量提升与教师和学生的训练费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-SFT` 的蒸馏工作点，不把代理分数当通用教师替代 |
| [Pre-Instruction-Tuning v1](https://arxiv.org/html/2402.12847v1) | 2024-02-21 | 训练顺序与问答读取分开验新知识吸收，不由文档困惑度推出可答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-SFT` 的合成问答与顺序对照，不授独立事实验证 |
| [Backward Lens v1](https://arxiv.org/html/2402.12865v1) | 2024-02-21 | 用反传组成向量做代理读出，分离代数秩约束与知识定位因果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` 的只读梯度诊断，不纳模型操纵 |
| [RealCompo v1](https://arxiv.org/html/2402.12908v1) | 2024-02-21 | 有限生成对照拆文本模型和布局模型交接，比较组合性与双支费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通物体双分支组合，不授训练外通用迁移或免费推理 |
| [ReHAC v1](https://arxiv.org/html/2402.12914v1) | 2024-02-21 | 离线分开介入发生、人机总奖励和独立任务收益，避免只看任务成功率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通问答模拟人与介入预算，不授现实介入或自主执行 |
| [Visual Style Prompting v1](https://arxiv.org/html/2402.12974v1) | 2024-02-21 | 分验普通物体风格、文本一致、多样性和参考内容串入；2 + 1 + 2 = 5 | 标准完成 | 仅报告：无身份普通物体风格与内容的评价分轴 |
| [Code Needs Comments v1](https://arxiv.org/html/2402.13013v1) | 2024-02-21 | 按注释处理改变普通代码预训练配方，检查不同基座及任务的收益反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` 下的静态语料与普通生成，不纳漏洞或执行样例 |
| [Conversation Retrieval v1](https://arxiv.org/html/2402.13043v1) | 2024-02-21 | 训练态摘要教师和部署态检索表示分开，评价示例选择而非逐事实恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 的对话状态检索工作点，不认证摘要无损 |
| [StableKE v1](https://arxiv.org/html/2402.13048v1) | 2024-02-21 | 按普通评价分离受影响、无关和一般能力，不由命中率推出局部性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：防御性回归验收，不采模型操控或滥用 |
| [Slot-VLM v1](https://arxiv.org/html/2402.13088v1) | 2024-02-21 | 以不同采样率与视觉分辨率把慢内容和快变化分别送模型，核融合和实际预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的受限视频预算及消融 |
| [ELAD v1](https://arxiv.org/html/2402.13098v1) | 2024-02-21 | 把解释的不确定性用于选择是否标注，教师再改标签，区分两个监督来源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` 的普通推理样本效率，不认证解释忠实 |
| [Restart-Incremental Transformers v1](https://arxiv.org/html/2402.13113v1) | 2024-02-21 | 追加 token 后重算输入与旧输出修订分开，比较状态变化代理和可见解析修订；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定解析器的增量读出诊断，不变更一般生成缓存规则 |
| [TreeEval v1](https://arxiv.org/html/2402.13125v1) | 2024-02-21 | 自适应出题和遍历影响覆盖、题数及相对固定评测的排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的有限相关验证，不认证抗污染 |
| [Hidden Space of Language Adapters v1](https://arxiv.org/html/2402.13137v1) | 2024-02-21 | 区分多层适配表示与末层词表读出，以去小组和去末层区分代理与实际性能；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-LORA` 下的语言适配层对照，不作通用跳层建议 |
| [Neural Network Diffusion v1](https://arxiv.org/html/2402.13144v1) | 2024-02-21 | 从已训练权重的一部分学参数分布，固定其余权重并核均值而非只报峰值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-CHECKPOINT` 复用已有参数轨迹的有限工况，不说从零训模型 |
| [OLViT v1](https://arxiv.org/html/2402.13146v1) | 2024-02-21 | 分别累积物体状态与语言共指，再验二者在对话读出时是否互补；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的有限状态消融，不把对话分数当跟踪真值 |
| [TofuEval v1](https://arxiv.org/html/2402.13249v1) | 2024-02-21 | 用句级独立人标核摘要事实，分主支主题和聚合尺度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评委误差与人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L383)；粒度与反侧留报告 |
| [CounterCurate v1](https://arxiv.org/html/2402.13254v1) | 2024-02-21 | 普通物体的空间关系与组合训练验收分开，不能由整体视觉榜推具体关系验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的无身份普通物体反侧，不纳欺骗或仿冒 |

## 4. 证据与知识整合

### [Gemma 首发技术报告](https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf)

**标准，首发固定 PDF pp.2–3/Table 1、Training Infrastructure 与评价表。** 2B 的 Q/KV head 为 8/1，7B 为 16/16；两者 head width 256、训练 context 8192。2B 在两个 256-chip TPUv5e Pod 上每 Pod 256 路数据复制；7B 在十六个 Pod 上每 Pod 16 路模型分片、16 路数据复制，跨 Pod 归约数据副本，优化器状态另分片。两款的参数、训练 token、拓扑与 attention 同时变，不能由第一方质量表推 MQA 的净因果或 7B 选择 MHA 的理由；没有同压测条件下的服务差额。Ch15 已写 Q/KV 表示和 cache/实际 kernel 分开。

**同家族实现事件，深入，[#5631 最终补丁](https://github.com/ggml-org/llama.cpp/commit/580111d42b3b6ad0a390bfb267d6e3077506eb31.patch)。** `gguf-py/gguf/constants.py` 注册架构与张量名；`llama.cpp` 从 GGUF 读 RMS epsilon，Q 与 K/V 的投影宽度分别由 Q head 数和 KV 分组宽度决定，`build_gemma` 用各自 head 数重整 Q/K 后交给 KV 路径。新增架构标记不代替权重转换或后端资格：此补丁未增加 HF 转换，也无编译、数值或运行回归结果；输出权重 offload 的 #5646 在窗外。只把它作为同一 Gemma 的实现证据，不再计家族或评分。

### [Gboard 生产差分隐私训练](https://research.google/blog/advances-in-private-training-for-production-on-device-language-models/)

**深入，官方当窗正文 “Towards stronger DP guarantees” 与两条前序原件。** 保护对象是用户级贡献。巴西葡语的 ε=0.994（δ=10^-10）捆绑参与上限、每轮设备规模和 MF-DP-FTRL，不能只归更换算法。西班牙 es-ES 文中「不增加每轮设备」的对照为 DP-FTRL→MF-DP-FTRL，ε 5.37→3.42；不能当跨 locale 同质量、人群或测得泄露率。[2023 生产论文](https://arxiv.org/abs/2305.18465v1)与[矩阵分解原稿](https://arxiv.org/abs/2306.08153v1)仅作前序证据；效用是另行 A/B，不由隐私数反推。SecAgg 控制个体更新可见性，不代模型输出 DP。Ch72 已分邻接、贡献上限与组合会计；不以厂商发布替代独立会计复算或中央服务保证。

### [GenAudit v1](https://arxiv.org/abs/2402.12566v1)

**标准，[v1 §4/T3、§5/Fig. 2、App. A.1–A.3](https://arxiv.org/html/2402.12566v1#S3.T3)，限普通文本。** 工具交付引用、疑错字词及候选修订；标注员可否定建议、补原文支持和校正文本，引用命中不能代改写正确。XSum 的错误词 recall/precision 为 55.00/98.69%，证据 precision/recall 为 94.81/97.92%，分母不同；提高召回会牺牲精度。原文 Limitations 明说标注员看到 Flan-UL2 建议再复核，可能偏向同家族；App. A.3 的 232 份双标不是所有样本双盲。Ch76 已分支持与消费，本文只证明有限审校辅助，不授自动发布、独立事实认证或人工净省。

### [Soft Self-Consistency v1](https://arxiv.org/abs/2402.13212v1)

**标准，[v1 §2–3/Table 1、App. A.6/A.8](https://arxiv.org/html/2402.13212v1#S2.T1)，限普通模拟聚合。** 候选少重复时，按模型似然打分与精确票数产生不同选择；开发集先定归约方式。CodeLlama-34B 三 seed、每步 k=10 的 WebShop：离散投票/Soft-SC 的成功率为 18.0±5.3/24.6±4.2%，任务 Score 36.4/46.0 另列。自适应档的平均样本区间跨任务，不是 WebShop 单独耗时；概率接口、候选生成长度、阈值摸索和任务步数仍付费，似然不等成功概率或外部权限。不纳 shell、执行链或复现配置。

### [Self-Filter v1](https://arxiv.org/abs/2402.12501v1)

**标准，[v1 §§3.2–5/Tables 1、3、Fig. 3](https://arxiv.org/html/2402.12501v1#S4.T1)。** 第一阶段冻结特征提取器，让 score net 与目标 VLM 联训，学习权重只是难度代理；第二阶段挑难例并抑制近邻，再训最终子集。LLaVA 25k 的随机/score 特征/同特征去多样性/CLIP 特征四支，MMBench 30.67/30.58/24.66/38.48；不能把特征变化都归多样性。CLIP 分支 Hallusion fACC 14.45 低于 158k 全量 14.74；约 15% 仅是最终样本，不含全池预提、联训和搜索，净墙钟未证。Ch27 已分筛选和训练、匹配随机及全量退路。

### [VideoPrism v1](https://arxiv.org/html/2402.13217v1)

**深入，[v1 §2.3、§3.5/Fig. 4 与 App. I.2/Table 21](https://arxiv.org/html/2402.13217v1#A9.T21)。** 第一阶段视文对齐，第二阶段用固定教师的局部与整段表示训练 masked encoder；shuffling 旨在降低解码器直接复用可见 token 的捷径。图 4 从 150M 视频起点逐步同时扩数据和加训练组件，不能把总差额归两阶段。T21 同 VideoPrism-B 的 K400/SSv2/AVA：完整 84.2/63.6/30.6；去 shuffle 83.6/61.8/29.4；去全局蒸馏 83.4/64.2/29.0。去全局蒸馏的运动分项反升，不能用外观或定位代签。16 帧短 clip、文本噪声和冻结不总占优限制适用；teacher、训练和读出均计费，仅留具体表征实验，不外推到后发权重、长视频或专域。

### [Cherry v4：自引导 SFT 数据筛选](https://arxiv.org/pdf/2308.12032v4)

**母事件补审一次，2 + 2 + 2 = 6。** 未找到可复用母审阅。[2023 年 v1 p.3](https://arxiv.org/pdf/2308.12032v1#page=3)与[v3](https://arxiv.org/pdf/2308.12032v3)已存在 IFD：以同一答复在无指令条件下的难度作参照，而不是仅取较高条件损失，并先短适配打分模型；旧 Math/Coding 即有反侧。母事件日期不迁。

**深入，Replace #553，[v4 §4.3/T2](https://arxiv.org/pdf/2308.12032v4#page=8)。** 新增让预训练 LLaMA2 7B/13B 各自直接计 IFD，再在选定 Alpaca 子集训练，说明受测基座可以尝试免去初始适配。7B 5% 对全量 AlpacaEval 27.75→36.78，MMLU 47.02→44.19、TruthfulQA 40.98→40.62；10%/15% 的 AlpacaEval 未报。数据预算、质量与总费没有配平；仍须全池计分、重复答复前向和最终训练。Ch27 已按独立下游和完整费用比较 recipe，本窗只保新对照与反侧。

### [EBFT v1](https://arxiv.org/abs/2402.12419v1)

**标准，[v1 §§3–4/Tables 4、6](https://arxiv.org/html/2402.12419v1#S4.T4)。** 在已剪模型上逐块匹配稠密教师的激活，以少量校准输入恢复权重；恢复时的保留结构与另做 mask 选择分账。Table 4 同 LlamaV2-7B、20% 稀疏度、A100 40G，LoRA/EBFT 分别 5/0.5 h，WikiText2 PPL 16.08/15.71。更高稀疏度在 Table 6 仍明显劣化；该耗时仅恢复比较，不含预剪、教师准备或服务后端，不能支撑 10 倍推理收益。Ch49 已分压缩产物、恢复和可执行后端。

### [Tables as Images? v1](https://arxiv.org/abs/2402.12424v1)

**标准，[v1 §4/RQ1、RQ3/Table 5](https://arxiv.org/html/2402.12424v1#S4.T5)。** 表格交付可用渲染图或线性文本，不能把编码形式、读出器和提示一起变化归为像素效果。Table 5 平均四任务，GPT-4 默认提示下普通图/行着色是 56.2/51.8；固定 CoT 提示的另一个对照为 57.8/60.2，方向相反。保留任务聚合与渲染—提示交互，个别截图不是总体；视觉输入长度和服务费未配齐，不外推某种底色或文本一定更好。

### [Artifacts or Abduction v1](https://arxiv.org/abs/2402.12483v1)

**标准，[v1 §§3–6/Table 2](https://arxiv.org/html/2402.12483v1#S6.T2)，仅防御性聚合。** 少信息对照使选项相关信号与原题理解分离，但也不能把所有残余分数归于记忆。ARC/LLaMA 的 Table 2 从结果正确与错误各抽 50 例，再限定推断题可答子人口；错误侧推断回答成立比例 0.90、与原题匹配 0.00；正确选项侧分别 0.98、0.42。是条件的可答、回答成立与匹配口径，不是原题正确率；不能由一个缺失输入基线在未测人口上认证推理或污染，不纳实例及操作。

### [Confidence Matters v1](https://arxiv.org/abs/2402.12563v1)

**标准，[v1 §§2–4/Tables 3、5](https://arxiv.org/html/2402.12563v1#S2.T3)。** 先区分需要复核和直接改写，目标是把原正确→错误与原错误→正确分开验。Table 3 同一轮三个分支标准/批判/置信判断为 75/73/80%，十次一致性对照 75.60/77.09% 是不同调用预算。Table 5 GPT-3.5-0613 在 GSM8K 分支 74.9/74.1/77.1% 支持有限收益；附加决策的 HotpotQA 55→53 则可退。模型自述不当校准标签，复查、多次生成与延迟另计。

### [Tree-Planted Transformers v1](https://arxiv.org/abs/2402.12691v1)

**标准，[v1 §§3–4/Table 3](https://arxiv.org/html/2402.12691v1#S4.T3)。** 小树库为选定 attention head 提供结构监督，之后训练仍是语言建模；部署不要求额外 parser 识别新输入。相同 tokenization 下，dependency/zero 的 SyntaxGym 为 77.1±0.2/71.7±0.3，而 BLLIP PPL 为 47.7±0.1/47.5±0.1，句法探针涨不代总体 LM 质量；constituency 的 PPL 45.5 对应另一 tokenization。树库标注和训练计费，只留语料、规模和被测语言的受控取舍。

### [Model Composition v1](https://arxiv.org/abs/2402.12750v1)

**标准，[v1 §§3–5/Tables 4–5](https://arxiv.org/html/2402.12750v1#S5.T4)。** 复用兼容骨干周围的模态模块，区分位置分化与合并时缓解参数干扰。Table 4 同 V+I+A 的 MUSIC-AVQA 两支不解耦/推理时解耦/训练时解耦为 55.36/56.16/57.32；Table 5 同 rank 128 的 DAMC/简单组合为 MUSIC-AVQA 57.32/53.63、AVQA 81.31/80.70。不代表单模态任意可插或免训练；先前各模块训练、位置/参数对齐和组合执行成本另计。

### [MoELoRA v1](https://arxiv.org/abs/2402.12851v1)

**标准，[v1 §§3–4/Tables 3、5](https://arxiv.org/html/2402.12851v1#S4.T3)。** 把专家分化训练信号与访问多个低秩专家分开。普通数学六任务，Table 3 去对比损失/完整平均 64.0/67.0；Table 5 top-1/2/4 为 64.6/67.0/63.9，增加激活专家不能保证更高分。训练附加信号、路由和实际激活访存均要计，不由均值推等计算预算、专家语义或端到端净速。

### [GumbelSoft v1](https://arxiv.org/abs/2402.12948v1)

**标准，[v1 §4/Table 3 汇总结果](https://arxiv.org/html/2402.12948v1#S4.T3)，仅合法溯源评估。** 输出多样性、质量和检出是不同轴。原文较长观察组中，普通补全 AUROC 1.000、实验误报/漏报 0.000/0.001；同一组的 QA 是 0.911、0.704/0.572。AUROC 不等已选工作点的误报或漏报，补全 PPL 11.820 与无水印 11.576 也不代人评。样本、观察窗口、工作点与跨域误判须独立核实；不采用生成、检测或规避过程。

### [Learning to Check v1](https://arxiv.org/abs/2402.13035v1)

**标准，[v1 §§3–4/Tables 2–4](https://arxiv.org/html/2402.13035v1#S4.T3)。** 用检查和替换步骤的监督训练自纠，比较改正与把原正确解改坏。Table 3 三类合计 541 个被正确检出的错解路径、109 个成功修正，5.84% 是扣除反向改坏的净收益标签，不能用 109/541 代替；Table 4 同 4,000 替换项中，3700:300 与全正确路径条件的最终正确率是 51.18/48.60，不能把训练配比当通用最优。教师制样、检查生成与回滚另付，未证模型在其他任务能独立验证正确。

### [GLAN v1](https://arxiv.org/abs/2402.13064v1)

**标准，[v1 §§2–3/Tables 3–4](https://arxiv.org/html/2402.13064v1#S3.T4)。** 用人审过的能力分类与教师拆分的课程大纲约束合成指令，两阶段分别计教师制样与学生 SFT，不是无先验。IFEval 严格 prompt 级 GLAN-7B 34.0、Mistral-7B-Instruct-v0.1 32.0，严格 instruction 级 44.8/42.8；并非仅替换课程树的匹配消融。分类完整性、生成及审核费不可省，训练损失或榜分差不能证明去污染，也不外推高风险专域。

### [Bayesian Reward Models v1](https://arxiv.org/abs/2402.13210v1)

**标准，[v1 §§4–5/Fig. 1、App. A–B](https://arxiv.org/html/2402.13210v1#S5.F1)。** 在离线 best-of-n 用 Pythia-70M LoRA 奖励模型，对比 MAP 与加 Laplace 不确定性惩罚的重排；候选来自 SFT Pythia-1.4B，所谓 gold 是按 AlpacaFarm 偏好训练的 LLaMA-7B 奖励模型而不是新的人评。预生成池每题 12,500、1,000 题，样本数很大时 MAP 的 proxy 继续涨而 gold 下降；部分惩罚点缓和但不认证校准。采样、代理训练、后验近似和打分全部计费，不外推为 PPO 或分布外保证。

### [Softmax Probabilities v1](https://arxiv.org/abs/2402.13213v1)

**标准，[v1 §§4–5/Table 4、Fig. 5](https://arxiv.org/html/2402.13213v1#S5.T4)。** 单次多选的最大 softmax 或原始 logit 可以排序后做拒答，排序、概率校准和覆盖率须分读；阈值在分割的训练半部先选。LLaMA 2 70B 的原模型/MSP 在平衡代价 18.2/24.1，较重错答代价 −22.3/9.2；是所有题上的代价效用分×100，不是准确率，Falcon 7B 的 MSP 两档均为 0，也不能解释为仍作答时更准。仅限同格式、人口与成本选择，不外推自由生成。

### [DRAG v2](https://arxiv.org/pdf/2312.08976v2)

**母事件补审一次，2 + 2 + 2 = 6。** 未找到可复用母审阅。[v1 §§5.3–5.6/Table 1](https://arxiv.org/pdf/2312.08976v1#page=6)在普通仓内代码补全比较候选实体直接放在提示与单独交付可选择表示；旧表把任务合列，使用 CodeT5-base 报字符匹配等读数，不是 v2 的 CodeGen 同工作点。母事件不迁日。

**深入，Replace #637，[v2 §§4.2、4.5/Tables 1、4](https://arxiv.org/pdf/2312.08976v2#page=6)，仅普通离线补全聚合。** Table 1 同 CodeGen-Mono-350M 和 RepoCoder 候选，直接提示/DRAG 的 chrF 25.2/40.0、实体 recall 0.27/0.48；候选相同不等交付、训练和费用相同。Table 4 联合调整/仅调生成器的 chrF/recall/precision 为 38.5/0.35/0.27 与 39.0/0.34/0.30，不能把收益都归联合训练。实体命中与字符指标不代功能通过、权限或真实运行；索引、候选获取、表示和训练均付费。Ch76 已分候选、实际交付和后继消费。不取执行、攻击或复现。

### [SelectLLM v2](https://arxiv.org/pdf/2401.16553v2)

**母事件补审一次，2 + 2 + 2 = 6。** 未找到可复用母审阅。[v1 §§3–4/主对照](https://arxiv.org/pdf/2401.16553v1)在受限样本预算内比较先分组覆盖再让教师辅助选择；验证对象是所选子集训练的学生，不是教师本身或部署时在线选样。已有同预算、跨数据集对照，不能算 v2 新增；母事件不迁日。

**深入，Replace #668，[v2 App. D/Table 10](https://arxiv.org/pdf/2401.16553v2#page=14)。** Dolly 全量 15k 的 ROUGE-L/cosine 为 0.292/0.689，选择 3k 为 0.289/0.686；只是训练条数较少仍接近两个代理指标，不胜全量、不是功效等价或净成本已配平。全池表示与分组、教师调用、SFT 和 held-out 评分都计。Table 11 标题是 Cleaned Alpaca，表身仍是 Dolly-15k 且重复两行读数，不当第二次实验。Ch27 已按预算与独立下游比较数据筛选。

### [Humans or LLMs as the Judge? v2](https://arxiv.org/pdf/2402.10669v2)

**母事件补审一次，2 + 2 + 2 = 6。** 未找到可复用母审阅。[v1 §§2–4/Table 2、App. A](https://arxiv.org/pdf/2402.10669v1)已比较人类与模型对回答对的偏好及位置差异；观察条件依赖评委、样本与评价人口，不可把偏好率当真实质量。只留普通防御性评估聚合；母事件不迁日。

**深入，Replace #713，[v2 §3/Table 2、App. A.1](https://arxiv.org/pdf/2402.10669v2)。** 附录列入选者 v1 为 60、v2 为 79；v1 的两组评价任务数 2162/2367 不得用于 v2，后者该处未提供相应数。两版所核 Table 2 和位置判断仍一致，不证新头数是新增有效评价、重新标注、原始参与者相同或显著性提高。评估资产需冻结参与者与题对口径、有效标注分母并独立验真，费用与样本不相互代。Ch66 已分评委、比较与评价人口；不采任何个体、攻击或复现细节。

### [llama.cpp #5553：LLaVA 1.6 服务图像交付](https://github.com/ggml-org/llama.cpp/commit/6560bed3f066c876682464762cad90f1e28e3f1b)

**深入，[#5553 最终补丁](https://github.com/ggml-org/llama.cpp/commit/6560bed3f066c876682464762cad90f1e28e3f1b.patch)与[配套 #5632](https://github.com/ggml-org/llama.cpp/commit/cc6cac08e38e32bf40bbe07e9e8f8f0130b5fd94.patch)。** `examples/server/server.cpp` 旧路只取预处理批的第一项并按单个 patch 网格分配，现用共享 LLaVA 嵌入器交付 embedding 和实际 token 数，失败仍返回编码失败。配套补丁移除向原 checkpoint 回写的路径，仍保存独立 projector；README 加的是已有转换器的跳过未知张量用法，不是新转换器或无损保证。只留服务与产物交界；不能从静态补丁推出任意分辨率、token 预算或兼容性。

### [llama.cpp #5590：IQ4_NL](https://github.com/ggml-org/llama.cpp/commit/a14679cc30c785e75d38028bae6ec39c6209ddef)

**深入，[#5590 最终补丁](https://github.com/ggml-org/llama.cpp/commit/a14679cc30c785e75d38028bae6ec39c6209ddef.patch)。** CPU 的块声明和 size 断言给出 32 个 4-bit 码占 16 字节，另有 FP16 scale，总 18 字节即 4.5 bits/weight；量化 CLI 的「4.25 bpw」文案与布局不一致，不能当实测模型比特数。`ggml.c`/量化入口注册格式，Metal 路径受 kernel 和设备能力条件约束，CUDA 只认此次出现的转换、量化 matvec 派发和 `supports_op` 变化。测试注册未证通过，混合张量、形状约束、质量与实测吞吐不由块大小推出。

### [llama.cpp #5634：健康探针聚合读取纠错](https://github.com/ggml-org/llama.cpp/commit/1ecea255ebb70750b52688393f37a63606b90e3f)

**深入，[#5634 最终补丁的服务端聚合读取](https://github.com/ggml-org/llama.cpp/commit/1ecea255ebb70750b52688393f37a63606b90e3f.patch)。** 原来请求线程直接汇总可变槽位状态；改后由持有该状态的任务循环采样，请求线程等回传的聚合快照，移除了这一处跨线程直接读。就绪时无空槽的默认响应与显式容量失败口径仍有区别。队列等待引入观察延迟，采样不预留槽位，也不验其他并发路径、整机健康或服务 SLO。只采用防御性聚合修复边界，不纳槽位内容或复现。

### [llama.cpp #5622：上下文移动的 BOS 纠错](https://github.com/ggml-org/llama.cpp/commit/89febfed9322c8849520dc63c93ee4f5fd72556e)

**深入，[#5622 最终补丁的 CLI/server 两处分支](https://github.com/ggml-org/llama.cpp/commit/89febfed9322c8849520dc63c93ee4f5fd72556e.patch)。** CLI 仅对未取全前缀的分支按实际 `add_bos` 调整有效保留数；server 用自己的添加标志计算保留数，把 KV 删除、位置移动和 token 数组移位绑到同一边界，不再假定恒多一个位置。是 token 与 KV 状态一致性的窄修复；不同 tokenizer、满窗及回归表现未跑，不推动态窗口吞吐或质量。

### [llama.cpp #5633：卷积输出 batch 轴纠错](https://github.com/ggml-org/llama.cpp/commit/eccd7a26ddbff19e4b8805648f5f14c501957859)

**深入，[#5633 最终补丁 `ggml.c:ggml_conv_2d`](https://github.com/ggml-org/llama.cpp/commit/eccd7a26ddbff19e4b8805648f5f14c501957859.patch)。** 旧路在 im2col/matmul 后直接按目标视图 reshape；新路先按结果布局恢复实际 batch 与输出通道，再交换二轴并用 `contiguous` 物化目标布局。只采用这处结果轴恢复；非单 batch 的正确性仍需对照，连续化的复制、访存与临时驻留也不能当免费。同步包其他接口调整不算新卷积、编译验证或后端覆盖。

### [Plugin-SE v1](https://arxiv.org/html/2402.12746v1)

**标准，Cross #432，[v1 §§3–4/Tables 2–4](https://arxiv.org/html/2402.12746v1#S4.T2)。** 共享增强主干、下游相关混合与整支微调是三条路径。Table 2 含噪 ASR WER：无增强 7.45、原 HapNet 8.51、共享主干 7.80、ASR 插件 6.40、ASR 微调支 6.74；Table 3 干净语音无增强 3.48、插件 3.46，不能用含噪收益代干净人群。原 HapNet 的增强指标较好不证明下游更好。目标适配、混合和前端执行计费，不以该试验核定生产时延；只纳普通 ASR 与信号质量，不取身份任务。

### [SGD with Clipping v1](https://arxiv.org/html/2402.12828v1)

**深入，Cross #434，[v1 §§3–6/Assumption 3.5、Corollary 3.6、Figs. 4–6](https://arxiv.org/html/2402.12828v1#S3.Thmdefinition6)。** §3 定理的受限分支按每步奇数且至少三个样本估计坐标中位数；要求对称 α-stable（α>1）的噪声模型、状态依赖尺度受界、精确估计及相应光滑或凸条件。§§4–5 的在线估计则在权重同时变化时更新跨步状态，裁剪估计增量不同于直接裁原梯度，不继承逐步中位数的收敛结论。Fig. 4 每步五样本与单样本两组不配平查询预算；五种子语言任务的向量裁剪也未弥合与 Adam 的差距，WikiText-2 可逊于 clipped-SGD。仅普通优化，计梯度采样、维护状态及调参与不外推安全/很大模型的无爆发。

### [Codec-SUPERB v1](https://arxiv.org/html/2402.13071v1)

**标准，Cross #442，[v1 §§2–5/Table 3](https://arxiv.org/html/2402.13071v1#S3.T3)。** 同时验信号重建和普通任务读出。Table 3 在标称 6 kbps，DAC D1/EnCodec E3 的语音信号综合分为 0.798/0.697、WER 3.26/3.49，但采样率不同；无 codec WER 2.96、DAC D2（24 kbps）也是 2.96，仅是该评测点，不等无损。预训练数据重叠、码率和采样率均会混杂，传输、编解码费和下游回归单列；不取个体语音和身份任务。

### [GeM-CoT v3](https://arxiv.org/html/2310.06692v3)

**母事件补审一次，2 + 2 + 2 = 6。** 未定位可复用母审阅；[v2 §§3–6](https://arxiv.org/html/2310.06692v2)先按混合任务类型选演示，已有分类与选样，不能算 v3 新机制。母事件日期不迁。

**深入，Replace #584，[v3 §5/Fig. 4、§6/Table 6](https://arxiv.org/html/2310.06692v3#S5.F4)。** 五个各 400 样本的 BBH 流批单列，缓存随批更新；不是把 Table 6 的普通任务直接当五批同人口测试。Table 6 自动/分类器/已知正确类型在 AddSub 是 93.7/93.4/90.1，在 Strategy 是 63.5/64.5/65.0，两个方向互见。缓存形成、筛选、额外推断和在线漂移有成本，不采一般「零成本」或无标签自证。

### [DTR v2](https://arxiv.org/html/2310.07138v2)

**母事件补审一次，2 + 2 + 2 = 6。** 未定位可复用母审阅；[v1 §§4–5](https://arxiv.org/html/2310.07138v1#S5)已把去噪时刻与训练通道分工绑定。旧计算开销表在 v2 移为 App. E/Table 7，不是新增。母事件日期不迁。

**深入，Replace #585，[v2 §5/Table 3](https://arxiv.org/html/2310.07138v2#S5.T3)，限普通图像聚合。** DiT-XL/2 在 7M、2.35M 步的 FID 为 2.27、2.55；DiT-L/2+DTR 在 2M 步为 2.33。第三组同时改变模型规模（675M→458M）、每步计算与步数，不是同预算隔离路由，也不优于 7M 的最低 FID。完整训练、画质及采样另付，v3 属下一榜。

### [Context Utilization v3](https://arxiv.org/html/2310.10570v3)

**母事件补审一次，2 + 2 + 2 = 6。** 未定位可复用母审阅；[v2 §4/Figs. 3–5](https://arxiv.org/html/2310.10570v2#S4.F3)已有相关文档移位和 MiddleSum，不是 v3 才发现中段现象。母事件日期不迁。

**深入，Replace #593，[v3 §4.1/Fig. 4、App. B](https://arxiv.org/html/2310.10570v3#S4.F4)。** Multi-News 的五文档子人口（219 例），固定一个显式标注为相关的文档、移动其位置；GPT-3.5 的连贯性和整体质量较稳定，信息量与归属两轴则呈 U 型。只支持“读起来好”和“确实使用证据”要分验。Fig. 5 的 MiddleSum 与其他比较不可合成同人口；固定标签不代表检索器能找到，仍付长输入、评分和独立来源核验成本。

### [Fakepedia v2](https://arxiv.org/html/2312.02073v2)

**母事件补审一次，2 + 2 + 2 = 6，仅防御聚合。** 未定位可复用母审阅；[v1 主表与结论](https://arxiv.org/html/2312.02073v1)已区分给定证据与实际答案依据。主表所核结果没有变，更换附录位置的检测汇总不是新增。母事件日期不迁。

**深入，Replace #628，[v2 App. C/Table 2 聚合](https://arxiv.org/html/2312.02073v2#A3.T2)。** GPT-2 1.5B、Llama2 7B 的 grounded accuracy，FP 分别 36.8%、58.9%，FP-MH 分别 4.9%、5.5%；是附录受控子人口，不替主表总体、外部事实验证、同数据机制收益或修复可靠性。支持证据要独立查验；不采样例、构造、干预、攻击或复现。

### [BOSS v3](https://arxiv.org/html/2312.16414v3)

**母事件补审一次，2 + 2 + 2 = 6。** 未定位可复用母审阅；[v2 §§3–5](https://arxiv.org/html/2312.16414v2#S4)已将采样步长选择和固定所选网格后的速度场重训分账；两者不能互作等价保证。母事件日期不迁。

**深入，Replace #646，[v3 App. E/Table 8 参数账](https://arxiv.org/html/2312.16414v3#A5.T8)。** 新增保持原权重冻结、只更新低秩参数的训练分支。rank 4 可训练 1,322,248 对全秩 65,574,549，即 2.02%；不等模型总驻留、训练峰值或采样成本下降 97.98%。不采用人物数据域的验证结果或样例，不外推同等质量、训练时延、其他任务或上线速度。

### [MAPLE v2](https://arxiv.org/html/2401.07598v2)

**复用[母事件 01-18 §4](../../01/18/README.md#4-证据与知识整合)的 v1 评分及已落标准证据，不改首发日期。** v1 已获[独立准入](../../01/_sources/daily-20240118/INDEPENDENT_ADMISSION_SECOND.md)，已有 rank/量化与分语言反侧，以下限当窗差额；不借用该日的日级状态。

**深入，Replace #655，[v2 §§3–4/Figs. 2–4、Table 2](https://arxiv.org/html/2401.07598v2#S3.F4.fig1)。** 训练集从比较两种语种覆盖与生成来源切入；Belebele 按两训练集共有 11、只在 Bactrian-X-22 的 11、两者皆无的 13 种语言切片，汇总未见增加语言数就必然占优。生成方式、样本量、语种同时变化，不按单因素解释。Table 2 以各数据集的已选 rank/精度报 AlpacaEval，不把 win rate 当相同超参或多语迁移对照。数据制备与各配置训练计费。

### [FedMeZO v2](https://arxiv.org/html/2402.05926v2)

**母事件补审一次，2 + 2 + 2 = 6。** 未定位可复用母审阅；[v1 §§2–5](https://arxiv.org/html/2402.05926v1#S3)已有以零阶估计代本地反传并作联邦聚合的训练过程，理论依赖局部有效秩等条件；不能由免反传推出相同轮数或墙钟。母事件日期不迁。

**深入，Replace #681，[v2 §5.2/Table 1 与 Fig. 1](https://arxiv.org/html/2402.05926v2#S5.T1)。** v1 的 BP-based SGD 标签改为 BP-based FedAvg，明确的是联邦聚合基线，不是另一次实验。三行 MiB 保持不变，Dolly-Meta 仍是 26,571 对 10,061；旧约 300 轮也不是新增实测。不得由等数字推两版本底层配置或代码相同；客户端采样/异质性、轮内额外前向、通信、学习率与总时间须单列。

### [TA-DFKD v1](https://arxiv.org/html/2402.12406v1)

**标准，New #8，[v1 方法与 Table 3](https://arxiv.org/html/2402.12406v1#Sx4.T3)。** 代替直接靠教师类别判断塑造生成器，生成候选后用教师和多样性门筛入学生训练。CIFAR-10 同教师 3，DAFL/TA-DFKD 末十轮均值 68.87±20.0/90.21±0.1，峰值 88.08/90.69；教师 1 的 CMI 峰值 94.80 仍高于 TA 的 94.43。末轮散布不代跨试验置信区间；生成、教师打分、筛后有效样本及蒸馏都计，不授稀有类或跨架构保障。

### [DUST v1](https://arxiv.org/html/2402.12486v1)

**标准，New #30，[v1 §§5–6/Table 2](https://arxiv.org/html/2402.12486v1#S5.T2)。** 以规格匹配与不匹配文本的困惑度比较测识别，再另验后续解释；Fig. 2 的识别读数 Mistral 0.74、Llama 2 0.65、OPT 0.55。情感 sanity check 是对测试方式的近邻校验，不是欠定任务的分母；候选解释、提示与顺序均会变，得分不保证能解释、提澄清问题或找对后续动作。

### [Parallel Structures v1](https://arxiv.org/html/2402.12530v1)

**标准，New #52，[v1 §§3–5/Table 2](https://arxiv.org/html/2402.12530v1#S5.T2)。** 在训练语料里定向消融可预测平行结构，再测 ICL。GPT2-S 干净/随机去除/平行结构去除平均是 22.4/17.3/5.1；GPT2-M 的随机 34.9 反高于干净 34.8。保留 n-gram 重复或远程依赖的另支不能和随机混成同一干预；规则选择、语料重做及预训练另计，不宣称所有 ICL 唯一成因或同幅质量反退。

### [TrustScore v1](https://arxiv.org/html/2402.12545v1)

**标准，New #61，[v1 §§2–3/Table 1](https://arxiv.org/html/2402.12545v1#S3.T1)。** MixedQA 对人评的 Pearson r：GPT-3.5 内部行为 0.353、证据事实支 0.449、综合 0.484；LLaMA 对应 0.133/0.533/0.539。依赖检索与参考的指标另分组，不是只靠一致性就能得综合分。相关不等校准、逐例支持或证据无误；生成、检索及人评逐项计，不批准自动认证。

### [Multilinear MoE v1](https://arxiv.org/html/2402.12550v1)

**标准，New #62，[v1 §§3–4/Table 3](https://arxiv.org/html/2402.12550v1#S4.T3)。** CP 把专家权重按模式分解，以收缩顺序避开稠密实例化；这是加权混合，不是相同语义的 token top-k。ImageNet-1k 的线性/名为参数匹配的线性/CP 列为 72.97/72.28/73.78，表报参数 769000/1811432/1069568，不能声称精确等参数。Tucker 另有 core 的临时 RAM 压力；参数或 FLOPs 不代执行时延，不取人物任务、不外推 decode。

### [Reflect-RL v1](https://arxiv.org/html/2402.12621v1)

**标准，New #89，[v1 §§3–4/Table 2](https://arxiv.org/html/2402.12621v1#S4.T2)，只保普通模拟。** 暖启动后用冻结反思器辅助在线策略训练；比较对象是策略及训练组合。ALFWorld 的 GPT-2-xl SFT-only/完整分支为 0/74%，四个任务各跑 25 次；不是 100 个独立任务，也不是仅替换反思器的匹配结果。额外 rollout、反思生成、环境访问和失败计费，不取执行路线或外部权限。

### [RUTEd Evaluation v1](https://arxiv.org/html/2402.12649v1)

**标准，New #106，[v1 §§3–4/Fig. 1](https://arxiv.org/html/2402.12649v1#S4.F1)，仅评估协议聚合。** 两个模型家族、数个大小，逐轴比较短代理题与带上下文生成；Llama 2 的 13B 在三个短代理轴均最优，但三个对应的场景评估轴分别仅在 1、1、0 个场景最优。原标签及指标人口不等价，不推谁在真实部署更优；场景、输出长度与评分预算另核，不采样例或具体群体结论。

### [HyperMoE v1](https://arxiv.org/html/2402.12656v1)

**标准，New #111，[v1 §§3–4/Tables 1、3](https://arxiv.org/html/2402.12656v1#S4.T3)。** 主专家稀疏激活，另用选择嵌入驱动 hypernetwork，未选专家的信息不等同显式运行它们。SQuAD 的无超网络 83.01、只加超网络 82.92、用选择嵌入 83.51，增加网络本身可反退。生成额外状态、派发及真实吞吐仍要测，禁止从小差额反推专家语义或同规模服务优势。

### [SoftQE v1](https://arxiv.org/html/2402.12663v1)

**标准，New #115，[v1 §§2–3/Tables 1–2](https://arxiv.org/html/2402.12663v1#S3.T2)。** 学生吸收扩写后的检索表示，在线不另生成扩写；与原 dual encoder 和在线扩写分支分比。MS MARCO E5 + SoftQE MRR@10 从 40.70 降至 40.30；域外 SciFact 的 DPR 从 51.85 降至 49.81，整体多域均分上涨不替代单域反侧。离线生成、蒸馏训练、索引兼容与召回之后的 reader 质量另验。

### [MVDiffusion++ v1](https://arxiv.org/html/2402.12712v1)

**标准，New #142，[v1 §4、§6/Tables 1–2](https://arxiv.org/html/2402.12712v1#S6.T2)。** 跨视图读信息，训练对子集降低同批负荷；单视图合成、稀疏输入和由其重建分开评价。Table 2 两视图的 NeuS（给真 pose）/本法 Vol. IoU 0.5884/0.7260，十视图则 0.8092/0.8046；条件、对齐和下游重建流程不同，不做等预算因果。保普通物体及峰驻留、跨视图读写与重建全费，不由未输入相机位姿认证几何一致。

### [Diffusion Posterior Sampling v1](https://arxiv.org/html/2402.12727v1)

**深入，New #151，[v1 Theorems 1.4、1.8、1.9](https://arxiv.org/html/2402.12727v1#S1.Thmtheorem8)。** 只采存在性结果：某些 well-modeled 分布可高效无条件采样；在单向函数存在和定理给定的线性观测、噪声及精度条件下，存在后验采样仍超多项式的实例。指数版另要求指数逆向困难，不由一般假设自动获得。计算预算依赖观测和精度；不是所有真实逆问题都难，更不引构造、实现或应用流程。

### [MuLan v1](https://arxiv.org/html/2402.12741v1)

**标准，New #160，[v1 §4/Tables 2–3](https://arxiv.org/html/2402.12741v1#S4.T3)。** 逐物体补结果，反馈可要求重试；同 SD-v1.4、GPT-4 判分，有/无反馈的总体 77.55/60.00%，空间关系 30.61/18.37%，明显弱于对象存在一项。不同指导时段也同时影响结果，判分不是生产可靠性。循环生成、图像反馈、重试和独立人审均另计；只限普通物体。

### [SymBa v1](https://arxiv.org/html/2402.12806v1)

**标准，New #192，[v1 §§3–5/Table 2、§5.2](https://arxiv.org/html/2402.12806v1#S5.T2)。** 搜索器保留子目标与验证，GPT-4 Turbo 提出局部命题。在普通 ProofWriter-dep5，CoT/SymBa 解率 72.3/80.3，GSM8K 则 93.7/63.0。证明核查抽前 30 个正确、非否定查询，不能用其条件正确率代完整题集的可解率；搜索、模型多次调用和核查另计，不取专域或可执行代理。

### [Labelled Sample Break-even v1](https://arxiv.org/html/2402.12819v1)

**标准，New #199，[v1 §§3–4/Fig. 2、App. C/Figs. 5–7](https://arxiv.org/html/2402.12819v1#S4.F2)。** App. C 的 SST-2 对纯提示交叉约 100–500 条，对 LLaMA-2/ChatGPT ICL 为 3000–5500；换成 BoolQ，部分小模型即使见到全量训练数据仍未超过对标。交叉点随参考模型和方差换算，按 macro-F1 判不是按相同算力或成本。标签、迭代、模型适配及推理预算分账，不取任何范围外子域。

### [ASCEND v1](https://arxiv.org/html/2402.12820v1)

**深入，New #200，[v1 §§4–6/Tables III–VI](https://arxiv.org/html/2402.12820v1#S6.T5)。** 电路评面积延时积和近似误差；模型端另比较量化训练、替换 softmax 与感知近似的再训。CIFAR-10/100 的 progressive quant 91.12/67.16，替换近似未适配 89.27/65.36，补训练 90.79/66.18，仍不复原全精度 94.52/73.80。面积、训练费、片上数据搬运不能用分类相近代替；模拟/综合的电路范围不授量产实测或 LLM 净速。

### [PromptKD v1](https://arxiv.org/html/2402.12842v1)

**标准，New #208，[v1 §3/Table 1、§4/Table 2](https://arxiv.org/html/2402.12842v1#S4.T2)。** 软提示改变教师监督目标而非换大教师。120M 的 Dolly ROUGE-L，GKD/PromptKD 24.8/25.6，但 Vicuna 17.7/16.8；均为五 seed 平均。8 张 RTX 3090 的作者比较报 8.48/9.78h，最大 allocated 6.23/13.47GB 而 cached 是另一指标。训练要付教师与学生前向以及生成/调参，不因小学生推理便宜而免蒸馏费。

### [Pre-Instruction-Tuning v1](https://arxiv.org/html/2402.12847v1)

**标准，New #213，[v1 §§3–4/Table 1](https://arxiv.org/html/2402.12847v1#S4.T1)。** 先学从文本提问或作答再继续文本训练；同表比较直接续训再指令微调、混训和 PIT。70B 闭卷 EM 依次 46.4/57.1/62.7，但带文档开卷 78.2 是另一信息预算；QA→文档的另支 54.6 不如混训。顺序与样本构造不总独立、教师制题及各阶段训练全计，不能用所测 QA 表替代跨域知识、真实事实或保留旧能力核验。

### [Backward Lens v1](https://arxiv.org/html/2402.12865v1)

**标准，New #222，[v1 §§3.3–6/Figs. 2、4](https://arxiv.org/html/2402.12865v1#S6.F4)。** 把梯度可因式分解的事实与经词表投影的可解释性分开。Fig. 4 除最后一层外，在受测模型与样本上梯度秩等于输入长度的比例超过 98.5%；这不认证某层独有可归责知识，也不保证小幅向量的词表结果可靠。付原生反传、秩判定和读出费用；不采用编辑步骤、目标选择、样例或复现。

### [RealCompo v1](https://arxiv.org/html/2402.12908v1)

**标准，New #240，[v1 §5.2、Table 1](https://arxiv.org/html/2402.12908v1#S5.SS2)。** 同次生成阶段结合文本与布局分支，多对模型试验说明选择并非任意等效。T2I-CompBench 的 RealCompo/ConPreDiff 空间 0.2496/0.2362、非空间 0.3230/0.3195，表中对标为引述，不当同跑。两个去噪器、布局处理和调试成本仍有，不由无需再训练或较高聚合分保证真实感、泛化或任意组合。

### [ReHAC v1](https://arxiv.org/html/2402.12914v1)

**标准，New #242，[v1 §3、App. A/Table 4](https://arxiv.org/html/2402.12914v1#A1.T4)。** 只看普通离线问答，StrategyQA 模拟人条件，提示参照/本法介入率 9.14/20.47%，任务 reward 61.33/66.00、计费后 reward 59.12/61.12；不是等介入量比较。代理人训练/判分、反馈等待与真实人费用不能互代，不采真实人行为结论、工具、具体控制或自动执行。

### [Visual Style Prompting v1](https://arxiv.org/html/2402.12974v1)

**标准，New #271，[v1 §2.3/Fig. 5、§3.1](https://arxiv.org/html/2402.12974v1#S3.SS1)。** 以同模型交换位置的对照比较风格信号与原内容约束。全程接收参考更可能串入参考内容，过度追求风格相似也可损及文本条件；Fig. 5 的转折点只属该参考/denoiser 与评价代理，不跨架构直接继承。不把混合场景用户投票当无身份物体的专属证据；参考编码、去噪与额外读写仍付费，不采仿冒或人物样例。

### [Code Needs Comments v1](https://arxiv.org/html/2402.13013v1)

**标准，New #287，[v1 §§3–4/Table 5](https://arxiv.org/html/2402.13013v1#S4.T5)，只保普通生成。** 注释的存在、过滤或补写改变训练分布，不是只提高质量。CodeLlama-7B 的原模型/干预后 CP/Remove，HumanEval pass@1 31.10/39.02，MBPP 42.80/43.00；Llama2-7B 的 SP 支在 MBPP pass@5 高于 pass@10，不据不单调格推采样收益。语料来源、教师生成、token 和测试隔离均需单列；不引执行样例、攻击或漏洞。

### [Conversation Retrieval v1](https://arxiv.org/html/2402.13043v1)

**标准，New #302，[v1 §§3–4/Tables 2–3](https://arxiv.org/html/2402.13043v1#S4.T3)。** 摘要帮助构造检索监督，单独学习在对话输入上选择示例；最终 reader 仍负责状态。100 条标注、LLaMA-30B，在 MultiWOZ 2.1 的 GTR-T5/摘要加 GTR-T5/本法 JGA 25.10/26.06/27.35；7B 另表 rerank 19.33→19.86，误差不代显著性。训练时制摘要、索引、打分及读出均计，不由 JGA 认证单个事实或净费用。

### [StableKE v1](https://arxiv.org/html/2402.13048v1)

**标准，New #304，[v1 §5/Table 1 与 §5.3 聚合](https://arxiv.org/html/2402.13048v1#S5.T1)。** 只采用有限受控干预的回归量尺，不采用操作。Table 1 同材料两个分支 StableKE/其 LoRA 支的单跳准确率 89.40/89.10 而释义为 83.80/49.50、MMLU 42.49/40.48，说明命中率不能代异写与通用回归。连续与成批的受测方向不等一切模型稳定，维护资产、隔离数据和人工/自动回归另付，不用该表批准改真实知识。

### [Slot-VLM v1](https://arxiv.org/html/2402.13088v1)

**标准，New #320，[v1 §§3–4/Table 2](https://arxiv.org/html/2402.13088v1#S4.T2)。** 慢、快支路的采样和 slot 交付不同。域内慢 Slot/快 Slot/双 Slot 42.4/43.1/48.8，但双 Q-Former 21.9，不能将两条输入路线本身当收益；MSVD-QA 完整 74.9，只是另一个读出人口。抽帧、编码、slot 交互以及 LLM 读入成本都在，不用少视觉 token 代全链净省。

### [ELAD v1](https://arxiv.org/html/2402.13098v1)

**标准，New #326，[v1 §§5–6/Table 2](https://arxiv.org/html/2402.13098v1#S6.T2)。** 多路输出的一致性提供选样代理，教师再修订监督。普通 GSM8K 完整/去选样/去教师修订 32.72/30.31/30.01；两个消融不代表独立相加。采多路、外部教师与检查解释费另算，标签人数相同不等算力相同；答案一致也不变成逐步真值。

### [Restart-Incremental Transformers v1](https://arxiv.org/html/2402.13113v1)

**标准，New #332，[v1 §§3–5/Table 2](https://arxiv.org/html/2402.13113v1#S5.T2)。** 逐步扩展前缀并重跑现有 encoder/parser，再比较分布变化与解析输出修订。同 Biaffine 在 MVRR，arc 的 stimulus/baseline MCC 0.86/0.93，label 是 0.71/0.84；正相关不等于新上下文每次修对，baseline 也能更高。重算费和可修输出契约均是额外条件，不能泛化到自回归全部模型，更不是复用 cache 无效的证明。

### [TreeEval v1](https://arxiv.org/html/2402.13125v1)

**标准，New #339，[v1 §§3–4/Table 2](https://arxiv.org/html/2402.13125v1#S4.T2)。** 树状自适应选题与停止条件一同改变队列。Table 2 原法/替换搜索平均 45.1/149.4 题，与固定评测的 Spearman 0.83/0.37、Kendall 0.73/0.33；少题不是因果结论，生成、选题、评分和复跑稳定性均要付费。与固定榜相关既不能证明题目污染，也不能证明方法抗污染或跨模型公平。

### [Hidden Space of Language Adapters v1](https://arxiv.org/html/2402.13137v1)

**标准，New #345，[v1 §§3–4/Figs. 1、3](https://arxiv.org/html/2402.13137v1#S4.F3)。** 在受测冻结骨干的 top-10 直接投影中，目标语词在最后两层增多；德语有少量预训练数据时中层读数已变。去部分 adapter 组可以小退或无明显劣化，末层组的反侧更明显；Fig. 3 把 PPL 升幅截顶在 100，不可当实际最大。词表投影不等内部语言或独立空间；省层需同任务、同骨干和运行实测。

### [Neural Network Diffusion v1](https://arxiv.org/html/2402.13144v1)

**标准，New #348，[v1 §3/Table 2](https://arxiv.org/html/2402.13144v1#S3.T2)。** 需要已有训练或适配的模型、固定大部分权重，用检查点中的参数子集训练 autoencoder 与 latent diffusion；默认原轨迹的 200 个 checkpoint 不是 200 次独立训练。表中默认生成参数的最好/均值 76.9/72.4，原模型 76.7/76.6；峰值略优不代平均。前置原模型训练、轨迹保存、另训生成器及候选筛选全付费；不承诺无原权重或任意架构生成。

### [OLViT v1](https://arxiv.org/html/2402.13146v1)

**标准，New #350，[v1 §§3–5/Table 3](https://arxiv.org/html/2402.13146v1#S5.T3)。** 物体状态与先前话轮共指各自维护后再做联合对话读出；Table 3 无两支/仅语言/双支的 DVD Acc. 44.11/54.94/55.39，SIMMC 对应 BLEU-4 21.50/26.30/26.40。语言分支还带进历史条件，单个表不能分离信息和机制效应；缓存、跨轮状态管理、选择预算与读取费用另计，不把 BLEU 或答对等同长期真实跟踪。

### [TofuEval v1](https://arxiv.org/html/2402.13249v1)

**标准，New #398，[v1 §§3–5/Table 3](https://arxiv.org/html/2402.13249v1#S5.T3)，不纳隐私实例。** 删除 23 个非摘要后保 1479 摘要、3966 句，按文档而非句子分训练外开发/测试。MediaSum 主主题句级 BAcc：AlignScore 69.2、GPT-4 64.9；边缘主题为 76.2/80.2，方向反转。LLM 的摘要级分由句标签聚合，更不能将其等同直接给全文判分。独立标注、主题采样、重复调用与真正来源核验计费。

### [CounterCurate v1](https://arxiv.org/html/2402.13254v1)

**标准，New #403，[v1 §§3–4/Tables 1、4–5](https://arxiv.org/html/2402.13254v1#S4.T4)。** 只取普通物体关系的训练/读出对照：Flickr30k-Positions 表中两种对照均给且不分组/分组，左右 69.99/75.88、上下 91.24/91.52。两轴收益量级不同；仅是表的任务聚合，不作身份或个体子群结论。训练合成素材与人工标注测试不可混，CLIP 打分与 LLaVA 回答另验；合成、过滤、人工核查和通用检索回归均计。

## 5. 缺口与下一步

- 没有已知可执行的待办。已核[版本差分](../_sources/daily-20240222/DISCOVERY.md#replace-后续边界与撤回)、[原类 Cross 归窗](../_sources/daily-20240222/DISCOVERY.md#cross-原分类与归窗补检)及[六组实现变更](../_sources/daily-20240222/DISCOVERY.md#llamacpp-当窗实际触发)，没有可以重复计入或当作运行验证的事件。
- **本窗终态保留项**不支持正面证据、Books 或无遗漏断言。[机构来源与复开条件](../_sources/daily-20240222/DISCOVERY.md#来源收口与独核交接)按 §2 逐项使用。Meta 水印训练溯源只在取得可证明当窗公开的同稿全文或独立实质披露后定点重开；Seed 只在补回未返回的对象或出现具名同期原件后重开；混元等待明确恢复授权。
- CoT #227 不作首发，仅以当窗前最近的精确正文和可定位的本窗实质增量重开。R668 的 Table 11 标题与重复的 Dolly 表身不符，只等作者更正或可追溯到确版的运行原件；不采用该表，也不阻断 Table 10。
- 窗外：OpenAI 事故根因说明次日才公开，只归实际日期，不作为本窗的机制证据或待办。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

独立读原榜三栏至 #748，复算来源日、Seed 实返 47/52、llama.cpp 官方历史 35 条切片中 13 条落窗；机构实见记录与未覆盖历史目录分开。复用[首批](../_sources/daily-20240222/INDEPENDENT_FIRST.md)与[第二批](../_sources/daily-20240222/INDEPENDENT_ADMISSION_SECOND.md)准入，在绑定版本的关键方法、对照和反证处校验 §3–4，覆盖 70 家族及六组补丁，包含同一 Gemma 家族的第二事件。SelectLLM 只采用 Dolly 的 Table 10，不从重复表身推另有测试；FedMeZO 只更正联邦基线，不把显存旧数当新实测。最后 33 个 New 保留小样本交叉点的对标差异、后验采样的存在性假设及 TofuEval 主/边缘主题的方向反转。

具名排除核 R639 的指定撤回版、N264 的防御性代理评价局限，以及 R730/R740/R741 的父子版关键方法和对照；ULD 的数据集段落在 v2 拆成小节，原字段已见 v1。普通排除抽核 arXiv N13/N22/N157/N273/N331 与 C444/C448/C454 八条，覆盖博弈、综述、专用适配、榜单、信号估计和经典排队；另核 OpenAI 当窗状态与窗外技术归因、llama.cpp 的配套与代表维护提交。未逐条复读原榜余项或全文附件。Books 维持 14 项已有覆盖、56 项仅报告；无书稿写入需复核。外部保留不计完整覆盖。V3 格式检查与语义结论分开。
