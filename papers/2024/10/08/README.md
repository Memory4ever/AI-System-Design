# Daily Research — 2024-10-08

**规范：** V3
**窗口：** 2024-10-07 ～ 2024-10-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:09:54+08:00

## 1. 结论

- **把训练的数据分区同服务选择分开。** SmallTalk LM 在训练前协调语料归属，再各训完整专家，服务按可见前缀只选一路。LoRC 在 KV 的生产侧改变表示维数，压缩率、位置运算和实际消费另验。
- **选帧、算力与证据。** DyDiT 的 timestep 宽度可提前确定，空间 token 路由仍读取实际状态。Frame-Voyager 以任务相关帧组改善消费效率，但未看见的事件不能由更好的选择器恢复。
- **用不同量尺回答不同问题。** TICK 的逐条核对项与最终任务成效分开。固定题集的未来运行预测区间也不代抽换测试人口后的不确定性。先核验精确原文的公开、重要实质修订与部署日期角色。 本窗审阅 77 个材料家族，加查已恢复的 arXiv 官方期次。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 10-03→10-08、[API](https://developers.openai.com/api/docs/changelog)以及 [Python v1.51.1](https://github.com/openai/openai-python/releases/tag/v1.51.1)、[发行包](https://pypi.org/pypi/openai/1.51.1/json)和旧轮。 | 已检查 | 该版本的两个执行差额原件可核，未猜当时全接口。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 09-19→10-08、[API log](https://docs.anthropic.com/en/release-notes/api) 10-03→10-08。 | 受阻 | 当前可见公告日期已查，完整历史研究日段未恢复。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/) 09-26→10-09、[Research 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 10-04→10-09。 | 受阻 | API 有日期夹界，Google Research 年目录不能证明当日范围全；不请求停点身份。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[作者博客 p10](https://ai.meta.com/blog/?page=10) 10-04→10-09，核 Movie Gen 同族早公开。 | 已检查 | 所见段本日无独立新技术；旧档仍只按可见界。 |
| SRC-QWEN | [作者 p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/) 09-19→11-12。 | 受阻 | 原博客具日段闭合，完整工件日索引未恢复。 |
| SRC-DEEPSEEK | [研究主页](https://www.deepseek.com/)与[公开 API 日志](https://api-docs.deepseek.com/updates/) 09-05→12-10。 | 受阻 | 本窗缺同期研究目录和可读具名原表。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[具日 Changelog](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04 加[组织](https://github.com/MoonshotAI)。 | 已检查 | 相邻联网搜索和开发平台日期夹界。 |
| SRC-TENCENT-HUNYUAN | 用户停止整源，本窗未发请求。 | 受阻 | 只在用户解除后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[新闻 p3](https://www.zhipuai.cn/zh/news?page=3) 09-12→10-28、[release](https://docs.z.ai/release-notes/new-released)、[CogVideo 窗口 PR](https://github.com/zai-org/CogVideo/pulls?q=is%3Apr%20updated%3A2024-10-06..2024-10-08)。 | 受阻 | 查询实返回无匹配，不代表旧研究目录已回齐。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、[官方 2024 年过滤](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)两类型 0→20→40。 | 受阻 | 先查默认 0／2，再核官方 US locale 的 47／2，声明 52／31；可见旧件 Oct03→Oct09，未返部分不能证明日档。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方版本](https://github.com/PaddlePaddle/ERNIE/releases)与 [sitemap](https://ernie.baidu.com/sitemap-0.xml)。 | 受阻 | 当年具日研究目录未恢复，当前版本和站点不能替。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)、[仓库](https://github.com/XiaomiMiMo/MiMo)与[首次精确原稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 现登记对象首次可证为 2025。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[工程](https://agent.minimax.io/docs/techblog)、[官方仓](https://github.com/MiniMax-AI)与双语 news p9–10。 | 受阻 | 当日历史具时清单未恢复。 |
| SRC-ARXIV | [10-07T10:16:13Z 官方原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)457 New、72 Cross、391 Replacement；与[公布排程](https://info.arxiv.org/help/availability.html#announcement-schedule)、cs 月档、DataCite 分页交对。 | 已检查 | 还原 920 个唯一公告身份，按主线题摘和重要修订筛选。四项已见同题较早来源信号的首次公开归属保留。 |
| SRC-OPENREVIEW | 现原件由可访问 arXiv 或一方渠道取得，定点只核对四项早稿线索。 | 受阻 | 已有来源触发浏览验证或既有停止；四项角色与恢复边界见 §5。 |
| 表外：[Inflection AI](https://inflection.ai/blog/enterprise) | 具名触发的 10-07 作者全文及后到 Gaudi 技报，Intel 合作方链接另核。 | 已检查 | 原作者发布可见；Intel 路由 403 已停，性能宣称未采。 |
| 补检：[DataCite](https://api.datacite.org/dois) | 原官方注册客户 arxiv.content，具时注册和精确版本事件短语查询。 | 已检查 | 只当辅助事件，角色和分页详侧记。 |

[来源范围、日期及停点](../_sources/daily-20241008/SOURCE_NOTES.md) · [精确论文身份、重要修订与排除](../_sources/daily-20241008/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Python 1.51.1：响应读型和回退乘幂边界](https://github.com/openai/openai-python/releases/tag/v1.51.1) | 2024-10-07 | 显式请求布尔时解析原响应正文，指数退避在乘幂前先限制输入。 2 + 1 + 1 = 4 | 已关闭 | 仅报告 |
| [Inflection 3.0：面向企业托管和单独的商业 API 发布](https://inflection.ai/blog/enterprise) | 2024-10-07 | 界定公开宣告的商业 API 和企业 Gaudi/Tiber 部署选项，给同版本的渠道起点。 1 + 1 + 1 = 3 | 已关闭 | 仅报告 |
| [TaCIE：先拆任务要求，再受控合并与加深](https://arxiv.org/html/2410.02795v1) | 2024-10-07 | 背景、目标和规则的改写传播可以分别核验，避免把更长提示当更复杂。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [StateAct：保留目标和环境状态的本地账](https://arxiv.org/html/2410.02810v1) | 2024-10-07 | 同一普通模拟中可拆测重复注入目标、保持局部状态与已有 ReAct 的差。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SAC-KG：候选三元组和负责扩图的规则分开](https://arxiv.org/html/2410.02811v1) | 2024-10-07 | 低层错误会传播给下层扩展，用分层验证和剪枝检查图扩展成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [游戏测试：分开扮演玩家与排序关卡难度](https://arxiv.org/html/2410.02829v1) | 2024-10-07 | 自动策略不能覆盖真人动作分布，仍可受控试验能否给局部难度排序。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Unlearning 评测：保留集与遗忘集并非互不依赖](https://arxiv.org/html/2410.02879v1) | 2024-10-07 | 遗忘目标和测试询问格式须分开，目标和保留事实存在关系时双侧评分尤其不足。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLaMA-Berry：用完整解自我修改和成对排序](https://arxiv.org/html/2410.02884v1) | 2024-10-07 | 树节点保完整候选，修改动作和比较器分工，避免用单个步骤打分代最终答案。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AnaDP：按受测参数敏感性分配噪声](https://arxiv.org/html/2410.02912v1) | 2024-10-07 | 隐私记账须与调参下游指标分开，分配噪声位置改变代价而不会许可删去隐私预算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLMCO2：分离硬件和请求组成的能耗模型](https://arxiv.org/html/2410.02950v1) | 2024-10-07 | 同一总 token 预算可能由不同 prefill/decode 和通信链消耗，不能套统一碳价。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉调色蒸馏：比较工具序列与实际画面](https://arxiv.org/html/2410.02952v1) | 2024-10-07 | 同一调色意图允许不同编辑链，离线链相似度和最终输出偏好须分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Refined LLC：把权重分支和数据人群分开做读出](https://arxiv.org/html/2410.02984v1) | 2024-10-07 | 不同头的变化可以分别用局部参数和限定序列人口读作训练过程诊断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Guided Stream of Search：在训练中区分路径与操作序列](https://arxiv.org/html/2410.02992v1) | 2024-10-07 | 最优路径和必要探索可共同进入训练轨迹，优化时把操作段分给不同信用。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [n-gram 可表达性与有限训练可学性](https://arxiv.org/html/2410.03001v1) | 2024-10-07 | 同一随机 n-gram 生成器可用分布散度检查不同表示提取条件历史的能力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FastAdaSP：音频相邻合并分稠密和稀疏任务](https://arxiv.org/html/2410.03007v1) | 2024-10-07 | 频繁相邻位置可按模型所读信息加权合并，同一压缩比对 ASR 与 QA 成本不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Causal kernel descent：对因果序列给条件近似构造](https://arxiv.org/html/2410.03011v1) | 2024-10-07 | 可以在可描述的低维递推生成过程里，分开 causal prefix 的可识别性与训练得到性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DocKD：文字教师和文档版面学生分工](https://arxiv.org/html/2410.03061v1) | 2024-10-07 | 从可读文字制备问题、实体和标签，再由学生消费图像，需区别教师事实与布局可见性。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [视觉问答：文字图像顺序是输入合同](https://arxiv.org/html/2410.03062v1) | 2024-10-07 | 同一内容和示例池，图文放置位置仍可能改变模型选择题结果。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CommonIT：分组抽样与同组梯度更新改变训练](https://arxiv.org/html/2410.03077v1) | 2024-10-07 | 数据总集合相同，batch 内任务共性、分区随机顺序仍会改变采样与更新位置。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [参数受限语言模型：把词料差异写进有效数据量](https://arxiv.org/html/2410.03083v1) | 2024-10-07 | 质量代理的拟合可以帮助小模型优先选料，仍须对真实样本质量和域迁移分开验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LoRC：按下游敏感度代理分配 KV 低秩预算](https://arxiv.org/html/2410.03111v1) | 2024-10-07 | 在生产侧分解 K/V 投影的小表示时，逐层相同 rank 不是唯一开销选择。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ProcBench：把流程前缀、末结果和错误位置拆开](https://arxiv.org/html/2410.03117v1) | 2024-10-07 | 最终答案可对但不遵循规定步骤，前缀指标可诊断最早偏离。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ARB-LLM：交替调整量化中心、比例与二值权重](https://arxiv.org/html/2410.03129v1) | 2024-10-07 | 二值近似形状可用校准激活及行列不同缩放，而不只调整统一阈值。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AIME 原版：用职责不同的评委改进普通代码评价](https://arxiv.org/html/2410.03131v1) | 2024-10-07 | 在相同的生成预算下，可以测把理解与诊断问题拆开是否减低评委的漏判。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SWAP：区分可生成的步骤与有根据的状态转移](https://arxiv.org/html/2410.03136v1) | 2024-10-07 | 在图式数学和语言推理里，候选动作、状态预测、对比评分是三个接口。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MMPO：每个配对的评分差用于软监督](https://arxiv.org/html/2410.03145v1) | 2024-10-07 | 同一偏好方向但置信强度不同，给每一对单独目标，而非全体统一 label smoothing。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CLIP 视觉编码器的对象误读可独立检测](https://arxiv.org/html/2410.03176v1) | 2024-10-07 | 把视觉底座配对错误与语言生成错误分开可缩小诊断对象。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [EXAQ：以指数输出误差选低比特 logit](https://arxiv.org/html/2410.03185v1) | 2024-10-07 | 已有 GEMM 低位化后，分母归约可以按量化值组合查表，归一化仍计费。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PSO：使已经蒸馏的少步模型直接接受偏好比较](https://arxiv.org/html/2410.03190v1) | 2024-10-07 | 保少步 sampler 的目标分布比较，可独立验是否需要先重训慢 teacher。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [大工具库的预检索和工具调用分开](https://arxiv.org/html/2410.03212v1) | 2024-10-07 | 先缩小 API 文档集合再选工具，可以独立按召回排名、预算及下游正确性评估。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Frame-Voyager：学习给问题选一组帧](https://arxiv.org/html/2410.03226v1) | 2024-10-07 | 同样帧数下，候选组的联合回答作用与逐帧语义相似度不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HonestCoder：仅在置信度过线时显示代码候选](https://arxiv.org/html/2410.03234v1) | 2024-10-07 | 多抽样之间的相似度可作为是否交付的传感器，正确性仍要按执行标签衡量。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [专家标注：专业能力 benchmark 不能替标注准确](https://arxiv.org/html/2410.03254v1) | 2024-10-07 | 在不同采样任务中分别比较自动标签、真人参照、额外模型交互和成本。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AdaptBPE：词表新增单元可以改变编码起点](https://arxiv.org/html/2410.03258v1) | 2024-10-07 | 将新 token 放在末位与使其在编码可达不同，最长初始片段匹配会改变 merge 候选。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#bpe从最小单元逐步合并) · 既有合并可达性和编码规则边界 |
| [翻译评价需分别提供源文、参考和评分约定](https://arxiv.org/html/2410.03278v1) | 2024-10-07 | 同一批译文更换评价侧输入，排序变化不等翻译器能力改变。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Grounded-VideoLLM：从整体语义中分出时间边界](https://arxiv.org/html/2410.03290v1) | 2024-10-07 | 把普通视觉编码和时间对齐信号分责，可独立检查事件边界而不只判断回答。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Zero-NatVer：显式对齐证据块再给逻辑标签](https://arxiv.org/html/2410.03341v1) | 2024-10-07 | 声明和证据先对齐再组合算子，可以人工定位错误来自支持文字还是算子判分。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [扩散潜抽象：同一噪声状态分叉的条件不确定性](https://arxiv.org/html/2410.03368v1) | 2024-10-07 | 不同噪声时钟中可保存不同范围的粗细潜在信息，不能把每次生成当同样支持。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MART：按任务有效性学习轨迹检索](https://arxiv.org/html/2410.03450v1) | 2024-10-07 | 离线语义相似并非真实交互帮助，受控模拟反馈可训练保留有用步骤。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DyDiT：按时步改变宽度、按局部 token 改变 MLP 计算](https://arxiv.org/html/2410.03456v1) | 2024-10-07 | 预知的去噪时钟可以提前准备算子，输入相关的 token 路由仍在运行时。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Auto-GDA：对 grounding verifier 的目标域作合成适配](https://arxiv.org/html/2410.03461v1) | 2024-10-07 | 将目标域证据、合成标注、标签置信分别纳入轻量 NLI 适配。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图结构 masking：用随机节点特征缩放隐式图核](https://arxiv.org/html/2410.03462v1) | 2024-10-07 | 只在图核可近似因子分解并与线性注意力兼容时，避开稠密的 pair mask。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [评测重复：用未来重复均值预测区间](https://arxiv.org/html/2410.03492v1) | 2024-10-07 | 同一固定题集的模型应答波动与换测试人口的统计不确定性分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [文本或代码：按同一任务分别测两种解题路](https://arxiv.org/html/2410.03524v1) | 2024-10-07 | 选代码有局部强项，先选路的判断和真实执行成功不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SmallTalk LM：先分区训练语料，在线每条只选一个完整专家](https://arxiv.org/html/2410.03529v1) | 2024-10-07 | 离线语料分配与在线看到的短前缀分责，训练专家不共享逐步梯度。 3 + 2 + 2 = 7 | 深入完成 | 整合 `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#组合兼容-dense-experts-与同一-checkpoint-破对称是不同起点) · 书稿实际增段、非作者写后通过 |
| [扩散 U-Net 特征：先核所读分辨率和更新段](https://arxiv.org/html/2410.03558v1) | 2024-10-07 | 不同噪声位、模块顺序及空间重采样改读出的判别信息。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MemVR：在受限层把原视觉特征交给解码 FFN](https://arxiv.org/html/2410.03577v1) | 2024-10-07 | 已有图像信息可在置信不稳处再次读，但不把输出熵直接当真实视觉错误。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [离散扩散：强度随状态变化的 Poisson 积分](https://arxiv.org/html/2410.03601v1) | 2024-10-07 | 离散反演可以分别计算近似强度和求解离散化误差，不照搬连续步长结论。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TICK：按用户指令生成逐条核对项](https://arxiv.org/html/2410.03608v1) | 2024-10-07 | 定义评价条目、实际判分与用评分重选答案分别验，避免把一个平均分当所有约束满足。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [端侧 LLM：分开 prefill、decode、功耗和硬件运行条件](https://arxiv.org/html/2410.03613v1) | 2024-10-07 | 相同模型名在不同运行时、位宽和设备上的速度要按各阶段重新测。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LS-Imagine：短步转移和想象跳转保不同条件](https://arxiv.org/html/2410.03618v1) | 2024-10-07 | 同一普通游戏里把预测一步与跳到更远交互状态分别训练和计成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [个体偏好对齐：用有限交互推断生成偏好](https://arxiv.org/html/2410.03642v1) | 2024-10-07 | 个体喜好的训练信号与多数评委平均标准不同，可在多轮和冷启动分别核。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GenSim2：仿真任务生成与实际机械迁移分开](https://arxiv.org/html/2410.03645v1) | 2024-10-07 | 受限可执行示例做训练，源模型产出任务的比例不等机器人真行为。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉与文字参照：用互换输入测冲突而不替答案](https://arxiv.org/html/2410.03659v1) | 2024-10-07 | 相同证据的不同模态排列可监测内部知识冲突，置信度和正确性应分列。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Peer-Review Distillation：学生错误与多个教师评语对齐](https://arxiv.org/html/2410.03663v1) | 2024-10-07 | 先测学生真实错误，再要不同教师为这些错误生成解释与反评。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TensorGPT v2：把压缩制作和端侧重构分别计量](https://arxiv.org/html/2307.00526v2) | 2024-10-07 | 以前端高配置压缩、端侧只重构当前 token 向量，比较离线包和真实在线路径。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MAP v4：规划树宽度／失败类型的局部对照](https://arxiv.org/html/2310.00194v4) | 2024-10-07 | 把受限模拟规划中的树预算和各模块失败分别测，寻找正确性瓶颈。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Dense X v3：细粒度命题新增人工质量分账](https://arxiv.org/html/2312.06648v3) | 2024-10-07 | 用检索更细的命题要另外检查能回源、最短陈述和独立可读性。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Divide-or-Conquer v2：把拆题的训练效应另行核验](https://arxiv.org/html/2402.15000v2) | 2024-10-07 | 新增在相同推理结构中比较静态和动态分解、以及专学分解对解题能力的影响。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ScatterMoE v2：新增 Mixtral 整模型推理对照](https://arxiv.org/html/2403.08245v2) | 2024-10-07 | 用普通 Mixtral 验证已有不填充散布实现的具体兼容、局部端到端表现。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DeFT v3：加 GPU 和 MHA／GQA 的定点消融](https://arxiv.org/html/2404.00242v3) | 2024-10-07 | 树 KV 共享时的注意力类型、硬件和查询树形状可能共同改变具体 IO 受益。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SPO v4：新增排名和 best-of-n 监督的实际对照](https://arxiv.org/html/2405.00747v4) | 2024-10-07 | 偏好数据的形式影响拟合标量的作用，局部正则也可证反。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [URIAL v2：补示例对比的解码敏感性](https://arxiv.org/html/2405.19874v2) | 2024-10-07 | 把相同底座有无 ICL 与 temperature/top-p 改变的效应分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [视觉图表 v2：图表转表格与数据项还原](https://arxiv.org/html/2406.00257v2) | 2024-10-07 | 图表文本顺畅与正确重构源表结构/数字不是同一量尺。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [VCR v3：用多模型相关图定位评测重合](https://arxiv.org/html/2406.06462v3) | 2024-10-07 | 旧视觉遮挡复原量尺增加与其他任务同模型分数的重合检查。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CushionCache v2：增加时延及和其他量化后的组合](https://arxiv.org/html/2406.12016v2) | 2024-10-07 | 原注意力前缀方法的量化兼容与线上生成费用分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [同步归因 v2：补只用一种一致性信号的对照](https://arxiv.org/html/2406.13692v2) | 2024-10-07 | 混合 faithful score 的收益不能只拿无重排作对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Visual Needles v3：将位置偏好扩到非 haystack 任务](https://arxiv.org/html/2406.16851v3) | 2024-10-07 | 原位置效应既要测干扰环境，也要独立测正常视觉任务选项的位置分布。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [TheoremLlama v2：补逐轮 formal proof 的边际成本](https://arxiv.org/html/2407.03203v2) | 2024-10-07 | 给同一证明器复用先前通过的证明，须看第几轮还可通过新题。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [潜空间插值 v2：检验非高斯先验与条件变量边界](https://arxiv.org/html/2408.08558v2) | 2024-10-07 | 在高斯无条件插值中成立的典型性距离不能不加检查地迁到不同条件。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Qihoo-T2X v2：新增代理 token 分支的受控对照](https://arxiv.org/html/2409.04005v2) | 2024-10-07 | 从图块生成条件转到 proxy 路径后，需同时核不同规模、对象和费用。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MBR：同批候选作为伪参考重排](https://arxiv.org/html/2410.02902v1) | 2024-10-07 | 对同一候选分别用伪参考风险、无参考 best-of-N 与贪心选解，蒸馏另走。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [保序检索分数：分开排序与 conformal 集合大小](https://arxiv.org/html/2410.02914v1) | 2024-10-07 | 按查询归一再按序位衰减，保持候选次序但改变跨查询用于阈值的量尺。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [WLA：部署时按失败片段匹配少量历史轨迹](https://arxiv.org/html/2410.02995v1) | 2024-10-07 | 任务边界不可用时，分开持续回放与按失败区域的局部适配。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Lag system：在外部 FIFO 上核一组有限转移](https://arxiv.org/html/2410.03170v1) | 2024-10-07 | 有限局部转移可驱动扩展贪心 FIFO，任意长度来自外部持久符号流。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [表示形成：在同一参数坐标内检验多种 Gram 谱](https://arxiv.org/html/2410.03006v1) | 2024-10-07 | 权重、激活与梯度的 Gram 可按输入／输出坐标作谱诊断，比例失配仍可呈局部幂律。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [GPUDrive v2：给已区分的两类 goodput 补观测路径对照](https://arxiv.org/html/2408.01584v2) | 2024-10-07 | 新增两类观测路径的吞吐对照和明确的场景采样分布，继续保留两种分母。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [OpenAI Python 1.51.1：响应读型和回退乘幂边界](https://github.com/openai/openai-python/releases/tag/v1.51.1)

GitHub v1.51.1 发布 10-07T15:17:23Z，PyPI wheel 15:17:57.504056Z 源包 15:17:59.168582Z 均在窗。对比 [v1.51.0…1.51.1](https://github.com/openai/openai-python/compare/v1.51.0...v1.51.1) 和两个精确 wheel 的三个模块。#1774 已较早公开 PR，本窗角色是与 #1779 打包发行；legacy 和新 APIResponse 显式布尔将文本 lower 后与 true 比较，覆盖 sync/async 的 tests 由作者提交，不代表 schema、JSON 或响应权限改变。#1779 将重试指数算术在乘幂前设界，保此前最大等待限制；这是 SDK 数值路径，不证明服务端重试策略、实际错误比例或新回归已复跑。

### [Inflection 3.0：面向企业托管和单独的商业 API 发布](https://inflection.ai/blog/enterprise)

[作者](https://inflection.ai/blog/enterprise)日期 10-07，正文宣布商业 API 可由开发端取得，Gaudi 3/Tiber 是报告的设备路线，Intel 使用当时为合作预期，未证多套部署一般都可获得或已验收。所谓最多 2× 缺披露负载/比较条件，不入技术测量。后到 [2025-03-25 Gaudi 技报](https://inflection.ai/blog/porting-inflection-ai-s-inference-stack-to-intel-gaudi-lessons-learned)才陈述算子 fallback 和 graph 实现，不能回填本日机制。现文档的型号别名也不当当日 API 精确工件；只记兼容和产品发布。

### [TaCIE：先拆任务要求，再受控合并与加深](https://arxiv.org/html/2410.02795v1)

v1 DOI 登记 2024-10-07T02:07:24Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§2.2–2.3 Alg1/F2–3 把两类种子任务／条件分开后融合；§3.2–3.3 消融按合成作法和指令测试报告。域和复杂度由作者划分，同模型自评价和上游合成器改变都可能影响分母。不由指令变长推任务丰富或所有难度更高。

### [StateAct：保留目标和环境状态的本地账](https://arxiv.org/html/2410.02810v1)

v1 DOI 登记 2024-10-07T02:07:45Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1/F1–2、§4.1–4.2/T1，限 ALFWorld/离线 WebShop。作者在译入观察文本中对定点状态格式有纠正，并比较同环境及输入条件；两种信息保留不等天然一致状态、能力来自哪一行 prompt 还须看各原配置。不能批准联网操作。

### [SAC-KG：候选三元组和负责扩图的规则分开](https://arxiv.org/html/2410.02811v1)

v1 DOI 登记 2024-10-07T02:07:47Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.3/F2 与 §4/T1–3，检索背景、三元组校验和扩展 stop 是三个事件。只取受控非敏感知识图任务及层级消融；人类同意和旧知识库标签各有可用范围，合成图不替真实文档出处或事实权限。

### [游戏测试：分开扮演玩家与排序关卡难度](https://arxiv.org/html/2410.02829v1)

v1 DOI 登记 2024-10-07T02:08:12Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§§3–6 的 Wordle 和 Slay the Spire 两个良性游戏，以具体游戏和真人/现有量尺各自比较。动作分布明显异于玩家，因此局部排序成功并不代真人可玩性、不同群体和未知关卡。模拟、提示、测试 seed 和各难度控制一起报告。

### [Unlearning 评测：保留集与遗忘集并非互不依赖](https://arxiv.org/html/2410.02879v1)

v1 DOI 登记 2024-10-07T02:09:23Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。只取 §III-A、§IV-A、§V-A、§VI-A 的 TOFU 虚构作者和 benign 评价边界。留存事实随同一背景关系有退化，单问法答不出不证明参数删除或所有查询下都不可达，也不能用期望保留分提高认证隐私。排除操作性测试和高风险题类，不采具体重现路径。

### [LLaMA-Berry：用完整解自我修改和成对排序](https://arxiv.org/html/2410.02884v1)

v1 DOI 登记 2024-10-07T02:09:30Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§2.2–2.4 F1/F3，搜索把完整解重写为新节点，Gemma2-2B PPRM比较候选，再用传递闭包与 Borda 聚合。§3/T1–3 的 rm@k 与 majority 在若干数学难度差异，前者要求更多比较，且传递性并非评委的数学不变量。总 rollouts、奖励及所有 token/并发分别记，不能外推任意 planner。

### [AnaDP：按受测参数敏感性分配噪声](https://arxiv.org/html/2410.02912v1)

v1 DOI 登记 2024-10-07T02:10:11Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3 定义参数重要性、混合噪声及隐私会计，§4/§6 用给定模型、任务和预算审准确率及 exposure。比同目的任务时保持实际 epsilon/假设/裁剪，否则不能将 utility 差都归噪声分配。训练 recipe 的独立隐私实证和数据来源合规仍须另证。

### [LLMCO2：分离硬件和请求组成的能耗模型](https://arxiv.org/html/2410.02950v1)

v1 DOI 登记 2024-10-07T02:11:06Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§4 图嵌入兼顾 kernel 资源与 GPU 通信，并按请求长度桶采样。§5 比多 GPU 型号、模型和输入输出形态，F2 为 Nvidia L4 的 BLOOM 3B 观测、T/F 量尺只限受测。预测对象主要是 operational energy，碳强度随电网/时段变化，训练和制造不从局部推理能耗外推。

### [视觉调色蒸馏：比较工具序列与实际画面](https://arxiv.org/html/2410.02952v1)

v1 DOI 登记 2024-10-07T02:11:08Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.5/F2/T1 与 §4/T2。教师给工具和参数候选，学生训练后用受限真实照片风格测试，执行结果和序列准确可以方向不同。只取普通视觉调色闭环，用户意图、工具可见范围、设备/响应时间均受原实验，不将学生评分外推通用自动编辑。

### [Refined LLC：把权重分支和数据人群分开做读出](https://arxiv.org/html/2410.02984v1)

v1 DOI 登记 2024-10-07T02:11:54Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.2–3.3 与 §4/Figs1–5。weight-refined 与 data-refined 分别固定头和数据，对有限两层 attention-only Transformer 的 induction/multigram 变化有受测时间轨迹。估计器性能、任务选择和解释读口不等普遍 causal circuit 验证，高 LLC 不构成真正专化的充分条件。

### [Guided Stream of Search：在训练中区分路径与操作序列](https://arxiv.org/html/2410.02992v1)

v1 DOI 登记 2024-10-07T02:12:05Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.3/F1、§4.2–4.6/T1–3，Countdown 训练从已知最优路径制备搜索流，作 BEAM 等轨迹过滤与操作级 PPO，对回退、不必要调用及子目标奖励进行有限对照。固定题族中的路径可核，不能签自然推理正确性、任意搜索最优或保墙钟。

### [n-gram 可表达性与有限训练可学性](https://arxiv.org/html/2410.03001v1)

v1 DOI 登记 2024-10-07T02:12:18Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.2、§4/F1–3，真实条件概率由随机 n-gram 教师定义，比较共享参数／无共享 Markov 序列建模、不同 n 与分布复杂度。拟合误差受训练量、共享与正则，存在形式表达不意味着有限 SGD 学到；也不因小生成器对照解释一般长文。

### [FastAdaSP：音频相邻合并分稠密和稀疏任务](https://arxiv.org/html/2410.03007v1)

v1 DOI 登记 2024-10-07T02:12:27Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.2–3.4/F2、§4.2–4.3 T2/T3/T7。用相邻相似度切为有界连续组，再聚合来自文本和音频 query 的注意力来加权。不同层位置、平滑或一次合并对应 dense/sparse 策略，WavLLM 7B、Qwen-Audio 7B 测任务和 A100/H100 长序列系统测不是同统计。局部规模不能代真实对话时钟或完整 ASR。

### [Causal kernel descent：对因果序列给条件近似构造](https://arxiv.org/html/2410.03011v1)

v1 DOI 登记 2024-10-07T02:12:33Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.2、§4 和 §5 Figs1–4。因果核梯度下降让位置自己的残差按已经看到的前缀更新；有限层实现和 convergence 的输入、增长及 kernel 假设均需保留。原数值测试来自特定 ODE/递推生成器，不能用于保证一般自然语言下一词或 SGD 自动求解隐结合约。

### [DocKD：文字教师和文档版面学生分工](https://arxiv.org/html/2410.03061v1)

v1 DOI 登记 2024-10-07T02:13:44Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.3/F2–4、§4/T1 及 A.3/A.5，文字教师用 OCR 文本并为任务合成标签，学生使用原文档视觉输入，分类、VQA 和实体提取分评。结构表不为教师条目添加独立像素真值，源 OCR/生成器误差及人工真值掺入需单计。

### [视觉问答：文字图像顺序是输入合同](https://arxiv.org/html/2410.03062v1)

v1 DOI 登记 2024-10-07T02:13:45Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.3/T1 与 §4–5 的按模型、数据集和 placement 比较，在 M3Exam 与 M3COTS 逐项重排图与文字；特定版面类型、模型接口和题目的理解差异须绑定。顺序增益某些条件退化，不与统一视觉推理或通用 prompt 策略等同。

### [CommonIT：分组抽样与同组梯度更新改变训练](https://arxiv.org/html/2410.03077v1)

v1 DOI 登记 2024-10-07T02:14:07Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.2/3.3/F2 与 §5/T1–3，对按任务、长度等建不同 partitions 的 SFT。有同数据基线，也有不同分组策略，结合考察 token 平衡和步数；某一分法较好的性能不能唯一证明梯度相容、所有任务收益或训练更快。

### [参数受限语言模型：把词料差异写进有效数据量](https://arxiv.org/html/2410.03083v1)

v1 DOI 登记 2024-10-07T02:14:15Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3–6/F1–5 与 App.E 210 档拟合。以压缩/多样性代理和合成数据因素给同样 token 不同权重；其中拟合损失与下游准确不是一个统计。真实语料、Llama 生成改写及不同模型同时有选择效应，不能将经验等效 token 当跨尺度规则或完全信息等价。

### [LoRC：按下游敏感度代理分配 KV 低秩预算](https://arxiv.org/html/2410.03111v1)

v1 DOI 登记 2024-10-07T02:14:56Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§4.1–4.3/F1、§5/T1–2、App.A 对 K/V 投影分解并将后段吸收到消费路径；对真实 RoPE 读取须保位置与投影顺序。用当前至末层 W_K/W_V 条件数乘积的对数作 rank 代理，浅层允许更多 rank，单层近似不认证实际非线性和任意 query。Llama MHA/GQA 低秩率及 T2 batch64/2048 内存表受原配置。

### [ProcBench：把流程前缀、末结果和错误位置拆开](https://arxiv.org/html/2410.03117v1)

v1 DOI 登记 2024-10-07T02:15:05Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.2/F1/T1、§4/T2/F2–4，程序型动作和几个有限符号任务有可判定轨迹，步骤和最终答案各验。Prefix accuracy 与结果成功不是同量尺，也不覆盖允许多条解法的任务。步数、format、测试状态和选定模型版本须一起保存。

### [ARB-LLM：交替调整量化中心、比例与二值权重](https://arxiv.org/html/2410.03129v1)

v1 DOI 登记 2024-10-07T02:15:22Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.4 F2–4/Alg1、§4.1–4.4。固定中心与比例再求另块，行列分支衡量不同偏移；CGB 的位图/解包、权重转换另计。局部重构、零样本和吞吐不能互换；只在受测模型和精度组合比较，不证交替全局最优。

### [AIME 原版：用职责不同的评委改进普通代码评价](https://arxiv.org/html/2410.03131v1)

v1 DOI 登记 2024-10-07T02:15:25Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.2/Alg1、§4/F2–4，限 LeetCodeHard/HumanEval 普通程序任务。role-specific 评委分别看 trace 中的信息，作者区分 EDR、RAE 与最终执行；多票仍可能共错，不能代业务测试或实际代码写权限。当前元数据后来已改标题，本次以 AIME exact v1 为准。

### [SWAP：区分可生成的步骤与有根据的状态转移](https://arxiv.org/html/2410.03136v1)

v1 DOI 登记 2024-10-07T02:15:32Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§§2.2–3.3 F1–4、§4 T1/F5 的 FOLIO 与 MATH 良性题。表述被结构化，不因称 world model 就有真实状态、因果或执行保证；output 判别靠受训过程标签，越宽树有额外 budget。候选生成与同配置多样性消融保具体意义。

### [MMPO：每个配对的评分差用于软监督](https://arxiv.org/html/2410.03145v1)

v1 DOI 登记 2024-10-07T02:15:45Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.2/Eq5–8，真实连续标注经过选定温度的 sigmoid 对齐，偏好强度是给定标尺和数据，不能当全人群概率。§4.2–4.4 T1–4 对比 DPO、删低置信、均匀 smoothing；人评分差噪声与基准宽度限制各模型。保受测 Chat/Reason 指标，不将自动评价当泛化。

### [CLIP 视觉编码器的对象误读可独立检测](https://arxiv.org/html/2410.03176v1)

v1 DOI 登记 2024-10-07T02:16:30Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3/F1/T1、§4–5 T2–3。OHD-Caps 通过目标及负描述构造配对，CLIP 阶段与接下游模型的指标不同。分割标签和 caption 可能相关，受测抑制方法不能以较好检索去掉开放域幻觉，或独断最早错误因果。

### [EXAQ：以指数输出误差选低比特 logit](https://arxiv.org/html/2410.03185v1)

v1 DOI 登记 2024-10-07T02:16:43Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3/4.1–4.2/Figs3–4、§5 T1–3。以 exp 后的误差校准截断，2-bit 四个值合成一个 byte 索引预计算四项和，单独查每值指数，仍除共同分母。作者 T3 隔离 softmax 有约 36.9% 相对改善，四倍是规定分母查表循环，不是实测全模型加速；mask、全无效行、块组合及其他芯片未证。

### [PSO：使已经蒸馏的少步模型直接接受偏好比较](https://arxiv.org/html/2410.03190v1)

v1 DOI 登记 2024-10-07T02:16:50Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§2.1–2.2/F2、§3.1/T1–2/App.A，offline 和 online 数据生成分开，按成对样本优化条件生成，少步分支不依赖重新蒸馏教师。SDXL-Turbo/DMD2 及偏好打分器限定，风格改写和生成质量须另验，不把少步数直接换成总时延或任意输出可信。

### [大工具库的预检索和工具调用分开](https://arxiv.org/html/2410.03212v1)

v1 DOI 登记 2024-10-07T02:17:21Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。仅限良性离线工具说明与 lookup。§3–5/F2/T2–4 学查询与工具文档对齐，预检索带语义相关分数，不拥有调用权限与任意效果。文档格式、候选池很大时的召回与控制配置要分点验；排名提高不代表选出的调用参数或授权正确。

### [Frame-Voyager：学习给问题选一组帧](https://arxiv.org/html/2410.03226v1)

v1 DOI 登记 2024-10-07T02:17:42Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.2/F2、§4.1–4.2 T1–4。先按相同视频和问题采帧组，训练时用已有 Video-LLM 对正确输出的条件分数形成偏序，推理只看问题/帧，不给答案。帧标签是受选择模型的代理。问视频、短任务和候选量及检索前向要分别计费，不保证漏采证据可恢复。

### [HonestCoder：仅在置信度过线时显示代码候选](https://arxiv.org/html/2410.03234v1)

v1 DOI 登记 2024-10-07T02:17:53Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。普通 Java/Python benchmark 的 §3.2–3.4/F3/Alg1、§4–6。代码结构/语义相似提供置信估计，固定 coverage 与生成通过率分开。共享缺陷使候选彼此很像也可能共同错，诸 logits/AST 代理不证明实库正确和任意安全；按额外采样费用计。

### [专家标注：专业能力 benchmark 不能替标注准确](https://arxiv.org/html/2410.03254v1)

v1 DOI 登记 2024-10-07T02:18:22Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§§2–5/T1,F2–4。零样本、反思和多 Agent 标签在受测人口和任务上收益方向不一，一些多轮分工不胜单模型。人评等级、有限标签质量、token 费用及工作时间分别处理；不将局部模型准确用于实际专业判断。

### [AdaptBPE：词表新增单元可以改变编码起点](https://arxiv.org/html/2410.03258v1)

v1 DOI 登记 2024-10-07T02:18:28Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。该身份登记和排程组合的日期限定见侧记。§3 Alg.1/F1 与 §5/T1，先识别附加词表长单元，再对剩余位执行 BPE，并独立匹配预训练权重扩展和 fine-tuning。T1 RoBERTa/Base 分类域中 fragmentation 和任务结果分别报；算法不意味着任意文本平均更短，词表、切分、embedding 和兼容均须核。本次不采跨专业域结果。

### [翻译评价需分别提供源文、参考和评分约定](https://arxiv.org/html/2410.03278v1)

v1 DOI 登记 2024-10-07T02:18:57Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§4 的 0/CoT/few-shot 与 §5/T2–若干逐语言表；源文、参考译法、错误解释及标注模板是不同评估干预。不同语种及某些模型不一致，作者 Spearman 等与实译文错误类别和人工标签有样本依赖。

### [Grounded-VideoLLM：从整体语义中分出时间边界](https://arxiv.org/html/2410.03290v1)

v1 DOI 登记 2024-10-07T02:19:14Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§§3–5/F2/3，两流编码、共享时间 token 与多阶段 grounding/QA 训练。§6.2–6.3 的检索/定位和 QA 由不同量尺；数据选定区间和生成标签非直接世界事实，不能由一项问答质量推任意帧率和真实时钟。

### [Zero-NatVer：显式对齐证据块再给逻辑标签](https://arxiv.org/html/2410.03341v1)

v1 DOI 登记 2024-10-07T02:20:27Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.3/F1–3 与 §5/T2–3，语块与自然逻辑标签由不同输出环节提供，零样本、同域迁移分别报。生成的解释、未匹配块及标签误差不是合同证明；覆盖、预算和外部事实仍保原证。

### [扩散潜抽象：同一噪声状态分叉的条件不确定性](https://arxiv.org/html/2410.03368v1)

v1 DOI 登记 2024-10-07T02:21:06Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§2.2、§3–5/F1–3，以互信息描述封闭分布中的双路径分叉和恢复，Shapes3D 因子标签提供低维真值，经验分叉和 predictor 的统计不等一般自然图的表征层级。条件、噪声过程、是否共享起点和解码成本分别验。

### [MART：按任务有效性学习轨迹检索](https://arxiv.org/html/2410.03450v1)

v1 DOI 登记 2024-10-07T02:23:04Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§§3–4/F2/F3、不同环境表对任务执行反馈、轨迹摘要和检索模型各测。限普通模拟交互，训练为任务相关奖励，轨迹检索和执行资格不同。度量随环境、动作空间和测序改变，不证明实机行为或任何泛化。

### [DyDiT：按时步改变宽度、按局部 token 改变 MLP 计算](https://arxiv.org/html/2410.03456v1)

v1 DOI 登记 2024-10-07T02:23:13Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.2–3.4/F2，头/通道组输入是 timestep embedding，部署可离线固定各步结构；空间路由读取当前层 hidden，由 gather/MLP/scatter 跳过部分 token，Attention 原全读。§4 T1–4/消融区分图像质量、FLOPs 与延迟，routing、mask 动态形态和 kernel 代价仍计；不普适于任意 sampler 或全部复杂区域。

### [Auto-GDA：对 grounding verifier 的目标域作合成适配](https://arxiv.org/html/2410.03461v1)

v1 DOI 登记 2024-10-07T02:23:20Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§4.2–4.4/F2–4 与 §5/T1–2，对初始合成数据、保持标签的数据扩展及选择做消融，高置信依赖既有 entailment 代理。所测 ROC/质量和推理费用不等部署 calibration；合成教师偏差与真实证据质量另验。

### [图结构 masking：用随机节点特征缩放隐式图核](https://arxiv.org/html/2410.03462v1)

v1 DOI 登记 2024-10-07T02:23:22Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.5/Alg1/F3，图随机特征对指定函数构造，稀疏特征受次数和依赖分布，采样误差与归一化另验。§4/T1 的图/视觉约束下结果不是所有图族的实测复杂度，不授权 arbitrary causal mask 或一般 Softmax 等价。

### [评测重复：用未来重复均值预测区间](https://arxiv.org/html/2410.03492v1)

v1 DOI 登记 2024-10-07T02:24:04Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3/Eq3、§4/F1，100 与 5760 个方向问答，各模型固定可设置 seed/temp 后仍可有分数方差。以现有 repeats 均值、标准差和 t 系数算未来 n′ 个 repeats 的均值预测区间，针对未来运行均值而非固定真实参量的 CI；不承诺独立调用、未见题或迁移。局部三次常够与并非所有配置、请求成本分开。

### [文本或代码：按同一任务分别测两种解题路](https://arxiv.org/html/2410.03524v1)

v1 DOI 登记 2024-10-07T02:24:49Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。仅普通算术及 Game24。§2/F2–6、§3.2–3.6 的 code/text 受控提示、复杂度、API 版本和实际 token/耗时。固定严提示仍非算法自动分配最优，字符串代码与执行数学正确、两侧成本要分报，不涉及外部工具执行。

### [SmallTalk LM：先分区训练语料，在线每条只选一个完整专家](https://arxiv.org/html/2410.03529v1)

v1 DOI 登记 2024-10-07T02:24:57Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§2.2 Alg1/Eq4/9，先用小 LM 路由器和容量约束分配训练样本，固定分区后分别训练大语言专家；在线前缀 NLL 只选一路，不做当批 balanced assignment。§3.2–3.4 F2–4 和 A.4 保路由同步、短 prefix 与 TF-IDF 反侧，作者 335M/1.3B 的局部 PPL 不能推出每请求负载均衡、整网权重驻留低或任意语料优胜。

### [扩散 U-Net 特征：先核所读分辨率和更新段](https://arxiv.org/html/2410.03558v1)

v1 DOI 登记 2024-10-07T02:25:40Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§§4–6/F3–4/T1–2 的加噪、分辨率门口及位置问题被定点分开。某扩散层更利判别，不能推出生成质量或 decoder 更强；SDXL/其它骨干和语义对应、分割适用条件不同。外训特征头与提取全部计算也须计费。

### [MemVR：在受限层把原视觉特征交给解码 FFN](https://arxiv.org/html/2410.03577v1)

v1 DOI 登记 2024-10-07T02:26:07Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.3–3.5/F3–4/Alg1 的动态早层插入与视觉投影；§4 封闭 benchmark 和 A40 延时表按受测长度。额外视觉特征、选层和额外 GEMM 都付费，不从置信或注入后的分数签视觉真值及通用可信。

### [离散扩散：强度随状态变化的 Poisson 积分](https://arxiv.org/html/2410.03601v1)

v1 DOI 登记 2024-10-07T02:26:42Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.2 §4.1–4.3 的强度、换测度，比较 tau-leaping、uniformization 的有限状态与误差假设，后一取法会改变事件模拟与次数分布。近似反向结论受初始分布和所列 rate 条件，成本界不能当实测生成 token/s 或每次结果误差。

### [TICK：按用户指令生成逐条核对项](https://arxiv.org/html/2410.03608v1)

v1 DOI 登记 2024-10-07T02:26:51Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.2/F1–3，独立人类 checklist/答案评估校验模型产生的条款和逐项判分。§4 以 self-refinement 与 best-of-N 在同解题系统中用该反馈，两支消费不同预算。§5 实验限定 WildBench 辅助，人为制定和 judge 简单一致不足以代表独立事实／所有任务，剂量和额外调用另计。

### [端侧 LLM：分开 prefill、decode、功耗和硬件运行条件](https://arxiv.org/html/2410.03613v1)

v1 DOI 登记 2024-10-07T02:26:58Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§§3–5 T1/F1–4 等以手机 CPU/GPU 与专用 NPU 在各引擎下测 throughput、memory 和 battery。部分设备例只在特定量化／编译 NPU 形状，当作条件测量；不从某段 token/s 或单独功率推所有手机 SLO。

### [LS-Imagine：短步转移和想象跳转保不同条件](https://arxiv.org/html/2410.03618v1)

v1 DOI 登记 2024-10-07T02:27:06Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.2–3.4/F2–3，隐式可供性与 jump flag、跨更远状态的预测角色不同。§4 MineDojo 的步数及 success 限已指定任务，跳到更远的表示不保证真实路径已验证；外部动作资格不由模拟世界模型取得。

### [个体偏好对齐：用有限交互推断生成偏好](https://arxiv.org/html/2410.03642v1)

v1 DOI 登记 2024-10-07T02:27:40Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§2.1–2.2/F1–3、§4–5/T1–2，以合成用户代理制备 paired responses，再用限定人类 annotation 对照作外侧检查。不同 persona 选择分布、模拟反馈和实际用户人群不直接等同，不披露用户数据或推真实个人档案。

### [GenSim2：仿真任务生成与实际机械迁移分开](https://arxiv.org/html/2410.03645v1)

v1 DOI 登记 2024-10-07T02:27:45Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。仅普通开合物体台架。§§3–5/F4–5/T1，把任务生成、控制示例和 PPT 训练分开。仿真多任务和实测机器人四种开合结果分别绑定对象、初态、视觉／本体输入与迁移设定。不能从模拟成功和小样本证明一般操作可靠。

### [视觉与文字参照：用互换输入测冲突而不替答案](https://arxiv.org/html/2410.03659v1)

v1 DOI 登记 2024-10-07T02:28:04Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§§3–5/T1–3/F2–3 保语义匹配的问题及答案背景。对比 log-prob 指标可以标记一些冲突，但单侧高置信时也会答错；§6 策略在冗余输入条件下试用，配对合成、模态干预和开放真实使用分开。

### [Peer-Review Distillation：学生错误与多个教师评语对齐](https://arxiv.org/html/2410.03663v1)

v1 DOI 登记 2024-10-07T02:28:10Z；发布日见[同期原榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)。§3.1–3.4 F1–4、§5.1–5.3 T1–2，把 student exam 和教师轨迹、审阅后用于训练的例分开。教师互评并非人类独立真值，学生选择分布、总生成预算和受测数学回答不能泛化为任意 reasoning。

### [TensorGPT v2：把压缩制作和端侧重构分别计量](https://arxiv.org/html/2307.00526v2)

登记方精确版本事件 2024-10-07T00:20:57Z，对照 [v1](https://arxiv.org/html/2307.00526v1) → v2。v1 已有 token 嵌入 tensor-train/MPS 低秩方案。v2 §3.1–3.2/F2、§4 T2–3 新有 Raspberry Pi 5 对高端机器的压缩阶段／每 token 重构计时和端侧模型延迟。FLOP 节省、表驻留和重构临时量是不同口径，只支持作者子十亿 GPT 配置。

### [MAP v4：规划树宽度／失败类型的局部对照](https://arxiv.org/html/2310.00194v4)

登记方精确版本事件 2024-10-07T00:12:16Z，对照 [v3](https://arxiv.org/html/2310.00194v3) → v4。v3 已有模块化规划、Tower of Hanoi 和 per-module 费用。v4 §4.1 与 A.5–6 T14–15 增加在同类三个盘配置下变树搜索超参的性能/费用及失败的三类人工诊断。只取良性游戏，统计较小且错因分型依模型输出，不从局部增益批准实世界规划或任意调用。

### [Dense X v3：细粒度命题新增人工质量分账](https://arxiv.org/html/2312.06648v3)

登记方精确版本事件 2024-10-07T00:33:46Z，对照 [v2](https://arxiv.org/html/2312.06648v2) → v3。v2 已有 proposition/sentence/passage 的检索与下游 QA。v3 §3 Quality Analysis/T2 比 GPT‑4 与 Propositionizer 生成的 408/445 条命题，人工另记不忠实、不最小及不独立。三量不是互斥分布，原文提到没有唯一标准命题集合。这一抽样支持索引单位的质量边界，不改原检索效果归因。

### [Divide-or-Conquer v2：把拆题的训练效应另行核验](https://arxiv.org/html/2402.15000v2)

登记方精确版本事件 2024-10-07T00:36:24Z，对照 [v1](https://arxiv.org/html/2402.15000v1) → v2。v1 已有分别蒸馏拆题与解题网络的主对照。v2 §6.1–6.2 加分解的静态/动态和训练反证，正文/附表保用过的 GSM8K、DROP 与 Bamboogle 条件。拆得更接近教师与答案更对不是同验收；底座尺寸、额外调用和每题时长仍计费。

### [ScatterMoE v2：新增 Mixtral 整模型推理对照](https://arxiv.org/html/2403.08245v2)

登记方精确版本事件 2024-10-07T00:30:17Z，对照 [v1](https://arxiv.org/html/2403.08245v1) → v2。v1 已有路由散布内核及粒度／稀疏／MoA 对照；v2 §4.5/T1 把 Hugging Face Mixtral 与 ScatterMoE 安装版本做推理和 LM Evaluation Harness 质量比较。质量差小只限受测评估，kernel、预填充、解码和运行配置仍分别读，不能推广到不同 top-k、长序列或路由拥塞。

### [DeFT v3：加 GPU 和 MHA／GQA 的定点消融](https://arxiv.org/html/2404.00242v3)

登记方精确版本事件 2024-10-07T00:17:55Z，对照 [v2](https://arxiv.org/html/2404.00242v2) → v3。v2 已有 Node/Flatten 核心与共享 Radix 对照。v3 Appendix A.7 的 KV chunk 及 T18–21 加 RTX 4090 24GB Llama3-8B GQA 与 A100 上 CodeLlama 34B GQA/7B MHA 测量。T19–21 为 Attention latency 口径，具体树/提示长度和 baseline 角色固定，不能视作整链普遍提速或吞吐。

### [SPO v4：新增排名和 best-of-n 监督的实际对照](https://arxiv.org/html/2405.00747v4)

登记方精确版本事件 2024-10-07T00:22:37Z，对照 [v3](https://arxiv.org/html/2405.00747v3) → v4。v3 主要有成对 AlpacaFarm。v4 §7.2–7.3/T2–4 增 110M TinyStories SFT 分别用排名与 best-of-n 数据训练的比较，同时给 Llama2-7B/AlpacaFarm 正则消融。两种训练信号、同族较小题域和 judge 各自保；不能把旧 DPO 基准差额和小模型新结果拼总体优胜。

### [URIAL v2：补示例对比的解码敏感性](https://arxiv.org/html/2405.19874v2)

登记方精确版本事件 2024-10-07T00:52:33Z，对照 [v1](https://arxiv.org/html/2405.19874v1) → v2。v1 已有问答匹配、从 Evol-Instruct 筛示例和迁移。v2 Appendix C.2 Figs8–9 对两种底座／多解码配置测相同提示差额；MT-Bench 第 1 轮的评委分数、原 Instruct 权重和真实生成噪声各自限定。现只采新增解码条件，非无后训练对齐保证。

### [视觉图表 v2：图表转表格与数据项还原](https://arxiv.org/html/2406.00257v2)

登记方精确版本事件 2024-10-07T00:23:42Z，对照 [v1](https://arxiv.org/html/2406.00257v1) → v2。v1 已有 ChartQA、Chart-to-Text 和 OpenCQA。v2 §3.4/§4.6 与 T2 扩 Chart-to-Table，对 ChartQA 自有原表用 RMS 和 RNSS 等分测，GPT-4V 的表结构与 Gemini 的数字读数并不同一优势。实验限旧公开模型和可比源表，不能从表格式通过推出图表叙述可信。

### [VCR v3：用多模型相关图定位评测重合](https://arxiv.org/html/2406.06462v3)

登记方精确版本事件 2024-10-07T00:40:27Z，对照 [v2](https://arxiv.org/html/2406.06462v2) → v3。v2 已含遮挡任务、人评分和原 test subsets。v3 §4.3/F4、App F6 对 38 个模型的 benchmark score 做 PCA/相关分析，相关随工作集和模型人口，不能视为两个能力因果等同或扩展成全部视觉基准排名；已有 exact-match 不是本次新证。

### [CushionCache v2：增加时延及和其他量化后的组合](https://arxiv.org/html/2406.12016v2)

登记方精确版本事件 2024-10-07T00:35:53Z，对照 [v1](https://arxiv.org/html/2406.12016v1) → v2。v1 已有前置 token 缓和 outlier；v2 App A.1–3/T7–9 增 MMLU、小样本生成时延及 AWQ/QuaRot/KIVI 组合。Llama3-8B 的生成表不可从略减原吞吐推所有输入的常数成本，组合的精度/额外状态/保护 token 仍要分别核。

### [同步归因 v2：补只用一种一致性信号的对照](https://arxiv.org/html/2406.13692v2)

登记方精确版本事件 2024-10-07T00:12:45Z，对照 [v1](https://arxiv.org/html/2406.13692v1) → v2。v1 已有瞬时 faithfulness 检测和重排。v2 追加 T6，和语义对齐单信号、引用精确度单信号的 reranking 对照，faithful 与 informative 仍用不同量尺。少数已固定模型和生成样本对照不足以认证真实事实、外部引用权限或其他采样配置。

### [Visual Needles v3：将位置偏好扩到非 haystack 任务](https://arxiv.org/html/2406.16851v3)

登记方精确版本事件 2024-10-07T00:26:11Z，对照 [v2](https://arxiv.org/html/2406.16851v2) → v3。v2 已有 composed/interleaved haystack 与 context-length 曲线。v3 Appendix E/T4 按困难原任务的图像位置分组，另验 normal order bias。不把真实未回空与内容漏看等同；模型/图数、原题/插入干扰和评价输出分别计。

### [TheoremLlama v2：补逐轮 formal proof 的边际成本](https://arxiv.org/html/2407.03203v2)

登记方精确版本事件 2024-10-07T00:28:37Z，对照 [v1](https://arxiv.org/html/2407.03203v1) → v2。v1 已有 NL/Lean 配对、示例检索和迭代证明，正文只报前两轮。v2 §3.5/T3 逐轮列具体变化与回退，Lean4 准入指成功编译/原题集，训练检索预算及可验 prior proofs 不证明普通自然推理或任意程序正确。

### [潜空间插值 v2：检验非高斯先验与条件变量边界](https://arxiv.org/html/2408.08558v2)

登记方精确版本事件 2024-10-07T01:05:37Z，对照 [v1](https://arxiv.org/html/2408.08558v1) → v2。v1 已有 normality、降维和线性组合检验。v2 §6.1–6.2 的条件扩散与非高斯先验为不同数据支持给限制和实验，保投影、噪声路径和图像模型。经验正常性检验和已恢复局部 latent 不许可任意语义连续或模型全域恢复。

### [Qihoo-T2X v2：新增代理 token 分支的受控对照](https://arxiv.org/html/2409.04005v2)

登记方精确版本事件 2024-10-07T00:57:44Z，对照 [v1](https://arxiv.org/html/2409.04005v1) → v2。v1 先给 PT-DiT 路线。v2 §4.3–4.5/T1–2 增图像／视频各自定量指标，以及 ImageNet 256 的 PT-DiT/S-Class、固定 400k updates 消融。生成图/视频的几项指标不能互相比，规模、FLOPs 或评价基准也不由省状态一项推任意端到端收益；仅取普通图像视频。

### [MBR：同批候选作为伪参考重排](https://arxiv.org/html/2410.02902v1)

§§3–4 Fig.1/T1–3 每题采 30 个候选，reference-aware Prometheus-2-7B 以同一批候选作伪参考，按对同伴平均效用选答。无参考 BoN 与贪心是不同控制，DPO 的最好／最差对构造是另一训练分支。对话量表由指定评估器（含 GPT-4o）给出，候选相关性、偏差和成对评分费用要单计。作者的受测胜率、良性人工复核切片和较弱 ROUGE 对照支持局部重排。 仅记录本窗受测方法与协议。

### [保序检索分数：分开排序与 conformal 集合大小](https://arxiv.org/html/2410.02914v1)

§§3–4／T1–2 仅在 FAISS 首取的 2,000 份候选上用 s/s_max 及 rank discount 调分，比较同一检索人口的边际覆盖与集合大小。排序和过阈值使用不同量尺。阈值和调参应与独立评价分离，有限可交换条件之外的覆盖、以及初筛遗漏的真文档还需单独验证。 仅记录本窗受测方法与协议。

### [WLA：部署时按失败片段匹配少量历史轨迹](https://arxiv.org/html/2410.02995v1)

§§4–5／Fig.3／T1–2 从 episodic memory 检索相近多模态 demonstration，根据已失败轨迹找分离段并给匹配帧更高权重，再局部微调。已知任务边界的 PackNet 单列参照。LIBERO 三种闭环境使用受测 epoch／seed，部分配置与均匀局部适配接近或回退。检索、失败轨迹、适配成本、允许更新的边界与真实设备控制仍需分别验收。 仅记录本窗受测方法与协议。

### [Lag system：在外部 FIFO 上核一组有限转移](https://arxiv.org/html/2410.03170v1)

§§2–3、7–8 将固定两符号可见窗从外部符号序列滑动，按匹配规则在尾部追加一／二符号。作者用 Gemini 1.5 Pro-001、固定提示明列 2,027 条规则逐条对照通用 Lag system。构造的计算普适性依赖固定规则、局部转移及无界外部序列抽象。有限转移失误积累、状态保存、调用预算及普通长提示能力另验。相对旧外置记忆构造 [2301.04589](https://arxiv.org/abs/2301.04589)，本次只采用可枚举的作者协议。 仅记录本窗受测方法与协议。

### [表示形成：在同一参数坐标内检验多种 Gram 谱](https://arxiv.org/html/2410.03006v1)

§§3–5 仅将层内可对齐的权重、输入／输出激活与梯度二阶量比较。噪声与正则平衡需满足文内稳态关系，存在偏离时在有效子空间描述谱的幂律协调。§6 Figs.3–6 与附录的 100M 六层 OpenWebText 对照中，作者观察某些早期分支约指数 3、2，后期和其它层可近 1。小回归和这条受测曲线只作诊断，未由谱对齐推出必然训练相变、所有 LLM 或神经塌缩结论。Ch5 已有驻点几何和谱尺度独立诊断，本次阶段趋势限文内实验。

### [GPUDrive v2：给已区分的两类 goodput 补观测路径对照](https://arxiv.org/html/2408.01584v2)

原榜 R788。与 [v1](https://arxiv.org/html/2408.01584v1) §4.1 Fig.2 已有 ASPS 与 CASPS；v2 §4.1 Figs.3–4 新增 512 场景可控主体分布、Waymax 参照和半径过滤／加速 LiDAR 对照。停放主体与场景构成会改变分母。半径过滤与加速 LiDAR 用不同观测路径分别计时。§4.3 失败分析单列从 103,354 场景中抽样 1,000 个的评价边界。百万级数值沿全部主体分母，只采用封闭仿真吞吐与测量差额。实车、安全和真实服务负载均需独立验证。

## 5. 缺口与下一步

**本窗终态保留项。** §2 的历史机构日档与缺少身份、版本或较早公开日期的四项材料见下文和[来源侧记](../_sources/daily-20241008/SOURCE_NOTES.md)。arXiv 同期原榜已实际恢复，其他搜索入口的 429、403 或超时按原记录停止，目录结果不延伸为零遗漏断言。

历史机构日目录需同窗可读、实际发行身份或官方版本方可重开。Intel 合作方的制品或测试仍未核，未用于正证。腾讯混元保持用户整源停止，已停止 OpenReview 不请求。源受阻或风险隔离内容不用于正面结论、Books 或能力承诺。


四项具名首次公开归属保留。原公告的 N147 Cake（cK0kUzocJW）、N203 FVDM（XYuWS3nrw3）原论坛触发验证停止，N163 UNComp（28oMPC5bcE）的较早同身份实质内容未确定，N200 MELODI（TvGPP8i18S）沿已停入口。取得能绑定精确版本的公开同期原件或获得允许的访问恢复后定点重开。四项均未用作正证、Books 或覆盖断言。

## 6. 复核

复核者：/root（非作者）。

结论：通过

对读官方 Monday 原榜的 920 个身份、14 个固定来源与定点补检。逐项核对 77 个候选的准入、版本定位、证据边界与 Books 处置，其中 56 New、2 Cross、17 Replacement 及两个机构事件。定点复查修订或纠错范围，抽检数据集型、性能型、已有方法重排和来源不足的排除，含 v2 MobileQuant 部署比较、GPUDrive 两版、旧 HarmoniCa 对照及四项精确早稿日期；宽列表其他不相关项只限主题筛选与分层抽检。复核补录五个首版与 GPUDrive 实质差额，确认本窗外部保留项保持隔离。

Ch21 SmallTalk LM 实际写入及非作者写后复核通过。唯一段的标记 SF-2024-ARXIV-2410-03529 在 GradientSpace 后、下一分支前，快照 45c9d0327013… → 实盘 07cf67427dfb…，暂存索引保持 23f2d2d1b8f3a8578891a7a59477a0efff795bf6，前后正文按实盘对照。V3、内部 Markdown 链接和 Git 两侧空白检查通过。
