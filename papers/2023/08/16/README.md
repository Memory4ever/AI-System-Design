# Daily Research — 2023-08-16

**规范：** V3
**窗口：** 2023-08-15 ～ 2023-08-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:22:42+08:00

## 1. 结论

08-15 三栏原榜已复算，窄主题与重要修订完成独立复核，§3 验收 31 项（包括各自确版的重要修订）。低位蒸馏要保留分项反退；概率空间不等联合采样；自动评价的整体打分、严重错误覆盖和精确定位不能互相替代。新批联邦参与者选择、状态路由及候选筛选只保所测边界，不改 Books。SpeechX 的原候选日期保留于 §5，不算已证首发。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；本窗命中 GPT-4 内容审核 | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [新闻切片](https://www.anthropic.com/news?subjects=alignment)、[Research 回放](https://web.archive.org/web/20230815154338id_/https://www.anthropic.com/research)、[Index 回放](https://web.archive.org/web/20230815154412id_/https://www.anthropic.com/index)及 [08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement)；官方日标落窗，未来行业微调合作未新增训练协议或评价；两同期目录已核到末尾 | 已检查 | 限已读同期栏目 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)与[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版目录](https://deepmind.google/research/publications/page/9/)；08-15 [STUDY](https://research.google/blog/study-socially-aware-temporally-causal-decoder-recommender-systems/)按阅读推荐判断范围；Publications 精确 CDX 有效空 | 受阻 | 仍缺同期研究日档或具名原件，现存博客不替代 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；邻项为 08-14 两项和 08-19 两项，无 08-15 带日期目录条目 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-14T16%3A00%3A00Z&until=2023-08-15T16%3A00%3A00Z)；去除窗外 bff91b3 后 8 项；复查 #184/#185/#195 并扩查同形评测分支，见[确版证据](../_sources/daily-20230816/DISCOVERY.md#评测纠错与制品停止点) | 已检查 | #185 只限公开主线的修订，不由提交时钟确定早期可见性，也不认证结果重算 |
| SRC-DEEPSEEK | [组织早期仓库接口](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=5) 403 | 受阻 | 待以同期官网、作者制品原件或可读的组织切片恢复 |
| SRC-MOONSHOT | [早期网站仓默认分支](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-14T16%3A00%3A00Z&until=2023-08-15T16%3A00%3A00Z)；组织 REST 403；[同期四域精确存档](../_sources/daily-20230816/DISCOVERY.md#非架构机构入口可证明的停止点)有效空 | 受阻 | 需同窗网站快照或具名作者稿，Git 提交档不代当期部署或全机构 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现站可访问、精确 CDX 有效空；[ChatGLM2 主分支日切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-14T16%3A00%3A00Z&until=2023-08-15T16%3A00%3A00Z)返回空分组 | 受阻 | 需同窗机构研究目录或具名发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [千帆变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)只用于定位；[主仓 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-14T16%3A00%3A00Z&until=2023-08-15T16%3A00%3A00Z)及 PaddleNLP `develop` 空且无续页，技术博客精确 CDX 有效空 | 受阻 | 需技术博客或作者同期研究记录，产品日志不代替研究覆盖 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [现行英文博客](https://www.minimax.io/blog)可读取；中英文博客及早期 API 站的精确 CDX 有效空 | 受阻 | 缺同期博客切片或具名带日作者原件 |
| SRC-ARXIV | [08-15 原榜](https://web.archive.org/web/20230815060528id_/https://arxiv.org/list/cs/new) 单页三栏同标 08-15，450 New／64 Cross／334 Replacement；目标主题、明确纠错和具名版更已处理。IP-Adapter 论文与后续制品分开。 | 已检查 | 限恢复的总榜、目标主题与具名确版；不是所有榜目均深入阅读 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-14T16%3A00%3A00Z&until=2023-08-15T16%3A00%3A00Z)窗内 2 条；#2616 确版 [master-3ebb009](https://github.com/ggml-org/llama.cpp/releases/tag/master-3ebb009)修正[内嵌 Web UI 模块 GET 404](https://github.com/ggml-org/llama.cpp/issues/2611)，另一条为 Wikitext helper | 已检查 | 只核静态资源交付，不等新增 schema 语义或推理 API，未运行服务器 |

[发现和本日恢复记录](../_sources/daily-20230816/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [IP-Adapter v1](https://arxiv.org/html/2308.06721v1) | 2023-08-15 | 冻结既有文字条件路径，为图像另设 cross-attention，保留单独权重与回退开关；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口) 已区分原条件、额外注意力读出与接口兼容 |
| [InsTag v1](https://arxiv.org/html/2308.07074v1) | 2023-08-15 | 从按数据量挑 SFT 样本变成按开放标签的覆盖与复杂度挑选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch29](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效) 已要求看监督覆盖，标签数是依标签器变化的代理，未建立通用采样阈值 |
| [Using GPT-4 for content moderation](https://openai.com/index/using-gpt-4-for-content-moderation/) | 2023-08-15 | 将政策解释、与金标分歧和人工规则更改闭环，区分政策迭代与线上最终判断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合) 区分规则、证据、评分器和独立参照；不作线上授权 |
| [Qwen C-Eval #185 主线纠错](https://github.com/QwenLM/Qwen/commit/677180a65340c11f0ee9c9d44bfee7adb17a4352) | 2023-08-15 | 重要修订：修复零样本路径的输入构造，标签索引改动未合入，不重复评分 | 深入完成 | 仅报告：当版评测脚本的特定分支，不改 `PLATFORM-EVALUATION-SYSTEM` 的普遍证据门槛 |
| [M-HalDetect v1](https://arxiv.org/html/2308.06394v1) | 2023-08-15 | 区分可定位的错误片段、句级候选选择与参数内偏好调整；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定标注片段的检测率不能代替真实片段定位，Ch66 已区分候选证据和可部署评估 |
| [CausalLM 与 PrefixLM 的 ICL 对照 v1](https://arxiv.org/html/2308.06912v1) | 2023-08-15 | 在同一受限构造中比较示例双向可见与因果可见的驻点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能从特定线性注意力构造改写一般 decoder 的因果掩码规则 |
| [ChatEval v1](https://arxiv.org/html/2308.07201v1) | 2023-08-15 | 联合评审消费其他评审的消息，比较不同角色和交互次序的判断一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同模型多角色仍可能共同犯错，不能替换 Ch66 的独立参照 |
| [Token-Scaled Logit Distillation v1](https://arxiv.org/html/2308.06744v1) | 2023-08-15 | 用同一个浮点教师的逐 token 真值似然调节量化学生的软监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 的 QAT 产物与 kernel 分责不变，质量对照不证明低位执行快 |
| [Bayesian Flow Networks v1](https://arxiv.org/html/2308.07037v1) | 2023-08-15 | 在逐坐标分布的参数而非单份含噪样本上迭代，网络输出依赖全部参数；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核与训练状态分别约束哪些误差) 的 CatBSI 段已把概率参数作为跨步状态，不把两者的观测生成当等价 |
| [OctoPack v1](https://arxiv.org/html/2308.07124v1) | 2023-08-15 | 用经过筛选的提交说明和代码前后状态形成监督，再分任务测编辑、解释与生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：提交格式与 loss mask 的局部对照不能推通用 SFT 配方或代码安全 |
| [Efficient Guided Generation v3](https://arxiv.org/html/2307.09702v3) | 2023-08-15 | 重要修订：在已有索引机制上补单次长度扫描、调用计时边界及一个语法索引空间账；不重复评分 | 深入完成 | 仅报告：一次采样和作者当时代码不足以给现行引擎签 SLO，不重标已有结构化解码机制 |
| [Mirror Diffusion v1](https://arxiv.org/pdf/2308.06342v1) | 2023-08-15 | 在镜像坐标中加噪、学习与解反向过程，用同一逆映射恢复合法支持；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 的生成状态与提交分账不变；softmax 非此文首次公开。 |
| [ZYN v1](https://arxiv.org/pdf/2308.06385v1) | 2023-08-15 | 不重报已公开的固定模型绝对属性打分接口；只收论文新增的异模型情感评分对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch31 的点式评分、成对偏好与独立标注不等价。 |
| [Three Ways of Using LLMs to Evaluate Chat v1](https://arxiv.org/pdf/2308.06502v1) | 2023-08-15 | 保留不同来源间与同来源内部排序分离的反例，不重报已公开实现；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#平均值切片与不确定性)的分层评价已承载。 |
| [SLoRA v1](https://arxiv.org/html/2308.06522v1) | 2023-08-15 | 让第一阶段共享稀疏支持以维持聚合预算，再把实际任务更新分解成 LoRA 初值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30 分开 LoRA 参数化、初始化与完整端到端开销。 |
| [VisIT-Bench v1](https://arxiv.org/pdf/2308.06595v1) | 2023-08-15 | 区分参照存在与参照是否应交给判分器，按人类一致程度拆分结果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)的独立参照与 judge 信息通道分开，保留局部反例。 |
| [MMBench v3](https://arxiv.org/html/2307.06281v3#A3) | 2023-08-15 | 重要修订：新增同一过滤子集的 Bard 对照，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从目标到证据而不是从指标到目标)的全请求和可评子集分账，Bard 子集数字不进书。 |
| [CTP v1](https://arxiv.org/pdf/2308.07146v1) | 2023-08-15 | 用上一任务和当前模型混合指导动量编码器，再保留样本间相对关系；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 联合表示与 Ch28 继续预训练都保同域和旧域回归，不因单协议改配方。 |
| [EasyEdit v1 的评测对照](https://arxiv.org/html/2308.07269v1) | 2023-08-15 | 只收新增 Llama 2 评测反侧，不重计 7 月已发布的框架接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 的目标事实、近邻和新组合分开；不调整线上模型权重方案。 |
| [SEED v2 的 COCO 列名纠错](https://arxiv.org/html/2307.08041v2#S3) | 2023-08-15 | 重要修订：更正同一表两行的前三个 COCO 指标标签，不重复评分 | 深入完成 | 仅报告：不改 Ch23 的图像编码原理，纠正引用归属。 |
| [SKiC v2 的模型迁移读数](https://arxiv.org/html/2308.00304v2#A1) | 2023-08-15 | 重要修订：新增 Llama 2/base-chat 同类示例对照与具体反退，不重复评分 | 深入完成 | 仅报告：Ch8 的长度与组合外推不由单一示例允许普遍外推。 |
| [AutoMQM v1](https://arxiv.org/html/2308.07286v1) | 2023-08-15 | 对比模型直接打分与显式标错后按规则汇总，检验句段评分一致性、严重错误覆盖和定位精度是否一起改善；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 独立定位与覆盖验收](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#anchor-先固定比较坐标再验证目标人口上的效度)分开验聚合评分与局部诊断，不增写 |
| [DynamicFL v1](https://arxiv.org/pdf/2308.06267v1) | 2023-08-15 | 用跨轮观测和带宽预测约束联邦参与者选择，代替每轮仅按最近表现重选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` Ch36 已分开预计回传、参与覆盖与同质量收敛，不能从作者轨迹实验选通用窗口 |
| [Dynamic Planning with a LLM v1](https://arxiv.org/pdf/2308.06391v1) | 2023-08-15 | 不重计已有实现；只收在同一领域描述和求解器内，模型采样并未胜过随机状态采样的局部反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING` Ch79 的候选状态、求解可行性、执行观测分责不变；不从 ALFWorld 选择通用采样器 |
| [LAW-Diffusion v1](https://arxiv.org/pdf/2308.06713v1) | 2023-08-15 | 以框位置参与跨物体读出，并用同一布局任务分测位置条件与引导时程；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 已区分条件读口、注入时序和输出验收，不采用固定引导参数或代理量尺 |
| [Ground Manipulator Primitive Tasks to Executable Actions using Large Language Models v1](https://arxiv.org/pdf/2308.06810v1) | 2023-08-15 | 用同一动作接口评价坐标与控制语义，发现格式合规和参数语义正确不是同一门；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` Ch26 已分开动作提案与控制提交，不采用可执行参数或实机保证 |
| [Context-Aware Planning and Environment-Aware Memory for Instruction Following Embodied Agents v1](https://arxiv.org/html/2308.07241v1) | 2023-08-15 | 分别消融任务对象规划与可回写已移动对象的环境记忆，只收非模板路径的新增证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` Ch26 的对象观测、记忆和动作提交分责不变；作者局部记忆不是环境真值 |
| [DP2O v1](https://arxiv.org/pdf/2308.07272v1) | 2023-08-15 | 分开生成、筛选和按输入加权消费提示，检验学选择器相对随机或相似度路由的净质量差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PROMPT` Ch74 已分开候选生成与选择验收；冻结底座不等于免费部署或可直接换底座 |
| [Structured Chain-of-Thought Prompting for Code Generation v2](https://arxiv.org/html/2305.06599v2#S4) | 2023-08-15 | 重要修订：在已有草图到代码链上，增结构删项与示例来源对照；不重复评分 | 深入完成 | 仅报告：`AGENT-PLANNING` Ch79 已分开中间计划、可验证执行与语义，提示不是形式约束 |
| [A Stitch in Time Saves Nine v2](https://arxiv.org/pdf/2307.03987v2) | 2023-08-15 | 重要修订：在已有低置信核证与修订链上增加跨模型、多跳和误前提评价；不重复评分 | 深入完成 | 仅报告：`AGENT-RAG` Ch76 的检索、核证与最终回答分层不改；不把作者切片当通用上线阈值 |
| [Bird's-Eye-View Scene Graph for Vision-Language Navigation v2](https://arxiv.org/html/2308.04758v2#S4.SS1) | 2023-08-15 | 重要修订：更新参照行后，REVERIE 未见测试上的一项路径加权排名反转；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 平均值、切片与不确定性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#平均值切片与不确定性)已要求按协议、分项和人口保留反侧；不写导航机制 |

## 4. 证据与知识整合

### [IP-Adapter v1](https://arxiv.org/html/2308.06721v1)

原榜 #198。[§3 式 (8)](https://arxiv.org/html/2308.06721v1#S3) 按各自的 K/V 分别读取文字和图像，再将图像读出的残差按权重加回；同一 query 不要求在合并输入上共用 softmax。图像权重为零回到原文字路径。训练冻结 SD v1.5 主干，但新增投影和模块约 22M，并非免训练。§4.2 Table 1 对 COCO 2017 验证集 5,000 张输入各生成四张，用 CLIP 衡量：CLIP-I 为 0.828，优于该表 SD unCLIP 的 0.810，却低于 Open unCLIP 的 0.858；Table 1 不是全配方同预算消融。Fig. 11 的细粒度条件提高参考相似性时也可降低输出多样性。兼容性证据限同基座衍生模型；窗后的代码权重不倒填本日。

### [InsTag v1](https://arxiv.org/html/2308.07074v1)

原榜 #352。§3.2–3.3 先生成标签，再去重、聚类和过滤稀有标签；§4.3 Fig. 4 在固定 6K 选择数量的同组实验里，把唯一标签覆盖率与平均每个样本的标签数拆开，并保留随机采样对照。过滤、相同标签表和打标器决定「100% 覆盖」的分母；等条数不保证训练 token 总量相同。Table 2 中 4,000 个标签评审样本只抽 40 个做三人标注；Table 3 是 GPT-4 多次评分的 MT-Bench，不把 6K 的 6.44 与其它基座或配方的榜分当等预算优势。保留跨任务/人工复核，不把代理标签当真实能力覆盖。

### [Using GPT-4 for content moderation](https://openai.com/index/using-gpt-4-for-content-moderation/)

官方页与 RSS 落窗。政策团队先独立标一批例子，再让模型读同一政策、不看人工标签，比较分歧并由人解释与修订；迭代后的政策才交分类器消费，模型异议不是自动变更规则的权限。官方图中经验丰富的人工组仍优于 GPT-4 与轻量训练人工组。未披露足以复现实验的完整线上流量分母与风险比例；政策拟定加速、标签质量及误拦/漏放需要分验，不用发布时的周期描述签上线。

### [Qwen C-Eval #185 主线纠错](https://github.com/QwenLM/Qwen/commit/677180a65340c11f0ee9c9d44bfee7adb17a4352)

[修订前](https://github.com/QwenLM/Qwen/blob/57fa62af7d95f7ba38bc43d71982aa8663c33173/eval/evaluate_ceval.py#L82)零样本把列表前缀与题目字符串相加；[合入版](https://github.com/QwenLM/Qwen/blob/677180a65340c11f0ee9c9d44bfee7adb17a4352/eval/evaluate_ceval.py#L82)改为空串，分支可构造字符串输入。PR 早稿的标签末 token 改动已撤销，不称标签评分修复。共同问题只扩查同提交的 CMMLU/MMLU：两者仍保留旧零样本分支，但三份 CLI 主路径均显式传 `k=5, few_shot=True`；不由零样本缺陷回推五样本榜分错误或本窗重算。未跑模型，详见来源记录。

### [M-HalDetect v1](https://arxiv.org/html/2308.06394v1)

原榜 #44。方法段区分局部标签、句级聚合、用句级分数从 InstructBLIP 的固定模型候选池挑选，以及改变参数的 FDPO。Table 2 中三层解码器的三类片段 F1 为 0.7537、句级 F1 为 0.6964，但片段用给定标注边界，不是端到端自动定位对照，片段评分也未用于候选选择。§5–6 的 best-of-16/64 支付多次生成；单轮 FDPO 可能使描述变笼统。评价同时需要事实支持和信息量，不能用少说话或有标注的检测优势签部署。

### [CausalLM 与 PrefixLM 的 ICL 对照 v1](https://arxiv.org/html/2308.06912v1)

原榜 #276。§4 的专门参数构造、线性注意力与线性回归下，prefix 的示例可互见，逐层更新对应批梯度路径，驻点为最小二乘解；因果构造的各位置驻点对应在线更新，式 (11) 步长跟当前样本范数平方的倒数有关，不是由迭代序号保证的衰减，也不保证单调不减。未保证达到同一离线最优，不是训练任意 Transformer 的定理。§5.3 Table 2 的 FLAN 微调 PaLM2 中，Gecko 在 5-shot MMLU 上是 46.6 对 43.3；这是配方对比，不证明该差异由同一个定理造成，或任意请求应解除因果掩码。可作 Ch18 可见域选择的有界反例。

### [ChatEval v1](https://arxiv.org/html/2308.07201v1)

原榜 #399。§2–4 将单次评分与不同角色相互读取上一轮评语分开；Table 1 的 FairEval 上 ChatGPT 单人／多人准确率为 53.8%／60.0%，人评组仍各异且更高。Table 2 的 Topical-Chat 里，GPT-4 多角色整体 Spearman 0.684 高于单角色的 0.658，Groundedness 反而是 0.722 对 0.774。多轮带来新增上下文和模型调用，不是等 token 成本；与人类参照一致，不等于绝对正确或同源角色变成独立证据。

### [Token-Scaled Logit Distillation v1](https://arxiv.org/html/2308.06744v1)

原榜 #211。§4 正文希望弱化教师已确信的位置，但式 (7) 的 softmax 输入按印式是正的 `log p(真值)`，会反向提高真值概率高的位置权重。[12 月固定作者实现](https://github.com/aiha-lab/tsld/blob/a17bbb152a2d194e5cddfc5d7b17ff7fe207a048/utils/utils_quant.py#L84-L100)实际按逐 token 正交叉熵 `-log p(真值)` 做加权；这可解释实现，不把晚到代码当本窗工件或改写原式。保留独立真值损失，不用完整分布的熵替代。Table 2 的任务微调 LLaMA-7B GSM8K 中，低位加权 26.23 高于普通蒸馏 25.47，却低于 FP16 32.02，两种低位 PPL 均为 1.52。不把相同 PPL 当 reasoning 保持或 Serving 速度证据。

### [Bayesian Flow Networks v1](https://arxiv.org/html/2308.07037v1)

原榜 #337。§3.1–3.4 的输入状态是每坐标独立分布的参数；在离散问题中它是类别概率。网络每轮读取整个状态并输出预测分布，参数可依赖其它坐标，但给定当前状态的单轮采样仍因子化，不等于一次得到真实联合分布。用网络提议的样本产生带噪消息再更新输入参数，而非对固定样本前向加噪再反演。§6 及 §7.3 Tables 4–5：27 字符 text8 上 10／100／1000 步的 BPC 上界估计为 1.70／1.43／1.41，自回归 1.23 是另一配方的精确参考，并非等预算。Ch24 的 CatBSI 段已区分概率状态、观测与更新，但该分支由软重建产生观测，不与本论文先抽类别等价；不把非隔离对照扩写为通用取舍。

### [OctoPack v1](https://arxiv.org/html/2308.07124v1)

原榜 #372。§2 先过滤能表达修改指令且能与前后代码配对的 Git 提交，再用受限约 5K 子集与同量级替代语料比较。Appendix J Table 13 的 Python split，同一 StarCoder 的 CommitPackFT+OASST 对齐提交格式后，Fix 从 30.4 升至 31.1，Explain 却从 35.1 降至 28.9；只计目标 loss 的分支提高 Synthesize 但总体不胜默认配方。语言、任务、训练 token 和执行测试是分开的分母。不能把短单测成功或原始仓库规模推成行为、安全或许可证保证。

### [Efficient Guided Generation v3](https://arxiv.org/html/2307.09702v3)

原榜 #774。[v2](https://arxiv.org/html/2307.09702v2) 已有 regex 状态索引、CFG 和多符号 token 的栈问题，不重报。v3 §3.2 新增 GPT-2 上固定规则、改变最大 token 数的版本对照，每个长度只测一次，计的是生成调用，未把两边构建和所有启动开销配平；§5 的约 50 MB 是作者对略扩展 Python 语法、使用未最小化状态机的索引工作点，不是任意 CFG 的上界。适合用来问运行时节省是否被预计算与内存抵消，不从语法合规推内容正确、现代版本性能或线上尾延迟。

### [Mirror Diffusion v1](https://arxiv.org/pdf/2308.06342v1)

原榜 #28。§§2.3、3.1–3.3/Alg. 1–2 把约束内域映到对偶坐标，不是在原域每步硬截断。负熵下逆映射使用 softmax，和更早 SSD-LM 的 simplex 路径相关；内点、边界有限 logit 和离散抽样的责任不同。构造未给等训练／服务预算比较，合法归一不能替代目标分布检验。

### [ZYN v1](https://arxiv.org/pdf/2308.06385v1)

原榜 #41。[早期固定树](https://raw.githubusercontent.com/vicgalle/zero-shot-reward-models/4937bd45085ea3296824b5a75ad53aec70ae055e/README.md)已给情感接口和 PPO 例，窗内采用 v1 §4.1.1/Fig. 2 的独立情感分类器对照。64 个 IMDB 短前缀，GPT-2 0.59→0.99、GPT-Neo-1.3B 0.61→0.99 是该分类器的平均结果，不是偏好准确率；原 critic 自评表不作独立回报，另计提示、生成与 PPO。

### [Three Ways of Using LLMs to Evaluate Chat v1](https://arxiv.org/pdf/2308.06502v1)

原榜 #102。[已公开树](https://github.com/oplatek/chateval-llm/tree/807ebeeb812ab24df13d8cbb8fde24ac188bef7a) 含竞赛结果和代码；v1 Tables 2–3 才是本窗可证的新对照。Relevance Spearman 全集 0.361，但 ChatGPT 组 0.060，DSTC10Persona 组 0.968。不是只改检索的等预算对照，也不能用全局相关预测同源两模型差距。

### [SLoRA v1](https://arxiv.org/html/2308.06522v1)

原榜 #113。§§4.1–4.2/Tables 3–4 先共享 mask，避免各客户端更新的非零支持合并后增密；再对服务器聚合 delta 截断 SVD。20News/ALBERT 的同作者记账 9.95 Gbit，LoRA 56.5±1.2、稀疏微调 57.6±0.3、SLoRA 58.6±1；末阶段尺寸不能免除前段稀疏更新与约 15.4 秒的一次 SVD，未认证真实异构网络或其他规模。

### [VisIT-Bench v1](https://arxiv.org/pdf/2308.06595v1)

原榜 #145。§§4.2–4.3/Fig. 9 双方均为模型生成的 690 对各由五人判断，93% 只属五人一致的 336 对。全体都不是 93%；GPT-4 平局约 10–15%，在强制协议里随机打破。不给人工核参考的效果略好只属该任务与文本描述视图，不证明不要基准真值或图像证据。

### [MMBench v3](https://arxiv.org/html/2307.06281v3#A3)

原榜 Replacement #762。[v2](https://arxiv.org/html/2307.06281v2)已有 CircularEval；v3 Appendix C/Fig. 7 新对比将 1,798 测试题缩至 1,226，既滤 Bard 拒答也排四类人相关能力。51% 只覆盖该子集，移除的 572 条不是拒答数，也不是所有题的重新评分。

### [CTP v1](https://arxiv.org/pdf/2308.07146v1)

原榜 New #381。v1 §§4–5/Tables 2–3 在按行业划分的 P9D 数据上，当前任务旧关系由前一 snapshot 给出，不等于回放旧原始样本；两个单侧 momentum 分支比双输入方案在 Rm 低，Table 2 上另加 replay 时 Rm 64.87→70.63、mAP@1 62.64→62.62。记忆存储、teacher 前向及关系比较均计费，不以复用旧几何承诺保存全部旧域能力。

### [EasyEdit v1 的评测对照](https://arxiv.org/html/2308.07269v1)

原榜 New #426。[作者日志](https://github.com/zjunlp/EasyEdit#readme)载 07-12 v0.0.1；v1 §5/Table 2 以可见模板、同义改写、无关行为和单跳新组合分别评分。SERAC 可靠性 99.49、locality 100.00，而单跳 portability 0.13；IKE 在单跳 67.56 但 locality 69.19。不是对所有改写方法、所有模型的成本或能力排序，更不能由改写成功签发新事实真值。

### [SEED v2 的 COCO 列名纠错](https://arxiv.org/html/2307.08041v2#S3)

原榜 Replacement #769。[v1 Table 3](https://arxiv.org/html/2307.08041v1#S3) 误标 COCO Karpathy test 的 M/R/B@4，v2 改为 B@4/M/R。BLIP-2 的 39.7/28.9/59.3、SEED-OPT 的 34.6/28.4/56.4 两行数值没有变；应按正确指标理解，不是重新评测或新 tokenizer。

### [SKiC v2 的模型迁移读数](https://arxiv.org/html/2308.00304v2#A1)

原榜 Replacement #795。[v1](https://arxiv.org/html/2308.00304v1) 已有技能词汇与组合示范；v2 Appendix A Tables 8–12 增加 Llama 2，CommaQA-E 的组合切片 base/chat 为 55.9/6.30，Table 9 七位加法 25.0/13.0；短位乘法和长度外推亦非稳定。聊天模板等条件不等同，部分拒绝是观察不是对齐导致退步的消融。保留新反例，不重报提示机制。

### [AutoMQM v1](https://arxiv.org/html/2308.07286v1)

原榜 New #436。[§§4–6、App. A](https://arxiv.org/html/2308.07286v1#S6)：直接方案让模型输出单个质量分；AutoMQM 让模型先标出错误词段、严重度和类别，再由固定 MQM 扣分规则汇总。WMT’21 人工 MQM 标注是示例池，WMT’22 专家对候选译文的 MQM 标注是验收参照；T5/T6 只覆盖英→德、中→英。表中的无参考只表示不给评审模型参考译文，不等无人类标注。T5 无参考的 PaLM-2 Unicorn 由直接分转为 AutoMQM 后，句段 Pearson 为 0.275→0.368、0.252→0.429；有参考的 Bison 英→德却从 0.394 降至 0.369（同格的成对准确率上升）。AutoMQM 用挑选的 few-shot 示例，零样本输出难解析，不能把差异全归给显式标错或称等预算提升。

T6 以词位集合的重叠计量：SP 的分母是预测错误词位；MR 的分母是人工标为严重错误的词位，预测为轻错也算覆盖，既不是整段精确匹配，也不是严重度分类正确。在英→德无参考对照里，Unicorn AutoMQM 的 MR/SP 为 0.580/0.150，而 COMET-WL 为 0.250/0.267；中→英同方向但幅度不同。更长的预测段可以多覆盖人工严重错词位，同时带来更多误报。Ch66 已把聚合评分、独立人工参照与局部定位的 precision/recall 分开；不据此授权自动修译、低资源语言迁移或减少人工审核，不写 Books。

### [DynamicFL v1](https://arxiv.org/pdf/2308.06267v1)

New #2，§§III–IV、Tables I–II。服务器在观测窗内暂冻客户端重选，但仍训练、收更新和计时；窗末在 Alg. 2 用预测带宽因子同时重权数据效用与预计时长，再决定参与者。长窗可少受单轮波动影响，也会延迟避开掉速者。Table II 的 `#1+MobileNet` 同用 Yogi：去跨轮策略、去预测的相对 Oort 时间倍率分别为 1.04×、1.25×，第二行依赖性不同；这是作者轨迹实验的时间读数。Table I 的数据集/骨干标名与 §IV-A 配置文字并不全对齐，汇总表又报告各自终点的时间和准确率，故不抽一个跨负载加速倍率或声称同目标实测。带宽采集与预测、轮内慢客户端和统计覆盖均计；不推实网、LLM collective 或隐私保证。[Ch36 联邦协作](../../../../books/part-04-training-system/36-distributed-training.md#联邦协作先定义共同对象再定义-merge)及后续预计回传已分选人与更新资格，具体观测窗只留报告。

### [Dynamic Planning with a LLM v1](https://arxiv.org/pdf/2308.06391v1)

New #42，只收 §§4–5、Table 1 与 App. A/Table 2 的新增可核对照。语言模型提议 PDDL 目标和未观察状态，规划器在既定领域谓词及动作内求解，执行反馈才更新观测并触发重规划。ALFWorld Table 1 两路均采 3 个可能状态：模型采样和随机采样总体成功率均约 0.96，而全表的语言模型 token 账为 633k/67k；成功 episode 的动作数为 13.16/15.02，不含 ReAct 的思考步，也不是时延。Table 2 去随机回退时 `n=3` 从 0.96 到 0.92，不能把完整分支的结果全归给模型采样。ReAct 未消费同一领域文件；规划搜索、领域建模和执行回读也要付费。七月仓库已有采样接口，未见该表。[Ch79 可行性检查](../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器)已有求解与真实环境分责，不改书。

### [LAW-Diffusion v1](https://arxiv.org/pdf/2308.06713v1)

New #191，§§3.2–3.3、4.1、4.4/Table 3。先编码各对象类别与框内位置，再交跨对象注意力提取关系、供去噪器读取；去位置对照仍将增强后的类别表示填回框，不是去掉整个布局。VG 128×128 同为递减 `3→1` 的含位置/去位置 IS 为 18.13/14.78；含位置改 `5→1` 后 IS 为 18.24，但三列 SRS 均比 `3→1` 低，作者选 `3→1`。不将小幅 IS 差说成统计显著；SRS 是预训练关系读出在该协议的代理，不等独立场景真值。布局标注、空间读出、引导求值和感知回归均付费，不由该表承诺区域外像素不变或更快生成。[Ch24 条件读口](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口)已有条件角色与时序分账。

### [Ground Manipulator Primitive Tasks to Executable Actions using Large Language Models v1](https://arxiv.org/pdf/2308.06810v1)

New #236，只核方法边界与 Evaluation/Table 2。把自然语言原语映到用于下游控制的任务坐标与控制方式描述，输出有统一格式，仍可能选错方向或控制语义。在 30 项作者任务的输出判断上，各模型零样本均为 0；五示例下 GPT-4 为 0.83、LLaMA-2-70B 为 0.13，GPT-3.5-turbo 三到五示例 0.70→0.67。该表不是执行成功率，人评细节与实机回归不由格式或比例补齐；示例准备、模型调用、坐标标定与独立控制验证都要付费。只采评价边界，不录具体控制参数。[Ch26 有状态的安全提交](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从动作建议到有状态的安全提交)已经保留控制器与动作准入权。

### [Context-Aware Planning and Environment-Aware Memory for Instruction Following Embodied Agents v1](https://arxiv.org/html/2308.07241v1)

New #416，v1 正文简称 CPEM；§§3–4/Tables 1–3。先预测任务相关对象，再为后续动作消费上一步上下文；环境记忆另保存已见掩码及动作后物体位置，用于处理暂时遮挡和避免重复搬动。Table 2 同一 ALFRED test-unseen 非模板设置下，完整模型 SR 46.11，保规划去记忆为 41.66，保记忆去规划为 42.25；括号是路径加权读数。Table 3 另一张表测验证集计划准确率，且模型大小只近似，不混作该 SR 的等预算消融。六月 ECLAIR 为带模板获奖变体，不重计。旧掩码复用依赖对象身份和观测更新，不能代替重新观察或真实环境；检测、记忆维护、重规划及控制验证另计。[Ch26 关系动作状态](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从外观状态到关系动作状态)的分责不变。

### [DP2O v1](https://arxiv.org/pdf/2308.07272v1)

New #427，Prompt Matching Stage/Alg. 2/Eq. (5)，Tables 2–4、7。作者用 GPT-4 生成候选并筛成有限提示池；冻结 RoBERTa 提供状态表示，由策略从已有池中选择提示。测试用 top-k 提示的策略权重合并多次底座读出的类别 log 概率，不是一次单选。Table 4 SST-2 随机 92.13、策略 94.03；MR 相似度 88.60、策略 89.07。Table 2 的 88.43 属 CR，不是 MR；MR 的 Prompt Examples/DP2O Examples 是 83.23/85.69，不作反例。真正反侧在 Table 7：较小底座选出提示再交较大底座，MR 得 80.38，低于手写 80.88 和本地完整路线 88.58。候选制备、筛选、策略训练和多提示读出都应计费；少量可训参数不能代总费用或跨模型可移植性。[Ch74 候选选择分责](../../../../books/part-07-agent/74-prompt.md#文字反馈与候选选择是不同收益来源)不变。

### [Structured Chain-of-Thought Prompting for Code Generation v2](https://arxiv.org/html/2305.06599v2#S4)

Replace #714。[v1 TIP/Table V](https://arxiv.org/pdf/2305.06599v1#page=8)已有草图再写代码、自然语言与程序结构的比较，完整方法在 HumanEval 的 60.64 Pass@1 也已在表中。v2 §§4.3–4.4 的实际新增：Table 4 同一 ChatGPT/HumanEval 下，完整 60.64，去基本结构 55.67，去输入输出结构 59.65，CoT 53.29；Tables 5–6 各换三组示例种子或作者，只证这些条件下的相对表现。删项同时改变文字和示例，不等长预算或独立语言结构因果；人工示例和两段生成都计费，单元测试通过不证明通用程序正确。[Ch79 形式对象边界](../../../../books/part-07-agent/79-planning.md#从原始语义到形式对象的边界)不因自然语言草图而改写。

### [A Stitch in Time Saves Nine v2](https://arxiv.org/pdf/2307.03987v2)

Replace #760。[v1](https://arxiv.org/pdf/2307.03987v1)已有低置信信号、检索核证与生成中修订，47.5→14.5% 不重报为新结果。v2 §4 新增：Fig. 9 在 10 个题材、50 个生成句上用 Vicuna-13B 全链，作者标定的错误比例 56→18%；Fig. 10 在 50 道 HotpotQA bridge 题上，直接给检索材料/逐步核证的整题错率为 38%/26%，不是句级分母。§4.3/Fig. 11 的误前提题专挑 50 道原 GPT-3.5 答错题，不把其 100% 基线或纠正后的 24% 错率外推到正常流量；改题可能改意图。额外生成、检索、修订和评分均非等预算；低置信是核证调度信号，不是事实判据。[Ch76 分层消融](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)已区分检索、支持与答案验收，不新写。

### [Bird's-Eye-View Scene Graph for Vision-Language Navigation v2](https://arxiv.org/html/2308.04758v2#S4.SS1)

Replace #830，仅采 [v1](https://arxiv.org/html/2308.04758v1#S4.SS1)→v2 的 §4.1/Table 1 基线修订。REVERIE 的 LANA 行补齐或改变三个切片，Ours 不变；test-unseen 上 LANA 的 RGSPL 从 14.25 改为 22.85，超过 Ours 的 22.34，尽管同切片 Ours 的原 SR 仍为 56.45、高于 LANA 51.72。RGSPL 是路径长度加权的远程目标定位成功指标，不是导航 SR 或实机时延。不能从更新一行确定是否重跑、比较预算或全部基线都同协议；不重报 BEV 机制。Ch66 现有分项和切片验收已承载，不写书。

## 5. 缺口与下一步

- **本窗终态保留项（来源档）：** 见 §2 与[该日恢复记录](../_sources/daily-20230816/DISCOVERY.md#非架构机构入口可证明的停止点)。Moonshot 官网和 Kimi Blog 原超时复查为有效空索引，其他机构缺具体同期目录；只有同窗原回放、发布记录或具名作者稿才重开相应项。403、无快照、邻批或空分支不代表机构零发布。混元持续暂停。保留项不用于正面证据、不进入 Books、不支持无遗漏断言。
- **本窗终态保留项（首公开待确认）：** [SpeechX 的冻结候选与证据](../_sources/daily-20230816/DISCOVERY.md#speechx-冻结候选与首公开疑点)仍保留 `2023-08-15` 原 arXiv 记录。微软页的较早元数据不能证明当时已挂同稿，也不能忽略；仅在获得同期页面、附件回放或具名作者公开记录时重开首公开判断。不用于本窗正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Avicenna（前两批、第三批准入及代表排除）；本会话协调者（第三／第四批确版、来源与需修项）；Euler（AutoMQM、最后九项实际正文及来源边界）

结论：通过

前两批复用已生效回执：首批纠正 #276 步长、ChatEval 分项、llama.cpp 修复身份及 C-Eval 制品；第二批四项核 #211 符号冲突、#337 BPC 上界和 Ch24 已有概率状态。第三到四批核比较分母、确版纠错和来源抽样；SpeechX 的日期冲突只入 §5。AutoMQM 的人工锚对照（覆盖与精确度方向不同）按 Euler 的局部核查收口。最后九项对回放六 New、三 Replacement 与精确版本，不重报早期 README 或竞赛；按回执修正 DynamicFL 重权对象与 DP2O 策略和对数概率。未改 Books，V3 单报另验。

- **第三批证据：** #28 [Mirror Diffusion v1 §§2.3、3/Alg.1–2](https://arxiv.org/pdf/2308.06342v1)的对偶域与逆映射成立，负熵不把边界 one-hot 送入有限对偶坐标，softmax 只给概率，不以此重报 SSD-LM。#41 [ZYN v1 §4.1.1/Fig.2](https://arxiv.org/pdf/2308.06385v1)核 64 个 IMDB 前缀、另一个分类器的 0.59→0.99／0.61→0.99；旧公开树只证已有接口和示例。#102 [Three Ways v1/Tables 2–3](https://arxiv.org/pdf/2308.06502v1)的 0.361／0.060／0.968 是同列三个不同人口，早期公开树不代替论文新增对照。三项采用边界通过。
- **第三批证据（续）：** #113 [SLoRA v1 §§4、6/Tables 3–4](https://arxiv.org/html/2308.06522v1)核共享支持、聚合 delta 的截断 SVD、同组 9.95 Gbit 和服务器一次约 15.4 秒，末阶段参数量不抵前段账。#145 [VisIT v1 §4.3/Fig.9](https://arxiv.org/pdf/2308.06595v1#page=10)核 690/336 与 93%、平局 10–15% 和 judge 读文本描述。#762 [MMBench v2](https://arxiv.org/html/2307.06281v2)已有 **CircularEval**，[v3 App.C/Fig.7](https://arxiv.org/html/2307.06281v3#A3)的 1,798→1,226 与 51% 为共同过滤对照，不把 572 解读成拒答数量。三项核心证据通过；MMBench 正文的 “CircleEval” 应改为 “CircularEval”。
- **Books 与版面待修：** 六项无必须补写书稿。Ch24 状态与读出、Ch31 训练奖励与独立评价、Ch30 初始化和完整开销支持三项仅报告。#102、#145、#762 的已有覆盖要从 Ch66 整章链接分别落到[平均值、切片与不确定性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#平均值切片与不确定性)、[EvalSpec 的参照与信息通道](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)、[从目标到证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从目标到证据而不是从指标到目标)。§3 在 #774 后的空行会将新增六行断出 Markdown 表；结构校验通过不代表实际渲染正确。
- **来源停止点实核：** 当窗北京时间约 23:43/23:44 的 Anthropic [Research 原档](https://web.archive.org/web/20230815154338id_/https://www.anthropic.com/research)／[Index 原档](https://web.archive.org/web/20230815154412id_/https://www.anthropic.com/index)解析得 23/42 个具名带日链接，无下一页链接；Research 最新是 08-08，Index 仅一条 08-15，SKT 是拟议合作，无新训练方案或对照。可关闭这两条目录，报告 §2 尚待同步。Google Blog 停在第二页，STUDY 与 #741 不另收；[DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)实际含 08-19→08-04 的可见切片，无 08-15，不能以此关闭 Google Publications。Moonshot master、ChatGLM2 main、ERNIE release/v1.5 与 develop 均复得有效 ref、空提交组且无续页，只关闭该窗各分支。OpenAI RSS、FAIR 日期切片、Qwen 主线 8 条及 llama.cpp 两条的有界停止依据可复用；不代签全机构覆盖。

V3 结构校验通过，不替代上述语义或版面判断。
