# 2023-07-08 Daily：增量与日级独立复核

复核者：Dalton（非日报作者）。结论：**通过。** [首批五项](INDEPENDENT_REVIEW.md#五项确版证据)、[两处 Books POST、格式与 notes](INDEPENDENT_REVIEW.md#两段窄位置独立-post)复用，不重审或修改。增量 11 个 New 的准入、评分、证据和 Books 分流均通过，三项确版修订及六组排除通过。#205 是初核唯一阻塞，现已[独立读回实际修正](#最终只读回-205)。以下记录供[主稿 §6](../../08/README.md#6-复核)引用。

## 11 个 New 的确版证据

| 公告条目 | 读回、代价和 Books 分流 |
| --- | --- |
| #90 [RecallM v1](https://arxiv.org/html/2307.02738v1#S3) · 5 | §III-B 先用时窗限制可读子图，再按关系强度和时序选入提示；§III-A 另有昂贵、周期性改写节点上下文的路径，不能当成完整版本历史。Table I 6,725 对是 GPT 自动评分的归一分，已观察到评委不一致；48.13/55.71/52.68% 和事后理想选择 68.26% 正确，不支持图优于向量或替换 Ch77。 |
| #91 [Dense Retrieval v1](https://arxiv.org/html/2307.02740v1#S4.T5) · 6 | Algorithm 1 先生成种子查询已有语料，再造问句和教师伪标签。Table 5 FiQA nDCG@10/R@100 的 .344/.684、.336/.671、.310/.660、.343/.638 均正确；末项只对召回标显著下降。需要外部语料、生成和适配，结果不是回答验收；不改 Ch76。 |
| #103 [PRD v1](https://arxiv.org/html/2307.02762v1#S3) · 6 | §2 独立偏好汇聚与互见讨论不同。Table 6 Vicuna80 的 GPT-3.5 对 Vicuna-13B 样本中，GPT-4/讨论/等权/加权是 .3500/.3675/.4375/.4625；Table 5 的 GPT-4 两温度随机顺序 .779 不超较强单评委。增加评委调用和上下文，不等事实性或稳定排序；不改 Ch66。 |
| #121 [VerifAI v1](https://arxiv.org/html/2307.02796v1#S4) · 6 | Table 1 的 .58/.88 是任务关联下的证据召回；Table 2 已知相关表 .75/.89，实际检回表 .91/.72，含不相关类与 PASTA 二分类计分约定，不是同条件净增益；没有独立重排对照，不推核验保证；不改 Ch76。 |
| #148 [Dense Recognition v1](https://arxiv.org/pdf/2307.02862v1#page=4) · 5 | 读 §3、Figures 3–4 和 Table 1。A-150 的 29.9/28.3/27.2 与另结构 SAN 32.1 可复读；消融 66,999/81,999/48,999 步并非完整 92,188 步，不可归因于单组件或用热图替分割结果；不改 Ch23。 |
| #191 [Pruning vs Quantization v1](https://arxiv.org/html/2307.02973v1#S5.T1) · 6 | Table 1 的 QAT/幅值剪枝比较固定名义存量与训练 epoch，ViT 4b 为 80.4/72.4，ResNet-50 2b 反向为 72.3/74.3。SNR 不替代任务，索引、scale、稀疏执行/HBM 未实测；不改 Ch49。 |
| #205 [Style Over Substance v1](https://arxiv.org/html/2307.03025v1#S4.SS2) · 6 | 40 个问题、12 条件和 5,280 个有序配对、Table 3 众包 Accuracy 1056/1030 与 GPT-4 1200/794 均正确。初核发现主稿写反长度偏差；§4.2 和 Table 3 支持偏长，短且正确 963、长且有多项重大错误 1030。已修正并读回，仍仅报告、不改 Ch66。 |
| #206 [Retrieval Data Importance v1](https://arxiv.org/html/2307.03027v1#S3.SS2) · 6 | §2 精确算法限可加效用的一类问题；一般效用用近似，验证计算另计。WikiFact Table 1b 与附录 Table 5 的原检索/重权/剪除 .333/.380/.392（LOO .358）同值；§3.2 正文却写 36.9%/37.7%，同意只采表，不改成事实性、在线加速或 Books 主张。 |
| #239 [Multi-valued Relations v1](https://arxiv.org/html/2307.03122v1) · 5 | 读 §§3–5、Tables 2–3。按关系的 100/50/50、首项精度和列表可达 F1 的区分成立；关系阈值法平均 F1 49.5，不从均值 P/R 反算、不签完整知识。只报告 Ch5 可用的探针边界。 |
| #245 [Distilling Vision-Language v1](https://arxiv.org/html/2307.03135v1#S4) · 6 | 比 Food101 同师生的不同损失，Tables 1–2 的 MSE .24/1.29 对 OOD 零样本 17.0/30.5；多个损失同改，不支持误差提高导致泛化或泛化到任意读口。训练、教师编码及下游验证分计；不改 Ch23。 |
| #250 [VideoGLUE v1](https://arxiv.org/html/2307.03166v1#S5.SS2) · 6 | Table 5 Charades CoCa/CLIP 19.6/41.5，Table 6 低秩 45.8/44.2，AVA 同表 26.6/24.5；冻结多层表征仍训练 pooler，低秩表仍训练适配器和任务头。Figure 3 的 trainable FLOPs 不是总成本，不从任务排名改 Ch23/66。 |

## 九对 Replace 与主题停止

逐一从[当期原榜](https://web.archive.org/web/20230707041818id_/https://arxiv.org/list/cs/new)定点重取 11 个 New、9 个 Replace 的档号和组；修订按 arXiv 历史对齐旧/新确版，实际对读 18 份 PDF 的差额与支持处。以下是修订资格，不重新给旧家族评分。

- **采用 #324 [v1](https://arxiv.org/pdf/2205.10176v1) → [v2](https://arxiv.org/pdf/2205.10176v2#page=12)**：原 124.38 MB 放置曲线及另一被排除负载最高 60% 故障都已在旧版。新 §§5.1、Figures 7–8 才给双区可达硬门与可跨区本地偏好；功能分析是 mock，不外推服务可用性或 LLM 时延。
- **采用 #350 [v1](https://arxiv.org/pdf/2211.02499v1) → [v2](https://arxiv.org/pdf/2211.02499v2#page=5)**：旧 Table 5 是中文输出，不是新表。v2 Table 5 的前三列同为 211M，0.32/1/30 秒及 AL 1443/1870/5766 ms，另有 343M 列不能混入；§3.1 Table 2 的德→英 BLEU 32.3/34.0/36.4，同容量不等同权重，AL 不等端到端墙钟。
- **采用 #362 [v1](https://arxiv.org/pdf/2212.09811v1#page=7) → [v2](https://arxiv.org/pdf/2212.09811v2#page=12)**：旧版已有约 80% 裁剪后 spBLEU 降 1.75/.53；新 Table 6 对完整模型的 SacreBLEU 输出/参考长度比例偏移约 +.16/+.04，按语言资源分层；不认 EOS 专家或 GPU 结论。v3 的 09:53:20Z 是稿件提交，晚于可读榜，不把它倒入本次已定版的事件。
- **不再收 #342 [v1](https://arxiv.org/pdf/2209.13802v1#page=6) → [v2](https://arxiv.org/pdf/2209.13802v2#page=5)、#349 [v3](https://arxiv.org/pdf/2210.14896v3) → [v4](https://arxiv.org/pdf/2210.14896v4)、#408 [v2](https://arxiv.org/pdf/2305.01645v2#page=17) → [v3](https://arxiv.org/html/2305.01645v3#A6.T11)**：#342 旧 Table 4/新 Table 1 已同报 DeiT-S 两个工作点，满批吞吐与单图时延方向相反；#349 两版均 17 页，普通数据计数 14M/1.8M 和相关表的角色未改变，不审范围外内容；#408 Table 11 的 49.5/54 GPU 小时/22k 与 41.4/54 GPU 小时/59k 旧版已有，Table 10 的制品摊销口径也未改变。
- **不再收 #436 [v1](https://arxiv.org/pdf/2306.04637v1#page=1) → [v2](https://arxiv.org/pdf/2306.04637v2#page=1)、#455 [v1](https://arxiv.org/pdf/2306.16564v1) → [v2](https://arxiv.org/pdf/2306.16564v2)、#484 [v1](https://arxiv.org/pdf/2307.02472v1) → [v2](https://arxiv.org/pdf/2307.02472v2)**：#436 v2 给原实验代码入口，未变方法和评测预算；[作者仓 main 历史](https://github.com/allenbai01/transformers-as-statisticians/commits/main/)九条提交时间都在 07-05 22:04:56–23:03:47Z，查无 tag；Git 时间不证首次公开，只记原实验实现入口，未复现或新增实测。#455 两份 18 页按空白规范化比较只变题名及印刷标识；#484 两份 18 页各 9,725 个提取词，差分只含 arXiv 版号和版头日期，不代表所有附件逐字节相同。

公告口径仍是北京时间 07-07、UTC `[2023-07-06T16:00:00Z, 2023-07-07T16:00:00Z)`；[前榜及两次后榜哈希](INDEPENDENT_REVIEW.md#窗口与题名排除)为 260 New/36 Cross/188 Replace，非提交时间。抽核覆盖架构/训练、在线推理/运行时、多模态、检索与 Agent 的登记主题；旧三个题名排除外，定点复核 Cross #285 [题摘](https://arxiv.org/abs/2307.03008)：专用 OCT 医学影像分割，非通用视觉骨干；#295 为领域 CT 图像，#264 范围外，仅题录、不展开。不把 Cross 算第二次首公开，也不把 484 条扩大成逐篇深审队列。本窗 12 个登记专类的精确 200 CDX 无记录不等零篇，以同期 CS 原榜和实质主题停止为依据；未用 Catchup。未发现尚需扩审的其他具名主题或 Books 差额。

## 14 行来源：核定范围和恢复点

| 来源 | 实查结果及未覆盖边界 |
| --- | --- |
| SRC-OPENAI | [首批独核](INDEPENDENT_REVIEW.md#两个机构的关闭边界)已确认 RSS 1,481 条、Viable 唯一窗内为采用案例；旧 Research 精确空，仅关闭实际 RSS 及原件，具日旧目录或作者原件再开。 |
| SRC-ANTHROPIC | 两历史 News/Research 精确键均返回有效空；[Claude 2 官方正文](https://www.anthropic.com/news/claude-2) 07-11 窗外，等具日旧目录或具名技术原件。 |
| SRC-GOOGLE-AI | [首批](INDEPENDENT_REVIEW.md#两个机构的关闭边界)的 July Blog / CodeVQA 六月确版去重成立；同窗 Pubs JSON 15,017 卡、295 张 2023 卡只有年，旧 DeepMind Publications 无可读精确回放。仅在具日目录或具名原件到达时重开。 |
| SRC-META-AI | [FAIR 原根回放](https://web.archive.org/web/20230706183443id_/https://research.facebook.com/)八份实际解析：五份 13 链同哈希 `0faaef88536c`、三份壳。Pose-Guided、Fast Point Cloud 和 PAIR 有先行作者版本；另以 PAIR [出版记录元数据](https://api.crossref.org/works/10.1162/tacl_a_00580)的 `published-online` 2023-08-07 排除正式版，非用 DOI 入库时间。CM3Leon 官方日期 07-14。两代 Publications 精确查无，另一旧别名超时不算空；仅关闭首页三项，以具日旧目录或新确版重开。 |
| SRC-QWEN | [官方仓当窗](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z)空，旧首页精确键无 200；DocOwl 已单独归家族，等同期 Qwen 目录/技术原件。 |
| SRC-DEEPSEEK | [DeepSeek-Coder 作者仓当窗](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z)空，旧根无回放；受阻而非不适用，等同期具日技术记录。 |
| SRC-MOONSHOT | [Kimi-K2 作者仓当窗](https://api.github.com/repos/MoonshotAI/Kimi-K2/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z)空，博客旧键无回放；等同期具名研究目录或作者原件。 |
| SRC-TENCENT-HUNYUAN | 用户授权暂停，未访问、未替代；只有解除暂停才重开。 |
| SRC-ZAI | [ChatGLM2-6B 作者提交列表](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z)确见 9e18d61（08:09:05Z）与 aa525ab（14:44:33Z，README 补教程）。HTTP 补丁 403 后从作者 Git 仓实读 9e18d61：依赖、文档及 Streamlit 演示变化；新 demo 跨轮保存并传回 KV，用的是 [07-04 确版已实现的 `stream_chat` 接口](https://huggingface.co/zai-org/chatglm2-6b/blob/31d45da2d8f14e55f459e15da7e5e57e32dd1e93/modeling_chatglm.py#L1035)（[07-05 历史主页](https://web.archive.org/web/20230705071028id_/https://huggingface.co/THUDM/chatglm2-6b)已有匹配版本）。不算新增模型、独立引擎或公开 release。旧 Research 精确无；须有具日技术公告或具实质差额的确版再开。 |
| SRC-BYTEDANCE-SEED | [英文官方论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)（US），重计论文 11、博客 0，均已到尾，论文时间夹 06-13 / 08-28。现目录回填不是同期档；等具日原版或具名首发。 |
| SRC-BAIDU-ERNIE | `develop` / `release/v1.5` 同窗 API 均空，[现行发布](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)唯一 ERNIE 4.5 在 2025-06-30；旧博客键无 200，等同期具日技术档。 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首代开放推理模型在 2025-04，只对 MiMo 模型线本窗不适用。 |
| SRC-MINIMAX | [MiniMax-01 作者仓同窗](https://api.github.com/repos/MiniMax-AI/MiniMax-01/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z)空，英文博客精确键无 200；只关闭点检入口，等具日同期技术原件。 |
| SRC-ARXIV | 目标真实公告、11 项增量、九对确版、首批五项和题名停点均有实际回读。来源切片已处理；#205 的原有证据问题已关闭，不计入外部缺口。 |

## 最终只读回 205

实际读回[主稿 §4 的 #205 段](../../08/README.md#style-over-substance-v1)：「众包的准确性 Elo 仍偏向长答案：短且正确为 963，低于有多项重大事实错误的长答案的 1030。」与前次独立核对的 v1 §4.2、Table 3 同列同人口，纠正了原句的方向错误，保留其余口径与仅报告处置。本次只核这一处落盘差额；不重扫来源、重验另 18 个家族或重读 Books。

至此无剩余可执行阻塞。主稿状态、§1、§2 的 SRC-ARXIV 行及 §5–6 同步为本窗完成。外部保留不用于候选、正面证据、Books 或无遗漏保证；有新原件仅重开受影响行。
