# 2025-02-13 Daily：来源与筛选记录

窗口为北京时间 2025-02-12；检查始于 2026-12-02 14:33 +08:00。从当日原始入口独立重建。未扫描 Weekly、其他日报或 arXiv Catchup。

## arXiv 查询及停止点

[官方 Wednesday, 12 February 2025 的 cs/new 原榜快照](https://web.archive.org/web/20250212190721id_/https://arxiv.org/list/cs/new)，原页面散列 SHA-256 `3372cf094c142ca3300c51443bd43645884bd41e3e540ca56d846b6f9cf360e4`。三个区段分别明确显示 526/526 New、65/65 Cross、359/359 Replacement；索引 1–526、527–591、592–950。快照时刻只标识原件，不当作单篇实际发布时间；本批首次事件以原榜分段和精确论文身份为据。依[当时 arXiv 日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，美国东部上一晚 20:00 的批次对应北京时间次日 09:00（冬令时）；按原榜页头 02-12 归属，不在页头再加一天，不按提交日筛选。

实际在这个已知单页对 subject 字段（主分类或交叉分类）与主题词/同义词做交集，从命中标题挑需精读题摘者；对不同主题的命名和正文发现线索再作一次有界补检，不向后翻页。Replacement 只查看有明确增量、重要纠错或安全信号者；conference 标签和普通版次不是事件。arXiv ID 消除同一论文的跨分类重复；机构博客与论文按家族归并，旧摘要/接收状态不重复计算。

| 主题切片 | 实际分类、检索表达与补检 |
| --- | --- |
| 模型、语言训练与评估 | `cs.CL` / `cs.LG` / `cs.AI`；LLM/language model/foundation/Transformer/attention/autoregressive/PEFT/quantization/reasoning、pretrain、distill、fine-tuning、post-training、benchmark；补 LoCA、MARIA、MEAP、DPO-Shift、DCO、RINS、优化器结构与可检验负面结果。 |
| 训练与服务系统、运行时、编译 | `cs.DC` / `cs.AR` / `cs.PL` / `cs.OS` / `cs.PF`，并交叉 `cs.LG`；parallel、kernel、GPU、inference、scheduling、offload、sparse、memory、prefill、KV、CXL、compiler；补 TPU Fleet MPG、DSV、LASP-2、Klotski、CENT；不是一般编译、操作系统、网络算法综述。 |
| 多模态、生成、World Model、Embodied | `cs.CV` / `cs.RO`，并交叉 `cs.AI` / `cs.LG`；multimodal/VLM/VLA/vision-language、video generation、diffusion、autoregressive、world model、robot policy；补 Video DiT、block prediction、video/image feature、DMWM、具名 I2V 和闭环规划线索。 |
| Agent、工具、评价与检索 | `cs.IR` / `cs.MA`，并交叉 `cs.AI` / `cs.CL`；agent/agentic、RAG、retrieval、tool、planning、reasoning、verification、alignment；补 SyncMind、MAGELLAN、Graph RAG-Tool、KG²RAG，纯推荐、传统多主体优化与对抗操作不展开。 |
| 修订与受限安全线索 | 同一页 Replacement，实际补看 SeerAttention 的 “Added new result in section 5”、FlexSP、Multimodal Needle、Limits to scalable evaluation、OLMES、speculative/constrained decoding 的确切当窗说明；安全/纠错只记录可隔离的非操作事实和防御门槛。 |

下面是进过语义筛选且用于复核抽样的代表性排除；并非 950 项逐条清单。

| 分层 | 材料 | 排除理由 |
| --- | --- | --- |
| 领域应用 | 2502.06802 Roblox 推荐；2502.06823 CTR 驱动广告图 | 分别是业务内容补全+重排、领域指标驱动生产；题摘未改变通用检索/生成因子分解及系统边界。 |
| AI for Science | 2502.07425 物理方程基础模型；2502.07272 基因组基础模型 | 尚未开启下一阶段，不展开方法/附录；不以基础模型或评测节点重新引入。 |
| 综述 | 2502.06851 VLA Survey；2502.06805 Efficient Diffusion Models | 题摘目标为梳理和分类，未见足以裁定现有主线的对照或新机制。 |
| 传统任务及局部机制 | 2502.07244 SAMoVAR；2502.07286 SeNER | 前者的结构对齐和解释量只服务于多变量预测的 VAR 对象，未建立语言序列或状态系统可以迁移的边界；后者重点是 NER 候选边界矩阵的子区域及特定实体提取。 |
| 机构分发 | Meta SAM 2.1 SageMaker JumpStart，2025-02-12 | Meta 原文开头明确是已发布 SAM 2.1 checkpoint 的新托管入口。未公布新的训练、模型、适配或测得的资源条件，正文中原 SAM 2 架构/数据不可算作更新。 |
| 机构旧稿再说明 | Seed UltraMem，2025-02-12 技术博客（[正文](https://seed.bytedance.com/en/blog/seed-research-new-ultra-sparse-architecture-reduces-inference-costs-by-up-to-83-compared-to-moe)）；[旧论文](https://arxiv.org/abs/2411.12364v1) | 早于本窗的相同家族、相同稀疏查询和 workload 论证；本日是对机制与 ICLR 接受情况的解释，没有新模型、修订或另立实验分母的依据。被接受本身不增加候选，不打开会议当届全量列表。 |
| 用户排除与安全 | 腾讯混元源和关联/不可隔离材料；指定 OpenReview 精确家族；当榜操作性攻防、双用和暴力内容 | 不访问暂停入口或指定家族、不找镜像；不采攻击复现、可识别受影响服务的探测方法或双用途操作。防御性的安全信号另列在修订与候选判断，只保风险/隔离原理。 |

## 定点日期

- `2502.06807`：arXiv v1 提交记录 Mon 03 Feb，只表提交。原榜 New item 8 明确列在 02-12；作者当日分享为旁证，不把早提交日或整理索引当公开日期。
- `2502.07617`：原榜 New item 448；[DeepMind 目录](https://deepmind.google/research/publications/132991/) 日期 02-11，只有摘要，其正文/下载按钮通往 arXiv，未见独立更早正文。以 02-12 原榜归属，不与 Google 源重复计数。
- `2502.08646` Poly-Autoregressive：是独立于用户排除项的另一家族。[DeepMind 页](https://deepmind.google/research/publications/122892/) 的 02-12 是目录，只有摘要；[作者项目](https://neerja.me/PAR/) 未给正文上线日期，两个正文链接指向 arXiv。[arXiv v1](https://arxiv.org/abs/2502.08646v1) 02-12 18:59:43 UTC 是提交，不在本窗原榜；不以目录项提前纳入。另有直接定日在本窗的同核心完整原稿才重开。
- `2502.07701` Magic141：原榜 item 482，[官方当前版本](https://arxiv.org/abs/2502.07701v3) 的 v2/v3 撤回，理由为需要实质更新；不采同核心 v1 的结论、评分或 artifact。

## 腾出识别空间：修订、告警与排除

- 重要修订：SeerAttention `2410.13276v3` 原榜 Replacement 758 对读 v2 的 §5 与 v3 的 §4，采新增 RULER/基线而非重述机制；Unstable Unlearning `2410.08074v2` 原榜 Replacement 748 对读 v1 的主要方法结果至 v2 增补表，防御性结论只到变更后要重验；两者不是重评家族。Model Spec 用 [2024 初稿](https://cdn.openai.com/spec/model-spec-2024-05-08.html)和 [2025-02-12 精确快照](https://model-spec.openai.com/2025-02-12)，官网公开日期只有日精度。
- 日期不移：OLMES `2406.08446v2`、Multimodal Needle `2406.11230v2`、Speculative Diffusion Decoding `2408.05636v4`、Constrained Decoding `2412.10418v2`、FlexSP `2412.01523v3`、Limits to scalable evaluation `2410.13341v2` 的当日可见说明为会议归档、相机稿或排版统计，未见可独立验收的具体改变信号，故未重新遍历全文或声称逐字相同。
- `2502.07115`：v3 撤回说明点名 stochastic 结果需补 lemma；v1 本窗只采 §3 与确定性定理 6.2，后续非本窗 v5 §4.1 的定性对应不与 v1 分母混用。v1 不采用随机化/常数 regret 主张及预测误差下的简化建议。
- `2502.06892` 是受威胁定义与文本分类输出版图约束的防御认证；题摘所报 radius 不是对开放生成的安全保证，操作性比较不展开。`2502.06867` 双用敏感评测与受限科学领域均不展开；`2502.07516` 仅识别医疗影像域隐私线索，不进入医学/生成共享方法。DeepSeek 定点查询出现社区安全报告 #649（未见官方确认/补丁）和社区兼容建议 #77，不能当已发布的官方变化，也不复述报告的测试路径。
- `2502.07346` BenchMAX 原榜 New 310；[同日作者 artifact](https://github.com/CONE-MT/BenchMAX) 与论文使用同一个家族，只对读，不建立新的仓库源扫描任务。

## 固定源恢复边界

直接读取官网与单日中文/英文主题索引；对未获历史列表的 5 源定点调用 Wayback Availability（`timestamp=20250212`）。Anthropic 得到 20250213034847 原件，解压后核 `publishedOn`，最新可见 2025-02-10T13:00:00.000Z。Qwen 的近端 20250211093946 为窗前，历史博客另对读翻页。返回智谱 20260628180638、百度 20250630092452、MiniMax 20260601015052，均远离窗口，不当成还原结果。只有相应范围完整的早期列表或日期可定位的具名研究发布才重开其源，不重跑整日。辅助搜索无命中与目录原件缺失不可互换。

作者没有运行代码、重新渲染论文图像、复现排障或测性能。表中未采作数字结论的硬件/精度/线上并发等，不由作者猜测补齐。
