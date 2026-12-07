# Daily Research — 2024-12-14

**规范：** V3
**窗口：** 2024-12-13 ～ 2024-12-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:56:36+08:00

## 1. 结论

同一天出现了三种容易混淆的“缩短序列”。LCM 让主模型逐个预测句子向量，原文读写交给外部 codec；BLT 仍逐 byte 输出，只让昂贵的全局主干按可变 patch 推进；V2PE 只放慢视觉位置坐标，实际 Attention 输入和 KV 项数不因此减少。前两种会改变模型执行边界，第三种主要改变训练所见的位置分布。它们都不能仅凭长度数字宣称更低的完整推理成本。

本窗 arXiv 官方宽页为 755 条原始事件，不是候选数。主线切片、日期和贡献筛选后实际审阅 32 个家族（28 个新事件、4 项重要修订；26 项标准、6 项深入）；Meta 的论文、repo 和辅助 benchmark 不重复计数。LCM 的主句子时钟已写入 Ch18 并按精确 v1 通过独立写后检查；另 3 项已有覆盖，不重复改书。整份报告的独立复核见 §6；历史源缺口、用户暂停和窗外正文单列，不作无遗漏或生产能力断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research/RSS 12-17→12-09 与第 6 天官方视频](../_sources/daily-20241214/DISCOVERY.md#日源顺序与停止点)；移动语音增加视频输入等渐进 rollout，非新研究机制 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及[当时 12-13 新闻存档](https://web.archive.org/web/20241213143850/https://www.anthropic.com/news)；Elections 为北京当窗，Clio 较早 | 已检查 | 个案未公布足以验证干预效果的对照与错误率 |
| SRC-GOOGLE-AI | [2024 年档 p1](https://research.google/blog/2024/)与 [DeepMind p3](https://deepmind.google/research/publications/page/3/)窗边；Google Research 的 SIT 见当日 #378，跨源归并 | 已检查 | 机构页 ICCV 2025 日期不用于初稿归档 |
| SRC-META-AI | [官方目录 p11](https://ai.meta.com/global_search/?page=11)与[综合更新](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/)，[历史公开事件](../_sources/daily-20241214/DISCOVERY.md#meta-的代码开放事件与会议定点)核身份 | 受阻 | 已确认五个家族本窗事件；Meta 存档页及未证子项见 §5，不把同稿其它项目默认落窗 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml) 12-25→11-28，窗内无条目 | 已检查 | 无 |
| SRC-DEEPSEEK | [API 日志](https://api-docs.deepseek.com/updates/) 12-26→12-10→09-05 及 [V2.5 权重稿](https://www.deepseek.com/news/v2-5-final/) | 已检查 | 结果限上述官方切片及准确版本 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog) 2025-01-13→12-02→11-04、[组织](https://github.com/MoonshotAI)与[官方域定日补查](../_sources/daily-20241214/DISCOVERY.md#日源顺序与停止点) | 已检查 | 没有确认的当窗相关原始事件；此切片不等完整历史档 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料 | 受阻 | 未查，不换入口 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[技术公告](https://www.zhipuai.cn/en/news?tab=2) 12-30→11-29/28 与官方域定点 | 受阻 | 旧研究目录未恢复，不能作零命中 |
| SRC-BYTEDANCE-SEED | [论文/博客官方 API](../_sources/daily-20241214/DISCOVERY.md#日源顺序与停止点) US 切片 12-19→12-08、12-12→10-11，博客次页终止 | 已检查 | 12-12 是机构合作公告，不披露机制；不以 CN 空响应保证覆盖 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)和[千帆 2024-12 变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年12月) 12-19→12-13→12-12 | 受阻 | 命中一条 Java/Python SDK 扩展，无新模型机制；独立旧研究档未恢复 |
| SRC-XIAOMI-MIMO | [官方中期报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)确认注册的 MiMo 首个开源语言模型在 2025-04 | 不适用 | 不外推到小米其它研究 |
| SRC-MINIMAX | [中/英 Blog、Agent Tech、组织与定日查询](../_sources/daily-20241214/DISCOVERY.md#日源顺序与停止点) | 受阻 | 现行档无可界定目标日的旧技术记录 |
| SRC-ARXIV | [官方 12-13 回放](https://web.archive.org/web/20241213024646id_/https://arxiv.org/list/cs/new)：395 New、46 Cross、314 Replacement，单页至 #755；[12 类主题切片](../_sources/daily-20241214/DISCOVERY.md#arxiv-主线切片与代表排除) | 已检查 | 宽页仅用于有界发现，不声明全学科召回 |
| SRC-OPENREVIEW | [NeurIPS 2024 会期](https://neurips.cc/Conferences/2024/Dates)定点核 Meta 已命中家族较早原稿关系；不扫全会 | 受阻 | Motivo 同题会期线索不足以重新限定首稿日；指定记录未查 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/publication/phi-4-technical-report/) | #83 精确技术报告与 Azure/HF 同一家族，不扩到整个机构 | 已检查 | 技术正文窗口已证；模型权重的首次开放单列，不用创建时刻代替 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Large Concept Models](https://arxiv.org/html/2412.08821v1) | 2024-12-13 | 子词自回归→主生成链在句子 embedding 上自回归，单独验 codec 保真和局部读写；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-DECODER-ONLY` [Ch18 主生成时钟](../../../../books/part-02-model/18-decoder-only.md#把主生成时钟移到句子表示) |
| [Byte Latent Transformer 代码公开](https://github.com/facebookresearch/blt) | 2024-12-13 | 固定词表→byte I/O、因果边界和按内容分配的全局计算；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 可变计算粒度](../../../../books/part-02-model/11-tokenizer.md#输出粒度改变的是预测问题不只是长度)；保存历史实现事件 |
| [Phi-4 Technical Report](https://arxiv.org/html/2412.08905v1) | 2024-12-13 | 以有选择的合成训练数据和分叉 token 的偏好对改变后训练数据预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配方多变量，不能从总成绩归因单步骤 |
| [Video Seal](https://arxiv.org/html/2412.09492v1) | 2024-12-13 | 逐帧嵌入→周期性计算并传播扰动；真实视频路径校准检测成本、画质及覆盖；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 codec 与派生路径](../../../../books/part-06-ai-infrastructure/72-security.md#多媒体标记必须跟随实际-codec坐标与派生路径)；不把水印当签名 |
| [Meta Motivo 代码及 HumEnv 公开](https://github.com/facebookresearch/metamotivo) | 2024-12-13 | 同一模拟身体中的奖励、目标和运动变为同一条件接口，用无动作标签运动限制 policy；2 + 2 + 2 = 6 | 标准完成 | 仅报告：发布与受限仿真控制实例，不升级为实物闭环证书 |
| [ExploreToM 代码公开](https://github.com/facebookresearch/ExploreToM) | 2024-12-13 | 固定故事→维护世界与观察者状态的程序，区分题目选择器和答案生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成故事规则与对被测模型选题的限制 |
| [Euclid](https://arxiv.org/html/2412.08737v1) | 2024-12-13 | 简单到困难的程序化视觉训练能改变几何难例学习，须与同时混合、只训难例分比；2 + 1 + 2 = 5 | 标准完成 | 仅报告：几何域课程设计，不外推自然视觉 |
| [DocVLM](https://arxiv.org/html/2412.08746v1) | 2024-12-13 | 纯 OCR 文本/扩大图像→冻结 VLM 同读图像及 OCR 布局查询，用不同 token 预算恢复阅读；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体文档负载中的两路预算，不授通用 OCR 替代 |
| [LLaVA-Zip](https://arxiv.org/html/2412.08771v1) | 2024-12-13 | 固定压缩率→依图像信息量选择压缩强度，保压缩预算与不压缩下的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单图像内容代理和特定 VLM |
| [HARP](https://arxiv.org/html/2412.08819v1) | 2024-12-13 | 区分可判短答、选项匹配和选项顺序稳定性，避免难度与答题协议混算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：竞赛题人口和有限评价证据 |
| [Inference-Time Diffusion Model Distillation](https://arxiv.org/html/2412.08871v1) | 2024-12-13 | 多跑 student 步→在早期加入 teacher 校正，须比较完整采样费用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部图像生成工作点 |
| [SMMF](https://arxiv.org/html/2412.08894v1) | 2024-12-13 | 一、二阶动量统一近方形因子化，区分持久 optimizer state、重建临时量和 step time；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定优化器的状态—重建取舍 |
| [MoSLD](https://arxiv.org/html/2412.08946v1) | 2024-12-13 | 独立 LoRA 专家→共享一侧低秩投影、保私有另一侧与 dropout；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务混合受限，非通用参数共享最优 |
| [RuleArena](https://arxiv.org/html/2412.08972v1) | 2024-12-13 | 最终规则问答分数→分别核规则选择和执行，隔离部分干扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可执行评价边界，不代表生产规则系统 |
| [EduKDQA](https://arxiv.org/html/2412.08985v1) | 2024-12-13 | 对题目与材料作配对知识替换，检验检索正确也未必覆盖模型内部事实；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成教材干预与闭集 QA |
| [ReFF](https://arxiv.org/html/2412.09173v1) | 2024-12-13 | 自然语言格式要求→可执行 checker 赋 reward，语义质量另测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：checker 支持域和任务特例，不代替运行时约束 |
| [GeLoRA](https://arxiv.org/html/2412.09250v1) | 2024-12-13 | 固定 rank→用层输入输出的 intrinsic dimension 估计分配 rank；2 + 1 + 2 = 5 | 标准完成 | 仅报告：估计器与模型均有限，不采用普适最优 rank 论断 |
| [CRVQ](https://arxiv.org/html/2412.09282v1) | 2024-12-13 | 同一 VQ 码率→重排关键通道并给其附加 codebooks，分开有效码率与执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小量额外 bits 换质量；未证端到端低延迟 |
| [Imitate, Explore, and Self-Improve](https://arxiv.org/html/2412.09413v1) | 2024-12-13 | 有限示范→按难度重采自身轨迹，分测筛选、混合与 DPO 的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：开放模型复现与有限策略证据，不等复现 o1 |
| [JuStRank](https://arxiv.org/html/2412.09569v1) | 2024-12-13 | 样本 judge 的一致率→单独校准聚合后的系统排序、偏爱和 decisiveness；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Arena 人群与聚合协议的实例 |
| [OLA-VLM](https://arxiv.org/html/2412.09585v1) | 2024-12-13 | 仅文字监督→训练阶段预测深度、分割或生成 teacher 的 embedding；2 + 1 + 2 = 5 | 标准完成 | 仅报告：表征与下游指标的局部变化 |
| [InternLM-XComposer2.5-OmniLive](https://arxiv.org/html/2412.09596v1) | 2024-12-13 | 单次视觉输入→流式感知与长时记忆变成可独立排程的模块；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原型任务结果不推出实时 SLO |
| [SynerGen-VL](https://arxiv.org/html/2412.09604v1) | 2024-12-13 | 共享视觉码兼问答和生成，同时用 token folding 对齐高分辨率理解的消费预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：阶段预算和同构比较有限 |
| [AgentTrek](https://arxiv.org/html/2412.09605v1) | 2024-12-13 | 文本教程不是执行真值；引导重放产生环境轨迹，再用评估器筛选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练数据获取成本和评估器资格，不授在线运行权限 |
| [Spectral Image Tokenizer](https://arxiv.org/html/2412.09607v1) | 2024-12-13 | 光栅 token 前缀→小波粗到细码流，允许先显示整体再添细节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本次是 Ch23 压缩/读出接口的有限 codec 实例，不开新链 |
| [PVC](https://arxiv.org/html/2412.09613v1) | 2024-12-13 | 用统一视觉 token 协议处理静图和视频，通过时间因果编码保留跨帧新增信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压缩 LLM 侧 token 不免视觉塔重复计算 |
| [V2PE](https://arxiv.org/html/2412.09616v1) | 2024-12-13 | 解耦视觉位置步长与文本步长，位置窗口与物理序列分别验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13 多轴坐标](../../../../books/part-02-model/13-position-encoding.md#多轴与结构坐标需要显式身份) |
| [SnapGen](https://arxiv.org/html/2412.09619v1) | 2024-12-13 | 小 denoiser 不够时分开优化 decoder 内存和跨架构多层蒸馏，再测端侧完整生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：手机与图像任务特定工作点 |
| [AdaStop v3](https://arxiv.org/html/2306.10882v3) | 2024-12-13 | 重要修订：形同双侧拒等而需宣告方向时，单列第三类错误与有限样本判断；不重复评分 | 深入完成 | 仅报告：不改早期顺序试验法归属，不把拒等当方向保证 |
| [PowerInfer-2 v3](https://arxiv.org/html/2406.06282v3) | 2024-12-13 | 重要修订：手机 decode 从 CPU 中心切到双设备并行、动态比率调整；不重复评分 | 深入完成 | 仅报告：实际设备、算子和测试负载的设计实例，不等网络 PD |
| [OmegaPRM v2](https://arxiv.org/html/2406.06592v2) | 2024-12-13 | 重要修订：加第二模型家族的过程标签对照及采集效率讨论；不重复评分 | 深入完成 | 仅报告：冻结预算和参考答案的生成监督；不让 outcome 自签中间步骤 |
| [Counting-Stars v4](https://arxiv.org/html/2403.11802v4) | 2024-12-13 | 重要修订：分离多证据检索和理由完整性，增加 F1 读出；不重复评分 | 深入完成 | 仅报告：确定性合成记录，不用一个 needle 指标认证整个上下文 |

## 4. 证据与知识整合

首次正文使用官方当日公告的精确 v1，重要修订按当前精确版；代码公开和后到正文分开写。正文与 artifact 相互佐证但不多计；以下为作者证据，不是代码复现或生产验收。未报告的服务 SLO、并发、端到端部署成本为 `Not Disclosed`；只报告能绑定具体评估口径的数值。

### [Large Concept Models](https://arxiv.org/html/2412.08821v1)

§2.1–2.5：先分句，再用固定 SONAR encoder 把文本映成连续向量；主模型预测下一句向量，可用 MSE、扩散或量化向量分支，最后由单独文本 decoder 生成表面序列。它不像 Ch18 的联合 token NTP/概念预测，句子向量成为下一主干步的真实历史，不保同一可见输出时钟。§2.2 Fig. 3 的 AutoBLEU 暴露长句切分边界；§2.5.2 Fig. 14 比较扰动下重建 BLEU 与外部语义余弦代理，链路对部分链接、数字与 ID 脆弱。§2.4.1 同训练来源的 1.4B smaLlama 在两项故事生成口径仍较强，§2.5.1 的理论 FLOPs 不等线上延迟，短句也可能有反侧；§3–4 的 7B 摘要/扩展只说明有限任务可行。已写入 [Ch18](../../../../books/part-02-model/18-decoder-only.md#把主生成时钟移到句子表示)：保留两条共存时钟，也保留需要逐字引文、代码或成熟流式接口时的 token AR。实际落盘段落、引用与相邻论证已由非书稿作者独立回读通过；不迁移局部数字或普遍性能结论。

### [Byte Latent Transformer 代码公开](https://github.com/facebookresearch/blt)

当窗证据是代码开放与[初始实现提交](https://github.com/facebookresearch/blt/commit/bcc039bb75aec70385fd5c148497d4ae86b526b5)；[后到 arXiv v1](https://arxiv.org/html/2412.09871v1) §2–3/§5/§7 只作技术细节核对。小型因果 byte 模型对下一 byte 的不确定性决定是否开新 patch；local encoder 聚合、global Transformer 按 patch 处理、local decoder 仍逐 byte 输出。论文在数十亿参数、数万亿训练 bytes 的有限 FLOP 比较中支持可行工程路线；FLOP 不是 CPU/GPU 墙钟，边界模型、local 两侧、patch 分布及 cache 都要计费，不采用宣传的通用倍数。Ch11 已承载 byte I/O、局部编解码、全局 patch 和净成本约束；Ch18 已有可变边界的另一实现。这里的熵门槛是指定的边界策略实例，不重复改书或把它当后来论文的精确首发日期。

### [Phi-4 Technical Report](https://arxiv.org/html/2412.08905v1)

§2–4 与 §6：14B dense 模型并未主要靠新架构；从原生高推理深度资料选 seed、再用多种合成、质量筛选、去污染及不同 pre/midtraining 配比。§4.3 在有结果验证器的任务上，从共享前缀比较后续成功率，构成偏好差异集中在单个候选 token 的 DPO 对；不是逐 token 在线 reward，也不保证找齐所有关键 token。主表对特定 STEM/数学任务的结果只能绑定不同模型的提示、数据与已有训练；报告自身还显示原生高质量问题的重要性，不能把“合成替代真实”或“普遍超过老师”写成结论。候选配方成本包括教师、生成过滤、失败 rollout 与多个数据阶段；单项作用未与全部变量等成本隔离。

### [Video Seal](https://arxiv.org/html/2412.09492v1)

§2.2–2.3、§4 和 §5.3：视频周期采帧计算扰动，并在该段复用，提取器再聚合多个帧的检测证据；图像预训练后模拟视频处理/编码器磨损，再调整提取器。作者在同一包装下比较多种图像水印底座，用不同变换、画质与提取口径分测；Fig. 11 的短 clip 结论是传播间隔可降低嵌入计算，提取样本少时检测变弱，且可能出现可见伪影。嵌入/提取的 CPU 处理和传输还有成本，固定 payload 的 bit recovery 不是固定误报下的发行认证。Ch72 已承载实际 codec、独立阈值和来源身份；OmniSealBench 是联合评价入口，不能替代相容人口的独立误报和跨编辑确认。不提供删除水印或规避检测的操作。

### [Meta Motivo 代码及 HumEnv 公开](https://github.com/facebookresearch/metamotivo)

[当时官方项目页](https://metamotivo.metademolab.com/) 和 [Meta 论文页](https://ai.meta.com/research/publications/zero-shot-whole-body-humanoid-control-via-behavioral-foundation-models/)说明 FB-CPR 用无动作标签运动轨迹约束 latent-conditioned policy，在同一潜在空间接入目标、运动和奖励。根据[后到技术稿](https://arxiv.org/html/2504.11054v1)的环境节与目标到达、轨迹跟踪、奖励任务对照，MuJoCo 的身体、控制频率、目标集与扰动范围都固定，训练还消费约 3000 万次在线环境交互。这里的 zero shot 是不为这些任务再训练，不是没有交互数据、任何目标都可达或已证实真机稳定；precision 与部署端安全 SLO 未披露。本日只采用代码/环境事件。

### [ExploreToM 代码公开](https://github.com/facebookresearch/ExploreToM)

[官方说明](https://ai.meta.com/research/publications/explore-theory-of-mind-program-guided-adversarial-data-generation-for-theory-of-mind-reasoning/)与[晚到 v1](https://arxiv.org/html/2412.12175v1) §2–4、Fig. 1/5：程序动作先维护世界的实际状态和各观察者状态，再生成按规则可核的题目；困难故事可以面向指定被测模型选择，文本改写后还需核状态是否被改变。叙事情境和状态跟踪对应的任务可以分测；训练数据构成反侧表明仅状态标签不足以覆盖复杂题。选难例不能代表自然任务分布，合成命题也不证明模型拥有通用心智；不把当前论文低分倒填历史不同版本的数字。没有网络/软件攻击方法进入报告。

### [Euclid](https://arxiv.org/html/2412.08737v1)

§3、§4 Fig. 4–7：程序生成几何图和可判标注；固定图像 token 数比较视觉塔，逐步训练由易到难，相较只用最难样本或混合难度对难题更有帮助；视觉塔冻结与更新也有差异。后续模型整体胜出混有训练和模型设计，不能归因给一条课程开关；合成几何外的自然图像、低清小物或连贯视频不获支持。

### [DocVLM](https://arxiv.org/html/2412.08746v1)

§3、Fig. 2、§4–5 / Tab. 3–4：VLM 权重冻结，训练带观察文字和布局的 OCR encoder 及其 64 个 learned queries；图像仍进入原路径。从直接塞入 OCR 字符串到全量 OCR 表征，再到紧凑查询，是信息、位置和 token 数三个不同对照；在 DocVQA 的 256 视觉 token 条件下，InternVL2/Qwen2-VL 表明额外 OCR 路径可以补视觉细字，而不是完全免 OCR 成本或免视觉。页数增长会继续增加 OCR 和图像处理；OCR 缺字、非文档视觉与文档外泛化须重验。

### [LLaVA-Zip](https://arxiv.org/html/2412.08771v1)

§3.2、§4.3–4.4：在 visual encoder 和 projector 间用图像信息代理选特征压缩率，与同样在训练中见过多种压缩尺度的基线比较。LLaVA-1.5 的 576、144、64 视觉 token 对应有限压缩档；原始 576 token 处略退，说明不是少 token 之外还无条件提高原模型。内容代理不是任务重要性，训练、测量和长图/视频负载的完整收益须分别验收。

### [HARP](https://arxiv.org/html/2412.08819v1)

§2–5：原始集 5,409 道竞赛题，主要可程序判分的短答是 4,780 道；模型排名在困难标签、短答和多选答法上不是同一数。§5.2–5.3 将同题变换选项顺序，汇报多次都命中与至少一次命中，区分偶然选择和稳定解答；顺序不稳也可能含评估噪声，不把每个变化都归为猜测。题源是公开竞赛且只覆盖指定年份和题域，不证明无污染或通用数学能力。

### [Inference-Time Diffusion Model Distillation](https://arxiv.org/html/2412.08871v1)

§3、§4 Tab. 1–3、限制段：早期将 teacher 的去噪预测来修正 student 采样轨迹，不再训练 student；作者在 MS-COCO 10K prompts 对照四步 student、另加一次 SDXL teacher 评估和更多 student 步，用 FID、ImageReward/PickScore 及每 prompt 墙钟分账。收益点不是“纯四步”或者无代价；结论限对应 scheduler、teacher/student、图像大小和供给模型时的硬件路径，真实服务吞吐与并发未知。

### [SMMF](https://arxiv.org/html/2412.08894v1)

§3–4、§5 Tab. 1–2 / Fig. 2、§6：把任意形状摊成较接近方形矩阵，分别保存两个动量的低秩边际，其中一阶符号仍逐元素占 bit；每步复原，利用梯度更新后再压回。有界 regret 定理在特定梯度和更新假设下，不是深网收敛保证。作者的 CNN、WMT Transformer/BERT 表分开列持久状态、单 batch 显存和运行时间；持久项改善不等 step 时间或总显存以同倍数改善。跨设备分片、同步和低精度实现、生产大模型吞吐不由储量公式推出。

### [MoSLD](https://arxiv.org/html/2412.08946v1)

§3–4 / Fig. 2 / Tab. 1：对多个 LoRA 专家共享一个低秩投影（原图记 A），另一侧保留专家差异，并以 dropout 控更新。使用单/混合任务和消融比较，不用“高 PEFT 比”替代部署内存；共享会限制独立增量子空间，受限任务没有证明高冲突、异模型或分布变化下总优于各自训练。

### [RuleArena](https://arxiv.org/html/2412.08972v1)

§3–5 / Tab. 7–8 / Fig. 4：将行李、NBA 和税规则转成可执行答案，分别检查应选规则是否出现和是否正确执行，也在同类规则的干扰、呈现形式和示例设置间比较。有时规则选对仍算错且更长文本会引入误选；真实业务的规则更新、越权、边缘格式和监管解释不能从三域合成题推出。

### [EduKDQA](https://arxiv.org/html/2412.08985v1)

§2、§3 / Tab. 4 和 Limitations：3,005 道教材题设置原材料和可控替代事实，先度量 BM25/embedding/重排定位，再度量回答，避免把内部知识冲突全归于召回；提供匹配证据后仍可能沿模型旧事实作答。当出现冲突不自动选择模型或文档为真；实际任务还需发布日期、身份和 authority。合成修改、固定教材检索库与选择题限制外推。

### [ReFF](https://arxiv.org/html/2412.09173v1)

§3–5 / Alg. 1 / Tab. 4–6：确定性 checker 分开度量格式满足与一般质量，再反馈迭代训练。部分 Llama-3 任务的格式分数显著提高，F1 不必同向，且测试时适配、训练数据适配和监督混合是分别结果，不能把一组当泛化。对于可验证输出仍应保留消费者侧 schema、语义及授权验收，不由 reward 通过当有效行动。

### [GeLoRA](https://arxiv.org/html/2412.09250v1)

§3.2–3.6 / Tab. 1–5：用 TwoNN 估各层表示的 intrinsic dimension，再以几何变化代理分配 rank；受假设约束的下界不等给出最优 rank。DeBERTaV3 的 GLUE/QA、Phi-2 指令任务与固定、高 rank 对照只是同作者有限切片，估维要另外跑前向和样本，Tab. 4 训练时间也不是总准备成本。更换数据、尺度、表示基底或 PEFT 模型需重新验 rank 和效果。

### [CRVQ](https://arxiv.org/html/2412.09282v1)

§4–6 / Tab. 1、3：按权重通道重要性重排，并让很少的关键通道消费附加 VQ codebook，其他通道维持低成本。Llama2-7B 相对 AQLM 的极低比特结果需连同约 0.06 bits 额外预算、校准/拟合一起读；表中的矩阵向量组件测速与完整模型吞吐不同，且没有等 bits、等质量、等 kernel 适用的普遍结论。压缩大小不直接代表设备算子可执行和同 SLO 容量。

### [Imitate, Explore, and Self-Improve](https://arxiv.org/html/2412.09413v1)

§2.2–2.3、§3 Tab. 3–4：Qwen2.5-32B-Instruct 学习有限长思维示范，接着对较难问题采自身候选、按结果筛选再训练；数据混合和 DPO 与 SFT 的消融分开。MATH/AIME/GPQA 的训练选题、候选次数、答案过滤和测试长度不能和商业模型混为同协议；未发现“越长越好”或商业模型内部算法的证据。

### [JuStRank](https://arxiv.org/html/2412.09569v1)

§2–6、Tab. 2 与 Limitations：让多种 judge 对固定候选系统输出打分，再聚合分数与 Chatbot Arena 人类投票次序比较，按 Kendall τ 看系统级排序。系统偏爱、判断幅度和聚合会作用于排名，单样本胜率或自一致不能替代整组校准。Arena 人群、题型、时间和系统先验都改变测量，不推到陌生任务；不能拿文中人类排序当普遍真值。

### [OLA-VLM](https://arxiv.org/html/2412.09585v1)

§3–5 / Tab. 4、5：以独立视觉 teacher 的深度、分割和生成 embedding 作内部预测监督，外部仍用语言接口。作者比较训练阶段开闭监督，预训练使用这些 losses 在有限 VLM 上更好；所测 probe 解码和下游一并变化，不证明 embedding 含真实深度、模型会在每次回答实际使用该线索，或额外 teacher 训练免费。

### [InternLM-XComposer2.5-OmniLive](https://arxiv.org/html/2412.09596v1)

§3.1–3.4、§4 / Tab. 4–5：感知从流中读当前切片，长记忆根据历史更新，问答再消费当前和历史观察；这样可调整感知、摘要与回答节奏，不必每次把完整流重编码成一次问题。作者在视听/长视频基准比较质量，不使用这些静态问答分数作流式丢帧、过期观察、可打断时延或长连接SLO证据；输入失去上下文时仍需记录状态和时间边界。

### [SynerGen-VL](https://arxiv.org/html/2412.09604v1)

§3、§4–5 / Tab. 6：离散图像码共用生成模型，理解时可把相邻高分辨率视觉码折叠进入语言侧，并用视觉 expert 分阶段对齐。与不折叠的同类实验有质量方向证据，但理解和生成有不同预测预算；折叠不等全图无损信息、无需 codec，公开比较也不授相同端到端算力成本。

### [AgentTrek](https://arxiv.org/html/2412.09605v1)

§2.1–2.3、§3 / Tab. 3–5：已有教程文字供任务分解，不当轨迹；环境重放生成可检查观察/动作，再由独立评估器选样。作者在 WebArena 自托管评测比较 Qwen2.5-7B-Instruct 用不同数据训练的结果；评估成功率和原始教程筛过率必须在成本分母内，任何有副作用的真实网页并不因训练有记录就得到授权。不提供扩大网页自动操作的步骤。

### [Spectral Image Tokenizer](https://arxiv.org/html/2412.09607v1)

§4、§5 / Tab. 1 / §6：先做 DWT，按整体低频再逐尺度细节排列，scale-causal mask 让高层不反向改变已编的粗尺度；先解少量 token 可见全图较粗预览，不像 raster prefix 只看部分空间。ImageNet 多尺度重建的同作者对照显示最高分辨率略有代价；正交变换本身的精确性不等向量量化和局部生成无损，编码/逆变换都占成本。暂无跨生成器或生产交付时延证明。

### [PVC](https://arxiv.org/html/2412.09613v1)

§3.1–3.3、§4 Tab. 2–4：把单图重复成静态视频，视觉塔沿时间消费过去，再用 AdaLN/space-to-channel 压给语言主干，默认每帧 64 token。消融的局部收益要与 2B 缩短训练条件一起读；每帧 LLM token 少并不消除重复图像计算，表 4 单图和视频入口的 FLOPs/FPS 不可替代完整 streaming SLO。远程稀疏变化、快运动或细节不能用平均视频分数直接批准。

### [V2PE](https://arxiv.org/html/2412.09616v1)

§3.2、§4.1–4.4 / Tab. 1 / Fig. 6：文本仍以单位步长，视觉 token 使用可变较小坐标增量，训练使模型适应多种位置放置。同实际 token 的不同坐标对照支持位置贡献，训练数据加长和新模型也共同作用；1M 是作者的多模态检索测试范围，不是百万 token 任意任务准确、无损视频或 1M token 的等延迟交付。Ch13 已解释视觉位置几何与真实 token/KV 开销不互替，保留位置身份、继续训练分布及缓存兼容条件。

### [SnapGen](https://arxiv.org/html/2412.09619v1)

§3.1–3.4、§4 与 App. A：小 UNet 结构、轻量 decoder 与跨结构 teacher/步数蒸馏共同形成工作点，端侧尤其不能忽略 decoder 的 OOM 与时长。iPhone 16 Pro Max 的 1024² 四步生成计时不含加载，iPhone 15 Pro 的逐步/decoder 对照也不能同计为前者端到端；GenEval/DPG 和 256² ImageNet FID 对应不同协议。不采任意手机同吞吐或质量领先结论。

### [AdaStop v3](https://arxiv.org/html/2306.10882v3)

Replacement #459 对比 [v2](https://arxiv.org/html/2306.10882v2)：顺序置换/提前结束原版已有，v3 §2.5、§3 及 App. B.2 把双侧检验的拒等与方向判断分开，指出集中性差时经验均值方向不可靠。有限方差下的渐近讨论不等任意小样本的单向保证；MuJoCo 固定任务上的预算结果不覆盖异任务、重用 seed 或改看多组输出后的选择。只记录防止误读原统计承诺的修订。

### [PowerInfer-2 v3](https://arxiv.org/html/2406.06282v3)

Replacement #539 对比 [v2](https://arxiv.org/html/2406.06282v2)：神经元簇、存储受限路径并非新增；v2 §4.1.2 CPU-centric，v3 §2.3–2.4、§4.1.2–4.1.3 按已测稀疏形状，将主要稀疏部分给 CPU、把合适工作给 NPU，随活跃序列数切换预备的静态计算图，不是在线测时延再求最优划分，不能预设“有 NPU 就净快”。OnePlus 12/ Ace 2 的存储、统一内存带宽、传输与相同模型精度共限，Tab. 2 的 Mistral-7B 单设置及端侧系统对照不能转成通用 decode、数据中心 PD 或 SLO 保证；复杂度超出 profile 时保原 CPU/已验执行路径。

### [OmegaPRM v2](https://arxiv.org/html/2406.06592v2)

Replacement #540 对比 [v1](https://arxiv.org/html/2406.06592v1)：利用末端结果标注中间过程、二分定位/MCTS 复用已在 v1。v2 §4 Fig. 3/Tab. 1 在 MATH500/GSM8K 并列 Gemini Pro 和 Gemma2 27B 的验证器结果，§4.4 单列相对 rollout 费用；对照的是同生成/候选设置下的不同标签来源，不能把整合系统增益转给二分本身。标注取决于完成模型及答案验证，错误前缀偶然答对或正确前缀没采到正例仍是噪声，不能拿作人工步骤真值、跨域保证或真实总训练费。

### [Counting-Stars v4](https://arxiv.org/html/2403.11802v4)

Replacement #501 对比 [v3](https://arxiv.org/html/2403.11802v3)：增强双语多证据测试的分项读数（§3–4 Tab. 4–5、7），除是否找对指定信息外，新增 F1 口径核输出集合的遗漏和多报。没有把标记式搜索指标当成推理精度；不同搜索/推导评分不跨表相加，合成确切目标与真实业务口径变化、长文冲突或资源预算也不同。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- **历史根稿日期**：[Meta 综合稿](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/)只印 Dec 12；不能用其它项目、社交帖或当前卡片倒推全部子材料。Motivo 仅采用可核 artifact。[Memory Layers 仓库](https://github.com/facebookresearch/memory)的历史 WatchEvent 只证北京 12-13 07:43:57 前已可见，不证首开放；其当前论文页、仓库创建或私有期间亦可能发生的 push 不能单独给出首次。需带时区的原发布、历史正文或明确公共 release 事件，届时只重开对应家族的日期。
- **历史日源**：恢复能涵盖北京 2024-12-13 且可识别标题、版本的 Z.ai、ERNIE、MiniMax 当时研究目录；已核 SDK 和现代目录的窗边可保留，空切片不作零命中。
- **用户暂停**：整个腾讯混元源及不可分材料、指定 OpenReview 项保持隔离，只有用户解除暂停才按该项重开；AI for Science 不在本轮任务内。
- **窗外线索**：BLT 和 Memory Layers 的 arXiv v1 到北京时间 [12-16 公告](https://web.archive.org/web/20241216023601id_/https://arxiv.org/list/cs/new)，ExploreToM 到 [12-18 公告](https://web.archive.org/web/20241218032741id_/https://arxiv.org/list/cs/new)；只分别记可核正文事件，不把两项当日已核实现复制为新家族。OpenAI Projects 亦属后续窗口。

## 6. 复核

复核者：主协调（非本日报作者）；`day20241214` 独立复核 Ch18 的实际写入、作者 §2.1–2.5 和相邻论证。

结论：通过

核对 32 个家族的身份、证据与处置，其中 29 个有正式 arXiv 榜位（4 条 Replacement），3 个有当窗独立公开 artifact。区分 LCM 主句子历史、BLT byte I/O 的局部／全局执行和 V2PE 位置坐标；不重记关联仓库、后到论文或补卡。对 HadaCore、旧 PowerInfer 正文、OpenAI Day6、Clio 部署复述及未定日期的 Meta 证据做代表抽检，不复查全部宽页。更正了 PowerInfer-2 执行图由活跃 batch 条件切换、Phi-4 偏好对的单 token 粒度，并去掉未充分配平的手机时长数字。RoPE v2 已有 v3 所称新增的两组模型对照；仅披露计算口径不够作为新证据，改列发现记录。保留 §5 的历史原件限制。V3、相对引用及空白检查通过。
