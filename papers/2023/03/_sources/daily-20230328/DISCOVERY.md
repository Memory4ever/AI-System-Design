# 2023-03-28 Daily：发现与首批校准交接

北京 2023-03-27 完整自然日；UTC `[2023-03-26 16:00,2023-03-27 16:00)`。这是作者准入停点，不是独立审核。

- [UTC 03-27 CDX 短戳](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230327&to=20230327&output=json&filter=statuscode:200&limit=9)实取 9 个候选定位，长戳请求 TLS 失败。实际[原榜 00:31:22Z](https://web.archive.org/web/20230327003122id_/https://arxiv.org/list/cs/new)及[05:45:26Z](https://web.archive.org/web/20230327054526id_/https://arxiv.org/list/cs/new)同 SHA-256 `6518c457e7422b2d1ab47b2a6489757db91b8cf3da2960ac9289a213532045d6`；[01:17:37Z](https://web.archive.org/web/20230327011737id_/https://arxiv.org/list/cs/new)字节不同但三段和主公告头仍均标 Mon, 27 Mar 23。New #1–304/Cross #305–336/Replace #337–499；抓取时钟不是公告日期。
- 本窗 [DataCite 登记](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-26T16%3A00%3A00Z+TO+2023-03-27T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)毫秒闭上界，实际第 1–3 页 300/300/72 条、672 个唯一 DOI。首请求超时，限范围恢复成功。仅日期交叉与漏项补检，不作 Replace 归属证据。CS 榜外命中仅定点复查易误收题名，例如 #2303.14125 动态因子统计、2303.14023 多智能体一致性控制、2303.13644 扩散 PDE，未发现项目基础模型或训练/推理接口增量，不扩大到这些学科。
- 约定分组内按训练和模型机制、语言评估/检索、视觉及跨模态表示、生成和资源共享、部署硬件、Agent 主题收窄，再读相关完整题摘；Cross/Replace 同 ID 归并。榜总条目不是筛选/候选数，不逐条审查宽榜或读受限内容。

## 首发拟入选

| 原榜及确版 | 约束 → 增量 → 待核的设计决定 |
| --- | --- |
| #35 [Diffusion GAN for ASR](https://arxiv.org/abs/2303.13559v1) | 无配对语音/文本的对抗训练需要判别端监督 → 给生成与参考同族随机噪声、让判别器按噪声时刻读输入 → 核匹配 wav2vec-U 的控制条件，判断训练稳定性改善与额外判别负担。 |
| #48 [Symbolic Neural Verification](https://arxiv.org/abs/2303.13588v1) | 非符号统计界难保跨层关联 → 用二次关系表达并对证书作半正定松弛 → 只核防御性验证的 soundness、松弛和计算边界，不读或提供任何攻击操作。 |
| #50 [Code-Mixed LM Data](https://arxiv.org/abs/2303.13592v1) | 多语种合成「像混语」不等保留原义 → 分测任务理解、输出语言形态和语义错置 → 检查能否用仅语种合规的代理接受合成数据，不推广到全部语言。 |
| #53 [Adaptive Similarity Bootstrapping](https://arxiv.org/abs/2303.13606v1) | 对比学习中的邻居正例迁到自蒸馏可坍塌 → 随潜空间质量调整跨样本 bootstrapping → 比较邻居开关、崩溃和反侧，判断何时回退同样本视图。 |
| #80 [Contrastive Temperature Schedules](https://arxiv.org/abs/2303.13664v1) | 长尾上固定温度可能偏某类判别粒度 → 切换 group/instance discrimination 的温度日程 → 核频组和尾组的相反收益，不把样本日程等同普遍更优。 |
| #94 [DOODL](https://arxiv.org/abs/2303.13703v1) | 一步 denoise 的代理梯度不一定与最终图方向一致 → 对可逆求解路径的真实生成像素反传、优化初始 latent → 比较代理误差、墙钟和完整求解开销。 |
| #111 [LFDM](https://arxiv.org/abs/2303.13744v1) | 视频直接合成耦合外观和运动 → 只生成 latent 光流序列，warp 源表征并解码 → 核遮挡/大运动边界及独立重训解码器的成本；不是 flow matching。 |
| #112 [EdgeTran](https://arxiv.org/abs/2303.13745v1) | 单以模型 FLOPs 选移动部署会错预判峰值与延迟 → 对设备和 Transformer 配置联合建模并做块级 grow/prune → 分离同设备模型改善、换卡差与真实功耗协议。 |
| #117 [Sparsifiner](https://arxiv.org/abs/2303.13755v1) | 空间稀疏掩码可能漏语义邻居 → 先预测内容相关连接再稀疏 attention → 计掩码成本并分离理论 FLOPs 与 kernel 执行。 |
| #147 [MuxFlow](https://arxiv.org/abs/2303.13803v1) | MPS 空间共置不单独保护在线负载 → 给内存/计算两类隔离与可动态调度的离线余量 → 核隔离失效/回退和实测使用率的完整工作负载，不作租户安全保证。 |
| #153 [Error Analysis Prompting](https://arxiv.org/abs/2303.13809v1) | 翻译系统级相关不一定覆盖句段评价 → 先列错误再打分，并比较打包多个样本的偏置 → 核评价粒度、样本顺序和稳定性。 |
| #158 [ABLE-NeRF](https://arxiv.org/abs/2303.13817v1) | 单体渲染积分对视角依赖外观有局限 → 光线上 attention 与可学习局部视角嵌入分工 → 核对高光/透射的表征边界、数据与实际 FPS。 |
| #162 [kNN Prompting](https://arxiv.org/abs/2303.13824v1) | 任务训练例难无限塞进 prompt → 用模型输出分布建离线邻居库，不把 logits 直接映射为标签 → 核检索规模、各种校准基线及索引成本，不把 beyond-context 等作模型窗口扩容。 |
| #164 [HAST](https://arxiv.org/abs/2303.13826v1) | 易合成样本的量化对照可能漏困难输入 → 生成与训练两阶段分别引入难度，再做浮量化特征相符 → 检查真假校准人口、哪些层/网络具条件，勿从任务分推 kernel 收益。 |
| #189 [Fantasia3D](https://arxiv.org/abs/2303.13873v1) | 几何和外观由同一体渲染混合 → 法线条件与显式 BRDF 材质分别优化 → 核可重照和编辑由哪个表示接口支持及定性边界。 |
| #190 [QD-DETR](https://arxiv.org/abs/2303.13874v1) | 视频片段模型可能借无关内容偏差忽略问题 → 显式跨注意力及不相关视频—文本负对校验 query 依赖 → 核消融是否真正控制 query 与显著性混淆。 |
| #195 [Analogical Prompts](https://arxiv.org/abs/2303.13898v1) | 没有旧样本不能直接估计新骨干的表示漂移 → 以新类样本探索旧类特征并修正旧 prototype → 核仅保 prototype 的收益、容量和漂移估计反例。 |
| #207 [Successor Features / Concurrent Composition](https://arxiv.org/abs/2303.13935v1) | 已学连续基本技能不必为组合任务逐一重训 → 对 successor 特征合成策略分布 → 核未见任务的奖励可组合假设及只在 Pointmass 的有效性。 |
| #223 [OT Reward Labeling](https://arxiv.org/abs/2303.13971v1) | 校准后日期去重：[OpenReview 01-23 10:22:00Z 的实际公开回放](https://web.archive.org/web/20230123102200id_/https://openreview.net/forum?id=MhuFzFsrfvH)同题盲审记录 `MhuFzFsrfvH` 的 `readers=[everyone]`，正文题摘已披露同一少量示范配离线轨迹、最优传输对齐、把相似度转为奖励；档案 SHA-256 `850723398a5dca486977700ce1a065801299252c7895b16ad677fc08b04d0c56`，原 PDF 链接在该回放可见。实时 forum 为验证中间页，API 两路及 attachment 为 403；不把 January 回放日当论文提交时刻，也不声称逐表复原旧 PDF。没有具名本窗额外独立命题，不以 arXiv v1 的榜日再登记旧事件；仅有具名实质差额才重开。 |
| #231 [LINe](https://arxiv.org/abs/2303.13995v1) | ID/OOD 的差异可被分类器不相关维度淹没 → 按类选神经元及 activation clipping → 核 ID 性能、阈值和远/近 OOD，限受测通用图像分类。 |
| #245 [Free Language Modeling](https://arxiv.org/abs/2303.14038v1) | MLM 被破坏词元比例决定直接监督人口 → 把每个位置的遮挡上下文与全位置预测解耦 → 核防目标泄漏、墙钟与单位训练数据量，这不是用户暂停的 Hunyuan 源恢复。 |
| #297 [Scaling Expert Language Models](https://arxiv.org/abs/2303.14177v1) | 一体化稀疏模型训练仍跨 GPU 同步 → 按 corpus 自动簇独训专家、推理稀疏组合 → 分别核训练通信代价、同参数/同 token 的对照、路由误差与推理费用。 |
| #300 [Make-It-3D](https://arxiv.org/abs/2303.14184v1) | 单视图几何与不可见纹理证据不足 → NeRF 粗阶段与带纹理点云细阶段分责、用冻结 2D 模型先验填未见视角 → 核参考保真与新视图伪细节，不称恢复真实几何。 |
| #302 [FastViT](https://arxiv.org/abs/2303.14189v1) | 多分支训练与推理访问成本不必相同 → 用结构重参数化把 token mixer 多分支折叠 → 核等价运算范围和同设备延迟，区分训练负担与实际吞吐。 |
| #304 [Masked Scene Contrast](https://arxiv.org/abs/2303.14191v1) | 逐帧 RGB-D 视图匹配成本高、纯对比有塌陷风险 → 在场景点云造视图并交叉 mask 重建外观/法线 → 核计成本与独立重建贡献。 |
| #308 [Scaled Integer ViT](https://arxiv.org/abs/2303.13601v1) | 校准后日期去重：[出版社 2023 年 2 月 Vol.12 No.1](https://wireilla.com/engg/eeeij/vol12.html)与[同题同作者正文](https://wireilla.com/engg/eeeij/papers/12123elelij01.pdf)均匹配 v1 自注，期刊正文 DOI `10.14810/elelij.2023.12101`；期刊 PDF SHA-256 `73a0fd305bb9818b77b98fde2c1916d86aaf46aade903606582ec0710839d6ab`。定点并读 §4–6/Tables 1–2，整数 scale 传递、LayerNorm 逆平方根、Softmax/GELU 近似与算子误差已在期刊；没有受测端到端整图、芯片时延或新增独立实验。期刊所载月份作日期口径，不用 PDF 内部生成时钟或 Crossref 404 推上线时分；精确日不造。 |

分层边界：#26 [Text-to-SQL 评估](https://arxiv.org/abs/2303.13547v1)的既有 ADVETA 替换切片反转、添加切片不反转，独立读表 2 后确认没有针对该差异的新评价机制或分母，不入选；#71 [GEC](https://arxiv.org/abs/2303.13648v1)人工评估发现表面改写与自动分冲突，独立准入后作为局部评价反证写入报告；#215 [PGAS](https://arxiv.org/abs/2303.13954v1)有通用 inspector/executor，但文中只证明 Chapel 的非训练应用，不以跨系统类比入选；#227 [Machine Psychology](https://arxiv.org/abs/2303.13988v1)拟议方法规范与研究领域，不以摘要中的类比等同已实测的新增可靠性协议；#285 [smart space 原型](https://arxiv.org/abs/2303.14143v1)以可解析家庭设备动作显示可行性，未见新的执行或验证机制；#42 特定胸部 CT 领域应用只由标题排除。可能涉及受限操作的线索停止，不读正文、不送审；普通防御不因此排除。

## 已识别的 Replace 队列

已读取相邻版原件的作用点；[非作者校准](ADMISSION_REPLACE_COORDINATOR.md)核准 #379/#387/#397/#414/#446 五项，以下保留差额及排除，不重报先发：

- 拟入 #379 [Sparse Abstract Machine v2](https://arxiv.org/pdf/2208.14610v2#page=12)：SAM 与 CUSTARD 都已在 v1，不能把重述算新增。v2 §6.4/Fig.15 对固定非零数、改变矩阵维度的合成 SpM*SpM 重放 ExTensor 模拟：有限 tile 容量、跳空和 n-buffering 可重现分区趋势。模拟只够说明从无容量约束的数据流表示可绑定此配置，不能充当实芯测量或一般加速。
- 拟入 #387 [VLM bags-of-words v3 Table 6](https://arxiv.org/pdf/2210.01936v3#page=20)：定点比较推翻初步「仅重排」。[v2 Table 6](https://arxiv.org/pdf/2210.01936v2#page=18) VG-Relation 的原 CLIP 列 .63 改为 .59，CLIP-FT 和 NegCLIP 仍 .63/.81；比较前者相对非 hard-negative 微调由持平变为不同，是评价基线纠正线索。v3 另陈述句序扰动使用三个 seed，但原检验/负例算法和下游任务大部同表数值均旧；不推断所有方法重跑，不把差值归因某种未披露参数。
- 拟入 #397 [TaskRes v2](https://arxiv.org/pdf/2211.10277v2#page=14)：W2R/R2W 的同 4-shot、50k ImageNet 对照新增。TaskRes 3037/1702，CoOp 4161/4599，CLIP-Adapter 3542/2925；保留旧正确样本较多，纠正旧错例也较少。低样本残差方差、加性残差机制和多数据集总体曲线已在 v1，只保新分项证据。
- 拟入 #414 [IRL Misspecification v2](https://arxiv.org/pdf/2212.03201v2#page=7)：定理 2.6 的固定环境等价前提补清，给出跨转移核的策略排序等价不必来自一般线性缩放/势整形的具体反例；审区分量词、起始分布、固定折扣，不重报已有推导或稀疏先验例。
- 排除 #423 [Analogical Reasoning v2 Fig.4](https://arxiv.org/pdf/2212.09196v2#page=5)：[v1 Fig.4](https://arxiv.org/pdf/2212.09196v1#page=5)已比较数字矩阵和另一项图形 SPM 的核心趋势。v2 图注明确数字矩阵 40 人、图形 SPM 80 人且后者没有三规则项；这是分母澄清，不是新增独立人群实验，不能把不同分母写成同人交叉实验或从趋势推模型内在机制。
- 拟入 #446 [合成分类多样性 v3 §4.2](https://arxiv.org/pdf/2302.03298v3#page=5)：定点核有新增。原文每类 60 张用于抽特征，另写 1% 但未说明足以换算的切分；不是跨类总数。全部支持混合与仅随机三份局部混合，分别训练 ResNet-50 后在真实 CIFAR10 test 为 35.01% 和 52.6%。不是 v2 主结果刷新；变化包括采样支持与条件混合，不独证多样性的因果，亦不推划分独立、合成预算或域外迁移，不引用图像素材。
- 拟排 #371 [数据—事实预测 v2](https://arxiv.org/pdf/2207.14251v2)、#489 [Top-Down Attention v2](https://arxiv.org/pdf/2303.13043v2)：相邻两版提取正文相同，未见设计影响。#435 [Image-to-Point v2](https://arxiv.org/pdf/2301.05709v2#page=8) 两版第 8 页均有 1/5/10/25/100% 标签比例、同五个 mIoU 差及少数类对照，文字在换版中移位；不把曲线衰减当新实证。#454 [VDI v2](https://arxiv.org/pdf/2303.00040v2#page=7) 前版已有 Algorithm 1，Novel-word OOD 表 1 和消融表 3 的核心两行与动态/静态对照相同，前版也已说 ActivityNet-Captions 可被较长片段名单混淆；不能用算法块和边界文字移动当新实证。
- #485 [Sparks v2](https://arxiv.org/abs/2303.12712v2)原榜修订，提交 03-24 17:07:43Z，作者未在 v2 摘要给出足以判断安全范围内的版本差额。仅限非操作性评价的具名版本变化证据；不读或转交其中可能受限的操作性内容。必要的可用独立证据须限定到安全的章节或作者说明，只复查这个家族。v3 提交 03-27 22:36:40Z 在本窗外。

## 每日机构切片

### ChatGLM-6B #241 当窗公开差额

- 当窗正式 Research 题录未恢复；[默认支 API 精确 UTC 窗](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-03-26T16:00:00Z&until=2023-03-27T15:59:59Z&per_page=100)复取仍 403。为判定具名 [PR #241](https://github.com/zai-org/ChatGLM-6B/pull/241) 的相邻公开版而定点读 [UTC 03-27 13Z](https://data.gharchive.org/2023-03-27-13.json.gz) 与 [14Z](https://data.gharchive.org/2023-03-27-14.json.gz) 原件：`28002314687` 是母仓 reopened，`2023-03-27T13:30:15Z`，head `6a5267aef7f33a69aababaa517772837c5837bd0`；`28003876556`、`28004154033` 是 `Cherrysaber/ChatGLM-6B` 的 `refs/heads/dev-multi-gpus` 两个后续公开 push，`14:13:02Z` 指向 `c31d9c0984818849ac3ab00b2641ba727642920b`，`14:20:50Z` 指向 `c313af0639b9d1c27a8d5e65f73b6ed683e63ee3`。三个时刻都在北京 03-27，不用 git 邮件作者日期代替公开事件。不将 03-28 的默认支合并时刻覆盖本窗。
- 只送审这组同家族差额：[公开的旧 head `8101d75`](https://github.com/zai-org/ChatGLM-6B/blob/8101d75ab8cff4de38ad17e4f8d12af473232df1/utils.py) 的整层分配/重切分在[先前报告](../../27/README.md#4-证据与知识整合)；[相邻版的精确补丁](https://github.com/zai-org/ChatGLM-6B/pull/241.patch)的 6/8 与 8/8 才把默认分配中的词嵌入、最终 norm、输出 head 放同一首卡，并引入手填 `device_map` 覆盖默认选择；成功回退后才另存 tokenizer。有此静态边界证据但未做跨系统实测，不确认注释所称 Linux/Windows 行为；不保证用户自定义 map 遵守自动布局，也不把任意 `ValueError` 等同缺索引。候选是公开 PR 的实质修订，非最终 release，不重复计先前家族评分。

- [OpenAI Research 同窗回放](https://web.archive.org/web/20230327121411id_/https://openai.com/research)实返 Research index；RSS 1492 项裁窗 0。Anthropic 近邻 03-27 16:09:30Z 在右端之外，不代本窗材料。
- [Google 旧 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-26T16%3A00%3A00Z&published-max=2023-03-27T16%3A00%3A00Z&max-results=50)本窗 0；[旧 DeepMind 同窗 Blog](https://web.archive.org/web/20230327020409id_/https://www.deepmind.com/blog/)实际有 Blog 页，但未提供本窗可定日的研究题录；Pubs 定位的 UTC 03-26 06:59:55 在左端之前。Meta Newsroom 本窗 1 项谈 Facebook 新闻业经济效益，标题明确出范围；FAIR Research 近邻 UTC 03-25 22:19:45 在窗外。
- Seed `x-tt-locale` US/CN × 类型 1–4 同年裁窗，US 11/0/0/0、CN 0/0/0/0，均终页，标签无本窗一项；不外推语言与历史全集。Z.ai/ERNIE 旧仓当窗 403 限额，隐去无关信息，仍受阻；DeepSeek 近邻 02-01、MiniMax 中英文近邻 2026，不把入口存在日当历史研究证据。
- Qwen 04-11、Moonshot 2023-04、MiMo 2025 具名路线不适用；Hunyuan 用户暂停，未访问。

Z.ai 换到规范原仓 `zai-org/ChatGLM-6B` 后的同窗精确接口及 `PaddlePaddle/ERNIE` 的相同窗复取都实返 403 限额，原件为 `/tmp/asd-d0328.glm.retry.json` 与 `/tmp/asd-d0328.ernie.retry.json`；不以邻窗可访问代填本窗。
