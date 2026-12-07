# Daily Research — 2024-02-09

**规范：** V3
**窗口：** 2024-02-08 ～ 2024-02-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:28:06+08:00

## 1. 结论

同期影印原榜及具名工程变更共收录 16 个候选家族，已逐项核对确版证据和 Books 去向。Hydragen 在已共享存储之后再优化 Decode 读取；InfLLM 用粗索引挑块，passkey 命中率不证明完整历史保真；PolySketchFormer v2 不与 v1 拼接设备和训练数字。Hydragen 与 TP-Aware 的两处 Books 改动已通过独立写后复核。Gemini Advanced 的 Ultra 1.0 可用性公告成立，尚不能确认当窗精确技术报告版；[发现与恢复记录](../_sources/daily-20240209/DISCOVERY.md)保留具体位置。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,444 项至 2015-12-11，夹住窗口的条目为 02-13 与 01-31 | 已检查 | 此官方索引没有当日技术项；社区帖不是作者原稿 |
| SRC-ANTHROPIC | [Research 清晨](https://web.archive.org/web/20240207213219id_/https://www.anthropic.com/research)与[窗后](https://web.archive.org/web/20240208190344id_/https://www.anthropic.com/research)回放顶部均为 01-14；[窗后 News](https://web.archive.org/web/20240208221243id_/https://www.anthropic.com/news)也到 01-14→12-19 | 已检查 | 所见官方研究与公告截面未出现当窗新增，不作全站保证 |
| SRC-GOOGLE-AI | [Google Research 二月博客](https://research.google/blog/2024/02/)在 02-13→06 跨窗；[Pubs 窗后回放](https://web.archive.org/web/20240210045957id_/https://research.google/pubs/)未给出日级档。另有 [Gemini 当窗公告](https://web.archive.org/web/20240208131542id_/https://blog.google/products/gemini/bard-gemini-advanced-app/)和 #154 ScreenAI | 受阻 | 只隔离 Gemini 精确报告版和无日级边界的正式论文覆盖；DeepMind 两个当前参数页返回同一实体 |
| SRC-META-AI | [FAIR Publications p19](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=19)内 02-12→01-30，p20 起首 01-25；[Engineering 二月档](https://engineering.fb.com/2024/02/) 02-12→07→06，近窗 PTP 文是通用时钟/网络运维 | 已检查 | 可见主题切片无本窗模型、训练或推理项，不把无关工程帖扩大为覆盖证明 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 44 项，窗前近邻 02-04 Qwen1.5；[公开提交页](https://github.com/QwenLM/Qwen/commit/8a6436fa54d886a34de18d8785ef611e9ef8b4ea)核到当窗唯一具名主线更新的完整 README 差分 | 已检查 | 仅改提示框及措辞；父提交已说明框架原生接口与 Qwen-Agent 包装分责，无新代码或接口变更；不外推全组织 |
| SRC-DEEPSEEK | [API 更新档](https://api-docs.deepseek.com/updates/)可见最早 2024-05-17；[DeepSeekMath 官网仓](https://github.com/deepseek-ai/DeepSeek-Math)当窗之前已存在，原榜 02-07 是其 v2 替换，非当日首发 | 受阻 | 需当窗历史研究目录；已识别旧 DeepSeekMath 不重收 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/docs/changelog)无可定位的同期切片；[官网仓](https://github.com/MoonshotAI/moonshotai.github.io)的 UTC 日窗默认分支响应为空 | 受阻 | 需同期官方技术正文或具名发布档，仓库空不能作全组织零 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问来源或不可拆分材料 | 受阻 | 仅用户恢复时重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和[发布说明](https://docs.z.ai/release-notes/new-released)只见当前截面；ChatGLM3 默认分支当窗查询为空 | 受阻 | 需同期智谱研究切片或可确认日期的具名原件 |
| SRC-BYTEDANCE-SEED | [2024 年论文分页尾](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=40) 10 实体、`has_more=false`，可见最早两条 01-18 Depth Anything、02-23 MegaScale；博客第 20 游标终页无实体 | 受阻 | 既有首两页 19/18，加尾页为 47/标称 52；不把缺实体或博客空页当本窗零 |
| SRC-BAIDU-ERNIE | [千帆 2024 年 2 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B42%E6%9C%88)止点跨 02-18→06；[文心博客](https://ernie.baidu.com/blog/zh/)当前只见 2026；官方 ERNIE 默认分支日窗为空 | 受阻 | SDK/API 切片未见当窗发布；老文心技术档仍缺 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 官方公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)称 MiMo 首个开源推理模型 2025 年 4 月才出现 | 不适用 | 仅指定发布线 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)限窗定位；[中文 p9 API](https://www.minimaxi.com/api/news?page=9&locale=zh)5 条、`hasMore=false`，最早 2024-10-23 | 受阻 | 需 02-08 技术档或具名原件，现站不覆盖 |
| SRC-ARXIV | [同期全榜](https://web.archive.org/web/20240208050908id_/https://arxiv.org/list/cs/new)两份影印均到 674，359 New、59 Cross、256 Replace；按题名、关注分类、题摘核主线并完成具名续批 | 已检查 | 只指本榜有界主题检查，不是逐篇深审；Hedgehog 新实验的 OpenReview 时间另外隔离 |
| SRC-OPENREVIEW | 只按需核 Hedgehog 同家族；[论坛](https://openreview.net/forum?id=4g0212N2Nx)实际跳转验证，官方会议稿及 2023 workshop 全文可核机制 | 受阻 | 还缺新增实验最早公开对应的修订 PDF 与日期 |
| SRC-LLAMA-CPP | [时间片](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-02-07T16:00:00Z&until=2024-02-08T15:59:59Z&per_page=100)第 1 页 9 条，定点核 #5388、#5392 GitHub 合入和精确补丁 | 已检查 | 已核两个合入差分；静态历史证据，不宣称运行通过 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Hydragen v1](https://arxiv.org/html/2402.05099v1) | 2024-02-08 | 把共享存储资格转成跨请求共读的 GEMM，私有后缀保留；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Prefix reuse](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse)，独立写后通过，见 §6 |
| [QuIP# v1](https://arxiv.org/html/2402.04396v1) | 2024-02-08 | 收本日论文相对旧工件新增的低位失真、执行成本及恢复量质量对照，不重报 E8P/RVQ 发布；2+2+2=6 | 标准完成 | 仅报告：限相同口径的质量及成本补证，不把旧格点机制续加到 Ch49 |
| [TP-Aware Dequantization v1](https://arxiv.org/html/2402.04925v1) | 2024-02-08 | 将消费方的量化排列吸收到上游可重排轴，省额外 gather 而保留末端归约；3+2+2=7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37 Column 与 Row Parallel](../../../../books/part-04-training-system/37-tensor-parallel.md#transformer-为什么组合-column-与-row-parallel)，独立写后通过，见 §6 |
| [ScreenAI v1](https://arxiv.org/html/2402.04615v1) | 2024-02-08 | 元素类型、位置和文本变成合成视觉监督的数据接口；2+1+2=5 | 标准完成 | 仅报告：合成混合的局部对照，不能证明元素 schema 单独增益或 Agent 授权 |
| [KVQuant v2](https://arxiv.org/html/2401.18079v2) | 2024-02-08 | 纠正 2-bit Q-Norm 对照和 K/V 内核逐段计费；重要修订，不重复评分 | 深入完成 | 仅报告：02-02 已保存段引用 v1 A5/A12 与表 5/6 的限定口径，不依赖旧表 2 或 Q-Norm 结论 |
| [OLMo v2](https://arxiv.org/html/2402.00838v2) | 2024-02-08 | 更正 LLaMA 基线并明确公开日志入口，改变横向结果解读；重要修订，不重复评分 | 深入完成 | 仅报告：保留对照版本反例；只有发现正文引用旧结论时定点修正 |
| [llama.cpp 两项纠错](https://github.com/ggml-org/llama.cpp/commit/26d4efd11e48908e14e2ee9471a7fc4c57079a1d) | 2024-02-08 | 采样 sentinel 的真实职责下沉，以及 checkpoint shape 与转换语义分开验证；3+1+1=5 | 深入完成 | 仅报告：历史版本的调用及转换差额，不把特定 sentinel 写为通用 API |
| [BiLLM v1](https://arxiv.org/html/2402.04291v1) | 2024-02-08 | Hessian 敏感部分用第二个二值残差，其他权重分段二值化；2+2+2=6 | 标准完成 | 仅报告：低位编码和质量对照，不据平均位宽证明部署加速 |
| [Training Language Models to Generate Text with Citations via Fine-grained Rewards v1](https://arxiv.org/html/2402.04315v1) | 2024-02-08 | 在正确性、引用覆盖和引用精度分别分配信用，保留三者不一致的反例；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 答案覆盖、引用支持与来源信用分别验收](../../../../books/part-07-agent/76-rag.md#答案覆盖引用支持与来源信用分别验收)，不固化作者的奖励权重 |
| [The Fine-Grained Complexity of Gradient Computation for Training Large Language Models v1](https://arxiv.org/html/2402.04497v1) | 2024-02-08 | 给单层近似 Attention loss gradient 的条件运行时分界；2+1+2=5 | 标准完成 | 仅报告：复杂度假设不签现实 kernel、模型训练或吞吐 |
| [InfLLM v1](https://arxiv.org/html/2402.04617v1) | 2024-02-08 | 用少量代表 Key 选历史块，按预算读原始 KV，并保近期与首段；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 从主动 Offload 到按需分页](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从主动-offload-到按需分页的-context-residency)，选择器容量与漏召不重写 |
| [MemoryLLM v1](https://arxiv.org/html/2402.04624v1) | 2024-02-08 | 各层定容 latent pool 插入新状态并淘汰旧槽位，定量观察遗忘；2+1+2=5 | 标准完成 | 仅报告：区分 Ch22 模型状态与 Ch77 外部可查记录，不写成来源真值 |
| [StableMask v1](https://arxiv.org/html/2402.04779v1) | 2024-02-08 | 伪分数可参与归一但不读取未来 Value，剩余质量携带位置线索；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 归一化决定质量去向，也限制 no-op](../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op)，固定伪支持只留本报 |
| [Direct Language Model Alignment from Online AI Feedback v1](https://arxiv.org/html/2402.04792v1) | 2024-02-08 | 当前策略重采回复，独立 AI 排序，直接复用 DPO 等成对目标；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34 刷新候选不等于已经补齐 Coverage](../../../../books/part-04-training-system/34-dpo.md#刷新候选不等于已经补齐-coverage)，实证局限留本报 |
| [L4Q v1](https://arxiv.org/html/2402.04902v1) | 2024-02-08 | 冻结 base 时把低秩变化加在 fake quant 前，联合优化后合并为量化产物；2+2+2=6 | 标准完成 | 仅报告：Ch30 训练合同和 Ch49 部署消费分责，不签特定在线核兼容性 |
| [PolySketchFormer v2](https://arxiv.org/html/2310.01655v2) | 2024-02-08 | 新增学习 sketch、局部精确多项式分支与 TPU 训练对照；重要修订，不重复评分 | 深入完成 | 仅报告：不重复 v1 随机 sketch，不混用版本和平台计时 |

## 4. 证据与知识整合

### [Hydragen v1](https://arxiv.org/html/2402.05099v1)

复用 §3.1–3.3 式 4–5、§4 与附录 D.1 的[已读记录](../_sources/daily-20240209/DISCOVERY.md#续跑新取原榜与首批精确版本)。共享 KV 已可改善 L2 命中，但存一份不承诺 HBM 只读一次；把读同一兼容前缀的多个 Decode query 合成 GEMM，可在该执行内跨请求复用所读的块。后缀各算各的，再用各段 log-sum-exp 对每个请求单独归一化；算术等价不等逐位相同。A100/CodeLlama 的长共享前缀大 batch 是利好；小 batch 或长私有后缀时净收益下降。作者 Decode 吞吐口径不含首 token，不授线上 TTFT/尾延迟。已整合的差额见 Ch45 前缀复用。

### [QuIP# v1](https://arxiv.org/html/2402.04396v1)

[2023-12 作者技术博客影印](https://web.archive.org/web/20231209021317id_/https://cornell-relaxml.github.io/quip-sharp/)已有随机 Hadamard、E8P、PPL/zero-shot 初评；旧工件也已有模型、核及 RVQ。当前论文差额缩至 §5、§6.3–6.4 后微调的具名消融和推理分配置证据，不重报早期性能或机制。一个 RTX 4090 上 70B 的 2-bit PoC 能放下而 4-bit 对照 OOM，不是两者的加速比；不同 PPL 上下文不能相减。

### [TP-Aware Dequantization v1](https://arxiv.org/html/2402.04925v1)

§2–4，尤其 Algorithm 2–3。GPTQ act-order 多粒度元数据必须跟随输入分片，通过上游 column-TP 的输出重排把 row-TP 所需置换一次性消化；被消掉的是布局错配的额外 all-gather，不是 row-TP 的 SUM all-reduce。对照为指定 MLP shape 的 FP16 通信评估，无 gate 简化，不是完整量化服务。共同可重排轴是条件，不能把 MLP 的路径推广到 Attention；A100/H100、TP 度与不同并行轴均不能直接互换。

### [ScreenAI v1](https://arxiv.org/html/2402.04615v1)

§3、§5.3 及图 5；复用原证。结构化描述把 UI 元素与坐标转为文本 LLM 可消费的合成监督，670M 对照反映全部任务混合变动，不隔离单项 schema。横、竖屏结果不同；文本和区域输出不等状态授权、操作闭环或部署安全。后续 Google 博客仅作正式介绍，不改本榜论文日。

### [KVQuant v2](https://arxiv.org/html/2401.18079v2)

点比 [v1](https://arxiv.org/html/2401.18079v1) 与 v2 §3.5、§4 表 2/3/5、附录 G/H/M/O。Q-Norm、pre-RoPE K 和稀疏异常支路不是 v2 新发；实际差额是部分 2-bit PPL/检索结果改变、per-vector Q-Norm 的收益结论变窄且额外参数不能融入通用码本，以及内核汇总口径补足。v2 表 2 的 LLaMA-65B 无稀疏 nuq2 PPL 27.17（v1 20.02），带 1% 异常项才到 3.76，本对照不能混用。v2 附录 H 表 11 的 7B/13B 中，per-vector 对 per-matrix 的 2-bit PPL 在 dense-only 下反退、在加 1% 异常旁路时接近；不能抹去附录 O 图 8 的个别长窗收益。A6000 的 batch-one K/V matrix-vector 结果和容量估算分开看；两者不证明千万 token 的端到端质量可用性。

### [OLMo v2](https://arxiv.org/html/2402.00838v2)

核 [v1](https://arxiv.org/html/2402.00838v1) 与 v2 §4 表 6、附录非核心任务表和开放资产清单。模型行 71.6 不变，LLaMA 与 LLaMA2 的均值从 68.7/68.4 改为 72.0/72.2，v2 只宜称总体相近，不再称 OLMo 胜过二者。W&B 链接加强可检查性，不证明该日志首发就在当天或可重跑全训练。保留原架构归属，不用旧表配新出处。

### [llama.cpp 两项纠错](https://github.com/ggml-org/llama.cpp/commit/26d4efd11e48908e14e2ee9471a7fc4c57079a1d)

复用[合入时间和精确补丁](../_sources/daily-20240209/DISCOVERY.md#按需触发llamacpp-接口和转换纠错)：#5388 使直接调用的非正 Top-k 与 queue 使用同一候选集语义；#5392 [精确合入](https://github.com/ggml-org/llama.cpp/commit/4aa43fab569215a13495a7f1a0f8afc541b16d03)恢复 MiniCPM 的 Q/K layout 并读取 RMS norm epsilon。前者不是关闭所有 sampler，后者不是只改模型命名。未运行历史构建、转换或模型验证。

### [BiLLM v1](https://arxiv.org/html/2402.04291v1)

**BiLLM §3–4、表 1–4：** Hessian 敏感权重结构化选中，第二个二值项拟合残差；未选权重从钟形分布找分割点后分别二值化。论文约 1.07–1.11 bit 是作者编码口径，不能直接换算端到端文件大小、显存或参与运算的字节。WikiText2 PPL 和少数 zero-shot 只支撑给定标定及模型。
### [Training Language Models to Generate Text with Citations via Fine-grained Rewards v1](https://arxiv.org/html/2402.04315v1)

**引用奖励 §2–4、附录表 9：** 对整体正确性、句子引用召回和单条引用精度分开赋分，PPO 分配到答案尾、句尾和引用尾。EXPERTQA 对 ChatGPT 的引用指标改善仍伴 claim recall 落后；引用支持不等已覆盖答案，也不证明生成实际依赖该来源。NLI 与自动 claim 分解是代理，生成候选、奖励计算和验证均有成本。
### [Direct Language Model Alignment from Online AI Feedback v1](https://arxiv.org/html/2402.04792v1)

**在线 AI 反馈 §3–4、表 2–3、附录 C：** PaLM 2-XS 策略从更新中的模型采两份回复，PaLM 2-L 给排序，更新时不对采样或排序反传，不训练独立 reward model。人工对比覆盖 TL;DR、Helpfulness、Harmlessness；训练标注者和自动评估另列，在线/离线同时改变候选分布和标注来源，不能把差值全归在线或外推新 prompt 人口。须另计逐步生成、标注和人工回归。
### [L4Q v1](https://arxiv.org/html/2402.04902v1)

**L4Q §3.2、§4 表 1/4：** 权重加低秩更新后经过 fake quant，以 STE 联合更新 adapter 与量化参数；实验中的 LLaMA-33B 单 A100 80GB、最大序列 128，表 1 的 73.2GB 含权重、激活与优化器，部分多卡对照为推算。与 GPTQ+LoRA/QA-LoRA 的训练步数与配方不等，合并产物不说明部署吞吐或在线多 adapter 路由。

### [The Fine-Grained Complexity of Gradient Computation for Training Large Language Models v1](https://arxiv.org/html/2402.04497v1)

**梯度复杂度 Def. 1.4、Thm. 5.5 / D.6：** `d=O(log n)`、输入精度有界且 `B=o(sqrt(log n))` 时，单层指定损失梯度可在 `n^(1+o(1))` 时间取得逆多项式逐元素误差。下界用不同参数范围，形式定理在 `sqrt(log n)·κ(n)` 级输入幅度、逆多对数精度下依赖 SETH；不填临界常数，不推 GPU 墙钟或任意训练反向。
### [InfLLM v1](https://arxiv.org/html/2402.04617v1)

**InfLLM §3–4：** 选块前为每个移出窗口的 KV 块保留少量历史 Key 代表；按当前 query 找相关块，再把原始 KV 从 host 或 GPU LRU 带回，与初始 token 和近期窗口一起算。第 4 节设置为 128 token 每块、四个代表、每步 16 块；Mistral/Vicuna 7B 用不同的局部窗口。Mistral 的 1,024K 是合成五位 passkey 的 50 例，不代表多跳问答或任意历史等价；长任务表也有反退。代表检索、缓存 miss、PCIe 搬运和 attention 都付费；关键块漏召时扩大预算或回到可承受的完整读取。
### [MemoryLLM v1](https://arxiv.org/html/2402.04624v1)

**MemoryLLM §3–4、表 1、图 4：** Llama2-7B 的每层另设定容 latent pool；写时新向量替换随机旧槽，不需为每条更新做全模型反传。槽位保留概率不是任意知识的留存保证；ZsRE/CounterFactual 分看编辑成功、泛化及 specificity，LongBench 的 Qasper 仍有反侧。不等于可追溯检索、版本隔离或真值数据库。
### [StableMask v1](https://arxiv.org/html/2402.04779v1)

**StableMask §4–5：** 固定伪分数进入 softmax 分母，随后屏蔽对应 Value；可见权重和可以小于一。但不读取未来 Key/Value，也不是任意 no-op。推断为不同前缀长度定义补偿项，超长另用衰减；1.4B OpenLLaMA 结果和有限窗口外推曲线不证明任意长度质量。固定伪支持是本论文特例，不另增 Ch14。
### [PolySketchFormer v2](https://arxiv.org/html/2310.01655v2)

**PolySketchFormer v2 §2.3、§3.2、§4、附录 D/E/G：** [v1](https://arxiv.org/html/2310.01655v1)已有随机多项式 sketch、分块 causal 以及 32×A100 对照。v2 新增可训练投影与同块精确多项式权重，块外仍用 sketch，不是保持原 softmax。32×TPU 的 32K GPT-2 small 风格配置下，`r=32/64` 对 FlashAttention 的训练时间比分别约 4×/2.5×，核路线还多一层；C4/下游表有任务反退，不把该比值当服务速度、跨版复现或 learned sketch 的全域误差证明。

## 5. 缺口与下一步

- §2 的外部材料缺口及以下两个具名待考版本均为**本窗终态保留项，不用于正面证据、Books 或无遗漏断言**。只按[各自恢复条件](../_sources/daily-20240209/DISCOVERY.md#归属及外部恢复点)定点重开，不重扫已验收的当窗范围。
- **技术版本保留：** Gemini 只确认当窗产品公告，不收为技术候选。要恢复技术增量，须有 02-08 公告所链当窗早快照、可验的公开对象 generation 或绑定该版的作者原稿；不拼同地址 2025 文件或晚编译版。QuIP# 已取得两份早期作者博客，采用范围仅为 §5–6 的有限新增质量和成本对照，不移动榜事件。
- **Hedgehog 拆分：** [2023 年 workshop 原稿](https://neurips2023-enlsp.github.io/papers/paper_80.pdf)已披露尖锐度、单调性与蒸馏，不能以 02-08 New 作为这些机制首发。只在能确认新增实验的最早相应公开正文后重开当窗差额；[OpenReview](https://openreview.net/forum?id=4g0212N2Nx)论坛要求验证，不绕过。见发现账，暂不作为本窗确定候选或 Books 依据。
- **机构缺口：** Google Research 正式论文需可定位的历史切片；DeepSeek、Moonshot、智谱、Seed、文心及 MiniMax 仅在有符合当窗的历史入口或具名原件时重开相应范围，细分止点见 [机构历史截面](../_sources/daily-20240209/DISCOVERY.md#机构历史截面的止点)。不可用的档案不计作当日零项。
- **范围限制：** 混元仅在用户明确授权后恢复。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

按同期 02-08 北京日核对官方原榜的公告日期、New/Cross/Replace 三栏及 674 个唯一位置，检查 R644 相邻版和 Qwen README 差分的代表排除；不是逐篇深审。独立核全部 16 个候选的日期和必要证据：OLMo v1/v2 表 6 的基线更正、KVQuant v1/v2 表 2 与附录 H、PolySketchFormer v1/v2 的算子和硬件差额均未跨版借证，llama.cpp 两项限定为精确合入的静态差分。Gemini 产品可用性与技术报告首版、Hedgehog 旧机制与具名实验的归属分别隔离。

实际顺读新增的 Ch45 和 Ch37 各一整段与直接上下文，和批准的写前文字、原论文、落盘差分交叉对照。Ch45 区分共享存储、GEMM 中共读、私有后缀和按请求归一，不把 Decode throughput 当 TTFT；Ch37 只把可合法折叠的重排移到分片前，保留末端 SUM 和显式转换回退，不用简化 FP16 计时证明量化服务。Ch45 既有的 KVQuant 内维段未动。两处写后通过。
