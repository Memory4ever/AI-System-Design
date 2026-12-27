# 2023-07-15 原 12 项独立复核

本记录从原日报 §6 保留前轮 Avicenna 对原 12 项、来源及 CM3leon 线索的证据范围。当时提到作者修改处均已转入新版；以当前日报 §6 与 [最终读回](FINAL_READBACK.md) 为当前验收。

**时间与来源。** 独立重取 [窗内旧榜 00:26:18Z](https://web.archive.org/web/20230714002618id_/http://arxiv.org/list/cs/new)、[窗内新版 15:32:53Z](https://web.archive.org/web/20230714153253id_/http://arxiv.org/list/cs/new) 和 [窗后 16:03:08Z](https://web.archive.org/web/20230714160308id_/https://arxiv.org/list/cs/new)；按主 Abstract 锚与 ID 去重，旧榜 601、新榜及窗后同榜均 394（225/39/130），三份排序指纹与 Discovery 对上。核对全部 12 个位置；#315 是新版独有 Replace，07-12 是 v2 提交而非公告日。DataCite 复跑为 613 条、1 页，适用分类 174 个 ID、173 在榜，唯一榜外 2307.06610；复用签名的范围排除，不拿登记时钟代公告。按 IR/MA/OS/PF 主或交叉分类在新版做有界查漏，共 13 个锚；#29 已入选，#38 全题摘为特定系统综述的筛选应用，#42/#84/#150 等是通用存储、推荐或传统控制，不扩大为全榜逐篇审阅。排除信号另核 #313 两版 Alg.1/§III–IV、#366 两版 §3.2、#163 的 exact v1 §4.2–5.3/Table 1–2，保留原排除：前两项未见实质新机制/对照，后项保留普通题反退，但所测是单一题造、单一 GPT-3 的改写与过滤配方，不采为普适否定或事实判断。其他排除项未全核。

机构层重取 Anthropic 同期首页、Google 七月 Blog、FAIR 与 Meta Research 实际截面，复算 OpenAI 当前 RSS 七月六条（窗前后相邻 07-07/07-18）、Seed 领区 US 的 10+1 论文末页与 0 Blog；抽核 ChatGLM2 提交 a256076 仅 README/许可文件。后期官网、分支和目录均不等于同期全集，精确窗缺档不是零命中。DeepSeek 两个原仓的 GitHub 元数据分别仅证实 [Coder 仓创建于 2023-10-20](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder) 与 [LLM 仓创建于 2023-11-29](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM)，不证明机构七月无公开事件。未逐一重放机构全部 CDX、提交或历史目录，暂停源未访问。

**CM3leon 要局部重开，不是继续等博客时钟。** 原 §5 对官号晚转发及回放的解释正确，但新找到[共同作者 Armen Aghajanyan 的当时发布帖](https://x.com/ArmenAgha/status/1679864115425345536)。实取 [X oEmbed](https://publish.x.com/oembed?url=https%3A%2F%2Fx.com%2FArmenAgha%2Fstatus%2F1679864115425345536) 核作者与明确的发布表述；[短链](https://t.co/KEGNFqFt3l)实测 200 到[同一 Meta 论文页](https://ai.meta.com/research/publications/scaling-autoregressive-multi-modal-models-pretraining-and-instruction-tuning/)，论文页和 17:14:35Z 的原回放均列其为作者，后者已有 PDF 下载链接。帖子 ID 换算为 2023-07-14 14:43:10.140Z，即北京时间 22:43:10.140，在本窗。它是作者发布事件和论文入口公开的窗内证据，不是 Blog 初始上线时钟、全球首次时分秒或 PDF 字节同一性的证明。论文页题摘的同一 decoder 联合生成/补全两模态及检索增强预训练有明确准入增量；请作者以当时 Meta 原件为主，在 §2–5 复原该家族、评分、证据与 Ch24/Ch27 owner 取舍，不拿后来的 arXiv 版本回填七月文本。若原 PDF 确实不可得，须列清缺少的命题证据并隔离，时间不再是同一个缺口。

**CM3leon 原件续审入口。** 实取 Meta 论文页的 19 页 PDF（HTTP 200，1,083,803 字节），下载资产名 `358725877_789390529544546_1176484804732743296_n.pdf` 与 17:14:35Z 快照所链接资产名相同；核封面、摘要及 §2–4。PDF 的原始 CreationDate/ModDate 仅是文件元数据，未用作公开时钟；未取得快照直存的 PDF 字节作同一性比较。相对 RA-CM3，§2.2 取消 query pair 的更高损失权重并阻止掩码跨模态边界；§4 另作多任务监督适配。§3.2/Table 1 的 4.88 是 CM3Leon-7B 在有两份推理检索文档时的 MS-COCO FID-30K；不能写成无检索分数，也不能把 Fig.2 跨模型训练比较归功于单一改动或外推为同质量端到端提速。该 PDF 已可用，作者无需等待博客精确时刻或另找后版来开始。

**现有候选的证据与书稿处置。** 首批 #29 Table 2 的 6h/24h 下游反转成立，单独验期限与 RST 不是端到端加速；#206 Eq.1 是固定前缀、按 token 的真/伪延续排序，Table 4 仅受限生成核验。这两项与 Ch28 的生长成本及 Ch66 的输入扰动确有区分，仍须 owner 决定最小采用并在有写入时独立验实际段落。#222 Table 3 的 26.0/7.9/66.1 和前缀 EM、#221 Table 4 的 MSVD 反侧、#216 §3.1/§4.2 的重对齐及比较边界支持现稿主判断；Ch22 C3、Ch27 VideoCC 现有覆盖成立，mBLIP 保持仅报告。

| 后续准入 | 独立原件核验及最窄处置 |
| --- | --- |
| #63 ASR 纠错，v1 | §4.2 Table 5–6：Clean 五次按参考答案选仍为 15.90% vs 3.35%；是有限采样的 oracle 选择，不是线上能力上限。Ch23 DLM-ASR 已承载保留声学支持及多候选的设计选择，可作已有覆盖/反例，不外推到 N-best 或听声修订。 |
| #133 UCPA，v1 | §5–6 Fig.2–3：域内无标签查询与 SUCPA 所用训练标签频数分开；均匀先验在小样本下可更稳，监督仿射的交叉熵更好。现稿 Fig.1/3 的机制引用可保留，样本量反侧应引 Fig.2/§6.2；Ch66 若采，只论域内样本与目标类先验的两种权限而非开放域置信。 |
| #194 Embodied Lifelong Learning，v1 | §3 Eq.1、§5.2 Fig.4、App. A.3：代理是局部可观测几何预测误差，比较的是求解比例/采样，不是物理许可；BEHAVIOR 一部分动作只在抽象层验证。Ch26 IGen 已有几何与规划验收分责，未覆盖稀样本下共享/专用提案按辅助误差混合这一个窄点；不预签写入。 |
| #219 Animate-A-Story，v1 | §3.2–3.3 把逐帧估计深度送结构支路，实际通过采样时段截断放松深度约束；Fig.5 的形状/身份冲突是反侧。Table 1 是 UCF-101 片段比较，不隔离检索贡献；Table 2 为两个概念，不是故事级验证。Ch24 有检索 memory 和分离几何/RGB 的相关设计，对比宜限本接口，不宣称全解耦。 |
| #224 PromptSRC，v1 | §3.2、Table 2 及附录均值支持冻结参照、轨迹加权、文本模板；71.79 到 75.38 为 3.59 个百分点，正文 3.95 不采用，现稿隔离正确。Ch29 的二次 softmax 与冻结参照不是等价机制；累加消融不给三组件独立效应、长期无遗忘或通用选择界。 |
| #258 RescoreBERT，v1 | Table 3 的分母是首遍，Table 4/Fig.2 是各 RescoreBERT baseline；tiny 全个性 early fusion 的相对 WER 变化为个性集 −13%、通用集 +3.8%，混合对 cross-attention 不同。保两人口验收，不与 #63 互证比分；现有 Ch23 的候选读口不是个性化质量保证。 |
| #315 Continual-Dreamer，v1→v2 | v1 已有基线，v2 §4/§5.2.1–5.3/Fig.3–5 实增 buffer 准入和 batch 选样对照，不重评分。四任务的 50:50 是均匀抽样与偏向近期抽样各半，不是按新旧任务定额；八任务与不同容量/seed 不混。Ch25「有限 replay」已分人口与采样并验保留/适应，可列已有覆盖。 |
