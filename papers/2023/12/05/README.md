# Daily Research — 2023-12-05

**规范：** V3
**窗口：** 2023-12-04 ～ 2023-12-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:26:08+08:00

## 1. 结论

已恢复当窗同期 arXiv 日榜。首批与补扫有 23 项新稿及 2 项防御评价，另有 6 项论文修订和 2 项机构纠错，共 33 个材料家族，均已审阅并经独立复核；STIP 已取前窗同稿正文，不重计。新增证据区分辅助监督与聚合、局部模块与整系统人评或线上收益、有限诊断与普遍假设。Books 已有覆盖 7 项、仅报告 26 项，未改书。机构历史入口的保留条件见 §5，不以本日报证明无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [历史索引回放及官 RSS](../_sources/daily-20231205/INSTITUTIONS.md#历史入口续查与停点)：最早可用 Research 重放已在窗后；RSS 邻近 11-29 / 12-13 | 受阻 | 缺同期研究档或确日具名原文，不由 RSS 判零 |
| SRC-ANTHROPIC | [旧 Research CDX 与现专题入口](../_sources/daily-20231205/INSTITUTIONS.md#历史入口续查与停点)，核 Claude 2.1（11-21）及长上下文提示（12-06） | 受阻 | 缺同期可枚举 Research 或当期具名正文 |
| SRC-GOOGLE-AI | [当月 Blog](https://research.google/blog/2023/12/) 两个本日标签均非主题；[Small Batch DRL](https://deepmind.google/research/publications/82494/) 已证前窗核心稿，门户不当日档 | 已检查 | 限可见官方入口；后续确版缺口见 OpenReview |
| SRC-META-AI | [独立复取两份旧 Research](../_sources/daily-20231205/COVERAGE_SAMPLING.md)：08:40:08Z／13:59:14Z 均 200，各 42 个锚且无新增具名链接；另查工程档及 [AI Alliance 原公告](https://ai.meta.com/blog/ai-alliance/) | 已检查 | 晚次恢复后仍非逐日发表档；公告不构成已发布标准 |
| SRC-QWEN | [官文、4 个具名模型历史/两对树](../_sources/daily-20231205/INSTITUTIONS.md#qwen-同族掩码实现差分)：1.8B 与 72B-Chat 同一掩码修正，权重 oid 不变，差分已独核 | 受阻 | 已采该具名修订；旧 1.8B-Chat 史 401 与同期总档单独隔离 |
| SRC-DEEPSEEK | [两仓精确日切与 #14 计分差分](../_sources/daily-20231205/INSTITUTIONS.md)：核原试卷，差分已独核，Ch66 已有计分合同覆盖 | 受阻 | 已采同一表的纠错；机构同期目录和逐题同协议证据另隔离 |
| SRC-MOONSHOT | [旧 Kimi CDX，平台日志、两具名仓日切](../_sources/daily-20231205/INSTITUTIONS.md#历史入口续查与停点) | 受阻 | 缺同期技术公告或具名制品版史，不以空分支代机构覆盖 |
| SRC-TENCENT-HUNYUAN | 既有暂停，不访问 | 受阻 | 仅授权后重开 |
| SRC-ZAI | [旧 Research CDX、现发布说明，三具名模型制品史](../_sources/daily-20231205/INSTITUTIONS.md#历史入口续查与停点)；CogVLM 去 Triton 依赖窗后 | 受阻 | 缺同期 Research 或具日的独立机制原件 |
| SRC-BYTEDANCE-SEED | [2023 接口双 locale 实返](../_sources/daily-20231205/COVERAGE_SAMPLING.md)：US 11/12，CN 声称 12 但缺 `sub_article_list`；[PixelLM](../_sources/daily-20231205/INSTITUTIONS.md) 目录 12-04，arXiv New #53 实在 12-06 BJT | 受阻 | 缺未返回对象/同期 CN 博客或当窗确日作者正文，不用目录当公开或认零 |
| SRC-BAIDU-ERNIE | [千帆月日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)11-30 / 12-07 夹窗，加旧博客 CDX 和 develop 日切 | 受阻 | 仅限平台表与具名入口；缺同期研究档或具名机制原件 |
| SRC-XIAOMI-MIMO | [小米正式披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)命名产品线首发于 2025-04 | 不适用 | 不覆盖小米其它研究 |
| SRC-MINIMAX | [中文 API 第 9 页实际结束于 2024-10-23，英文旧入口 CDX](../_sources/daily-20231205/INSTITUTIONS.md#历史入口续查与停点) | 受阻 | 缺旧 abab 同期技术说明或具名制品履历 |
| SRC-ARXIV | [两个同期快照与 New/Cross 补扫至 #410](../_sources/daily-20231205/DISCOVERY.md)；[Replace 补检至 #613](../_sources/daily-20231205/REVISION_DISCOVERY.md) | 已检查 | 补扫七项均属 New，[最终证据已独核](../_sources/daily-20231205/COVERAGE_SAMPLING.md#七项最终正文核对)；覆盖限定实际主题入口，不是 613 条逐篇全文 |
| SRC-OPENREVIEW | Small Batch DRL 具名触发：API 403；[会议官方 PDF 与前窗 arXiv v1 实际差分](../_sources/daily-20231205/INSTITUTIONS.md#small-batch-drl-正式版替代原件)无可采新增 | 受阻 | OpenReview 历史原件未读；仅具时点并有实质差额的另一确版才重开 |

## 3. 候选与判断

首批及补扫分别有[独立准入校准](../_sources/daily-20231205/CALIBRATION.md)和[补扫校准](../_sources/daily-20231205/CALIBRATION_SECOND.md)。补扫七项使用同期原榜上的精确 v1，不按后续版提交日归档。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AMED-Solver v1](https://arxiv.org/html/2312.00094v1) | 2023-12-04 | 以受测轨迹平均方向改变极少求值时的步进选择；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 网格轴](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#预测分布采样网格和随机状态是三种扩展) |
| [DREAM v1](https://arxiv.org/html/2312.00210v1) | 2023-12-04 | 在条件扩散训练中同时修正 noisy 输入与目标，分开失真和感知；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 训练状态与反向核](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核与训练状态分别约束哪些误差) |
| [LinguaLinked v1](https://arxiv.org/html/2312.00388v1) | 2023-12-04 | 异构设备按图依赖、链路和负载放置及重排；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 异构放置](../../../../books/part-05-inference-system/56-inference-scheduling.md#heterogeneous-offload-必须同时预算-preemption-与-state-transfer) |
| [SPEC v1](https://arxiv.org/html/2312.00081v1) | 2023-12-04 | 用受控图文对应把属性辨别与类别识别分验；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 双方向与局部属性](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者) |
| [CoLLiE v1](https://arxiv.org/html/2312.00407v1) | 2023-12-04 | 同一训练栈中分辨状态内存、通信与调优收益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DEEPSPEED` [Ch41 配置审查](../../../../books/part-04-training-system/41-deepspeed.md#一个配置审查表) |
| [Merlin v1](https://arxiv.org/html/2312.00589v1) | 2023-12-04 | 用对象轨迹分开视觉跟踪与后续预测问答；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 预测通道](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#在谈-state-之前先声明预测-channel) |
| [SPOT v1](https://arxiv.org/html/2312.00648v1) | 2023-12-04 | 用解码注意力作伪监督，同时控制局部 patch 顺序捷径；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GIFT v1](https://arxiv.org/html/2312.00700v1) | 2023-12-04 | 以被冻结的基座权重生成适配参数，非输入动态路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SeaLLMs v1](https://arxiv.org/html/2312.00738v1) | 2023-12-04 | 用共同分母测低资源语种的词表成本，不代任务质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 多语言成本和质量分验](../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平) |
| [StableKeypoints v1](https://arxiv.org/html/2312.00065v1) | 2023-12-04 | 让预训扩散的可读关键点同时满足空间定位和变换等变；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [HiFi Tuner v1](https://arxiv.org/html/2312.00079v1) | 2023-12-04 | 将主体嵌入训练与采样时参考轨迹注入分开，核主体/文本的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BAM-DETR v1](https://arxiv.org/html/2312.00083v1) | 2023-12-04 | 用内部锚和两端距离解耦时间区间定位；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [A Video is Worth 10,000 Words v1](https://arxiv.org/html/2312.00115v1) | 2023-12-04 | 文本先分粒度再采样训练，分别测短、长和局部视频查询；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Super Images PRVR v1](https://arxiv.org/html/2312.00414v1) | 2023-12-04 | 用多帧拼图保时间采样密度，以单帧空间分辨率换视觉前向；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VideoBooth v1](https://arxiv.org/html/2312.00777v1) | 2023-12-04 | 区分全局外观输入与由首帧传播的多尺度图像细节；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ViP-LLaVA v1](https://arxiv.org/html/2312.00784v1) | 2023-12-04 | 将区域指定改为图像内标记，并检验与坐标接口的任务反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LEAP v1](https://arxiv.org/html/2312.00055v1) | 2023-12-04 | 把视频中的条件与子动作制成辅助监督，分开辅助目标和时序聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DPLNet v1](https://arxiv.org/html/2312.00360v1) | 2023-12-04 | 冻结 RGB 主干时分开阶段输入融合、注意力查询适配与 decoder 成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Dancing with Images v1](https://arxiv.org/html/2312.00362v1) | 2023-12-04 | 分开静态与动态合成数据预算，保留不同蒸馏器的反向结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ERR v1](https://arxiv.org/html/2312.00372v1) | 2023-12-04 | 将当前事件单独编码进查询，并分开模块消融与在线整链验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LightCLIP v1](https://arxiv.org/html/2312.00674v1) | 2023-12-04 | 用多粒度训练目标增强轻量双塔，不强迫推理时逐 token 交互；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Adversarial Score Distillation v1](https://arxiv.org/html/2312.00739v1) | 2023-12-04 | 用可训练对照分支替代固定噪声近似，保留质量代理与优化成本反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PK-NCLI v1](https://arxiv.org/html/2312.00774v1) | 2023-12-04 | 对多来源上下文作长度归一的词级匹配，分别监督知识和 persona 选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Elijah v1](https://arxiv.org/html/2312.00050v1) | 2023-12-04 | 在校准误报的防御读出中区分检出率和部署资格；2 + 1 + 2 = 5 | 深入完成 | 仅报告 |
| [Mark My Words v1](https://arxiv.org/html/2312.00273v1) | 2023-12-04 | 同时约束质量代理和名义误报，再比较水印检出长度；2 + 1 + 2 = 5 | 深入完成 | 仅报告 |
| [RAFT v4](https://arxiv.org/html/2304.06767v4) | 2023-12-04 | #473 重要修订：同一留出题增加模型判者与人评的分列读数；不重复评分 | 深入完成 | 仅报告 |
| [QuantEase v2](https://arxiv.org/html/2309.01885v2) | 2023-12-04 | #537 重要修订：同校准输入新增层切片的重构误差代理对照；不重复评分 | 深入完成 | 仅报告 |
| [LLM Runtime Dissection v2](https://arxiv.org/html/2311.03687v2) | 2023-12-04 | #573 重要修订（纠错）：补正序列 token 计数与运行设置披露，公布的 BS=1 排序翻转；不重复评分 | 深入完成 | 仅报告 |
| [EENet v2](https://arxiv.org/html/2301.07099v2) | 2023-12-04 | #446 重要修订：新增 Cityscapes 平均预算对照和按退出点计费；不重复评分 | 深入完成 | 仅报告 |
| [RLAIF v2](https://arxiv.org/html/2309.00267v2) | 2023-12-04 | #534 重要修订：加入不拟合单独奖励模型的直接评分路径和配对人评；不重复评分 | 深入完成 | 仅报告 |
| [HyperAttention v3](https://arxiv.org/html/2310.05869v3) | 2023-12-04 | #554 重要修订：新增列范数假设的有限诊断，区分视觉定长与因果删列；不重复评分 | 深入完成 | 仅报告 |
| [DeepSeek-LLM #14](https://github.com/deepseek-ai/DeepSeek-LLM/pull/14.diff) | 2023-12-04 | 重要修订（纠错）：文本化数学试卷改计分与公布表读数，不是新模型；不重复评分 | 深入完成 | 仅报告 |
| [Qwen 掩码兼容修订](https://huggingface.co/Qwen/Qwen-1_8B/commit/b259dc7cff19) | 2023-12-04 | 重要修订（纠错）：Torch 2 SDPA 用非原地写避免修改展开掩码，同族两仓只计一次；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

[作者证据](../_sources/daily-20231205/EVIDENCE.md)与[首批前四项](../_sources/daily-20231205/EVIDENCE_REVIEW_FIRST.md)、[后五项](../_sources/daily-20231205/EVIDENCE_REVIEW_SECOND.md)、[新增七项与两项防御评价](../_sources/daily-20231205/EVIDENCE_REVIEW_THIRD.md)的独立回执限定原件、对照及 Books 落点。同期 New 栏证明 arXiv 事件日期，不替代全文证据或站外首发检查。

### [AMED-Solver v1](https://arxiv.org/html/2312.00094v1)

§§3.1–3.5、Alg. 1–2、Table 2(a)/4：固定去噪器的状态和时间传给小网络，决定何处再评估、近似区间平均方向；插件可接既有 solver，另付较密 teacher 和浅网络训练。同为 CIFAR-10 无条件生成的 5 NFE，iPNDM 13.59、接插件 7.14 FID；9 NFE 独立 AMED 3.59 则不及 iPNDM 3.17。只保低预算及配套协议下的对照。PCA 近二维不是普遍零截断误差，NFE 也不是实际延迟；Ch24 已分固定网格、实际状态和训练/执行，不改书。

### [DREAM v1](https://arxiv.org/html/2312.00210v1)

§§3.2–3.3、Alg. 3、Table 1/附录 5：第一遍停梯度形成当前预测残差；同一残差份额写进 noisy 输入和噪声目标，再训练第二遍。DIV2K/SR3 的 T1 从 DRM `p=0` 到 `p=1` 为 PSNR 28.67→28.10、LPIPS 0.189→0.121；前者并非未修正基线，也不把感知与失真合并。训练额外前向和推理预算分别计，不能外推通用净提速。Ch24 的训练状态/反向核边界足以承载此差异。

### [LinguaLinked v1](https://arxiv.org/html/2312.00388v1)

§§3.2–3.4、§4/Fig. 4(a)、§5：段分配绑定设备画像、顺序及残差依赖和链路；重排还要迁移段、改变通信与驻留。1.61× 只比较相同三台 Android CPU 设备（2×Pixel 7 Pro + Cubot X30）的 int8 BLOOM-3B 分配策略，不并入四机 full-precision、线程或再均衡结果。短测不消除热衰减、续航约束，不作隐私、尾延迟或生产容量保证。Ch56 已覆盖异构分段依赖、链路、状态和退路。

### [SPEC v1](https://arxiv.org/html/2312.00081v1)

§§3.1–3.3、§4/Table 2、§5.2：图到文、文到图各固定查询并在同簇匹配。CLIP 的相对大小文到图 33.4%、随机 33.3%，94.9% 则是类别识别另一列，不能相减求同分母降幅。作者做了受控合成与筛检，不能证自然图无偏或失误内部因果。Ch23 已覆盖双方向与局部属性分验，仅留该受限反例于日报。

### [CoLLiE v1](https://arxiv.org/html/2312.00407v1)

§3.1、§4/Figs. 3–4、T1：TP/PP 需要模型结构适配，不是同接口的透明开关。真实峰值还受激活和通信 buffer 影响；相对 HF+ZeRO-3，A100/NVLink 比较同时换 FlashAttention，RTX3090/PCIe 也不是平行策略的逐因素消融。LLaMA-65B LoRA 和 AdaLomo 五项均值同为 56.9，但 GSM 和 AlpacaFarm 的分项排序不同。保留配置/任务差额；[Ch41 配置审查](../../../../books/part-04-training-system/41-deepspeed.md#一个配置审查表)已把峰值、实际 token、通信映射和运行证据分开，不把库结果写成统一倍率。

### [Merlin v1](https://arxiv.org/html/2312.00589v1)

§§3.2–3.3、§4.5/T5：轨迹预训练学习位置与状态，FIT 在问答前输出预测轨迹。固定 ITP/FPT/ITD 的比较中，加 FIT 后 GOT10K AO 都为 51.4，future-reasoning dev 为 61.2→64.4；不能把「轨迹显示」视为唯一原因，也不把其它配置的空跟踪栏写成零。它没有能选择动作并再预测结果的受控接口；[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#在谈-state-之前先声明预测-channel)已明确这些预测通道不等价。

### [SPOT v1](https://arxiv.org/html/2312.00648v1)

§3/T1、§4/T2–4：decoder 掩码监督第二阶段，改变 patch 顺序使 AR 重建不能总依赖同一局部历史。COCO T1 在 `50+50` epoch、同样有 self-training、均无测试集成的 (e→f)，加序列排列使 decoder mBO_i 30.1→34.7、FG-ARI 22.5→36.6；只做 self-training 时 encoder 与 decoder 可逆向。多排列测试额外付前向，分割改善也不证持久对象身份或实际下游读取。保 COCO 受控设定，不将它写成通用 slot 训练规则。

### [GIFT v1](https://arxiv.org/html/2312.00700v1)

§§3.2–3.3、§4/T1–2：权重生成器读冻结的既有投影参数，而非请求输入。ImageNet-21k 预训 ViT-B/16 的 VTAB-1k 上，GIFT Dim=48 均值 72.1，同投影 LoRA 的 Rank 4/48 是 70.8/61.1；不能把 Dim 与 Rank 当等预算。较弱预训下 GIFT 69.7、TOAST 69.6，且结果限视觉分类。日报保差异最大的输入条件与反侧，没有足够同预算或 LLM 证据扩成通用适配段。

### [SeaLLMs v1](https://arxiv.org/html/2312.00738v1)

§2.2/T1、§4.3/T2：从多语言词表取词片、裁剪后增加 16,512 token；论文泰文编码 `4.29→1.57` 用同义英文的 ChatGPT token 数作共同分母，不是吞吐加速。继续训练、数据、对齐与语种覆盖均共变，不把考试和翻译分数归给扩表。[Ch11](../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平)已规定语言、领域与成本切片及独立质量验收，不增加量化通用承诺。

### [StableKeypoints v1](https://arxiv.org/html/2312.00065v1)

§§3.1–3.3、§4.1 评测协议、§4.3/T4：冻结扩散模型，以可优化文本嵌入读交叉注意力位置；空间集中与几何变换后还原的一致性是不同训练条件。CUB-all 的归一化距离全法 5.4、无测试集成 5.6、去等变损失 22.2；前两者差额伴随测试端多次编码。用无偏置线性回归将发现的关键点对齐人工标注再评测，不能把无标注学习扩成不需要读出监督或原图几何真值。仅留预训练注意力在此读取合同下可作位置线索的对照。

### [HiFi Tuner v1](https://arxiv.org/html/2312.00079v1)

§§3.2–3.3/T2：主体训练对定位区域加掩码并调参，在采样端先生成并定位，再对齐参考图、求反演轨迹并重新去噪，不是一次免费的条件拼接。累加项中的逐步表示 `0.626/0.790/0.292`，加参考为 `0.665/0.807/0.291`（DINO/CLIP-I/CLIP-T）；DreamBooth 加同项则三指标均小幅上升。已有消融不支持所有基线同一保真/文本权衡；分割、反演、采样计费，图像相似度不认证身份。只留这组条件与对照，不将其升级为常用部署默认。

### [BAM-DETR v1](https://arxiv.org/html/2312.00083v1)

§§3.4–3.6/§4 T6：候选区间由内部锚及其到两端的距离表示，不强迫把锚拉回几何中心；解码器分锚和边界路，另有质量评分。QVHighlights 消融按累加次序，baseline、边界参数化、再加双路、再加质量分时 mAP Avg. 为 41.75/42.42/44.16/47.61；不是正交全因子对照，也不将最后的得分变化全归于边界几何。保离线区间定位的命题，不授真实因果或流式预测资格，现有时序状态章节无需重复此任务特例。

### [A Video is Worth 10,000 Words v1](https://arxiv.org/html/2312.00115v1)

§§2.1–2.2、4.1/T10–12：对同视频采人工段落和改写文本，视频/文本对比与投影后的文本/文本对比是不同约束；合成简化、局部与详细描述分别计。COSA 的 T10 中 Domain→10k 的 short R@1 65.2→78.2，partial 则 73.8→73.0；不能只看总体均分就通过局部检索，也不是同语义必然等价的生成。数据合成、人工校核与额外对比训练都付费。不把合成改写扩成检索普适改进或新的 Books 规则。

### [Super Images PRVR v1](https://arxiv.org/html/2312.00414v1)

§§3.1–3.3、4.2/T5–6：固定时间密度取连续帧后做网格图，减少视觉前向次数但每帧对象投影更小；序列聚合和适配另计。ActivityNet Captions 的 T5 以稀采 `1×1` 的四分之一帧对 `2×2` 拼图来匹配作者的编码计算，sumR 106.8/173.6；不等端到端同延迟，不隔离多个帧共享编码的全部效果。T6 也显示文本、视觉适配及时间编码的增量各有参数与算量。保任务内前向/空间/时间的取舍，不给其它图像消费者保证。

### [VideoBooth v1](https://arxiv.org/html/2312.00777v1)

§§3.2–3.4、5.5/T2/Fig. 7：粗外观进入条件；多尺度参考增加首帧的注意力键/值，再把更新后的首帧值传给后续帧。子集消融中仅粗、仅细、统一训练、分段训练全法的 DINO 为 64.9568/66.0378/67.4201/69.7374；作者示例也见仅细分支首帧好看而后续失真。这个图像代理不单独认证跨帧身份，测试时不做逐样本微调也不免图像编码、训练和跨帧计算。[Ch24 长视频](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#长视频历史身份连续性与可读范围)已有锚与自产历史的取舍，只留实例证据。

### [ViP-LLaVA v1](https://arxiv.org/html/2312.00784v1)

§§3.1–3.3、5.4/T4、§9.2/T10：把区域标记混合进原图，用 CLIP 共同编码，并针对区域指令训练；不用读坐标接口不等零训练。ViP-LLaVA-Base-7B 的标记/坐标分别为 PointQA-LookTwice 70.86/61.4、ViP-Bench@Box 45.5/42.6，但 Visual7W 86.04/86.36 反向。训练标记分布、多层特征和评测读出口不保证所有手绘笔划、不改变底层图像或准确读几何；标注、图像编码和微调均计费。仅保此受限接口比较，不另写书。

### [LEAP v1](https://arxiv.org/html/2312.00055v1)

[§§3.1–3.2、4.3／T1–3](https://arxiv.org/html/2312.00055v1#S4.SS3)：用片段派生说明和手写程序库制备条件与子动作标签；教学信号把多个前置条件聚合成句向量、子动作展平后做包含式损失，未教可执行的完整控制流。EPIC Kitchens 的 action 识别／预判从 Base 48.19%／14.64%、程序损失变体 49.10%／14.76% 到 Full 50.26%／16.98%；Full 还含时序聚合，不能把全差归给程序结构。识别可读前后文，报告的预判只看截点以前；标注制备消费额外观测和生成预算。只报告对下游视频读出的窄证据，不改 Ch26 的动作监督与执行分界。

### [DPLNet v1](https://arxiv.org/html/2312.00360v1)

[§§3.2–3.4、4.2／T1/3/5](https://arxiv.org/html/2312.00360v1#S3.SS2)：MPG 将跨模态提示残差加到各阶段输入；MFA 用可学习提示适配冻结 RGB 主干里的注意力查询，分割 decoder 仍训练。7.15M 可训练参数含主干适配 3.88M 与 decoder 3.27M。NYUDv2 单尺度 mIoU 为 58.3；将 MPG 换成逐阶段相加融合且保留 patch embedding、或直接移除 MFA，各为 57.4，冻结 decoder 为 55.1。MFNet T3 的 59.3 也不及不同骨干的 CMNeXt 59.9。少训练权重不等少前向或缺传感器仍可运行；只报告配对 RGB-D/RGB-T 的分割配方，不外推通用多模态接口。

### [Dancing with Images v1](https://arxiv.org/html/2312.00362v1)

[§§4.1–4.2、§5／T3/5](https://arxiv.org/html/2312.00362v1#S4)：先从视频随机取帧以梯度匹配训练静态记忆，再冻结静态部分，联训单通道动态记忆与合成短片的组合器。MiniUCF T5 的 115 MB 是上界，非逐行等字节，静态预训练的迭代时间与显存也随配比变。Kinetics-400 T3 的 IPC=5 top-5，DM 接入后 9.1→7.0，MTT 却是 9.1→11.5；记忆分工不是不同底层蒸馏方案都有效的保证。只报告该合成训练集的预算与动作分类对照，不把它当视频生成或运动真实性证据。

### [ERR v1](https://arxiv.org/html/2312.00372v1)

[§§3.1–3.4、T1–3](https://arxiv.org/html/2312.00372v1#S3)：先检索和排序当前事件候选，以事件与原 query 的独立编码及 cross-attention 构造查询表示，并用事件中心样本补训练。生产离线 T2 同全配方的 Recall@50 是 0.8552，去事件一行同时去事件输入、编码器及交叉注意力后为 0.8001；T1 的 ColBERTv2 0.8500 是另一对照。六天 A/B 的 CTR +4.3% 属完整系统，不归给单一事件分支，也未隔离索引刷新时钟或端到端时延。Ch76 已把原查询、改写和可验检索条件分开，只报告该系统的人口和收益边界。

### [LightCLIP v1](https://arxiv.org/html/2312.00674v1)

[§§3.2–3.4、T4](https://arxiv.org/html/2312.00674v1#S3)：训练用逐步软化全局负例、成对图文的 patch/词松弛匹配、图像融合辅助 MLM；推理仍使用分别编码的图文双塔，不保留局部训练分支。ResNet18 在 ImageNet 零样本 top-1 从 29.3 到 32.0，三个单项各 +1.2/+0.8/+1.9 点，合并仅 +2.7；不能相加或拼入 Swin-Nano。仅报告训练目标和固定读出的局部对照；训练侧交互有成本，不把推理拓扑当硬件吞吐实测，也不重复 Ch23 的全局和局部验收边界。

### [Adversarial Score Distillation v1](https://arxiv.org/html/2312.00739v1)

[§§4–7、附录 T1](https://arxiv.org/html/2312.00739v1#S4)：对照分支以可优化条件嵌入或 LoRA 随生成器更新；文本条件缺真实带噪样本时采用替代目标，不把 WGAN 解释当作普适保证。附录对 NeRF 渲染视图用 CLIP 比较，ASD 在 B/32、B/16 高于所列 SDS，但 L/14 为 0.2854 对 0.2889；跨 encoder、2D、3D 和编辑不合为同一质量对照。§7 单 A800 蒸馏 3D NeRF 仍超 5 小时，共用噪声用画质换成本。只报告这条受限优化支路，不据此改扩散通用训练或推理设计。

### [PK-NCLI v1](https://arxiv.org/html/2312.00774v1)

[§III-C、TII–III、§V-D](https://arxiv.org/html/2312.00774v1#S3.SS3)：persona、外部知识、历史话语做方向性的 token 最大相似度匹配，用查询侧长度归一，并分别学习 persona 和知识选择。FoCus 验证集 BART TII 的知识匹配率依基线、默认、搜索为 68.61%、69.87%、89.61%（以表列为准），persona 基本不动，默认 F1 从 0.291 退至 0.288；搜索还改损失权重，不能归因于归一化。文中所测推理约慢 6–7%，缓存只是设想。只报告这一数据集上的选择与成本，局部匹配分数不能验证人物或知识事实。

### [Elijah v1](https://arxiv.org/html/2312.00050v1)

[§4.2 与附录 B.2/T2](https://arxiv.org/html/2312.00050v1#A2.SS2) 分开训练的分类器和在干净训练集以 5% 误报选阈的检测；`U@5` 受测行是 92.04%–100%，不是未见模型上的实际误报率或任意生成器的安全认证。检出、修复及正常生成质量应另验，参考样本与检测运行都付费。采用限原版防御侧评价，既不提取有害行为或复现方法，也不把代理结果升作部署保证；仅日报。

### [Mark My Words v1](https://arxiv.org/html/2312.00273v1)

[§IV-A/B](https://arxiv.org/html/2312.00273v1#S4) 与 Fig. 1：检出长度与生成质量分别度量，比较须声明解码条件和名义一侧错误界（实验用 2%），不是已证线上假警。质量用 Llama-2-7B-chat 对相关性和流畅性的相对读出，不替人评、事实准确或语种质量；短输出、域变和采样配置不能沿用一张图作部署阈值，生成、检测与质量回归均付费。只留授权检测如何验收的指标合同，不提取规避、伪造及其比较细节；仅日报。

### [RAFT v4](https://arxiv.org/html/2304.06767v4)

[v4 T4、附录 A.3](https://arxiv.org/html/2304.06767v4#S4.T4) 相对 [v3](https://arxiv.org/html/2304.06767v3#S4) 多了同一批 100 条 HH-RLHF 留出问题的评价。RAFT-K32 对 PPO `β=.05`，GPT-4 判两次输入顺序后合并为 `69/28/3` 胜/负/平，盲标人评 `44/32/24`；七名评审随机分配题对，不是每对七票。这不是评审一致率，也不能平均成一个胜率。对奖励正向仿射变化保持排序，不消除单答噪声或代理过优化；额外候选生成、奖励计算与训练都付费。Ch33/Ch66 已分开代理、人评和适用性，本次只留版本实证差额。

### [QuantEase v2](https://arxiv.org/html/2309.01885v2)

[v2 §3.4/Fig. 2](https://arxiv.org/html/2309.01885v2#S3.SS4) 对比 BLOOM-1b1 的 3/4 bit 逐层校准重构误差，以原层输出范数为分母；相对 GPTQ 的代理改善中位 12%、部分层约 30%，不同层和位宽差异明显。[v1](https://arxiv.org/html/2309.01885v1) 已有局部重构目标与低位下游结果，不能把旧 LAMBADA 图再计为新增，也不能以新代理差异批准特定位宽、端到端吞吐或低位 kernel。Ch53/Ch54 已把量化误差与实际运行预算分开，本次仅报告该切片。

### [LLM Runtime Dissection v2](https://arxiv.org/html/2311.03687v2)

[v2 修订说明](https://arxiv.org/html/2311.03687v2#Sx2) 指 Fig. 4 与 TII/III/IV/IX 的序列 token 计数代码有误。[旧 TII](https://arxiv.org/html/2311.03687v1#S4.T2) 到 [新 TII](https://arxiv.org/html/2311.03687v2#S4.T2)，标为 8×A800-80GB、Llama2-7B、BS=1 的两条公布记录，Megatron `63,981→10,936`、DeepSpeed `87,614→7,488` tokens/s；表列显存仍是 49.1/66.76 GB，公布排序反转。v1 正文披露 1024 token，v2 披露 350、Alpaca 及 Megatron TP=1，不能视作已确认的同 workload 只改算式，不能倒推统一修正因子或把翻转全归于 bug。旧排序不再采用，v2 读数只限该披露。现有训练基准已要求输入、并行布局和显存同时绑定，本次不改 Books。

### [EENet v2](https://arxiv.org/html/2301.07099v2)

[v1](https://arxiv.org/html/2301.07099v1) 已有平均预算约束的提前退出；[v2 §4／T1、T3](https://arxiv.org/html/2301.07099v2#S4.SS4) 补 Cityscapes 和按出口计的开销。T1 中 HRNet-W48 原骨干为 131.60 ms、80.90 mIoU；EENet 在 100 ms 平均预算下为 80.03 mIoU。T3 中带出口模型走到末级为 138.05 ms，另列该出口调度开销约 1.24 ms；不能把正文概括的低于 0.5% 当作所有模型的保证。RTX 3060 小于 5 分钟只指 CIFAR 调度器训练，不是整模训练。平均预算不是单样本截止、P99 或跨设备开销；Ch26 已区分出口决策、状态成本与真实任务质量，本次只报告版本差额。

### [RLAIF v2](https://arxiv.org/html/2309.00267v2)

[v1](https://arxiv.org/html/2309.00267v1) 用模型提供偏好标签、再拟合单独的奖励模型；[v2 §4.3／T1、附录 J／T11](https://arxiv.org/html/2309.00267v2#S4.SS3) 新增 PaLM 2 XS 直接评分的分支，省略这一拟合步骤，但须计算随 rollout 发生的评分成本。摘要人评的三组配对分别是直接对 SFT 74%、同尺寸间接对 SFT 68%、直接对同尺寸间接 60%；不同配对不能相减。事后长度回归校正对应为 65%、59%、56%，不是重新生成相同长度文本。Ch31 已分开偏好来源与是否经独立奖励模型，本次只留有限配对，不推净成本、跨任务优越性或安全保证。

### [HyperAttention v3](https://arxiv.org/html/2310.05869v3)

[v2](https://arxiv.org/html/2310.05869v2) 已有近似方法与归一化注意力列范数假设；[v3 §4.3／Fig. 5](https://arxiv.org/html/2310.05869v3#S4.SS3) 补的是该假设的经验诊断。T2T-ViT 只在固定长度 3,136 测；因果 ChatGLM2-6B-32k 用 LongBench narrative-QA 裁剪或填充到 1k–9k，在取最大列平方范数前排除最前 32 列，再对层和 head 平均。有限区间内聚合比值下降不证明未删列的上界、逐 head 成立或渐近复杂度。Ch14 的精确与近似语义边界不变；本次只报告诊断范围，不重计旧版速度结果。

### [DeepSeek-LLM #14](https://github.com/deepseek-ai/DeepSeek-LLM/pull/14.diff)

[原 PR 元数据与试卷规则](../_sources/daily-20231205/INSTITUTIONS.md#已确窗的新纠错及不应重计项)确认 12-04 BJT 的修订。README 从原计最后一题，改为对 16–18 丢最低分并排除图形题；同表 67B Chat `65→58`，并非每条基线都变。原试卷要求选两题并标记不计分题，不等已按模型此次得分事后取最佳两题。缺逐题原输出及外部基线重评分配置，不作相对能力排名或严格同卷对照。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分合法合同变化与-scorer-实现错误)已有改计分与改模型分账，保纠错，不加书稿。

### [Qwen 掩码兼容修订](https://huggingface.co/Qwen/Qwen-1_8B/commit/b259dc7cff19)

对照两对 [1.8B 与 72B-Chat 的父子树及原码](../_sources/daily-20231205/INSTITUTIONS.md#qwen-同族掩码实现差分)，各只改 `modeling_qwen.py` 同一行，权重对象不变。非量化 KV 的 Torch 2 SDPA 入口先对 `attention_mask` 做 `expand`，修订用非原地 `masked_fill` 并重新绑定，不再原地写展开视图；填充值和传入 SDPA 的角色没有改变。两仓是同族一项修复，不是新 attention 语义或权重发布；未核运行重现或实际内存费用，只留制品纠错。

## 5. 缺口与下一步

- 已落实：首批九项与[新增七篇及 #41、#145 两篇防御评价](../_sources/daily-20231205/EVIDENCE_REVIEW_THIRD.md)均经独立证据复核，不重做。后两篇只采聚合检测、误报与质量合同；新增九项保持仅报告。
- [New/Cross 补扫](../_sources/daily-20231205/DISCOVERY.md#newcross-同义主题补扫与新增准入提议)的 #45、#187、#188、#190、#307、#334、#346 已[独立校准](../_sources/daily-20231205/CALIBRATION_SECOND.md)并[通过最终证据复核](../_sources/daily-20231205/COVERAGE_SAMPLING.md#七项最终正文核对)，均仅报告。原榜 613 个编号不是候选池；#79 电影元数据、#185 知识图诊断和 #375 前窗同题会稿等代表排除已在校准回执说明边界。#375 仅在恢复可比父版并找到本窗实质差额时重开，不声称逐字同稿。
- [Replace 补检](../_sources/daily-20231205/REVISION_DISCOVERY.md#replace-同义补检)的 #446、#534、#554 已[独核精确版本与证据](../_sources/daily-20231205/REVISION_REVIEW_LAST.md)，按重要修订纳入 §§3–4、仅报告；采用已按出口和模型分开的开销、独立配对及长度校正、因果删列条件。#604 未见本轮独立的执行、拒绝或回退对照，不重计旧设计。
- #20 STIP：[IACR 11-17 存档 PDF](https://web.archive.org/web/20231117015731id_/https://eprint.iacr.org/2023/1763.pdf) 与本窗 arXiv v1 去版头后全页规范化文本同序，已[独立复取并复算](../_sources/daily-20231205/CALIBRATION_SECOND.md#代表排除与停点)。前窗已公开同稿，本窗只认新渠道公告、不重计。11-15 接收日不当公开日，2024-10-28 的 IACR 撤回不冒作 arXiv 撤回；不采用协议安全命题或 Books。
- [修订独立回执](../_sources/daily-20231205/REVISION_REVIEW.md)确认 #473 RAFT、#537 QuantEase、#573 token 吞吐纠错和机构侧 DeepSeek #14、Qwen 掩码纠错；均已列 §§3–4，仅报告。#540 的 HTML 差分不提供新增证据；#562 明确 COPRA 是最多 60 次 GPT-4 采样而非 best-first `1×60`，23.36% 未变；#563 分记 FAISS 检索 32 GPU/6h 与图遍历 20 CPU/12h，不拼接成同资源的净耗时或新收益。三项不重计。
- **本窗终态保留项，不用于正面证据、不进入 Books，不支撑无遗漏或性能、安全保证：** [逐源恢复条件](../_sources/daily-20231205/INSTITUTIONS.md#历史入口续查与停点)及[独立抽核](../_sources/daily-20231205/COVERAGE_SAMPLING.md)划定历史入口边界。OpenAI、Anthropic、Google、Meta 限取得同期可枚举发表档或可确日的具名正文；Meta 晚次回放已恢复但仍非日档。Qwen、DeepSeek、Moonshot、智谱、百度文心与 MiniMax 只重开缺失的同期目录、具名机制原件或对应制品版史；DeepSeek 逐题比较另待同协议原始输出。Seed 只重开缺返对象、同期 CN 研究或可确日作者正文。外部缺口不记零；混元只待恢复授权，不从镜像旁路。
- [Small Batch DRL](https://deepmind.google/research/publications/82494/) 的同核心 arXiv 首稿经 [独立组合核对](../_sources/daily-20231205/CALIBRATION.md#排除抽查与新发现)归 10-09 BJT。[会议原件比较](../_sources/daily-20231205/INSTITUTIONS.md#small-batch-drl-正式版替代原件)未见改变核心实验或适用边界的本窗修订。OpenReview API 403 仅隔离其来源；只有取得可证在本窗公开且实质改变结论的另一确版才重开，不重计或进 Books。
- 本窗无其余可执行项；以上外部材料到达时只重开受影响范围。

## 6. 复核

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`（非本日报作者，无本日 Books 写入）。

结论：通过

- **来源与日期**：逐行核 14 个每日来源及一次 OpenReview 具名触发，实见同期 New/Cross/Replace 分别 353/57/203，核两份回放、官方日程及首批的三个有界 DOI 案例。独立重放 Meta 两个时点，复取 OpenAI/Anthropic 与 Seed 双 locale；正式稿已采用实测边界，不把机构残档或宽主题检索当全量。暂停来源未访问。
- **采用与排除**：§3/§4 的 33 个材料家族逐项对应，均属 2023-12-04 BJT。消费[首批校准](../_sources/daily-20231205/CALIBRATION.md)、§4 三份独立证据、[五项修订/纠错](../_sources/daily-20231205/REVISION_REVIEW.md)和[三项重要 Replace](../_sources/daily-20231205/REVISION_REVIEW_LAST.md)；另将[七项补扫最终正文](../_sources/daily-20231205/COVERAGE_SAMPLING.md#七项最终正文核对)对读精确 v1，确认 DPLNet 的 MPG 替换与 MFA 移除已分开。代表排除复核按领域/任务组合、评价错配、同族早稿与修订分层，含 #20 前稿同文、#375 会稿和四对具名 Replace；不声称无差别检查 613 条全文。两项防御评价只留验收口径。
- **Books 与验收**：七项已有覆盖回指现有论点，其余 26 项仅报告；无本日 Books 写入，故无写后项。核 §5 的终态隔离与逐源重开条件。V3、Markdown 本地链接和 `git diff --check` 通过。
