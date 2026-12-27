# 2023-02-11 Daily 来源与准入校准

**窗口：** 2023-02-10，北京时间（UTC `2023-02-09T16:00:00Z` 起，`2023-02-10T16:00:00Z` 止，不含）。
**范围：** 当前写者负责 02-11～02-20；这份记录仅属于 02-11。正文、Books 判断和非作者验收未完。

## 当窗 arXiv 日公告

- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230210010000&to=20230210155959&output=json&filter=statuscode%3A200&fl=timestamp%2Clength&limit=20) 查 `arxiv.org/list/cs/new`，返回前 20 个 200 捕获。早期 [01:11:17Z 回放](https://web.archive.org/web/20230210011117id_/https://arxiv.org/list/cs/new) 页头实际为 `announced Thu, 9 Feb 23`，不能用捕获日期把其中条目算作 Fri 02-10 榜；该区别也不以捕获时分推算逐篇北京时间归属。
- [02:26:25Z 原榜](https://web.archive.org/web/20230210022625id_/https://arxiv.org/list/cs/new) 与 [02:34:53Z 复核榜](https://web.archive.org/web/20230210023453id_/https://arxiv.org/list/cs/new) 都显示 `announced Fri, 10 Feb 23`，单页 `1–440`；New #1–242、Cross-lists #243–274、Replacements #275–440。首份回放 HTML SHA-256 `dd0086575b53588439ad49cdfb6a28f1dd3b1300f11320eb9960d8e566f22c3d`。CDX 只定位回放；不使用 Catchup。
- 按原始 ID 去重；在本窗 New/Cross/Replace 里先收窄到语言模型、生成/多模态、训练与迁移、推理/并行/编译和 Agent/RAG，再有界浏览临近标题。标题查询包括 language model、prompt、transformer、diffusion、multimodal、retrieval、GPU、attention、parallel、quantization、in-context、embodied 等；不让关键词决定贡献。440 是宽表原始行数，不是逐条筛选队列；未打开受限主题题摘或全文，不作为候选或覆盖证明。
- DataCite 约定窗口查询第 [1](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-09T16%3A00%3A00Z+TO+2023-02-10T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) / [2](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-09T16%3A00%3A00Z+TO+2023-02-10T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=2) 页均已取回：各 300 项、共 600 个去重 DOI、`totalPages=2`。原始查询是发现与日期补证，不拿总数当 arXiv 当日新材料量，也不把登记时间当实际公告时刻。

## 首批准入独立校准请求

题摘已读自上述同期原榜；链接用于进一步核确版、版本史和首次公开。下表是拟议，不代表独立复核或证据审阅完成。

| 原件 / 原榜位置 | 建议 | 原约束 → 实际增量 → 待校准的取舍 |
| --- | --- | --- |
| [Toolformer v1](https://arxiv.org/abs/2302.04761v1) #192 | 拟入选 | 少量演示不能直接形成训练标签 → 以外部普通工具响应对后续 token loss 的改善筛选自标注 trace → 区分工具使用监督与工具运行/权限机制。 |
| [Q-Diffusion v1](https://arxiv.org/abs/2302.04304v1) #5 | 拟入选 | 迭代去噪器的激活分布随步变化 → 将不同时间步纳入 PTQ 校准 → 量化样本的抽样单元不只是输入图像；权重表示不等同低比特 kernel 已实现。v1 不采用后续 skip split 方案。 |
| [EVA v1](https://arxiv.org/abs/2302.04542v1) #112 | 拟入选 | 随机特征线性 attention 留下近似误差 → 用 control variate 表达精确和近似之间的差异，并提出线性近似变体 → 在复杂度目标下单独审近似误差而不是只看 big-O。 |
| [UniPC v1](https://arxiv.org/abs/2302.04867v1) #238 | 拟入选 | 少步采样以网络评价数计预算 → 预测/校正复用模型评价以提高求解阶数 → 用相同 NFE 比质量，不能假定同等端到端延迟。 |
| [FLS v1](https://arxiv.org/abs/2302.04440v1) #60 | 拟入选 | FID 等分布距离不能独立检查复制训练样本 → 在生成样本的特征空间拟合密度，分辨特定记忆与泛化情景 → 不把整体样本质量指标当泛化证明。 |
| [Offsite-Tuning v1](https://arxiv.org/abs/2302.04870v1) #241 | 拟入选 | 数据方不能拿完整权重、模型方拿不到任务数据 → 数据方在有损 emulator 上更新 adapter，模型方插回原模型 → 把代理训练与实际部署效果分开验收，不采隐私保证。 |
| [Re-ViLM v1](https://arxiv.org/abs/2302.04858v1) #231 | 拟入选 | Flamingo 式模型依赖参数保存视觉语义 → 为图像到文本加入外部检索和交错上下文 → 把模型容量与索引质量/测试重叠分开。 |

代表性排除建议：[#4](https://arxiv.org/abs/2302.04303) 医学分割的特定应用按标题出范围；[#51](https://arxiv.org/abs/2302.04415v1) 表转文本的 prompt planner/领域适配未给任务以外新约束；[#73](https://arxiv.org/abs/2302.04459v1) 事件论元角色的模板与全局约束绑定事件任务协议；[#170](https://arxiv.org/abs/2302.04712v1) CNN dot-product/图像分类加速，未建立与基础模型目标计算路径的联系。均不把应用结果当通用反证。[#240](https://arxiv.org/abs/2302.04869v1) 标明 CVPR 2022 updated version，暂不当首公开，待定点对照已公开版本是否有本窗实质增量。

尚需定点判断：#49 几何解释与投影采样、#53 表征指标与 RL 可迁移性、#54 在线对话排序、#69 数据质量自适应位宽、#153 生成反馈的执行验证、#210 silver-label 选择解释、#235 同源权重空间、#236 具身询问机制。Replace #354/#356/#363/#401/#414/#417/#435 按相关主题和修改信号查确版，仅比较会改变判断之处；无摘要的 Replace 不凭年份或版号直接排除。机构与触发来源未收口。

## 独立校准返回与作者恢复点

- Sartre 的[独立回执](ADMISSION_INDEPENDENT.md)通过首批 7 项，要求补 [#274 2302.04855v1](https://arxiv.org/abs/2302.04855v1) 和 [#51 后续撤回核对](https://arxiv.org/abs/2302.04415)。#274 作为新增阈边入选：共享 hierarchical VAE 容量时，一个全局率不告诉下游任务应选择哪一层；候选给逐层 rate 分解与分层预测边界，需核 rate 定义和是否足以说明可独立控制。它的 `registered=2023-02-10T01:57:51Z` 为辅助字段。#51 不把后续版本的撤回倒填 v1；v1 仍按表转文本任务增量不足排除。
- 首批 v1 提交戳（UTC）/同一编号 DataCite `registered`（各 `findable/arxiv.content`，均为 `2023-02-10` UTC）：Q-Diffusion `02-08 19:38:59` / `01:43:52`；EVA `02-09 10:16:20` / `01:49:47`；Toolformer `02-09 16:49:57` / `01:55:17`；UniPC `02-09 18:59:48` / `01:58:09`；FLS `02-09 04:57:27` / `01:47:14`；Offsite-Tuning `02-09 18:59:55` / `01:58:14`；Re-ViLM `02-09 18:57:56` / `01:57:55`。按[当年 arXiv 官方规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，此提交段的常规最早界为周四 `20:00 America/New_York`，即 `02-10 01:00Z`。各最晚登记界落于同一北京时间 02-10；与原榜相互支持，不宣称更精确时刻、不另宣称全球首披露渠道完整。
- 机构已核切片：OpenAI RSS 1492 项当窗无条目，官方 [ChatGPT Plus 发布页](https://openai.com/index/chatgpt-plus/) 特别补注 02-10 已扩展至美国外用户；仅地域开放事实，未说明模型、运行机制或可比评价，不作候选，日粒度也不支持更精确北京时间。Google [Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-09T16%3A00%3A00Z&published-max=2023-02-10T16%3A00%3A00Z&max-results=50) `totalResults=1`、没有下一页，唯一量子硬件稿（`2023-02-09T11:03:00.008-08:00`）超出项目范围，止于标题。Meta Newsroom 窗口 API 无新闻项，不等于 FAIR Research 目录。Hunyuan 按用户要求暂停，未访问。

## Replace 的实际差分

- #354 [COMPS v4](https://arxiv.org/abs/2210.01963v4) 与 v3 对照，确认新造无义词、替换引入句式和 miniCOMPS/GPT-3 的新控制，不是简单 camera-ready。#356 [Better Pre-Training v2](https://arxiv.org/abs/2210.04246v2) 相比 v1 删除 DDRP Eq.10 的位置投影，并同步收窄参数计数；没有新的独立 GLUE 性能证据。两项均拟作为本窗实质更版，不重复首发评分，受影响命题见 [EVIDENCE](EVIDENCE.md)。
- #363 [TPU-MLIR v2](https://arxiv.org/pdf/2210.15016v2) 对照 [v1](https://arxiv.org/pdf/2210.15016v1) 的 dialect、CastOp 与 §3.8 ONNX/TOP/TPU/codegen 数据路径，版本差见程序清单布局和文字，不见新增依赖的 lowering、算子语义或测量。#401 [Multimodal-CoT v2](https://arxiv.org/pdf/2302.00923v2) 对比 [v1](https://arxiv.org/pdf/2302.00923v1) 的双阶段及 Table 3，`decoupled training` 换成 framework、补部分定义与示例，原约束与关键对照 `91.76/70.53` 未变。#414 [Computation vs. Communication v2](https://arxiv.org/pdf/2302.02825v2) 对比 [v1](https://arxiv.org/pdf/2302.02825v1) 的 DP/TP 重叠假设、Fig. 5/9 和规模推断，版面移动和表意重排不构成新的硬件测量或结果；不能把旧跨节点通信结论重列。
- #417 [Expert LMs v2](https://arxiv.org/pdf/2302.03202v2) 相对 [v1](https://arxiv.org/pdf/2302.03202v1) 的原和专家路由/遗忘对比保留，差分主要是版头和断行。#435 [MRLA v2](https://arxiv.org/pdf/2302.03985v2) 相对 [v1](https://arxiv.org/pdf/2302.03985v1) 的近似递归、depthwise value 与 ImageNet/COCO 比较未改变；全 26/27 页范围下差分主要是重排实验附录、参考与短文字，不把不同分页读取的差异当新增。
- #240 [Rev-ViT v1](https://arxiv.org/abs/2302.04869v1) 有更早 [CVPR 2022 论文](https://openaccess.thecvf.com/content/CVPR2022/papers/Mangalam_Reversible_Vision_Transformers_CVPR_2022_paper.pdf#page=8)，可逆重计算与该版本强调的 15.5 倍显存、2.3 倍吞吐上沿已公开，不视作本窗首次。#51 [版本史](https://arxiv.org/abs/2302.04415) 明示 v2/v3 撤回，未据此说本窗 v1 已撤；v1 的局部任务组合仍不入选。
- [EVA 原 ICLR 匿名稿](https://openreview.net/references/pdf?id=KNGGA-JeK) 的核心机制和 WMT14 证据已由[非作者](ADMISSION_SUPPLEMENT_INDEPENDENT.md)核到。OpenReview 公开论坛、API v1/v2 均访问受限，两个精确论坛 URL 前窗 CDX 都空；暂只保留确实必要的早公开日期/版本差额，不拿当前会议信息推逐篇日期，也不冒充 Cover Gate 通过。

## 机构进一步恢复

- [FAIR Publications 本窗 05:38:34Z 实物](https://web.archive.org/web/20230210053834/https://research.facebook.com/publications/) 的十张卡片日期里没有 02-10；既有早于本日的卡片，也有晚于抓取的卷会日期，不能当作首公开。停在显示的十条与明确 Load More 路径，后续不以空或错误 HTTP 声称无遗漏。Newsroom 用 `Z` 明确时间界重查亦为空。
- [Google Research 02-06 近邻题录](https://web.archive.org/web/20230206211302/https://research.google/pubs/) 使用 [这份实际抓取的 JSON](https://web.archive.org/web/20230206211302/https://research.google/static/data/publications-dd98916a39a4ebf9a98874b445a9ed5935dc5b608962bec1365b9cbca1efe522.json)，完整 15,015 条，2023 年 71 条，SHA-256 `934f291cafb9894e79fc26de07880503db1276aa734c62fbc045f33280654159`。这只是窗前存量题录，字段没有日级，按本项目题目查漏不扫全学科。Self-Consistency、Recitation、Activation Sparsity、TGT、Supervision Complexity 和 GPU-to-CPU 的较早原发依据已在[具名日期核对](../daily-20230205/DISCOVERY.md#同期年级目录的具名日级核对)保留，未发现 02-10 对这些家族的新版公告。RepSet 缺首发原件只留原定点停处，不因同题录再次请求或作本窗新项。DeepMind 同期精确 CDX 空，[02-16 近邻旧 Blog 实体](https://web.archive.org/web/20230216145333/https://www.deepmind.com/blog) 不是本窗，也不补另一个研究源的覆盖。
- [Anthropic 03-14 Claude 原发布](https://www.anthropic.com/news/introducing-claude) 及 03-09 最近 Research 快照都在窗外，作为具名路线核对；没有本窗 Research/News 日期题录。 [Alibaba Cloud 04-11 产品首发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)与 Qwen 官方开放模型沿革给出具名 Qwen 路线的窗外早界；[小米披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)确认首个开源推理模型 MiMo 为 2025-04。均不泛化集团其它研究。
- [MiniMax 公司披露](https://ir.minimax.io/corporate-information/company-profile)支持窗前存在，当前页只提供沿革或后续内容；两个当窗 Blog CDX 空，不作不适用。[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 明确具名技术路线晚于本窗；DeepSeek 与 Kimi 的同期 CDX 复取空，组织 API 403 不规避、不取作范围零。ERNIE 官方 Blog 续试仍无当窗快照；有效默认仓分支零只限相应查询。Seed 官方公开论文页主要为动态列表，以年度接口四组真实空状态保留为当前回填边界。
