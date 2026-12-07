# Daily Research — 2024-01-04

**规范：** V3
**窗口：** 2024-01-03 ～ 2024-01-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T16:06:50+08:00

## 1. 结论

已取得北京时间 01-03 的 arXiv CS 原榜：364 个唯一身份。经范围、贡献与版本筛选后，25 项候选（18 New、2 Cross、5 项重要修订）均已审阅及独立复核，其中 18 项标准、7 项深入。Ch24 新增只复用旧注意力权重、保留当前 V 的条件；Ch22 新增近远位置坐标不同但共享同一次归一的取舍，两处均独立核对实际写入。ChatGLM3 六条仓库记录仅支持许可证/说明和下载链接变化。未恢复的同期档案与版本分母冲突只按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1441 项转北京时间，01-03 无返回项；实读 [12-31 Research 回放](https://web.archive.org/web/20231231210422id_/https://openai.com/research/)，具名项为 12-14。 | 受阻 | RSS 和窗前实体档均不代当期 Research 目录。 |
| SRC-ANTHROPIC | 实读 [12-20 Research](https://web.archive.org/web/20231220125329id_/https://www.anthropic.com/research)与 [01-17 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)邻档；已见旧研究和 12-19 公告，后者生效时间非技术发布；Alignment 具名稿为 01-14。 | 受阻 | 当期 Research/News 目录未恢复，邻档和选集不能替代。 |
| SRC-GOOGLE-AI | [一月博客](https://research.google/blog/2024/01/)最早 01-08；[DeepMind 论文第 7 页](https://deepmind.google/research/publications/page/7/)跨 01-04 与 12-25、读到 12-10；实读 [01-06 Publications 邻档](https://web.archive.org/web/20240106094606id_/https://research.google/pubs/)15 个详情路径及四项早稿。 | 受阻 | 前两目录未见本窗命中，普通 Publications 卡片无逐日公开字段，不能代当期日级覆盖。 |
| SRC-META-AI | 实读 [01-02 FAIR 档](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)，早于窗口且为精选；[Engineering 月归档](https://engineering.fb.com/2024/01/)三篇正文最早 01-11。 | 受阻 | Engineering 和精选不能代当期 FAIR 研究目录。 |
| SRC-QWEN | [博客 p9](https://qwenlm.github.io/page/9/)末页跨 01-23 与 2022；Qwen、Qwen-VL main 精确 UTC 日过滤均无提交。 | 已检查 | 限可见博客和两仓主分支，不扩成所有历史。 |
| SRC-DEEPSEEK | LLM/Coder main 精确 UTC 日过滤均无提交；两份[具名技术报告](../_sources/daily-20240104/CONTINUATION.md#机构有界续核)的 v1 提交均晚于窗口。 | 已检查 | 不由提交字段倒推站外发布史。 |
| SRC-MOONSHOT | [Kimi 早期站点](https://kimi.moonshot.cn/)精确原址近窗 CDX 空；官方回顾标平台公测 01-31，[更新记录](https://platform.kimi.com/blog/posts/changelog)最早 04-30。 | 受阻 | 尚无当窗的早期研究目录或官方技术正文。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 不适用 | 授权排除，非当天无发布。 |
| SRC-ZAI | [ChatGLM3 main](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-02T16%3A00%3A00.000Z&until=2024-01-03T15%3A59%3A59.999Z)六条均追到父节点与改动路径；[#692](https://github.com/zai-org/ChatGLM3/pull/692/files)改根许可证与 README，另列模型协议；[#686](https://github.com/zai-org/ChatGLM3/pull/686.patch)只补链接。 | 受阻 | 主仓已查；可见 Research 和发布说明不达本窗，尚无同期研究目录。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)US 返回 47/52，CN 无实体；博客 US、CN 各 2 个；[方舟原始公告](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)近邻 01-02/01-12，已返回内容本窗无命中。 | 受阻 | 未返回的实体不能记零；只重开可取得的缺页或具名技术内容。 |
| SRC-BAIDU-ERNIE | [英文技术入口](https://ernie.baidu.com/blog/en/)返回当前首页型内容；中、英、根地址近窗 CDX 均空；ERNIE main 日期过滤无提交。 | 受阻 | 当期官方技术目录或具名正文未恢复。 |
| SRC-XIAOMI-MIMO | [官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记首个 MiMo 开源推理模型于 2025-04 发布。 | 不适用 | 不是当窗已有的模型来源。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)、[英文](https://www.minimax.io/blog)、Agent 技术入口不达本窗，旧新闻三个主机变体近窗 CDX 空；可定日的官方回顾 2024-08-31。 | 受阻 | 需要同期官方正文或发布对象；现页日期不证明 01-03 无发布。 |
| SRC-ARXIV | [终窗原榜](https://web.archive.org/web/20240103153225id_/https://arxiv.org/list/cs/new)三栏均 Wed 3 Jan。[核对回执](../_sources/daily-20240104/INDEPENDENT.md#原榜和来源止点)记录筛选、末项、重要修订和两个 Cross 入选（CCSR 与 Group Masked LM）。 | 已检查 | 限注册主题；Group Masked LM 的母分类回放未恢复，明确的 CS Cross 与精确 v1 足证本窗可见身份。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DocLLM v1](https://arxiv.org/html/2401.00908v1) | 2024-01-03 | 以 bbox 空间打分与块填充补 OCR 序列；2+2+2=6 | 标准完成 | 仅报告 |
| [Diffusion attention reuse v1](https://arxiv.org/html/2401.01008v1) | 2024-01-03 | 固定去噪步网格，按层有选择地缓存注意矩阵；2+2+2=6 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS`：[Ch24 替代对象](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不改生成目标时预测计算值仍是一层新的近似)，写后已复核 |
| [Self-Extend v1](https://arxiv.org/html/2401.01325v1) | 2024-01-03 | 同一注意分布内的近端原位置与远端分组位置；2+2+2=6 | 深入完成 | 整合 `MODEL-LONG-CONTEXT`：[Ch22 位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)，写后已复核 |
| [SPIN v1](https://arxiv.org/html/2401.01335v1) | 2024-01-03 | 由原参考和前一轮模型生成配对，换负例而非仅重复 SFT；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [偏好对的选择和来源](../../../../books/part-04-training-system/34-dpo.md#preference-pair-选择是实验设计不只是数据量选择) |
| [KnowEdit v1](https://arxiv.org/html/2401.01286v1) | 2024-01-03 | 将直接编辑、泛化/关联迁移与无关行为保持分报；2+2+2=6 | 标准完成 | 仅报告 |
| [Group Masked LM v1](https://arxiv.org/html/2401.01099v1) | 2024-01-03 | 双层码本的组间条件化、组内并行及质量代价；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [组内依赖](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从一个位置改为一组位置谁来承担组内依赖) |
| [Memory Gym v2](https://arxiv.org/html/2309.17207v2) | 2024-01-03 | 新公开的编码对照和全可观测训练消融限制了弱基线的解释；重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [观察和记忆边界](../../../../books/part-07-agent/77-memory.md#context-与-memory-的状态边界) |
| [FuseMix v2](https://arxiv.org/html/2312.10144v2) | 2024-01-03 | COCO 5K 固定列头下修正两方向数据的位置；重要修订（评价纠错），不重复评分 | 深入完成 | 仅报告 |
| [FlashVideo v1](https://arxiv.org/html/2401.00869v1) | 2024-01-03 | 视频生成区分长串 recurrent retention 和插帧中的局部 token 重用；2+2+2=6 | 标准完成 | 仅报告 |
| [TrailBlazer v1](https://arxiv.org/html/2401.00896v1) | 2024-01-03 | 稀疏 bbox 关键帧通过两个注意分支控制视频内位置；2+1+2=5 | 标准完成 | 仅报告 |
| [LaFFi v1](https://arxiv.org/html/2401.00907v1) | 2024-01-03 | 微调时直接预测批注，提供答案监督之外的局部对照；2+1+2=5 | 标准完成 | 仅报告 |
| [GenH2R v1](https://arxiv.org/html/2401.00929v1) | 2024-01-03 | 程序化场景规模和未来预测目标共同影响接手策略迁移；2+2+2=6 | 标准完成 | 仅报告 |
| [Auffusion v1](https://arxiv.org/html/2401.01044v1) | 2024-01-03 | 对齐编码器的更换显示音质和多事件语义不能由单一代理代表；2+1+2=5 | 标准完成 | 仅报告 |
| [DiffuseSG v1](https://arxiv.org/html/2401.01130v1) | 2024-01-03 | 把异构图状态的邻接、关系及布局联合生成，分别验结构与图像；2+2+2=6 | 标准完成 | 仅报告 |
| [ZOE v1](https://arxiv.org/html/2401.01218v1) | 2024-01-03 | 由前置模型产生并筛选训练回答，对照输入位置依赖切片；2+1+2=5 | 标准完成 | 仅报告 |
| [VideoDrafter v1](https://arxiv.org/html/2401.01256v1) | 2024-01-03 | 跨场景共享同一实体参考而不共享整段视频状态；2+2+2=6 | 标准完成 | 仅报告 |
| [CharacterEval v1](https://arxiv.org/html/2401.01275v1) | 2024-01-03 | 角色维度、人评相关和分割单位分别诊断；2+1+2=5 | 标准完成 | 仅报告 |
| [ScatterFormer v1](https://arxiv.org/html/2401.00912v1) | 2024-01-03 | 变长视觉窗口内按实际活跃项累计状态，减少 padding/reorder；2+2+2=6 | 标准完成 | 仅报告 |
| [EMGD v1](https://arxiv.org/html/2401.01054v1) | 2024-01-03 | 对并行持续学习新增弹性下降和重放样本修改的对照；2+2+2=6 | 标准完成 | 仅报告 |
| [Relational DeepSym v1](https://arxiv.org/html/2401.01123v1) | 2024-01-03 | 把关系表示变为规划器可直接验收的符号前提和效果；2+2+2=6 | 标准完成 | 仅报告 |
| [Large Legal Fictions v1](https://arxiv.org/html/2401.01301v1) | 2024-01-03 | 把错误前提应拒与正确前提误拒一起验，揭示“成功拒绝”的误计；2+2+2=6 | 标准完成 | 仅报告 |
| [CCSR v1](https://arxiv.org/html/2401.00877v1) | 2024-01-03 | 截断结构去噪，把末端细节交给解码器并分别验多种子一致性；2+2+2=6 | 标准完成 | 仅报告 |
| [Jina Embeddings 2 v2](https://arxiv.org/html/2310.19923v2) | 2024-01-03 | 新增 large 规格表项与 GLUE 结果，两处参数量口径冲突；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [InstructAny2Pix v2](https://arxiv.org/html/2312.06738v2) | 2024-01-03 | 新增逐主体引用和局部细化，保持多主体与一次编辑的边界；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Multimodality and Attention v3](https://arxiv.org/html/2308.06035v3) | 2024-01-03 | 扩到同一材料的声/视人口和读出协议对照；重要修订，不重复评分 | 深入完成 | 仅报告 |

上表前八项沿用[独立首批准入](../_sources/daily-20240104/INDEPENDENT_FIRST.md)，后续判题及所有候选证据一并由[非作者复核](../_sources/daily-20240104/INDEPENDENT.md)。日期采用当日原榜，抓取、提交和登记都不作公开时刻。

## 4. 证据与知识整合

### [DocLLM v1](https://arxiv.org/html/2401.00908v1)

§3 用 OCR 的文本和边框，内容与坐标有分开的 attention score 项；块填充借 OCR 块做训练掩码，不向模型透露被遮块的 token 数。§5/Table 7 的预训下一 token 正确率，text-only 35.43、加空间→空间 39.12、全交互 39.02；并不是加所有跨模态项最好。Table 8 的 causal、causal+spatial、block+spatial 为 32.6、36.2、39.1，不含 block-only。Tables 5–6 对照还存在 OCR 提供的输入、训练/零样本协议及持出任务差异，不给同 OCR 的全管线质量、硬件时延或等价像素证据。仅报告：[Ch23 按消费者分配信息与容量](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量)已有 OCR、box 与原图的可见信息边界；这组结果只约束该文档任务的输入选择。

### [Diffusion attention reuse v1](https://arxiv.org/html/2401.01008v1)

§3–5 的缓存对象是已算出的 attention map，而非整层输出：保留步网格，在复用步仍与当步 value 运算；PHAST 另按层保留必要重算。Table 2 的 SD1.5/DPM++ 在 MS-COCO 2017 validation 下，20 步、13 步、PHAST 各为 4052/2664/2937 ms，内存 8091/8091/12157 MiB，FID 27.11/27.39/27.95。计时为 A40 46 GB 连续五分钟饱和 batch 的每图时间，内存另按单图，非线上 P95。PHAST 相对 20 步轨迹 PSNR 23.02 高于 13 步的 17.16，但自身 FID 略退，Fig.6 也提示模糊；DDIM、FP16 缓存和 CFG 蒸馏另分配置。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 替代对象段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不改生成目标时预测计算值仍是一层新的近似)补入旧读取权重与当前 V 的组合，采用缓存边界、驻留成本与刷新退路，不加入普遍提速或复用时机定律；[独立写后复核](../_sources/daily-20240104/INDEPENDENT_BOOKS_POST.md)已通过。

### [Self-Extend v1](https://arxiv.org/html/2401.01325v1)

§3/Fig.3 让邻窗用原 RoPE 位移，远端位置先分组并平移以接到边界，再在同一 causal attention 的 softmax 归一化。不删除远 token、不压 KV；近处保相对粒度，远处多个位置可能共享相位。§4/Table 2 同 Vicuna 16K 底座在作者 Self-Extend 的 16K→25K 设置中，个别列还退（如 Qasper 35.16→34.42），原表带星对照和作者跑法不能全视为同一预算。PG19 只取测试集书籍首句，非标准全书 PPL；v1 的 FlashAttention 版本是未来工作，无同长度部署吞吐保证。`MODEL-LONG-CONTEXT` [Ch22 位置有效性段](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)补入同一归一分母中的近远权重竞争；Ch13 继续解释位置校准，Ch22 负责读取范围保持时的作用与局限。[独立写后复核](../_sources/daily-20240104/INDEPENDENT_BOOKS_POST.md)已通过。

### [SPIN v1](https://arxiv.org/html/2401.01335v1)

§4 和 §6 将固定参考回答同上一轮模型对同 prompt 的新生成配对，优化它们相对旧策略的 log-ratio 差；第 0 轮从 UltraChat200k 抽 50K prompts。这里的正样本是数据已给参考；§6.1 说明 UltraChat 来源包括 OpenAI Turbo API 生成对话，不能把这批参考全称作逐条人工撰写。Tables 2–3 的 Zephyr-7B-SFT-full 六项平均 58.14、SPIN 首轮 60.80、额外一轮 SFT 57.23；Table 4 的 BB-sports 96.0→95.2→94.4 反退。附录 A 明载 BF16 与 global batch 64，缺配平的生成、训练总预算；理想分布最优的条件不授权有限运行收敛或等价在线 RL。`TRAIN-DPO` 已有按候选生成者、参考版本和冻结配对来验收的规则，不另写普遍增益。

### [KnowEdit v1](https://arxiv.org/html/2401.01286v1)

§4.1–4.3/Tables 3–4 以 LLaMA-2 Chat、greedy 解码比较六类数据的八个编辑法，分开直接/改述、关联知识迁移和无关提示保持；WikiBio、Convsent 不测 portability。ZsRE 下 SERAC/Edit Success 99.67、Locality 30.23；MEND 96.74、92.79，不能真的按一个命中分数选方法。WikiDatarecent 的 SERAC locality 则是 100.00，不能反向宣称该方法通常不保无关行为。外部记忆与参数编辑不是同一系统对象，课题覆盖与基座不证明生产知识删除、事实真值或维护费用。仅报告：Ch66 [评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已要求分别冻结对象和接口；此处只增一组诊断用实证反例。

### [Group Masked LM v1](https://arxiv.org/html/2401.01099v1)

§III–IV/Figs.2–4 保留粗→细码层依赖，在同一深度组内并行提交；相比 SoundStorm 同时换了 codec/条件架构，不能单独归因给迭代。Table I 同说话人条件，提案 2/6 步 MOS 3.06±0.07/4.06±0.07，对照 SoundStorm 12/27 步 3.24±0.07/3.83±0.07（95% CI，17 名评价者）；2 步的最低预算发生反退。RTX8000×4 是训练配置，不把步骤数当全链路同硬件 wall-clock；语义输入已提供，非完整文本到语音服务。只采用聚合质量与条件分组边界，不复现个人声音。Ch24 已有外层串行、组内依赖和最终 codec 费用的区分，局部数据不改其机制。

### [Memory Gym v2](https://arxiv.org/html/2309.17207v2)

[v1](https://arxiv.org/html/2309.17207v1)已有 endless tasks 和 GRU、TrXL 对照；v2 §5.3/Figs.8–9 增补 PE 对照和调整学习率时程，relative PE 五次中两个离群，不支持“换位置编码即可救 TrXL”。§5.4/Table 1 在全可观测条件下，关闭 advantage normalization 的 GRU 为 1.00、无记忆 0.96±0.11、TrXL 0.69±0.27；每配置五次重复，表中统计的是各次训练的最优滚动成功点（每点过去 100 局），而非全 5,000 次迭代均值或独立测试。它限制了把该设置的失败全归给观测不足的解释，不证明记忆无效。Ch77 已有“同观察是否仍需不同动作”的记忆必要性检验；不作环境外外推。

### [FuseMix v2](https://arxiv.org/html/2312.10144v2)

逐节点对读 [v1](https://arxiv.org/html/2312.10144v1)：两版 74 个有序非空正文、表、图注节点，变化集中在两张表。Table 1 的 COCO 5K 列头不变，text→image / image→text 的 R@1 `(U,E)` 从 59.1/42.9 改为 42.9/59.1，`(D,B)` 从 62.7/46.3 改为 46.3/62.7，按 v2 方向解读。增广表 (c) 的标题与值同时重排，不能当第二次方向性纠错。没有新运行、训练配方或同模型净增证据。仅报告：Ch66 的评估对象约束已经要求方向和读出人口绑定，这次只改历史具体列值，不写 Books。

### [FlashVideo v1](https://arxiv.org/html/2401.00869v1)

§3 让 recurrent retention 承担自回归长序列读写，插帧另选部分稳定 token 直接重用，不是整个视频生成一步完成。Fig.1 是每帧相对计时，8×A100 是训练环境，不可补成统一的服务配置。Table 1 UCF-101 的 FlashVideo 160×160 FVD 408，TATS-base 128×128 为 332；Table 2 Kinetics-600 的 25.2 对 Video Diffusion 64×64 的 16.2 又是不同分辨率比较。不能用 9.17× 声称同质量端到端收益；完整计时长度、batch、precision 和 SLO 没有统一披露。仅报告：插帧和 recurrent 状态的分账是可采用的局部读法，尚不足以改变 Ch24 的序列成本取舍。

### [TrailBlazer v1](https://arxiv.org/html/2401.00896v1)

§3 将稀疏 bbox 关键帧插值成轨迹条件，并分别编辑空间和时间 attention map，不要求逐帧深度图。§4/Table 1 在作者样本对 CIFAR10 图像参考上 FID 317.35/348.87（TrailBlazer/Text2Video-Zero），IS 3.63/3.68；不是轨迹达标统计，且基座不同。Fig.7 是多主体合成示例，§4/Fig.10 与 §7 才是动作和对象控制的具体失效对照。控制输入可表达不等对象受控，也不证明运动符合物理。仅报告：可保留 bbox 作为轻量条件的局部事实，不用其代替执行验证。

### [LaFFi v1](https://arxiv.org/html/2401.00907v1)

方法和 Fig.2 把已有预测答案、原文、参考答案输入批注流程后，让小模型学自然语言反馈；人类校订可看到 AI 初稿，不是独立盲标。基准 3B/7B/13B 只各跑一次；Fig.2(c) 固定集合规模改人工比例，(d) 固定 7B 分 200/400/932 样本，不能把不同面板合成预算配平的因果结论。指标是 SQuAD 2.0 dev 的 F1/accuracy 和两样例提示，不是正式 test 或跨域评价，小样本仍出现过度输出不可答。仅报告：需把反馈监督和额外生成、审校、标签预算分开，这个任务不足以替代普通 SFT。

### [GenH2R v1](https://arxiv.org/html/2401.00929v1)

§3–4 把模拟资产、演示分布与未来预测目标分工：扩场景和演示覆盖，不能只从目标头解释迁移。Tables 1–2 的 t0 中全配置成功率 41.43、去预测 39.18、去 flow 31.66，两项都去 37.04，不能线性给模块分功。Table 3 的小规模交接实验，简单 90.0/56.7%、复杂 70.0/33.3%（作者模型/给定基线），Appendix C/Table 6 明列有限对象与参与者；不是各机械臂、物体或长期接触的安全证据。仅报告：此处能说明接手任务需按几何、轨迹与真实闭环分验，不批准通用迁移或安全。

### [Auffusion v1](https://arxiv.org/html/2401.01044v1)

§3–4 以图像预训练扩散适配音频谱表示，再单独比较文字 encoder；Table 2 AudioCaps 中 FlanT5-large/CLAP+FlanT5-large 的 FAD 1.41/1.50，而 CLAP 相似 54.6%/57.4%，优化方向不一致。Table 3 人评全体 OVL 70.13/69.80、相关性 70.65/71.86；多事件人评是另一人口，非单 CLAP 指标的替代。不同 encoder 有容量和监督差异，跨模型主表还换数据量，不能归全部收益给跨模态预训练。仅报告：不变更 codec/生成骨干，只保留文本接口的并行质量口径。

### [DiffuseSG v1](https://arxiv.org/html/2401.01130v1)

§3 在同一个图去噪状态里表示连续框和离散对象、关系、邻接，连续化后再解码；不是给已有布局加后处理。§4/Table 1 的对象/关系图统计及编码消融与 Table 3 冻结布局到图像渲染器的评价不同：VG-5033 上 DiffuseSG 对 LayoutDM 的图像 FID 21.06/20.82，真布局 17.01，不能从结构改进读成 render 指标领先。关系合理性、框布局和可渲染性都需检验；生成关系不认证真实或物理一致。仅报告：把结构与渲染分别验收这一采用边界限定在其图和渲染器，不改 Ch23/24 的 owner。

### [ZOE v1](https://arxiv.org/html/2401.01218v1)

§3–5 用预训练 LLM 生成回答、用 MSA 筛后再微调，依赖生成器本身偏差较小且筛选能保留语义；不是无需标签、无需额外训练的部署修复。Table 2 SNLI 非偏切片 FT→ZOE 86.6→89.0、偏置切片 91.8 持平；CANARD 则 20.8→21.9、67.5→65.7，平均改进不保证原惯用样本无损。Table 5 更换生成器不稳定；§9 也保留自产回答仍含偏差的限制。仅报告：代表性切片的诊断支持分验输入位置和任务表现，不证明通用去偏。

### [VideoDrafter v1](https://arxiv.org/html/2401.01256v1)

§3–4 将多场景脚本中重复实体绑定到同一图像参考，镜头分别生成，不跨镜头持久化物理状态。Table 1 MSR-VTT 去参考与前景/背景都给参考的 FG-SIM 0.5162→0.8102，CLIPSIM 0.3001→0.3023；Table 5 Coref-SV 无/有参考的一致性 40.9→77.3。相似性和 §4.6 用户排名不是轨迹连续性；参考生成与场景脚本本身付费，不能把这些表合成总质量或净时延。仅报告：实体外观条件和完整跨场景状态是不同接口。

### [CharacterEval v1](https://arxiv.org/html/2401.01275v1)

§4–6 在 77 角色和 1,785 对话中分开人物一致性、对话质量与角色吸引力等评分。v1 正文称 23,020 examples，Table 1 列 train/test 6,811/4,564，不能合成一个分母；明确按 example 而非 conversation 切分，不能认证完全隔离，也未独立证明实际有对话跨 split。[v2](https://arxiv.org/html/2401.01275v2) 正文改为 11,376，表两项仍合为 11,375；只是后续更正线索，不替换本窗原件。Table 2 CharacterRM 与人评 Overall Pearson 0.631，对 GPT-4 三个 few-shot 设定是 0.362/0.385/0.375，但 Empathy 上 1-shot 0.407 高于 CharacterRM 0.385。仅报告该评价维度的反侧，不用自动 judge 或总表宣称真实角色理解。

### [ScatterFormer v1](https://arxiv.org/html/2401.00912v1)

§3.1–3.3 先聚合每个变长窗口的 `K^T V` 再读取 `Q`，分块适配 GPU；跨窗换卷积分支，不是仅替换同模型 kernel。它用有特征映射的线性注意，非原 softmax 数值等价。§4/Figs.5、7 的 A100 检测测速与 RTX A6000 训练配置分开；原 DSVT 重排约占其 backbone 24%，不是服务总量。Table 3 nuScenes NDS 70.5 与 DSVT 同水平，§4.4 移除 SLA 的 Waymo APH 三类分别退 2.8/2.5/3.4 个点；不从吞吐外推其它窗口占用、batch 或生产 SLO。仅报告：给变长视觉窗口一个局部操作点，不据此替代精确注意或通用 serving 策略。

### [EMGD v1](https://arxiv.org/html/2401.01054v1)

§II–V 明说并行到达设置已见 [MaxDO 前作](https://openaccess.thecvf.com/content/ICCV2023/papers/Lyu_Measuring_Asymmetric_Gradient_Discrepancy_in_Parallel_Continual_Learning_ICCV_2023_paper.pdf)；本次差额只是在共享梯度方向约束中加任务弹性，并另验沿梯度改 rehearsal 样本。Table I task-incremental 的 PS-CIFAR-100 上，MaxDO、EMGD(GMC)、EMGD(GMC)+ME 的终态准确率列为 50.203%、52.798%、56.611%，遗忘列为 24.510%、26.858%、23.970%；只换下降方向时准确率升而该遗忘指标退。Task/class incremental、标签与缓存协议分开；局部 Pareto 目标不证总体无负迁移，且梯度计算、回放和编辑都付费。仅报告：是小规模动态任务的限定反侧，不推 LLM 增量训练已受益。

### [Relational DeepSym v1](https://arxiv.org/html/2401.01123v1)

§III 由执行前后状态学 unary / relational predicates 与符号效果，再转成 PDDL 前提/动作；低层效果监督与规划器能否在语言式规则上执行是两个接口。§IV/Table I 三次平均效果误差，隐式 attentive 对显式 relational 为 4.47±0.10 / 3.21±0.30 cm。Fig.4 用 100 对随机问题、Fast Downward 10s 超限，目标中过滤不接触的关系；Fig.6 八物体为有限示例，训练只有 2–4 个物体。表示更可组合不认证任意关系、开放物理执行或安全。仅报告：保留符号交接的实验条件，不扩写为一般 Agent 规划实现。

### [Large Legal Fictions v1](https://arxiv.org/html/2401.01301v1)

采用的是可迁移的诊断办法，不给法律判断。§4 与 §5.2/Table 5、Fig.9 将带可核真假前提的问答分报：Llama 2 在错误前提任务较少顺从，却可能错误否认真实实体存在；论文仍把这些记作拒掉前提的成功，正常有效前提任务另有反退。不应以拒绝分替代正确识别错误字段，§5.3 的响应一致性也不是事实真值。版本只读 v1，不倒填后来论文新增模型。仅报告：Ch66 已要求将对象、错误类型和分母独立绑定；此为行业数据上的诊断实例，不外推各法域或产品能力。

### [CCSR v1](https://arxiv.org/html/2401.00877v1)

§3/Figs.2–3 将输入支持的结构更新与纹理增强分开：非均匀路径停在部分去噪状态，调好的 VAE decoder 接管细节；这不是补出原图没有的真信息。§4/Table 1 DIV2K StableSR 退化，StableSR/CCSR 的 PSNR 与跨随机样本离散度（每张图每模型运行十次，再汇总）为 23.31/0.4874 与 24.46/0.2500；CLIPIQA 则 0.6171→0.5467。Table 2 V100 32GB、128×128 低分辨率、×4 单图，CCSR 15 步 2.22s，StableSR 200 步 18.90s，同为 15 步的 ResShift 1.12s；模型、训练、步数均混杂。仅报告：一致性、真值和纹理代理不可互换，数据不足以更改通用生成章的精度或成本准则。

### [Jina Embeddings 2 v2](https://arxiv.org/html/2310.19923v2)

[v1](https://arxiv.org/html/2310.19923v1)已有双向 ALiBi、8192 输入，以及 large 的 ReGLU 与峰值学习率等文字。v2 新增的是 §4–5/Table 1 的 large 规格行（24 层、hidden 1024、455M）和 Table 2 的 GLUE 行（平均 81.6，标为 435M），不是新训练分支或权重可用性声明。保留 455M/435M 冲突，不把该表作为同参数、同激活消融或配平长文检索。仅报告新增历史观测，不改位置、长文或部署结论。

### [InstructAny2Pix v2](https://arxiv.org/html/2312.06738v2)

对读 [v1](https://arxiv.org/html/2312.06738v1) 后，v2 §10.5/Fig.14 的新增量是主体分割后逐个复用单参考模型更新局部；v1 已有一次多对象图文编辑和长提示。额外分割、排序及多轮编辑与一次生成的开销不同。v2 的长提示在 §10.3，失败示例在 §11/Fig.17；四张编号数值表相同，无新增多主体身份准确率、顺序可交换性或同预算运行。仅报告该局部接口，不替换现有联合条件与独立验收论证。

### [Multimodality and Attention v3](https://arxiv.org/html/2308.06035v3)

[v2](https://arxiv.org/html/2308.06035v2)已有两部电影片段的 CLIP、人评及纯文本 GPT-2 对照。v3 §Results/Figs.1–4 增加 audio-only/audio-visual 人口及 LLaMA、GPT-4 对照；LLaMA 使用受限候选 logits，GPT-4 分支用 prompt 评分，不是同量尺的机制干预。作者分别报 LLaMA 约 0.03/0.10、GPT-4 约 0.16/0.28 相关，各有输入协议和口径；不从正文近零表述与所列 p 值推确定显著性。受试者给的是已展示目标词的可预测程度，不是自由预测下一词。仅报告方法和口径变化，不将相关性写成因果、认知解释或生产指标。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言：

- 缺 OpenAI Research、Anthropic Research/News、Google 普通 Publications、Meta FAIR、早期 Kimi、Z.ai、ERNIE、MiniMax 的同期可用日级目录。已读邻档及停止点见[独立原件记录](../_sources/daily-20240104/INDEPENDENT.md#原榜和来源止点)，现有卡片、部分索引及当代页面不证明零发布。Seed 已返回实体与目录声明有差额，同样不补作空白。定点重开：有同期可枚举目录、Seed 缺页或具名定日技术正文后，只重查对应源行和受影响候选；混元仅在用户明示恢复后查。
- Jina v2 规格表和 GLUE 行的参数量 455M/435M 未对齐；CharacterEval 精确数据划分与两版分母仍不一致。定点重开：取得能绑定 GLUE 对象的该版原配置或作者勘误、能对应 v1 会话来源的精确划分或正式说明后，只重核对应命题。保留已核受限评价，不补造性能、会话隔离或实际泄漏结论。

## 6. 复核

复核者：Aquinas（非作者，来源、准入、证据和 Books 写后）；主协调者（非作者，复修与日级一致性核对）

结论：通过

[独立证据回执](../_sources/daily-20240104/INDEPENDENT.md)核对 14 个每日源、25 项全部候选、11 个精确修订排除、5 个安全或纠错信号，以及 8 个普通 arXiv 排除和分层机构样本；不称全榜逐项复核。报告落实其 Jina 版本差额、CharacterEval 分割与分母、InstructAny2Pix 章节锚点、Memory Gym 统计和来源子域修正。[独立写后](../_sources/daily-20240104/INDEPENDENT_BOOKS_POST.md)核对 Ch24、Ch22 的实际两段与相邻论证。外部限制单独保留。V3 机械校验通过，仅检查格式和可判定的一致性。
