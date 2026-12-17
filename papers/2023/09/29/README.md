# Daily Research — 2023-09-29

**规范：** V3
**窗口：** 2023-09-28 ～ 2023-09-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:27:36+08:00

## 1. 结论

14 个材料家族的证据、Books 判断和独立复核已完成：PLaMo-13B、12 篇 arXiv v1 及 Qwen 同家族执行修订。BT-Adapter 区分没有视频指令微调与没有视频训练；Learning from SAM 区分区域先验与类别标签。FSQ、AdaDim 在 Ch23、Ch49 的实写均通过写后。Emu 只补证，Google-Extended 原记录隔离为窗外，不移动既有日期。原榜与部分机构日档仍有缺口。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,470 个条目转北京日期，09-25 两条到 10-03 DALL·E 3 系统卡夹住本窗；[产品发行说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)另记 09-27 Browse with Bing | 已检查 | 限 RSS、具名 Research 系统卡和产品原档，不外推全部同步渠道 |
| SRC-ANTHROPIC | [Anthropic 新闻目录](https://www.anthropic.com/news?subjects=alignment) 列 Bedrock 开放；[AWS 原发布](https://aws.amazon.com/blogs/aws/amazon-bedrock-is-now-generally-available-build-and-scale-generative-ai-applications-with-foundation-models/) 核 GA 模型、权限与区域 | 已检查 | 该事件改变分发，不等 Claude 新确版、新机制或可用区不限；不入候选 |
| SRC-GOOGLE-AI | [Google Research 9 月档](https://research.google/blog/2023/09/)、[DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/)的 09-23/10-02 夹窗，另核越窗的 Google-Extended 原公告与 DynIBaR/RGD 的较早成果 | 已检查 | 限列明的索引与具名材料；现行 crawler 文档不替 2023 合同 |
| SRC-META-AI | [Connect 公告与两篇机构材料](../_sources/daily-20230929/DISCOVERY.md#meta-同期公开证据与归期冲突)有窗内公开记录；Emu arXiv v1 在本窗，Long-Context arXiv v1 在后窗 | 受阻 | 已核具名路径；缺当日独立研究目录和历史修订档，不用美区日标推出先后 |
| SRC-QWEN | [原发布线](https://github.com/QwenLM/Qwen#news-and-updates)、Qwen main 两个固定差分与 VL master 空窗、三套 14B Hub 同构改动、VL-Chat 空窗；技术稿本窗后 | 已检查 | 限所列主线与制品；静态代码不证支路成功、速度或权重改变 |
| SRC-DEEPSEEK | [Research 官网](https://www.deepseek.com/en/)与根路径的本窗精确 CDX 空回包 | 受阻 | 需要对应日期的作者档或具名历史工件 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)与站点仓 master 有效 ref、当窗提交组空 | 受阻 | 需同期实际作者技术正文；仓分支不判断机构整体 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问 | 受阻 | 用户授权方可恢复 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)与 ChatGLM2 main 有效 ref、当窗提交组空 | 受阻 | 单仓项目切片不代机构，需同期作者原件 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)的 US API 2023 论文切片实取 11/11、无下一页，09-09 和 10-20 夹窗；技术博客切片为空 | 受阻 | 论文切片已核，仍缺可定日同期博客或具名原件；不作零发布断言 |
| SRC-BAIDU-ERNIE | [千帆 2023 年 9 月更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 定点看 09-28 | 已检查 | 平台接口条目不证明模型训练、执行/证据链或基础模型变化；限该分支 |
| SRC-XIAOMI-MIMO | [MiMo 发布线](https://github.com/XiaomiMiMo/MiMo#updates) 首发在 2025 | 不适用 | 只证 MiMo 系列，不外推机构历史 |
| SRC-MINIMAX | [Research Blog](https://www.minimax.io/blog)、中文入口与 Agent Tech Blog 的本窗精确 CDX 空回包 | 受阻 | 需同期技术原件或可核发布索引 |
| SRC-ARXIV | [原榜附近回放、登记标题层与确版时钟](../_sources/daily-20230929/DISCOVERY.md#arxiv)；两组补查查询实际得 4/0、无续页 | 受阻 | 可见近邻 09-28 对应区段 330 条；同期本栏正文和 New/Cross/Replacement 未恢复；有界补查不等全覆盖 |
| 表外：[PFN](https://www.preferred.jp/en/blog/tech/llm-plamo) | PLaMo 当日英文技术正文与原版模型仓文件、首批公开讨论 | 已检查 | 只查 PLaMo 具名发行，不把早期仓元数据当公开时刻 |
| 表外：[Mistral 7B Instruct](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1/commits/main) | 定点复查 Instruct 完整上传与 chat template 主线时钟 | 已检查 | 不重计 Mistral 基座；主线工件时间不是匿名可见时刻，不倒灌后发模板 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PLaMo-13B](https://www.preferred.jp/en/blog/tech/llm-plamo) | 2023-09-28 | 节点内 ZeRO 与参数 AllGather 量化用于同一次训练，保留显存/通信权衡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 下的非隔离案例，不把跨配置表当单机制证明 |
| [RAGAS v1](https://arxiv.org/html/2309.15217v1) | 2023-09-28 | 将回答对已交付证据的支持、对问题的相关性和上下文冗余拆开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)；旧框架的实现细节只保在报告 |
| [Finite Scalar Quantization v1](https://arxiv.org/html/2309.15505v1) | 2023-09-28 | 低维逐坐标有界取整，以笛卡尔积替代学习码本并保持离散 consumer；2 + 3 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#量化单位预测符号与实际码费)，非作者写后通过 |
| [AdaDim v1](https://arxiv.org/html/2309.15531v1) | 2023-09-28 | 用校准重建误差选择逐层的权重量化分组轴，隔离敏感列；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#格式字段与分组缩放必须有共同消费者)，非作者写后通过 |
| [JAM v1](https://arxiv.org/html/2309.15564v1) | 2023-09-28 | 双流交叉注意力对照参数平均/拼宽，分模态检验遗留能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：效果非等预算，未证单贡献或新的通用迁移边界 |
| [LLM Routing with Benchmark Datasets v1](https://arxiv.org/html/2309.15789v1) | 2023-09-28 | 用旧 benchmark 的可预测正确率与目标批输入估计选模型，不必把目标请求发给所有 LLM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：留任务对照，不升级为逐请求成本/SLO 路由 |
| [Low-rank Backpropagation for ViT v1](https://arxiv.org/html/2309.15275v1) | 2023-09-28 | 逼近输入和权重梯度的反传乘法，与冻结参数或保存低秩 activation 区分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30/36 的正反向和保存区分已承载基本判断；不加入特定视觉基函数配方 |
| [CAIT v1](https://arxiv.org/html/2309.15755v1) | 2023-09-28 | 按空间相邻位置合并 token，保持稠密栅格的消费者接口，并配合一致的通道剪裁；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已要求分验空间位置、通道预算和下游消费者；不新增特定双轴合并配方 |
| [Dynamic Prompt Learning v1](https://arxiv.org/html/2309.15664v1) | 2023-09-28 | 通过逐步调节对象条件减少图像编辑对背景与其他对象的外溢，分别评价目标及结构保持；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已区分采样条件、目标编辑和背景保真；不扩写局部反演配方 |
| [Out of Sight, Still in Mind v1](https://arxiv.org/html/2309.15278v1) | 2023-09-28 | 为曾观测但暂不可见对象保显式预测状态，重现时用同一 ID 的观测校正；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有 Ch25 已区分预测与观测校正；局部跟踪/具身设计不成通用部署合同 |
| [WavLabLM v1](https://arxiv.org/html/2309.15317v1) | 2023-09-28 | 先用大规模非均衡语音，再在较平衡的子集继续自监督训练，并观察头尾语种的反向变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch27](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)已有数据配比改变任务权重的原则，这组证据不建立通用训练日程 |
| [Qwen-14B 数值与兼容修订](https://huggingface.co/Qwen/Qwen-14B-Chat/commit/11d7120978ce36eac42461ffb0cf7144be29b4aa) | 2023-09-28 | 重要修订，不重复评分：普通 attention 的显式 FP32 softmax 改为可选，主线另撤单卡 QLoRA 示例 | 深入完成 | 仅报告：精确历史执行版本差分，不能从静态代码定义设备兼容或所有单卡训练能力 |
| [BT-Adapter v1](https://arxiv.org/html/2309.15785v1) | 2023-09-28 | 保留冻结图像编码器，通过另训时序分支复用其图文接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分开视觉表示、时序与下游消费者；这组对照不足以保证跨底座复用 |
| [Learning from SAM v1](https://arxiv.org/pdf/2309.15562v1#page=4) | 2023-09-28 | 让未标注目标域的区域先验约束特征，类别监督仍来自合成数据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对象姿态人口和校准路径有限，不用分割先验替代实际类别/定位标签 |

## 4. 证据与知识整合

### [PLaMo-13B](https://www.preferred.jp/en/blog/tech/llm-plamo)

作者把准备/调试的 MN-2 与 ABCI 正式训练区分，采用纯数据并行，把 ZeRO stage-3 新增参数聚合限制在节点内高速互联，交换代价降低但每卡分片内存增加。作者示例的单层通信量是半精度 1,280 MB AllReduce（TP、8,192 token/GPU）对 600 MB AllGather（节点内 ZeRO），不是统一部署结论；参数 AllGather 量化后 payload 约四分之一，通信时间接近四分之一是 MN-2 局部 profiling，不是整步。Table 3 的 41.0% 是 480 张 A100 40GB、长度 4,096 的作者报告，不能归因给单项。Table 1 两个语言并非普遍胜出；例如同一 Japanese StableLM Alpha 7B 的 JCommonsenseQA 在换 prompt 后 27.7→75.9，PLaMo 为 53.4。模型 pin 和可见性证据见来源记录。

### [RAGAS v1](https://arxiv.org/html/2309.15217v1)

§3：faithfulness 是已交付上下文支持的答句声明数除以提取出的声明数；answer relevance 是由答案反向生成问题并与原问题取平均语义相似度；context relevance 是被判为相关的句数除以交付句数，不是金标召回率、充分性或世界事实。§4 的 WikiEval 从 50 篇 Wikipedia 页面生成问题，两位人审；Table 1 的 0.95/0.78/0.70 是与人对两选项偏好的配对一致率，不是 RAG 服务正确率。未验证迁移到不同 judge、文体或证据长度。Ch76 已分离交付、实际使用、支持与充分性；别用这三个 v1 指标替任何一项签生产质量，也不从当前库倒读 v1。

### [Finite Scalar Quantization v1](https://arxiv.org/html/2309.15505v1)

§3：编码器投到少量坐标，每坐标有界并取整；`∏ L_i` 个组合可编成离散索引，不需训练向量码表、commitment loss 和死码重置；取整用 STE，并非精确梯度。Fig. 4 的 MaskGIT 对照测得 VQ/FSQ 使用率 81%/100%、采样 FID 4.509/4.534，CFG 分别 0.1/0.2，不是只改单一变量。Fig. 3d 的潜码压缩反侧支持分验实际码流。Ch23 已在 MGVQ 之前补逐轴量化、组合索引及三路回归；不取代原 VQ。

### [AdaDim v1](https://arxiv.org/html/2309.15531v1)

§3.2–3.3：写 `y=Wx`，激活 outlier `x_j` 同时影响 `W` 第 `j` 列对各输出的贡献。常用同一输出行跨输入坐标分组时，这组敏感权重落在多个量化组；也可固定输入坐标、跨输出分组，使组的共享尺度不把该敏感列与其他输入列混放。用校准激活测层重建误差比较两轴，不全模型强制转换。Fig. 6 最高 6× 是 RTN 重建误差减少，Fig. 5 MMLU 并无一致同幅收益；不批准 runtime 提速、旧 packing 的无损转置或通用混轴 kernel。与 Ch49 SpQt 的物理跳列相邻但不重复：此法不要求跳列，首要决策是离线误差与实际 consumer 可用性。

### [JAM v1](https://arxiv.org/html/2309.15564v1)

§2 比较参数平均、按宽度并接、保两流并间歇做双向 cross-attention；后者可分别保父模型表示并交换中间信息，同时付两路与交互。Tables 1–2 的 JAM-Cross 19B 对 LLM-4k 7B 的 PIQA/ARC-C 为 75.4/41.6 对 76.7/45.9；JAM-Uniform 7B 则为 62.4/28.5。相同 tokenizer 的 MS-COCO PPL 是 Cross 147.6 对 CM3leon 7B 的 149.0，既非等参数也非图像人工偏好。需同参数/训练预算与图文两侧分评才可把保留或提升分配给交互机制。

### [LLM Routing with Benchmark Datasets v1](https://arxiv.org/html/2309.15789v1)

§3–4 利用既有 benchmark 对候选模型训练小正确率预测器，并估计这些预测器在目标任务的可靠度，再对批输入选单个生成模型；不同于在测试期先让每个模型均完成生成。Table 1 HELM 是 29 次留一任务、18 个候选；`S3` 平均准确率 0.694，固定 BMA 0.688，事后 oracle 0.773。所选平均 49.8B 对 70B，只是参数代理，未计算预估器训练、在线分类、模型驻留、硬件延迟与单 query 尾部成本。目标任务群漂移或样本不足时，回退已验证固定模型，并另验质量和费用。

### [Low-rank Backpropagation for ViT v1](https://arxiv.org/html/2309.15275v1)

§3 Fig. 2 沿空间 token 维选 WHT 子基，把反传矩阵乘移到低维并在需要时反投影；原 forward 不变，但输入梯度和权重梯度都是近似，不是只删某条参数梯度，也不是精确重算。§4 的 ViT/EfficientFormer 视觉分类对照取决于空间谱、任务和 rank。FLOPs 要加正反投影，Appendix B 是特定形状的计算核延迟，不能签全训练提速、LLM 迁移或同精度等价。方向丢失或实际收益不合时保精确反传；不与 LoRA-FA 重复记账。

### [CAIT v1](https://arxiv.org/html/2309.15755v1)

§III–IV 先用横／竖相邻 token 合并来维持规整的稠密空间表示，再统一剪裁相应 attention 通道。对只取图级标签的消费者，任意稀疏丢位未必有问题；像素级分割 decoder 另需相容的空间接口，回填空位也不能还原被删除信息。Table VIII 在单 RTX 3090、batch 32 的 ADE20k 上，Semantic FPN 的 CAIT 对 DeiT-Small 为 44.5 vs 44.3 mIoU，整体 1.31×（encoder 1.52×）；Mask2Former 的 CAIT 对仅 ATME 的 mIoU 反而为 47.2 vs 47.6。保空间结构不证明保全部细节、任意 decoder 或 batch 1 低延迟，部署需同时验吞吐和边界质量。

### [Dynamic Prompt Learning v1](https://arxiv.org/html/2309.15664v1)

§3–4 在固定扩散底座上按去噪时刻调节对象词的条件表示，分别约束读到其它对象和背景的注意力；检验的是可控编辑而非真实物体关系。§4.2 Table 1 在共享 P2P 的 NTI 对照下，两组各 20 张目标场景的 Structure Dist 是 0.0800→0.0312 与 0.0191→0.0163；20 名评价者、60 对编辑的 87.2% 是“哪个更符合编辑意图”的强制偏好，不等背景像素保持率。注意力图粗分辨率、自动分区与反演会引入误差；要保护背景时分验目标生效、非目标保全和真实总开销，不从结构代理推任意对象或细纹理都可控。

**非新增：Emu v1。** [§4.2 Fig. 6](https://arxiv.org/html/2309.15807v1#S4.SS2) 把同基座两个人口拆开：PartiPrompts/OUI 的视觉偏好是 82.9%/91.2%，文本跟随偏好是 36.7%/47.9%，均有原模型获选和平局；Table 2 对 SDXL 是另一基线。§3.3 的 2,000 是经过自动和人工筛选后再标注的数据，不是总采集成本。机构公告有窗内时间戳，机构正文有窗内可见证据，均不足以排除更早公开；不据此改已有候选日期。Long-Context 的机构摘要和随后 arXiv 首版也分开看，不重计同一机制。

### [Out of Sight, Still in Mind v1](https://arxiv.org/html/2309.15278v1)

§III–IV：两条路径分别在点云空间补上先前观察按预测位姿变换后的物件（DOOM），或只补动作模型预测后的同 ID latent（LOOM）；跟踪器认回同 ID 才以真实观测取代预测内容，新物件另建身份。点云重放依赖姿态、形状和跟踪误差，latent 依赖状态是否仍足够供关系判别；两者都不能把预测称为新观测。Table II 的真机按对象数两者均 19/20，按干扰动作是 14/15 和 13/15；作者未在真机重跑 §IV-B 的隐式 baseline，不能把仿真对照或旧方法的能力限制写作真机同条件实测差额。保持观测校正优先，不推断场景外鲁棒或安全。

### [WavLabLM v1](https://arxiv.org/html/2309.15317v1)

[§3.2–3.3、§5–6/Tables 3–5](https://arxiv.org/html/2309.15317v1#S3.SS3)：采用 HuBERT 架构及掩码聚类预测，叠加 WavLM 联合去噪，把多语言聚类目标和阶段配比分开。MK 在偏置明显的 40k 小时上训练；MS 以 MK 为起点，再用 FLEURS/BABEL 约 2k 小时子集续训，不等于从头均衡采样。冻结特征编码器、训练任务读出时，10 分钟轨道的综合分 845→908；Table 5 中 Mixtec 的 CER 67.4→66.6、英语却 38.5→39.7。新增续训本身也付费（T4 6.4k→6.5k GPU-hours），不把对照全部归因于语种配比，或从同一总体得分批准各语种、自由生成和端到端效率。固定配比仍可作为回退；换配比时分验新增支持与原语种回归。

### [Qwen-14B 数值与兼容修订](https://huggingface.co/Qwen/Qwen-14B-Chat/commit/11d7120978ce36eac42461ffb0cf7144be29b4aa)

三仓固定 `modeling_qwen.py` 同哈希。对照 [14B-Chat 直接父版 `091b76e`](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/091b76e8628795aea72147700342c1a9c0c3914d/modeling_qwen.py)，普通 attention 由无条件显式转 FP32 改为可选：[固定配置](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/11d7120978ce36eac42461ffb0cf7144be29b4aa/configuration_qwen.py)的 `softmax_in_fp32` 默认 `False`，为真时才显式转 FP32，结果仍回 query dtype。这不是整个 attention 升精度，实际误差和内核计算精度未实跑。扩展加载、FlashAttention guard 和解填充差分均在前窗父辈，非本窗新增。文本主线另删单卡 QLoRA 示例，只证明示例撤下，不证明单卡算法不可行或训练器移除。父版及权重首发不重计。

### [BT-Adapter v1](https://arxiv.org/html/2309.15785v1)

§3.1–3.3 保留冻结 CLIP 的空间表示，另在 WebVid-2M 上训练时序分支；视频指令零样本不等于没用视频做预训练。Tables 3–4 中，作者的零样本分支在 GPT 评价的时间理解项为 2.13（VideoChatGPT 1.98），正确性项却为 2.16（对照 2.40）；ActivityNet-QA 中自家零样本与视频指令微调的准确率为 46.1 和 45.7，两者并非同一监督条件。分支复用的前提是兼容的 CLIP 表示及消费者，不能把时间理解单项当成全面胜出或免数据迁移。

### [Learning from SAM v1](https://arxiv.org/pdf/2309.15562v1#page=4)

§III-D/E 在没有目标域类别标签时，将 SAM 产生的可重叠区域作为目标图像特征的区域约束，让合成域继续提供类别监督；区域本身不是对象类别。Table I 的 synthetic-only 对完整配置：YCB mIoU 从 0.807 到 0.853、HomebrewedDB 从 0.748 到 0.787，后者仍低于用真实标签的 0.883。训练预算见该表脚注，不能把差值全归给区域约束，也不能拿分割代理证明姿态精度、真实端到端可用性或标签不再需要。

## 5. 缺口与下一步

- **本窗终态保留项**：09-28 CS 三栏及条目序号只在取得同期快照或足以重建 New/Cross/Replacement 的原始发行数据时重开；09-30 回放仅证导航区段。机构原件与制品时钟按 §2 的同期目录、确版或来源记录重开；混元只按用户授权恢复。
- **本窗终态保留项**：[CogEval `2309.15129v1`](../_sources/daily-20230929/DISCOVERY.md#cogeval-定点恢复) 公告上下界跨北京日；DOI 更新、仓库提交、微软月标和会议收录都不给初稿公开时钟，两个 OpenReview API 未恢复历史可见字段。只有同期公告、当时公开版可见记录或带时间的作者全文快照才重开。以上不用于正面证据，不进入 Books，不支持无遗漏断言。
- **窗外记录（不重跑相邻日）**：[Google-Extended](https://blog.google/innovation-and-ai/products/an-update-on-web-publisher-controls/) 原候选表日期 `2023-09-28` 保存在[发现记录](../_sources/daily-20230929/DISCOVERY.md)。官方时间戳为 `2023-09-28T19:00Z`，北京已是 09-29，不计入本窗，也不用于此日 Books 或来源正面证据。原观察仍限用途偏好与抓取允许不同，不支持历史语料已删或权限自动改变。

## 6. 复核

Archimedes 非作者定点独立核八篇 v1 的当窗日期、关键对照和处置，WavLabLM 的骨干与目标归因已收窄；复查 Qwen、Mistral 固定制品和原榜导航范围。FSQ、AdaDim 通过写前；Ch23 实际新段与 MGVQ 前后文写后通过，Ch49 仅需复点已修正的校准和 7B 对照。抽核多机器人、边云车牌、VideoAdviser 与 ACTOR；Learning from SAM 因确版区域约束及合成标签对照重新准入。此回执不代签整日。

复核者：Archimedes（其作者侧补查由主线程交叉核）

Archimedes 回读 Ch49 模型与校准条件修订，确认与表 1 和相邻上下文相符；复核 14 项实际数量、SAM 对照、FSQ 图号、WavLabLM 归因和 Google 窗外隔离。主线程独立重跑原两组题名查询得 4/0、无下一页；复取 BT-Adapter 和 CogEval DOI 字段并按排期重算归属，复点 BT-Adapter 的确版正反对照、Meta 公告时钟和归档正文边界。登记切片不签原榜完整，§5 外部缺件不挡已处理范围的验收。

结论：通过
