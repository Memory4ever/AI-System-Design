# Daily Research — 2024-01-09

**规范：** V3
**窗口：** 2024-01-08 ～ 2024-01-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T19:00:21+08:00

## 1. 结论

01-08 的 arXiv 常规原榜有 413 个唯一榜条（218 New、29 Cross、166 Replace），不是候选数。20 个候选家族包括 12 篇 v1、5 个工程家族和 3 项具名修订；9 项标准、11 项深入均经[独立证据复核](../_sources/daily-20240109/INDEPENDENT_EVIDENCE.md)。两处 Books 整合已[写后复核](../_sources/daily-20240109/INDEPENDENT_BOOKS_POST.md)：活跃请求的远端 KV 原地计算及视觉密集读出前的特征去噪。前者不等于 Self-Extend 的逻辑位置重映射，后者分割改善与个别深度反退可同时成立。早期权重不重复计，未恢复的同期机构档案留于 §5，不作无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,441 个有效日期，窗内仅 [OpenAI and journalism](https://openai.com/index/openai-and-journalism/) | 已检查 | 该文是政策与合作说明，不当作预测能力或已部署防御的验证；范围仅所见 RSS |
| SRC-ANTHROPIC | [Research 01-19 近档](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)实见 12-07/01-14 目录日期，Research/News 精确 CDX 至 01-16 未回所需日级原件 | 受阻 | 后窗可见目录不代本窗技术索引；需要可定日的日级条目或具名公开稿 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2024/01/) 命中 [01-08 UX/Responsible AI](https://research.google/blog/responsible-ai-at-google-research-user-experience-team/)；[DeepMind 正式出版目录 p7](https://deepmind.google/research/publications/page/7/) 有 01-04/01-10 邻接 | 受阻 | UX 条目非独立技术对照；普通 Google Research Pubs 仍缺日级原档 |
| SRC-META-AI | [Engineering 月档](https://engineering.fb.com/2024/01/)最近后项 01-11；[FAIR 01-02 近档](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)不覆盖本窗 | 受阻 | 需要当窗 FAIR 日级清单或具名公开稿 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 44 个有效日期，窗内 0；主线当窗 [#922](https://github.com/QwenLM/Qwen/pull/922) 已证公开合入，Qwen-VL master 当窗为空 | 已检查 | #922 补充准入已通过；只证静态配置，不证镜像历史推送、加载成功或性能 |
| SRC-DEEPSEEK | [LLM 主线切片](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-01-07&until=2024-01-09) 4 条、当窗 [#27](https://github.com/deepseek-ai/DeepSeek-LLM/pull/27) 仅换报告引用；MoE 具名主线为空 | 受阻 | N216 官榜与早权重分开；两仓不代机构索引。同核心前稿若有可定日原件再比较 |
| SRC-MOONSHOT | [旧站 01-18 近档](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)为 2,287 字节前端壳，精确 CDX 至 01-16 无同窗原档 | 受阻 | 需要历史技术目录或具名官方正文，不以产品壳断言零发布 |
| SRC-TENCENT-HUNYUAN | 按授权保持暂停，未访问 | 受阻 | 用户明确恢复后才检查 |
| SRC-ZAI | [ChatGLM3 主线](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-07&until=2024-01-09) 5 条跨窗、当窗 0、无续页；[Research 页 2](https://www.zhipuai.cn/zh/research?page=2)明示末页且日期晚于窗口 | 受阻 | 需要同窗已公开研究目录或具名稿 |
| SRC-BYTEDANCE-SEED | [官方接口双 locale](../_sources/daily-20240109/DISCOVERY.md#机构切片补核)到协议末页，可见本窗 0 | 受阻 | 实体数与 total 不符；缺同窗官方实体或可定日原文，不以 0 证明目录覆盖 |
| SRC-BAIDU-ERNIE | [01-06 旧站](https://web.archive.org/web/20240106072353id_/https://yiyan.baidu.com/)为 1,812 字节 JS 壳；ERNIE develop 真分支切片为 0、无下一页 | 受阻 | 主线与产品壳均不代当期研发目录 |
| SRC-XIAOMI-MIMO | [MiMo 公开项目](https://github.com/XiaomiMiMo/MiMo)不属于 2024 年当期技术线 | 不适用 | 仅该指定技术来源 |
| SRC-MINIMAX | [01-12 旧域近档](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)为 379 字节占位页，精确 CDX 至 01-16 未给本窗内容 | 受阻 | 需同窗可定日技术目录或具名原文 |
| SRC-ARXIV | [常规原榜与作者交接](../_sources/daily-20240109/DISCOVERY.md#作者接续与首批交接)，至第 413 条；12 个 New、具名初排、[6 个 Replace 版本差分](../_sources/daily-20240109/DISCOVERY.md#具名修订补核) | 已检查 | 12 个 New 与 3 个具名更新已独立准入；只承诺此原榜和已具名版本差分，不宣称所有交叉/修订逐篇审阅 |
| 表外：[llama.cpp](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-07&until=2024-01-09) | 主线 27 条、北京窗 8 条，取得 5 项合入的 Merge 时刻和精确补丁 | 已检查 | 4 个家族已独立准入；余两项文档与 #4822 包装变更为范围边界，未执行测试 |

## 3. 候选与判断

以下 20 项均有[独立证据与处置回执](../_sources/daily-20240109/INDEPENDENT_EVIDENCE.md)。重要修订不重复评分。两项已整合并独立写后通过，其余仅报告。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Compressed 3D Gaussian Splatting v1](https://arxiv.org/abs/2401.02436v1) | 2024-01-08 | 敏感度感知码本与训练联动表示交付；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch23 的码流与消费者分账在本稿保留静态场景实例，未建立通用视觉部署边界 |
| [Adapting VLMs with Text Descriptions v1](https://arxiv.org/abs/2401.02460v1) | 2024-01-08 | 类级文字袋进入训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同域未见类对照，不将描述袋写成通用跨域接口 |
| [CoCoT v1](https://arxiv.org/abs/2401.02582v1) | 2024-01-08 | 多图比较与来源匹配分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：提示与评测预算未匹配，不提升为多图溯源机制 |
| [Hierarchical Diffuser v1](https://arxiv.org/abs/2401.02644v1) | 2024-01-08 | 不同时间粒度分配子目标与轨迹预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部仿真控制路径，无物理执行的新边界 |
| [Infinite-LLM v1](https://arxiv.org/abs/2401.02669v1) | 2024-01-08 | 分段 attention 及跨实例 KV 放置；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45 分布式状态对象](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从进程私有缓存到可寻址的分布式状态对象)，活跃 KV 原地计算与归并；[POST 通过](../_sources/daily-20240109/INDEPENDENT_BOOKS_POST.md) |
| [Progressive SDXL Distillation v1](https://arxiv.org/abs/2401.02677v1) | 2024-01-08 | 仅审技术报告，渐进裁 U-Net 与中间损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：报告对照未分离删块、层损失与训练预算，不重报旧制品 |
| [PESC v1](https://arxiv.org/abs/2401.02731v1) | 2024-01-08 | Adapter 分化冻结专家并学习路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结与激活是不同账，未隔离专化贡献或验证通信 |
| [Object-Centric Instruction Augmentation v1](https://arxiv.org/abs/2401.02814v1) | 2024-01-08 | 对象位置与外部特征分别条件化常规操作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控消融不扩为对象落地或可达性保证 |
| [ASR Word Confusion Networks v1](https://arxiv.org/abs/2401.02921v1) | 2024-01-08 | 同解码器的词候选传入语言理解；2 + 2 + 2 = 6 | 标准完成 | 仅报告：消费端强依赖模型并有反退，未获成本边界 |
| [ADMM Weight Update for Pruned LLMs v1](https://arxiv.org/abs/2401.02938v1) | 2024-01-08 | 分开层级重构与外层选掩码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定掩码局部优化，不更新训练或部署的通用决策 |
| [DeepSeek LLM v1](https://arxiv.org/abs/2401.02954v1) | 2024-01-08 | 仅审技术报告的规模拟合与后训练；3 + 2 + 3 = 8 | 深入完成 | 仅报告：Ch7 已要求受控 IsoFLOP 与长度、训练人口共同验；本稿保留 FLOPs/token 定义和语料依赖实证，不改通式 |
| [Denoising Vision Transformers v1](https://arxiv.org/abs/2401.02957v1) | 2024-01-08 | 跨视角识别位置伪影并蒸馏去噪器；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION`，[Ch23 网格读出与直接像素接口](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#网格读出与直接像素接口)，离线教师与冻结骨干后的在线去噪；[POST 通过](../_sources/daily-20240109/INDEPENDENT_BOOKS_POST.md) |
| [llama.cpp #4809 CUDA 转换纠错](https://github.com/ggml-org/llama.cpp/commit/d5a410e8556191672465f7ff58682ea2474038b0.patch) | 2024-01-08 | 修正转换分派与浮点取行索引；2 + 2 + 2 = 6（纠错，深入） | 深入完成 | 仅报告：版本维护与防御性边界，不扩展为 CUDA 通则 |
| [llama.cpp #4812 KV offload 测量配置](https://github.com/ggml-org/llama.cpp/commit/226460cc0d5b185bc6685fb76f418fd9418d7add.patch) | 2024-01-08 | KQV offload 独立配置并输出；2 + 2 + 1 = 5 | 标准完成 | 仅报告：新增历史 benchmark 旋钮，不改 runtime 放置机制 |
| [llama.cpp #4815 Self-Extend 实现](https://github.com/ggml-org/llama.cpp/commit/52531fdff88764282c1b233174721aab8347252d.patch) | 2024-01-08 | 联同 #3856 重映射缓存顺序位置；3 + 2 + 2 = 7 | 深入完成 | 仅报告：确版 CLI 与位置 API 的历史实现例，不以合成诊断改 [Ch13 位置编码](../../../../books/part-02-model/13-position-encoding.md#rope把位置变成旋转)或 Ch45 的物理 KV 选择 |
| [llama.cpp #4773 IQ2_XXS](https://github.com/ggml-org/llama.cpp/commit/dd5ae06405c5565b99889bdb3f168f4351252cfb.patch) | 2024-01-08 | 低比特块格式落实到后端分派；3 + 2 + 2 = 7 | 深入完成 | 仅报告：确版块账与后端能力不等同，作为 [Ch49 低比特表示与 kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)分账的历史例证 |
| [DDPO v3 → v4](https://arxiv.org/html/2305.13301v4) | 2024-01-08 | R295：新增比较与过优化反侧，重要修订，不重复评分 | 深入完成 | 仅报告：局部奖励对照与成本口径，不作通用采样/后训练选择 |
| [FlashDecoding++ v3 → v4](https://arxiv.org/html/2311.01282v4) | 2024-01-08 | R354：基线对应与数值更正，重要修订，不重复评分 | 深入完成 | 仅报告：修源内读数，无新 kernel 或新 owner |
| [KwaiAgents v1 → v2](https://arxiv.org/html/2312.04889v2) | 2024-01-08 | R372：评价公式方向与上限纠正，重要修订，不重复评分 | 深入完成 | 仅报告：保留评价印式差额，不得回填实验 |
| [Qwen #922](https://github.com/QwenLM/Qwen/pull/922) | 2024-01-08 | 加载和分片配置兼容纠错；2 + 2 + 1 = 5（纠错，深入） | 深入完成 | 仅报告：Ch39 分片装载的旧版本实例，不把该限制写作 ZeRO-3 通则 |

## 4. 证据与知识整合

本段为 20 个家族的作者证据，采用具名确版；工程条目是静态补丁审阅，不是本地复现。[作者交接](../_sources/daily-20240109/DISCOVERY.md#作者接续与首批交接)保留原榜、排除及合入时钟；[独立证据回执](../_sources/daily-20240109/INDEPENDENT_EVIDENCE.md)覆盖全部 20 项和具名排除，[Books POST](../_sources/daily-20240109/INDEPENDENT_BOOKS_POST.md)只确认实际写入的两段。

### [Compressed 3D Gaussian Splatting v1](https://arxiv.org/abs/2401.02436v1)

N14。[v1 §§4–5](https://arxiv.org/html/2401.02436v1#S4)按敏感度分配方向颜色和形状码本，联合微调量化表示，随后 Morton 重排和熵编码压文件；文件解包不等于运行时每个 splat 的码本访问。[§6 表 3](https://arxiv.org/html/2401.02436v1#S6.T3)在 Garden：原表示 1379.99 MB、27.179 dB，颜色与形状量化后 164.15 MB、25.781 dB，加 QAT 后 86.69 MB、26.746 dB；熵编码与顺序调整再到 46.57 MB、同 26.746 dB，LPIPS 从原 .115 到 .144。约 29.6× 是文件比，不是同画质显存、传输时延或服务吞吐。

[§6 表 2](https://arxiv.org/html/2401.02436v1#S6.T2)在 Bicycle、1080p 训练视图、RTX A5000，原实现 93 FPS，作者 renderer 用原表示 215 FPS、用压缩表示 321 FPS；后两数才是同 renderer 的对照。压缩与微调是每场景额外离线费用，码本读取和渲染器仍要部署；原 renderer 未在全部后端提供同口径基线。保留原表示作为质量不足或 renderer 不支持时的回退。

### [Adapting VLMs with Text Descriptions v1](https://arxiv.org/abs/2401.02460v1)

N26。[v1 §§3–5、表 1/3](https://arxiv.org/html/2401.02460v1#S3.T1)以类级描述袋作视觉训练监督，不把袋中每句话当作每张图的可见真值。CLIP ViT-B/32 在 CUB 未见类的准确率：原 CLIP 50.54、只于测试加属性 50.71、用类名文本微调 50.89、描述袋微调 53.36。表 3 的同域 CUB 单用栖息地 53.69，高于单用外观 53.36；不是排除地理先验的证明。类名、生成描述、域内图像微调及推断模板均是成本；未见类不是未见域，结果不证明生成属性都真实可见。

### [CoCoT v1](https://arxiv.org/abs/2401.02582v1)

N59。[v1 §4.1–4.3 表 1–3](https://arxiv.org/html/2401.02582v1#S4.T1)在回答前提示比较相似和差异；图对图和图文匹配单独测。GPT-4V 在 Raven-50 从 30.00% 到 45.00%，Winoground 要两边均正确的 Group 从 37.75% 到 44.50%；Gemini 在 Factify-V 的 CoCoT 77.80% 低于 CCoT 80.20%。图文双向命中比总分更接近来源绑定，但不验证模型逐句援引的证据；默认解码、输出长度与对照提示不同，无等 token 成本下的来源错误归因。单图或需要逐条出处时保留独立来源记录和验证。

### [Hierarchical Diffuser v1](https://arxiv.org/abs/2401.02644v1)

N86。[v1 §§3、4.1/4.3 与 App. A.2–A.4](https://arxiv.org/html/2401.02644v1#S4)在普通仿真中先用稀疏时间点定规划，再条件生成稠密轨迹。[Table 3 的模型变体消融](https://arxiv.org/html/2401.02644v1#S4.T4)给出 Maze2D 平均归一化分数：平坦 Diffuser 119.5、仅稀疏层 SD 133.4、两层 HD 139.9；这些不是成功率。[Table 1](https://arxiv.org/html/2401.02644v1#S4.T1)是长规划实验，表注的 100 个规划 seeds 只对应作者 HD，不移用为三路消融的重复数。附录的子采样消融过稀会退，单 RTX 8000 的制备及每完整 plan 时间对比允许略不同 horizon。Maze2D 为开环，其他普通仿真控制才用闭环；不以此估计实机重规划等待、场外成功或安全。

### [Infinite-LLM v1](https://arxiv.org/abs/2401.02669v1)

N104。[v1 §§4.2–4.6](https://arxiv.org/html/2401.02669v1#S4)把 KV 交给 rBlock 承载：每段独立计算局部最大值、指数和与 value 加权和，按全局最大值重标定后归一化；在段齐全、同一 query/掩码且未量化改变输入的条件下等价于整段 softmax，不声称浮点逐位相同。gManager 按上报做协调整体放置，rManager 管本地 block；decode 可令远端持有 KV 的算力处理 query 并返回局部统计量，不必每步拉回整片历史。仍要写入新增 KV、保当前 KV 归属、传结果并等待最慢段；CPU 是托管容量的一部分，不据此断言 CPU 执行同一 attention。

[§6.1–6.2、图 8](https://arxiv.org/html/2401.02669v1#S6.F8.fig1)为 4 节点共 32 张 A100 80GB，§5 的跨实例 GPU 通信用 NCCL/RDMA。LLaMA2-7B 以 2/16/32 GPU 报到 200k/1200k/1900k，这和等请求量吞吐不同。18 组各 1000 请求，长请求占 1%/10%/30% 时，论文对所测基线的吞吐倍数分别为 1.4–2.4/1.1–1.4/1.03–1.3；vLLM-v1 按相同每实例 GPU 数分配，v2 给单实例更多 GPU 以达同级上下文，不能交换分母。[§6.5 图 11–12](https://arxiv.org/html/2401.02669v1#S6.SS5)两实例八张 A100 的分解对比 TP8 attention 有 5–10% 附加延迟；返回局部量不是免费链路。上述倍率没有可移植的精度/量化、固定并发或生产 SLO 合同（Not Disclosed）。§6.3 用 S3 冷恢复作参照也不代任意优化迁移；长尾拥挤、链路慢或远端算力不足时仍保留本地或其它分片布局。

**Books 已整合。** `INFER-KV-CACHE` [Ch45「从进程私有缓存到可寻址的分布式状态对象」](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从进程私有缓存到可寻址的分布式状态对象)在迁移成本之后、共享 prefix 副本之前，补上活跃请求发送 query 到 KV 驻留处、归并完整局部统计量的执行选择。保留身份约束、慢段等待与回退，不收入历史吞吐倍数。实际写入和相邻段落经[独立 POST](../_sources/daily-20240109/INDEPENDENT_BOOKS_POST.md)通过。

### [Progressive SDXL Distillation v1](https://arxiv.org/abs/2401.02677v1)

N108，只取[报告 §§3–5](https://arxiv.org/html/2401.02677v1#S3)：裁 U-Net 块后用教师中间特征和输出损失约束学生；SSD 与 Vega 的训练分别为 251k/540k steps、有效 batch 32/128，不能作受控删块消融。表 1 同 A100、1024²、25 步 DDPM、guidance 9、batch 1 的 SDXL/SSD/Vega 为 3.135/2.169/1.616 秒。表 2 的 SSD 对 SDXL 是 1000 对盲评，选 SSD 528 对、选 SDXL 472 对，不是 Vega 或显著性证明；训练、教师前向、步数和部署路径分别记账。[SSD-1B](https://huggingface.co/segmind/SSD-1B/tree/b6bb0305ca30e708dbc53642acf09eaa5ee6496f)和 [Vega](https://huggingface.co/segmind/Segmind-Vega/tree/2d1bd507f4a4c9a54091b21c13b4896e08d2429f)的旧权重与 card 不重计。

### [PESC v1](https://arxiv.org/abs/2401.02731v1)

N134。[v1 §§3.1–3.3](https://arxiv.org/html/2401.02731v1#S3)从同一 FFN 建专家，冻结原权重、训各自 adapter 与随机初始化的 top-2 router，并用负载平衡损失；其余权重用 QLoRA 适配。论文[表 2](https://arxiv.org/html/2401.02731v1#S4.T2)同源 Camel-34B 到 Camelidae-8×34B 报参数 34B→39B、汇总 58.0→59.3；表 1 HellaSwag 10-shot 的 85.3% 低于 Mixtral-Instruct 86.5%。不能隔离 adapter 分化、路由和后训配方；论文表中参数不等训练时可调参数或同时激活参数，也无部署峰值和跨设备 all-to-all 的受控比较。

### [Object-Centric Instruction Augmentation v1](https://arxiv.org/abs/2401.02814v1)

N164。[v1 §§3–4、表 I/II](https://arxiv.org/html/2401.02814v1#S4)把对象位置条件与可复用的外部视觉特征分别交给策略。普通 Franka Kitchen 仿真五任务、每任务两视角、10 示范的平均成功率：完整 61.7%，去绝对位置 54.2%，去相对位置 49.6%，去可复用特征 53.9%。消融不证明位置生成本身可靠，也不等量替换所有表示；外部感知、特征融合和示范训练均付费。受控实物验证与这些表不共分母，不据其认证开放场景或闭环实时性。

### [ASR Word Confusion Networks v1](https://arxiv.org/abs/2401.02921v1)

N204。[v1 §§2–5](https://arxiv.org/html/2401.02921v1#S2)将同 ASR lattice 对齐成逐槽词候选，做 posterior 过滤，序列化为文字让下游语言模型读，不改语音编码器。NMSQA one-shot [表 3](https://arxiv.org/html/2401.02921v1#S3.T3)，GPT-3.5 的 1-best 与阈值 .3 竖线候选 F1/EM 为 70.2/43.0 与 70.5/44.7；BLOOMZ-3B EM 反从 27.1 到 24.3。表 6 中正确转写仍可能被多余候选干扰；口语问答用真值文本 passage，ATIS 意图分类另验。额外候选增输入长度，未据 EM 换算 token/时延收益；低噪声或较弱消费者可保留 1-best。

### [ADMM Weight Update for Pruned LLMs v1](https://arxiv.org/abs/2401.02938v1)

N209。[v1 §2](https://arxiv.org/html/2401.02938v1#S2)在固定输入和零掩码下分离输出重构与稀疏约束，ADMM 交替连续解和投影；外层重新选掩码不继承固定子问题的最优性。§3 在 128 条 C4 校准样本、两块 RTX 5000 的环境逐层处理；[表 1](https://arxiv.org/html/2401.02938v1#S3.T1) LLaMA-7B 2:4 的 WikiText PPL 是 SparseGPT 11.00、固定 Wanda mask 的 ADMM1 10.38、迭代掩码 9.90；80% 时 ADMM1 202.04 反差于 SparseGPT 154.75。矩阵逆和外层迭代仍收费，层重构的收敛速度不是总剪枝耗时，PPL 不是实际稀疏 kernel 加速。

### [DeepSeek LLM v1](https://arxiv.org/abs/2401.02954v1)

N216 只审技术报告。[§3.2、图 4 和 App. A.2](https://arxiv.org/html/2401.02954v1#S3.SS2)把模型轴定义为非 embedding 的 FLOPs/token（计 attention 运算，不含词表计算），预算近似 `C = M D`，8 档 IsoFLOP（10^17 到 3×10^20）、每档约十组模型/数据分配，主拟合用与训练同类分布的 100M token 独立验证集，损失口径为 bits-per-byte。[§3.3 表 4](https://arxiv.org/html/2401.02954v1#S3.T4)初期语料、当前语料、OpenWebText2 的模型轴拟合指数是 .450/.524/.578，token 指数是 .550/.476/.422；不能把三语料的验证人口视为相同，也不证明某一个“质量”属性独立致因。不是参数量指数或任务成功预测；扫预算及配方各自费算，换 tokenizer、长度或语料后应在目标分布重拟合并留出验证。

[App. A.5 表 17](https://arxiv.org/html/2401.02954v1#A1.T17)的 67B Chat DPO 对照中 GSM8K 84.1→85.2、MATH 32.6→30.2、HumanEval 73.8→71.3，不与另一 SFT 干预或不同 shot 的主表合并。[67B base 旧制品与 card](https://huggingface.co/deepseek-ai/deepseek-llm-67b-base/tree/6935cd600a1221b13d40b6228c937377802d9)早已列规模和数据量；当窗 [#27](https://github.com/deepseek-ai/DeepSeek-LLM/commit/867e0f68ec9c035482105f831432aca1c2dd1717.patch)只更新引用，不是新权重。

### [Denoising Vision Transformers v1](https://arxiv.org/abs/2401.02957v1)

N218。[v1 §4.1–4.2、图 2](https://arxiv.org/html/2401.02957v1#S4)将不同裁剪/变换映回同一原图坐标，拟合共享连续语义场、仅依网格位置的项和逐视图残差，再用逐图拟合出的语义特征监督接在冻结 backbone 输出后的单个 Transformer block。无位置编码和纯位置输入是论文诊断，不证明所有骨干伪影均由同一原因导致。离线逐图优化可摊入教师制备，在线仍多一个 block，并不要求重训原 backbone。

[§5 表 2/4](https://arxiv.org/html/2401.02957v1#S5.T2) DeiT-III 在 ADE20K 32.73→36.57 mIoU，但 NYUd 的 RMSE .5880→.5891，MAE 骨干也有深度反退。DINOv2 的 VOC 对照中原特征 83.60、1×1 82.15、带位置单 block 84.84、不带位置 84.81；不能把成功完全归给学生位置编码，或认定 register 与去噪是同一机制。保留原特征/专用 head 作为密集任务或增加前向不划算时的回退。

**Books 已整合。** `MULTIMODAL-REPRESENTATION` [Ch23「网格读出与直接像素接口」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#网格读出与直接像素接口)在首段上采样边界之后、双时点变化检测之前，补上离线多视图教师和冻结主干后的单 block 去噪器，区分特征伪影与读出网格不足，并保留 DeiT-III 分割升、深度 RMSE 反退及读出复验的成本。实际写入和相邻段落经[独立 POST](../_sources/daily-20240109/INDEPENDENT_BOOKS_POST.md)通过。

### [llama.cpp #4809 CUDA 转换纠错](https://github.com/ggml-org/llama.cpp/commit/d5a410e8556191672465f7ff58682ea2474038b0.patch)

确版补丁 `ggml-cuda.cu` 中，f32↔f16 的非量化路径不再走成对反量化模板，独立单值转换有元素边界判断；保留成对消费的量化路径并统一其工作量与行收集索引单位。此次是静态正确性检查：应分别覆盖受支持形状、尾部、类型和分派，且先验证等值再测吞吐。没有运行数据、不提供可触发输入，不把修改签成所有 CUDA 读取已正确或已加速。

### [llama.cpp #4812 KV offload 测量配置](https://github.com/ggml-org/llama.cpp/commit/226460cc0d5b185bc6685fb76f418fd9418d7add.patch)

确版 `examples/llama-bench/llama-bench.cpp` 新增 `-nkvo/--no-kv-offload` 的布尔列表及默认 false，推理 context 用其取反赋 `offload_kqv`；分别进入两类 benchmark 配置与结构化结果，表格显示非默认或扫值的维度。它独立于 `n_gpu_layers`，关闭 GPU offload 不等于关 KV；同模型、精度、batch、prompt/generation 长度与 GPU 层数仍须固定，补丁没有跑分。

### [llama.cpp #4815 Self-Extend 实现](https://github.com/ggml-org/llama.cpp/commit/52531fdff88764282c1b233174721aab8347252d.patch)

[同日 #3856](https://github.com/ggml-org/llama.cpp/commit/b0034d93ce2949ce7d9c098ca02e56f66cd484e2.patch)在 `llama.cpp` 新增位置除法：按序列和位置范围筛现有 cell，更新逻辑 position 与差量，设 `has_shift` 供后续位置处理；不像删除 cell 那样释放空间。其合成检回示例不等长文质量。#4815 的 `examples/main/main.cpp` 把 `ga_n==1` 的丢弃/移动与分组分支分开，后者 shift/div/shift 更新序列位置和逻辑计数，窗口宽度须能被分组数整除。逻辑位置收缩不能减少同一实际 token 占的 KV 字节；还要承担位置处理、碰撞或质量变化评估。确版只收此 CLI/诊断边界，不把后续 CLI 修正算回本窗。

### [llama.cpp #4773 IQ2_XXS](https://github.com/ggml-org/llama.cpp/commit/dd5ae06405c5565b99889bdb3f168f4351252cfb.patch)

确版 `ggml-quants.h` 的 256 元素块以 FP16 标度加 32 个 16-bit 编码值存 66 字节，即 2.0625 bit/weight；GGML 类型号 16 与 llama 模型 ftype 19 不是同一枚举，且模型有未用此格式的张量。CPU type traits 接反量化与 Q8_K dot；CUDA 接反量化和 Q8_1 向量点积，Metal 有 IQ2_XXS 行读取及满足条件的乘法分派，不能从 case 存在外推任意形状/编译选项。布局、码表、反量化、回退和非量化权重一并计费；没有对照模型大小、质量或设备吞吐的运行证据。

### [DDPO v3 → v4](https://arxiv.org/html/2305.13301v4)

R295。[v3](https://arxiv.org/html/2305.13301v3) 到 v4 [附录 B/表 1](https://arxiv.org/html/2305.13301v4#A1.T1)与[附录 C/图 8](https://arxiv.org/html/2305.13301v4#A3.F8)只收新增对照。表 1 同一指定提示各 50 个样本，LAION aesthetic 指导为 6.14±.05、DDPO IS 在 20k reward queries 为 6.63±.03（均值±标准误）；前者在推断时付梯度指导成本，后者训练时优化模型，不是等成本重跑。DPOK 只从原论文取 20k 处的单点，不能比较完整学习曲线；换奖励评价、延长优化后的过优化反例不被高代理分消除。不从一组偏好分推出分布质量或部署成本净胜。

### [FlashDecoding++ v3 → v4](https://arxiv.org/html/2311.01282v4)

R354。[v3 §6](https://arxiv.org/html/2311.01282v3#S6) 对 [v4 §6.1–6.2、图 12/13](https://arxiv.org/html/2311.01282v4#S6)：AMD 两张卡在各自 decode 负载点相对 Hugging Face 的最大倍数，RX7900XTX 2.08×→2.27×、MI210 2.18×→3.93×。NVIDIA decode 对 OpenPPL 的跨受测配置平均 1.34×→1.24×，A100 对 FlashDecoding 的括注 1.37× 没变。试验覆盖 Llama2、OPT、ChatGLM2 的若干配置，后端为 NVIDIA CUDA、AMD ROCm；图以相对 decode 加速倍数记，不是 prefill、训练或 SLO goodput。最大值和平均值不换分母；只确认确版陈述及口径变化，没有独立重跑、硬件时间线或新 kernel 的证据。

### [KwaiAgents v1 → v2](https://arxiv.org/html/2312.04889v2)

R372。只对评分公式做静态纠错：[v1 式 8](https://arxiv.org/html/2312.04889v1#A2.E8) 为 max(⌊(11−s_c+s_j)/2⌋, 5)，[v2 式 8](https://arxiv.org/html/2312.04889v2#A2.E8) 为 min(⌊(11+s_c−s_j)/2⌋, 5)。候选相对参照的分差方向反转，5 从下界操作变成封顶，印式才能符合文字声称的上限。采用更正需固定评分器、参照与原样本重算并作边界检查，不能仅凭公式变化判主表采用哪一式或评价已经校准。无能力、配置或执行细节。

### [Qwen #922](https://github.com/QwenLM/Qwen/pull/922)

[69a7eeb 净 diff](https://github.com/QwenLM/Qwen/commit/69a7eebbf5cc898d64c04df7b224c2ed033b8f16.diff)中 `finetune.py` 默认 `device_map` 从 auto 改 None，QLoRA 的分布式设备分配例外与已有并行限制保留。新增 guard：普通 LoRA + ZeRO-3，且模型名路径不含 chat 时拒绝；这个检测是字符串约定，不验证模型能力。启用 ZeRO-3 时将 `low_cpu_mem_usage=False` 传入加载；非 chat 的普通 LoRA 仍保留指定 embedding/output 模块的分支。启动脚本允许覆盖 `MASTER_ADDR`，cu121 Dockerfile 固定 PyTorch 2.1.2 等依赖，README 给驱动门槛 530.30.02。这些是配置路径与构建配方，不证镜像实际推送、内存占用、其它组合成功或现代依赖兼容；应以相应部署版本的加载与分片实测为准。

## 5. 缺口与下一步

- **本窗终态保留：未恢复的历史机构目录。** [§2](#2-来源覆盖)及[机构切片复核](../_sources/daily-20240109/DISCOVERY.md#机构切片补核)记录了已查范围。Anthropic 需当窗 Research/News 原档，Google 需当窗 Research Pubs 原档，Meta 需当窗 FAIR 目录；DeepSeek、Moonshot、智谱、百度、MiniMax 需各自可定日的同期官方研发目录或可重放的历史接口。对应机构的同窗具名官方正文可定点重开该材料，但不能替代整个日级目录。仅有后期目录、壳页或部分仓库切片不证明当天零发布。
- **本窗终态保留：Seed 返回缺实体。** 双 locale 已到协议末页，实返与声明计数不符；只在取得当窗未返的官方实体、可重放的当窗日级清单或具名当窗官方正文后重开对应范围。上述外部保留均不用于候选正面证据、Books 或“无遗漏”断言。混元是授权暂停，不是档案缺失；不访问，仅随明确授权恢复。
- **既有排除与去重边界。** N152 的框架比较及 Prompt/SFT 消融未隔离双记忆，维持限定排除，只有同条件的组件移除/替换证据才定点重开。DeepSeek 与 Segmind 的早权重、旧 card 只证明较早制品或陈述，只有可定日的同核心早正文才重开去重比较；不迁候选日期。

## 6. 复核

复核者：本对话主协调者（非日报及两处 Books 改动作者）
结论：通过

先复核了当期原榜三栏、当日来源和具名触发入口的实际停止范围，没有把 413 条转成全文队列。全部 20 项的日期、确版、必要证据与处置见[独立回执](../_sources/daily-20240109/INDEPENDENT_EVIDENCE.md)：修正 N86 的三路消融表号，核 DVT 的 mIoU 与 mAcc 分列、性能更正的设备和分母。额外核三项具名 Replace 排除、五项 New/Cross 范围或设计样本、一项工程包装排除与两项机构公告，复用早工件去重；未逐篇重读明确无关题目，未恢复缺失机构原档。对照实际段落确认 Ch45/Ch23 写后通过，且 §3–4 的链接和处置一致。仅 §5 具名恢复条件可重开，不把外部保留计作已覆盖。报告结构校验和 `git diff --check` 通过；机器校验不代替上述复核。
