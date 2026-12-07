# Daily Research — 2024-10-23

**规范：** V3
**窗口：** 2024-10-22 ～ 2024-10-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T01:04:47+08:00

## 1. 结论

- 截图进入模型后，提议 UI 动作与获准执行仍要分别判定。Anthropic 新 Sonnet 和计算机操作 beta 在本窗分别具公开原证；桌面任务在同时改变交互次数与提示后出现平均改善和 OS 子类退步。SDK、托管通道和后到 Haiku 各按实际角色计。
- 省显存可以改变权重驻留、KV 表示或重算选择。M2Cache 按实际权重访问分层，EPIC 定点重算拼接边缘，残差向量码本另计重建支出。16GB 等特定配置和理论字节均不能直接换成服务吞吐。
- 校准要保对照人群。PPE 把人偏好／客观正确性和后训练结果区分，RM-Bench 检验细差是否被风格遮盖，TrainCounts 检验重复采样覆盖能否由答案偏频解释。

原 cs 日榜实际显示 New 842、Cross 109、Replacement 550。本稿有 89 个候选与修订家族，其中 63 个榜内 v1，22 个旧 ID 实质修订，4 个机构及项目事件。证据 65 深入、24 标准。Books 1 整合、8 已有覆盖、80 仅报告、0 待采用审阅。[来源原证](../_sources/daily-20241023/SOURCE_EVIDENCE.md)、[原榜身份和判断](../_sources/daily-20241023/PAPER_NOTES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)和 Python 上传。 | 受阻 | 10-22 具名合作与交流新闻非技术；1.52.1 wheel BJT 10-23。完整旧研究日档不可见。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API 历史](https://platform.claude.com/docs/en/release-notes/overview)、同期公告／研究文、精确 October Addendum 和 SDK。 | 已检查 | 原回放已证 Sonnet 与 beta 当日公开；Haiku 预告、后到工件分日期。仅覆盖所列原件。 |
| SRC-GOOGLE-AI | [DeepMind 原 p4](https://deepmind.google/research/publications/page/4/)／[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024) 与 Gemini/Vertex 变更。 | 受阻 | DeepVariant 是暂缓领域，Vertex Anthropic 属托管，直接作者文章下一个北京时间窗；未恢复精确 Google Research 日档。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[FAIR Blog p10](https://ai.meta.com/blog/?page=10)、10 月工程目录、Llama Stack 与 Models 实包和具名 PR。 | 受阻 | 两 wheel 可对照且实际入选；Llama 使用案例未证新机制；机构原始日目录仍缺。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/)、[p6](https://qwenlm.github.io/page/6/) 与 Qwen2.5／Qwen2-VL 主线及具名现有 checkpoint。 | 已检查 | 所见公开窗段未给技术发布或权重角色改变。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、V2 最新主线及 Janus 三具名代码文件。 | 已检查 | 只见 Janus 同一模型的服务包装，真实 evaluation code 次日，未判新模型。 |
| SRC-MOONSHOT | [Kimi](https://platform.kimi.com/blog) 与[更新日志](https://platform.kimi.com/blog/posts/changelog)09-30→11-04，作者公开 GitHub 早项目。 | 已检查 | 所见窗段未证技术增量。 |
| SRC-TENCENT-HUNYUAN | 用户停止整源与已识别同身份。 | 受阻 | 只有用户解除后才能定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) p1–2、新闻 p3、平台发布、GLM-4 与 CogVideo 主线及 LongReward 精确权重卡。 | 受阻 | GLM 主干空，Cog #434 实属前窗，LongReward 仅完成工件角色；历史研究日档缺。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及 2024 Article 两类型页 0/20/40/60。 | 受阻 | 实返 47/2 对象与目录总量字段不等，不能重建当日机构列表。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者 releases](https://github.com/PaddlePaddle/ERNIE/releases)和实际默认 release/v1.5 日期片。 | 受阻 | 默认分支所见范围空，缺旧技术目录。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、原 GitHub 与 [首份原报告](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 该项目当期未发布。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、Agent Tech Blog、News p8–10。 | 受阻 | 可见夹界没有本窗技术稿，海螺案例页面日期在下一窗。 |
| SRC-ARXIV | [原 cs New/Cross/Replacement](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new)、日程、指定类别与题摘、旧/新精确版，另以 DOI/OAI 查漏。 | 已检查 | 原 842/109/550，指定类关联 712/80/440，依主题筛；不把类别总数当研究闭环。 |
| SRC-OPENREVIEW | 仅核榜单现列出的 NeurIPS/TACL 等角色，原文无必须新开论坛证据。 | 未触发 | 用户停止与已知验证限制维持。 |
| 表外：[Genmo](https://www.genmo.ai/blog/mochi-1-a-new-sota-in-open-text-to-video) | Mochi 1 发布、早 Git 实现和 HF 上传。 | 已检查 | 480p 预览，原图像／视频对照有限。 |
| 表外：[Stability AI](https://stability.ai/news-updates/introducing-stable-diffusion-3-5) | Large/Turbo 作者公告和早 reference 代码。 | 受阻 | 官方发布正文／代码可用，HF gated 历史 401 停。Medium 另日。 |
| 补检：[DataCite](https://api.datacite.org/dois) | arxiv.content 登记两页 1,599 条与 cs 原榜和 OAI 同日期；版本只绑定 exact identity。 | 已检查 | 指定类的补检身份均在原榜，登记时间不当公告时分。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [多模态数学习题的视觉依赖需和算术难度分开](https://arxiv.org/html/2410.14702v1) | 2024-10-22 | 多模态数学习题的视觉依赖需和算术难度分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限现有题源及视觉依赖标注 |
| [Transformer 编译构造的可判定前提](https://arxiv.org/html/2410.14706v1) | 2024-10-22 | Transformer 编译构造的可判定前提。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受限语言的存在性构造 |
| [量化残差改变 LoRA 初始化的最优低秩方向](https://arxiv.org/html/2410.14713v1) | 2024-10-22 | 量化残差改变 LoRA 初始化的最优低秩方向。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#量化误差反向精度与动态噪声分别出账) |
| [CycleQD 按技能保留多目标模型种群](https://arxiv.org/html/2410.14735v1) | 2024-10-22 | CycleQD 按技能保留多目标模型种群。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 仅限隔离任务的模型合并与选择 |
| [M2Cache 将稀疏权重精度与实际换入分层](https://arxiv.org/html/2410.14740v1) | 2024-10-22 | M2Cache 将稀疏权重精度与实际换入分层。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 特定 GPU–主机–SSD 路径的原型 |
| [用户建议正确率会移位概率校准](https://arxiv.org/html/2410.14746v1) | 2024-10-22 | 用户建议正确率会移位概率校准。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [联合训练的类别扩散可以坍缩嵌入尺度](https://arxiv.org/html/2410.14758v1) | 2024-10-22 | 联合训练的类别扩散可以坍缩嵌入尺度。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 理论假设与有限分类生成实验 |
| [DistRL 让采集、过期轨迹和中心训练分责](https://arxiv.org/html/2410.14803v1) | 2024-10-22 | DistRL 让采集、过期轨迹和中心训练分责。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 限定移动端任务和策略滞后 |
| [联邦剪枝必须在缺失坐标上合并贡献权](https://arxiv.org/html/2410.14852v1) | 2024-10-22 | 联邦剪枝必须在缺失坐标上合并贡献权。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定联邦人口与剪枝坐标 |
| [受约束规划先让外部验证器判定已声明规则](https://arxiv.org/html/2410.14865v1) | 2024-10-22 | 受约束规划先让外部验证器判定已声明规则。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 仅采受控规则验证 |
| [从扩散动作样本的不一致量估计需要干预](https://arxiv.org/html/2410.14868v1) | 2024-10-22 | 从扩散动作样本的不一致量估计需要干预。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定示范域与干预定义 |
| [PPE 将偏好代理与真实训练结果配对](https://arxiv.org/html/2410.14872v1) | 2024-10-22 | PPE 将偏好代理与真实训练结果配对。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口) |
| [SiDA 让蒸馏教师偏差由真实样本项约束](https://arxiv.org/html/2410.14919v1) | 2024-10-22 | SiDA 让蒸馏教师偏差由真实样本项约束。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 给定教师和真实样本的蒸馏配方 |
| [CAGE 让条件视觉历史压缩而不偷看后帧](https://arxiv.org/html/2410.14974v1) | 2024-10-22 | CAGE 让条件视觉历史压缩而不偷看后帧。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 限定视觉采集和任务台架 |
| [OoD 判别需要把图像候选概念和最终评分拆开](https://arxiv.org/html/2410.14975v1) | 2024-10-22 | OoD 判别需要把图像候选概念和最终评分拆开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受限视觉分布的候选代理 |
| [DM-Codec 将语音重建和两种教师表征分开](https://arxiv.org/html/2410.15017v1) | 2024-10-22 | DM-Codec 将语音重建和两种教师表征分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 给定码率及教师的对照 |
| [MBR 推导要区分伪参考的偏差和候选多样性](https://arxiv.org/html/2410.15021v1) | 2024-10-22 | MBR 推导要区分伪参考的偏差和候选多样性。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 固定效用假设和译文样本 |
| [按相关图像集合学习可变条件生成](https://arxiv.org/html/2410.15027v1) | 2024-10-22 | 按相关图像集合学习可变条件生成。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 受训练图组与条件组合约束 |
| [检索证据不完整、冲突与拒答应分开](https://arxiv.org/html/2410.15107v1) | 2024-10-22 | 检索证据不完整、冲突与拒答应分开。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 限正常问答的证据充分性评价 |
| [训练 reward 的失效与推理搜索效果分责](https://arxiv.org/html/2410.15115v1) | 2024-10-22 | 训练 reward 的失效与推理搜索效果分责。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 特定奖励目标与搜索诊断 |
| [高亮压缩需看信息边界与抽取损失](https://arxiv.org/html/2410.15116v1) | 2024-10-22 | 高亮压缩需看信息边界与抽取损失。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有原文回读的压缩配置 |
| [合成数据的主题多样性代理须跨训练阶段核](https://arxiv.org/html/2410.15226v1) | 2024-10-22 | 合成数据的主题多样性代理须跨训练阶段核。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 按给定聚类代理及训练人口 |
| [跨 CPU→GPU TEE 的防护边界和吞吐单测](https://arxiv.org/html/2410.15240v1) | 2024-10-22 | 跨 CPU→GPU TEE 的防护边界和吞吐单测。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 特定信任模型与 CPU/GPU 设备 |
| [跨层 KV 共享和 latent 量化分别改变状态容量](https://arxiv.org/html/2410.15252v1) | 2024-10-22 | 跨层 KV 共享和 latent 量化分别改变状态容量。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先判断哪一种状态超出容量再选择-tp-或-kv-compression) |
| [RAG 压缩必须保留跨文档原命题](https://arxiv.org/html/2410.15277v1) | 2024-10-22 | RAG 压缩必须保留跨文档原命题。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 特定问答人口中的命题压缩 |
| [训练批评需要把原判断和后续修复结局分开](https://arxiv.org/html/2410.15287v1) | 2024-10-22 | 训练批评需要把原判断和后续修复结局分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限批评任务与反馈量尺 |
| [固定每个边界预算修复拼接 KV](https://arxiv.org/html/2410.15332v1) | 2024-10-22 | 固定每个边界预算修复拼接 KV。3 + 2 + 2 = 7 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#任意-chunk-复用必须先修复-position-与-conditioning-seam) |
| [CROPE 将文化识别和图文条件帮助分开](https://arxiv.org/html/2410.15453v1) | 2024-10-22 | CROPE 将文化识别和图文条件帮助分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 在所用文化标注和题型内 |
| [猜常见答案的基线可解释部分多采样覆盖](https://arxiv.org/html/2410.15466v1) | 2024-10-22 | 猜常见答案的基线可解释部分多采样覆盖。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#增加采样可以提高-coverage却不保证-selection-改善) |
| [4-bit 分片通信以权重差和梯度各走一条路径](https://arxiv.org/html/2410.15526v1) | 2024-10-22 | 4-bit 分片通信以权重差和梯度各走一条路径。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 限定拓扑与优化器的原型 |
| [对照 attention 秩塌缩与梯度消失的不同信号](https://arxiv.org/html/2410.15578v1) | 2024-10-22 | 对照 attention 秩塌缩与梯度消失的不同信号。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 原理论假设及归一化对照 |
| [乘法中读出部分乘积不证明模型实际使用](https://arxiv.org/html/2410.15580v1) | 2024-10-22 | 乘法中读出部分乘积不证明模型实际使用。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 特定数字表示的机制诊断 |
| [概念去除要计相邻普通概念的误伤](https://arxiv.org/html/2410.15618v1) | 2024-10-22 | 概念去除要计相邻普通概念的误伤。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 仅采普通概念的保留反证 |
| [DRAM-PIM 的近邻搜索先限制实际要访问的分块](https://arxiv.org/html/2410.15621v1) | 2024-10-22 | DRAM-PIM 的近邻搜索先限制实际要访问的分块。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 特定 PIM 内存路径及 recall 对照 |
| [分域训练后合并可作配方近似预筛](https://arxiv.org/html/2410.15661v1) | 2024-10-22 | 分域训练后合并可作配方近似预筛。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 语料组合的近似成本预筛 |
| [逐组 KV 残差码本要分层计实际成本](https://arxiv.org/html/2410.15704v1) | 2024-10-22 | 逐组 KV 残差码本要分层计实际成本。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩索引与共享必须提交同一个-kv-identity) |
| [知识冲突的披露需求本身改变评价](https://arxiv.org/html/2410.15737v1) | 2024-10-22 | 知识冲突的披露需求本身改变评价。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 受控来源冲突和证据披露 |
| [多操作数算术的位置耦合分位数与个数](https://arxiv.org/html/2410.15787v1) | 2024-10-22 | 多操作数算术的位置耦合分位数与个数。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 限定输入格式和单层构造 |
| [RoPE 位移仍需看不同距离段的实测退化](https://arxiv.org/html/2410.15859v1) | 2024-10-22 | RoPE 位移仍需看不同距离段的实测退化。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 受测上下文及分段距离条件 |
| [软标签的压缩需要计算保存和读取成本](https://arxiv.org/html/2410.15919v1) | 2024-10-22 | 软标签的压缩需要计算保存和读取成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 特定软标签尺寸与受测数据 |
| [视觉顺序和可见 mask 会改变幻觉指标](https://arxiv.org/html/2410.15926v1) | 2024-10-22 | 视觉顺序和可见 mask 会改变幻觉指标。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受测视觉词元及掩码对照 |
| [相机控制在视频扩散里用极线约束可见候选](https://arxiv.org/html/2410.15957v1) | 2024-10-22 | 相机控制在视频扩散里用极线约束可见候选。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 需既有相机位姿与场景约束 |
| [VLA 动作头需要保跨机器人连续动作的动作域](https://arxiv.org/html/2410.15959v1) | 2024-10-22 | VLA 动作头需要保跨机器人连续动作的动作域。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 限定观察和动作台架 |
| [显式概率文本仍会被 token logits 表错](https://arxiv.org/html/2410.16007v1) | 2024-10-22 | 显式概率文本仍会被 token logits 表错。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从标签或数字读出概率时先固定完整候选事件) |
| [多社群偏好需要和单一平均目标作对照](https://arxiv.org/html/2410.16027v1) | 2024-10-22 | 多社群偏好需要和单一平均目标作对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 特定社群评价人口 |
| [用树前缀共享降低 Best-of-N 的重复生成](https://arxiv.org/html/2410.16033v1) | 2024-10-22 | 用树前缀共享降低 Best-of-N 的重复生成。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 受控生成树及评分器预算 |
| [语音回合何时接话需要独立评价](https://arxiv.org/html/2410.16044v1) | 2024-10-22 | 语音回合何时接话需要独立评价。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定语音和交接标签人口 |
| [残差流能区分冲突时模型跟随哪份知识](https://arxiv.org/html/2410.16090v1) | 2024-10-22 | 残差流能区分冲突时模型跟随哪份知识。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 受控冲突样本的表示读出 |
| [推理路由需要把策略选择质量与解题质量拆开](https://arxiv.org/html/2410.16128v1) | 2024-10-22 | 推理路由需要把策略选择质量与解题质量拆开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定可选策略及配对任务 |
| [幅度剪枝之外要验证 V:N:M 能被稀疏 kernel 消费](https://arxiv.org/html/2410.16135v1) | 2024-10-22 | 幅度剪枝之外要验证 V:N:M 能被稀疏 kernel 消费。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · GPU 形状与稀疏消费接口 |
| [BitNet 公开技术稿分开编码、查表和实际线程序列](https://arxiv.org/html/2410.16144v1) | 2024-10-22 | BitNet 公开技术稿分开编码、查表和实际线程序列。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 原已公开代码的限定技术对照 |
| [图像扩散转视频逆问题需验证跨帧变换等变](https://arxiv.org/html/2410.16152v1) | 2024-10-22 | 图像扩散转视频逆问题需验证跨帧变换等变。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 限定跨帧条件与逆任务 |
| [统一视觉 grounding 与问答仍需检查多任务竞争](https://arxiv.org/html/2410.16163v1) | 2024-10-22 | 统一视觉 grounding 与问答仍需检查多任务竞争。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 给定多任务数据及视觉密度 |
| [主动忘却输出相关层可降低跨语言迁移依赖](https://arxiv.org/html/2410.16168v1) | 2024-10-22 | 主动忘却输出相关层可降低跨语言迁移依赖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 特定词表和迁移人口 |
| [奖励模型应对正确性细差和风格风向分开](https://arxiv.org/html/2410.16184v1) | 2024-10-22 | 奖励模型应对正确性细差和风格风向分开。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口) |
| [预训练蒸馏的 teacher logits 整形受规模约束](https://arxiv.org/html/2410.16215v1) | 2024-10-22 | 预训练蒸馏的 teacher logits 整形受规模约束。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 同语料下的底座和训练预算 |
| [手绘原型评估要分视觉重建与交互修改](https://arxiv.org/html/2410.16232v1) | 2024-10-22 | 手绘原型评估要分视觉重建与交互修改。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 离线 UI 重建和直接交互条件 |
| [逐词长解释增强需核监督机制与额外 token](https://arxiv.org/html/2410.16235v1) | 2024-10-22 | 逐词长解释增强需核监督机制与额外 token。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 附加教师解释的有限证据 |
| [小多模态学生的视觉桥接与蒸馏阶段有独立误差](https://arxiv.org/html/2410.16236v1) | 2024-10-22 | 小多模态学生的视觉桥接与蒸馏阶段有独立误差。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 已测试的教师与视觉桥接 |
| [图像 AR 的 tokenizer 分布与训练预测对象要同时校](https://arxiv.org/html/2410.16257v1) | 2024-10-22 | 图像 AR 的 tokenizer 分布与训练预测对象要同时校。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 受编码和计算预算约束 |
| [小型视觉塔部署与任务迁移不能靠统一平均代替](https://arxiv.org/html/2410.16261v1) | 2024-10-22 | 小型视觉塔部署与任务迁移不能靠统一平均代替。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定视觉塔适配与下游任务 |
| [音频问答应给真正需要听原声的对照](https://arxiv.org/html/2410.16130v1) | 2024-10-22 | 音频问答应给真正需要听原声的对照。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 配对原声评估人口 |
| [LaRS 扩展到示范 rationale 的错配控制](https://arxiv.org/html/2312.04684v2) | 2024-10-22 | LaRS 扩展到示范 rationale 的错配控制。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版仅扩示范错配实验 |
| [Deductive Beam Search 补 verifier 与检索预算对照](https://arxiv.org/html/2401.17686v3) | 2024-10-22 | Deductive Beam Search 补 verifier 与检索预算对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版仅扩验证预算对照 |
| [CriticEval 把批评文本的失效类型单列](https://arxiv.org/html/2402.13764v5) | 2024-10-22 | CriticEval 把批评文本的失效类型单列。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版仅扩批评失败测量 |
| [Diffusion Lens 报告两个文本 encoder 的反例](https://arxiv.org/html/2403.05846v2) | 2024-10-22 | Diffusion Lens 报告两个文本 encoder 的反例。重要修订，不重复评分 | 深入完成 | 仅报告 · 新编码器读出对照 |
| [YOSO 明示原训练目标与小数据试验的取舍](https://arxiv.org/html/2403.12931v5) | 2024-10-22 | YOSO 明示原训练目标与小数据试验的取舍。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版补训练预算与 FID 条件 |
| [STaRK 区分合成与独立人写关系检索](https://arxiv.org/html/2404.13207v3) | 2024-10-22 | STaRK 区分合成与独立人写关系检索。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版限人写及合成人口差额 |
| [GLU 依赖剪枝增加实际 decode 后端及 α 敏感性](https://arxiv.org/html/2405.01943v3) | 2024-10-22 | GLU 依赖剪枝增加实际 decode 后端及 α 敏感性。重要修订，不重复评分 | 深入完成 | 仅报告 · 新添后端时延与代价边界 |
| [专家权重相似、输出相似和 gate 不能互相代理](https://arxiv.org/html/2406.18219v2) | 2024-10-22 | 专家权重相似、输出相似和 gate 不能互相代理。重要修订，不重复评分 | 深入完成 | 仅报告 · 新添相似代理与门控对照 |
| [ConU 拆校准切分比例和经验覆盖](https://arxiv.org/html/2407.00499v2) | 2024-10-22 | ConU 拆校准切分比例和经验覆盖。重要修订，不重复评分 | 深入完成 | 仅报告 · 新添校准和经验人口 |
| [专家剪枝结果应独立记录 router 是否合并](https://arxiv.org/html/2407.09590v3) | 2024-10-22 | 专家剪枝结果应独立记录 router 是否合并。重要修订，不重复评分 | 深入完成 | 仅报告 · 本次仅扩专家和路由配置 |
| [真实性 probe 新分命题极性和未见主题](https://arxiv.org/html/2407.12831v2) | 2024-10-22 | 真实性 probe 新分命题极性和未见主题。重要修订，不重复评分 | 深入完成 | 仅报告 · 本次新增命题极性与留出反证 |
| [Adaptive Contrastive Search 扩不同长度和语言的边界](https://arxiv.org/html/2407.18698v2) | 2024-10-22 | Adaptive Contrastive Search 扩不同长度和语言的边界。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版扩语言及长度人口 |
| [MBR 库区分 utility 计算和采样近似的运行费](https://arxiv.org/html/2408.04167v2) | 2024-10-22 | MBR 库区分 utility 计算和采样近似的运行费。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版扩运行费与指标差额 |
| [Persona 版本新增作用分组和一致性筛选反证](https://arxiv.org/html/2408.08631v2) | 2024-10-22 | Persona 版本新增作用分组和一致性筛选反证。重要修订，不重复评分 | 深入完成 | 仅报告 · 特定数据的 persona 反证 |
| [LongVILA 补视频长时训练和部署两条规模轴](https://arxiv.org/html/2408.10188v4) | 2024-10-22 | LongVILA 补视频长时训练和部署两条规模轴。重要修订，不重复评分 | 深入完成 | 仅报告 · 新补长视频训练及部署条件 |
| [BID 补闭环抗扰和额外执行代价](https://arxiv.org/html/2408.17355v2) | 2024-10-22 | BID 补闭环抗扰和额外执行代价。重要修订，不重复评分 | 深入完成 | 仅报告 · 有限新增抗扰与执行开销 |
| [Sparse Mamba 将状态可控与可观形式分开对照](https://arxiv.org/html/2409.00563v2) | 2024-10-22 | Sparse Mamba 将状态可控与可观形式分开对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 受限设备内的结构和质量对照 |
| [PlanSearch 新增有限公开测试与想法覆盖的反证](https://arxiv.org/html/2409.03733v2) | 2024-10-22 | PlanSearch 新增有限公开测试与想法覆盖的反证。重要修订，不重复评分 | 深入完成 | 仅报告 · 新增受控代码测试反证 |
| [Sana 收窄设备标注并补 VAE 重建对照](https://arxiv.org/html/2410.10629v3) | 2024-10-22 | Sana 收窄设备标注并补 VAE 重建对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 设备表述与 VAE 新样例 |
| [VeLoRA 补梯度重算在设备上的反证](https://arxiv.org/html/2405.17991v2) | 2024-10-22 | VeLoRA 补梯度重算在设备上的反证。重要修订，不重复评分 | 深入完成 | 仅报告 · 限定梯度压缩和重算对照 |
| [全局结构剪枝增加初始化与新底座反证](https://arxiv.org/html/2406.10576v3) | 2024-10-22 | 全局结构剪枝增加初始化与新底座反证。重要修订，不重复评分 | 深入完成 | 仅报告 · 新增底座和初始化对照 |
| [升级 Claude 3.5 Sonnet 和计算机操作 beta 分开验收](https://web.archive.org/web/20241022151101id_/https://www.anthropic.com/news/3-5-models-and-computer-use) | 2024-10-22 | 升级 Claude 3.5 Sonnet 和计算机操作 beta 分开验收。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 产品角色及隔离台架结果 |
| [Mochi 1 让联合注意力与两模态容量分别分配](https://www.genmo.ai/blog/mochi-1-a-new-sota-in-open-text-to-video) | 2024-10-22 | Mochi 1 让联合注意力与两模态容量分别分配。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 预览结构实证及未分离的质量因素 |
| [SD3.5 Large 的 Q/K norm 与 Turbo 少步交付各有边界](https://stability.ai/news-updates/introducing-stable-diffusion-3-5) | 2024-10-22 | SD3.5 Large 的 Q/K norm 与 Turbo 少步交付各有边界。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 公开变体与参考实现的交付 |
| [Llama Stack 0.0.43 发布改变 completion 响应契约](https://pypi.org/project/llama-stack/0.0.43/) | 2024-10-22 | Llama Stack 0.0.43 发布改变 completion 响应契约。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 特定 wheel 的接口和依赖 |

| [对称重尾噪声下，非线性 SGD 要分尾概率和期望收敛](https://arxiv.org/html/2410.15637v1) | 2024-10-22 | 对不同有界非线性给线上递减步长及噪声对称下的概率尾界与驻点量尺。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 特定独立噪声和步长的理论结果 |
| [不定常 bandit 修订几何变点的 regret 下界](https://arxiv.org/html/2410.13772v2) | 2024-10-22 | 重要修订，恢复计算 E[√(LT)] 时漏掉的 √T 因子，不重复评分 | 深入完成 | 仅报告 · 特定几何变点下的证明纠正 |

## 4. 证据与知识整合

### [多模态数学习题的视觉依赖需和算术难度分开](https://arxiv.org/html/2410.14702v1)

精确 v1，[原榜 New #16](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item16)。§§3.1–3.5、4 比较图像必要题型和难度标签，再对小测试集与主集分别观察。标注者课程、题源和 prompt 限界清楚；总体答对率不能隔离视觉抽取、符号推导和题库暴露。

### [Transformer 编译构造的可判定前提](https://arxiv.org/html/2410.14706v1)

精确 v1，[原榜 New #18](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item18)。Mini-Husky 把 AST、符号解析、类型分析分成显式过程，存在性来自受限程序族和深度／表示界，而非语言建模准确度。§§4–6、各定理及 RNN 对照采用自设语言、有限程序长度和表示假设。研究支持检验构造所需注意力信息；不证明预训练模型普遍正确编译。

### [量化残差改变 LoRA 初始化的最优低秩方向](https://arxiv.org/html/2410.14713v1)

精确 v1，[原榜 New #23](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item23)。§§3.2–3.4/4.1–4.3 明分有校准和无校准的低秩误差目标，选择后不增加优化器持续状态。校准分布与初始化成本、预算和同权重后续精度分别计；相对普通 QLoRA/LoftQ 的有限测量不保证任意 rank 或旧基座。 原章节已将量化残差足以由低秩初始化消化的条件、独立 backward 精度和校准成本分明，本稿保原实验不给新 owner。

### [CycleQD 按技能保留多目标模型种群](https://arxiv.org/html/2410.14735v1)

精确 v1，[原榜 New #40](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item40)。§§3.1–3.4/Tables1–3 用轮换行为维和目标维保留不同技能的专家／合并体，分别比较轮换、merge 和 SVD mutation，归一化结果不还原真实任务衡量。只采普通隔离任务的受控评测，模型合并不保证原有技能、环境权限或真实执行可靠性。

### [M2Cache 将稀疏权重精度与实际换入分层](https://arxiv.org/html/2410.14740v1)

精确 v1，[原榜 New #43](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item43)。§§5.2–5.4/Figs.9–13 中，权重神经元的混合精度预算与 GPU–DRAM 动态热区及 SSD→DRAM 分组预取分别承担质量、驻留和 I/O。这是权重而非 KV 的工作集，不外推 16GB/旧卡结果到现代在线 SLO；小并发、错误预测和低 SSD 带宽仍需做全链对照。

### [用户建议正确率会移位概率校准](https://arxiv.org/html/2410.14746v1)

精确 v1，[原榜 New #49](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item49)。§§3.1–3.3、4.1–4.4 Tables1–8 把给错建议的比例和表达信心单独变动，分别量化答对率、Brier bias 与 posthoc SyRoUP。保会话预测/问答及模型／提示范围；在标定分布重配权重不会让未知用户的 Sycophancy 消失。 章节已把排序、概率校准、风险阈值及相应人口分离；本稿只补用户建议这一实验证据。

### [联合训练的类别扩散可以坍缩嵌入尺度](https://arxiv.org/html/2410.14758v1)

精确 v1，[原榜 New #56](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item56)。§§3–5/Figs.1–3、§6 分离时变重建和 score matching，对齐一致性与缩放／时程一并减小塌缩。保理论的 forward 假设和 categorical 数据集对照；整体生成更好不能只归因于一项正则，固定预训练表示仍可用。

### [DistRL 让采集、过期轨迹和中心训练分责](https://arxiv.org/html/2410.14803v1)

精确 v1，[原榜 New #68](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item68)。§§4–6/Figs.3–4 区分异步 worker rollout、中心经验池的新鲜度／优先规则和 off-policy 修正；有限移动端台架在原作者模型和任务上同时报样本效率与成功。时钟滞后、轨迹初值和池重采样需分开验证，仅采用善意隔离控制的可靠性证据。

### [联邦剪枝必须在缺失坐标上合并贡献权](https://arxiv.org/html/2410.14852v1)

精确 v1，[原榜 New #90](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item90)。§§4.1–4.3/T1–2 用坐标级参与聚合及层抽样区分真正剪零和未报告项，分别核全局模型/个性化 perplexity 与通信。该 FL 原型基于作者的数据划分，稀疏通知不是正式隐私保证，也不泛化带宽收益。

### [受约束规划先让外部验证器判定已声明规则](https://arxiv.org/html/2410.14865v1)

精确 v1，[原榜 New #94](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item94)。§§3–5 交替验证结构化模型输出与针对明确约束的 refine，由具真值的合成受控规划对照。仅保防御性验证结论，规则域外行为、授权和真实执行的风险不能由形式通过覆盖。

### [从扩散动作样本的不一致量估计需要干预](https://arxiv.org/html/2410.14868v1)

精确 v1，[原榜 New #95](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item95)。方法与实验将动作之间的样本多样性和真动作错误／求助成本分开，目标值在已示范机器人任务中受控。合法多个动作也可能方差高，估计触发不替代操作者授权或真实设备保障。

### [PPE 将偏好代理与真实训练结果配对](https://arxiv.org/html/2410.14872v1)

精确 v1，[原榜 New #96](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item96)。§§3–6/Tables1–3 将人选、模型排序和客观正确性拆开，并对同基座的有限 post-DPO Arena 构造测试训练结果。训练只覆盖已比较组合，代理在该候选子群的相关不等于任意 reward 或采样协议有相同排序。 章节已要求外部参照、可验证的具体人口和下游验证；有限 DPO 对照支持该区分。

### [SiDA 让蒸馏教师偏差由真实样本项约束](https://arxiv.org/html/2410.14919v1)

精确 v1，[原榜 New #123](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item123)。§§3–5 与 Figs.1–5 将原 SiD score 与真实样本判别分项；不同初始化、α 与数据集下比较 FID、Precision/Recall，并从附录另计蒸馏资源。只采图像生成训练目标和作者实验，真实数据及 GAN 支路使它不同于全程 data-free，不推一步等价任何 teacher。

### [CAGE 让条件视觉历史压缩而不偷看后帧](https://arxiv.org/html/2410.14974v1)

精确 v1，[原榜 New #158](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item158)。方法图与视觉—动作消融区分 DINOv2+LoRA 的环境表示、causal Perceiver 压缩及扩散预测头；成功率依赖示范数、采集任务和相机条件。只保善意实验台动作，不能从日志分离全部实时状态或外推通用实物协作。

### [OoD 判别需要把图像候选概念和最终评分拆开](https://arxiv.org/html/2410.14975v1)

精确 v1，[原榜 New #159](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item159)。§§3.1–3.5 用图像条件概念和已知类分数构造置信代理并对照模型／标签，不以生成概念本身为实际真值。数据划分和开放集类别漂移会改变比较，适用仅受测视觉分布。

### [DM-Codec 将语音重建和两种教师表征分开](https://arxiv.org/html/2410.15017v1)

精确 v1，[原榜 New #185](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item185)。§§2.1–2.4、4/Tables1–3 在有限码率中，将 Audio codec 重建、语音与文本 LM 教师的蒸馏监督分开，结果按听觉和内容维度判断。教师 token／码流及码率必须固定，读出质量不证明潜变量完整解耦。

### [MBR 推导要区分伪参考的偏差和候选多样性](https://arxiv.org/html/2410.15021v1)

精确 v1，[原榜 New #188](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item188)。§§3.1–3.3/4.1–4.2 在固定效用及候选/参考假设下分解模型与人工效用差，实验检验原候选采样和评估度量误差。带偏的指标不能靠更多候选消除，理论定量不跨其他 utility 和任务。

### [按相关图像集合学习可变条件生成](https://arxiv.org/html/2410.15027v1)

精确 v1，[原榜 New #192](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item192)。§§2.1–2.4/3–4 让一个图像组里的任意可见成员条件化被遮掉成员，将集合组织和用户给定哪一子集分开。保作者抓取的相关图组、合成说明和同数据对照；不保证任意编辑角色、图像顺序或跨域概念的可控性。

### [检索证据不完整、冲突与拒答应分开](https://arxiv.org/html/2410.15107v1)

精确 v1，[原榜 New #239](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item239)。§§3.2/4–5 把缺少有效证据、冲突证据及妨碍回答的输入作为不同单位，分配对照支撑与最终解释。仅保存正常问答及拒答的防御性判断，不展开攻击材料；原 TACL identity 与 arXiv 事件分别核。

### [训练 reward 的失效与推理搜索效果分责](https://arxiv.org/html/2410.15115v1)

精确 v1，[原榜 New #241](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item241)。§§4.1–4.2/Figs1–4、§5 对照 success-only 与学习的过程/终局回报，观察奖励增加而可核任务成功不等价，约束项也须同 rollout 对照。仅保合成推理诊断、可核 reward 和范围，不把特定修正当普遍的防优化偏差保证。

### [高亮压缩需看信息边界与抽取损失](https://arxiv.org/html/2410.15116v1)

精确 v1，[原榜 New #242](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item242)。§§3–5 把文档段筛和选内 token/highlight 的层次分离，核同输入 RAG 基线的质量与开销。高置信标记不能提供事实 provenance，舍掉的原证据仍须能回读。

### [合成数据的主题多样性代理须跨训练阶段核](https://arxiv.org/html/2410.15226v1)

精确 v1，[原榜 New #295](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item295)。§§2–4/Fig.1/T1 先让采样池由同一 LLM cluster 量分布，再分预训练和后训练收集响应；保持模型大小、标注方式和预算，相关性不证明多样性自身因果或统一最佳 seed。

### [跨 CPU→GPU TEE 的防护边界和吞吐单测](https://arxiv.org/html/2410.15240v1)

精确 v1，[原榜 New #303](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item303)。§§1.1/2/5/6 把每段加密传输、认证与 GPU 消费/计算分责，性能对照限定相同授权数据及设备，信任模型和端到端 SLO 都须分别验。本次仅保防护设计和安全假设，不采用攻击、绕过或未验证的运行保证。

### [跨层 KV 共享和 latent 量化分别改变状态容量](https://arxiv.org/html/2410.15252v1)

精确 v1，[原榜 New #309](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item309)。§§3.1–3.3/4 叠 MLA、CLA 和潜变量量化，训练后精度与基线 KV 字节的分母须分别列；标题的 lossless 只指披露质量可比，不能由数值近似读成张量或输出逐位无损，实际 kernel 与跨层重用仍需单验。 现有 capacity 分解已有不同层、并行和压缩承担态驻留的关系，保 v1 的 2% 目标口径限定。

### [RAG 压缩必须保留跨文档原命题](https://arxiv.org/html/2410.15277v1)

精确 v1，[原榜 New #323](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item323)。§§2.2–2.3/3/4 从已检索文档提 proposition，并按问答支持组合压缩。将吞吐和召回／对引用支持的影响分别核，正确 final answer 不等保留所有必要事实，低置信或无法校原文时仍回读。

### [训练批评需要把原判断和后续修复结局分开](https://arxiv.org/html/2410.15287v1)

精确 v1，[原榜 New #331](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item331)。§3.2/3.3/4 为 critique 收集多角色 SFT/RL 数据，保证据判断、真值和反馈后的完成条件分责；在普通文本与代码台架比较不同阶段，不能把另一个语言模型的评论当独立真相或可靠授权。

### [固定每个边界预算修复拼接 KV](https://arxiv.org/html/2410.15332v1)

精确 v1，[原榜 New #356](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item356)。§4.2 及 §4.2.1/5/Figs6、9 在每个相邻块的两侧各重算 k/2 个 token 及新 token，以组装顺序的 causal mask 读全部可见 K/V，其余位置留原缓存。段短、拆分不同或依赖分散时未必省或保质；同步 H800 与异步 A100 的结果分开条件，不能合成生产 SLO。 本日实际写入固定每个接缝的两侧预算，保原动态选择与模型训练的连接 token 两种不同方案。全量 Prefill 校验和回退仍有效。

### [CROPE 将文化识别和图文条件帮助分开](https://arxiv.org/html/2410.15453v1)

精确 v1，[原榜 New #416](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item416)。§§3–5 比较零上下文、文字、视觉例证的推断增益与文化概念识别，配对任务/知识背景限制因果归属。文化多样性任务上的平均不代表普遍用户偏好或公平性。

### [猜常见答案的基线可解释部分多采样覆盖](https://arxiv.org/html/2410.15466v1)

精确 v1，[原榜 New #422](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item422)。§§2–6/Figs1–4/Table1 增训练答案频数、模型采样及混合 baseline，在相同候选数下区分快速覆盖与独特解题。正确 final answer 的少量手核迹显示可能推导无效，偏置受题集分布限制；禁止据此否定所有测试时算力。 原章已分重复采样、样本覆盖和可部署选择；频数 baseline 给这一判断有限实证，不改变长期权责。

### [4-bit 分片通信以权重差和梯度各走一条路径](https://arxiv.org/html/2410.15526v1)

精确 v1，[原榜 New #459](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item459)。§§2.1–2.3/3.1–3.2/原实验分 qWD 与两级平滑梯度量化，局部保留优化器状态并重新核误差与缩放开销。训练曲线、带宽减少与 GPU overlap 须分开；只对具体精度、拓扑、优化器和模型范围。

### [对照 attention 秩塌缩与梯度消失的不同信号](https://arxiv.org/html/2410.15578v1)

精确 v1，[原榜 New #490](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item490)。§§2/3–4.2 的随机性、深度、输入假设支撑作者的双分支归一化分析，实验分别对 I/O 质量和内部代理。代理改善不会证明任意 residual 架构、深度或 workload 都可收敛。

### [乘法中读出部分乘积不证明模型实际使用](https://arxiv.org/html/2410.15580v1)

精确 v1，[原榜 New #492](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item492)。§§5.1–5.2/6、T1–2/Figs2–3 将部分积识别、显式 scratchpad 与独立 token 组合探针分开。只核作者数字表示和有限题形；结构可读、错即时及 token 分布对应有限，不能证明人类等价算法或一般算术规律。

### [概念去除要计相邻普通概念的误伤](https://arxiv.org/html/2410.15618v1)

精确 v1，[原榜 New #514](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item514)。§§3.1–3.2、4–5 只采用抑制与中性保留的反证，把作者测试中概念相似性、非目标生成质量与抑制强度分开。不会从采样结果证明完整遗忘，机制不含诱导、绕过或危险内容生成。

### [DRAM-PIM 的近邻搜索先限制实际要访问的分块](https://arxiv.org/html/2410.15621v1)

精确 v1，[原榜 New #516](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item516)。架构、调度和实验按外部主机查询处理、内存侧距离计算、重排／返回分开计成本，比较同 recall 环境；高内存带宽不能移作无候选限制的端到端 RAG 收益。

### [分域训练后合并可作配方近似预筛](https://arxiv.org/html/2410.15661v1)

精确 v1，[原榜 New #541](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item541)。§§2.1–2.2/4/5 用各分区独立训练再按比例合并，比较真实混合全训的排序/曲线；从组合数减少训练不保证所有交互与选择固定，不能替代最后的完整配方实证。

### [逐组 KV 残差码本要分层计实际成本](https://arxiv.org/html/2410.15704v1)

精确 v1，[原榜 New #562](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item562)。§2.2/Tables1–3 将每组 K/V 归一、逐级拟合 residual 与共享 codebook/索引拆开，实测有限模型的通道／码本阶数质量。码率不是实际驻留，加上码本、缩放和查询费用；无端到端 kernel 证据不声称吞吐收益。 章节已有保存索引、dtype/decoder、恢复成本必须一致的条件。仅保码本 residual 的有限模型结果。

### [知识冲突的披露需求本身改变评价](https://arxiv.org/html/2410.15737v1)

精确 v1，[原榜 New #579](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item579)。§§3.1–3.4 为相同问题比较无冲突、显式冲突及说明反例，核人能否观察模型没披露的冲突。答对选择、来源跟随和披露不是同一真值，在限定模板及样本不保证可靠真实检索。

### [多操作数算术的位置耦合分位数与个数](https://arxiv.org/html/2410.15787v1)

精确 v1，[原榜 New #604](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item604)。§§3–5 对二级位置信号、scratchpad 和目标操作分别作长度测试；构造的单层 Transformer 结论依赖固定格式与所设表示条件，不把实验的外推倍数移到任意算法、数据或部署。

### [RoPE 位移仍需看不同距离段的实测退化](https://arxiv.org/html/2410.15859v1)

精确 v1，[原榜 New #642](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item642)。§§3.1–3.4/4 由受测注意力距离与阈值引出分段位置编码／外推，理论和经验形状分开。有限长上下文测试不证明跨层、跨模型同阈值，也不直接替代任务级验收。

### [软标签的压缩需要计算保存和读取成本](https://arxiv.org/html/2410.15919v1)

精确 v1，[原榜 New #669](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item669)。§§3.2–3.3/4 在合成集固定图像身份后逐项削减辅助软标签，比较真实稀疏/保留标签和分类精度。压缩不是任意课堂学习的通用率，合成训练与真实数据成本分开。

### [视觉顺序和可见 mask 会改变幻觉指标](https://arxiv.org/html/2410.15926v1)

精确 v1，[原榜 New #672](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item672)。§§3–5/Figs2–3/T1–2 对照同图对象重新排列、以同心距离组织视觉 token 和注意力掩码；检测指标、图像覆盖与重排序副作用分开，不能归因所有视觉错误于 RoPE 或宣布安全等价。

### [相机控制在视频扩散里用极线约束可见候选](https://arxiv.org/html/2410.15957v1)

精确 v1，[原榜 New #688](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item688)。§§3.2–3.4/5 将已知 camera pose 和极线近邻约束放进 latent attention，再区分文字与几何引导。相机条件数量和校准、遮挡及运动物体影响符合程度，生成一致不等真实 3D 重建或动态预测。

### [VLA 动作头需要保跨机器人连续动作的动作域](https://arxiv.org/html/2410.15959v1)

精确 v1，[原榜 New #690](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item690)。§§3.1–3.4/4 对照扩散条件动作与较小基线动作头，分开 observation 保留、跨设备预训和台架下适配。只核台架评测，动作序列可生成不支持跨机械限制自动执行。

### [显式概率文本仍会被 token logits 表错](https://arxiv.org/html/2410.16007v1)

精确 v1，[原榜 New #714](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item714)。§§3.2–3.5/4/T1 的候选 token 事件由合成文本明示，测整分布与概率两协议，模型不总复述指定概率。评分容忍范围和 token 编码受控，不能把对分布输入的此结果直接换成开放域答案可信度。 原章已将 token 读出、候选事件和真实输出分布各验。本稿只用概率文本条件下的新反例。

### [多社群偏好需要和单一平均目标作对照](https://arxiv.org/html/2410.16027v1)

精确 v1，[原榜 New #726](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item726)。资料与方法按同题不同社区排序定义校准对象，再与统一偏好模型分比。观察样本的社区标签、样本规模和人口偏差可能共变；只维持可验证偏好和公平评价，不能一个代表标签解释真实个体。

### [用树前缀共享降低 Best-of-N 的重复生成](https://arxiv.org/html/2410.16033v1)

精确 v1，[原榜 New #730](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item730)。§§4.1–4.3/5 区分共享前缀树、奖励模型剪枝和候选完整答案评分；树分支与有效样本数／固定计算预算需对账，提前剪枝可能删合法好答案。仅采良性任务，既不承诺无损 speculative decoding 的精确性也不将 judge 通过当真结果。

### [语音回合何时接话需要独立评价](https://arxiv.org/html/2410.16044v1)

精确 v1，[原榜 New #733](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item733)。§§4–6/Tables1–2/Figs2–3 将人类对自然语句中交接时刻的点击与模型对 prefix 的预测比较；ASR/timing 区间、人工不同步和最终回答内容是不同误差；在受测英语人口不证明一般实时交互。

### [残差流能区分冲突时模型跟随哪份知识](https://arxiv.org/html/2410.16090v1)

精确 v1，[原榜 New #750](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item750)。受控参数事实和外部反证条件下比较残差 probe、编辑观察与回答标签。probe 的可解码性不自动因果，有限模型任务与证据交换契约约束转用。

### [推理路由需要把策略选择质量与解题质量拆开](https://arxiv.org/html/2410.16128v1)

精确 v1，[原榜 New #769](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item769)。§2.1 等的路由将 direct CoT 和程序等候选互选，不把较高 overall 分数直接识为全部来自策略学习；只采用良性推理的评估，在配置与任务可控下检验选择准确率和总预算。

### [幅度剪枝之外要验证 V:N:M 能被稀疏 kernel 消费](https://arxiv.org/html/2410.16135v1)

精确 v1，[原榜 New #772](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item772)。§§4.1–4.3/5/Figs2–3/T1、3、7 组合布局分组、列排列及阶段性更新 mask，单算子速度和稀疏 Llama2/DeiT 的质量各测。核目标 GPU、shape、3-stage 权重更新，不能把密度倒数直接当端到端吞吐或新硬件支持。

### [BitNet 公开技术稿分开编码、查表和实际线程序列](https://arxiv.org/html/2410.16144v1)

精确 v1，[原榜 New #778](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item778)。v1 §§2–3/Tables1–7 对原已公开 bitnet.cpp 的 I2_S 与 TL1/2 分别给 packing/有限整数 LUT 权重再表达，并分 CPU、线程上限、模型尺寸、速度及 J/token。只取这次技术归档的对照差额，已公开代码不重复计；lossless 指给定三值权重编码及披露对照，不是原 FP32 权重无损。

### [图像扩散转视频逆问题需验证跨帧变换等变](https://arxiv.org/html/2410.16152v1)

精确 v1，[原榜 New #784](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item784)。§§2.2–2.3/3.1–3.2/4 区分帧内成像模型与跨帧 warp、噪声相关和 temporal consistency，论文所测遮挡之外边界仍未解决。有限图像先验和逆任务不证明长视频或物理可演化。

### [统一视觉 grounding 与问答仍需检查多任务竞争](https://arxiv.org/html/2410.16163v1)

精确 v1，[原榜 New #792](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item792)。方法节与实验先把多任务目标映为同一可归档输出，再比较训练配方、视觉密度和任务分项；不足以从统一接口证明各任务互相强化。仅保正常视觉定位和对话效应。

### [主动忘却输出相关层可降低跨语言迁移依赖](https://arxiv.org/html/2410.16168v1)

精确 v1，[原榜 New #796](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item796)。方法、训练迭代和分类试验结合周期随机重置部分 token embedding 与保持内层更新，再比较更换词表后的有限语言。额外计算、分布近邻和是否含预训练语言需分看，类似多语收益不能保证旧知识保留。

### [奖励模型应对正确性细差和风格风向分开](https://arxiv.org/html/2410.16184v1)

精确 v1，[原榜 New #803](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item803)。§§3.1–3.5/Figs1–2 将同类优缺判断加 crossover style controlled generation，对同内容差别在多风格条件比较。保合成筛选、不同 judge 来源及任务范围，防护群仅安全评价结果，风格正确性不等于实际 RL 后任务改善。 原章已有度量目标随比较集合变化和风格混杂的处理；本稿保样本控制和质量代理。

### [预训练蒸馏的 teacher logits 整形受规模约束](https://arxiv.org/html/2410.16215v1)

精确 v1，[原榜 New #817](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item817)。§§2/3.1–3.5/T1–4 在多个 student 大小上分别改变温度、截断和硬/软损失占比，重查可见 logits、同 token 消费和额外 teacher 成本。受测 GLM 基座与语料不支持任意尺寸，且不存在公开实现之外的无代价保证。

### [手绘原型评估要分视觉重建与交互修改](https://arxiv.org/html/2410.16232v1)

精确 v1，[原榜 New #822](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item822)。§§3–4 在同一草图比直接生成和追加的局部交互回合，逐项记结构相似度与最终可运行页面的人工判据。只用良性离线 UI 样例，设计相似度不证明安全、可访问或上线可用。

### [逐词长解释增强需核监督机制与额外 token](https://arxiv.org/html/2410.16235v1)

精确 v1，[原榜 New #823](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item823)。§§3.2–3.4/4/T1–2 把 teacher 逐词解释、答案一致筛选及不同压缩数据范式分开，原训练预算和 teacher 评定有共同变化，保窄数据对照，不声称自然文本的 token 均从外部证据因果决定。

### [小多模态学生的视觉桥接与蒸馏阶段有独立误差](https://arxiv.org/html/2410.16236v1)

精确 v1，[原榜 New #824](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item824)。§§3.1–3.3/4 比对视觉对齐、token logits／关系蒸馏及跨训练阶段切换，基座家族和教师规模改变亦影响吸收。仅按表中任务/骨干对照，蒸馏流程不证明多模态知识可完整保留。

### [图像 AR 的 tokenizer 分布与训练预测对象要同时校](https://arxiv.org/html/2410.16257v1)

精确 v1，[原榜 New #834](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item834)。§§3.1–3.4/4、Fig2–3/T1 把 tokenizer 使用率、序列建模和导入局部条件方式分离，AR 与 MLM 的对比绑定模型计算和图像分辨率。较大的 vocab 或更多 code 使用不保证空间语义、可编辑性及预算结论同尺度。

### [小型视觉塔部署与任务迁移不能靠统一平均代替](https://arxiv.org/html/2410.16261v1)

精确 v1，[原榜 New #836](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item836)。§§3.2–3.3/4.1–4.2 分视觉塔蒸馏规模、桥接适配及不同域的实测，整体平均 90% 不能认证某任务质量、真实自动驾驶/医疗或用户设备效能。仅采用通用骨干压缩及迁移机制。

### [音频问答应给真正需要听原声的对照](https://arxiv.org/html/2410.16130v1)

精确 v1，[原榜 Cross #944](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item944)。精确 v1 Fig.1/Table I 在相同二元问题和前后配对音频间只改变目标事件，分别量对象存在、时间顺序和属性。MATCH 先描述再答，另报只答“是”的倾向和指令遵循，再与原 prompt 对比。描述轨迹不是实际感知的独立证明，保该音频集、任务标签和模型范围。

### [LaRS 扩展到示范 rationale 的错配控制](https://arxiv.org/html/2312.04684v2)

[原榜 Replacement #1036](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1036)。[精确前版](https://arxiv.org/html/2312.04684v1) → `2312.04684v2`。初版已有从 CoT 发现潜在步骤；v2 §§4.1、5.4/Table2 将按问题选与按 latent skill 选分开，再在预先替换错误 rationale 的比例及任务上对照。可支持受测示范库的鲁棒性判断，skill 聚类不证明模型内部的实际算法。

### [Deductive Beam Search 补 verifier 与检索预算对照](https://arxiv.org/html/2401.17686v3)

[原榜 Replacement #1050](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1050)。[精确前版](https://arxiv.org/html/2401.17686v2) → `2401.17686v3`。旧版已构造步骤验证和搜索，v3 §5.2–5.3/Tables3–5 另列验证器、current methods 与推理费。调 beam/search 改有效采样预算，同命中并不认证逻辑完整性；只采良性算术和常识对照。

### [CriticEval 把批评文本的失效类型单列](https://arxiv.org/html/2402.13764v5)

[原榜 Replacement #1072](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1072)。[精确前版](https://arxiv.org/html/2402.13764v4) → `2402.13764v5`。旧版已有 critique 三维结果。v5 §6.8/T13/Figs3–4 明分反馈、比较与改写中的错误类型，新增实际案例与各分类主观打分。评分者分歧与任务结构限制，不能从批评文字质量推修复取得真值。

### [Diffusion Lens 报告两个文本 encoder 的反例](https://arxiv.org/html/2403.05846v2)

[原榜 Replacement #1087](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1087)。[精确前版](https://arxiv.org/html/2403.05846v1) → `2403.05846v2`。v1 已有截取文本层并生成图像的 lens。v2 Fig.7 与附录 E 的 DF/T5 对 SD/CLIP 对照给语法作用和出现顺序的差别。文本层读出和扩散解码机制共同影响图，后层出现不能独立证明原编码器从未表达该关系。

### [YOSO 明示原训练目标与小数据试验的取舍](https://arxiv.org/html/2403.12931v5)

[原榜 Replacement #1097](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1097)。[精确前版](https://arxiv.org/html/2403.12931v4) → `2403.12931v5`。v4 已有单步自协作扩散判别；v5 §4.1–4.2 先在 CIFAR-10 对照多种数据条件与目标，后在 512px 复核另一图像训练；T2/T4 保修订中的新对照。终点 FID 和判别预算各算，低成本小实验不能预测所有大图质量。

### [STaRK 区分合成与独立人写关系检索](https://arxiv.org/html/2404.13207v3)

[原榜 Replacement #1123](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1123)。[精确前版](https://arxiv.org/html/2404.13207v2) → `2404.13207v3`。旧版包含关系/文本联合任务和人写语料；v3 §§2–3.2/T4、6–7 进一步拆同模型在人写与合成题的层次及重排，给具名词重的反例。任务分母与 rerank 费用需分别计，不能用单一 retrieval score 代理来源支持。

### [GLU 依赖剪枝增加实际 decode 后端及 α 敏感性](https://arxiv.org/html/2405.01943v3)

[原榜 Replacement #1134](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1134)。[精确前版](https://arxiv.org/html/2405.01943v2) → `2405.01943v3`。v2 已分析 GLU gate/up/down 依赖。v3 §§2–5/T4、6 对激活范数 proxy 的 α、不同密度下实际 DeepSparse LLaMA2-7B decode 分开重算。范围只在受测 MLP 和后端，稀疏率不能直接换整网速度。

### [专家权重相似、输出相似和 gate 不能互相代理](https://arxiv.org/html/2406.18219v2)

[原榜 Replacement #1214](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1214)。[精确前版](https://arxiv.org/html/2406.18219v1) → `2406.18219v2`。前版已有专家权重与输出；v2 Figs1–5/T3 增加短长输入、gate 及动态专家数控制。词序、层和 token 选择改变共同分布，作者相似度或小实验不能推专家功能完全互换。

### [ConU 拆校准切分比例和经验覆盖](https://arxiv.org/html/2407.00499v2)

[原榜 Replacement #1218](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1218)。[精确前版](https://arxiv.org/html/2407.00499v1) → `2407.00499v2`。v1 已主张对不确定性作 conformal calibration。v2 Fig4、附录 B/D、Fig10 给实际校准/测试切分与新生成器经验偏差。形式覆盖须满足相应假设；随机划分和边际覆盖不能认证用户分组或部署漂移。

### [专家剪枝结果应独立记录 router 是否合并](https://arxiv.org/html/2407.09590v3)

[原榜 Replacement #1231](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1231)。[精确前版](https://arxiv.org/html/2407.09590v2) → `2407.09590v3`。v2 已有表示多样性剪枝；v3 T3–4/附录 B–D 拆校准数据规模、是否携带 router 合并与不同 expert 数。使用相同路由和压缩预算才可比较，FLOP 减少不会自动成为实时收益。

### [真实性 probe 新分命题极性和未见主题](https://arxiv.org/html/2407.12831v2)

[原榜 Replacement #1237](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1237)。[精确前版](https://arxiv.org/html/2407.12831v1) → `2407.12831v2`。v1 已合并真假陈述和通用线性的主张。v2 §§4–5.2/Figs3–6 新分否定与肯定、主题 holdout/真实观察的人口，限制性地记录共同/不同方向。可观察到人工标签的表示，不等于识别任意真实语境中的有意欺骗。

### [Adaptive Contrastive Search 扩不同长度和语言的边界](https://arxiv.org/html/2407.18698v2)

[原榜 Replacement #1247](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1247)。[精确前版](https://arxiv.org/html/2407.18698v1) → `2407.18698v2`。v1 已用 entropy 调 contrastive 选择。v2 §5.7–5.9/T6 另报模型大小与多语言下的替代基线、差别和解释。只保生成文本的分布代理；entropy 与质量、偏差不可互换。

### [MBR 库区分 utility 计算和采样近似的运行费](https://arxiv.org/html/2408.04167v2)

[原榜 Replacement #1256](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1256)。[精确前版](https://arxiv.org/html/2408.04167v1) → `2408.04167v2`。v1 已有可复用 MBR library。v2 正文 Tables3–4/Figs2–3 与附录 D 新分 BLEU/COMET 的时延、样本方差与语言模型排名改变。排程和度量交换不能视作同语义，同一机器小样本表现不能担保服务 SLO。

### [Persona 版本新增作用分组和一致性筛选反证](https://arxiv.org/html/2408.08631v2)

[原榜 Replacement #1264](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1264)。[精确前版](https://arxiv.org/html/2408.08631v1) → `2408.08631v2`。v1 已观察 persona 双边影响。v2 §§3.4/4.2、T1/Fig3 将同题有/无 persona 的正确率分级并给 Jekyll & Hyde 受控组合。公开标签、合成推理和有限题库不支持面向某类用户的普遍安全结论。

### [LongVILA 补视频长时训练和部署两条规模轴](https://arxiv.org/html/2408.10188v4)

[原榜 Replacement #1267](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1267)。[精确前版](https://arxiv.org/html/2408.10188v3) → `2408.10188v4`。v3 已有 MM-SP 和阶段训练；v4 Figs7、9–10/T3–5 给 32/8 H100 的训练与推理比较以及长期 caption/阶段控制。把跨层序列布局、caption 限定及检索准确分开；不把 6000 帧 Needle 当作任意长视频理解，不能将训练结果移到同一推理分母。

### [BID 补闭环抗扰和额外执行代价](https://arxiv.org/html/2408.17355v2)

[原榜 Replacement #1288](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1288)。[精确前版](https://arxiv.org/html/2408.17355v1) → `2408.17355v2`。v1 已有动作从前后条件重新选；v2 §§5.2.1–5.2.3/Fig6/T2 另给随机扰动、100 episodes 每个受测配置以及批量大小增加的费用。只采用善意仿真和受控台架，动作选对不认证任意安全环境。

### [Sparse Mamba 将状态可控与可观形式分开对照](https://arxiv.org/html/2409.00563v2)

[原榜 Replacement #1291](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1291)。[精确前版](https://arxiv.org/html/2409.00563v1) → `2409.00563v2`。前版已有 SSM 稀疏化和内部动机。v2 §3.2/Fig1/§4 T1–3 具体分 controllable/observable canonical form 与测得的 PPL、参数和训练时长。理论形式的系统可控性不等模型语义控制，硬件方向和任务规模不可外推。

### [PlanSearch 新增有限公开测试与想法覆盖的反证](https://arxiv.org/html/2409.03733v2)

[原榜 Replacement #1295](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1295)。[精确前版](https://arxiv.org/html/2409.03733v1) → `2409.03733v2`。v1 已有自然语言搜索方案及最终答案筛选，v2 Figs3、5、6/附录 H 把 base/instruct 的 pass@k 曲线交叉、公开测试过滤和 rank/horizon 设定分开。只采用正常可核代码任务，过公开测试和多样性相关不代表完整程序正确或 agent 普通工作被验证。

### [Sana 收窄设备标注并补 VAE 重建对照](https://arxiv.org/html/2410.10629v3)

[原榜 Replacement #1382](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1382)。[精确前版](https://arxiv.org/html/2410.10629v2) → `2410.10629v3`。v2 与 v3 Table5 均已有 0.88→0.37s、同一 1024px FP16/W8A8 对照。v2 标单 RTX-4090，v3 改称 laptop GPU，弱化精确设备身份，不能将原量化对照重复计为新实测。v3 附录 Fig.12 补原图、DC-AE-F32C32 与 SDXL VAE 的视觉重建对照；限作者样例，不归因整链 2.4×或一般端侧兼容。

### [VeLoRA 补梯度重算在设备上的反证](https://arxiv.org/html/2405.17991v2)

[原榜 Replacement #1164](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1164)。[精确前版](https://arxiv.org/html/2405.17991v1) → `2405.17991v2`。v1 已有按 sub-token 低秩保存；v2 §5.5/Table7 直接分 activation checkpoint 重新运行的时间与内存、VeLoRA 稳定 rank 及 batch 配置。只支持受测 LLaMA 训练对照，额外压缩近似和局部重算均须支出。

### [全局结构剪枝增加初始化与新底座反证](https://arxiv.org/html/2406.10576v3)

[原榜 Replacement #1192](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1192)。[精确前版](https://arxiv.org/html/2406.10576v2) → `2406.10576v3`。v2 已有从局部结构跳过反向的搜索。v3 §3.2/4.3/5.2，T1–4 对 Wanda-sp 初始化、LLaMA3 和 Mistral、不同低资源近似搜索及剪后再微调展开控制。评估不同模型和稀疏度的量尺要分开，不把速度/参数直接解释为全域任务同质变化。

### [升级 Claude 3.5 Sonnet 和计算机操作 beta 分开验收](https://web.archive.org/web/20241022151101id_/https://www.anthropic.com/news/3-5-models-and-computer-use)

原 15:11 与 15:29Z 两文章、October Model Card Addendum §2.1/Table1 只支持截图观测及模型提出操作的隔离普通桌面对照。人类约 72.36%；作者 14.9% [11.3,18.5]% 与更多步骤下 22.0% [17.8,26.2]% 对应 15/50 步且同时更改提示的设置，OS 子类反降；公开文给另一模型 7.8%、研究文 7.7%，依各文保留。升级底座的普通 SWE-bench Verified 33.4→49.0% 另行比较。API 进入 public beta 独立于任务表现，也不授予权限、不证明安全运行。Haiku 本日仅预告，AWS/Vertex 及 PyPI wheel 按各自工件日期。仅采良性或防护证据。

### [Mochi 1 让联合注意力与两模态容量分别分配](https://www.genmo.ai/blog/mochi-1-a-new-sota-in-open-text-to-video)

发布页 Model Architecture、早 HF 工件和 Git 原树对读。480p preview 的 AsymmDiT 通过共享匹配的 head 维做 joint attention，同时视觉和文本投影／MLP 独立配置，将更多容量给视觉侧；causal VAE 的空间 8×8、时间 6 下采样和 12 通道要各看。原公开作者展示和偏好不是宽度的单变量消融，不能由此得出训练速度或一般视频物理一致；不计 HD 预告或融资。

### [SD3.5 Large 的 Q/K norm 与 Turbo 少步交付各有边界](https://stability.ai/news-updates/introducing-stable-diffusion-3-5)

官方发布正文 Developing the models 和早参考实现 `19bf11c4…` 实见 Q/K normalizer 分支及从权重结构识别模型布局。Large Turbo 是已在发布说明区分的蒸馏变体，作者声称四步；无单变量训练稳定性和部署测量，不凭版本号或示例证明质量同 Large。Medium 及后续控制网另日，401 的权重历史不重复访问。

### [Llama Stack 0.0.43 发布改变 completion 响应契约](https://pypi.org/project/llama-stack/0.0.43/)

实际 wheel 0.0.42→0.0.43 的 `apis/inference/inference.py` 和服务/测试：单条 CompletionResponse 由 `completion_message` 改用 `content`/`stop_reason`，batch 改 typed response list，provider completion/chat 由新的 async 合同收束并需核流式客户端姿势。新增 vLLM 远程兼容 adapter 模块随包存在，registry 中对应注册仍是注释，不能称此 adapter 已启用。#280 Ollama 后续实现与 wheel 时刻分开，0.0.43 `llama-models` 不等新权重，未测兼容或吞吐。仅报告精确发行界面。

### [对称重尾噪声下，非线性 SGD 要分尾概率和期望收敛](https://arxiv.org/html/2410.15637v1)

[原榜 New #524](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item524)。原长文 [2410.13954v1](https://arxiv.org/html/2410.13954v1) 有同一类非线性降噪分析。此处只采 §4.1–4.2/Lemma 1、Theorems 1–3 进一步独立给出的渐近指数尾上界及在线递减步长的期望结果。噪声须独立同分布，对称 PDF 在零附近为正，成本光滑，非线性满足论文有界等条件。非凸概率界约束的是历史最小截断梯度代理，相应期望界取历史迭代中的最小期望，强凸的末迭代目标差是另一结论。缺独立实证共用噪声机制，不能推真实 Transformer 训练的最优更新，梯度原始矩不存在时仍须区分变换后有界的量。

### [不定常 bandit 修订几何变点的 regret 下界](https://arxiv.org/html/2410.13772v2)

[原榜 Replacement #1420](https://web.archive.org/web/20241022034405id_/https://arxiv.org/list/cs/new#item1420)。对读 [v1](https://arxiv.org/html/2410.13772v1) 和 v2 Appendix B.5/Theorem 11，已知变点率 `η=Θ(T^{-ξ})` 且 `0<ξ<1`。随机变点数的分布 `L~Binomial(T,η)` 保持，v2 更正 E[√L] 界后把 `√T` 带回 E[√(LT)]，使 v1 附录 B.5 下界推导误列的 `T^{(1-ξ)/2}` 改为 `T^{1-ξ/2}` （略对数）。这是逐项比较纠错及维持和同模型上界的阶匹配，旧实验 §4 的 MASTER 检出结果并未因此重跑，`η` 已知的随机重启也不能冒充无需先验。

## 5. 缺口与下一步

- 本窗终态保留项是 §2 所列机构历史目录、明确已停的混元整源／已识别同身份，以及 SD3.5 gated HF 历史。仅以同一窗口的官方有据目录、可读作者原档／确切版本及授权变化定点重开。上述保留项不支持正面证据、Books 或无遗漏断言。公开公告和代码已能单独支持获准使用的工件角色。
- `2410.15008` IANUS 为已公开 ASPLOS 论文的更新版，原出版 DOI 403 后停止。没有将已知同核稿重计。[精确问题与重开要求](../_sources/daily-20241023/PAPER_NOTES.md#具名关闭与重开)。
- 窗外线索：Anthropic 0.37.0 PyPI、0.37.1、AWS/Vertex、Runway Act-One、OpenAI 1.52.1、Janus evaluation 和 Meta Evals 端点主线发布实际在下一北京时间日期。依据见来源侧记，不纳入本窗候选总数。

## 6. 复核

复核者：/root（原稿），/root/week_acceptance（N524 和 R1420 两条后续补入）
结论：通过

独立核对两份同字节的原榜和 842/109/550 个位置、1000/599 登记分段及 87 条原作者正文与候选配对，检查 62 个首版、21 个指定修订和 4 个机构事件的证据边界。两份同期 Anthropic 原文、SDK 与托管日期角色、模型与工件差分分别确认。原稿的仅报告理由按逐项边界具体化，Sana 修订只保设备标注和 VAE 新图。分层抽查普通范围外、重复、有限应用与未新增实证条目，另外查具名更正、撤回、停用和安全信号，不作全榜附件复读。N524 的概率尾界和不同期望量尺、R1420 的上界／下界与更正范围由新段非作者逐项复核。

`INFER-KV-CACHE` Ch45 的固定接缝重算分支由 /root 执行写前复核。作者已在局部重算与 KVLink 的段落之间实际写入一段，source marker `SF-2024-ARXIV-2410-15332`。写前 SHA256 `aa82ea67e5ca…`、写后 `7eb2804bab55…`，原暂存 `bc8b61d6cc2a…` 保持。`/root` 已独立对照实际写前快照与工作树，确认仅新增此段，核实接缝两侧各 k/2、动态 token、拼装来源与局部开销边界，并确认相邻旧结论和暂存对象保持。写后复核通过。

作者执行 V3、引用和双侧空白检查。
