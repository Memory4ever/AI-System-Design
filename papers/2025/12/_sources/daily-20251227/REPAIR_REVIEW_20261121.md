# 2025-12-27 增量补查独立复核

## 首次 DAY — 未通过（具名来源差额，后续已修订）

复核者：本日唯一独立复核者，非日报作者。

本轮新见[作者仓库](https://github.com/PKU-YuanGroup/UltraShape-1.0#-news)明确区分 UltraShape 1.0 的 12 月 25 日论文公告与 12 月 26 日推理代码及预训练模型开放。请作者先定点对照[原论文](https://arxiv.org/abs/2512.21185)、代码/权重实际公开记录及本事件提供的复核能力，按新 artifact 而非论文再发布作具体准入决定，并同期检查是否已有同一事件有效审阅。不能以 arXiv 假日、登记空结果或当日拟新增为零直接关闭这条一手线索。不先评分或假定应改 Books；待作者处置后复核实际报告。

- 独立点开[发布提交](https://github.com/PKU-YuanGroup/UltraShape-1.0/commit/30f07b222e23377c47fbfd10d2d090e5bf5dbfe7)：原 GitHub API `committer.date=2025-12-26T07:51:10Z`，真新增 `configs/infer_dit_refine.yaml`、`scripts/infer_dit_refine.py`、示例 coarse mesh/image 与模型管线，同日合入 main；以作者公开日期判断，不把提交字段当准确公开秒。其链接的[权重树](https://huggingface.co/infinith/UltraShape/tree/63020ebaa013d0f7da5a9fec8154ff1d4ac4b006)已有 `ultrashape_v1.pt`，上传字段 `2025-12-25T19:28:26Z` 同为北京时间 12 月 26 日。早于本次 artifact 的[论文登记](https://api.datacite.org/dois/10.48550/arxiv.2512.21185)上下界为 12-25 01:00 至 02:24:33 UTC；两事件不能合称 26 日论文首发。仓库标训练代码 12 月 31 日，不反推本次开放训练。准入要看新公开的固定粗网格/图像输入与独立第二阶段实现是否实质改变可验证性，而非复述论文架构、跑通或承诺收益。
- [官方假日公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)明确 12-25 ET 无新稿公告，12-24 14:00 ET 起至 12-26 14:00 ET 前收到并接受的稿件延期至 12-28 20:00 ET（12-29 01:00 UTC，BJT 09:00）；[当期 availability 原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)也列此假日及 ID 不提前分配。建议报告收窄 §2/§5：本日**常规公告批次**不是仍待恢复的未知缺口；两旧查询超时保留为检索沿革/替代范围限制。实际仍隔离的是身份特定、足以影响本日的例外或可核实独立提前公开，及机构历史缺段。不要将常规空窗写成全源零、任何作者渠道零，或把单稿强归延期批次。
- 具名早稿差额：Agent2World 的[作者仓库提交](https://github.com/DeepExperience/agent2world/commit/1330f3c) 2025-12-25T12:05:04Z 实际修改 `assets/paper.pdf`；[项目站源提交](https://github.com/agent2world/agent2world.github.io/commit/53dd2866af3678a68b4a61541911b2cc8f7a24da) 12-25T12:07:19Z；HF 同家族的权重上传和最后 README 提交也至 12-25 UTC，均在 26 日北京时间窗前。它们是具体早稿/制品线索，但提交记录不等于站点成功部署、仓库转公开或全局首发。作者不应写“没有更早正文迹象”；我定点核公开部署状态。本文 arXiv 公告下界排除 26 日的结论不变。

## UltraShape 独立准入校准与标准审阅

- **通过，单一 artifact 家族，`2 + 1 + 2 = 5`。** 先前论文只能描述解耦及展示样例；12 月 26 日开放预训练 checkpoint 及可单独调用的细化路径，使外部粗网格和条件图像成为可分别替换、可绑定版本的输入，可设计固定 refiner 的对照来区分上游提案与细化贡献。重要点是可核验的阶段接口（2），仅覆盖单一细化组件（1），定位输入与细节条件的分工是可复用约束（2）。不是论文再首发、不是新算法，也不是仓库存在就默认可复现。核作者 News 与固定发布提交、固定 HF 权重树；已经看到权重文件而未下载、执行或验内部状态。
- **必要原件足以做标准审阅。** 实读固定 [`infer_dit_refine.py` 18–45、60–115、117–131](https://github.com/PKU-YuanGroup/UltraShape-1.0/blob/30f07b222e23377c47fbfd10d2d090e5bf5dbfe7/scripts/infer_dit_refine.py#L60)、[发布 wrapper](https://github.com/PKU-YuanGroup/UltraShape-1.0/blob/30f07b222e23377c47fbfd10d2d090e5bf5dbfe7/scripts/run.sh)、[固定配置](https://github.com/PKU-YuanGroup/UltraShape-1.0/blob/30f07b222e23377c47fbfd10d2d090e5bf5dbfe7/configs/infer_dit_refine.yaml)和[论文 v1 §2.2、§3.1–3.3 原文与图注](https://arxiv.org/html/2512.21185v1#S2.SS2)。脚本分读 image 与 mesh；有条件的背景清理，粗网格归一、表面采样和 voxel index 作为 pipeline 的几何条件，图像另入。若报配置，32768 是固定文件的 latent 数，1022 是该视觉编码器配置与论文推理设置，不应说所有图像预处理尺寸均为 1022。脚本单独调用时默认配置名不等于此次新增文件；发布 wrapper 显式传入正确配置，故保静态接口，不承诺任意输入、默认调用或环境可运行。
- **比较、收益、成本和反侧。** v1 §3.1 的 Stage 1 为 Hunyuan3D-2.1；细化 VAE/DiT 从同一模型家族初始化后再训练，非零成本换模块。Fig.3 同粗提案前后展示边缘/细节，Fig.4 展示换第二阶段图像的样例，Fig.6/10 为 token 数变化的可视样本，Fig.7–9 为开放/商业系统定性图示。应写“定性对照，未给同预算定量/独立归因”，不要写成“非等条件定量比较”。作者报告的对象细节改善是有限可视证据；纸面没有固定此公开 checkpoint 的粗来源系统对照、粗提案缺陷恢复范围、质量方差或各段可比耗时。§3.1 明示前景误分、残留背景和阴影退化，不能靠固定坐标保证纠错。归一/采样、图像处理、refine denoising、VAE 解码/表面提取均须计费；未披露可比的完整端到端代价，不采净加速。不以缺独立定量抹掉已确认的局部接口价值，也不把拟做反事实写成做过。
- **Books：仅报告、无书稿写入。** 按三背景和当前 ROADMAP 查 Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` 与 Ch23/25 交接。Ch24 粗几何段现已区分把粗输入作为固定条件还是待去噪状态、条件不保证保真、粗资产和额外采样不能漏算；Ch23 保输入编码和预处理身份，Ch25 把静态生成与行动后果分开。这不等于 Ch24 已覆盖 UltraShape 的 voxel anchor 机制；它是较早论文命题，不是本日 artifact 新增。此次新增的是一条特定发布物的可检接口，未见改变书中选择或失败边界的额外实验/新设计，故只把静态可检性及限制记入日报，不重复写论文机制。

## DAY — 通过

复核者：本日唯一独立复核者，非日报作者。结论：通过。已从磁盘完整重读[进行中修订稿](../../27/README.md)，SHA-256 `bea5d3c3616ccb8c4106cc6c5b6291a9a8b050ff71a70b2ea266c6215e70fd5c`。只通过整日语义复核，不是完成态 FINAL。

1. **窗口与结论。** 原小时窗 `12-26 09:00+08` 至 `12-27 09:00+08` 未改，新增只取北京时间 12-26 自然日。对当前真实冻结档逐块核：旧 §3 无候选行，旧 §4 全段逐字连续，原结论只作历史语境。新增一项为推理制品而非较早论文，1 家族标准完成、仅报告、Books 写入 0；62 是有界提交查询身份，不是本日公开池或候选数。
2. **来源覆盖。** 逐行对照原 14 源、本日 SCAN 及所引用的原始历史邻接，不沿用别日结论。OpenAI/Qwen/Hunyuan 只保课题官方域补检与历史目录缺；Anthropic 仅撤 Alignment Blog 的过宽缺口，Google 仅撤两 Blog 已读段；MiMo Paper 与缺日期 Blog 分开。Meta 书目原文实读日期、作者及 arXiv 出版方；DeepSeek updates、Kimi Blog/CLI、Z.ai Research 到第 2 页与另列 release、Seed 双类型分列和非全局置顶排序、ERNIE 两页、MiniMax 中英文邻接与 Agent 旧段不完全，均仅承诺实际范围。arXiv 的 language/system、multimodal、agent/RAG 分组与 cs.CL 月表局部、cs.CV/DC 定点只作为发现；官方假日原件和目标日登记复跑足以关闭**常规新稿公告批次**，不闭所有历史/作者入口。组合检索含训练、推理、Agent、视觉/多模态、官方模型公告与作者仓库；据此复查表外 UltraShape，未把搜索日期或宽月目录当 Methods 队列，无另行主动扫描 Weekly 或无具体事件的按需源。
3. **日期、准入与分层反侧。** 独立重新取得原 16 个 DataCite 对象，逐一确认精确 DOI、arXiv publisher、`arxiv.content`、`findable`、唯一 v1 `Submitted` 和 `registered`，结合官方排期复算：6 限 29 日、5 限 30 日、5 区间跨两日但皆晚于 26 日；不用 `created`，不截取跨日。BJT 26 日登记复跑总数 0；作为检索正控，BJT 29 日查询得 783、样本 `2512.21642` 登记 `02:25:26Z`，不据计数判单篇；例外仍按原件。Meta 同一论文的 [登记](https://api.datacite.org/dois/10.48550/arxiv.2512.20806)与原题摘身份闭合，BJT 25 日公告；26 日书目未见新机制或实质修订，仅保存防御性评价边界。专项抽看 Nightjar v1 的负载自适应不冒称后版 MAB/offload、FUSCO 的通信/变换融合不授端到端收益、代码依赖三层不授可交付、Aerial World Model 的预测不授物理安全。具名多漏洞、版权、安全博弈、LoRA 遗忘、分词/学习动力学、HiFi-RAG proxy 与 Pick and Spin 的必要负侧按旧可核读证据与当前日期边界保留；未读操作性攻击或把题摘当完成审阅。普通排除分层抽查：工程组合 Pick and Spin、机构书目 Meta、范围负侧 SCAN 的放疗和材料幻觉应用各一例，发布负侧核 Fun-Audio-Chat 作者仓库 12-23、Google Prompt API Alpha 10 月公告、LG K-EXAONE 正式材料窗后；日期反例 TimeBill 复算限 29 日。未重读其他全部初筛/宽列表与附件。
4. **采用证据与 Books。** 唯一拟入选 UltraShape 制品已按上节独立校准，当前 §3 单行、§4 精确提交链接一致，日期、评分、标准六要素、未运行及定性证据边界正确。已核现有 Ch24 粗几何条件/输出、保真和费用的具体论点及 Ch23/25 邻接；非以主题相似冒称具体机制已覆盖。无共享书稿待写或待写后复核。
5. **缺口处置。** 当前官方历史缺段、非例行/作者首发限制未转成零证明。Agent2World 是具名定点例：旧 arXiv 日期排除 26 日；BJT 25 日晚作者仓库纸稿、权重提交和 [Pages 部署请求](https://api.github.com/repos/agent2world/agent2world.github.io/deployments?environment=github-pages)不是实际公开时刻，固定历史页面的论文链接仍是无关占位，但有题摘。返回的相邻部署请求在 25 日与次年 1 月之间无 26 日请求；必要成功状态请求 HTTP 403（明确配额用尽，停止，不换路径）。这不是本日落窗正文证据；保持在作者独立首发边界，不另加候选。只有拿到原发布/成功公开及当时准确正文才能重开，不因具体早稿迹象迁移本日或他日既有材料。当前没有尚待继续的贡献审阅/Books 工作，作者只待保存并自读完成态。
6. **复核收口。** 原独核的已完成证据复用；本次发现 UltraShape 后作者确已同步当前进行中稿，常规公告缺口已收窄。独立执行当前 V3、原窗口/旧 §4 与 0→1 候选行检查、限定 `git diff --check`，均通过；机械不代语义。作者将本日复核身份、发现/解决与限制写入实际 §6，完成态真实保存、全文自读及机械检查后交实际 SHA；本记录随后另验 FINAL，不先宣布完成。

## FINAL — 通过

复核者：本日唯一独立复核者 `01a1fdaa-c2ea-7570-aca6-f55c8b1e8db8`（与 DAY 同一人）。结论：通过。

- 作者通知实际保存完成态并自读后，我从磁盘全文重读[实际日报](../../27/README.md)的开头和六部分；实测 SHA-256 `58815f35e600bf3f35244fb5163f88dcda2b037afd43d49306a572840f3d9996`，与交付一致。状态为完成，实际 §6 已具名、记录本轮的发现和修正、复核范围与限制，未把旧复核当本轮或把机械校验当语义结论。
- 旧小时窗逐字一致，补充窗口为北京时间 2025-12-26，冻结基线 SHA-256 `6a3f3c77de15f0cc24cac8e29bf60dfa866d9dea081efd4ae5d5a3e764568707`，旧候选行 0，原 §4 原文连续保留。14 每日源与表外 UltraShape 的实际停止范围、16 个旧日期线索及 Meta 书目处置均维持 DAY 核准边界。唯一新行是 UltraShape 的 26 日固定推理发布事件，`2 + 1 + 2 = 5` 标准完成、仅报告；与 §1/§4 一致，未采性能、未称运行复现，没有 Books 写入/写后待办。
- 实际 §5 已具名隔离 Agent2World 独立首发的不确定性，并保留官方历史缺段及非例行事件的定点重开条件；外部项不支持正面证据、Books 或无遗漏断言，未变成普通待办或零命中。实际 §2 不再误把常规公告窗口列作待恢复批次。
- 当前 V3、日报 6 条本地路径、原窗口与冻结证据、候选计数/日期/评分、限定 `git diff --check` 均独立复跑通过。未发现终稿与 DAY 证据、作者交付 SHA 或实际处置的实质偏差。只写本复核档；本日可交 root 作机械与 State 汇总，不续跑他日。
