# 2023-12-09 Daily：机构、早稿与第二轮筛选

仅北京时间 2023-12-08，UTC `[2023-12-07 16:00, 2023-12-08 16:00)`。本记录是作者证据，不是独核。常规公告用当日原榜，不以单篇提交或日期标签碰巧相同替代。

## 机构补检

| 来源 | 实际入口、结果与停止边界 |
| --- | --- |
| OpenAI | [原 RSS](https://openai.com/news/rss.xml)实际 HTTP 200、解析 1,450 项，转 BJT 后 11-29 16:00 至 12-13 16:00 的相邻事件之间无 12-08 项。历史 Research 重放请求被重定向到 [12-08 19:14:35Z 实页](https://web.archive.org/web/20231208191435id_/https://openai.com/research)，HTTP 200 / 331,354 B、可见 DALL-E 3/ GPT-4V 系统卡与 process supervision 等旧卡，但已越本窗右界，只作邻近历史入口。所检新闻路径无新机制，不以 RSS、精选卡或社区讨论代整个研究目录。 |
| Anthropic | [当期 Claude 2.1 prompting](https://claude.com/resources/articles/claude-2-1-prompting)和 [Discrim-Eval](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions)原页分别标 12-06、12-07，是有关主题的临近日公开；没有证明 12-08 同版新增。当期 Research exact CDX 返回临时不可用页，当前目录不能枚举当时日档；不记零。恢复同窗保存的完整发布目录或带日具名原件才重开。 |
| Google | [Google Research 2023-12 月档](https://research.google/blog/2023/12/) 177,927 B，实见 12-08 [DP-AdaFEST 博客](https://research.google/blog/sparsity-preserving-differentially-private-training/)。其链接 [2311.08357 v1](https://arxiv.org/abs/2311.08357v1) 同机制已于 11 月公开（同 DOI registered 11-15 02:35:30Z），博客的稀疏或潜在墙钟语句不是独立新设备实测；不把这次讲解另计。[DeepMind Publications p8](https://deepmind.google/research/publications/page/8/)实际读到 12-06～12-10 邻段；12-08 POMRL 已见旧同核心正文，[NeurIPS 会前博客](https://deepmind.google/blog/google-deepmind-at-neurips-2023/)只是目录和活动入口。Google 两个已枚举切片不能替代旧 Pubs 的逐日论文可达性；具名更早/实质更新才重开。 |
| Meta/FAIR | [Research 12-08 05:31:40Z 原站回放](https://web.archive.org/web/20231208053140id_/https://ai.meta.com/research/) 200/241,344 B，为精选/导航而非逐日文献库；[AI Blog 第 8 页](https://ai.meta.com/blog/?page=8)当期项见 12-04/12-07，不移入 Purple Llama 先行事件。当天榜 #83 Pearl 与 #349 EMMA 另核，后者与先前 Meta Streaming 公告同族；目前不由目录给某一天的研究全集背书。 |
| Qwen | [Qwen](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-12-07T16%3A00%3A00Z&until=2023-12-08T15%3A59%3A59Z&per_page=100) 及 [Qwen-Audio](https://api.github.com/repos/QwenLM/Qwen-Audio/commits?since=2023-12-07T16%3A00%3A00Z&until=2023-12-08T15%3A59%3A59Z&per_page=100) 当前主分支两个精确查询均实返 `[]`；博客 RSS `/index.xml` 为 404，HF 精确仓的本轮点查连接失败。只关闭两条可见主支切片，不外推模型权重发布或旧博客覆盖。 |
| DeepSeek | [LLM](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2023-12-07T16%3A00%3A00Z&until=2023-12-08T15%3A59%3A59Z&per_page=100) 与 [Coder](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-12-07T16%3A00%3A00Z&until=2023-12-08T15%3A59%3A59Z&per_page=100) 当前默认分支均实返 `[]`；精确旧站 CDX/HF 点查连接未成功。这是 repo 切片，无同期可枚举 Research 历史页，不记全源零。 |
| Moonshot | [Kimi platform 现 Blog](https://platform.kimi.com/blog) 200/13,388 B，入口未给 2023 当窗可核题名；该路径 12-05～11 exact CDX 超时。不从现页面推旧研究未发；需带首发日的同版技术正文或当年目录。 |
| Hunyuan | 按既有暂停，未调用。只经用户授权恢复。 |
| Z.ai | [现 Research](https://www.zhipuai.cn/zh/research) 200/1,164,559 B，不是当日索引；[ChatGLM3 当窗默认主支](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2023-12-07T16%3A00%3A00Z&until=2023-12-08T15%3A59%3A59Z&per_page=100)实返 `[]`，旧 Research CDX 超时。不用仓零推论文零。 |
| Seed | [2023 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)，US/CN × paper/blog，page 0 / count 20，四份 HTTP 200、无后页。US paper 有 11/12 实体，PixelLM 目录 BJT 12-04、Vista-LLaMA 12-12；CN paper 声明 12、无实体；blog 两语种各 0 仅限该接口。缺实体和旧技术站仍隔离，恢复要求具名对象与发布日期。 |
| Baidu | [千帆 2023-12 账](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)明确 12-08 SDK 增开创建/查详情/查报告/停止评估调用；[同日志 2023-11](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B411%E6%9C%88)已有同核心四个 API，12-07 的新裁判不是本窗。仅 SDK 通达，不推出新的裁判、数据或评估协议。[ERNIE 主支当窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-12-07T16%3A00%3A00Z&until=2023-12-08T15%3A59%3A59Z&per_page=100)实返 `[]`，[旧博客路由](https://ernie.baidu.com/blog/zh/)实取网页未还原同期档、CDX 超时。需要独立研究原件。 |
| Xiaomi MiMo | [发行人 2025 中报第 11 页](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)明确首代小米 MiMo 开源推理模型在 2025-04。只将 MiMo 来源在本窗记不适用，不推到小米的其它团队。 |
| MiniMax | [中文新闻第 9 页](https://www.minimaxi.com/api/news?page=9&locale=zh)实取五项、`hasMore=false`，最早 2024-10-23，英文技术 Blog 路径的近窗 CDX 连接超时；不能由旧端点缺档推 2023 无研究。只在可得本窗具名旧模型制品或可枚举技术目录时重开。 |

## 早稿与异源时钟

- **CLadder：** [OpenReview v1 API](https://api.openreview.net/notes?id=e2wtjx0Yqu)和 [v2 API](https://api2.openreview.net/notes?id=e2wtjx0Yqu)均 HTTP 403；forum 是阅读挑战，直取 PDF 也 403，CDX exact 两条超时。[NeurIPS 官方目录](https://papers.neurips.cc/paper_files/paper/2023/hash/631bb9434d718ea309af82566347d607-Abstract-Conference.html)重新从 HTML 证 `citation_publication_date=2023-12-15`，不能倒推到本窗前。当前 [作者代码 README](https://github.com/causalNLP/cladder)回指本 arXiv 与同 forum；[精确主支当窗 API](https://api.github.com/repos/causalNLP/cladder/commits?since=2023-12-07T16%3A00%3A00Z&until=2023-12-08T15%3A59%3A59Z&per_page=100)为空。已见 8 月 HF 题集只关闭数据首发说法；仍接受本窗 arXiv 事件，不声称最早全球正文。仅在取到早于本窗的带公开钟同版本 PDF、或 OpenReview 可验证公开事件时回查并对比核心评价。
- **rsLoRA：** [作者博客仓历史](https://github.com/Damjan-Kalajdzievski/rsLoRA_Blog/commits/main/)实际 200，主分支所见最早 2024-02-12 的作者发布路径，2023-12-08 精确主题查声明无提交，公开搜索未找同文提前正本。聚合站的 Nov 27/28 标签与 arXiv 提交或本地时区一致、仍指向同 DOI，不能反证实际 12-08 New #23；只关闭这个可指认的博客先发途径。
- **Pearl #83：** [Meta 发布仓](https://api.github.com/repos/facebookresearch/Pearl/commits?since=2023-12-07T16%3A00%3A00Z&until=2023-12-08T15%3A59%3A59Z&per_page=100)实返四条：initial commit 12-07 21:15:19Z 即 BJT 12-08 05:15，另三条是包装/网站链接。不把 commit 等于 public 时间，也不把目前 README/JMLR 后版的上线宣称当作当时验证。当前仅能以本窗 arXiv v1 核框架能力和其评测，是否有改变 Agent/训练部署选择的独立机制另校准。
- **EMMA #349：** [Meta 作者原条目](https://ai.meta.com/research/publications/efficient-monotonic-multihead-attention/)现标 11-30，且[早期 Streaming 官文](https://ai.meta.com/blog/seamless-communication/)已有何时输出的机制。直取作者页现载 CDN PDF 和 [2312.04515v1 PDF](https://arxiv.org/pdf/2312.04515v1) 均为 HTTP 200，分别 1,045,176 B / 1,135,023 B、各 12 页。去 arXiv 页侧标识再规范文本并保序，两份各 4,979 个词，完全相同；没有可归给 arXiv 版的现载正文差额。PDF `CreationDate` 分别是 11-29 00:12:03Z 和 12-08 02:10:50Z，只是制件时间。原榜 #349 证本窗公告，不证 11-30 作者页已挂同一全文。不重算先前机制，不将当前附件冒称 11-30 已公开。仅在恢复同期作者页含同附件、同版附件公开快照或可验证日期的原始宣告时重判全文首公开和补证日期，不再等待可比 PDF 本体。

## 替换栏：已取得的精确父子版

所列版本以当日 Replace 位置和具体版本履历对号；下列组别标题不是另外计分。

| Replace 家族 | 父子差异与处置 |
| --- | --- |
| #534 OPRO [v1](https://arxiv.org/pdf/2309.03409v1) → [v2](https://arxiv.org/pdf/2309.03409v2) | **实质修订，送独核，不重复评分。** v2 新增一轮 50 候选与多轮轨迹优化、过拟合及不同搜索法对照，不只是 ICLR 样式；GSM8K 只在明确 PaLM 2 优化器/评委设定下比较，一轮 best test 60.8% 对五轮每轮 8 候选的 76.3%。生成数与每轮评估/状态的总成本不能混写为等 GPU 费，不由这一点宣称不需 validation；正文还明确 train/test 差距。后续只核新增对照/真实 owner。 |
| #570 CPU INT4 [v1](https://arxiv.org/pdf/2311.00502v1) → [v2](https://arxiv.org/pdf/2311.00502v2) | **纠正配置且新增证据，送独核，不重复评分。** 原吞吐表的分组之一从 4 更正到 32、保留 128；新附录 Table 4 把 Llama-2-7B 内存实测列为 FP32 22,057 MB、INT4 g128 3,772 MB、g32 4,928 MB。不是 INT4 理论字节也不比较 FP16，不能单从每组尺度开销解释全部驻留、CPU 算子性能或所有模型。 |
| #567 PromptAgent [v1](https://arxiv.org/pdf/2310.16427v1) → [v2](https://arxiv.org/pdf/2310.16427v2) | 34 页同，正文对照主要改链接脚注/分页，嵌入图片同，没找到新的规划、搜索或对照；项目代码/演示链接更新留版本事实，不重计论文。若有原仓新增算法、训练/执行接口才另查代码事件。 |
| #583 UFOGen [v4](https://arxiv.org/pdf/2311.09257v4) → [v5](https://arxiv.org/pdf/2311.09257v5) | 34 页同，归一正文唯一删除 UFO logo 致谢；逐页图像差异只落 pp.1、2、5，前两页同图片框，第五页若干缩略图框有裁切/位置变化；对照标题、实验正文及数值不变。无可确认的新增实验，不用图流差异判新增，不重计。 |
| #607 ICL 分类标签 [v1](https://arxiv.org/pdf/2312.00351v1) → [v2](https://arxiv.org/pdf/2312.00351v2) | 11 页及内嵌图相同，主要是章节/表位置抽取顺序和措辞；碰到的 plateau 讨论与数据拆分同文迁移，并不是新增实验。没有看到值得发审的任务或效果增量。 |
| #625 Social Choice [v1](https://arxiv.org/pdf/2312.03121v1) → [v2](https://arxiv.org/pdf/2312.03121v2) | 56 页正文总体同；mElo 可被 clone 干扰的陈述换位，不是新增保证/反证。仅见说明改写，图片序列不变，不重计当窗新评价机制。 |
| #501 Control-A-Video [v1](https://arxiv.org/pdf/2305.13840v1) → [v2](https://arxiv.org/pdf/2305.13840v2) | **新增消融，送独核，不重复评分。** 首帧条件和 18 人用户研究 v1 已有。v2 §4.3、Table 1 将 FFC 单加、两种噪声策略单加与组合从同一 depth baseline 拆开：FFC 的文本对齐 0.238→0.262，flow-based 单加的光流误差 4.78→3.66，但与 FFC 同开为 4.09；不能总结为模块改进必然可加，或把选定任务外推到无限长视频。Algorithm 1 是对既有运动噪声机制的明确化。 |
| #502 ProSpect [v2](https://arxiv.org/pdf/2305.16225v2) → [v3](https://arxiv.org/pdf/2305.16225v3) | v2 已有 Perfusion、InstructPix2Pix、双条件样例与同一用户研究。v3 把对象偏好总体 51.97% 展开为图形/CV 52.14% 与其他受访者 51.67%，然后说明 Perfusion/XTI 图取自竞品论文；是读法修正而非同预算横评或独立复验。版式变更大，未见支撑额外设计取舍的独立结果。 |
| #504 PIX2ACT [v1](https://arxiv.org/pdf/2306.00245v1) → [v2](https://arxiv.org/pdf/2306.00245v2) | v1 已有 MiniWoB++ 人工对照、WebGUM 与附录逐任务结果；v2 的新增说明把 DOM/自定义动作等基线口径和 WebShop 条件写得更显式，不据此宣布新 GUI 执行机制或 WebShop 上新 RL 实验；不重计。 |
| #508 DIFT [v1](https://arxiv.org/pdf/2306.03881v1) → [v2](https://arxiv.org/pdf/2306.03881v2) | **新增反证与评估边界，送独核，不重复评分。** v2 App. D.1 给 PF-PASCAL 测试的 506 张里 302 张也在训练集，Table 6 另给全量与去重子集，不能把全量监督基线当同口径泛化；D.2/D.3 补 HPatches 阈值和扩散时间步等敏感性。v1 已有 HPatches/相应任务与扩散特征，不能回写为 v2 首提。 |
| #618 Diffusion Handles [v1](https://arxiv.org/pdf/2312.02190v1) → [v2](https://arxiv.org/pdf/2312.02190v2) | 13 页，图片同；可定位的正文改变是首页项目链接补 `https`。无实质机制差额。 |
| #620 X-Adapter [v1](https://arxiv.org/pdf/2312.02238v1) → [v2](https://arxiv.org/pdf/2312.02238v2) | 12 页，归一 6,613 词序与嵌入图顺序一致；列表 project 链接变化不证明正文或独立软件能力更新。 |

重点 12 个父子版实比完成；四个差额待非作者复核。Replacements 的其余栏位按主线与纠错信号筛选，不自动成为 200 项逐篇全文任务。

## Cross 栏追加筛选

读取 [当日原榜](https://web.archive.org/web/20231208044849id_/https://arxiv.org/list/cs/new) 全部 Cross #385–424 标题；对 #385/387/391/394/395/401/405/406/412/414/416/419/421/423 逐项读取原榜完整摘要。以下是拟准入与代表边界，不授追加候选证据完成。

| 原榜线索 | 暂定处置及校准问题 |
| --- | --- |
| #387 [FdeHBO](https://arxiv.org/abs/2312.03807v1) | 拟收 6：在下层强凸、上层可非凸的随机双层问题中，用一阶信息有限差分近似矢量乘积，检查 $\epsilon^{-1.5}$ 的样本口径、约束与外层驻点，不能当作深网端到端收敛结论。 |
| #416 [DiaPer](https://arxiv.org/abs/2312.04324v1) | 拟收 6：Perceiver attractor 替换旧 encoder-decoder attractor，对长音频的时延与重叠说话人给受控对照；只有时间/内容维限制与质量、识别损失都确证才保留，不把 diarization 泛化成语音 LLM。 |
| #419 [Diffusion Speech Enhancement](https://arxiv.org/abs/2312.04370v1) | 拟收 6–7：将监督条件、前向过程、preconditioning、loss 权与 sampler 分离，检查高低 NFE 的同口径以及逐因素归因，不把摘要算力因子作实测 wall-clock。 |
| 代表排除 | #394 天气预报、#400 蛋白与 #421 MRI 异常检测不因使用 Transformer/LLM/扩散就纳入；#421 有训练期改动但摘要证据只限 MRI 异常判别，未证通用采样成本。#401 为视频编解码熵编码器，非生成模型推理。#405 专项比赛比较已知编码器与联合训练；#412 个性化联邦拆分与 #414 Markov 约束优化未给本路线直接可用的设置，除非有可转移的新边界再开。 |

## 第二轮首批筛选，待非作者

以下是原榜完整题摘的实际拟判，不是证据已审；与 09 已校准九项互不复审。

| 原榜线索 | 暂定处置及校准问题 |
| --- | --- |
| #25 [MoPE](https://arxiv.org/abs/2312.03734v1) | 拟收 6，跨模态条件化 prompt 层/共享与实例专家分责；核不同冻结骨干、路由退化及计算，0.7% 参数不等低线上费用。 |
| #54 [DreamInpainter](https://arxiv.org/abs/2312.03771v1)、#55 [DiffusionAtlas](https://arxiv.org/abs/2312.03772v1)、#71 [AnimateZero](https://arxiv.org/abs/2312.03793v1)、#85 [AVID](https://arxiv.org/abs/2312.03816v1) | 同主题但分四家族；拟核主体 token 选择/文本干预、固定 UV 场导致的编辑约束、首帧条件化的时间窗口、以及超固定窗口的中帧重叠。按有无控制对照和真正跨窗口一致性决定是否分别达到 5–7；不接受只凭视频展示的通用质量。 |
| #188 [VRPTEST](https://arxiv.org/abs/2312.04087v1)、#260 [Proxima](https://arxiv.org/abs/2312.04257v1) | 拟收 5–7，分别限定视觉指代方式的可比性、及存储侧 ANN 图读与近似提前终止；核分母、真实/模拟硬件、延迟/召回位置。 |
| #273 [Prompt Highlighter](https://arxiv.org/abs/2312.04302v1)、#312 [Smooth Diffusion](https://arxiv.org/abs/2312.04410v1)、#353 [RAVE](https://arxiv.org/abs/2312.04524v1) | 拟核三个不同设计：对高亮 span 控制条件并重算；step-wise latent 变化约束和可验证插值代理；借跨帧噪声组开销换时间一致。分别核多遍生成、反例以及与更早工作/项目页去重。 |
| #369 [PlayFusion](https://arxiv.org/abs/2312.04549v1)、#375 [GenTron](https://arxiv.org/abs/2312.04557v1) | 拟收 6–7，前者语言事后标记无目标行为与离散瓶颈，后者 DiT 文本条件和 I2V 对照；只针对明确可比因素，分别保物理上线限制、视觉/文本人评分歧和规模混杂。 |
| #83 Pearl、#349 EMMA | Pearl 等待框架实际机制准入；EMMA 送校准的是现载作者 PDF 与 v1 等文、且旧机制已披露的去重结论，不拟重复准入或赋全球首发日。 |
| 代表排除/仅防御信号 | #24 诊断置信、#88 领域动作帧、#340 可视化 demo、#381 3D 渲染实现暂未给本项目 owner 的直接新增；#31 综述不收；#59/#209 只保模型防御与评测边界，后者不采用攻击方法或复现。#101/#127/#356 仍须查超过可行性说明的机制与本项目适用性。 |

接续：无须重比上述 12 对或重扫 Cross 标题。交第二轮与四项重要修订的局部独立校准；剩余可执行任务是 Replacements 的其它主线标题/纠错信号筛选和 New #101/#127/#356 的定点歧义，其后再深化经准入的新增证据。机构缺档不得用于正面证据、Books 或无遗漏判断；未完成候选及等待独核不是外部终态。
