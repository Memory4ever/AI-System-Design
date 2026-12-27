# Daily Research — 2023-02-25

**规范：** V3
**窗口：** 2023-02-24 ～ 2023-02-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:16:59+08:00

## 1. 结论

当窗 9 个材料家族经非作者独立验收，8 项标准、1 项深入；未确认应另收的重要修订。RETRO 把低重叠 chunk 的平均损失收益拆到了具体 token，净收益集中在可重叠位置；DiffusioNeRF 表明几何误差和新视角指标不必同向。Books 2 项已有覆盖、7 项仅报告，无改书。LLaMA 公布时间边界、arXiv 原榜及部分机构目录缺口仍按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)实取 1492，唯一当窗的 [AGI 规划原文](https://openai.com/index/planning-for-agi-and-beyond/)是治理原则，无新技术协议或实测 | 已检查 | 只限所取得的 RSS 历史切片 |
| SRC-ANTHROPIC | Research 精确 CDX 空，[03-09 近邻](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research)窗外 | 受阻 | 缺可读同期原发 |
| SRC-GOOGLE-AI | 精确 Atom 双条；Health 范围外，[普通离线 RL 博客](https://research.google/blog/pre-training-generalist-agents-using-offline-reinforcement-learning/)重述早期 [2211.15144v1](https://arxiv.org/abs/2211.15144v1)；Pubs/DeepMind 各只有非本窗近邻 | 受阻 | 早论文不是本窗新机制；需两目录原实物或具名原发 |
| SRC-META-AI | 当窗 Newsroom 空，FAIR 精确 CDX 空且仅 02-22 近邻，LLaMA 首公开边界另留 | 受阻 | 窗外近邻不可代研究目录，也不能用作上下界全落本日 |
| SRC-QWEN | [具名产品原公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11 | 不适用 | 只限具名 Qwen |
| SRC-DEEPSEEK | 官方研究原入口本窗历史 CDX TLS 失败 | 受阻 | 缺本窗具名原件或目录 |
| SRC-MOONSHOT | Kimi 技术页同期 CDX TLS；[具名组织披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)所指上海 Moonshot AI 在 2023 年 4 月成立 | 不适用 | 只限具名路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除暂停才开启 |
| SRC-ZAI | [GLM-130B 单一当窗提交](https://github.com/THUDM/GLM-130B/commit/7f173abe970a5be8318ab78810cf65cb362b7f3e)实核仅 README 致谢删除 31 行，无实质变更；Research 历史检索不充分 | 受阻 | 仅关闭此仓变更，不推全目录 |
| SRC-BYTEDANCE-SEED | [论文英目录](https://seed.bytedance.com/en/public_papers) API 2023 年 11 项，02-20 和 05-25 标签之间无本窗项 | 已检查 | 仅回填标签，不直接认定历史公开日 |
| SRC-BAIDU-ERNIE | [ERNIE develop 窗口接口](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-23T16%3A00%3A00Z&until=2023-02-24T15%3A59%3A59Z)有效空；技术站原目录检索 TLS | 受阻 | 单仓提交不能补原发布 |
| SRC-XIAOMI-MIMO | [发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个 MiMo 开源推理语言模型 2025-04 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | [官方中文 Blog](https://www.minimaxi.com/blog)同期精确 CDX TLS ，未得本窗原件 | 受阻 | 需同期可读题录或具名技术稿 |
| SRC-ARXIV | 实际前后近邻版头 Mon 20 / Mon 27，精确 CS/CL CDX 空；DataCite 字段投影两页实际 701 唯一 DOI，主题收窄，仅逐项 v1 联合范围 | 受阻 | 缺 Fri 24 Feb 原榜及此窗 Cross/Replace 证据 |

查询、原件和实际停止点见[发现记录](../_sources/daily-20230225/DISCOVERY.md#发现与停止点)。

## 3. 候选与判断

[分层排除](../_sources/daily-20230225/DISCOVERY.md)及[独立准入](../_sources/daily-20230225/ADMISSION_COORDINATOR.md)。逐项日期为北京单日归属，不据登记秒值写精确首发时刻。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Active-Prompt](https://arxiv.org/html/2302.12246v1) | 2023-02-24 | 用多样本分歧分配人工示范标注；2 + 2 + 1 = 5 | 标准完成 | 仅报告：特定多采样协议下的人工示例选择 |
| [Multimodal PID](https://arxiv.org/html/2302.12247v1) | 2023-02-24 | 用估计器分解相对任务的三类跨模态信息；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 任务依赖与相关性](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#任务依赖相关性与取源标签) |
| [DiffusioNeRF](https://arxiv.org/html/2302.12231v1) | 2023-02-24 | 联合 RGBD patch 先验约束静态重建；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态 NeRF 逐场景优化的局部质量取舍 |
| [InfoSeek](https://arxiv.org/html/2302.11713v1) | 2023-02-24 | 拆开视觉实体辨认、外部事实读取与评价人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：v1 评估协议与实体瓶颈，非新通用视觉检索接口 |
| [VoxFormer](https://arxiv.org/html/2302.12251v1) | 2023-02-24 | 用稀疏深度查询与估计补全区分观察和推断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉占用/语义补全特定网格上的对照 |
| [Language Model Crossover](https://arxiv.org/html/2302.12170v1) | 2023-02-24 | 借模型产生候选而由外部量尺评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：短字符串的格式、新颖性和外部度量分账 |
| [RETRO Generalization](https://arxiv.org/html/2302.12128v1) | 2023-02-24 | 目标词级重叠析因反驳低重叠 chunk 收益即泛化；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 训练污染与运行时泄漏](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据)；token 析因留报告 |
| [Side Adapter Network](https://arxiv.org/html/2302.12242v1) | 2023-02-24 | 分开区域提案与共享冻结特征的语义读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定视觉骨干上的读出、掩码和系统预算 |
| [Teacher Intervention](https://arxiv.org/html/2302.11812v1) | 2023-02-24 | 训练中逐步撤回教师中间状态干预；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三值权重 QAT 的训练调度和预算实例 |

## 4. 证据与知识整合

### [Active-Prompt](https://arxiv.org/html/2302.12246v1)

§2–3 从普通算术问答的多次答案中量分歧，再把人工示范预算给选中的题，不改基座。表 2 的 code-davinci-002、GSM8K 自一致性/随机/分歧为 78.0/78.6/82.2；表 3 的 variance 选择为 75.2，低于自一致性的 78.0。无人工示范辅助初筛的 zero-shot 变体不等最终无人工标注，且推断按 §3.3 每题 40 个样本。全部初筛多生成、示范成本和推理投票都计费，不把分歧当错误概率或事实标签。

### [Multimodal PID](https://arxiv.org/html/2302.12247v1)

§2–3 相对同一个目标，把两模态对它的信息拆成独有、冗余与协同；CVX 按整体经验分布优化，Batch 是可扩展代理。表 1 的共享潜变量任务，冗余估计 0.16 与 0.29，主要方向一致但数值不可替换；表 4 中 VQA 2.0/CLEVR 协同分别为 4.92/5.16（乘 10⁻³），依赖特征编码与人口。App. E.1 明列离散稀疏性、代理误差无现成界。Ch23 已将同类分解限定为依赖诊断，不是跨模态内容真值或因果结论；不另写具体估计器。

### [DiffusioNeRF](https://arxiv.org/html/2302.12231v1)

§3.3 用冻结的 RGBD patch 扩散先验约束 NeRF 渲染结果，另付先验训练与逐场景梯度。表 3 同几何基线再加扩散项，DTU 全视角 Chamfer-L1 1.36→1.21，仍不及表 2 的 MonoSDF 0.73；LLFF 三视角聚合误差 0.118→0.127，PSNR 19.88→19.79。§3.4 作者约报单 A100 每场景 30 分钟（12k 步），未提供同等预算的先验增量墙钟。不能把 DTU 的全视角几何结果说成少视角或渲染质量普遍提升。

### [InfoSeek](https://arxiv.org/html/2302.11713v1)

§3.3、§4 分开未见题与未见实体、有 KB 与无 KB。表 4–5 的 Human 未见实体 PaLI-17B 无 KB 为 5.9，CLIP→FiD 为 17.6；模型、规模与可用信息同时改变，不是单因素。表 6 的 Wikidata 验证实体 oracle 把 FiD 从 20.9 提到 52.5，仍远非满分，实体读取与事实答复皆须独立验收。Ch23 已有实体候选条件和未见人口不等于无外部知识的原则；本窗保留 v1 基准的具体反例。

### [VoxFormer](https://arxiv.org/html/2302.12251v1)

§3.4–3.5 深度提案只给一部分体素提供图像查询，其余体素通过模型补全，不是这部分已被传感器观测。表 4 occupancy 提案约 10–20% 密度，显存表值 14.6 G、mIoU 12.4；全稠密为 18.5 G / 10.1，随机 20% 为 14.9 G / 8.9，密度本身不是收益。§4 的表 6 最高分辨率不等最好语义 mIoU。数值只属评测占用网格及训练设置，不签真实场景完整、自由空间或设备安全。

### [Language Model Crossover](https://arxiv.org/html/2302.12170v1)

只采用 §4.1 的短字符串普通任务。模型生成候选，规则查格式，另有任务评分；图 2 随父样本更多有效率趋近 100%，新候选数却在四个父样本达峰，五个输入更常复制。简单 OneMax 20 次中 19 次找到完美串；随机适应度对照不替代全面同预算领域算子。生成、合法性筛、重复和评估都计费；小任务不能承载自治、代码执行或一般搜索优越性。

### [RETRO Generalization](https://arxiv.org/html/2302.12128v1)

§2.3/§3 用近 425M（不含 embedding）的作者复现，验证可检索训练与验证的并集，排同一源文档；off 移除检索 cross-attention，非同结构随机邻居控制。全域损失报告降 11%，但按每个目标 token 与邻居的连续左侧重叠分桶，图 3 的 n=0 有正负两向、净值略负，桶还含无邻居首 chunk；n>0 聚合贡献为正。短重叠 chunk 的平均收益不能证明新知识，也不能反证所有 RAG 或非重叠单例无益。Ch66 已区分运行时取得答案与训练记忆及观察结果，保留该受限诊断实例，不改章。

### [Side Adapter Network](https://arxiv.org/html/2302.12242v1)

§3 分离 mask 候选和区域语义读出，side adapter 为共享 CLIP 特征另产 attention bias，不是每个 mask 独立重跑全骨干。表 3 单 Titan Xp、640² 单图、ViT-B/16，SAN 为 64.3 GFLOPs / 15.2 FPS，作者重实现 MaskCLIP 为 307.8 / 4.1；8.4 M 只数可训练参数。表 4 无 fusion 21.1 mIoU，stem-only 20.0，四层 27.8；§4.3 换大词表有近类混淆。固定框架和输入的数字不代表多租户/多 batch SLO。

### [Teacher Intervention](https://arxiv.org/html/2302.11812v1)

§4/Table 1 从教师注意力输出替换过渡到图替换，再恢复学生自身三值权重路径；部署不调用教师。§5 表 3 同 Budget-O、BERT-base CoLA，TernaryBERT 49.44±1.11、TI-G 51.98±1.35，未追平全精度 58.04；表 3 的 BERT-large Budget-O4 MRPC 为 89.12 对 88.74，也非普遍胜。表 5 的 ViT-B ImageNet 75.40→76.66，未外推解码器或全模型激活位宽。教师前向/中间状态与学生阶段预算要计，不等步数就等实际费用。

更细的确版定位及未采用边界见[作者证据](../_sources/daily-20230225/EVIDENCE.md)。无 Books 写入。

## 5. 缺口与下一步

- 无内部待办。以下为本窗终态保留项，只按所列条件定点重开。
- 外部隔离：缺实际 Fri 24 Feb 公告的全 CS New/Cross/Replace 或同期列表邮件，仅重开受影响的主题切片。LLaMA 的 [FAIR 最早实读同题页面](https://web.archive.org/web/20230224160919id_/https://research.facebook.com/publications/llama-open-and-efficient-foundation-language-models/) 已在窗外，只给公开上界；窗口前侧 WatchEvent 不证明技术根稿已公开，之后的仓公开事件不等所有渠道首发。只接受能把同核心作者原发绑定到窗内的时间和内容正证，不移动既有日期。
- 机构恢复只接受上表相应发布渠道的同窗原题录或带公开日期的具名作者原件；GLM/ERNIE 指定仓的已核结果不替主站目录。Hunyuan 仅用户解除暂停后重开。外部保留不用于候选、Books 或无遗漏判断。

## 6. 复核

复核者：主线程协调者（非本日报作者）

结论：通过

[日级独立终审](../_sources/daily-20230225/FINAL_INDEPENDENT.md)核九项确版与 Books 处置，并确认旧榜缺失、LLaMA 跨日、机构窄切片和退出条件；复用[逐篇独立准入](../_sources/daily-20230225/ADMISSION_COORDINATOR.md)。无 Books 写后待办；V3 结构校验通过，不代语义终审。
