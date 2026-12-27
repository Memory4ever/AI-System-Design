# 2023-03-31 Daily：发现与首批准入停点

本报告的来源窗口为北京时间 2023-03-30，UTC `[2023-03-29T16:00:00Z, 2023-03-30T16:00:00Z)`。作者侧停点，不是非作者复核。

- [同期 CDX 限 10 个时间条目](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230330&to=20230330&output=json&filter=statuscode:200&limit=10)。[00:02:33Z 实际旧版](https://web.archive.org/web/20230330000233id_/https://arxiv.org/list/cs/new)正文仍为 `announced Wed, 29 Mar 23`，排除；[00:47:42Z](https://web.archive.org/web/20230330004742id_/https://arxiv.org/list/cs/new)、[01:17:51Z](https://web.archive.org/web/20230330011751id_/https://arxiv.org/list/cs/new)、[05:48:22Z](https://web.archive.org/web/20230330054822id_/https://arxiv.org/list/cs/new)实际正文均 `announced Thu, 30 Mar 23`，三份 SHA-256 同为 `b4ffcfadfd0c507d0d6b688bbebb96e93bcca26839ce57cf9f63b53260f325a2`。一页至 #496；New #1–266、Cross #267–308、Replace #309–496。回放时间只定位，不替公告日期；只按主题抽检宽表。
- 从约定分类按模型、优化/训练、生成与多模态表示、量化/推理、工具/API、检索和评价主题检索及题名查漏，读到以下命题的完整题摘；不把列表、关键词或资料下载数当审阅数量，不读/转交受限操作内容。
- [DataCite 整窗补检](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-29T16%3A00%3A00Z+TO+2023-03-30T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)第 1–3 页实际 300/300/96，共 696 个唯一 DOI，和原榜按 ID 核对材料；只作首发确期与主题补检，不能代 Replace。

## 首发拟入选

| 原榜与确版 | 原有约束 → 实际新增 → 待查选择 |
| --- | --- |
| #1 [Quality-Diversity Transformer](https://arxiv.org/abs/2303.16207v1) | 策略仓库的离散索引和单回合的行为偏差 → 先选低行为散布的曲线，再用连续描述控制 AR 轨迹 → 分验插值范围、采样回合和动作安全，限普通基准。 |
| #6 [Spatiotemporal SSL for Point Clouds](https://arxiv.org/abs/2303.16235v1) | 单帧增强不能给跨时间对象一致性 → 点/簇空间损失与无监督跟踪的跨时簇配对 → 核追踪错误、迁移人口和分开支付的训练费用。 |
| #33 [Streaming Models with a Sliding Window](https://arxiv.org/abs/2303.16308v1) | 滑窗使单输入证书不能独立拼成历史系统证书 → 转向固定窗口下整个流平均表现的防御性证书 → 只核聚合界、窗口和假设，不读或传递可实施攻击；不把平均界作逐请求保证。 |
| #63 [HiREST](https://arxiv.org/abs/2303.16406v1) | 视频检索、定位和步骤描述各自做榜遮蔽前级错传 → 对同一成对数据建视频/片段/分步/描述四级评价与联合基线 → 读 oracle/共同预算对照，不取媒体。 |
| #71 [Knowledgeable but Inexperienced Solver](https://arxiv.org/abs/2303.16421v1) | 模型能答知识问题不证明每道题知道该找什么知识 → 分别 probe 知识可提取、所需知识选取和最终回答 → 区分模型版本、提示干预和任务条件。 |
| #80 [Larger Probes Tell a Different Story](https://arxiv.org/abs/2303.16445v1) | 小 probe 的结论可能依赖样本形式 → 扩充否定/角色反转并用模板扩作为第三条对照 → 核规模与分布、自动生成偏差和作者模型自身的失败。 |
| #96 [Implicit Diffusion Models](https://arxiv.org/abs/2303.16491v1) | 固定倍数超分模型无法直接覆盖连续尺度 → 坐标解码与尺度控制的低分辨率条件混合 → 核离散训练尺度外和真实像素保真，不把更清楚当真实细节。 |
| #108 [HOLODIFFUSION](https://arxiv.org/abs/2303.16509v1) | 3D 数据难取且三维体素内存成本高 → 仅以带姿态的 2D 图监督渲染，分开模型和空间分辨率 → 核几何未观测支持、CO3D 偏差与真实内存。 |
| #125 [LMExplainer](https://arxiv.org/abs/2303.16537v1) | attention 权重不是完整证据链 → 使用外部知识图和图注意力提解释候选，并分别看答题和人工评价 → 核解释是否依赖新增知识而非由模型因果得出。 |
| #138 [Point2Vec](https://arxiv.org/abs/2303.16570v1) | 遮住点属性仍可能从绝对位置恢复整体形状 → 把位置泄漏单独处理后训练遮盖学生/教师 → 核 mask 位置、线性或微调协议及部件分割反侧。 |
| #149 [Bi-directional Composed Image Retrieval](https://arxiv.org/abs/2303.16604v1) | 只训练源+编辑文本→目标，不验从目标逆向找源 → 用方向 token 共享文字模块，增加反向监督 → 核同图库变换不可逆时的例子、词编码训练成本与公平对照。 |
| #163 [GPTEval](https://arxiv.org/abs/2303.16634v1) | 文本参考分不易评价开放回答 → GPT-4 表格式评分并与人评比较，另报告偏好模型输出 → 区分相关和真实评价资格，不从一项摘要得分认证所有任务。[序后具名代码仓元数据](https://api.github.com/repos/nlpyang/geval)实返 `created_at=2023-05-23T22:05:58Z`，不是本窗或此前的该仓发布原件，不拿现 README 改原论文归属。 |
| #203 [MPO Scaling PLMs to Deeper](https://arxiv.org/abs/2303.16753v1) | 等权全层共享降低表达独立性 → 共享张量分解中心，只保各层辅助因子与适配器，另设初始化 → 核参数、激活/训练成本及与不共享的正确基线。 |
| #204 [Training Language Models with Language Feedback at Scale](https://arxiv.org/abs/2303.16755v1) | [2022 同家族 arXiv v4](https://arxiv.org/abs/2204.14146v4)已具条件生成修订、按反馈的嵌入相似选择、再监督微调，且已报告 100 条反馈约 51% 胜人工参考；不称三步流程或人评首发。只拟采用[本窗 v1 §4.2–4.4、表 2、图 3](https://arxiv.org/pdf/2303.16755v1#page=5)相对旧版新增的选择器对照（随机选择胜率参照 50%，InstructRM Ensemble 56.0±3.0%）、100/1000/5000 的规模比较和文本反馈+偏好组合。作者/数据和二阶段选择成本分开，不能用旧“100 条约 51%”认证放大后任何预算下均胜人工。[同确版 ID 的 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2303.16755)真实登记为 UTC 03-30 01:03:50、`arxiv.content/findable`，与 Thu 30 原榜一致，非 03-28 投稿时钟。 |
| #212 [MDP: Manipulating the Diffusion Path](https://arxiv.org/abs/2303.16765v1) | 路径干预都称 editing 但改变的状态不同 → 将预测噪声与其他候选注入点分开，核实新控制及消融 → 分别验要求的改动、保留区域、反演和全部推断成本。 |
| #233 [BEVSimDet](https://arxiv.org/abs/2303.16818v1) | 相机部署不能直接读 LiDAR 教师表征 → 模拟学生的训练侧多模态地面坐标并拆同模态/跨模态/联合蒸馏 → 核清同学生无教师和缺深度信息的边界，不作实际行动许可。 |
| #239 [MaMMUT](https://arxiv.org/abs/2303.16839v1) | 同一解码器的对比分支和自回归生成读口不同 → 用两次不同的文字通路绑定单视觉编码器，权重共享不合并快照 → 核阶段成本、检索/问答/检测各自评价人口。[同作者 Google Blog](https://research.google/blog/mammut-a-simple-vision-encoder-text-decoder-architecture-for-multimodal-tasks/)标 May 4 2023，在窗外；[Pubs](https://research.google/pubs/mammut-a-simple-vision-encoder-text-decoder-architecture-for-multimodal-tasks/)只标 TMLR 2023，不比同期原榜的实际公开日精确。 |
| #241 [AnnoLLM](https://arxiv.org/abs/2303.16854v1) | 众包标签与模型解释都可能错 → 先为示例标签生成解释，再作为提示给新样本标注 → 核人类标签是否独立、三个任务和解释生成费，不称解释认证正确。 |
| #265 [AutoAD](https://arxiv.org/abs/2303.16899v1) | 单视频片段难决定指名和情节背景 → 冻结图/文模型之间训练映射，加入字幕和过去文本等条件 → 核何种上下文真的可见、自己的生成跨期错误，只核评价协议，不取电影/音频/字幕素材。 |
| #307 [Diffusion Schrödinger Bridge Matching](https://arxiv.org/abs/2303.16852v1) | 随机桥的高维近似有端点漂移及迭代累积 → 交替 Markov/reciprocal 投影近似熵正则运输路径 → 分验理论假设与有限训练路径的端点和墙钟，不称恢复唯一确定性 OT。 |

分层边界：#8 [OCL](https://arxiv.org/abs/2303.16244v1) 区分语法/执行评价，是定点复核边界；实测只给既有 Codex 插槽在 15 套 UML 的差异，未表明一般接口改变。#47 [科研写作来源分类](https://arxiv.org/abs/2303.16352v1) 针对明确作者群的局部特征分类，99% 不能推广到作者溯源，未见独立跨生成器/人群的反证；#76 [TaskMatrix.AI](https://arxiv.org/abs/2303.16434v1) 题摘明确是 position paper，当前可见的 API 拼接愿景不证明大规模检索、权限或执行可靠性；只在可核普通接口的机制/实证改变具体设计时重开；#140 [WordStylist](https://arxiv.org/abs/2303.16576v1) 已读题摘，限定词图像的风格条件和 OCR 增广，未见一般生成表示增量，不取素材；#154 [角色元数据](https://arxiv.org/abs/2303.16618v1) 仅用已有语言模型做影视对白个性化和标注成本局部对照，不读引用对白或采集视频。Cryo-EM 等领域应用只按题名排除，受限内容不读、不委派。

## Replace：确版差额与作者处置

原榜确认当日事件，版本号从各论文原始提交记录定点对齐，不能以提交时钟替公告。以下对照的最近父版 PDF 与新版均实际取得；待非作者校准，不能按页数、封面或标题决定。

- 拟入 #368 [SmallCap v2 §4、表 6](https://arxiv.org/pdf/2209.15323v2#page=7)：旧版已有检索无训练迁移和 cross-attention 维度实验。新版固定 `d=16` 增 GPT2/OPT 读者交换；COCO test 相同 7M 可训练参数时 GPT2-Base 119.7、OPT-125M 122.0 CIDEr，22M 的 GPT2-Medium 120.7 也低于 7M OPT，这不是同冻结基座同 token 账。导览中的检索示例不作独立成效。
- 拟入 #369 [Zero-Shot Retrieval v2 Appendix A.1](https://arxiv.org/pdf/2209.15469v2#page=14)：v1 已有查询变更机制，两个版本的 BEIR 主表数字不变。v2 才把 MonoT5 一次 top-1000 rerank 与 HARE 检索/重排及四次迭代逐段计时，作者求和比 .51，排除两个全库索引和未实测的 refactor/caching 节省，不当 P99、真实并发或总体同质量时延。
- 拟入 #377 [Semantic Latent Space v2 Appendix G/N.1](https://arxiv.org/pdf/2210.10960v2#page=32)：Asyrp 和编辑步数灵敏度已有；v2 补阈值消融并把 ImageNet 上同类潜变量并不形成单一区域的定性边界写清。只核这种编辑方向的可迁移条件，不把同类分区、像素保持或 universal editable latent 当已证明，不取样例素材。
- 拟入 #420 [CLIP Bind v2 §5、表 2/4/6](https://arxiv.org/pdf/2212.10537v2#page=5)：旧主任务及部分准确率已在；新版增加错误组成，将属性错、名词错和两者错拆分。单物颜色 generalization 中 CLIP 错例约 83.47% 属属性项，1% 数据微调后的错误类型组合和总分须各自计分；错误比例不等测试集准确率，不外推所有组合。
- 拟入 #496 [Diffusion Classifier v2 §4.1、表 1](https://arxiv.org/pdf/2303.16203v2#page=6)：换入 CLIP ResNet-50 代 ViT-L/14、删 MNIST 列（v1 的方法 17.4 对 SD feature 98.1，后者使用目标训练标注），ObjectNet 方法 38.56→38.3。八组表必须与九组表分开，不以删掉反退宣称模型提升，主要估计机制未变。这是评价人口和基线修订，不证明编码架构匹配或复现。
- 拟排 #418 [Self-Verification v2](https://arxiv.org/pdf/2212.09561v2)：PDF 文本逐词差异为版本和封面日期，无新方法及实证。#422 [Low-Precision Adaptation v3](https://arxiv.org/pdf/2212.10878v3)：表 1–4 的核心数字（含 W2A2 搜索空间、三模型 CIFAR10、ImageNet、阈值）以及 40+110、200+600 epoch 配方在 v2 已有，澄清 NCE 搜索文字不改采用判断。#485 [HOICLIP v2](https://arxiv.org/pdf/2303.15786v2)：从原核心模块/表定点复查，表 10 的部分区域取法、权重观察在 v1 已有，句法和版面移动不重报；无实质变更待非作者复核。

## 机构切片

- [OpenAI Research](https://web.archive.org/web/20230330060044id_/https://openai.com/research)同窗原件外层 gzip 可解，实际页头 Research index；[News RSS](https://openai.com/news/rss.xml) XML 实取 1492 项，精确 UTC 窗为 0。Research 可见选题非日期索引。[Anthropic Research](https://web.archive.org/web/20230330085847id_/https://www.anthropic.com/research)同窗 200；可见 Claude 卡标 Mar 16、另有 Feb 15 和 Jan 5，现有内容未给完整当窗日期目录。
- [Google 旧 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-29T16%3A00%3A00Z&published-max=2023-03-30T16%3A00%3A00Z&max-results=50)为空的实际 feed，无 `<entry>`。Pubs 近邻 UTC 03-31 15:41:45、旧 DeepMind Blog 近邻 04-02 02:37:41 均窗外，只作目录恢复线索；不生成窗外日报。[Meta Newsroom 精确窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-29T16:00:00&before=2023-03-30T15:59:59&per_page=100&_fields=link,date_gmt,title)实际 `[]`，FAIR Research 最近定位 UTC 03-25 22:19:45，不等研究发布为零。
- ChatGLM-6B、PaddlePaddle/ERNIE 两条官方默认支当窗接口此前 HTTP 403，精确窗复取均为 200：ChatGLM 实返两条，直接补丁 [`32d6254`](https://github.com/zai-org/ChatGLM-6B/commit/32d625463ce53ac5986c1ea4974dda3d7687f1a0.patch)加 Blog/HF/Twitter 入口与空格，[`ee7fa65`](https://github.com/zai-org/ChatGLM-6B/commit/ee7fa65ebd1fcac780f30d8f25acb241e27304bc.patch)只改 README 空格，已写的局限/内测文字没有实质变化。HF [作者仓元数据](https://huggingface.co/api/models/THUDM/chatglm-6b)的 03-13 UTC `createdAt` 不证明独立发布，已有[同期旧仓的具名首发核对](../../15/README.md#chatglm-6b-首发)；[Blog 具名 CDX](https://web.archive.org/cdx/search/cdx?url=chatglm.cn%2Fblog&matchType=exact&from=20230329&to=20230331&output=json&filter=statuscode%3A200)实际空数组，不从 README 链接推出新文章。ERNIE 默认支为 `[]`，不代技术 Blog。Z.ai Research、ERNIE Blog 档案近邻各在 2026/2025；DeepSeek 的 [HTTP 根 Availability](https://archive.org/wayback/available?url=http%3A%2F%2Fdeepseek.com%2F&timestamp=20230330080000)原查与复取均为 JSON timeout，不是空返回；[HTTPS 根 Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fdeepseek.com%2F&timestamp=20230330080000)实返 200，最近 [20230201222427](https://web.archive.org/web/20230201222427id_/https://deepseek.com/)窗外回放仅为 Cookies 中间页，不作机构内容或本窗零命中证据；MiniMax 英/中文近邻在 2026。仅以同期日期化作者资料重开，不从入口存在倒推有发布。
- Seed 2023 回填以 `x-tt-locale` 核 US/CN 四类结果 11/0/0/0 和 0/0/0/0，成功且都无下一页；US 论文类最早两日 02-20、05-25，裁窗 0。只计现可见地区与四类切片。腾讯混元暂停未触达；Qwen、Moonshot、MiMo 按对应具名来源的可核路线不适用。
