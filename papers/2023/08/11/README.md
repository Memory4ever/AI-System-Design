# Daily Research — 2023-08-11

**规范：** V3
**窗口：** 2023-08-10 ～ 2023-08-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:31:52+08:00

## 1. 结论

本窗 19 个候选家族完成确版审阅、Books 判断及交叉独立复核。真伪混训的边际平衡不等于在每个来源内无偏；视觉 token 的简单删选是强基线，但随容量和保留预算可输给合并；AudioSep 的持出分离效果不等任意真实声场。另收录 RetNet 文档纠错和 PaddleNLP 保存／评测差额；Staged Speculative Decoding 的早稿不重计。无须写 Books；历史来源限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗 Research Index](https://web.archive.org/web/20230810094455id_/https://openai.com/research)第一页实有 20 条、最新 08-01；[RSS](https://openai.com/news/rss.xml) 1,470 条的北京日近邻为 08-01/08-15，[产品日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 08-09 项仅权限扩大 | 已检查 | 限当窗回放时点、当前 RSS 及产品日志，不推断窗尾或未上榜发布 |
| SRC-ANTHROPIC | [官方 News](https://www.anthropic.com/news?subjects=alignment)读至 08-09 与 08-15 夹点；[影响函数报告](https://www.anthropic.com/research/influence-functions)标 08-08。Research 历史分页未取得目标段；精确 CDX 为空，子路径/近邻查询超时 | 受阻 | News 已止；只以同期 Research 目录或可定日正文恢复，不把超时记作无发布 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2023/08/?page=2)夹在 08-09、08-15，[DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)夹在 08-04、08-19；[Pubs 年份查询](https://research.google/pubs/?year=2023)未给目标日切片，Pubs 精确 CDX 为空 | 受阻 | 当前两段已处理；须同期论文目录或具名可日期化原件 |
| SRC-META-AI | [FAIR 出版第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)实际 08-10 一项 Make-An-Animation，下一日期 08-06；[同机制 v1](https://arxiv.org/abs/2305.09662v1)五月公开，不以机构目录日重计 | 已检查 | 仅现存出版切片，不覆盖未索引发布 |
| SRC-QWEN | REST 限流后改查[初代仓 main](https://github.com/QwenLM/Qwen/tree/main) Git 历史，窗内 19 个提交。两次同一工具 notebook 更新改变示例权限边界，Web demo 改加载和默认监听；分支处置见[来源](../_sources/daily-20230811/DISCOVERY.md#08-11-有界来源复查) | 已检查 | 限主线和既知里程碑，静态检查不签运行、有效隔离或新权重 |
| SRC-DEEPSEEK | 按创建顺序的组织 API 403；[现存仓列表](https://github.com/orgs/deepseek-ai/repositories?type=all&sort=oldest)未给可回溯至本窗的日期证据 | 受阻 | 需同期可定日的官方技术发布或作者工件，不能由现存仓推断历史零命中 |
| SRC-MOONSHOT | [旧站 master](https://github.com/MoonshotAI/moonshotai.github.io/tree/master)首条 10-23，窗内零提交；旧域与 Kimi Blog 精确 CDX 无命中 | 受阻 | 不由 Git 分支推全站可见性；等可定日旧站档或作者工件 |
| SRC-TENCENT-HUNYUAN | 原授权暂停，未访问 | 受阻 | 仅收到授权后在本日定点重开，不记零命中 |
| SRC-ZAI | [ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/tree/main)实查窗内零提交，07-31 和 08-25 夹窗；Research 精确 CDX 无命中 | 受阻 | 主分支已止，须同期 Research 目录或可定日的其它 GLM 作者工件 |
| SRC-BYTEDANCE-SEED | [2023 目录](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)实得 11 项、无后页，06-13/08-28 夹窗；有字节作者的 #343 已与 arXiv/项目页去重 | 受阻 | 现存目录与具名家族已核；须同期研究目录或官方技术原件，不把共署论文当 Seed 发布 |
| SRC-BAIDU-ERNIE | [PaddleNLP develop](https://github.com/PaddlePaddle/PaddleNLP/tree/develop)窗内 7 项，核标签对齐、TP 保存及计时差额；ERNIE legacy 分支不覆盖本窗，[历史证据](../_sources/daily-20230811/DISCOVERY.md#08-11-有界来源复查) | 受阻 | 无同期 ERNIE 公开工件/发布原件；不把提交、静态改动或误标的计时单位作运行时证据 |
| SRC-XIAOMI-MIMO | [项目官方仓](https://github.com/XiaomiMiMo/MiMo)对应 2025 初代系列 | 不适用 | 不将此结论外推到同期其它小米团队 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)博客精确 CDX 均未返回当窗回放，无具名同期工件可核 | 受阻 | 得到历史技术正文、可定日原始工件或同期目录时重开 |
| SRC-ARXIV | [同期 CS 原榜](https://web.archive.org/web/20230810021829id_/https://arxiv.org/list/cs/new)517 原始行（313 New、35 Cross、169 Replacement），按主题补查并处理具名项；[stat.ML 回放](https://web.archive.org/web/20230811104404id_/https://arxiv.org/list/stat.ML/recent)实际 Thu 组 7 条 | 已检查 | 限 CS 主题、定点修订与 stat.ML 实际组；DC/CV 的独立近邻不是目标日原组，不签逐篇或全分类覆盖 |
| SRC-OPENREVIEW | 按需仅查 [Staged Speculation 的七月前稿](https://openreview.net/pdf?id=RKHF3VYjLK)，用 [ICML 研讨会节目](https://icml.cc/virtual/2023/workshop/21479)核同名同作者及早于本窗的公开活动 | 已检查 | 不追录未取到的 OpenReview 上传时钟；不影响本窗去重 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Shepherd: A Critic for Language Model Generation](https://arxiv.org/abs/2308.04592v1) | 2023-08-10 | 把评语作为可单独训练和评价的输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未验证修订闭环 |
| [Quantization Aware Factorization for Deep Neural Network Compression](https://arxiv.org/abs/2308.04595v1) | 2023-08-10 | CP 因子分解时直接计入量化网格；2 + 2 + 2 = 6 | 标准完成 | 仅报告：卷积精度对照不改变 LLM 低比特执行判断 |
| [JEN-1: Text-Guided Universal Music Generation with Omnidirectional Diffusion Models](https://arxiv.org/abs/2308.04729v1) | 2023-08-10 | 由掩码和注意力读域控制同一去噪器的三种任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：组合消融未建立普遍的训练或交付成本结论 |
| [CLEVA: Chinese Language Models EVAluation Platform](https://arxiv.org/abs/2308.04813v1) | 2023-08-10 | 轮换样本降低反复暴露，改变跨轮评分的人口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 冻结评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Extrapolating Large Language Models to Non-English by Aligning Languages](https://arxiv.org/abs/2308.04948v1) | 2023-08-10 | 分开目标侧翻译监督与一般目标语指令适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标任务表现不是隐空间对齐证据 |
| [Do Diffusion Models Suffer Error Propagation? Theoretical Analysis and Consistency Regularization](https://arxiv.org/abs/2308.05021v1) | 2023-08-10 | 在给定假设下分解跨去噪步的错配与输入正则开销；2 + 2 + 3 = 7 | 深入完成 | 仅报告：保留依赖假设的 v1 结果，不采用普遍误差律 |
| [LayoutLLM-T2I: Eliciting Layout Guidance from LLM for Text-to-Image Generation](https://arxiv.org/abs/2308.05095v1) | 2023-08-10 | 将自动布局、物体交互与生成阶段分开评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限布局与生成对照不建立通用计划可靠性 |
| [Cost-Effective Hyperparameter Optimization for Large Language Model Generation Inference](https://arxiv.org/abs/2303.04673v2) | 2023-08-10 | v2 §4.5：新增 GPT-3.5 Turbo 与 GPT-4 的分难度预算对照，结果按多数票计；重要修订，不重复评分 | 深入完成 | 仅报告：特定价目、代数题和默认配置对照，不替代预算验收 |
| [3D Scene Diffusion Guidance using Scene Graphs v1](https://arxiv.org/pdf/2308.04468v1) | 2023-08-10 | 将图边关系和对象标签隔开对照，量化标签框的相对约束达成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 的条件读域不由小 3D 框测例扩为任意可生成场景 |
| [From Fake to Real v1](https://arxiv.org/pdf/2308.04553v1) | 2023-08-10 | 识别真伪联合捷径，分开均衡合成预训练与真实微调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 的来源和阶段配比需要分责，本实验不足以令合成先训成为默认策略 |
| [Which Tokens to Use? v1](https://arxiv.org/pdf/2308.04657v1) | 2023-08-10 | 在同框架并列视觉 token 删选与合并，给出简单 Top-K 的强基线及保留率/容量反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 保留固定预算下的选择与合并，分类曲线不替换 VLM 定位或硬件验收 |
| [SAfER v1](https://arxiv.org/pdf/2308.04753v1) | 2023-08-10 | 将层间敏感度与层内裁剪口径分开，比较同平均位宽下的正反结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只证局部 CNN 质量取舍，不更改 Ch49/Ch54 的 kernel、资源或端到端判断 |
| [Building Interpretable and Reliable Open Information Retriever for New Domains Overnight v1](https://arxiv.org/pdf/2308.04756v1) | 2023-08-10 | 把假设事件用于找文档而不让生成事件充当事实，保留跨集召回与退步；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76 多查询覆盖](../../../../books/part-07-agent/76-rag.md#多查询的价值取决于互补覆盖而非返回条数) 已按来源、互补命中和事实核验分责 |
| [Seeing in Flowing v1](https://arxiv.org/pdf/2308.04828v1) | 2023-08-10 | 从帧间运动特征生成样本相关的类别提示，而非只替换固定模板；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 不把视频动作标签测试提升为通用时序 grounding 或端到端进步 |
| [Decorrelating neurons using persistence v1](https://arxiv.org/pdf/2308.04870v1) | 2023-08-10 | 以最小生成树选高相关边施加正则，并和全对相关惩罚比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch4 的正则与泛化不由局部 MLP/VGG 分类对照变成任意模型处方 |
| [How to induce regularization in generalized linear models v1](https://arxiv.org/pdf/2308.04921v1) | 2023-08-10 | 用参数映射和初值构造隐式 Bregman 偏好，分开解选择与轨迹收敛条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch4 已区分坐标与路径，GLM 连续流不新增深网训练规则 |
| [AudioSep v1](https://arxiv.org/html/2308.05037v1) | 2023-08-10 | 同一条件分离骨干跨基准、监督比例和持出测试，显式显示 encoder/监督选择可翻转得失；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 声学内容、音素与多源条件接口](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#声学内容音素与多源条件接口)已有文本条件、FiLM 分离与波形/文本独立验收 |
| [RetNet v4 正文式 (7) 纠错](https://arxiv.org/pdf/2307.08621v4#page=4) | 2023-08-10 | 重要修订：修正 chunk 边界状态内的步间衰减，不重复评分 | 深入完成 | 仅报告：Ch22 的块内末态和跨块转移主线不改。 |
| [PaddleNLP TP 工件和评测修订](https://github.com/PaddlePaddle/PaddleNLP/commit/8398a5f74ae29d0b854ffa0e75cec1038bc91de6) | 2023-08-10 | 重要修订：TP 保存默认与特定旧评测的标签对齐改变，不重复评分 | 深入完成 | 仅报告：Ch35 产物确认、Ch66 同实例对齐，不从静态代码推运行兼容。 |

## 4. 证据与知识整合

### [Shepherd: A Critic for Language Model Generation](https://arxiv.org/abs/2308.04592v1)

v1 §§2–5 把社区反馈清洗成问答与评语三元组，再引入人工反馈；表 3 用 GPT-4 偏好裁判，随后另有人评。不同任务对 ChatGPT 并非同向，例如 PIQA 和 TruthfulQA；比较对象是同一答案上的评语，不是采纳后答案正确率。因此只采用「评语可独立监督和验收」，不当作自动改写已改善。

### [Quantization Aware Factorization for Deep Neural Network Compression](https://arxiv.org/abs/2308.04595v1)

v1 §§3–4 将卷积张量写成三段 CP 因子，用 ADMM 在拟合与网格投影之间迭代。表 1 在 ResNet18、约 2 倍分解压缩、8 位权重及 32 位激活下，普通 CPD 与带误差保留校正的 CPD-EPC 经取整产生明显不同的准确率；表 2 和图 4 再分离投影网格选择及位宽，首末等层仍有例外。支持比较因子秩和量化约束的联合选择，不把成本公式或卷积准确率曲线当作低位宽 kernel 吞吐。

### [JEN-1: Text-Guided Universal Music Generation with Omnidirectional Diffusion Models](https://arxiv.org/abs/2308.04729v1)

v1 §4、图 1 共享 latent U-Net；局部补全读双侧、续写约束为单向且遮右侧，纯文本生成以完整遮蔽的空音频占位，文字条件仍保留，可走双向或单向模式。§5 表 2 是 MusicCaps 文生音乐对照，表 3 逐项叠加单向模式、多任务等组件；不等于对三种任务都做等成本、独立因素验证。保留这组条件接口设计，不推断任意音频、高保真续写或流式端到端时延。

### [CLEVA: Chinese Language Models EVAluation Platform](https://arxiv.org/abs/2308.04813v1)

v1 §§4.1–4.2 和 §6：同轮共享任务、prompt 与指标协议，API 接受模型接入，每轮从扩充池抽不同子集；23 个模型演示的是该评测流程，不是 9 百万独立样本或零污染实证。跨轮换题后分数变化不能只归因于模型；接续 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) 要按数据快照、prompt 和计分协议给结论定域，并行报告新轮和固定对照。

### [Extrapolating Large Language Models to Non-English by Aligning Languages](https://arxiv.org/abs/2308.04948v1)

v1 的指令数据构造、表 2–3 与图 8 对照了英文 Alpaca、翻译的中文 Alpaca 和双方向翻译监督；如中文 XQUAD 在英文 Alpaca 下为 28%，加入中文 Alpaca 为 56%；同一双语基线再加英→中为 71%，改加中→英为 41%。比较限定于这套 LLaMA-7B 和数据配比；C-Eval 与其他模型预训练不是严格同资源对照，不能从答题差额推导参数语义空间已对齐。

### [Do Diffusion Models Suffer Error Propagation? Theoretical Analysis and Consistency Regularization](https://arxiv.org/abs/2308.05021v1)

v1 §§4.2–4.3、定理 4.1 与附录 B：经验的 MMD 曲线不是理论 KL；定理假设模型预测噪声对任意输入分布均服从标准高斯，附录另要求反向步的熵减足以压过余项。只观察到近似高斯不推出同一不等式。§§5、7 的 bootstrap 用反向候选输入施加一致性正则；图 1/3、表 1–2、图 4 显示该 DDPM 设置下的分布差异代理、图像 FID 与额外训练时间，图 3 的训练参照随正则一起变，不能单独证明真实目标分布误差消失。与 [Ch24 连续表示的历史条件错配](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)区分：本论文是单样本的去噪迭代，不是跨媒体 token 的自回归历史；本报告保留局部证据，不将 v1 定理写成采样主线普遍保证。

### [LayoutLLM-T2I: Eliciting Layout Guidance from LLM for Text-to-Image Generation](https://arxiv.org/abs/2308.05095v1)

v1 §§4–5、表 2–3：由 LLM 提对象与空间布局，后级 diffusion 分别利用布局和交互条件；COCO 2014 派生测试分别给出布局与生成比较。自动布局不等人工真值，布局误差可以传到渲染。该比较可指导分开验收两级，不证明任意复杂 prompt 的布局正确或交付更快。

### [Cost-Effective Hyperparameter Optimization for Large Language Model Generation Inference](https://arxiv.org/abs/2303.04673v2)

只评 v1→v2 新增的 [§4.5、图 4](https://arxiv.org/html/2303.04673v2#S4.SS5)。MATH 代数 2–5 级把 GPT-3.5 Turbo 和 GPT-4 放入同一配置搜索，计多数票正确；作者结果中低难度选前者、高难度转后者，相对的是默认 GPT-4，比较有同预算也有更高预算的点。不能与 §§4.2–4.4 的任一回答正确率横比，不外推当前 API 价目、普遍模型次序或搜索本身无成本。原调参机制不重开。

### [3D Scene Diffusion Guidance using Scene Graphs v1](https://arxiv.org/pdf/2308.04468v1)

New #25。对象标签经交叉注意力，关系信息由关系图卷积注入去噪器。§5.1 对同批 45 个有图条件，只有标签与同时使用边/关系的分支之关系达成率（先对图内关系取均值，再按图平均）为 44% 与 67%。对象数固定上限、生成物只是有标签的 3D 框，图不是从自由文本自动推断的；其余跨注意力/自注意力消融是定性提示。图条件准备、训练和反向迭代仍计费，不由 RAS 证明真实几何、无碰撞或交付更快。Ch24 的条件接口不因这个小工作负载另开路线。

### [From Fake to Real v1](https://arxiv.org/pdf/2308.04553v1)

New #56。§§3.1–3.2 式 (1)–(2) 区分合并集上的类别–分组边际平衡和条件于真/合成来源后的失衡；分别在均衡合成集预训练，再用真实数据微调，移除混批时可用的联合捷径，不等真实阶段已无偏。图 2 的三数据集对照采用各类别最差组准确率再平均，并非所有交叉组的全局最低；混训基线达到均衡需要最少合成量，训练步骤和图像生成成本不保证配平。图 3 可与已有分组损失并用，支持此局部实验，不唯一证明网络不再读取合成特征或下游模型更公平。Ch27 保留按来源、采样和训练阶段分账，不改普遍配方。

### [Which Tokens to Use? v1](https://arxiv.org/pdf/2308.04657v1)

New #100。§3.3 把方法插在 ImageNet 预训的 DeiT 第 4/7/10 块，用统一 224 分辨率协议对四个分类数据集做删选/合并比较。§4 在 50%–90% 保留的比较中，简单 Top-K 有 36% 居首、83% 进前三；约 25%–50% 保留时 Tiny/Small 上硬合并常占优，Base 的顺序又可翻转。COCO/NUS-WIDE 用 mAP，不能同另外两集的 Top-1 相加；ATS 实际保留数也可能不同。§5.5 的模式相似性只是对固定参考法的秩相关，§6 明言未测运行效率。依然要计选择、合并和实际后端，不把缩 token 或分类指标当 VLM 保真与提速。Ch23 已有相应设计分责，保本对照在日报。

### [SAfER v1](https://arxiv.org/pdf/2308.04753v1)

New #151。§§2–3 的分工是先估层间预算，再选择层内具体权重；表 3 在 CIFAR-10 ResNet-8、全局剪 20%、10 次平均且不做剪后微调，展示同一层内准则随层间准则可明显变好或变差。表 4 的 ImageNet ResNet-50、平均 W4/A8 中，PowerQuant 的 IDGI 分配 73.070%、均匀 63.408%，但权重幅值排序 41.426%，且 AdaRound 的均匀 73.978% 并非被所有混合分配超越。只支持校准层间分配和保留均匀底线，未等算分配搜索，也无 LLM 负载、kernel 或端到端提速证据；硬件随机故障不作为攻击或漏洞复现。Books 不新增。

### [Building Interpretable and Reliable Open Information Retriever for New Domains Overnight v1](https://arxiv.org/pdf/2308.04756v1)

New #153。v1 §3/Fig. 2 先用原问句链接实体和事件，再用分解器生成假设支持事件，从知识库链接、排序候选。生成假设不是文档证据；段落过滤器使用监督，不是从未训练。表 2 的 HotpotQA 跨域 NQ 分支 Recall@5 是 55.1，FiD-KD 36.7；另一个同为跨域的 Hotpot→NQ 分支 Recall@20 72.9 低于 FiD-KD 的 74.2。§4.4 表 3 单列 GPT-3 纠正试验，自己的 Recall@5 基线 54.6→61.0，不与表 2 基线拼接。每次分解、链接、监督过滤与外部纠正都计费；§6 无 reader，不从段落命中推出最终答对或可靠引证。Ch76 保留现有互补查询、实际证据与阅读器分账。

### [Seeing in Flowing v1](https://arxiv.org/pdf/2308.04828v1)

New #197。§3 的空间、帧间运动分支给类别文字侧提供视频相关提示，再由对比式读出识别动作。§4.2 表 1 为关闭多模态通信模块后的手写模板对照，显示整套运动提示适配优于手写，不隔离静态可学习提示和运动信号各自的净效应。表 6 的 Kinetics-400 监督后迁移是未适配目标集，不是未见所有动作标签或无需训练；HMDB-51 50.1±5.4 对 Vita-CLIP 48.6±0.6，不能从三次切分的均值宣布稳定胜出。表 3 报增量参数/算量而非视频读取和全链延迟。留作固定分类读出用什么时间条件的局部证据，不给开放视频 grounding 或阶段成本背书。

### [Decorrelating neurons using persistence v1](https://arxiv.org/pdf/2308.04870v1)

New #219，与 stat.ML 重复。§§3–4 用同批激活的 `1 - |corr|` 做图权重，沿最小生成树的边惩罚较高相关，不等消灭整个相关矩阵；大网络每层按平均激活幅值取 0.5%，最后一层全取。表 1/2 在 11 个指定 MLP/VGG 变体上按验证准确率选正则权重，T2 对所采样神经元的全对相关惩罚的 Nemenyi p=0.036，T1 则为 0.159；网络 0 无正则 0.929、T1/T2 0.928/0.923。相关矩阵和建树都付费；局部比较不能单独证明冗余是因果中介、任意训练任务通用或大网络净划算。Ch4 不新增训练配方。

### [How to induce regularization in generalized linear models v1](https://arxiv.org/pdf/2308.04921v1)

Cross #332。定理 2.3 式 (17)–(18)：坐标可逆的重参数化从逆映射导数的平方得到 Bregman 生成函数的曲率；在对应域和起点、可注入 link、损失达到零、极限存在及边界条件满足时，在拟合解中选择到初值的 Bregman 最小解。定理 2.6 分开给恒等 link 且内部可行点时的损失上界、额外 PL/曲率下界时的指数衰减，并在上述定理条件下用有界轨迹作为收敛到零损失极限的充分条件；式 (20) 另给轨迹有界的充分条件。小初值的多项式结论也不自动适用于有限初值。定理是连续时间，不提供离散步长、Adam、深网或墙钟结论；Ch4 的参数坐标主线无需把该构造升格为训练配方。

### [AudioSep v1](https://arxiv.org/html/2308.05037v1)

Cross #343。[2022 LASS-Net](https://www.isca-archive.org/interspeech_2022/liu22w_interspeech.html) 已有语言查询；本次只收用冻结 CLIP/CLAP 文本条件调制声学分离器及跨集对照。v1 表 III：训练池外的 MUSIC 上 CLIP/CLAP 的 SDRi 为 10.45/9.75 dB，在 ESC-50 转为 10.03/10.24；Voicebank-DEMAND 重采样到 16 kHz，其 SSNR 上 CLAP 8.95 仍低于 USS-ResUNet60 的 9.35。§V-E/表 V 的文字比例不是所有语料的同一混合比例；纯文字条件与混合分支并非每一项同序。部分测试集与训练同源，持出数据集也不等所有语义从未见过。受控混音、额外编码、波形重建和训练均计入，不推任意措辞、无目标时可靠拒绝、真实声场或实时。Ch23 已覆盖条件与目标波形独立验收；[作者站和日期证据](../_sources/daily-20230811/DISCOVERY.md#08-11-新增具名核验)同一事件去重。


### [RetNet v4 正文式 (7) 纠错](https://arxiv.org/pdf/2307.08621v4#page=4)

原榜 Replace #472；[v3 的同式](https://arxiv.org/pdf/2307.08621v3#page=4)省略了新块各位置写入末态时的衰减。以长度 2 为例，按递推展开应为 `γ k₀ᵀv₀ + k₁ᵀv₁`；`γ` 为单步 retention 衰减因子，`kᵢ,vᵢ` 是当前块位置 `i` 的 key/value。v4 式子补回，但图 4 仍不完备；[窗前代码](https://github.com/microsoft/torchscale/blob/0b1f113985a0339bc322b0c7df91be0f745cb311/torchscale/component/multiscale_retention.py#L144)早已用了块内 mask 最后一行。本项只证明文档纠错，不移动 v1 日期、不把它写成运行时新增，也不签逐位/归一化等价或性能。

### [PaddleNLP TP 工件和评测修订](https://github.com/PaddlePaddle/PaddleNLP/commit/8398a5f74ae29d0b854ffa0e75cec1038bc91de6)

[#6678](https://github.com/PaddlePaddle/PaddleNLP/commit/8398a5f74ae29d0b854ffa0e75cec1038bc91de6) 窗内合并的 LoRA/Prefix 保存从默认不归并 TP shards 改为归并，Trainer 显式传 True。这不是把 adapter delta 合入模型权重，也不认证旧版重载或异 TP 拓扑转换。[#6675](https://github.com/PaddlePaddle/PaddleNLP/commit/f59274ac8f0e4789545d15b6ab8bb09d00b99910)这里只采用 ERNIE-3.5-SE 非生成评测删除可选二次标签切片的差额：旧预训练入口已关闭该开关，不能据此认定旧默认路径实际错位或评价分数改变。静态合入与后出的正式包分开，误标单位的 #6673 不作运行性能数据。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 的 Anthropic Research、Google Pubs、部分机构同期目录及未恢复的 DC/CV 原组，不用于正面证据、不进入 Books、不支持无遗漏断言。只以具名可定日的同窗原件或含目标分组和边界的历史回放定点重开；#343 如发现 08-09T16:00Z 前已可公开读取的同稿，则只重开归属。OpenReview 上传字段未获得，不影响 #85 的 7 月研讨会同源去重。混元维持原暂停，仅授权后重开。

## 6. 复核

复核者：Archimedes、Euler（按各自非作者范围交叉复核）

结论：通过

[Archimedes](../_sources/daily-20230811/REVIEW_ARCHIMEDES.md)复核新增九个家族的正文、实际反例及 Books 去向；[Euler](../_sources/daily-20230811/REVIEW_EULER.md)覆盖原八项、RetNet 更正和 PaddleNLP 工件，以及按 CS、stat.ML、OpenAI、代码变更、重要修订等分层核验的来源与排除。依回执修正定理的确切假设、Paddle 的旧默认行为和当窗站点证据。13 个代表排除及具名修订的抽查不等于逐篇复核宽榜；无 Books 写后待办。V3 机械检查另行执行。
