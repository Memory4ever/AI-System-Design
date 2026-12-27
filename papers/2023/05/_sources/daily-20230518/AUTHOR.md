# 2023-05-18 Daily 首批接力（北京时间 2023-05-17）

## 日期证据

- [当日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230517010000&to=20230517155959&filter=statuscode:200&fl=timestamp,original&limit=10) 找到 [01:00:33 UTC 原榜](https://web.archive.org/web/20230517010033id_/https://arxiv.org/list/cs/new) HTTP 200；[02:39:35 UTC](https://web.archive.org/web/20230517023935id_/https://arxiv.org/list/cs/new) 也返回实际原件。01:58:58 HTTPS TLS 报错，未用。采用原榜三段 `Wed, 17 May 23`，New 331、Cross 45、Replace 219，到 item595；主题只筛语言模型、训练/推理、Agent、检索及多模态。北京周三对应纽约周二晚。 [DataCite 当窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-16T16%3A00%3A00Z+TO+2023-05-17T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 812 登记、3 页，缓存取得 `2026-12-25T09:18:44.159981+08:00`，仅为日期/身份与其他主题补检的旁证。
- [Google Research 精确 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-16T16:00:00Z&published-max=2023-05-17T16:00:00Z&max-results=50) 一条、无下一页。[Using reinforcement learning for dynamic planning in open-ended conversations](https://research.google/blog/using-reinforcement-learning-for-dynamic-planning-in-open-ended-conversations/) `2023-05-16T12:22:00.001-07:00` 归北京 05-17；核心的多步对话规划通过对话轨迹做离线策略设计，与作者所链接的 [2208.02294](https://arxiv.org/abs/2208.02294) 同家族，博文未见新的模型版本或实验协议。只排除重复介绍，不裁 Google Pubs/DeepMind 独立目录。OpenAI RSS 本窗无条目。

## 首批准入提案

| 精确源 | 设计增量与证据边界 | 拟评分与 owner |
| --- | --- | --- |
| [Common Diffusion Noise Schedules and Sample Steps are Flawed](https://arxiv.org/abs/2305.08891v1) | 训练末端残留信号而推理从纯噪声开始，且 sampler 起点可错位；按零末端 SNR、预测目标、起点和 CFG 对齐，核明暗极端受限的实际对照。 | 3+2+2=7；`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 真实正文已经用同家族 v2 [DDPM](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) 说明零末端 SNR 和更新式；不用 v2 推断 v1 的推导内容。 |
| [AR-Diffusion](https://arxiv.org/abs/2305.09515v1) | 全部位置均匀去噪会浪费顺序结构；让左侧 token 更早去噪并引导右侧，核质量匹配和原文的步数速度比较是否真是墙钟。 | 2+2+2=6，`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| [StructGPT](https://arxiv.org/abs/2305.09645v1) | 模型不直接手写完整查询，先从外部结构化接口读可线性化的相关证据，再把推理输出交给下一轮；核工具/输入条件与单独的 ChatGPT 基线。 | 2+3+2=7，`AGENT-TOOL-CALLING`，有条件才提出 PRE；不是工具授权新协议。 |
| [SatLM](https://arxiv.org/abs/2305.09656v1) | LLM 负责声明式约束，既有求解器负责推出答案；程序结果只保证相对提交的规范，不保证约束覆盖和意图忠实。限普通算题/逻辑题，不研究密码基础或新增求解算法。 | 2+3+2=7，`AGENT-PLANNING` 或 `PLATFORM-EVALUATION-SYSTEM` 的既有唯一 owner，核真实正文后选一。 |
| [Pre-Training to Learn in Context](https://arxiv.org/abs/2305.09137v1) | 将任务相似的原始语料片段在预训练时组成 context 任务样本，使 LM 不必只在后训练遇到示例映射，核与同长度/同 token 预算随机预训的差异。 | 2+2+2=6，`TRAIN-PRETRAINING`。 |
| [Retentive or Forgetful?](https://arxiv.org/abs/2305.09144v1) | 把预训练与知识留存的关系放到可干预的知识类型、插入节奏和学习阶段对照，不把单次记忆成绩视为后续保真。 | 2+1+2=5，`TRAIN-PRETRAINING`。 |
| [Soft Prompt Decoding for Multilingual Dense Retrieval](https://arxiv.org/abs/2305.09025v1) | 单次检索覆盖混合语言库，需要对齐表示和分语言比较；英文 teacher 加平行文本蒸馏，不等没有跨语言监督成本。 | 2+2+2=6，`AGENT-RAG`。 |
| [Is a Video worth n×n Images?](https://arxiv.org/abs/2305.09107v1) | 以同一视觉 encoder 一次读按位置拼接的帧，减少每帧独立 encoding，但空间细节与时序语义可能丢失；核输入分辨率与计算预算。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION`。 |
| [Large Language Models are Built-in Autoregressive Search Engines](https://arxiv.org/abs/2305.09612v1) | 直接生成公开 URL 与检索器索引不同；需要把 URL 存在、答案支持和检索覆盖拆验，不把记忆拿到 URL 当外部新鲜检索。 | 2+2+2=6，`AGENT-RAG`。 |
| [SGP-TOD](https://arxiv.org/abs/2305.09067v1) | 用 symbolic 脚手架把对话状态填槽和策略建议分开，与 domain extension 的 schema 改动对照。 | 2+1+2=5，`AGENT-WORKFLOW`。 |
| [VisualGLM-6B](https://github.com/zai-org/VisualGLM-6B) | [官方日志](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md)标 05-17 发布；公开工件将 BLIP2-QFormer 桥接 ChatGLM-6B，用带权双语图文预训及长 VQA 适配。只保模型发布和接口事实，核做同题对比的可用证据，不假设同比精度。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION`；现 README 可能晚于发布，严分当时已公开与后来说明。 |

代表性排除：[AI-Augmented Surveys](https://arxiv.org/abs/2305.09620v1) 特定调查话题、缺失数据补全和分群结果不是通用语言模型训练或 Agent 的对照；不复述个人具体预测。 [MPI-rical](https://arxiv.org/abs/2305.09438v1) 把源程序中 MPI 函数及位置做预测，不运行证明语义、同步与性能，无训练/推理系统集体通信新机制；一般环境语法提示并非可执行分布式变换。Google 对话规划条目按同家族旧稿排除。`2305.09648` 的轨迹提示搜索仅限闭环仿真，需先定点核它是否给出了替换直接调参的可复用机制，不混入开放 Agent 权限与人类意图。

## 作者证据与补充判断

- 05-17 Seed：用 [官方 2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文／博客及 US／CN 四响应；`sub_article_list[].ArticleMeta.PublishDate` 按毫秒转北京时间，11/0/0/0、四份 `has_more=false`，当窗无条；不推断旧站同期存量。Meta、Qwen、Anthropic 和 ERNIE 的完整同期索引不能由现站或具名产物代表。
- VisualGLM 的 [公开 HF 历史](https://huggingface.co/api/models/zai-org/visualglm-6b/commits/main) 记录权重 `2023-05-17T12:41:56Z`、模型卡 `13:59:22Z`；[确版权重树](https://huggingface.co/api/models/zai-org/visualglm-6b/tree/c132406ae6779c6a6befb37fb65ebf61f869e8a6) 五个分片与 tokenizer；[确版 README](https://huggingface.co/zai-org/visualglm-6b/raw/983f3fee6ba38c3f8948aa7e113c21f096e2872a/README.md) 的 6.2B 语言部分/7.8B 总参数、30M 中文/300M 英文配对等权及长 VQA 调优都是发布方自述。实际存在的 LFS 树不等加载通过，commit 时刻不写成首次公开时刻；发布日期取作者日志及确版历史交叉。
- 补充拟入选 [Prompt-Tuning Decision Transformer with Preference Ranking](https://arxiv.org/abs/2305.09648v1) 原榜 New #323，确版 §3、表 1–3、图 2 比较冻结底座的轨迹提示搜索、无该排序的提示选择和不同更新方式。只取受测模拟控制上让少量偏好反馈选择条件轨迹、与更新模型参数分账的设计选择；偏好和提示预算非所有基线完全配对，不能证明等预算或真实控制安全。拟 2+1+2=5，仅报告。
- arXiv 十一篇采用 exact v1 PDF，关键方法、对照和反侧见正文 §4；未采用后续版本的实验或涉及任何扩展权限的声称。

## 相关修订

- #431 [WeLM v4](https://arxiv.org/pdf/2209.10372v4) → [v5](https://arxiv.org/pdf/2209.10372v5)：26 页各一份完整可解析，正规化正文词元对照只见作者新加 Xiaoyu Shen、版本号及首页日期变化；没有新训练/文本实验机制，排除重列。
- #463 [CREPE v2](https://arxiv.org/pdf/2212.07796v2) → [v3](https://arxiv.org/pdf/2212.07796v3)：20/24 页完整可解析。v2 组合划分仍依赖语料 caption 对象与关系解析；v3 新增 A.2/表 3 分语料三元组召回与精确率，并用 v3 图 4 分负例族显示组合差别。导出名称直接来自 parser，失败模式会把训练已出现组合放错组，直接影响 benchmark 声称。列重要修订，请一并独立校准。
- #559 [Unified Demonstration Retriever v1](https://arxiv.org/pdf/2305.04320v1) → [v2](https://arxiv.org/pdf/2305.04320v2)：23/23 页。v2 表 3 更新三项消融读数、增汇总列（全量 58.4、去 prompt 57.6、去多任务 58.3、去 rank loss 55.7、去自引导 56.5）；跨模型表 4 和未见任务表 5 数字基本相同。排序目标和自引导依然是主要正向项，去多任务后一个任务略高仍存在；没有新增任务人口或可归因的训练/上线边界，故不重列，拒绝将 camera-ready 等同于逐字未变。

## CREPE Ch66 PRE

建议唯一 owner `PLATFORM-EVALUATION-SYSTEM`。比较 [Ch66 的污染与可复现性](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) 的模板整族留出和扫描边界：已要求声明归组规则、做重叠检查，但此处缺人工校验**生成归组标签的解析器**，尤其召回不足造成训练见过的组合被误标为未见。拟接在模板族留出的段落之后，仅提案：

> 若“训练未见”的标签是从语料派生的，划分器也须有单独的验收集。例如先用场景图解析器从训练 caption 提取关系三元组，再把没有命中的组合划入“未见”；解析漏检会把训练中出现过的组送到未见侧。[CREPE v3 附录 A.2/表 3](https://arxiv.org/pdf/2212.07796v3#page=14)按三份语料各抽 20 条做人校，LAION-400M 三元组精确率 87.00% 而召回只有 39.55%。应按语料和关系类型记录精确率、召回与未能判定的比例，并对低置信划分复核或单列；样本召回不能推算全库错分率，未查出重叠不证明训练从未暴露，更不能给组合对照作无偏校正。

## 恢复点

候选 v1、发布与相关 Replace 已落实正文。[CREPE 独立 PRE](CREPE_PRE_INDEPENDENT.md)通过后主协调单独授权，Ch66 实写在模板族段之后、MMStar 之前，唯一 `SF-2023-ARXIV-2212-07796` 标记与数据边界已通过[独立 POST](CREPE_POST_INDEPENDENT.md)。[整日非作者回执](FINAL_INDEPENDENT.md)已通过，DeepSeek、MiMo 和 VideoQA 硬件口径已在日报同步；外部原件按 §5 定点重开。
