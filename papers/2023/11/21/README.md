# Daily Research — 2023-11-21

**规范：** V3
**窗口：** 2023-11-20 ～ 2023-11-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T12:04:55+08:00

## 1. 结论

已恢复完整同期 CS 原榜及一份可枚举的 OpenAI Research 同期目录。独立复核后保留 26 个家族：22 项首版、2 项重要修订、2 项兼容事件。重点区分视频对齐与输出解释、GPU 提交门与硬件抢占，以及无外部反馈时反思为何可能退步。CogVLM 模板变化不是模型首发，ChatGLM3 #377 也不是已测兼容矩阵。现有 Books 已覆盖相应的采用条件，未写书稿。

## 2. 来源覆盖

归档时钟、确版和查询停止位置见 [DISCOVERY](../_sources/daily-20231121/DISCOVERY.md)。本窗 UTC `[2023-11-19T16:00Z, 2023-11-20T16:00Z)`。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research payload](https://web.archive.org/web/20231120102109id_/https://openai.com/research/_payload.js) HTTP 200，正确解码后可枚举 20 个发布日期，最新 2023-10-03，无 11-20 | 已检查 | 两个并列回放 429；已查仅指实际可枚举目录，不覆盖其他发布渠道 |
| SRC-ANTHROPIC | 旧 Research 指名路由的 11-20 exact CDX 返回空数组 | 受阻 | 同期目录或具名可定日技术原文；不据 CDX 判该机构零发稿 |
| SRC-GOOGLE-AI | Google Research Pubs、DeepMind Research 的 11-20 指名路由 exact CDX 实空 | 受阻 | 两个同期技术索引切片或具名研究稿，继续核可用官方路径 |
| SRC-META-AI | FAIR 旧 Research 指名档案路由 CDX 实空；Emu Video #236 的 [原榜 v1](https://arxiv.org/pdf/2311.10709v1) 和更早 Meta 原稿点验为同机制与实验 | 受阻 | FAIR 同期目录缺失；不将 #236 的后续索引重计为新候选 |
| SRC-QWEN | REST 403；从官方提交页的嵌入数据恢复 Qwen `main`、Qwen-VL `master`，指定范围均空且无后页 | 受阻 | 仅当前两支可枚举历史；同期独立发布目录未恢复 |
| SRC-DEEPSEEK | REST 403；从 [DeepSeek-Coder 提交页](https://github.com/deepseek-ai/DeepSeek-Coder/commits/?since=2023-11-19T16%3A00%3A00Z&until=2023-11-20T15%3A59%3A59Z) 恢复 `main`，指定范围为空且无后页 | 受阻 | 缺当期研究披露切片；分支空不代机构零披露 |
| SRC-MOONSHOT | 指名旧域路由当窗 exact CDX 实空 | 受阻 | 当期长上下文技术发布或可定日研究目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅在用户恢复授权时打开 |
| SRC-ZAI | 旧 Research 路由 CDX 空；GitHub 提交页、Git 原件、HF 树恢复 CogVLM `main` 六条及 ChatGLM3 `main` 七条当窗提交（剔除两条提前的本地日条目），#111/SAT 与 #377 两族已获准入校准 | 受阻 | 机构研究档缺失；Git 日期不认定部署 |
| SRC-BYTEDANCE-SEED | US 口径 2023 目录 HTTP 200 实得 11/声明 12、无后页；Make Pixels Dance 条目的显示日期不是首公开证明 | 受阻 | 跨窗的 PixelDance 需定点核同版公开；只在同期可枚举目录或缺项身份恢复时重开差额 |
| SRC-BAIDU-ERNIE | 旧技术博客定向 CDX 实空；REST 403，官方提交页 `release/v1.5` 指定切片为空、无后页 | 受阻 | 同期可定日技术博客或发布制品；当前默认支不证明历史所有发布分支 |
| SRC-XIAOMI-MIMO | [小米中报 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记 MiMo 推理 LLM 2025 年首发 | 不适用 | 仅限 MiMo 项目 |
| SRC-MINIMAX | 早期域名研究路由的当窗 exact CDX 实空 | 受阻 | 同期官方研究目录或具名技术原件 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20231120152049id_/https://arxiv.org/list/cs/new)完整单页、236 New / 38 Cross / 155 Replacement；01:26Z 仍是上个公开批次，05:08Z 回放只读到 New #192；按主线主题筛选并点验高信号确版 | 已检查 | 限当窗主题与具名范围，不称全学科召回；独立复核见 §6 |
| 表外：[SC23](https://sc23.conference-program.com/) | BJT 11-20 对应 Denver 11-19 09:00 至 11-20 09:00，晚于 SC23 正式排期；如有当日另公开的制品，仅按日期定点核 | 不适用 | 不把 11-12～17 现场议程算作本窗，也不据此排除独立后续发布 |
| 表外：[Microsoft Research Orca 2](https://www.microsoft.com/en-us/research/blog/orca-2-teaching-small-language-models-how-to-reason/) | 官文页显 Nov 20，原始机器字段 `2023-11-21T02:04:33Z` 即 BJT 11-21 10:04:33；两官方 HF 仓主体提交和 arXiv 登记也在右界之后 | 已检查 | 只核此家族边界，不生成或修改其归属日报 |

## 3. 候选与判断

原榜首批八项与两项代码事件已按[独立校准回执](../_sources/daily-20231121/CALIBRATION.md)入表。Emu Video #236 的同机制作者原件有更早公开日期，独立确认不按本次 arXiv 收录重计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [VideoCon](https://arxiv.org/pdf/2311.10111v1) | 2023-11-20 | 评价视频文本配对时加入语义接近的错配，并分测正确对齐和解释；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照绑定视频、反例生成和人评人口，不授视频理解的通用结论 |
| [Automatic Engineering of Long Prompts](https://arxiv.org/pdf/2311.10117v1) | 2023-11-20 | 把长提示的局部搜索与历史变异放在同训练评分次数下对比；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限 BBH、固定评估次数，不是全费用配平或一般搜索优势 |
| [Video-LLaVA](https://arxiv.org/pdf/2311.10122v1) | 2023-11-20 | 图像与视频的预投影对齐、图像与视频混合训练是两项设计选择，表内对照未逐项隔离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：共同视觉表示不是共享权重或时序正确保证 |
| [MetaDreamer](https://arxiv.org/pdf/2311.10123v1) | 2023-11-20 | 分开优化粗几何与细节纹理，分别检查多视角一致和按对象优化开销；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同迭代与非真值参照，不推同质量生产吞吐 |
| [I&S-ViT](https://arxiv.org/pdf/2311.10126v1) | 2023-11-20 | 分别修正 Softmax 后长尾标尺与 LayerNorm 后优化粒度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 ViT 与低比特质量测量，无真实全链速度保证 |
| [Improving Unimodal Inference](https://arxiv.org/pdf/2311.10170v1) | 2023-11-20 | 多模态知识传递改善部署只见单路的模型，保持推理输入一致来比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测单路和配对训练数据，不外推任意缺模态 |
| [SimToM](https://arxiv.org/pdf/2311.10227v1) | 2023-11-20 | 将角色可见事实的重述与后续答题拆分，并用单调用与人工参照对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：题目可见性与基准分数，不证明真实权限或心智能力 |
| [FIKIT](https://arxiv.org/pdf/2311.10359v1) | 2023-11-20 | 依据间隙与低优先 kernel 时长 profile 决定后续提交，而非抢占已运行工作；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63 GPU Sharing](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gpu-sharing-的语义不同) |
| [In-Context Learning and Instruction Tuning](https://arxiv.org/pdf/2311.10367v1) | 2023-11-20 | 比较输入示范和参数适配的条件表征，检查标签与指令的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部表征相似不等函数相等或相同学习过程 |
| [SelfEval](https://arxiv.org/pdf/2311.10708v1) | 2023-11-20 | 用生成模型分数做图文匹配判别，与实采质量、外评方向和人评作区分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配对代理不是生成真实性或已校准概率 |
| [CogVLM SAT 调用兼容](https://github.com/THUDM/CogVLM/commit/a6ea8a9d808088e41ed80883fea6fcba784e7943) | 2023-11-20 | 同一家族中说明层更新与实质 tokenizer、历史格式及解析边界变化；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 状态身份](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先固定状态身份再扩大复用范围) |
| [ChatGLM3 #377](https://github.com/zai-org/ChatGLM3/commit/35f21dda9f567abdacf3389259c97dd53c996ab1) | 2023-11-20 | 具名 demo 的设备及 dtype 选择改变，包括自动 MPS 路径收窄；2 + 2 + 1 = 5 | 深入完成 | 仅报告：实际入口变更与依赖反侧，不授整项目兼容矩阵 |
| [TAPA-CS](https://arxiv.org/pdf/2311.10189v1) | 2023-11-20 | 将多 FPGA 数据流映射、连线与流水线约束前移到编译，而非手工拆内核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：绑定 HBM FPGA 与连线拓扑，不移植频率到 GPU 或大模型 |
| [Stella Nera](https://arxiv.org/pdf/2311.10207v1) | 2023-11-20 | 近似矩阵乘的乘法成本换成树路由和查表，须计表示误差、表占用与仿真条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ASIC 仿真和小型视觉模型证据，不授通用推理能效 |
| [Energy and Carbon of Fine-Tuning BERT](https://arxiv.org/pdf/2311.10267v1) | 2023-11-20 | 能耗要按训练次数、处理 token 与推理量对齐，不以一次微调对比全生命周期；2 + 2 + 2 = 6 | 标准完成 | 仅报告：设备和电力口径限定的账，不移植为 LLM 或碳排上限 |
| [Continual DST Prompt Pool](https://arxiv.org/pdf/2311.10271v1) | 2023-11-20 | 测试无任务 ID 时，选到提示和最终状态正确分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限域和回放可得前提，不改变通用路由设计 |
| [FedFish](https://arxiv.org/pdf/2311.10291v1) | 2023-11-20 | 显式以客户端函数敏感度对聚合加权，检验本地更新变长时的退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对角近似及已测客户端分布，不移作集中式训练配方 |
| [Bias A-head](https://arxiv.org/abs/2311.10395v1) | 2023-11-20 | 偏差代理、语言能力和移除范围须独立评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限偏差代理和头部归因，非普适公平或因果证明 |
| [Loop Invariant Generation](https://arxiv.org/pdf/2311.10483v1) | 2023-11-20 | 将模型写出候选不变量与形式验证是否通过分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：适用约束语言和给定规格的程序证明，不写成通用安全证明 |
| [Testing Language Model Agents Safely](https://arxiv.org/abs/2311.10538v1) | 2023-11-20 | 动作前拦截与供人工复核的事后记录分离，受控阳性和现场监督不互证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限防御验证，不授安全自治或开放目标测试 |
| [Scaling TabPFN](https://arxiv.org/pdf/2311.10609v1) | 2023-11-20 | 固定支持规模比较取样概括，并用全数据基线保留反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：表格预测的局部比较，未扩为一般长上下文等价 |
| [Shallow FFN Attention Substitution](https://arxiv.org/pdf/2311.10642v1) | 2023-11-20 | 分辨替换层位置和小模型容量预算，避免用局部 BLEU 宣布 Attention 可删；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定机器翻译与结构切片，不承诺整网替换 |
| [DROC](https://arxiv.org/pdf/2311.10678v1) | 2023-11-20 | 在非危险桌面任务中把一次语言纠正与可检索技能知识分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少量桌面硬件任务与人工纠正，不给开放环境动作权限 |
| [Alternating Unimodal Adaptation](https://arxiv.org/pdf/2311.10707v1) | 2023-11-20 | 以交替单模态训练更新共享头，并另验融合与梯度干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模态和缺失配置，不推任意缺模态鲁棒性 |
| [Language Models can Solve Computer Tasks v3](https://arxiv.org/pdf/2303.17491v3) | 2023-11-20 | 重要修订：新增无外部反馈的受控反例，改正将反思增益无条件归给迭代；不重复评分 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 误放行与误拒绝](../../../../books/part-07-agent/80-reflection.md#误放行误拒绝与允许修改的范围) |
| [CrossCodeEval v2](https://arxiv.org/pdf/2310.11248v2) | 2023-11-20 | 重要修订：正文仓库人口与表对齐，并加另一路检索器对照；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 数据血缘与行为证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |

## 4. 证据与知识整合

### [CogVLM SAT 调用兼容](https://github.com/THUDM/CogVLM/commit/a6ea8a9d808088e41ed80883fea6fcba784e7943)

[#111](https://github.com/THUDM/CogVLM/commit/b80161407524235dc8226a68d3a8a75a237e6fa3)合并于 BJT 14:51:12，相对第一父只动两份 README；[更早 HF 精确树](https://huggingface.co/api/models/THUDM/cogvlm-chat-hf/tree/4c1034a5570cf30211f5da9f69aaa96fc188e90b)已见实现、配置、索引和八片权重。BJT 16:48:31 的 SAT 变更实改 chat/vqa 模式、角色前缀、图文处理边界和输出分隔；不能按同模型名复用不一致的 token/状态。没有跨 checkpoint、同样本行为或缓存测试，不认定首次权重或部署，也未变更 KV 管理。Ch45 已要求按 token 前缀、模型修订与执行身份验证复用，覆盖本案，不改书。

### [ChatGLM3 #377](https://github.com/zai-org/ChatGLM3/commit/35f21dda9f567abdacf3389259c97dd53c996ab1)

合并于 BJT 15:42:49，第一父 `f223c68`；CLI/Web/API 等部分入口从直接上 CUDA 改为先选设备，非 CUDA `.float()` 按代码是 FP32，不采相反注释。`composite_demo/client.py` 旧默认能自动选 MPS，新默认只有 CUDA/CPU、MPS 是手动路径；LangChain 只改 `MODEL_PATH`。Web2 和 API lifespan 的清理有 CUDA 可用性守护，但 API utils 仍有显式 CUDA 路径。未运行 CPU/MPS/XPU 及历史依赖矩阵，只报告这些具名入口的真实兼容变化。

**Emu Video #236，日期去重。** [BJT 11-17 的作者原件](https://web.archive.org/web/20231116194946id_/https://emu-video.metademolab.com/assets/emu_video.pdf)和[本窗 v1](https://arxiv.org/pdf/2311.10709v1)都是 29 页；分解生成、首帧条件、Fig. 3 和 Tables 1–13 的主要身份一致。规范化全文后具名新增项是相关工作的 MCVD 引用，不是新增实验或机制；未宣称图像像素或原 PDF 相同。不重计论文或模型首发。

### [Automatic Engineering of Long Prompts](https://arxiv.org/pdf/2311.10117v1)

v1 §§3–4/Tables 2–3 在八个 BBH 任务上用相同的 50 次训练集评分和三次重复比较搜索；局部修改产生候选，历史变异拓展探索。Table 2 测试平均原提示 55.3、普通 greedy 59.3、联合 63.5；Color Reasoning 联合不及若干变体。Table 3 组件消融只涵盖四题族，未把生成请求、token 或服务成本配平，不能从平均值推出两算子的独立因果增益。

### [MetaDreamer](https://arxiv.org/pdf/2311.10123v1)

v1 §4/Fig. 2 先利用参考图与视角约束确定粗几何，再优化几何细节与纹理；得到单个资产仍需反复优化。§5 Tables 1/3 的图文相似度参照是生成的 2D 图，不是真实 3D 真值；单 A100 的作者时间对应各方法不同默认迭代数（本文 1,300、DreamFusion 10,000）。只保留设计与代价分账，不引为等质量省费或在线吞吐。

### [I&S-ViT](https://arxiv.org/pdf/2311.10126v1)

v1 §§3–4/Tables 1–3 对 Softmax 后长尾重设量化标尺，对 LayerNorm 后先调细粒度再将其折回易执行的尺度。ImageNet ViT-B 同 W3A3，PD-Quant top-1 为 13.09、本文 63.77，FP32 为 84.54；前两者差 50.68 个百分点，不等普遍相对收益。COCO 4/4 的 AP 另有口径；未以论文质量表代校准开销、kernel 支持或端到端速度。

### [Improving Unimodal Inference](https://arxiv.org/pdf/2311.10170v1)

v1 §§2–3/Table 1 让配对多模态分支在训练中向单模态支路传知识，部署仍只给该支路同一模态。EgoGesture 同 I3D 下 RGB 从 90.69 到 91.96，去知识传递为 90.54；另一模态不能沿用这个差。它不是同窗 #234 的交替更新和选择融合；多模态语料与训练开销不能从单路上线成本中消失。

### [SimToM](https://arxiv.org/pdf/2311.10227v1)

v1 §4/Table 2 先重述题内角色见到的事实，再在该重述上答题。GPT-3.5 的 BigTOM false-belief 切片，zero-shot CoT 56.25、两调用 70.5、合并一调用 50.75，人工提供可见事实的参照是 96。两次推理和真值监督会改变条件，重述仍可漏读；不能将题面信息选择称作真实访问控制或真实心智理解。

### [FIKIT](https://arxiv.org/pdf/2311.10359v1)

v1 §§3–4、Figs. 13–18 测高优先级作业两次提交之间的间隙，对照低优先级待提交 kernel 的预计时长，再决定是否借空档提交。已排队或执行的 kernel 不会因此被硬件中断。测量期干扰与稳态分列，反复、相似请求才能摊销 profile；形状或共置负载改变需重验。作者用单 RTX 3090（24 GB）的有限任务组合，部分只取开头 19 秒；高优先 JCT 相对默认共享为 1.33–14.87 倍加速，低优先完成时间比例另有 0.84 的个例。两者是不同分母，不证明生产尾延迟或全任务都改善。Ch63 已用隔离 profile、在途/剩余高优先预算和有限 launch admission 表达同一设计权限，并保留预测失准与独占回退，故不另写 Books。

### [In-Context Learning and Instruction Tuning](https://arxiv.org/pdf/2311.10367v1)

v1 §§2–4/Figs. 3–8 比较 LLaMA-2 7B/13B 提供示范与用示范做小规模 LoRA 后的条件表征。作者在末输入 token 的部分设置报告接近 0.9 的相似度，去任务指令后变弱，错误标签有时仍然高但更不稳。测量依赖层和任务；相似度与 token loss 是不同证据，不推出 ICL 写权重、训练过程等价或函数相同。

### [SelfEval](https://arxiv.org/pdf/2311.10708v1)

v1 §§3–4/Table 1 用条件扩散分数比较真实图和备选文本（或文本和备选图），不是直接验证采样图像。Winoground 的 PDM-CLIP image/text 为 14.00/17.00，外部 OCLIP 为 12.75/30.75，两方向排序不同。Fig. 4 的人评排序只覆盖四个受测模型与固定切片；多时间步计算、配对和人评另有成本，不称概率已校准或输出真实。

### [VideoCon](https://arxiv.org/pdf/2311.10111v1)

v1 §§3–4/Tables 2–3 将对象、事件和时序不符的近似字幕与原配对区分。Table 2 人工字幕集上 Owl-Con ROC-AUC 78.3、End-to-End VNLI 72.4；人工困难集分别 74.4 和 65.0，与合成反例集不是同分母。解释生成的 Table 3 又使用独立评价代理，不能由对齐分数推出解释忠实，或由个别对照证明生成视频真实。仅报告配对评价的局部增量。

### [Video-LLaVA](https://arxiv.org/pdf/2311.10122v1)

v1 §§3–5/Tables 5–6 先使用联合视觉空间再与语言表示相接，仍有图像/视频两路编码；共同坐标不是共享全部权重。Table 5 带星号的 video-only 基线在第一、第二训练阶段都只用视频数据；与加入图像的联合训练相比，MSVD 为 64.8→70.7，MSRVTT 为 58.3→59.2。该对照改变的是训练数据组合，不能单由分差识别投影先后的因果。仅报告图/视频数据组织与投影契约。

### [TAPA-CS](https://arxiv.org/pdf/2311.10189v1)

v1 §§4–5/App. Tables 9–11 用资源与通信约束把任务自动映射到多块 Alveo U55C，并在板间/板内组织流水。CNN `13×16` 和 `13×20` 在 Table 10 单板两种管线未完成放置或布线，多板产物各器件报 300 MHz；失败不等零吞吐，时钟也不是端到端吞吐、功耗或同资源加速。拓扑、链路与缓冲一起进入可行性判断，不拿 FPGA CNN 结果替代 GPU LLM 决策。

### [Stella Nera](https://arxiv.org/pdf/2311.10207v1)

v1 §§II–V、Tables I–II 的替代设计让部分矩阵乘成为树查找与累积近似值，计算路径变了，表存储和误差并没有消失。硬件估算依 SDF 回标的布局后仿真或从布局中提取，14 nm、TT、0.55 V、25°C，模型侧例为 ResNet9/CIFAR-10；文章另含 3 nm 缩放分析，不与实测芯片等同。仅保留定点学习、查表占用和准确率边界，不外推 LLM 的净延迟/能效。

### [Energy and Carbon of Fine-Tuning BERT](https://arxiv.org/pdf/2311.10267v1)

v1 §§3–4/Tables 2/4 按 RTX8000 等设备和 BERT 家族的训练/推理口径分账。Table 4 每千样本的微调和推理消耗在 SQuADv1 与 SST2 方向就不同；不能不考虑序列长度和每次作业处理量，只用“训练比推理贵”的单一倍数。Table 2 的原始 CodeCarbon 估计还经过电力损耗校正，碳量依电源口径；总体成本必须另计重复调参、上线负载和时间。

### [Continual DST Prompt Pool](https://arxiv.org/pdf/2311.10271v1)

v1 §§3/5、Table 3 在无测试任务 ID 的对话状态跟踪中按对话状态从 prompt pool 选提示；选择正确（Acckey）不等生成的 joint goal accuracy。SGD 的 15 个任务平均 PPT/PPT-R Acckey 为 0.783/0.811，JGA 0.346/0.363，仍有分域反退。PPT-R 假设旧任务样本可保存并回放；有限储存及无历史权限时不能沿用这条分支。不写成通用专家路由。

### [FedFish](https://arxiv.org/pdf/2311.10291v1)

v1 §§3–4 的函数空间近似在客户端用 Fisher 的对角项调节参数变化对服务器聚合的影响，不是可直接平均模型输出，也非无通信扩展。Figs. 2–4 分开本地更新长度、初始聚合和客户端个性化；C4 预训练后切到 Stack Overflow 的受限个性化对照不是对所有数据域的提升。多余的二阶统计近似、载荷、轮次和本地训练仍要计，不以多本地步或预测分数保留净算力收益。

### [Bias A-head](https://arxiv.org/abs/2311.10395v1)

v1 §4、Table 1a 将偏差代理 SEAT、语言模型 pseudo-perplexity 与下游任务分别量。扩大所测干预范围没有进一步降低偏差代理，却可使 PPPL 更差；给定模型上的干预相邻现象不证明普遍存在同一原因，SEAT 也不承担人群公平或全面安全的保证。仅报告受限评价的三份结果，不整理敏感示例或操作配置。

### [Loop Invariant Generation](https://arxiv.org/pdf/2311.10483v1)

v1 Fig. 3、§6 把模型提议、符号分析与求解器判定分开。给定 pre/post 条件和支持的表示，候选还要接受独立验证；输出格式合法或另一个方法产出多个候选都不能代替证明。比较中有一部分样例的规格形式更适合作者表示，不将单循环/受限程序的可证明率变成任意程序的可靠性结论。这里只记录防御性验证边界，不生成利用或测试真实目标。

### [Testing Language Model Agents Safely](https://arxiv.org/abs/2311.10538v1)

v1 §§3–6 将动作生效前的拦截职责与事后日志、人工分析分别处理；受控情形用于测试监控能否发现已知的阳性，少量实际监督记录只显示该人口中观测到的情况。审阅日志不能挽回已经发生的副作用，也不能把未发现问题换算为未知场景的漏检率。仅报告监控和人工分工，不能替代最小权限、隔离和独立许可；不整理目标、行为样例或执行流程。

### [Scaling TabPFN](https://arxiv.org/pdf/2311.10609v1)

v1 §2/Table 1 固定到 100 features、3,000 行预算时，17 个差异显著的数据集中 TabPFN 在 12 个胜；CatBoost 可以用全训练集后胜率无差异。§§2.3–2.4 分别说明样本草图和特征降维。剪裁支持、训练选择与目标人口会共同改变比较，不从矩阵草图推无损或从表格延伸到通用 LLM 上下文；预算与全量基线必须同时保留。

### [Shallow FFN Attention Substitution](https://arxiv.org/pdf/2311.10642v1)

v1 Tables 1–3 在小型机器翻译中按 encoder/decoder、self/cross 及替代宽度对照。部分 encoder 配置接近原 Transformer 的 BLEU，其他位置明显更弱；许多替代宽度的参数本来就超出原 Attention 层。四个翻译方向、时序范围与参数预算限制比较，没给一般注意力可省或服务提速证据。

### [DROC](https://arxiv.org/pdf/2311.10678v1)

v1 §§III–IV 和 Figs. 3–4 在实测桌面技能和多步骤任务中分别评一次纠正、累积的语言经验及取回。技能报告分轮次并以重复实验作误差条；不同任务复用程度不同，有些需人工继续纠正。经验是给策略的受限输入，不是对目标、空间或动作权限的现查证明；不据实验提供危险物体操作与开放环境执行流程。

### [Alternating Unimodal Adaptation](https://arxiv.org/pdf/2311.10707v1)

v1 §§3–4、Tables 1–3 和 Fig. 2 分开单模态更新、共享头的梯度调节和多模态融合。后者只在多路均参与融合时生效，不能拿融合分数声明单支路训练改善；遮去训练模态的实验和部署时模态缺失也是不同条件。多域均值仍须结合缺失比例、模态和种子评价，不推成任意信息缺失的通用解法。

### [Language Models can Solve Computer Tasks v3](https://arxiv.org/pdf/2303.17491v3)

[v2](https://arxiv.org/pdf/2303.17491v2) 已有带外部反馈的正向推理对照。v3 §4 与 App. Table 17 新增无外部反馈的同任务反侧：GSM8K zero-shot 77.95→72.83，zero-shot CoT 82.28→74.40；StrategyQA 的 zero-shot 48.42→48.81 是小幅反向例，不称全项下降。带 gold 反馈的 Table 1 不是部署时可默认得到的条件，不能和 Table 17 拼成线上净增益。现有 Ch80 已写对已正确候选的误拒会引入新错，缺可靠反馈时保原结果与有限重试；本修订不需改书。仅记录普通推理基准的非操作性结果。

### [CrossCodeEval v2](https://arxiv.org/pdf/2310.11248v2)

[v1](https://arxiv.org/pdf/2310.11248v1) §2.1 称 Python/Java/TypeScript/C# 为 661/365/442/510 个 repo，但同版 Table 1 已列 471/239/193/99；v2 §2.1 改为表的口径，不能解释为 v2 新剔除一轮。两版选集均明示与 The Stack 的 exact 单文件匹配可排除整仓；不是近重复过滤或所有模型训练人口查重。v2 Table 4/附录增加 OpenAI ada 检索对照并改报表分；使用 reference 的检索有额外真值可见性，不等普通线上。Ch66 已在污染条款中区分数据血缘、模型复述和运行时证据，并明确不从窄匹配认定无污染；不需改书。

## 5. 缺口与下一步

- **本窗终态保留项**：机构缺口按 §2 仅在恢复可定日目录或同版技术制品时定点重开；Git 分支结果不代机构原档。Seed 目录只重开缺失实体或具名原始目录；PixelDance 只有恢复能限定北京时间公开日的同版作者制品才重开，不由索引登记硬归本窗。混元按用户要求暂停，不恢复。保留项不用于正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Linnaeus（非本日作者）和主对话（核对实际整日报与终态）

结论：通过

[独立回执](../_sources/daily-20231121/CALIBRATION.md)重新取得同期三栏，逐项核 26 个候选的日期/确版、关键证据、反侧和 Books 处置；检查有技术变化或安全信号的排除、两代码兼容、Emu Video 去重，并对常规排除分层抽样。复核明确 Video-LLaVA 的仅视频数据基线、TabPFN 的实际章节及 CogVLM/ChatGLM3 的接口作用域；核 OpenAI 实体、Seed 11/12 和 Git 分支分页。#171 只记录隔离与监督评估。无 Books 实际写入或复现实验，外部缺口按 §5 隔离。

机器校验：V3 结构、窗口、候选和审阅标记通过，不替代独立复核。
