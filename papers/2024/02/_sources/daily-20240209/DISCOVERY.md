# 2024-02-09 Daily：来源与筛选

窗口：北京时间 2024-02-08（UTC 02-07 16:00 起，至 02-08 16:00 前）。执行于 2026-12-03 +08:00。未签准入或日级复核。

## arXiv 官榜原件

[当窗全 CS 回放](https://web.archive.org/web/20240208050908id_/https://arxiv.org/list/cs/new)由共享 CDX 定位（digest `HGCXMGYD7NQXWEM2UNZ6UYHJVU7ZVJUS`）；HTTP 200，解压后 1,306,839 bytes，SHA-256 `10da0c1058451d0a597aaab5fc721d2d44beb07f5bde41ee556b1896ee0685f9`。页面标题 Computer Science，正文 `announced Thu, 8 Feb 24`，页首尾均 1–674。h3/dl 解析为 New 359（#1–359）、Cross 59（#360–418）、Replace 256（#419–674）。抓取时间只证影印，主题筛选和独立复核未闭合。

首轮按 12 个分类主次分类与 attention／量化／TP／推理、训练后训练、跨模态、世界模型、Agent 和检索词群筛三段。完整题摘用于下表初判；同一事件跨列表去重。生物双用、入侵和现实攻击不深入，AI for Science 暂缓；不访问暂停混元或 Catchup。

| 身份（榜号） | 首批判断 | 具体理由 |
| --- | --- | --- |
| [Hydragen](https://arxiv.org/abs/2402.05099v1) #354 | 拟入选深入 | 即使 KV 只存一份，分请求读公共前缀仍可重复搬运；按共享前缀跨请求合并 query 做 GEMM，后缀独立计算，再按归一化统计合并。需区分复用容量、DRAM 访问与运算形状。Owner `INFER-KV-CACHE`。 |
| [The Hedgehog & the Porcupine](https://arxiv.org/abs/2402.04347v1) #24 | 拟入选深入 | 线性 Attention 的特征映射成本低并不保证保留 softmax 的选择性；学到稀疏峰形和排序性质的近似映射可改变从头训练和迁移的取舍。需分开任务微调、转换和基础 LM，不把约等性能当数学等价。 |
| [QuIP#](https://arxiv.org/abs/2402.04396v1) #51 | 拟入选深入；早稿待查 | 低比特率下失真不仅取决于单维取整，Hadamard 预处理后用 (E_8) 码本处理联合向量，并留代码表执行与后微调成本。区分原 QuIP、QuIP# 的发布；作者[仓库](https://github.com/Cornell-RelaxML/quip-sharp)权限不替代首发日期。 |
| [TP-Aware Dequantization](https://arxiv.org/abs/2402.04925v1) #289 | 拟入选 | 低比特核的 TP 分片不一定保持数据局部性；量化布局与反量化按 TP 边界安排，可能更少执行或通信开销。需核作者测的是指定 MLP 问题还是完整服务，不采泛化加速宣称。 |
| [ScreenAI](https://arxiv.org/abs/2402.04615v1) #154 | 拟入选 | 使用带类型和位置的元素注释作视觉到语言的结构化桥梁，再生成训练任务，测试对应消融。区分模型元素理解与环境执行；[Google 正式 Blog](https://research.google/blog/screenai-a-visual-language-model-for-ui-and-visually-situated-language-understanding/)为 03-19，不替换本次榜日。 |
| [RA-Rec](https://arxiv.org/abs/2402.04527v1) #113 | 代表排除 | 将推荐系统 ID 向量对齐成 soft prompt，说明本地推荐效果；未披露改变通用检索表示、跨域身份或模型适配契约的独立证据。 |
| [Alirector](https://arxiv.org/abs/2402.04601v1) #149 | 代表排除 | 中文语法纠错中的两阶段纠错和转移，未见跨该任务的可复用错因证据或推理机制改变。 |
| `2402.04268` #364、`2402.04997` #409 | 暂缓范围与安全排除 | 生物发现／设计主题；不提取实现、生成和实验路径。 |

Hydragen 预检：[精确 v1](https://arxiv.org/html/2402.05099v1) Fig. 1 的模型为 CodeLlama-13B、8×A100-40GB，前缀 2,048，固定 128 个输出 token、扫 batch；小 batch 仍由非 Attention 路径分担大量耗时。共享度、基线实现、并行、量化、请求到达与 SLO 分别核；不从工作负载峰值批准任意在线场景。Replace #615 KVQuant、#618 OLMo 待按重要修订规则看确切变化，不能默认为新增或重审整篇。

## Google 当窗发布与技术版本

- [Google Gemini Advanced 公告](https://blog.google/products-and-platforms/products/gemini/bard-gemini-advanced-app/)的 JSON-LD `datePublished` 为 `2024-02-08T13:00:00+00:00`，北京 02-08 21:00。[13:15:42Z 当窗影印](https://web.archive.org/web/20240208131542id_/https://blog.google/products/gemini/bard-gemini-advanced-app/)也明确 Ultra 1.0 通过 Gemini Advanced 可用，并称 `updated Gemini Technical Report` 指向 `gemini_1_report.pdf`。英语/地区、网页和移动端分批可用，不把商品改名和预告写成模型机制或系统性能。发布是具名可用性事件，与技术报告重要修订待分开筛选。
- 当前该 [GCS PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)实际 27,110,234 bytes、90 页、内部 `CreationDate=D:20250509190430Z`，不是当窗文本。[最早找到的同期原 PDF 回放](https://web.archive.org/web/20240214232959id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)为 27,023,015 bytes、84 页，SHA-256 `b106d78efd341784de1afc0f8577bceda63fab79e74cf32571c2c01e3e977bed`，内部 `CreationDate=D:20240208222308Z`（当窗结束已过），§6 有 Post-Training、§7.4.2 分 Gemini Advanced 产品与裸模型评价。PDF 内部编译时间和 02-15 北京回放最多为后续版线索，均不替代早版正文或实际公开日志。
- [arXiv 2312.11805 历史](https://arxiv.org/abs/2312.11805)从 2023-12-19 提交 v1 跳到 2024-04-02 提交 v2，不存在可直接作为 2 月 8 日的 arXiv 版。只重开 02-08 公告所链精确文件，需要当窗早快照、可核公开对象 generation 或带日期的同版作者正文。不能用 2025 当前页、02-09 编译版或 4 月 v2 的新章归给 02-08。若证实后续重要修订真实落到另日，按主会话协调真实归属；不挪既有候选，不代作他日报。

恢复点：从首批独立校准、Gemini 精确报告早版、已定位榜内重要修订、当窗每日机构和实际触发继续。未写共享 Books 或状态。

## 按需触发：llama.cpp 接口和转换纠错

[主线提交查询](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-02-07T16:00:00Z&until=2024-02-08T15:59:59Z&per_page=100)第一屏实返 9 个提交，停止于 18:44:52Z 的 02-07 UI 链接维护。用 PR `merged_at` 核上述边界后，只将采样与模型转换纠错作为需深入的同家族事件。CMake 跨平台构建 #5393、LLaVA 文档 #5414/#5405、空白与测试忽略等为对照记录，未当作推理机制或运行正确性的证据。

| 事件 | 实际合入 UTC | 原件与证据边界 |
| --- | --- | --- |
| [#5388 top-k 禁用边界纠错](https://github.com/ggml-org/llama.cpp/pull/5388) | 02-08 08:46:31Z | [精确合入](https://github.com/ggml-org/llama.cpp/commit/26d4efd11e48908e14e2ee9471a7fc4c57079a1d)：取消 sampler queue 层的负值翻译，在 `llama_sample_top_k` 内把 `k<=0` 改为当前候选集大小，再做 `min_keep` 和实际长度限制。此前直接调用可能只留下 `min_keep` 项；测试新增 4 项全集与 0 值的期望。此处的“关闭”是不过滤候选，不等同于禁止后续排序或其他 sampler，不声称更改概率分布定义或现行版本默认值。 |
| [#5392 MiniCPM 转换纠错](https://github.com/ggml-org/llama.cpp/pull/5392) | 02-08 10:36:19Z | [精确合入](https://github.com/ggml-org/llama.cpp/commit/4aa43fab569215a13495a7f1a0f8afc541b16d03)：转换器恢复 Q/K 投影的 HF permutation 逆处理（K 路径使用 KV head 数），运行时补读 RMS norm epsilon。可辨明同样 tensor 名称和 shape 不保证实际语义兼容；作者只报告 self-test，本次未进行 HF/GGUF 对数、模型效果或跨后端复现。 |

纠错改变一个历史版本的调用与转换边界。现书 [Ch20 Top-k](../../../../../books/part-02-model/20-sampling.md)解释候选支持集，[Ch49 执行计划入口](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)区分语义、布局与验证；先把版本事实留在日报，独立校准和完整 Books 判断待完成。

## 续跑：新取原榜与首批精确版本

`/private/tmp/asd240102-boards/20240208-20240208055046.html` 为 1,306,811 bytes、SHA-256 `f7512bc2e0368247f1bc62f5021ac3fab9fc33b3ea05c963567a7044ed08bb7b`。不同于 05:09:08Z 的字节版本；H1 Computer Science，New/Cross-lists/Replacements 三段均 Thu 02-08，首尾 1–674，分别 359/59/256，复算 #24、#51、#154、#289、#354、#615 与 #618 的身份和分段。

| 项 | 作者侧取证与未决边界 |
| --- | --- |
| [Hydragen v1](https://arxiv.org/html/2402.05099v1) | §3.1–3.3 Eq.4–5：同一前缀实体的多个 query 成批；各请求的独有后缀仍单独计算，按各段 LSE/归一化质量合并，是同一 attention 的数学重排，不是把不同请求混合成同一上下文。等价依赖共享字段/掩码和稳定归一化，未核逐位相等。Fig.1 CodeLlama-13B TP8、8×A100-40GB、前缀 2048、128 输出扫 batch，低 batch 差距小；Fig.4 batch 1024 才扫前缀、作者上限 32×，基线 vLLM 0.2.7 含关 detokenization 对照。App.D.1 明写减首 token 时间，只是 Decode throughput；重复 warmup/run 次数不同。§4.2 独立后缀长时单序列访问成本上升。不能外推 TTFT、线上尾延迟、不同前缀命中率或现代 vLLM。跟 `INFER-KV-CACHE` 区分存储共享和读取合批的正文比对，待协调 Books 归属。 |
| [Hedgehog v1](https://arxiv.org/html/2402.04347v1) | §3–4 对 spikiness、查询键评分秩进行约束，使用可学习的正特征映射与 attention 权重蒸馏；迁移依赖训练/蒸馏，不是把任意 softmax 的指数核准确分解。§5.2 T7 固定 125M、WikiText-103、1024 token，dense PPL 18.6、Hedgehog 20.8、1+ELU 25.6，缩小差距不等无损。§5.3 任务后转换 BERT/ViT 与 §5.4 预训转换 GPT-2、Llama2-7B+SAMSum LoRA 是不同预算；T9 的 T2R-HH 指同一基线也能受益于学习目标，不能全归于新的 map。Book 优先核 `MODEL-LONG-CONTEXT` 的有限维状态和教师迁移主线，不过户原任务结果。 |
| [TP-Aware Dequantization v1](https://arxiv.org/html/2402.04925v1) | §2 保持 GPTQ act-order 权重及 group 元数据共局部排列，将下游 row-TP 的输入排列预先吸收进上游 column-TP 的输出列；避免额外 all-gather，**保留** row-TP 输出 SUM all-reduce。注意力 head 切分未解决。§3–4 同节点 A100/H100、TP 1/2/4/8，用 FP16 测通信取舍，Llama-70B 的 MLP 简化为 up/down 两层、无 gate；A100 TP=8 平均 1.81×，TP=1 差异极小。不是完整低比特服务速度或精度结果。Books 核 `TRAIN-TENSOR-PARALLEL` 的布局分责和 `INFER-TENSORRT-LLM` 的导出消费边界，唯一 owner 待校准。 |
| [ScreenAI v1](https://arxiv.org/html/2402.04615v1) | §3 用 UI 元素类型、位置与文本形成画面描述，让文本 LLM 合成 QA、导航和摘要的训练监督，不等执行有权限或动作成功。§5.3 在 670M 模型，对同下游任务比较带/不带全部合成任务的 pretraining mixture，聚合指标 +4.6 pp；没有将 schema 本身和训练任务增量完全隔离，不能直接外推 5B 或完整 Agent。Fig.5 变比 Pix2Struct patch 对横屏占优，竖屏固定格略优；OCR 附加输入另作对照。模型表征 owner 先比较 `MULTIMODAL-REPRESENTATION`，不将此结果写成操作闭环。 |
| [QuIP# v1](https://arxiv.org/html/2402.04396v1) | 新发现：[2023-12-19 合入的官方 README](https://github.com/Cornell-RelaxML/quip-sharp/blob/1d6e3c2d4c144eba80b945cca5429ce8d79d2cec/README.md)已披露 2-bit E8P、incoherence、公开模型与 kernel；[2024-01-10 合入版](https://github.com/Cornell-RelaxML/quip-sharp/blob/4674aceda6a4c5a496e7834a5647fc5afcd5f41a/README.md)已有 3/4-bit RVQ；早期作者博客 URL 当前 404。不能称 02-08 首次开放这些机制；不移动本窗 arXiv 事件。v1 §3–5、§6.3–6.4 有明确 RHT、block LDLQ/E8P、后微调与消融；2-bit Llama2-70B 的单 4090 PoC 能运行，4-bit 同卡 OOM，不能取二者加速比，PPL 比较还分 2048/原生上下文。下一步比较早先作者技术正文与 v1 的实质新证据（尤其后微调与理论/同口径消融），再作投入与 Books 判断。 |

#615 对应 KVQuant v2（UTC 02-07 08:39:28 提交）、#618 对应 OLMo v2（UTC 02-07 18:53:02 提交）；提交日期不替代榜的发布日，两项精确目录已定位，但 v1/v2 核心差异尚未比较。Gemini 当窗早报告原件缺口及其他机构/主题待办不因首批已取证而关闭。不写共同 Books 或进度。

## 12-04 续跑：首批已核增量

- 复验 05:50:46Z 原榜指纹和实际停止点。H3 均为 Thu 02-08，674 个唯一 ID，1–359 New、360–418 Cross、419–674 Replace，首尾同为 1–674。日期用 02-08 官方发布分段；[历史日历](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)周三美东 20:00 只是名义起点。复用已读方法和实验，补核七个官方 abs 的版本标记、早稿和两个 Replace 差分。
- #289 的官方 v1 提交是 01-15 08:01:40Z，并非 01-15 上榜。两份同期榜均给 #289 New，定点检索未见更早完整作者正文。#154 的 Google 03-19 博客不是本窗首发，ScreenAI 未把后续 v2 内容引到 v1。
- #24：[2023 年 NeurIPS workshop 同作者全文](https://neurips2023-enlsp.github.io/papers/paper_80.pdf)已说明尖锐度和排序性质、正特征图、蒸馏及 GPT-2 16.7 PPL、BERT 的任务转换。02-08 arXiv v1 还可见 ViT、Llama2-7B/SAMSum 等拓展，但 [ICLR Forum](https://openreview.net/forum?id=4g0212N2Nx)更正论坛 ID 后，常规公开入口仍实际跳转验证，停止于此，[正式论文](https://proceedings.iclr.cc/paper_files/paper/2024/file/ebba182cb97864368fdb6ae00773a5e4-Paper-Conference.pdf)只证同家族，不能定相同新增证据最初何日公开。只重开具体新增实验，不重扫论文；核心机制不算本日首发。
- #51：[12-19 工件](https://github.com/Cornell-RelaxML/quip-sharp/blob/1d6e3c2d4c144eba80b945cca5429ce8d79d2cec/README.md)记载码本修复、kernel 变更和公开模型，[01-10 工件](https://github.com/Cornell-RelaxML/quip-sharp/blob/4674aceda6a4c5a496e7834a5647fc5afcd5f41a/README.md)已有 3/4-bit RVQ。通过 CDX 恢复 [12-09](https://web.archive.org/web/20231209021317id_/https://cornell-relaxml.github.io/quip-sharp/) 和 [01-09](https://web.archive.org/web/20240109083539id_/https://cornell-relaxml.github.io/quip-sharp/) 作者博客，均有 RHT/E8P、PPL/zero-shot 初评，未见新版 §5、§6.3–6.4 的后微调正反消融和同配置 RTX 测量。拟采用证据缩至该差额，不采“02-08 首发码本、checkpoint 或 kernel”，交非作者点检。
- R615 [KVQuant v1](https://arxiv.org/html/2401.18079v1) → [v2](https://arxiv.org/html/2401.18079v2)：异常旁路和 Q-Norm 本来存在；定位表 2、3、5 及附录 G/M/O。v1 把 per-vector Q-Norm 写成在 dense+sparse 下相对 per-matrix 更优，v2 收紧为相近并明确分存归一统计。2-bit 数值不能跨版拼接，A6000 算子时间和容量估算不能合并为服务成绩。
- R618 [OLMo v1](https://arxiv.org/html/2402.00838v1) → [v2](https://arxiv.org/html/2402.00838v2)：表 6 的 OLMo 行未变，LLaMA/LLaMA2 两行与附录基线改值，§4 改为总体有竞争力；是结果更正，不是重训。v2 新增可检查日志链接，v1 已说有日志，不能称所有训练资产当日首发。
- R598 StreamVoice 对应 [官方 v3](https://arxiv.org/abs/2401.11053v3)（02-07 03:10:49Z 提交），历史明确 withdrawn。只关闭本日这次修订，不评分、不写书，不把后续 v4/v5 用来复原当窗证据；不回写 v1 所属日报。

## 机构历史截面的止点

- OpenAI RSS 转北京时间后相邻为 01-31 与 02-13；Anthropic 的 Research 02-07 21:32Z 在窗内、02-08 19:03Z 和 News 22:12Z 在窗后，实际 HTML 首卡均为 01-14。Google Research 02-10 回放是有正文的出版目录但没有逐日后界；博客二月档能跨窗，不能以此替代 DeepMind 或 Pubs。Gemini 原公告和后版编译时间已复用，没有重复下载同名新 PDF。
- Meta p19 见 02-12→01-30，p20 到 01-25；近邻 Engineering 的 Simple PTP 是全站网络时钟运维，不当 LLM 训练互联证据。默认主线查询窗为 UTC 02-07 16:00 至 02-08 15:59:59，Moonshot 官网仓、ChatGLM3、ERNIE 为空都只限定三仓。
- Qwen1.5 具名事项已核：[官方公开提交页](https://github.com/QwenLM/Qwen/commit/8a6436fa54d886a34de18d8785ef611e9ef8b4ea)实际 HTTP 200，显示北京时间 02-08 22:52:54；父提交 `e5a347ee307506a531ae69bb62ca534fb0bf7f91`。单文件单 hunk，仅 README Deployment 一删四增：改提示框和措辞，父提交已写明 vLLM/SGLang 不原生支持 function calling、Qwen-Agent 作 wrapper，不算新接口或能力。旧 API 403 未重试。
- Gemini 同址版本缺口仍在：[Google 后来发布的政策文件](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Google_Generative_AI_and_Privacy_-_Policy_Recommendations_Working_Paper_-_June_2024.pdf#page=26)注 9 有该 URL 的 02-08 访问日，但无时区、字节或版本号；同 URL 早在 2023 年已承载报告。这不为当窗更新定版。
- DeepSeekMath 在 02-06 榜 New #904、02-07 榜 Replace #800（仅定点首公开/去重），[作者仓截至当窗后](https://api.github.com/repos/deepseek-ai/DeepSeek-Math/commits?until=2024-02-09T00:00:00Z&per_page=20)最新列到 02-06 18:44:27Z 结果图更新，无理由重复归属。不能用不覆盖本窗的 API 更新页判整个机构无发布。
- Seed 官方 2024 EN 论文 `article_type=1` 在 token 40 到尾，10 个实体，最早 01-18、相邻 02-23；复用同键首两页和 52 标称总量，不把 5 个未返回实体包装成零命中。博客 `article_type=2` token 20 是终页而非 2 月专页。百度以明确 2024 年 2 月的表段切 18→06；MiniMax 中文末页只有 10 月以后。需补的是各具名历史时间片或原件，不能靠宽表补齐。

## 主会话接手：Books 位置和剩余主题

仅作者侧写前提案，不是 PRE 通过、共享修改或 POST。仅 02-09 README 和同日发现账归本作者。

| 材料 | 唯一建议落点和边界 |
| --- | --- |
| Hydragen | [Ch45 INFER-KV-CACHE / Prefix reuse](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse)。已有共享身份、跳过 Prefill 和页生命周期。候选差额只是在通过共享资格后，Decode query 归并、私有后缀按各请求 LSE 合并；不重复 Ch51 的请求分支图。 |
| TP-Aware | [Ch37 TRAIN-TENSOR-PARALLEL / Column 与 Row Parallel](../../../../../books/part-04-training-system/37-tensor-parallel.md#transformer-为什么组合-column-与-row-parallel)。已有成对布局省中间恢复；差额是不规则量化输入置换吸收进上游离线输出，保留末端归约。旁参 Ch49 低位消费，仅一处落笔。 |
| KVQuant v2 | 已重读 [Ch45 内维分组](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#inner-dimension-grouping-把量化误差与物理读取布局绑在一起)实际保存的 02-02 段和 [02-02 §6](../../02/README.md#6-复核)。正文只用 v1 A5 表 8/A12 表 18 的 pre/post-RoPE 反侧和表 5/6 的局部内核、容量估算来限定口径，不依赖旧表 2 或 Q-Norm 结论。v2 差额仅报告，不另增书段。 |
| QuIP# | 主会话决定仅报告早期制品以外的有限同口径质量/成本，不在 [Ch49 INFER-TENSORRT-LLM / 低位码必须交给匹配的算术消费者](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#低位码必须交给匹配的算术消费者)续加旧格点或另提写入。 |
| ScreenAI、OLMo、llama.cpp | ScreenAI 对照 [Ch23 输入布局与元素输出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入布局与元素输出)，属于已有结构化视觉监督的早期局部证据。OLMo 对照 [Ch66 比较口径](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失)，仅当已有正文引用旧表时修正原处。llama.cpp 仅历史记录：Ch20 已拥有 Top-k 支持集，Ch37 转换已要求固定输入 logits/loss 而非只看 shape；不改通用 API 语义。 |

题名补检覆盖 New/Cross/Replace 三栏的权重与 KV 量化、attention/长上下文、TP/计算、训练/反馈、视觉表示和 Agent 评价。以下保留从首批恢复时的有界队列，实际结论见后段；不重复按题摘开工：

| 身份 | 下一步只核会改变处置的证据 |
| --- | --- |
| N4 [BiLLM](https://arxiv.org/html/2402.04291v1) / N277 [L4Q](https://arxiv.org/html/2402.04902v1) | BiLLM §3–4 表 1–4 把 Hessian 敏感部分二进制残差与平均位宽分开，不把编码均值作实际字节/吞吐；L4Q §3.2 与表 1/4 对 GPTQ+LoRA 的联合量化和 LoRA 更新比较，须分训练内存、产物可消费性与部署时延。 |
| N10 [引用奖励](https://arxiv.org/html/2402.04315v1) / N219 [在线 AI feedback](https://arxiv.org/html/2402.04792v1) | 前者 §4 表 1–3 有引用质量提升但 EXPERTQA claim recall 反侧；后者 §4 表 2–3 区分当前模型采样的偏好对与固定离线对，需看标注者、judge 与预算是否混杂。 |
| N156 [InfLLM](https://arxiv.org/html/2402.04617v1) / N161 [MEMORYLLM](https://arxiv.org/html/2402.04624v1) | 前者 §3–4 把块寻址、CPU/HBM 读回和常驻窗口分开，要保长输入可读不等全信息保真；后者 §3–4 的有限可更新 memory pool 需核写、旧知识遗忘、原模型与评估身份，不能写成通用权重真值。 |
| N100 [梯度复杂度](https://arxiv.org/html/2402.04497v1) / N213 [StableMask](https://arxiv.org/html/2402.04779v1) | 前者核定理的近似误差与维度/复杂度假设，不从 asymptotic 下界推 GPU 时间；后者核 §4–5 的伪分数、位置和全长推断，检查是否改变 value 支持而不误报看未来 token。 |

Replace 只追加 R523 和 R644 两个有理由的差分点检；原样本 N113/N149 与已撤 R598 不重做。不把 674 项变成逐篇审阅，不访问停用入口或展开生物、漏洞利用与攻击复现。

## 第二批正文和修订点检

八项 New 的榜号、精确 v1 与官方版本史均核；以下是必要正文，不是逐图、源码、证明全重推或实现复现。该批未发现有理由改动既有候选的日期。评分和证据限制写在 [02-09 §3/§4](../../09/README.md#3-候选与判断)。

| 榜号 | 版本及必要位置 | 作者判断和非作者点检 |
| --- | --- | --- |
| N4 | [2402.04291v1](https://arxiv.org/html/2402.04291v1) §3–4 / 表 1–4 | Hessian 选位后残差编码；查位宽计算与质量表不能签真实部署。Ch49 已有低位格式与消费分责，不为单试验添小节。 |
| N10 | [2402.04315v1](https://arxiv.org/html/2402.04315v1) §2–4 / 表 1–3、9 | 独立核 EXPERTQA 的 claim recall 反侧；Ch76 已把覆盖、支持、实际依赖分开。 |
| N100 | [2402.04497v1](https://arxiv.org/html/2402.04497v1) Def. 1.4 / Thm. 5.5、D.6 | 核两侧输入界与误差口径不相同；不合成为临界常数、工程阈值或训练复杂度全局定理。 |
| N156 | [2402.04617v1](https://arxiv.org/html/2402.04617v1) §3–4 / 表 1、2及图 3 | 分开代表索引、实际选块和原 KV 消费。1,024K 是定点检索；核长任务表反侧与 LRU miss 的物理开销。 |
| N161 | [2402.04624v1](https://arxiv.org/html/2402.04624v1) §3.1 / §4 / 表 1、图 4 | 随机淘汰槽位证明对象不能直接换成事实遗忘率，原始文本、明确写入身份或外部验证不能省。 |
| N213 | [2402.04779v1](https://arxiv.org/html/2402.04779v1) §4.1–4.3 / §5 / 表 2、图 4 | 分母的伪质量不拥有读取权限；对照 Ch14 已有 Softpick，不把另一个归一化规则重复写成 no-op 或长窗保证。 |
| N219 | [2402.04792v1](https://arxiv.org/html/2402.04792v1) §3–4 / 表 2、3和附录 C | 分来源核 PaLM 2-L 训练排序与 Gemini Pro/人工评价，保 in-distribution prompt 限制。Ch34 已区分刷新样本与覆盖、标注真值。 |
| N277 | [2402.04902v1](https://arxiv.org/html/2402.04902v1) §3.2 / §4 表 1、4 | 分开训练峰值、量化合并产物与部署；33B 口径和基线训练量各自绑定。 |
| R523 | [2310.01655v1](https://arxiv.org/html/2310.01655v1) §4–5 → [v2](https://arxiv.org/html/2310.01655v2) §2.3、§3.2、§4 / 附录 D/E/G | [版本史](https://arxiv.org/abs/2310.01655v2) v2 提交 02-07 03:13:56Z；归 02-08 Replace。只收可学习投影、精确局部多项式、新 TPU 和质量证据，不重报随机 sketch。 |
| R644 | [2402.02619v1](https://arxiv.org/html/2402.02619v1) → [v2](https://arxiv.org/html/2402.02619v2) | [版本史](https://arxiv.org/abs/2402.02619v2) v2 提交 02-06 20:37:36Z；归 02-08 Replace。正文段落差分仅署名附注、致谢和 notebook URL 文案，未见新机制/实验/定理；不收、不评分。不用题名已变的 v11 替代当榜版。 |

**取消新增段：** 主会话确认 InfLLM 由 [Ch45 / 从主动 Offload 到按需分页](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从主动-offload-到按需分页的-context-residency)中“原生稀疏模型的offload还须给选择器本身记容量账”起的选择器、实际读取与漏召分账承载；StableMask 由 [Ch14 / 归一化决定质量去向，也限制 no-op](../../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op)承载已有归一与读取的边界，固定伪支持只留本报。

作者侧有界发现与具名队列到此。主会话已回报对 16 个候选的当前必要证据均完成查读，其中 Hydragen / TP-Aware 的实际写后仍未签；也核过 R644 排除和 llama.cpp 两条固定 SHA 的静态 patch。此处只记实际回报，不替主会话签 §6。

## Books 实际保存和 POST 入口

主会话已实际读必要原件、逐字 PRE 与直接两侧，批准仅下列两段；按批准修改 Hydragen 的 LSE 衔接、限定本次 GEMM 内片上复用，TP-Aware 改为“可离线先”。实际文件均已保存，作者已顺读完整新增与直接两侧，限定差分显示仅新增这两段及各自 source-family marker。Ch45 另有既存 02-02 KVQuant 内维段差分，未改动。当前等非作者实际 POST，不持写锁，不签日级。

### Hydragen：Ch45 Prefix reuse

两侧：在 [Ch45 Prefix reuse](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse) 中，“共享prefix还可以在同一批次的一次前向内物化”整段及其 source marker **之后**，“共享材料还可以同时产生两类状态”整段 **之前**。不占内维分组处。

> 前缀已共享存储时，Decode 仍有单独的执行选择：各请求分别读取同一份 KV 已可能提高 L2 命中，却不保证只搬一次。[Hydragen v1](https://arxiv.org/html/2402.05099v1)把读取同一兼容前缀的多个 Decode query 组为一个 GEMM，在本次 GEMM 内复用片上读取的前缀块；各请求的私有后缀仍独立计算，并沿用上文的按请求 LSE 合并，不跨请求共享归一化。共享身份、位置和 mask 已核才可组批；算术等价也不承诺逐位一致。作者的 A100/CodeLlama 对照表明，长共享前缀和较大批次更能摊薄开销，小批次或长私有后缀会减小收益。组批、私有读取和合并仍要计费；共享不足或净时延不合时，保留普通逐请求 Decode。该吞吐口径不含首 token，不代 TTFT 或尾延迟。

### TP-Aware：Ch37 Column 与 Row Parallel

两侧：在 [Ch37 Transformer 为什么组合 Column 与 Row Parallel](../../../../../books/part-04-training-system/37-tensor-parallel.md#transformer-为什么组合-column-与-row-parallel) 中，“这里的AllReduce是伪代码”开头、以“再交row-parallel down投影”结束的段 **之后**，标题“Attention 怎样切 Heads 与 Projections” **之前**。

> 当下游的 GPTQ act-order 要求不同的输入顺序时，若先按常规方式切 TP，再在运行时恢复这份顺序，就可能多做一次 AllGather。[TP-Aware v1](https://arxiv.org/html/2402.04925v1)对这对 MLP 投影可离线先按下游所需顺序排列中间 feature，再分片：上游 column-parallel 直接产出本 rank 所需的顺序，下游 row-parallel 的量化权重与分组元数据按同一映射交给消费者。若有逐元素 gate，两个生产分支须保持同一 feature 对齐；这不允许把重排穿过任意算子。省掉的是布局错配产生的 AllGather，末端仍要 SUM all-reduce。原文计时是指定 MLP shape 的简化 FP16 对照，不是 gated 量化服务或 Attention 的结果；重排不能合法折叠、消费者不接受布局或净收益不足时，保留原布局与显式转换。

## 归属及外部恢复点

- 02-08 北京时间：16 个候选家族中 15 个取同期 arXiv 原榜（12 个 New、3 个 Replace），1 个是 llama.cpp 两项当窗合入合并为一户；不按投稿日期或工件旧创意倒填。R644 只是署名/致谢/URL 文案，Qwen 是 README 提示框；不入候选。未发现需新增的窗内候选；这只覆盖实际公告和有界主题检查，不声称全机构无遗漏。
- Gemini：[同日管理层公告](https://blog.google/innovation-and-ai/technology/ai/google-gemini-update-sundar-pichai-2024/)也只确认 Ultra 1.0 产品可用性，[地区版产品公告](https://blog.google/intl/en-africa/products/explore-get-answers/bard-becomes-gemini-try-ultra-10-and-a-new-mobile-app-today/)的报告链接仍指向同一个不带 generation 的 GCS 对象。没有当窗精确版就不收为技术候选，不把后版实验照搬回 02-08；仅在早快照、可验的公开 generation 或有版本和日期的同期作者稿到达时重查技术修订。
- Hedgehog 只重开 ViT 与 Llama2/SAMSum 等具体新实验的首次公开日期，要求可验的对应版本；其他机构按 §2 明确的历史切片或具名原件恢复，停用的混元只在用户恢复后重开。以上不支撑缺口为零、当窗技术证据或 Books。
