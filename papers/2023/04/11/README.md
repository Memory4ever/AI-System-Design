# Daily Research — 2023-04-11

**规范：** V3
**窗口：** 2023-04-10 ～ 2023-04-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:13:18+08:00

## 1. 结论

已恢复 4 月 10 日 arXiv 综合公告三段，21 个材料家族已按确版证据和实际 Books 处置独立复核。两个较强的系统增量是把 Agent 派生记忆与观测一起纳入受预算的回取，以及只适配查询侧、在保留已有文档索引的条件下测试噪声稳健性。后者已整合到 Ch76 并独立写后通过。布局与图像观测控制的额外计算、跨模态复合测量和导航地图/控制器分责仅在各自协议内成立。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 共享原件按 `pubDate` 转北京日无 04-10 条目；邻近的 04-11 条目在窗外。 | 受阻 | RSS 是 News 切片，缺 Research 同日完整目录；不据 RSS 宣称机构零发布。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 原入口 403；[Alignment Blog](https://alignment.anthropic.com/) 归档文本无 04-10。 | 受阻 | Alignment 不代 Research 同期目录。 |
| SRC-GOOGLE-AI | [日期限定 Blogger Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-09T16:00:00Z&published-max=2023-04-10T16:00:00Z&max-results=50)返回 0；[四月博客档](https://research.google/blog/2023/04/)两页夹于 04-07/11。 [Publications](https://research.google/pubs/) 与 [DeepMind Research](https://deepmind.google/research/) 当前文本无该日入口。 | 受阻 | 博客切片不能重建两家的同期论文目录。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 当前 200，初始 HTML 可提取正文约 61 字符，非 2023 目录。 | 受阻 | 需同窗 FAIR 目录或具名官方原件。 |
| SRC-QWEN | 官方主页同窗精确 CDX 空；[阿里官网发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明确为北京 04-11，窗外；[作者仓](https://github.com/QwenLM/Qwen#news)开权重版本更晚。 | 受阻 | 两个发布只限各自已证事件，不代 04-10 技术目录。 |
| SRC-DEEPSEEK | 官方主页本窗精确 CDX 空；[作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)及[模型条款版本日期](https://github.com/deepseek-ai/deepseek-coder/blob/main/LICENSE-MODEL)是更晚的已见官方材料；GitHub 组织补查 403。 | 受阻 | 后来材料不替当前注册入口在本窗的适用性，也不能代同期目录。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)当前首页非同期目录，精确 CDX 空；同窗官方原始产品/研究正文未恢复，组织 API 403。 | 受阻 | 不用后见媒体或空索引证明品牌在本窗不存在。 |
| SRC-TENCENT-HUNYUAN | 按用户要求继续暂停，未访问。 | 受阻 | 仅解除暂停后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 同窗精确 CDX 空；[当窗 Git 主支提交索引](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?sha=main&since=2023-04-09T16%3A00%3A00Z&until=2023-04-10T15%3A59%3A59Z&per_page=100)实得 7 项；[PrefixEncoder 证据链](../_sources/daily-20230411/SCREEN.md#机构恢复和-chatglm-具名版本)。 | 受阻 | README 日标和确版代码可证变更内容，但未恢复同窗公开事件；保留实际发布日期缺口，不用提交戳。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)的 `x-tt-locale` US/CN × 论文/博客为 11/0/0/0；无下一页，`PublishDate` 换北京后本窗 0，邻界 02-20、05-25。 | 已检查 | 只覆盖当前按年可筛档，不代同期全档。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)同窗精确 CDX 空；[develop 索引](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-09T16%3A00%3A00Z&until=2023-04-10T15%3A59%3A59Z&per_page=100)同窗 200 空。 | 受阻 | 只限博客 URL 和一个分支查询，不代同期技术档或发布全史。 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo) API `created_at=2025-04-26T09:31:17Z`；[公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)把首个开放 MiMo 推理模型放在 2025-04。 | 不适用 | 仅指注册的 MiMo 模型线。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)与[中文博客](https://www.minimaxi.com/blog)固定 URL 的同窗定点 CDX 均空。 | 受阻 | 没有可读的同期技术目录或具名事件，非机构零发布。 |
| SRC-ARXIV | [同期综合公告原件](../_sources/daily-20230411/20230410.arxiv.20230410013245.html.gz) New 209 / Cross 30 / Replace 118；[日期、实际主题检查及版本差额](../_sources/daily-20230411/SCREEN.md)。 | 已检查 | 仅覆盖约定主题、相关题摘及具名修订，不代表全类逐篇。 |

## 3. 候选与判断

前 16 项已独立校准完整题摘；后五项是两项首版与三个重要修订。全部按[整日独立回执](../_sources/daily-20230411/FINAL_INDEPENDENT.md)确认当窗归属、确版增量和 Books 处置。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/pdf/2304.03442v1) | 2023-04-10 | 回取观测、计划及有原始依据的派生反思；3+2+3=8 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 回取与排序](../../../../books/part-07-agent/77-memory.md#memory-read-是受约束检索) |
| [CAPOT: Creating Robust Dense Query Encoders using Post Training Contrastive Alignment](https://arxiv.org/pdf/2304.03401v1) | 2023-04-10 | 文档索引不动，以锚定的查询侧适配改进部分噪声人口；3+2+2=7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 查询侧适配](../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容)，[独立写后](../_sources/daily-20230411/BOOKS_POST_INDEPENDENT.md) |
| [Rethinking Evaluation Protocols of Visual Representations Learned via Self-supervised Learning](https://arxiv.org/pdf/2304.03456v1) | 2023-04-10 | 线性探针归一化与迁移预算能改变评价判断；2+2+2=6 | 标准完成 | 仅报告：保留视觉 SSL 评价协议的受限实证，不制定跨域 BN/weight decay 规则 |
| [Revisiting Automated Prompting: Are We Actually Doing Better?](https://arxiv.org/pdf/2304.03609v1) | 2023-04-10 | 自动搜提示的收益需相对人工候选和微调同时检验；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#自动-prompt-优化还要区分设计信号与采样噪声) 已保人工短提示、选择和持出预算 |
| [Theoretical Conditions and Empirical Failure of Bracket Counting on Long Sequences with Linear Recurrent Networks](https://arxiv.org/pdf/2304.03639v1) | 2023-04-10 | 区分单状态线性递推可表示的计数与实际可学习性；2+1+2=5 | 标准完成 | 仅报告：单状态精确末态零检验，不能外推多维长上下文模型 |
| [On the Importance of Contrastive Loss in Multimodal Learning](https://arxiv.org/pdf/2304.03717v1) | 2023-04-10 | 在限定线性训练动态中区分对齐与表征谱的平衡；2+1+3=6 | 标准完成 | 仅报告：不把有限生成分布及算法假设提升成通用 CLIP 训练保证 |
| [SparseFormer: Sparse Visual Recognition via Limited Latent Tokens](https://arxiv.org/pdf/2304.03768v1) | 2023-04-10 | 潜变量在浅层图特征上迭代选取坐标，改变稠密视觉编码成本；2+2+2=6 | 标准完成 | 仅报告：分类端消融不足以规定多模态输入压缩验收或端到端选型 |
| [Training-Free Layout Control with Cross-Attention Guidance](https://arxiv.org/pdf/2304.03373v1) | 2023-04-10 | 用同一布局条件对照直接改注意力和通过梯度更新扩散状态；2+2+2=6 | 标准完成 | 仅报告：不以布局检测代理制定通用图像质量门 |
| [Towards Coherent Image Inpainting Using Denoising Diffusion Implicit Models](https://arxiv.org/html/2304.03322v1) | 2023-04-10 | 把已知与未知区域放回同一近似条件状态、区分约束满足和画面衔接；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#观测可行性与条件分布不能由同一投影代替) |
| [InstantBooth: Personalized Text-to-Image Generation without Test-Time Finetuning](https://arxiv.org/pdf/2304.03411v1) | 2023-04-10 | 把新主体的现场权重微调改为摊销过的语义 token 与细节 adapter；2+2+2=6 | 标准完成 | 仅报告：结果限已训练类别和身份代理，不能定跨主体通用成本 |
| [Vita-CLIP: Video and Text Adaptive CLIP via Multimodal Prompting](https://arxiv.org/pdf/2304.03307v1) | 2023-04-10 | 冻结图文表示后显式分配时序和文本提示，分测监督/零样本；2+1+2=5 | 标准完成 | 仅报告：训练参数少不等视频计算少，监督结果有反侧 |
| [Exposing and Mitigating Spurious Correlations for Cross-Modal Retrieval](https://arxiv.org/pdf/2304.03391v1) | 2023-04-10 | 控制共现对象，独立测按错线索匹配与原检索相关性；2+2+2=6 | 标准完成 | 仅报告：保留受限反事实构造和真实图库外推风险 |
| [Probing Conceptual Understanding of Large Visual-Language Models](https://arxiv.org/pdf/2304.03659v1) | 2023-04-10 | 成组关系/组合对照可揭示单向平均遮蔽的错配；2+1+2=5 | 标准完成 | 仅报告：受控探针不是开放域理解证明 |
| [Evaluating the Logical Reasoning Ability of ChatGPT and GPT-4](https://arxiv.org/pdf/2304.03439v1) | 2023-04-10 | 同时检验熟悉题、分布外与小样本缺上下文，保留协议混杂；2+1+2=5 | 标准完成 | 仅报告：不把跨分布差或正确猜测当成训练污染证明 |
| [Embodied Concept Learner: Self-supervised Learning of Concepts and Mapping through Instruction Following](https://arxiv.org/pdf/2304.03767v1) | 2023-04-10 | 互动学习语义/深度后显式建图并交给规划与控制，定位失败层次；2+2+2=6 | 标准完成 | 仅报告：有模拟交互、手设执行层和视觉监督 oracle，不能推现实机器人 |
| [Reduce, Reuse, Recycle: Modular Multi-Object Navigation](https://arxiv.org/html/2304.03696v1) | 2023-04-10 | 在固定其余模块的情况下拆开 PointNav 低层复用、探索与感知差额；2+2+2=6 | 标准完成 | 仅报告：保模拟多目标、oracle 与实际感知之差 |
| [From Retrieval to Generation: Efficient and Effective Entity Set Expansion](https://arxiv.org/html/2304.03531v1) | 2023-04-10 | 以词表准入的生成替代逐项语料表示遍历；2+1+2=5 | 标准完成 | 仅报告：封闭候选覆盖、词树与多轮生成成本不等开放检索 |
| [Language-aware Multiple Datasets Detection Pretraining for DETRs](https://arxiv.org/html/2304.03580v1) | 2023-04-10 | 以类别 query 限定匹配组，改变多数据集标签手工统一依赖；2+1+2=5 | 标准完成 | 仅报告：不同目录联合训练仍有性能冲突和图像预算 |
| [PaCa-ViT: Learning Patch-to-Cluster Attention in Vision Transformers](https://arxiv.org/html/2203.11987v2) | 2023-04-10 | v1→v2 重要修订：新增密集分割读出与 cluster 预算消融；不重复评分 | 深入完成 | 仅报告：固定条件下的 cluster 数与多任务差额，不推通用视觉 token 压缩 |
| [Dynamic Multimodal Fusion](https://arxiv.org/html/2204.00102v2) | 2023-04-10 | v1→v2 重要修订：新增两阶段和联合训练消融，区分可选执行路径与可用训练法；不重复评分 | 深入完成 | 仅报告：所测 mIoU/MAdds 不改服务路径 release gate |
| [A unified model for continuous conditional video prediction](https://arxiv.org/html/2210.05810v2) | 2023-04-10 | v1→v2 重要修订：新增路景人口和更长测试，暴露局部指标与整体稳定性差别；不重复评分 | 深入完成 | 仅报告：补充分布反证，不算新生成机制 |

## 4. 证据与知识整合

### [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/pdf/2304.03442v1)

v1 §4.1–4.3/Figs. 5–7：记录保留生成与最近读取时间，后者而非最近写入用于 recency。文本嵌入 cosine、生成时给的 importance 与时间衰减各归一化再排序，选可放入上下文的条目。超过累计重要性阈值时，反思从观测提出高层问题与带来源指向的摘要，回写为后续可检索的派生记录；摘要不是独立观测。§6.1–6.5 的 100 名受试者比较相同完整模拟轨迹派生的回答，按 no memory → observations → observations+plans → all 的嵌套消融和人类角色扮演比较可信度。Fig. 8 的完整版本更可信是对既有轨迹的读路径对照，不是让四个架构独立模拟两天的因果外推。§7 的 25 人、两游戏日聚会传播是单个社会仿真叙事，遗漏/误取和记忆添饰仍存在；没有生产可靠性、真实世界自治或成本证据。Ch77 的受约束回取已列相关性、时间与重要性，并以源记录与派生反思分责，保留本篇为已有设计例，不增重复正文。

### [CAPOT: Creating Robust Dense Query Encoders using Post Training Contrastive Alignment](https://arxiv.org/pdf/2304.03401v1)

v1 §3–5：固定既有文档塔与索引；干净/有噪查询构成对齐监督并保持原模型表示锚点，优化只发生在查询塔。Figs. 3–5 / Tables 2–3 报相对干净查询的召回下降，而非相同绝对干净分数。NQ depth 20 全噪声：原方案降 10.28%、CAPOT 降 5.95%、重新训练/建索引的数据增强降 4.95%；MSMARCO 同深度反例为 CAPOT 降 22.76%，差于原方案 20.92%。异域 ORCAS 对齐也非每个深度胜出。§4.4 的 NQ 作者单 V100 对齐约 1 小时、增强加索引约 50 小时是该流程对照，不是在线查询延迟、全场景成本或净质量保证。对照的收益条件包括旧文档表示、查询锚定、噪声分布和召回人口；全量干净/真实长尾回归、索引版本绑定和回退仍必要。

实际在 [Ch76 表示兼容](../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容)的 L²R 段前写入：查询侧可独立适配，但文档向量未混代，旧检索空间需要锚定和分人口回归。只增加一个来源标记；[独立 PRE](../_sources/daily-20230411/BOOKS_PRE_INDEPENDENT.md)及[独立 POST](../_sources/daily-20230411/BOOKS_POST_INDEPENDENT.md)只通过该段及相邻衔接，不签整日或服务加速。

### [Rethinking Evaluation Protocols of Visual Representations Learned via Self-supervised Learning](https://arxiv.org/pdf/2304.03456v1)

v1 §§3–4 / Tables 1–3：交叉复用 DINO、MoCo v3 和 MAE 的探针配方，再以仿射系数固定的 BN 控制线性输入尺度。MoCo v3 同冻结 ViT-S/16 在 DINO/MoCo v3 两套探针下未归一化 47.84/73.20，BN 后为 73.10/72.10。下游独立改变上游 weight decay：DINO 100 epoch 训练后把 0.04→0.4 调到 0.04→0.2 时，ImageNet LP 为 72.77→73.09，Stanford Cars 的 MoCo v3 迁移配方却由 23.67→86.31；慢配方变化相对小。测的是视觉 SSL 检查点评审和迁移预算敏感性，不是给既有 encoder 插 BN 就提高下游鲁棒性。仅报告这一具体反例及量尺干预。

### [Revisiting Automated Prompting: Are We Actually Doing Better?](https://arxiv.org/pdf/2304.03609v1)

v1 §3/Table 1：RoBERTa-large 上以 6 个分类集、4 个 K 值、每格 5 次比较无提示微调、离散 AutoPrompt、连续 Differential Prompt、人工模板和 verbalizer。MNLI-mismatched K=100 时离散 39.5、无提示 73.6、人工 77.0；另一分类集 K=100 连续 59.7、人工 47.0，反向例同样保留。人工从 4–6 对候选按 K=16 选过，连续方法又以人工提示初始化，两者不是零选优预算，也不是聊天式 ICL。保人工、无提示和持出验收的理由在 Ch74 已有，未据该旧模型比较推定人工普遍胜。

### [Theoretical Conditions and Empirical Failure of Bracket Counting on Long Sequences with Linear Recurrent Networks](https://arxiv.org/pdf/2304.03639v1)

v1 Theorem 1 和 Table 1 对单一实数线性状态、零初值、末态精确零检查给出必要充分条件：两符号的有效增量非零且相反，循环系数为 1。这识别的是数目相等，不能判定完整 Dyck 的每个合法前缀。§4/Table 2 用 2/4/8 长度、100 epoch、10 次训练测试二/三分类；无 bias 的二分类训练长度 8 达训练 100%，50 token 均值 92.7%，最差 78.7%；精确参数指示条件未随短序列成功而自动满足。保理论构造和训练观察的分界，不写成所有 SSM 的表达力下界或任意硬件下无精度问题。

### [On the Importance of Contrastive Loss in Multimodal Learning](https://arxiv.org/pdf/2304.03717v1)

v1 §§3–5（定义 4.1/4.2、定理 4.3、第二阶段 §5.4）比较异质潜因子、输出归一化的线性双编码器。对齐判正对是否较近，平衡看嵌入协方差 stable rank；两个量并不等价。假设足够宽、适当步长/样本且按所设噪声模型，负对梯度在已初步对齐后再缩小不同信号方向尺度之比。正对方案可能只保持强方向。§6 / Fig. 2 的 MSCOCO-2014 用冻结 ResNet101 和 RoBERTa 外接可训练头，图显示对齐先饱和，平衡与单标签命中随后改善；这只给训练动态的兼容迹象，不独立证明原因或全量非线性模型中的必要性。作者未覆盖有 stop-gradient 等机制的先进非对比法，保留为受限理论与实验。

### [SparseFormer: Sparse Visual Recognition via Limited Latent Tokens](https://arxiv.org/pdf/2304.03768v1)

v1 §3/Fig. 2：浅层卷积仍形成稠密图特征，再用少量带 RoI 的潜 token 迭代调整区域和采样位置，解码采样特征后在潜 token 间执行注意力。§4/Table 2 的 ImageNet-1K 224² 单 V100 比较：T 为 49 token、2.0 GFLOPs、81.0 top-1、1270 img/s，Swin-T 为 4.5 GFLOPs、81.3、726 img/s；不是相同权重/训练 recipe 的隔离消融，推理批量和精度未从表确认。Table 3 让小模型从 49 token 降到 9 后 top-1 从 81.0 降至 74.5；拿掉浅层特征直接采 RGB 的行标为失败。Table 5 视频比较含各自预训练与采样视图，不当作同预算加速。仅保分类层面的结构与容量反侧，不批准把端侧 CNN 深度、MLLM 压缩可用性和最终服务吞吐一起外推。

### [Training-Free Layout Control with Cross-Attention Guidance](https://arxiv.org/pdf/2304.03373v1)

v1 §§3.2、4.1–4.2 / Table 1：同一 Stable Diffusion 中，前向直接按 box 重配 cross-attention，反向则对聚集在框内的目标求 latent 梯度，间接改变不同 token 的注意力。随机 1,000 双对象 prompt，未条件化 VISOR 从基线 16.4 到前向 23.5、反向 37.6；基础前向的对象准确率 25.9 反低于基线 27.4，条件 VISOR 单独看会漏掉这个损失。表中约 4/4/8 秒每图不是通用运行预算；无再训练不免反传。此结果只证明限定检测器和空间关系测试下可比的控制代价。

### [Towards Coherent Image Inpainting Using Denoising Diffusion Implicit Models](https://arxiv.org/html/2304.03322v1)

v1 §§4.1–4.4/5、Tables 1–2：预训练 denoiser 固定；不是只替换可见像素，而是在每一步近似 clean estimate 上施加观测一致性损失，并让该梯度同时作用于可见、缺失位置，随后逐步加强观测条件和采用回跳重采样。CelebA-HQ 平均 LPIPS，RePaint 0.124，CoPaint-Fast 0.147，完整 CoPaint 0.118、TT 0.114；不是所有 mask 均改善。Half mask 消融把单步近似次数从 1 增至 2，LPIPS 0.180→0.176，表列计时 562→1491 秒（不按图推总服务预算）。这是近似与有限经验，不是精确后验证明；Ch24 已区分观测约束和条件分布，不再改书。

### [InstantBooth: Personalized Text-to-Image Generation without Test-Time Finetuning](https://arxiv.org/pdf/2304.03411v1)

v1 §§3.2–3.4、4 / Tables 1–3：冻结生成骨干，预先学图像转概念 token 与 patch 特征的局部 adapter；训练中用物体 mask 降低背景耦合，测试可按输入图提取条件而不更新每个主体的权重。人物表中本方法 6 秒，DreamBooth 约 600 秒，是作者比较的现场生成/适配路径，不包含本方法的每类别预训练、数据准备及其摊销。Face distance 是 1.1901 vs 1.2281，重建 0.7329 vs 0.8335 则退步。同一人物指标不能批准任意新类或同等身份保持。

### [Vita-CLIP: Video and Text Adaptive CLIP via Multimodal Prompting](https://arxiv.org/pdf/2304.03307v1)

v1 §3、§4 Tables 3–6：沿冻结 CLIP 图文骨干引入跨帧 summary、全局视频及局部帧提示，文本侧条件另分；用监督源训练之后，以未见数据集类描述测零样本。Table 5 的 38.88M 可训练参数对比 X-CLIP 的 131.5M；监督 K400 top-1 为 80.5，而对方监督设定 82.3；作者零样本 HMDB51/UCF101 48.6/75.0，对方零样本设定 44.6/72.0。后两者是不同协议行，不能合成同时同配方优势。Table 6 的提示消融固定文本提示且评的是监督准确率，不是逐个证明零样本收益或推理节省。

### [Exposing and Mitigating Spurious Correlations for Cross-Modal Retrieval](https://arxiv.org/pdf/2304.03391v1)

v1 §§3–4 / Tables 1–3：基于分割与名词匹配构造移除共现对象的图文变体；按对象独立检查排除干扰项的 ODmAP@K，与常规图文 Recall@K 分账。CLIP 微调对照在 COCO ODmAP@1 从 59.8 到 70.1，Flickr30k 对应 60.2 到 61.4，但 Flickr @10 从 48.4 退到 47.6。生成填充/词组删除额外付费，自动处理可能引入语病、新对象或图库 hubness；不能把该代理或整体 Recall 当真实世界无偏证据。

### [Probing Conceptual Understanding of Large Visual-Language Models](https://arxiv.org/pdf/2304.03659v1)

v1 §§3–5 / Fig. 5、Table 2：关系谓词交换、对象属性组合交换、同一对象换背景，分别测什么因素实际改变匹配；组合探针并列图像方向、文本方向和两方向都正确的组指标，不用单向均值代替。以同一 CLIP ViT-B/32 文本补丁对照，无补丁/文本补丁 RelComp 图像分数 51.93/67.85，而 ImageNet 63.60/57.85；Table 2 的 Probe-C 是正确 pair 的平均置信量，不是前述严格组分。条件化小集训练和验证加预算；语境生成、模型及训练数据差异不把结果升级成普遍架构排名。

### [Evaluating the Logical Reasoning Ability of ChatGPT and GPT-4](https://arxiv.org/pdf/2304.03439v1)

v1 §§2–3、Table 1/3：GPT-4 手工子样本中 ReClor dev 92/100，AR-LSAT 19/104，另有新 OOD 54/112；不是同题配对的分布扰动。保计数而不沿用与部分计数不一致的表列百分比，且 ChatGPT API 和 GPT-4 人工测法不是受控模型差。无题干小样本答对仍可能有选项线索、猜中或人工选择；作者讨论的记忆/污染假说不被这个实验确证。价值在拆开老题、分布迁移与无条件对照，保持真实版本、样本和测量限制。

### [Embodied Concept Learner: Self-supervised Learning of Concepts and Mapping through Instruction Following](https://arxiv.org/pdf/2304.03767v1)

v1 §§3–4 / Tables 1–2：模拟交互学习 RGB 的语义/深度，把两者投到逐步写入的鸟瞰地图；指令子目标、搜索及手设控制各自负责，不是端到端无先验。ALFRED 测试未见 SR 为 ECL 9.03、E.T. 8.57；已见则 10.37 对 38.42，不能用一个无人为标签的切片宣布通用优势。Oracle 借监督语义和深度描述额外能力，不算同条件；未见验证失败中定位/目标未见占 28.53%，阻挡/不可达占 39.75%。模拟代价和失败身份不足以推物理执行可靠性。

### [Reduce, Reuse, Recycle: Modular Multi-Object Navigation](https://arxiv.org/html/2304.03696v1)

v1 §§3–5 / Tables 2–4：感知、建图、探索、低层控制交可记录的语义地图和 waypoint。固定 oracle 语义、地图方案和探索器，换 PointNav 与依赖真实导航网格的 Shortest Path Follower，测试成功率 81/71，而路径效率 SPL 均 37，不能说学习控制器效率也胜。固定 PointNav/语义/地图，均匀探索加 fail-safe 测试成功率 81，对 frontier 72；真实检测输入在自然物体上的同列测试成功率只有 29，oracle 81。复用控制器不是免数据、免环境接口或安全执行。

### [From Retrieval to Generation: Efficient and Effective Entity Set Expansion](https://arxiv.org/html/2304.03531v1)

v1 §§3–4 / Tables 2–4：预建候选词表 trie，用约束 beam 生成实体，再按种子排列多轮解码和排序校准；不需每次爬原语料，但仍依赖候选覆盖、词树存储、前缀、beam 和重排。Wiki 相对 CGExpan，MAP@50 0.931 vs 0.902（成绩来自各自文献）；作者计时表 2219 vs 3884 秒，模型/索引构建不是该对照。无证据支持任意词表、实时服务净速或取代开放 RAG。

### [Language-aware Multiple Datasets Detection Pretraining for DETRs](https://arxiv.org/html/2304.03580v1)

v1 §§3–4 / Table 1：按类别语言描述给 query 指派组、在同类中做二部匹配，不先手工合并所有类别做单一 softmax；不是无需标签的开放词表。作者 METR single/joint 的 COCO mAP 47.6/46.6、VOC 55.9/65.1。加入数据和计算既会提供新类，也可能改变共享 backbone 的表现；不能用整体改善否定标签语义、分配和对原集合的回归责任。

### [PaCa-ViT: Learning Patch-to-Cluster Attention in Vision Transformers](https://arxiv.org/html/2203.11987v2)

本窗 Replace。对比 [v1](https://arxiv.org/html/2203.11987v1) 已有 patch query 对 cluster 表示读取及 IN1K、CIFAR100、COCO；v2 新增 ADE20k 的分割 head 使用聚类图、stage-wise/block-wise 调度和同配方的 cluster 数消融。v2 Tables 3–4，PaCa-Small/外源聚类 Small 为 48.3/46.2 mIoU，但估计 FLOPs 47.2/46.4；三阶段 100→2 cluster 条目 mIoU 48.3→47.7、ImageNet 83.08→82.28，节省项因读口不同而异。保网络训练和 head 配置，估计值不签速度或任意 token 合并效果；既有首版机制不重记。

### [Dynamic Multimodal Fusion](https://arxiv.org/html/2204.00102v2)

本窗 Replace。[v1](https://arxiv.org/html/2204.00102v1) 已有条件选择模态/融合路径，v2 Appendix / Table 5 在 RGB-D 分割以相同学习率和资源惩罚分两阶段训练与联合优化。静态 50.3 mIoU，两阶段单独 49.2、单用联合 50.2、二者兼用 51.0；Table 3 的报告表另有静态 50.5，分别保留不同表口径，不合算单一净增益。v2 Table 1 也有小算力档 MAdds 低而 macro-F1 退的反侧；仍要实际测门控、特征触发及部署尾时延，不据消融推无条件关一路模态。

### [A unified model for continuous conditional video prediction](https://arxiv.org/html/2210.05810v2)

本窗 Replace。[v1](https://arxiv.org/html/2210.05810v1) 已用 neural process 与坐标参数化做插帧/预测，并有 KTH 等对照。v2 §5.1 / Table 1 新列 KITTI 与 Cityscapes；后者从 2 帧条件做 28 帧测试块自回归，不是同一个连续模型直接验证任意时长。Cityscapes SSIM 本法/MCVD-concat 为 .744/.690，但 LPIPS 183.2/112.0、FVD 768.04/141.31 反向；小训练 horizon 和块间累积都要计。补的是分布和指标张力，不能把摘要措辞当普遍视频预测胜利。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 受阻的机构目录只在拿到同期可按日核验的目录或具名正文后定点重开；Hunyuan 仅明确解除暂停后定点重开。它们不用于正面证据、Books 或无遗漏断言。
- **智谱具名保留项：** `cbb9f44` 双加载、`2a5250f` 过滤准备和 `173ccd8` 向普通保存分支传入过滤结果分开。只用同窗公开 Push/merge/发布原件，或绑定精确版本的同期可读正文定点重开发布归属。未进入候选，不用于正面证据、Books 或无遗漏断言。ZeRO-2 脚本按内容排除，不以缺档推定未公开。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立回执](../_sources/daily-20230411/FINAL_INDEPENDENT.md)复核路径、标题、北京源窗、21 个家族的版本证据和处置、具名排除、机构保留项，以及 [Ch76 唯一实际写入的独立 POST](../_sources/daily-20230411/BOOKS_POST_INDEPENDENT.md)。
