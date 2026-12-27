# Daily Research — 2023-04-14

**规范：** V3
**窗口：** 2023-04-13 ～ 2023-04-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T12:06:50+08:00

## 1. 结论

04-13 实际综合公告、两个重要修订及 DeepSpeed、ChatGLM-6B 两项工程交付均独立复核，共 16 个家族。迁移调优、稀疏训练与 Hybrid Engine 的性能结论须绑定硬件和数据流；不能把模拟、跨设备对照或单一 rollout 阶段换成全流程收益。ChatGLM 的整模保存不同于可恢复训练事务；UniPi 本窗博文不重复记首次公开。本次无 Books 写入。

## 2. 来源覆盖

逐端点窗口与原件边界见 [当日发现记录](../_sources/daily-20230414/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 项按北京时间当窗 0；Research CDX 空。 | 受阻 | 未恢复同期 Research 日目录。 |
| SRC-ANTHROPIC | Research/News 两固定入口 CDX 200 空。 | 受阻 | 不能据空推日内没有研究。 |
| SRC-GOOGLE-AI | [定窗 Blogger Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-12T16:00:00Z&published-max=2023-04-13T16:00:00Z&max-results=50) 1 篇 UniPi；原美西时戳为北京 04-13 04:04；Publications 和 DeepMind CDX 空。 | 受阻 | 博文机制与早论文相同；不能从 Blog 替同期论文或 DeepMind。 |
| SRC-META-AI | [旧 Publications 20230413072434](../_sources/daily-20230414/20230413072434.meta-publications.html.gz)实读首屏 10 卡，标 06-18～08-06，有 Load More；新站同窗精确 CDX 200 空。 | 受阻 | 首屏日标不在本窗且未恢复同期后页，不用预排卡作首公开或覆盖。 |
| SRC-QWEN | 官方当前主页同窗 CDX 200 空；[北京 04-11 具名官方产品公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在窗外。 | 受阻 | 不能代本日同期技术目录。 |
| SRC-DEEPSEEK | 官方主页当窗 CDX 200 空。 | 受阻 | 缺同期可检索目录或技术版本原件。 |
| SRC-MOONSHOT | Kimi 博客同窗 CDX 200 空。 | 受阻 | 缺同期可检索目录或原始版本。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问。 | 受阻 | 等明确解除。 |
| SRC-ZAI | Research 精确 CDX 200 空；[主支日期索引](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-12T16%3A00%3A00Z&until=2023-04-13T15%3A59%3A59Z&per_page=100)回读 17 条；[公开 Push 原实体](../_sources/daily-20230414/chatglm-public-push-three-events.jsonl.gz)含 `5fb705c`、`9ac7187`、`5ade1e4`。 | 受阻 | 三个具名对象公开可证，不由 Git 历史推模型首次公布或同窗完整研究目录。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)US/CN × 论文/博客共 11/0/0/0，均无下一页；`PublishDate` 转北京后本窗 0，邻界 02-20、05-25。 | 已检查 | 仅限现行年档，不代完整历史档。 |
| SRC-BAIDU-ERNIE | 文心中文技术博客复跑精确 CDX 200 空，[`develop` 当窗提交索引](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-04-12T16%3A00%3A00Z&until=2023-04-13T15%3A59%3A59Z&per_page=100&sha=develop) 200 空。 | 受阻 | 缺同期技术目录或具名公开事件，不宣称零。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首开源 MiMo 推理模型 2025-04。 | 不适用 | 只指注册模型线。 |
| SRC-MINIMAX | 英文固定博客 CDX 复跑为 200 空，中文路径仍 TLS 失败。 | 受阻 | 需具体同期快照或官源技术正文。 |
| SRC-ARXIV | [实际公告原件](../_sources/daily-20230414/20230413.arxiv.20230413010940.html.gz) Thu 13 Apr，New 252 / Cross 31 / Replace 197。已做[主题和具名版本对照](../_sources/daily-20230414/DISCOVERY.md)。 | 已检查 | 只完成有界主题；安全范围之外没有下钻，也没有承诺全面。 |
| SRC-DEEPSPEED | 仅因具名系统发布触发，核 [v0.9.0 Release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.9.0)、精确 tag 代码和窗外公告 PR。 | 已检查 | 不启动 Weekly，也不覆盖所有 DeepSpeed release。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Transfer Learning Across Heterogeneous Features For Efficient Tensor Program Generation](https://arxiv.org/html/2304.05430v1) | 2023-04-13 | 联合图和硬件特征以减少迁移目标机测量，分开数据切分；2+2+2=6 | 标准完成 | 仅报告：TVM／TenSet 结果不是 TensorRT 支持声明 |
| [Training Large Language Models Efficiently with Sparsity and Dataflow](https://arxiv.org/html/2304.05511v1) | 2023-04-13 | 结构化执行流水吸收非结构化剪枝的吞吐代价，分质量与硬件效应；2+2+3=7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-必须联合逻辑稀疏tensor-lifetime-与硬件数据流) 对逻辑稀疏、生命周期与硬件数据流分责；训练精度证据仅报告 |
| [L3MVN: Leveraging Large Language Models for Visual Target Navigation](https://arxiv.org/html/2304.05501v1) | 2023-04-13 | 从已探索地图抽取语义，让语言先验排序长程 frontier；2+1+2=5 | 标准完成 | 仅报告：不能替代建图、分割或低层控制 |
| [Rethinking Dense Retrieval's Few-Shot Ability](https://arxiv.org/html/2304.05845v1) | 2023-04-13 | 把 few-shot 重新定义为未见意图类，而非只减原类样本；2+2+2=6 | 标准完成 | 仅报告：数据制备与预训练接触无污染承诺 |
| [Diffusion models with location-scale noise](https://arxiv.org/html/2304.05907v1) | 2023-04-13 | 在同一位置–尺度协议下把非 Gaussian 噪声作为受限反证；2+1+2=5 | 标准完成 | 仅报告：样本质量比较不推出最优噪声分布 |
| [Boosted Prompt Ensembles for Large Language Models](https://arxiv.org/html/2304.05970v1) | 2023-04-13 | 多轮选择在前一组提示下难答的示例，不只对同模板采样；2+1+2=5 | 标准完成 | 仅报告：增量性能须按标注级别和推理预算比较 |
| [ImageReward: Learning and Evaluating Human Preferences for Text-to-Image Generation](https://arxiv.org/html/2304.05977v1) | 2023-04-13 | 按同一文本的图像排序拟合人偏好，将标注一致率与 judge 分开；2+2+2=6 | 标准完成 | 仅报告：有限标注人口的代理不替独立人评 |
| [Continual Diffusion: Continual Customization of Text-to-Image Diffusion with C-LoRA](https://arxiv.org/html/2304.06027v1) | 2023-04-13 | 对累计 LoRA delta 已改位置的再更新加罚，不等严格正交；2+2+2=6 | 标准完成 | 仅报告：有限顺序个性化中有遗忘反侧，未形成替代 Ch30 训练选择或 adapter 路由的稳定边界 |
| [RECLIP: Resource-efficient CLIP by Training with Small Images](https://arxiv.org/html/2304.06028v1) | 2023-04-13 | 先低分辨率吸收多数图文样本，后用高分辨率适配；2+2+2=6 | 标准完成 | 仅报告：TPU 费用和 held-out 质量边界不外推 |
| [Unicom: Universal and Compact Representation Learning for Image Retrieval](https://arxiv.org/html/2304.05884v1) | 2023-04-13 | 分别抽伪类与特征维度，控制伪类冲突和表示紧凑度；2+1+2=5 | 标准完成 | 仅报告：同训练数据不等同优化预算或端到端图库收益 |
| [Improving Diffusion Models for Scene Text Editing with Dual Encoders](https://arxiv.org/html/2304.05568v1) | 2023-04-13 | 把字形内容与样式参考分给两个 encoder 再进入扩散；2+1+2=5 | 标准完成 | 仅报告：编辑正确性、外观与 OCR 单独看 |
| [ChatGPT Beyond English: Towards a Comprehensive Evaluation of Large Language Models in Multilingual Learning](https://arxiv.org/html/2304.05613v1) | 2023-04-13 | 用同一模型反事实换指令语言，量出 prompt/任务交互；2+1+2=5 | 标准完成 | 仅报告：零样本与有监督、文本语种与提示语种不混算 |
| [Add option for saving checkpoint](https://github.com/zai-org/ChatGLM-6B/commit/5fb705cd5b7a467fccb1e8e3c5eaf84ccc50bca5) | 2023-04-13 | ChatGLM-6B 同族交付：区分只保存 prefix 训练权重和全参训练的整模权重保存路径；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 权重与恢复](../../../../books/part-04-training-system/35-checkpoint.md#为什么只保存-weights-不够)，不把部署导出当续训验证 |
| [DeepSpeed v0.9.0: DeepSpeed Chat](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.9.0) | 2023-04-13 | 具名 release 暴露同一 actor 在生成和更新阶段采用不同执行和驻留路径；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 跨 Phase 重排](../../../../books/part-04-training-system/36-distributed-training.md#从-phase-串行到依赖驱动的跨-phase-重排) 同设备阶段布局和转换成本；不新增重复机制 |
| [Decomposed Prompting: A Modular Approach for Solving Complex Tasks](https://arxiv.org/html/2210.02406v2) | 2023-04-13 | v1→v2 重要修订：增加开放域证据位置、普通数学读出及不同模型规模的对照；不重复评分 | 深入完成 | 仅报告：隔离 handler 支持度和答案抽取，不推一般 Agent 可靠性 |
| [Efficient Spatially Sparse Inference for Conditional GANs and Diffusion Models](https://arxiv.org/html/2211.02048v3) | 2023-04-13 | v2→v3 重要修订：稀疏缓存执行覆盖 attention 与 Stable Diffusion；不重复评分 | 深入完成 | 仅报告：固定文本、局部变化和缓存费用是边界 |

## 4. 证据与知识整合

### [Transfer Learning Across Heterogeneous Features For Efficient Tensor Program Generation](https://arxiv.org/html/2304.05430v1)

v1 §§3–4 / Tables 5–6：TVM v0.8dev0 将子图形状、算术、硬件特征一同给代价模型，源端记录采样后迁移；TenSet 的按 task、按 target 与 task 内划分不能互换。A100 按 target 配对排序准确率全量 0.8476、采样 0.844；GPU 数据 16G→9G，LightGBM 按 target 训练 4680→3637 秒。训练模型时长不是目标设备端调优全过程或生成程序性能，未证明未见架构直接可用。

### [Training Large Language Models Efficiently with Sparsity and Dataflow](https://arxiv.org/html/2304.05511v1)

v1 §§3–5 / Tables 1–3：稀疏阶段节省算术，随后 dense 阶段恢复表示；RDU 让 GEMM–activation–GEMM 的部分中间状态沿数据流留在片上，而逐 kernel 需要额外外存交换。Table 1 在 87.5% 稀疏的单链模型里，对表内 dense 基准，KBK 为 6.65×、DF 为 7.9×、理想值为 8×；估算外存带宽需求分别为 1057 和 119 GB/s，不是 A100 实测。作者整训 4.5× 比较稀疏 RDU 对稠密 A100，混合硬件、算法与训练日程。13B 零样本 RTE 55.60→53.07，LAMBADA PPL 6.47→6.13、accuracy 62.12→61.85，不是质量在每项等价。应按同目标质量、稀疏格式和实际带宽重测，不签部署净速。

### [L3MVN: Leveraging Large Language Models for Visual Target Navigation](https://arxiv.org/html/2304.05501v1)

v1 §§III–IV / Tables I–II：局部观察转语义地图后，语言先验基于周边标签评分 frontier，路线/动作另由导航模块执行。Table II 固定 Exp，HM3D 无／有 LLM success 0.518→0.542；0.490 是保留 LLM、改用 Near 的另一行，理想 GT segmentation 行 0.664，不作普遍上限。Gibson 的 0.388 SPL 仍低于 PONI 0.410。原文有与模拟传感空间近似匹配的单个 Jackal 实机设置，但不是模拟基准同人口的统计对照或部署安全验证。

### [Rethinking Dense Retrieval's Few-Shot Ability](https://arxiv.org/html/2304.05845v1)

v1 §§2–4 / Tables 1–2：按 base/novel intent 隔离训练与测试，逐类改 K 并单报 novel 与 all 的 R@10；同 BERT-base DPR 基线 novel K=0/5/20/100 为 62.0/65.2/68.2/73.8。分离同类样本泄漏不证明底模或扩增器未见语料；语料索引刷新和训练生成费仍需考虑。

### [Diffusion models with location-scale noise](https://arxiv.org/html/2304.05907v1)

v1 §§3–4 / Table 1：一般位置–尺度分布替换加噪族并保持相应反推，不能直接拿 DDIM 给任意噪声。CIFAR-10 100 反向步，线性 GDDIM t/Laplace/Gaussian 为 407.28/11.25/4.62 FID，余弦 Gaussian 4.40；普通 Gaussian DDIM 线性 3.53。时间栅格和 solver 同时影响，未给不同噪声相同调优最优性，负面结果限作者配置。

### [Boosted Prompt Ensembles for Large Language Models](https://arxiv.org/html/2304.05970v1)

v1 §§3–4 / Table 1、Appendix A：逐轮用现有 ensemble 的不确定性挑新提示例，再合并若干提示输出；不同于完全相同 prompt self-consistency。作者 Codex 多种子小训练组的 boosted 行 AQUA/GSM8K 为 61.7/83.3，无意义示例行单种子 54.7/79.7，不统一成因果显著性。训练例筛选、推理总样本、标注来源和调用预算都要计。

### [ImageReward: Learning and Evaluating Human Preferences for Text-to-Image Generation](https://arxiv.org/html/2304.05977v1)

v1 §§2–4 / Tables 1–2：同文本多图的人排偏好用作配对训练，单独评与研究者和标注者一致性。466 个测试 prompt/6,399 对上框内偏好准确率 65.14，BLIP 57.76；另一组 317 prompt 的 top-k 过滤另算，不是同一分母。[同项目 PyPI 0.9](https://pypi.org/pypi/image-reward/0.9/json)于 04-08 已有公开 wheel，当前事件仅采用论文的成对标注、偏好对照及条件，不重复记软件首发，也不推权重与 wheel 同时。训练和评审人口、评分器代价及水平差仍需记录；人机匹配不能替换末端人评或授权。

### [Continual Diffusion: Continual Customization of Text-to-Image Diffusion with C-LoRA](https://arxiv.org/html/2304.06027v1)

v1 §3 / Eq. 2–3，§4 Table 1：对 cross-attention K/V 的低秩 delta 用以往累计 delta 定逐元素惩罚，避免在以往改动点继续写入，不是数学正交或零遗忘。5 个任务 MMD/遗忘代理为 1.65/0.58，去 §3.3 的变体 2.60/0.29，仍有一个指标反退；数据、顺序、tokenization 与可折叠权重载入须同时锁定。

### [RECLIP: Resource-efficient CLIP by Training with Small Images](https://arxiv.org/html/2304.06028v1)

v1 §§3–4 / Tables 1–4：低分辨率扩大有效 pretrain 容量，后以较高分辨率微调。与作者复刻 CLIP 同 300k 步，RECLIP-80 7.5k vs 26.4k TPU-v3 等效 core-hours，Flickr30K I2T 91.0 vs 89.3；INet-Sketch 62.9 vs 64.5。实际面积、训练日程和平台是条件，不能用较低 GFLOPs 推统一下游加速，仍须把高分辨率阶段与回归计费。

### [Unicom: Universal and Compact Representation Learning for Image Retrieval](https://arxiv.org/html/2304.05884v1)

v1 §§3–4 / Tables 1–2：图像聚类产生伪类、每批采类别约束冲突，同时固定每次随机维度子集强化紧凑读出；不等训练中普通 dropout。B/16 同 LAION 数据，对 OPEN CLIP 平均图像检索 60.2→64.2，VehicleID large 63.7→58.7 反退。聚类、训练及图库重编码需付费；不以同数据推等算力或产品检索稳定。

### [Improving Diffusion Models for Scene Text Editing with Dual Encoders](https://arxiv.org/html/2304.05568v1)

v1 §§3–4 / Tables 1–2：字符内容码和参考字体/色彩的样式码分别约束同一扩散解码器；风格自由和条件风格分别评。自由编辑汇总 OCR 83.64，SD2-FT 48.79；自然度是相对作者方案的人票差，不能与 OCR 同单位相加。只能支持限定文字编辑，不证明字符语义、图像自然或任意样式的统一正确。

### [ChatGPT Beyond English: Towards a Comprehensive Evaluation of Large Language Models in Multilingual Learning](https://arxiv.org/html/2304.05613v1)

v1 §§3–4 / Table 2：同 ChatGPT 零样本令文本任务指令为英文或目标语，POS 17 语种平均为 84.5/79.8；法语 93.2→93.5、俄语 91.6→59.1，不存在一致优势。额外 XLM-R 的 79.3 为有监督对照，不能把模型劣优或语种资源量直接因果归给提示。保模型版本、输入人口、任务打分与翻译质量。

### [Add option for saving checkpoint](https://github.com/zai-org/ChatGLM-6B/commit/5fb705cd5b7a467fccb1e8e3c5eaf84ccc50bca5)

[05Z PushEvent](https://data.gharchive.org/2023-04-13-5.json.gz) `28383127237`（05:56:13Z，北京 13:56:13）为公开 THUDM/ChatGLM-6B 主支，实际提交成员含 `5fb705c`。对父版的[直接 patch](https://github.com/zai-org/ChatGLM-6B/commit/5fb705cd5b7a467fccb1e8e3c5eaf84ccc50bca5.patch)显示，原 `_save` 对普通 `save_pretrained` 路径一律从模型重读并过滤 `requires_grad`；新版以 `pre_seq_len` 决定何时保该过滤，非 prefix 路径将收到的 `state_dict` 交给模型正常保存。当天 [08Z Push](../_sources/daily-20230414/chatglm-public-push-three-events.jsonl.gz)又给整权重消费者加评测启动脚本、将 prefix loader 限为匹配命名空间。前者不是首次能手动载入全量模型，后者不承诺任意基座/形状，整模权重也不等 optimizer、RNG 和游标的可恢复训练事务。未运行 round-trip 或训练质量实验；只采配置、产物与消费者的归属纠正。

### [DeepSpeed v0.9.0: DeepSpeed Chat](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.9.0)

[确版 Hybrid Engine](https://github.com/deepspeedai/DeepSpeed/blob/v0.9.0/deepspeed/runtime/hybrid_engine.py) 中，`eval()` 只替换已适配模块的 forward，`train(mode=True)` 恢复；`generate()` 的分组参数物化需 ZeRO-3、固定驻留参数选项开启及推理 TP > 1，workspace 回收是独立选项。不说总权重完全零拷贝或 KV 跨更新有效。作者 [tag 博文 §4–5](https://github.com/deepspeedai/DeepSpeed/blob/v0.9.0/blogs/deepspeed-chat/README.md#4-deepspeed-hybrid-engine--unified-infrastructure-to-power-and-optimize-rlhf-training) 比较主要是第 3 阶段特定长度、GPU 与方案；图 5 的 OPT-1.3B actor/350M reward、8×A100-40GB 是阶段时间分账，不代表 SFT、reward 训练和 rollout 全链。需把 gather、临时缓冲、缓存清理、模式切换和失败时恢复纳入成本，不能采用统一倍率或生产质量。此处是当日 tag 交付，不把公开 PR 或八月论文改日。

### [Decomposed Prompting: A Modular Approach for Solving Complex Tasks](https://arxiv.org/html/2210.02406v2)

本窗 Replace；[v1](https://arxiv.org/html/2210.02406v1) 已有分解器和可替换子任务 handler。v2 附录 A–C/F 增开闭域评价：在普通数学题中把 CoT 后截取固定话术改成另一个答案提取 handler，Fig. 16 报 GSM8K/MultiArith 的 14–17 点收益；不能解释为底模推理本身更好，因为额外模型调用也改变 scoring 识别。Fig. 17 更小模型及 2048 token 缩短提示，弱模型接近零时分解退化；多跳检索、分解正确、答案抽取以及各 handler/重试和上下文预算须分别验收。

### [Efficient Spatially Sparse Inference for Conditional GANs and Diffusion Models](https://arxiv.org/html/2211.02048v3)

本窗 Replace；[v2](https://arxiv.org/html/2211.02048v2) 已有对局部编辑只重算活跃块、缓存其它块。v3 §3–4 / §5 和变更表新增 attention 支持及 Stable Diffusion 对照；需要复用原始图像特征、同文本与同层时钟，并把局部块转回注意序列接口。作者报 Stable Diffusion 最高 8.2× MACs 减少，仍需逐步存激活；修改文本即要重建缓存。大编辑、预计算和全步内存不继承单层 MAC 优势；缓存一致性及图像回归不允时保整图计算。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 未恢复同期来源只在可读同日原档、具名技术正文或可核公开事件到手后定点重开；保留项不用于正面证据、Books 或无遗漏断言。混元只在解除暂停后定点重开。Sedna v1 PDF 明示 2022.02 已刊，不把这天 arXiv 重发作首次。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立回执](../_sources/daily-20230414/FINAL_INDEPENDENT.md)复用 [Beauvoir 的准入复核](../_sources/daily-20230414/ADMISSION_INDEPENDENT.md)，核 480 项实际公告、16 家族、两项确版修订、DeepSpeed 确版 tag 和智谱三条公开原实体，并确认 Ch35、Ch36、Ch49 现正文的覆盖边界；没有实际 Books 写入。
