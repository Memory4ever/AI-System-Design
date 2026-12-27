# 2023-04-18 Daily：04-17 北京时间的首批校准

- 独立日窗 `[2023-04-16T16:00:00Z,2023-04-17T16:00:00Z)`。[CDX 实际 20230417010311](https://web.archive.org/web/20230417010311id_/https://arxiv.org/list/cs/new)实取[完整原件](20230417.arxiv.20230417010311.html.gz)，三段头是 `Mon, 17 Apr 23`，224 New / 41 Cross / 156 Replace。12 类查询按主线主题把相关架构、训练、并行、数据、检索、生成条件和评价分开浏览，只读安全范围内可能项的摘要，不把宽榜当逐篇关闭队列。跨列按 ID。
- OpenAI News RSS 1492 条与 [Google Research Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-16T16:00:00Z&published-max=2023-04-17T16:00:00Z&max-results=50)各按北京实窗为零。CDX 窗 `from=20230416160000 & to=20230417155959`、状态 200、每入口 limit 12，定位 OpenAI Research `20230416213852` 与 Google Publications `20230417073831`，两次定点重放 TLS 错。Meta 旧 Publications 命中 `20230416204636` 与 `20230417053234`，待正文。Anthropic Research/News、DeepMind Research/Blog、Meta 新站、Qwen/DeepSeek/Kimi/智谱 Research、文心 Blog CDX 200 空；Seed 超时，MiniMax 两路 TLS 错。以上不是机构无研究的断言。
- **MiniGPT-4 项目已定点恢复。** [04-17 01:05:07Z 实际项目捕获](https://web.archive.org/web/20230417010507id_/https://minigpt-4.github.io/)的[正文原件](minigpt-4.20230417010507.html.gz)可读，含作者、同名全文和机制图，明确链接原作者 PDF 与代码。对应作者仓[首个提交所存 PDF](https://raw.githubusercontent.com/Vision-CAIR/MiniGPT-4/f1a33af2274217f6d2b0bd60639a7e0e965392f0/MiniGPT_4.pdf)和最早窗内 [公开 fork](https://api.github.com/repos/Vision-CAIR/MiniGPT-4/forks?sort=oldest&per_page=12) 01:32:54Z、[仓 Issue #1](https://github.com/Vision-CAIR/MiniGPT-4/issues/1) 02:18:44Z 交叉核对。仓创建 04-15 22:17:09Z 仅是容器时间；主要开发提交在 04-16 22:04Z 后，已是北京 04-17。更早反查 04-15 至 04-16 15:59:59Z 同项目 URL 的 CDX 为空，不据此排除所有更早材料。[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2304.10592)登记 04-24 00:45:12Z 另记；本窗只处理具名项目及其首版正文，不许后版或公开权重确时。
- 智谱上一日记录中的 [01e6313 加载器变更](https://github.com/zai-org/ChatGLM-6B/commit/01e6313abf4122d789d6e68128856af52847b355.patch)在本窗口有提交线索。字面改动从 `load_checkpoint_and_dispatch` 转为先 `.half()` 再 `dispatch_model`，去掉旧 offload 参数，默认 device_map 不变；值得按兼容性变更定点核是否和 INT8 index 文件增删相互影响。尚缺本窗实际公开事件和问题边界，不能用提交时间直接落窗，也不重复前日局部 API 修订。

## 首批拟准入（均读完整同期榜摘要）

| ID | 明确增量与审阅边界 | Books 唯一对照 |
| --- | --- | --- |
| [2304.06762](https://arxiv.org/abs/2304.06762v1) RETRO / RETRO++ | 检索在预训练、微调、推理三个阶段有不同消费成本；需要相同基座/检索库和证据分层比较纯 GPT、后外挂与共训，保无收益任务和检索语料混杂。 | `TRAIN-PRETRAINING` Ch28 的检索条件进入预训；Ch76 只承接消费接口 |
| [2304.06767](https://arxiv.org/abs/2304.06767v1) RAFT | 不必对生成器反传 RL 损失；从多样本按 reward 排序再以选中样本监督微调，核 online/offline 刷新、采样量、代理分数和端到端成本。 | `TRAIN-RLHF` Ch31 |
| [2304.06939](https://arxiv.org/abs/2304.06939v1) Multimodal C4 | 网页图片的源顺序不保证和段落语义对应；以图文相似度做联合位置指派，将图像交错的训练格式与过滤、人工核验一起评价。 | `TRAIN-DATA` Ch27 |
| [2304.06941](https://arxiv.org/abs/2304.06941v1) AutoSparse | 直接屏蔽权重的更新会影响探索稀疏布置，掩码权重的梯度退火改变稀疏学习；以 accuracy/FLOPs 对照，不把稀疏 FLOPs 当设备 wall time。 | `TRAIN-PRETRAINING` Ch28 |
| [2304.06947](https://arxiv.org/abs/2304.06947v1) TimelyFL | 异步能消掉全局等慢设备，但快设备更新多、慢设备 stale；改变部分训练预算使参与与时效不同，核人口、主要面向交叉设备，不直接外推同构 GPU。 | `TRAIN-DISTRIBUTED-TRAINING` Ch36 |
| [2304.06962](https://arxiv.org/abs/2304.06962v1) Prompt 和 calibration | 单独有效的 prompt 与得分校准组合大多退步，核同模型和五任务的交互项，没证据不扩成大模型不应校准。 | `AGENT-PROMPT` Ch74 |
| [2304.06815](https://arxiv.org/abs/2304.06815v1) 静态分析帮助摘要 | 程序摘要模型不一定从上下文隐式提取状态和控制流；固定目标派生显式语义信息，比较提示已带检索样例与否，不涉及利用。 | `AGENT-CONTEXT` Ch75 |
| [2304.07087](https://arxiv.org/abs/2304.07087v1) patch diffusion | 用位置和全局内容条件让分块生成近似保持一致，核峰值内存、全量生成成本和边界效应。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 |
| [2304.07091](https://arxiv.org/abs/2304.07091v1) 视觉关系迁移反证 | 物体中心表示、引导 attention 或 memory 不能由单一图像域迁移成绩推得抽象 same/different；核跨分布而非平均。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.07219](https://arxiv.org/abs/2304.07219v1) TD-MPC 的重构训练 | 仅任务信号可能不足以稳定 latent；加观察重建约束，在相同动力学/控制消费者下评价样本效率，区分信息保真与策略收益。 | `MULTIMODAL-WORLD-MODELS` Ch25 |
| [2304.07193](https://arxiv.org/abs/2304.07193v1) DINOv2 | 实际 New 第 193 项；同无标签目标下比较检索清洗的数据入口，及大 teacher 向小模型交付冻结特征，在 image/pixel 读口和训练规模上分别测量。[Meta 原文](https://ai.meta.com/blog/dino-v2-computer-vision-self-supervised-learning/)同一家族，无需用其日标签覆盖当日榜。 | `MULTIMODAL-REPRESENTATION` Ch23；数据构造只作为视觉表征的上游 |
| [MiniGPT-4 同期项目论文](https://raw.githubusercontent.com/Vision-CAIR/MiniGPT-4/f1a33af2274217f6d2b0bd60639a7e0e965392f0/MiniGPT_4.pdf) | 冻结 ViT/Q-Former 与 Vicuna，只训单一线性读口；少量对话数据阶段改善初阶段不连贯，定性例不能推通用能力或推理净省。 | `MULTIMODAL-REPRESENTATION` Ch23，相邻消费者适配与视觉漏读 |

完整题摘代表性排除：[2304.06745](https://arxiv.org/abs/2304.06745v1)量化工作流以 CERN 探测触发器演示，未建立服务基础模型配置的可比结论；[2304.07007](https://arxiv.org/abs/2304.07007v1)对话游戏分类是研究路线，无受控实证或机制变更；[2304.07183](https://arxiv.org/abs/2304.07183v1)BPM position paper 无迁移证据。具名安全范围材料不下钻或纳入。重要修订待核 CoLT5、Sparks、Inseq 与已在另一真实首窗发现的 LayoutBench，不把旧机制作为本日新结果。

## 实际日期补查与修改判定

- [CoLT5 v1](https://arxiv.org/html/2303.09752v1)与 [v2](https://arxiv.org/html/2303.09752v2) §2 路由、相关工作、附录归一和评价说明定点比较：v1 的归一已经用于所有 token、独立 Q/KV/FFN 路由、训练放宽到 9k/8；v2 将归一明确写为第三步流程的一部分，归因补 CoDA、重述迭代 top-k，参数未改。榜注为加引文与澄清路由，未发现这次重发新增实质机制或受控结果。
- [Inseq v1](https://arxiv.org/html/2302.13942v1)与 [v2](https://arxiv.org/html/2302.13942v2)的段落变化集中于结论、致谢和贡献列表，没有把方法/案例改成另一个机制。[v0.4.0 发布对象](https://api.github.com/repos/inseq-team/inseq/releases/tags/v0.4.0)为 02-27 16:17:33Z，不是 04-17 软件事件。
- [LayoutBench v1](https://arxiv.org/html/2304.06671v1)与 [v2](https://arxiv.org/html/2304.06671v2)正文段落/图表文字成对一致，不承诺 PDF 元素逐字或像素一致。已知早版归属不变。[Sparks](https://arxiv.org/abs/2303.12712)本日榜属于旧家族，版本史最后到 v5；只记录范围排除，不浏览、复述或推断未读的潜在敏感内容，不声明修订无变化。
- Seed 年档四实读切片 US/CN 论文/博客 11/0/0/0；换 `PublishDate` 后 04-17 无，最近两界 02-20 与 05-25。报告 §2 仅许可这个按年份与 locale 的现行索引。

## 机构重放和次批核查

- 重放已补：OpenAI [04-16 21:38:52Z](https://web.archive.org/web/20230416213852id_/https://openai.com/research)的 HTML 解压可读，[保留原件](20230416213852.openai-research.html.gz)，Research Papers 最晚 2023-03-17；Google [04-17 07:38:31Z](https://web.archive.org/web/20230417073831id_/https://research.google/pubs/) [原件](20230417073831.google-publications.html.gz)为领域分类入口，无按日条目。Meta [04-16 20:46:36Z](https://web.archive.org/web/20230416204636id_/https://research.facebook.com/publications/)和 [04-17 05:32:34Z](https://web.archive.org/web/20230417053234id_/https://research.facebook.com/publications/)两 URL 200，读到[早](20230416204636.meta-publications.html.gz)和[后](20230417053234.meta-publications.html.gz)两个首屏，10 张卡标 2023-06-18～08-06，均有 Load More；不是空全目录或当窗首公开事实。阿里云 [通义原公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)日期北京 04-11，定点排除本日。
- [GH Archive](https://data.gharchive.org/2023-04-17-09.json.gz)补查 04-17 UTC 09 至 15 的连续七个小时，压缩流均校验可读到 EOF，行数依次 188938/188879/190783/229499/210572/208780/187696；匹配大小写归一的 `THUDM/ChatGLM-6B`、`zai-org/ChatGLM-6B`，`public=true`、`PushEvent`、`refs/heads/main`，无实体。该范围不覆盖整北京窗；发版、仓链接存在或作者时间均不代持有公开 Push Event。对 [01e6313 patch](https://github.com/zai-org/ChatGLM-6B/commit/01e6313abf4122d789d6e68128856af52847b355.patch)实读旧 `load_checkpoint_and_dispatch` 与 offload 参数、新模型 `.half()` 后 `dispatch_model`；没有可核特定权重格式和运行结果。只在公开事件与确版条件原件到手定点重开，不找任意现行版本补写首发。
- [06840](https://arxiv.org/html/2304.06840v1)、[06944](https://arxiv.org/html/2304.06944v1)、[07163](https://arxiv.org/html/2304.07163v1)已读完整确版题摘、受限对照和反例，在 §3/§4 纳入。[SEA v1 §2.3](https://arxiv.org/html/2304.07065v1#S2.SS3)确见局部归一与全局 top-k 稀疏合并，但作者明确复用自己 2022 ClusterEA 推理，本文为训练、推理和 UI 组合演示；未展示可归到新一项机制的可比结果，不按产品入口另记。边缘量化领域演示、窄任务及受限类型保持范围排除；不审读启用性细节。MiniGPT-4 以原时存档、固定树正文与边界定点深审；不把它的论文送审日当项目日。
