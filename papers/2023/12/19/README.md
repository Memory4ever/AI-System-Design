# Daily Research — 2023-12-19

**规范：** V3
**窗口：** 2023-12-18 ～ 2023-12-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:34:00+08:00

## 1. 结论

两份相隔十小时的 arXiv 实榜确认 Mon 18 Dec 有 324 New、63 Cross、204 Replace；779 个 DOI 是另一套全学科登记，不是报告候选数。十五个新稿、四项重要修订及一个 demo 兼容性事件进入证据表。扩散 U-Net 可把旧 encoder 特征供后续步重用，但相同复算次数的质量仍随锚点位置改变；无监督的成对一致性损失可被无关特征满足，低损失不能认证探针读到了真值。该反例已整合到 Ch66，独立写后通过。补筛也显示，检索模拟的停止策略随评价量尺改变排序，实体模糊连接的离线最佳阈值不能当上线表现。终核与外部保留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 本窗 [00:32:21Z](https://web.archive.org/web/20231218003221id_/https://openai.com/research/) 与 [15:06:03Z](https://web.archive.org/web/20231218150603id_/https://openai.com/research) 的 Research 目录均实际回放；两页 21 条 `/research/` 路径（含 overview）一致。准备度 Beta 的[公开消息](https://twitter.com/OpenAI/status/1736809603311280489)为 18:04:12Z、[同期 PDF](https://web.archive.org/web/20231218195930id_/https://cdn.openai.com/openai-preparedness-framework-beta.pdf)为 19:59:30Z，均落下一 BJT 日 | 受阻 | 已查两帧可见目录，不代表整日全站；需要同期完整 Research/其他入口，或 16:00Z 前可公开阅读的同版 Beta 原件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)现行口径与 12-15～18 的旧目录 CDX | 受阻 | 无连续可枚举的同期研究载荷 |
| SRC-GOOGLE-AI | [Google Research 12 月技术博客](https://research.google/blog/2023/12/)与 [DeepMind 论文档 p7](https://deepmind.google/research/publications/page/7/)；Challenges 目录日与原始公开凭据分开 | 受阻 | 需 Research 日级历史载荷及可定时的 Challenges 12-15 正文才改首公开归属 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)现行精选和本窗 exact CDX；[同期官方博客 p8](https://ai.meta.com/blog/?page=8)可定点核 [2023-12-07 Purple Llama](https://ai.meta.com/blog/purple-llama-open-trust-safety-generative-ai)，在窗外 | 受阻 | 需 FAIR 同期技术文章或论文目录正文；窗外示例不代当日索引 |
| SRC-QWEN | [旧站第 9 页](https://qwenlm.github.io/page/9/)覆盖本月附近，无本窗可见旧博客项；Qwen、Qwen-VL 的精确日期页 200、实见无提交 | 已检查 | 仅所核官方博客与两仓，不代表所有工件 |
| SRC-DEEPSEEK | [DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 与 DeepSeek-Coder 主支公开日切实取 200、无提交至实际页终点 | 受阻 | 未枚举同期全部研究，需当期目录或可定时原件 |
| SRC-MOONSHOT | [官网历程](https://www.moonshot.cn/)确认已成立，[平台博客](https://platform.kimi.com/blog)现行入口 | 受阻 | 需同期技术目录或具名可定时的作者载荷 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅获授权才恢复 |
| SRC-ZAI | [官方历史日切](../_sources/daily-20231219/ADMISSION_HANDOFF.md#智谱当窗日切和示例状态合同)：ChatGLM3/CogVLM 本窗 2/13 条，#615 会话状态合约已校准和审阅；[HF 历史](https://huggingface.co/api/models/zai-org/cogagent-vqa-hf/commits/main)已定位兼容版本及后续权重 | 受阻 | HF 03:07 后继需本窗公开凭据；其余同期 Research 目录未枚举 |
| SRC-BYTEDANCE-SEED | [2023 年 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)按论文/博客与 US/CN，US 论文声明 12 实取 11，最新可见 12-12；其余查询未提供额外旧项 | 受阻 | 需缺失实体的题名、日期或旧技术原件 |
| SRC-BAIDU-ERNIE | [千帆 2023-12 变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)从 12-15 到 12-20 无本窗项；[ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) | 受阻 | 千帆可枚举目录已处理，不代替缺失的同期 ERNIE 研究入口 |
| SRC-XIAOMI-MIMO | [发行人历史披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)MiMo 开源始于 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog)现行入口未还原 2023-12 的日级技术目录 | 受阻 | 需具名正文或旧目录原载荷 |
| SRC-ARXIV | [早档](https://web.archive.org/web/20231218051949id_/https://arxiv.org/list/cs/new)、[右缘](https://web.archive.org/web/20231218153651id_/https://arxiv.org/list/cs/new)三栏 324/63/204、591 ID；[规则、阳性 DOI 和主题切片](../_sources/daily-20231219/ADMISSION_HANDOFF.md)，终核点名的原版和实质修订已在 §4/§5 分流 | 已检查 | 恢复的两份 `cs/new` 榜不是 arXiv 站级整日清单；C-Pack 分册等外部缺口见 §5 |
| SRC-OPENREVIEW | 本窗未以已知会期代正文首发；Challenges 仅为原作者目录与 arXiv 核日期，未据会期扩查 | 已检查 | 具名会场/版本触发才重开 |

## 3. 候选与判断

以下为榜中新稿的公开日，不是提交或 DOI 登记日。未运行代码。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Weight Subcloning v1](https://arxiv.org/pdf/2312.09299v1) | 2023-12-18 | 用大模型裁剪初始化目标小网；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28，既有权重初始化/继续训练决策的单模型证据 |
| [Self-Evaluation v1](https://arxiv.org/pdf/2312.09300v1) | 2023-12-18 | 开放回答点式与候选内正确性评分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66，分量尺及独立校准已有 |
| [Marathon v1](https://arxiv.org/pdf/2312.09542v1) | 2023-12-18 | 长依赖下检索/压缩正反工作点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66，保留选择题协议与分项反退 |
| [Semantic Compression v1](https://arxiv.org/pdf/2312.09571v1) | 2023-12-18 | 前置主题分组与语义压缩固定上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch75，内容瓶颈/压缩损失已有 |
| [Faster Diffusion v1](https://arxiv.org/pdf/2312.09608v1) | 2023-12-18 | encoder 复用与迭代近似的采样成本；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch24 已有轨迹漂移、刷新位置与退路；早期 U-Net 对照不改书 |
| [LoRAMoE v1](https://arxiv.org/pdf/2312.09979v1) | 2023-12-18 | 冻结主干的分组 LoRA 专家和局部平衡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30，参数不变与行为退化的已知边界 |
| [ReST meets ReAct v1](https://arxiv.org/pdf/2312.10003v1) | 2023-12-18 | 筛选工具闭环轨迹再训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch81，执行轨迹质量与工具效果的既有分责 |
| [Challenges with Unsupervised LLM Knowledge Discovery v1](https://arxiv.org/pdf/2312.10029v1) | 2023-12-18 | 一致性损失的非真值匹配反例；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 正确性 sensor](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)，独立写后通过 |
| [Osprey v1](https://arxiv.org/pdf/2312.10032v1) | 2023-12-18 | 区域 mask 到视觉指令对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，region identity / grounding 的有限实例 |
| [Point Transformer V3 v1](https://arxiv.org/pdf/2312.10035v1) | 2023-12-18 | 序列空间近邻替 KNN；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，局部结构编码与代价已有 |
| [The Missing U v3](https://arxiv.org/html/2310.20092v3) | 2023-12-18 | 重要修订：多噪声去噪新增 SSIM/LPIPS 反侧；不重复评分 | 深入完成 | 仅报告：Ch24，有限去噪评价，不增新模型或采样配方 |
| [Probing Pretrained Language Models with Hierarchy Properties v1](https://arxiv.org/html/2312.09670v1) | 2023-12-18 | 区分单关系分类、层次属性与跨任务迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66，特定 WordNet 属性与表征探针不是整体能力证据 |
| [DreamTalk v1](https://arxiv.org/html/2312.09767v1) | 2023-12-18 | 风格条件与口型同步的不同评价目标及反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，特定受控评价，不作通用同步或身份保证 |
| [ChatGLM3 #615](https://github.com/zai-org/ChatGLM3/pull/615) | 2023-12-18 | demo 共享状态键与显式重置分支；2 + 1 + 1 = 4 | 已关闭 | 仅报告：精确版本的同会话静态差异，非通用 session 合约 |
| [Context-Driven Interactive Query Simulations v1](https://arxiv.org/pdf/2312.09631v1) | 2023-12-18 | 将前轮反馈与主题背景分开，比较模拟停止与多量尺；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66，会话评价对行为模型和量尺的敏感性，不代真实用户 |
| [Whiten-MTD v1](https://arxiv.org/pdf/2312.09716v1) | 2023-12-18 | 逐教师白化后融合相似度蒸馏视觉检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76，限定教师、融合规则和离线成本，不设默认白化 |
| [Vectorizing String Entries v1](https://arxiv.org/pdf/2312.09634v1) | 2023-12-18 | 高多样性字符串的同一近邻框架编码对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch76，离线模糊实体连接的选型边界，不推到其他列和线上阈值 |
| [Mava v2](https://arxiv.org/html/2107.01460v2) | 2023-12-18 | 重要修订：增加在线轨迹、持久存储与离线消费的完整示例；不重复评分 | 深入完成 | 仅报告：Ch31，轨迹交接的局部实证，不是 LLM RLHF 吞吐基线 |
| [MODPO v3](https://arxiv.org/html/2310.03708v3#A2) | 2023-12-18 | 重要修订：增加三代理目标和真实偏好替换的对照；不重复评分 | 深入完成 | 仅报告：Ch34，代理目标关联及有限比较，不改偏好优化主线 |
| [AnyText v4](https://arxiv.org/html/2311.03054v4) | 2023-12-18 | 重要修订：OCR 标注、区域损失与多语种数据更新及反侧；不重复评分 | 深入完成 | 仅报告：Ch24，受数据和基座共同变化约束，不作单因素结论 |

## 4. 证据与知识整合

### [Weight Subcloning v1](https://arxiv.org/pdf/2312.09299v1)

重要度排序后裁宽，按网络深度选择保留层，随后小模型正常训练。§4 图 9、10 与表 1 的 ViT 同深减宽及 GPT-L 36 层 × 1280 到 GPT-M 24 × 1024 是不同协议。ViT 在作者曲线上到 70% 且两路超参分别调好时为 40 对 10 epoch；GPT 用 The Pile 与 12 节点 × 8 V100，表 1 两分支学习率同为 0.0001，weight decay 为 0.1 对 0.001。§4 正文对 GPT 两支到 PPL 12 都写 64B tokens 却同时称 4×，不采其精确倍率。§5.2/图 13 反例是架构更接近的 GPT-L 优于更大的 GPT-XL 父模型。收益只限已有父权重之后的目标模型收敛，不省略父训练成本，不是等预算剪枝或蒸馏结论，Ch28 不新增通用配方。

### [Self-Evaluation v1](https://arxiv.org/pdf/2312.09300v1)

§§2–4、表 1/3/4 区分独立点评和组内选择。TL;DR 的 PaLM2-L `Sample and Select` 70.20 的胜者选择准确率/46.65 的校准 AUC，归一化序列 likelihood 是 69.40/53.20；带候选再次求 score 可达 70.20/55.19，并非所有自评都能提高两指标。§4.1 的 TL;DR 从 15,240 测试条目抽 1,000，摘要以基于人类反馈训练的 reward model 评分；71.34% 是该模型预测人类评分的准确率，不是本轮人审一致率。TruthfulQA 另用 GPT-3 判分。输出选项排列、候选生成与逐项调用另付费；能 abstain 或评分改变不证明可靠拒答。与 Ch66 已有选择性预测和传感器分离一致。

### [Marathon v1](https://arxiv.org/pdf/2312.09542v1)

§§3–4/表 2、3 区分 vanilla、检索和压缩。压缩后 Qwen 平均准确率 39.27%→44.12%，ChatGLM3 55.05%→47.91%；后者同协议的严格 JSON 比例反从 69.48% 升至 94.58%。排序/计算仍是弱分项，不能用格式服从替内容正确。RAG 用作者指定 1024 分块、top-2 和两种 embedding，压缩还有重要性重排；不是等有效 token、可严格隔离长度或任务难度的实验。Ch66 不采用单综合榜或跨分母比较。

### [Semantic Compression v1](https://arxiv.org/pdf/2312.09571v1)

§§3–5/图 4–5/表 1：用分组和较小的压缩器在送给 Llama 2 7B 之前删减输入，不扩充其原 4K 位置窗；作者 30K 的 passkey 命中仍可超过 90%，普通路径约 5K OOM，和叠加 YaRN 的 60K 分支要分开。LongBench 有分项反退、少样本依赖细信息，论文不提供与线上并发对齐的全链路时延。Ch75 保已有语义信息损失及所有前置阶段付费原则。

### [Faster Diffusion v1](https://arxiv.org/pdf/2312.09608v1)

§§3.1–3.3/图 4–5/表 1、3–4/附录 A：同一轨迹 anchor 刷新 encoder；区间内仍运行 decoder，并可批内近似执行一组解码，不复用完备预测。表 3 在 COCO 2017 10K 图像、相同 9 个 key 下：均匀 II 的 FID 21.54、非均匀 II 的 35.25、作者采用的非均匀 IV 的 21.08；“非均匀”本身不保证优于均匀，锚点数也不足以预测质量。纹理噪声补偿是表 4 的另一变项，不能归给缓存。采样速度限定 Stable Diffusion、DDIM50、A40 48GB 与作者该图像协议；多解码分组需计驻留量/峰值和完整 VAE 路径，未测生产 batch、尾时延或精确性。[Ch24「Cache 误差是沿生成轨迹演化的状态」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)已有刷新位置、误差累积和回退；据独立 PRE，只报告早期 U-Net 的这组对照，不改书。

### [LoRAMoE v1](https://arxiv.org/pdf/2312.09979v1)

§§2、3.2、4/表 2：在冻结主干中用六个 rank-4 LoRA 专家、分两组及局部平衡，比较 full/SFT LoRA 与不同路由设置。作者在 3M 指令、32 × A100 80GB 的配置中报告知识与任务分项，TriviaQA 的某项上升不保证 filtered 子集或所有任务同向；多个专家也不是普通 LoRA 的容量严格配平。冻结权重不冻结输出，Ch30 不增通用知识保留保证。

### [ReST meets ReAct v1](https://arxiv.org/pdf/2312.10003v1)

§§3.3–3.6 与 §§5.2–5.3/表 2、3：PaLM2-L 采 ReAct 交互，按反馈重排候选动作，从完成的轨迹构造状态级监督；不是用最终答案正确性一次筛掉所有轨迹。第二轮重新从第一轮微调后的 L 取 8,000 条，复用初始 2,000 题每题四次，因此代际、老师和采样量均在变，不能解释为单独增加 6,000 条的受控效果。人标 Bamboogle pretrained L 68.8、第二轮 XS 67.2；持出 BamTwoogle 为 68 和 63，不能把学生称全域超过教师。调用检索不可微；采轨迹、动作重排、教师推理和检索预算都需保留。Ch81 不把 QA 成功替代工具执行可靠性。

### [Challenges with Unsupervised LLM Knowledge Discovery v1](https://arxiv.org/pdf/2312.10029v1)

理论 §3 的两个结果说明：任意二值特征都可构造一个使配对互补且够自信的探针；同损失变换的第二个结果针对作者修正的对称 CCS loss。它们是可辨识性反例，不保证某固定线性探针总能实现任意分割。§4.1/图 2 的 Chinchilla/IMDb 受控干扰中，部分种子能很好地读出无关二值 cue，但真实答案方向表现约随机；不能据此断定所有 probe 失败或表示中没有真值。主对话已在 [Ch66「正确性 sensor 的特征不是独立真值」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)补入这条有限反例及将真值与无关属性分开变化的定点验收，保留独立真值、持出验证和 Unknown；独立写后通过。早期团队目录日期不证同期同核心正文；用 Mon New #321 和登记重合确证这一 arXiv v1 事件。

### [Osprey v1](https://arxiv.org/pdf/2312.10032v1)

§§3–4：把任意形状 mask 对到多尺度视觉特征，再与区域指令一同输入；724K 区域指令与 extractor 都有变化。§5.2/表 4 是 RefCOCO 系列抽 80 图，由 GPT-4 评分并按 GPT-4 回答分数归一，不是精确率或独立人评；表 5 是在 RefCOCOg 上继续训练后比较 caption，Osprey-7B / GLaMM 的 CIDEr 为 108.3 / 105.0，不是只把 box 换 mask 的单变量比较。也不把加强区域输入推成整图或错误 mask 鲁棒；Ch23 保现有区域身份和来源边界。

### [Point Transformer V3 v1](https://arxiv.org/pdf/2312.10035v1)

§§3–4/表 1：用空间序列化加固定块近邻减少 KNN 等开销；顺序和 patch 交互改善跨块读取但非精确邻域。nuScenes batch 1 的推理列中，PTv2/16 为 12.8M 参数、146ms、12.3G，PTv3/1024 为 46.2M、44ms、1.2G；同表训练列是 213ms/10.3G 对 119ms/3.3G，不混作推理。不是同大小等感受野，单/多数据准确度另看，不能把差额独归序列化或外推文本 attention。Ch23 保空间局部性的证据边界。

### [The Missing U v3](https://arxiv.org/html/2310.20092v3)

R521 是 [v2](https://arxiv.org/html/2310.20092v2)→v3 的发布；动态块、旧 CPU 生成比较已见 v2，不重计。新增 §4.2/表 2–4 在 300 张图分别验失真与感知相似：前向加噪时刻 400，U-Net→cU-Net 的最佳 SSIM .58→.44，最佳 LPIPS .184→.146（下为好）；前向时刻 50 则两指标皆好，不能概括为各种噪声条件下都反向。各模型、各指标分别取反向轨迹最优点，如时刻 400 的 SSIM 峰值在 368/217 求解步，LPIPS 在 332/212 步；不是等步数、等目标阈值或线上自适应退出。表 1 的另一 CPU 生成对照也不证明 GPU 速度或生产画质。Ch24 保轨迹与质量分账，只记 v3 的新证据、不改书。

### [Probing Pretrained Language Models with Hierarchy Properties v1](https://arxiv.org/html/2312.09670v1)

§§3–4 用来自 taxonomy 的三元组分别测试父类、祖先与兄弟相关属性，以同一概念与两个备选关系的距离排序作可读出信号。§5.1/T3 只在代表属性 P-A 上比较取词方式后选择平均子词表示与余弦，不能称这套读出对所有属性最优。T4 的总体随机/FT-wiki/S-RoB 为 50.2/60.3/70.3；针对 hypernym 分类训练的 CTP 为 37.7，低于同家族未增强 RoB-L 的 53.3，不能拿单关系任务分替整个层次结构。§5.3/T5 三次运行：注入层次属性后的 BERT-L 用相同 BM25+RM3 初筛，MAP 7.0→12.4，RACE 总体准确率反为 68.8→66.6；Oracle 初筛另计。仅采用给定 taxonomy、训练和读出下的反例，不能证明预训练表示没有或完整拥有该关系，也不写入新的通用评价规则。

### [DreamTalk v1](https://arxiv.org/html/2312.09767v1)

§3 将音频驱动的动作生成、受风格条件约束的同步评价与可选的风格预测分开；不用参考风格视频的分支仍消费音频和肖像，也需要已训练的预测模块，不表示声音能确定唯一表情。§4.3/T2 在 MEAD 中，无 Lip Expert / 无条件 Expert / 完整模型的 Sync confidence 为 2.63/4.51/3.78，嘴部 landmark 误差分别为 3.07/3.42/2.91；两种量尺的最优配置不重合。附录 A 的预测支路评价与主消融分开，附录 D 明列低强度语音近似中性而混淆预测的反侧。外域演示不足以证明跨人群或身份可信；仅保同步与表达需要分别验收的机制证据，不给身份合成操作、发声真实性保证或 Books 写入。

### [ChatGLM3 #615](https://github.com/zai-org/ChatGLM3/pull/615)

官方 PR 08:12:17Z 开启、08:13:23Z 合入，均在 BJT 12-18。[确版补丁](https://github.com/zai-org/ChatGLM3/commit/dc6b8ceb603e13bba1585b90f5e924cf67f30a6a.patch)将三个 Streamlit demo 的主历史读写放到 `st.session_state.chat_history`；精确空串且非 retry 时清空并返回，retry 则从历史重取最近用户输入并截断旧轮次。主入口 Clear History 与 Retry 均可向下游传空串，区别在标志位。[CI 确版](https://github.com/zai-org/ChatGLM3/blob/dc6b8ceb603e13bba1585b90f5e924cf67f30a6a/composite_demo/demo_ci.py#L224-L258)还保留 `ci_history` 初始化，却直接读共享键，并在尾部保留空值重置；不能从状态键相同推导首次进 CI、空值或模式切换时历史必然连续。主文件重复惩罚默认 1.2→1.1 单列，不算历史语义。未执行 demo，不作跨用户或实际修复保证；只报告本版。

### [Context-Driven Interactive Query Simulations v1](https://arxiv.org/pdf/2312.09631v1)

§3.3/T2 把话题背景与会话反馈分开：D2Q 取已见文档的词，D2Q+ 有模拟判为相关的已见文档就优先用其词，否则回落 D2Q；GPT+ 加的是描述和叙事，查询预先生成，并不接收前轮在线反馈。§4.2/Fig.5 在 Core17/Core18 的 BM25 模拟中，D2Q+ 相对 D2Q 的信息增益上升；§4.1/Fig.3 的另一个对照用 BM25 与 MonoT5，动态停止在 effort 和 sDCG 的评价较好，但更重罚后段结果的 sRBP 会下调它。Effort 用 SimIIR 默认的查询、点击、阅读、判断动作成本，不是线上时延或真实用户用力；重排序、生成与标注也不能从模拟结果视为免费。Ch66 仅报告，未以某个量尺或会话代理代替独立真值与真人评估。

### [Whiten-MTD v1](https://arxiv.org/pdf/2312.09716v1)

§3/Fig.2/Eq.3–4 先在训练集逐教师估计并固定 PCA 白化，再对各教师的表示 L2 归一化、计算逐对相似度；融合的是分数矩阵，最后供 ResNet-18 蒸馏，而不是跨教师向量直接平均。§4.1/T2 固定 R101-GeM、R101-AP-GeM、R101-SOLAR 三教师以及 max-min 融合，ROxf-M mAP 67.63→74.67；不白化时另一规则 max-rand 已有 71.53，RPar 的规则排序也不同，例如 max-mean 在 RPar-M 反从 83.66→83.42。收益不能写成全组合改善。学生成本结果不含教师描述子采集、白化拟合、训练及整索引重建；论文 GFLOPs 用指定 1024×768 输入，不是生产尾延迟。Ch76 仅报告，不设默认表示变换。

### [Vectorizing String Entries v1](https://arxiv.org/pdf/2312.09634v1)

§III-B/§IV-A/Fig.2、6/T2 在 50 组 Wikipedia 表对比较 many-to-one 模糊连接：固定一近邻框架，在行表示这一处比较语言模型嵌入与字符 TF-IDF，另以非同框架的 AutoFuzzyJoin 为基线。Fig.2 中三个选定的语言模型编码获得较好的总体排序；各数据集和方法从 0.3 至 0.9 的七个阈值或 precision/recall 目标取最佳 F1，不是预定阈值在留出数据或生产上的表现。50 组全属高多样性 (diverse entries)；dirty-category 的结果来自另一组 14 项表格预测，不是 join 的分层反证。部署仍要用目标表校准阈值并核算表示计算、索引、误连接和漏连接。Ch76 只报告这个同框架对照，不写跨两类数据的 join 结论。

### [Mava v2](https://arxiv.org/html/2107.01460v2)

[v1](https://arxiv.org/pdf/2107.01460v1)的多进程 Executor 框架不含 v2 §3.2/Fig.3 的直接轨迹交接：在 RWARE 由在线 Mava PPO 产出经验，Flashbax Vault 将 `B × T × experience` 沿时间维切片持久化，不把整个持久库当常驻缓冲。OG-MARL 把离线数据载入显存，运行可 JIT 的 JAX MAICQ，不再收新交互。Fig.3 是完整链路 10 个独立种子的均值和标准误；在线和离线 learner 并非同一个，也没有消融不使用 Vault 的收敛效果。§4/Figs.4–5 是在线向量环境/框架的另一组时钟，不支持 Vault 或离线训练的速度。移出环境交互成本并没有免除写盘、加载和显存批次限制。Ch31 仅报告异构收集与训练的交接实例，不将它当成 LLM 后训练的吞吐或并发保证。

### [MODPO v3](https://arxiv.org/html/2310.03708v3#A2)

相对[v2](https://arxiv.org/pdf/2310.03708v2)新增的附录 B/Fig.5 用 QA-Feedback 长问答比较两组三目标：第一组以随机化偏好作占位，将相关性、事实性、完整性三个规则奖励都作为 margin reward；第二组保留前两项为 margin reward，用实际人工偏好数据替换规则完整性。这延续附录 A.3.2 的目标分工：未占偏好对入口的目标通过单独学习的 margin 参与同一损失，不是三个独立 DPO 策略平均。图中对和为 1 的 `0、1/3、2/3、1` 离散组合，MODPO 的代理前沿优于该 MORLHF 对照，远离前沿的点含训练中 checkpoint。复制给定的 Wikipedia 上下文可同时提高规则事实性和完整性，不能假设目标独立，不能把代理作真实事实准确性，也不外推到第 4 个目标或任意权重。比较还要支付各 margin evaluator 的训练与覆盖成本。Ch34 仅报告 v3 的新增实验，不把原稿效率倍数移植到该三目标组。

### [AnyText v4](https://arxiv.org/html/2311.03054v4)

相对[v3](https://arxiv.org/html/2311.03054v3)已存在的文字控制与感知损失，v4 §5.2/T2、A.7/T7–8 增加模型 v1.1 的数据与区域监督。新数据把抽查误差较高的中文 OCR 重标，并替换部分英文标注，AnyWord-3M 从 3.03M 至 3.53M；识别分低、太小或未被抽中的文字被标为无效，相应图像区域不计训练损失，不是把这些图统统删除。T2 中指定文字区域的英文 Sen.ACC .6509→.7222、中文 .6646→.6943，但中文图像 FID 28.69→31.63，分布量尺未随 OCR 一起改善。数据比例、后期子集筛选、损失权重、5 个 epoch 的续训和最后使用的基座都变化，不能归功于单一掩码；T8 是私有模型与数据的另测，不与 T2 拼接。改动要重新生成及筛查标注并再训，且 v4 的公告时钟不代模型权重首发时钟。Ch24 仅报告组合结果及其反侧。

## 5. 缺口与下一步

- [Replace 补批](../_sources/daily-20231219/ADMISSION_HANDOFF.md#补批replace-精确差额)的 R521 Missing U v3 已吸收校准，§4 只审修订。R562/R575/R590 不重计；[续核差分](../_sources/daily-20231219/REVISION_NOTES.md)记录 R455 非新增实验、R534 教师归属措辞收窄、R581 精确版本官方撤回。不由 591、779 推断初筛总数。
- 已消费[独立追加校准](../_sources/daily-20231219/CALIBRATION_SECOND.md)：N163、N207、#615 已落对应证据；N53 有 11-28 同题会场海报记录，未分辨出本窗新增，等可定时的海报/摘要原稿或能证明 arXiv 独立增量的精确对照。N315 [精确 v1](https://arxiv.org/pdf/2312.10008v1) §§IV–V / Figs. 2–3 / T1 四项模拟均为 LapGym 手术操作设定（包括绳索代理任务），唯一现实试验同属组织操作台架；无可分出的通用桌面、非临床任务对照，按项目范围排除，不用其结果作本日报证据。
- 终核差分已消费：[独立 Replace 回执](../_sources/daily-20231219/TERMINAL_REVIEW.md)的 R392/R503/R524 只收 §4 所列版本新增；R457/R537/R559 未见上述定点可采新实证，R533 的论文新增链接没有带来正文实验，不由该链接给仓库公开定日。另按[独立检索校准](../_sources/daily-20231219/CALIBRATION_RETRIEVAL.md)及[确版 PDF 复核](../_sources/daily-20231219/CALIBRATION_FINAL_NEARBY.md)收 N149/N183，Cross #367 仅采高多样性表对同一近邻框架的对照，不采用另一预测任务的 dirty-vs-diverse 命题。以上新增证据均仅报告，终验见 §6。
- R497 C-Pack 的[v1](https://arxiv.org/pdf/2309.07597v1)与[v2](https://arxiv.org/pdf/2309.07597v2) §2.2 都报 838,465 个有标注文本对，但 v2 的来源清单新增指名 CMedQA-v2、multi-cpr 等并改写 NLI-Zh 子集说明。[作者版本说明](https://huggingface.co/BAAI/bge-base-zh-v1.5)只给 BGE 总训练数据发布及[官方数据入口](https://data.baai.ac.cn/details/BAAI-MTP)，后者 HTTP 200 仅取到应用壳，未获绑定两版的分册或样本清单。相同总数不等于相同数据，也未证这次改写有新训练结果；待找回带版本标识及子集计数或内容校验值的 C-MTP 训练清单、或作者明确勘误，再重开这一条，不进入 §3/Books。
- [独立 Books PRE](../_sources/daily-20231219/BOOKS_PRE.md)已落：Faster Diffusion 只报告，不写 Ch24；Ch66 的 CCS 反证由主对话实际写入，[独立 POST](../_sources/daily-20231219/BOOKS_POST.md)确认正文和相邻边界，已标整合。[分批证据复核](../_sources/daily-20231219/EVIDENCE_RECHECK.md)点出的 TL;DR 分母、Missing U 前向时刻与 ReST 机制已修，并按 §6 定点回核。
- **本窗终态保留项**：OpenAI 的[两次 Research 目录回放](../_sources/daily-20231219/REVISION_NOTES.md#openai-research-同期目录定点)只闭目录切片，Beta 仍需同版正文在 16:00Z 之前已公开的正向证据；CogAgent-VQA 需证明 03:07 后继本窗已可访问，不能用中间未绑定类的版本或 10:49 权重替代，均不作为本窗候选。若证实 Challenges 在早一窗已可读同核心全文，只改归属，不重计。N53、R497 与其余机构恢复条件见本节及 §2；均不用于正面证据、不进入 Books、不支持无遗漏断言，只在对应原件到达时定点重开。暂停源仅获用户明确授权才重开。

## 6. 复核

复核者：相邻日期作者（12-11～12-15，非本日报告作者）
结论：通过

核对归档路径、标题和 BJT 12-18 全天窗口。独立比较 arXiv 早/右原榜 591 栏目位，三栏分别 324/63/204，核对题名、摘要及分类，没有把栏目与 DataCite 登记批次或站级覆盖等同。重新实取两份 OpenAI Research 回放，均 HTTP 200、334,384 bytes，SHA-256 与 [目录回执](../_sources/daily-20231219/REVISION_NOTES.md#openai-research-同期目录定点)逐一一致；Beta 跨右界。对照其余机构的公开目录、仓库日切、暂停及外部恢复条件；此结论不验证未还原的日级目录。

合并[首批校准](../_sources/daily-20231219/CALIBRATION.md)、[分批证据核验](../_sources/daily-20231219/EVIDENCE_RECHECK.md)、[主题补批](../_sources/daily-20231219/CALIBRATION_SECOND.md)、[检索校准](../_sources/daily-20231219/CALIBRATION_RETRIEVAL.md)及[终核差分](../_sources/daily-20231219/TERMINAL_REVIEW.md)：覆盖 §3 的 20 个家族（15 个新稿、4 项重要修订与一个兼容性事件）及 §4 相应证据。定点验 TL;DR、Missing U、ReST 三处旧返修及后续六项；保模拟反馈、同规则白化反侧、高多样性 join 阈值选择、离线轨迹链路、三代理目标和多因素 OCR 反侧。MODPO 的长问答原实验复用开放的规则奖励模型，不称这轮从零训练了它们。对未入选的五类差异作具名检查：已知同家族/窗外（Beta、N184）、范围（N315、R562）、撤回（R581）、弱修订（R455、R537、R590）与工件/版本归属不确定（N53、R497、R533）。未经检查的宽类长尾不视为已核。

Books 仅 Ch66 一处整合，有[独立实际写后](../_sources/daily-20231219/BOOKS_POST.md)；Faster Diffusion 和其余边界证据只报告。§5 外部保留项均无正面采用并有定点重开条件。V3 与本日报差异检查通过，独立语义复核不由校验器替代。
