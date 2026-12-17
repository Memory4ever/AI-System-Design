# Daily Research — 2023-09-09

**规范：** V3
**窗口：** 2023-09-08 ～ 2023-09-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:26:12+08:00

## 1. 结论

恢复 288 条 New、46 条 Cross、192 条 Replacement 的 CS 原榜，按大模型搜索、多模态训练和生成、执行与评价定点筛选。25 个家族完成独立复核：原七项、14 条新稿、四个重要修订。MSViT 的组合对照在 v1 已有，保留公告事件但不重复纳入。Ch20 补入同一前向内层间读出改变本步采样的受限方案，已独立写后。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1,470 个 pubDate；9 月邻项为 09-06 DevDay 与 09-13 Dublin  | 已检查 | 限公开 RSS；预告/办公室新闻非机制 |
| SRC-ANTHROPIC | [研究最早第 1 页](https://www.anthropic.com/listing/research/sort-oldest/1)和[第 2 页](https://www.anthropic.com/listing/research/sort-oldest/2)各 24 条，2023-08-08 与 10-04 夹窗；[09-07 Claude Pro](https://www.anthropic.com/news/claude-pro)只作具名产品来源 | 已检查 | 仅签可枚举带日研究目录；历史 News 回放本次 429，不作全站阴性 |
| SRC-GOOGLE-AI | [Google Research 九月月档](https://research.google/blog/2023/09/)实见 10 个日期卡；[09-08 近似中位数博客](https://research.google/blog/differentially-private-median-and-more/)指回 STOC 2023 RSC，DP-SGD 为推论。 [DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)的 09-10 与 09-04 夹窗 | 受阻 | 博客与 DeepMind 可见日期已查；Google Research Publications [精确 CDX](https://web.archive.org/cdx/search/cdx?url=research.google/pubs%2F&matchType=exact&from=20230907&to=20230910&output=json&filter=statuscode:200)未得当窗目录 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)，标日序列涵盖 09-12 至 09-03；现行第 24 页从 09-10 跳至 09-06，未见 09-08 日期 | 已检查 | 目录日期不是论文首次公开；仅作限域定位 |
| SRC-QWEN | 已核 Qwen／Qwen-VL 主分支当窗分页；[859b4835b](https://github.com/QwenLM/Qwen-VL/commit/859b4835b.patch)只修改中英文 README 和 Colab 链接，不改运行、配置或评估协议。 | 已检查 | 只覆盖两个主分支；不外推全部权重/机构发布，不以示例卡容量作独立测试 |
| SRC-DEEPSEEK | [组织早期仓库](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=3)最早为 10-20；[公开仓库日期过滤](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+created%3A%3C%3D2023-09-08&per_page=20)为 0、非截断，官网双域同期 CDX 空 | 受阻 | 仓库切片已核；缺同期官方公开档或具名正文，不计机构零发布 |
| SRC-MOONSHOT | [默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-07T16%3A00%3A00Z&until=2023-09-08T16%3A00%3A00Z)有效 `currentOid=4501715…`，本窗提交分组空且无续页；另查现行 [Kimi Blog](https://platform.kimi.com/blog)作为来源边界 | 受阻 | 缺 2023 年同期站点发布档；有效分支空不证明没有部署 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 主分支精确窗](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-07T16%3A00%3A00Z&until=2023-09-08T16%3A00%3A00Z)有效 OID `cb8e8b4…`、分组空且无续页；[MathGLM v1](https://arxiv.org/html/2309.03241v1)作者含智谱，原榜 #29；Research 精确 CDX 有效空 | 受阻 | 具名论文有正命中；项目主线不能代机构 Research |
| SRC-BYTEDANCE-SEED | [现行 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)英文切片 11/11、无续页；09-09 AudioLDM 2 不是本窗公告；原榜具名 DiffusionEngine 的[较早作者项目页](https://github.com/Mettyz/DiffusionEngine/blob/705a18693e8917f150e74e4a3eefcadb0d5ef906/index.html)已有核心机制与结果 | 受阻 | type 2 技术博客接口空，不推同期博客无发布 |
| SRC-BAIDU-ERNIE | [默认 release/v1.5 精确窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-07T16%3A00%3A00Z&until=2023-09-08T16%3A00%3A00Z)有效 `currentOid=c5d8c03…`，本窗提交分组空且无续页；[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)未恢复本窗记录 | 受阻 | 后来的开源工程不能代同期机构研究档 |
| SRC-XIAOMI-MIMO | [官方 MiMo 发版仓](https://github.com/XiaomiMiMo/MiMo)所指 2025 开始的系列 | 不适用 | 不外推此前小米研究 |
| SRC-MINIMAX | [现行官方博客](https://www.minimax.io/blog)不能回填；中英文博客及早期 API 域的同期 CDX 有效空，[公开仓库日期过滤](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A%3C%3D2023-09-08&per_page=20)为 0、非截断 | 受阻 | 待同期作者正文或官方快照，不计机构零发布 |
| SRC-ARXIV | [CS 原榜](https://web.archive.org/web/20230908125216id_/https://arxiv.org/list/cs/new) 三段均 Fri, 8 Sep 23、288/46/192；按十二分类关注主题浏览标题、Cross 去重、重要 Replacement 固定前后版；[DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-09-07T16%3A00%3A00Z+TO+2023-09-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000)一页 707/707，限新稿查漏 | 已检查 | 不将全学科登记或原榜总量视为逐篇审阅；详细筛选见同日来源 |
| 补检：[HF Daily Papers](https://huggingface.co/api/daily_papers?date=2023-09-08) | 当日 12 条，下一页实取为空，无后续 Link；用来交叉定位原榜具名稿 | 已检查 | 聚合日非首发日 |
| SRC-LLAMA-CPP | [主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-07T16%3A00%3A00Z&until=2023-09-08T16%3A00%3A00Z)回 20 条、无续页，按主线提交事件 UTC 严格过滤 10 条；区分分配、兼容、算子及失败语义 | 已检查 | 不外推运行性能；#2995 合入为下一北京时间日 |

详见[当日本窗来源与日期停点](../_sources/daily-20230909/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DoLa](https://arxiv.org/abs/2309.03883v1) | 2023-09-08 | 用同一模型末层与动态选早层做概率对比，改变本步候选选择；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20 条件分布的对比](../../../../books/part-02-model/20-sampling.md#条件分布的对比组合与门控)，只补同次前向、多层读出与本步对比解码的成本和边界；已写后 |
| [多选位置偏差与 PriDe](https://arxiv.org/abs/2309.03882v1) | 2023-09-08 | 同题改排选项暴露 ID 先验；从少量置换估先验，再与选项内容分数分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；有无 logits 和校准人口须分开，不把先验估计作为通用纠正 |
| [OPRO](https://arxiv.org/abs/2309.03409v1) | 2023-09-08 | 把历史候选与外部评分反馈纳入下一次候选生成，形成可比较的黑盒提示优化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT`，[Ch74](../../../../books/part-07-agent/74-prompt.md) 的候选生成、评分与选优分账；不从胜出提示倒推完整搜索成本 |
| [InstructDiffusion](https://arxiv.org/abs/2309.03895v1) | 2023-09-08 | 感知与编辑共用可见像素输出介质，下游仍按任务解析；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；像素输出不替具名消费者的验收 |
| [FLM-101B](https://arxiv.org/abs/2309.03852v1) | 2023-09-08 | 用模型增长尝试搬移训练预算而非全程训练目标参数规模，成本需要按硬件、阶段和评价分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` Ch28；分阶段 FLOPs 是估算，不足以替同数据和任务验收 |
| [llama.cpp 09-08 主线变更](https://github.com/ggml-org/llama.cpp/pull/2603) | 2023-09-08 | 让 CPU 分配可选 HBM，且分别修正格式识别和 CUDA GLM RoPE 路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-GPU-MEMORY` Ch54；内存分配、格式与后端路径分验，不签实际吞吐 |
| [ProPainter v1](https://arxiv.org/html/2309.03897v1) | 2023-09-08 | 将长距离像素传播、特征对齐修正和稀疏时空补全拆开并做组合消融；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，限视频修复，不外推时序生成。 |
| [能量引导的数学树搜索 v1](https://arxiv.org/pdf/2309.03224v1) | 2023-09-08 | 冻结生成器，另外训练句级路径分数，用它选择继续展开的数学推导；2 + 2 + 1 = 5 | 标准完成 | 仅报告：`AGENT-PLANNING` Ch79 已能承载有评分的搜索，特定评分学习和预算结果不写成通用优势。 |
| [Relay Diffusion v1](https://arxiv.org/html/2309.03350v1) | 2023-09-08 | 在低、高分辨率采样间对齐交接噪声的频率结构，不把低清图只当独立高分辨率采样的条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；所核的是级联图像的特定交接与消融，不推广为通用分辨率无关采样。 |
| [DAPT v1](https://arxiv.org/html/2309.03406v1) | 2023-09-08 | 在固定视觉语言底座上分开推开类间文本提示与收拢类内视觉表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；类原型与域外结果限小样本分类配置。 |
| [SyncDreamer v1](https://arxiv.org/html/2309.03453v1) | 2023-09-08 | 扩散各视点的中间特征先回到共享三维表示，再回读各视锥，替换独立采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；固定相机和对象集合不构成一般三维可辨识性。 |
| [VidRD v1](https://arxiv.org/html/2309.03549v1) | 2023-09-08 | 循环扩帧复用上一片段的噪声和去噪轨迹，并把像素侧连续性留给单独训练的时序解码层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；只支持设定内续片，不承诺无限长或无需训练。 |
| [DropPos v1](https://arxiv.org/html/2309.03576v1) | 2023-09-08 | 将视觉自监督目标从恢复像素换成恢复部分丢弃的位置信息，并验位置代理与下游的冲突；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；限视觉预训练目标，不是新的运行期位置编码。 |
| [VQA 推理监督 v1](https://arxiv.org/html/2309.03726v1) | 2023-09-08 | 训练时把人工理由条件下的空间注意力蒸馏给问题侧，测试不供应理由；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；遮挡与注意力只提供受限的输入依赖诊断。 |
| [MathGLM v1](https://arxiv.org/html/2309.03241v1) | 2023-09-08 | 对照算术表达式与逐步监督，分开量化表达式正确和应用题最终答对；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-SFT` Ch29；限受测算术题及训练数据，不能替代工具或部署回归。 |
| [REBOOT v1](https://arxiv.org/html/2309.03322v1) | 2023-09-08 | 将任务间迁移放在 replay 初始数据而非只加载旧策略，另设真实复位消费者；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` Ch26；依受测几种物体和复位条件，不给一般在线控制保证。 |
| [Conformal Autoregressive Generation v1](https://arxiv.org/html/2309.03797v1) | 2023-09-08 | 区分对截断候选集再校准与逐步动态保留，以端到端序列覆盖约束解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-SAMPLING` Ch20；仅单参考目标、同分布校准及给定终止预算，不当自然语言事实正确保证。 |
| [FIND v1](https://arxiv.org/html/2309.03886v1) | 2023-09-08 | 用有可执行真值的合成函数分开验解释行为与字符串复刻，区分主动查询与已给例子；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；合成黑盒和独立单测不替生产内部因果解释。 |
| [Aurora v1](https://arxiv.org/html/2309.03904v1) | 2023-09-08 | 让 GAN 的全局文本条件引导各空间点的稀疏专家选择，而非将文本 token 作为路由单位；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MODEL-MOE` Ch21；空间路由是不同消费者，未验证语言 token 的负载或在线通信。 |
| [文本分布漂移 v1](https://arxiv.org/html/2309.03831v1) | 2023-09-08 | 把跨时段嵌入分布检验和给人工/重训的样本队列分开验证，而不只看报警曲线；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；私有生产切片不证明 MMD 对准确率的因果解释或跨任务阈值。 |
| [AV-Diff v1](https://arxiv.org/html/2309.03869v1) | 2023-09-08 | 按类文本生成融合特征供少样本分类器，分别验生成器、融合，以及已见／新类；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；只改变特定分类器的训练数据，不等于生成媒体或任意模态互补。 |
| [Kernelized Concept Erasure v4](https://arxiv.org/pdf/2201.12191v4) | 2023-09-08 | 重要修订：[v3](https://arxiv.org/pdf/2201.12191v3) 的二分类博弈式补齐负类项和损失符号；不重复评分 | 深入完成 | 仅报告：`MODEL-EMBEDDING` Ch12；校正此文方程，不推广为任意概念擦除保证。 |
| [BDIA v3](https://arxiv.org/pdf/2307.10829v3) | 2023-09-08 | 重要修订：对双向积分写出带 γ 的一般化和特例，新增显式 EDM 算法和条件 SD 对照；不重复评分 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；相同采样步数不等同网络求值或精确反演。 |
| [Transformers as SVM v2](https://arxiv.org/html/2308.16898v2) | 2023-09-08 | 重要修订：对 [v1](https://arxiv.org/pdf/2308.16898v1) 的定理声明与新增证明收窄使用条件；不重复评分 | 深入完成 | 仅报告：`MODEL-SELF-ATTENTION` Ch14；只修订引用的理论条件，不改工程注意力设计。 |
| [Neural Image Compression v2](https://arxiv.org/html/2309.02855v2) | 2023-09-08 | 重要修订：相对 [v1](https://arxiv.org/pdf/2309.02855v1) 改写高质量档 SymEG 的变换开关，影响对照归因；不重复评分 | 深入完成 | 仅报告：`INFER-GPU-MEMORY` Ch54；限被测卷积图像 codec，不借带宽比例下结论给模型服务。 |

## 4. 证据与知识整合

本节是作者侧确版材料及可采用上限，不代替独立校准。

### [DoLa](https://arxiv.org/abs/2309.03883v1)

[v1 §§2–4、Tables 3–4/6](https://arxiv.org/html/2309.03883v1#S2)：同一 forward 的早层用末端词表头读出；每 token 从验证选定的层桶按分歧选层，对其与末层的分布差施加可行词候选约束，不跳过模型层也不新增事实源。静态／随机层、重复惩罚和算法本体是不同消融，MPT-7B 的 GSM8K 是反例；延迟是 greedy 每 token 局部开销，不是完整服务。Ch20 把它与层间 JSD 用来调下一步注入的方案分开，非作者已核实际段落只签本步重赋权与额外计算。

### [多选位置偏差与 PriDe](https://arxiv.org/abs/2309.03882v1)

[v1 §§2–4、Fig. 4、App. E Tables 4–6](https://arxiv.org/html/2309.03882v1#S2)用校准子集的置换估选项 ID 先验，再在其余人群上拆分标签与内容倾向；同时报告分位置召回散度与准确率。无 logits 的 GPT-3.5 使用重复采样近似，调用费用与有 logits 路径不可混称；从测试人口取校准子集且同样去偏计费，不是跨域免费迁移。仅采用防御性评测任务的反事实与偏置校准，不提取对抗利用。

### [OPRO](https://arxiv.org/abs/2309.03409v1)

[v1 §§2、5，Tables 4–6](https://arxiv.org/html/2309.03409v1#S5)分生成候选的 optimizer 和按任务实测的 scorer，meta-prompt 带历史候选及分数；搜索用训练子样本，但表 4 报各模型组合的最高测试结果，不是先锁定单一提示再测试。表 6 两个获选提示在 AQuA 都胜各自表列基线，不能反过来当失败例；也不说明任意提示位置或 scorer 可迁移。重复生成与评分须记入搜索账，不能以最终单提示说明等预算下优于替代搜索。

### [InstructDiffusion](https://arxiv.org/abs/2309.03895v1)

[v1 §§3–4、Tables 1–6](https://arxiv.org/html/2309.03895v1#S3)将分割、关键点、图像编辑监督为有标记的目标图：统一的是模型输出介质，消费者仍要读颜色、区域、坐标而非从好看的图直接取真值。关键点表用真实框，并经轻量 U-Net 将输出图转为热图；分割 cIoU 与语义 mcIoU、编辑评分分账。扩散采样与任务解析有费用，不能由各任务能出图签任意下游识别接口。

### [FLM-101B](https://arxiv.org/abs/2309.03852v1)

[v1 §§2.4、4.1、4.4，Tables 1–2/5](https://arxiv.org/html/2309.03852v1#S4)把大部分数据放在较小阶段，增长模型后适配；各阶尺寸、训练数据量和并行形态一起变化。与外部模型用估算 FLOPs 对齐不是同数据、同完整训练规模的因果反事实，较后阶段表现上升不证明更省钱或不会遗忘；若干能力评价只取题库子集，IQ 命名不替实际任务验收。只保留“何时支付大模型计算”是设计变量。

### [llama.cpp 09-08 主线变更](https://github.com/ggml-org/llama.cpp/pull/2603)

[HBM #2603](https://github.com/ggml-org/llama.cpp/commit/7f412dab9c8801f5d37904f7dce1faf4c2b43b42.patch)引入可选分配和 mmap 路径取舍；[#3048](https://github.com/ggml-org/llama.cpp/commit/6336d834ec7bff3e93e24182c0f609d2f2bdce26.patch)将合法的零值 F32 ftype 与字段缺失分开；[#3082](https://github.com/ggml-org/llama.cpp/pull/3082)改变 GLM RoPE CUDA 选择。同窗 [#3075](https://github.com/ggml-org/llama.cpp/commit/ebc96086af49fe70108cafcea6ab4bebd658a41a.patch)把 POSIX 映射失败的 `MAP_FAILED` 归一为调用方使用的 `NULL`；这是错误处理契约，不重评分，不把静态差分当运行验证。需按各路径验证数值与配置，不能合并成一条提速。

### [ProPainter v1](https://arxiv.org/html/2309.03897v1)

§§3–4、Tables 1–3：像素域传播可直接搬较远可见信息，特征域用可学习对齐适应错位，之后再用稀疏时空注意力补洞；对照分开去除两路传播和稀疏层，不从最终指标把收益全归给稀疏算子。FLOPs 用固定的较短窗口计，完整时延含流估计与补全；遮挡、大运动与错误流使传播失败，结果仅支持受测修复任务，不能保证长视频生成的一致性。

### [能量引导的数学树搜索 v1](https://arxiv.org/pdf/2309.03224v1)

§§3.1–3.4、Table 1：冻结生成器不等于零训练；能量头从参考推导和生成的负例学习路径分数，MCTS 以推导句为展开单位。GSM8K 单路径指标从 greedy 41.90 到最佳 MCTS 列 52.23，十路多数投票却是 52.84；路径数也不等于解码调用或搜索节点预算。采用“给搜索额外的可学分数”，不采用等预算必胜或推导被验证的结论。

### [Relay Diffusion v1](https://arxiv.org/html/2309.03350v1)

§§2–3、§4.3 Fig. 4 和 Table 3：低分辨率估计经上采样／模糊进入高分辨率阶段，块内相关噪声使两个阶段的频带更匹配，随后再恢复高频；不是用低清结果条件化一条完全重启的高分辨率轨迹。ImageNet 256 的采样随机性扫描，FID 从 `η=0` 的 5.65 到 `η=0.20` 的 5.27，升至 `η=0.50` 又为 9.17；块噪声消融的训练早期收敛更慢。保留交接设计，不将特定噪声比例、主干或分辨率上的效果外推。

### [DAPT v1](https://arxiv.org/html/2309.03406v1)

§§3–4.3、Tables 3/5：底座固定，联合训练文本和视觉 prompts；用类间损失分离文本类表示，用少样本图像原型约束类内视觉分布。Table 5 对联合提示基线分别加两种损失，不能把收益全归于同时打开两个分支；Table 3 对 VPT 的源 ImageNet 为 72.20 对 69.31，但 ImageNet-R 为 75.75 对 75.81，ImageNet-A 又略低于 CoOp。只采用“分开验类内、类间约束”，不写作域外一致获益。

### [SyncDreamer v1](https://arxiv.org/html/2309.03453v1)

§3、§4 Tables 1–2：同一步从各视图特征构造共享空间体积，由对应视锥回读后共同去噪；区别于逐视图调用 Zero123。GSO 的 PSNR 18.93→20.05、COLMAP 点数 95→1123，但 RealFusion 的点数 4010 而 PSNR 更低，点数不是单独的几何真值。相机按预设视点生成、输入仰角要估计，后续表面重建另有模型和耗时；不承诺任意相机或找回真实背面。

### [VidRD v1](https://arxiv.org/html/2309.03549v1)

§4 Alg. 1、§5.3 Fig. 9：续片的起始噪声与提示帧更新分别保留上一片段信息，解码器另加并微调时序层。多带提示帧或加强去噪引导可使常用指标变好，但作者观察到更容易陷入跨片段内容循环，FVD/IS 未能测出这一失败。不同于 Relay 的空间分辨率转换，只限时序片段交接，不当通用缓存或复用收益。

### [DropPos v1](https://arxiv.org/html/2309.03576v1)

§3、§4.2 Tables 1–4：先遮掉像素 patch，再对部分可见 patch 移除位置嵌入，从外观和仍可见上下文分类原位置；局部位置平滑及重建权重处理长得相同的 patch，不要求逐个精确定位。Table 3 不平滑的位置准确率 88.81 高于 `1→0` 的 87.83，但 COCO box AP 40.32 低于 42.14；有利代理不保证下游。只保留训练目标与对照。

### [VQA 推理监督 v1](https://arxiv.org/html/2309.03726v1)

§§3–4、Tables 1–2：用正确人工理由得到空间注意力教师，固定理由侧后让问题侧在答案损失之外拟合该分布；测试仅问题与图像，不混成推理文本生成。VCR 验证集 61.2→63.9；遮挡目标时两组分别降 1.9 和 2.8 点，支持受测模型更多依赖被遮输入，不证明每个注意力峰都构成因果解释；没有独立域外任务对照。

### [MathGLM v1](https://arxiv.org/html/2309.03241v1)

§§3–4、Tables 8–9：加算术和分步解答监督，不靠推理服务外部计算器。Ape210K 同 GLM-10B 微调加入分步监督后，最终答案 41.24%→58.68%，但表达式 71.38%→69.08%；GPT-4 对照答案 59.57%，没有该表的表达式分数。结构化任务输出和最终消费结果须分别验；不把算术模板或中文测试人口外推成数学通用可靠性。

### [REBOOT v1](https://arxiv.org/html/2309.03322v1)

§§4–6、Figs. 5/8、App. C/F：收集到的旧任务交互可预置 online RL 的 replay，而不要求直接迁移旧策略参数；行为克隆复位与目标奖励是不同环节。T-pipe 到 60% 成功约 6 小时对 13 小时；球形物体所有方法未超过 30%，球的复位成功约 36.7%。Appendix C 有同物体的策略初始化反侧；原有数据采集和训练复位另计，不把局部训练提速当部署技能广度或控制 SLO。

### [Conformal Autoregressive Generation v1](https://arxiv.org/html/2309.03797v1)

§§3–5、Props. 1/3、Table 1 加法项：对固定 beam 再校准只保证真值在 beam 内时的条件覆盖；T5 加法 5-beam 的条件覆盖 0.950，全局实测仅 0.913。另一做法在每步校准阈值并全量保留过阈前缀，序列界取决于终止长度，而且要求与校准集可交换；另设硬宽度上限不能直接继承证明。只取算术和抽象覆盖条件，不将重复重采样当生产保证或单条输出置信度。

### [FIND v1](https://arxiv.org/html/2309.03886v1)

§§2.1–2.3、§3 Table 2：构造有函数真值的黑盒，让解释在另取输入上接受可执行行为评分，避免把相似文案当真值。GPT-4 的字符串单测 0.82 而代码精确匹配 0.23，两种验收身份不能混；只给人工选例的模式在实体函数 0.89 对无例主动 0.56，但关系函数 0.74 对 0.78。主动交互要计查询预算，人工例子也有信息成本；不外推真实神经元的唯一解释或因果性。

### [Aurora v1](https://arxiv.org/html/2309.03904v1)

§§3.2–3.3、§4.4 Fig. 6 / Table 1：卷积生成骨干里按空间特征点选专家，路由受融合文本的全局潜变量影响；跨注意力的词序列条件仍是另一条路径。v1 只在 64² 比较，COCO 零样本 FID 6.45 对 StyleGAN-T 7.30；参数量、训练人口和生成主干不等，图里的聚类不能当负载平衡或质量因果。作者还指出邻近特征不连续的风险；不宣称稀疏选择等于部署净提速。

### [文本分布漂移 v1](https://arxiv.org/html/2309.03831v1)

§§2–3.3、Table 2 / Fig. 3：用编码器固定参考与生产窗口的比较对象，核 MMD 判有无漂移，再截取高漂移数据用于重训；报警和后续消费是两个试验。私有 held-out false-accept 切片为 73.15→59.68，另一个聚类偏差基线是 61.85；这不是全流量接受率。合成类比例偏移试验只表明对该类变化敏感，未证明漂移来源等于错误根因或阈值可迁移。

### [AV-Diff v1](https://arxiv.org/html/2309.03869v1)

§§4–5.3、Tables 3–5：跨时序的音／画先融合成表示，扩散按文本描述为新类补训练特征，不生成像素或波形；另一层再训练分类器。ActivityNet 5-shot 的扩散合成 HM/FSL 26.96/23.00，对同任务 GAN 合成 25.10/21.35；VGGSound 的仅音频基线在 FSL 可以更好。新旧类的指标分开，不能把任务标签的收益当音视频生成保真或更多模态总有利。

### [Kernelized Concept Erasure v4](https://arxiv.org/pdf/2201.12191v4)

固定 [v3](https://arxiv.org/pdf/2201.12191v3) 和 v4 PDF p.2 Eq. (2)：v3 印出只有正类的对数项，v4 加上 `(1−y) log(1/(1+exp(θᵀPx)))`，并在求和外显式写负号，与二分类负对数似然方向一致。若按旧印文直接理解，负类不进入目标；只采用这项文本纠正，不据此断言旧实验实现有同一错误，也不认证擦除后所有信息均不可恢复。

原候选 [MSViT v2](https://arxiv.org/pdf/2307.02321v2)保留 **2023-09-08** 的 Replacement 事件与去重依据：v1 已含混尺度输入及中层裁剪的组合对照，不重计，不进 Books。

### [BDIA v3](https://arxiv.org/pdf/2307.10829v3)

[v2](https://arxiv.org/pdf/2307.10829v2) 已有时间对称与 EDM 的 CIFAR-10 35 NFE 对照，不重计 FID 1.85→1.79。v3 §§3–4、6.1 的可用差额是积分权重 γ 的一般化、γ=1 的相邻步交换特例、显式的 BDIA-EDM 算法与条件 Stable Diffusion 对照。后者比较同为 10 个采样步，不据此推等 NFE、墙钟或精确反演；对原文数值只认其各自配置。

### [Transformers as SVM v2](https://arxiv.org/html/2308.16898v2)

[v1](https://arxiv.org/pdf/2308.16898v1) 的 §3 Theorem 2 已有核范数与 Frobenius 范数的区分；v2 该定理的印文从只列 Assumption A(i)/(iii) 改为整个 A，明确包含有界区间上的导数有界条件，仍要求优化 token 唯一、约束可行；全局正则路径不等于任意梯度流。v2 §4 Theorem 4 的全局 GD 条件还约束非最优 token 的分数差，局部方向未一般化。不把旧主结论重列，也不将这条技术条件改写成任意多层 Transformer 与 SVM 等价。

### [Neural Image Compression v2](https://arxiv.org/html/2309.02855v2)

[v1](https://arxiv.org/pdf/2309.02855v1) 与 v2 补充 §5.3.2、Tables 6–7 的同项对照：旧文将 SymEG Q4–Q6 写作把一阶 `1×1` 变换替换为 `T1`，新文写关闭该变换。在报告编码带宽与率失真差值时须按新配置解释，表值未由此次修订扩大到其它模型。不把静态配置纠错、激活流量与运行时总能耗混为一项。

## 5. 缺口与下一步

- 本窗终态保留项：DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 缺同期官方技术档，Google Research Publications 的同期 CDX 未得原件；§2 的项目仓、具名论文及现行日期切片不能替代。只有同窗官方目录、带日作者正文或等价制品才能定点重开；不用于正面证据、不进入 Books、不支持无遗漏断言。Anthropic 不由所查研究目录推全站零发布；混元依授权暂停。

窗外校正：[#2995 原始 PR 元数据](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2995)的合入为 09-08 16:01:05Z，即北京 09-09 00:01:05；仅见 [09-10 日报](../10/README.md#4-证据与知识整合)，不计本窗事件。

## 6. 复核

复核者：Hegel（独立核原七项、14 项追加、五个拟采用版本和 Ch20 实际段落），Codex（原榜、来源和更正的终稿）；不复签各自正文。

结论：通过

- 按原榜标题和编号复点 20 个 New，五个 Replacement 中 MSViT 去重、其余四个只保确版差额。OPRO 不把胜过各自基线的 AQuA 当反例；InstructDiffusion 区分输出像素、真框与热图读口；BDIA 不重记 v2 的 35 NFE 实测。DoLa 实际章段区分同一次前向的投影、本步选择与下一步注入，并保反例及费用。
- 分层排除取了 ImageBind-LLM、DiffusionEngine、DEVA 旧仓、Google 博文原稿及主线工程日界；#3075 只采静态失败值合同，#2995 留次窗。未把目录和归档缺件认作无发布。V3 结构校验通过。
