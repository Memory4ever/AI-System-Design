# Daily Research — 2025-06-01

**规范：** V3
**窗口：** 2025-05-31 ～ 2025-05-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:27:06+08:00

## 1. 结论

本窗确认两个材料家族的公开工件。MiniMax 的 V-Triune 开放了异构视觉任务从样本到 verifier、再到组相对更新的代码和训练数据；同日作者版修订更正 OCR 评测集标签，没有新增一轮实验。AnyTop 开放了骨架动作补全与评价代码；静态检查发现，当天编辑样例的 mask 连到了零张量而非输入动作，因此该发布不证明它能保留指定输入。

两个家族均已完成证据审阅，只在评测身份修订、编辑工件发布与其正确性边界上加深。V-Triune 的训练信号边界已有 Books 覆盖，AnyTop 仅报告该版本工件；未改书。例行 arXiv 公告不在本窗；几处历史目录、异常公告切片和一个原生 Android 包的版本证据仍有限，见 §5。不宣称完整覆盖。

## 2. 来源覆盖

具体入口、查询、停止点、排除理由和工件版本见[本窗追踪](../_sources/daily-20250601/RESEARCH.md)。未扫描每周组；无已发现的注册表按需入口触发。表外只核具名项目和工件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 及 [官方 RSS](https://openai.com/news/rss.xml) 完整返回 1,421 项，解析原 pubDate，5 月 31 日 BJT 无项；最近邻 5 月 29 日、6 月 1 日 | 已检查 | 仅限该 RSS 所含内容，不回拨次日条目 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 生产页面的 `publishedOn`，以及按模型/训练/Agent 的限日域查询；所给历史字段无 5 月 31 日 | 受阻 | 新 Research 落地页所返历史样本不能代表当期完整分类目录 |
| SRC-GOOGLE-AI | [DeepMind News 第 7 页](https://deepmind.google/blog/page/7/)跨过 5 月至 4 月，9 个五月条目核原页；[Google Research 五月 Blog](https://research.google/blog/2025/05/) 9 项至 5 月 1 日；Publications 四主题只作年份查漏；[Edge Gallery releases](https://api.github.com/repos/google-ai-edge/gallery/releases?per_page=100) 查精确版本 | 受阻 | Blog 和 Gallery 已检查；Publications 没有足以恢复当期首公开日的切片。LiteRT 另列工件保留 |
| SRC-META-AI | [Blog 第 4 页](https://ai.meta.com/blog/?page=4) 跨 6 月 11 日、5 月 21/14/13 日至 4 月 29 日无目标日；[Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication) 主题日期定点查至第 7 页，结果混排 2016–2021 年旧条 | 受阻 | 当前不把目录缺日或检索空推为历史 Publications 目标切片完整 |
| SRC-QWEN | [官方 Blog 第 2 页](https://qwenlm.github.io/page/2/) 已跨 6 月 5 日 Qwen3 Embedding → 4 月 29 日 Qwen3，5 项中无目标日；止该页 | 已检查 | 6 月 TTS 文章提到 5 月 22 日 API，不是当窗事件 |
| SRC-DEEPSEEK | [首页研究入口](https://www.deepseek.com/)、[官方更新](https://api-docs.deepseek.com/updates/) 与 [R1‑0528 说明](https://api-docs.deepseek.com/news/news250528/)；核近窗发布序列和具名 R1‑0528 发现 | 已检查 | 5 月 28 日发布及 5 月 29 日作者卡不移入本窗 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 完整 26 条，目标夹在 5 月 6 日长思考 API 和 7 月 11 日 K2 之间；只核具名补线索，不遍扫组织仓库 | 已检查 | 仅官方目录所返历史切片 |
| SRC-TENCENT-HUNYUAN | 沿用已生效访问停止；本轮没有请求、重试、换路或委派 | 受阻 | 不作零命中或覆盖结论；仅在访问状态获授权变更或当期官方原件获准提供后定点重开 |
| SRC-ZAI | [Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2) 到 2025 年 12 月 7 日，`hasMore=false`；[官方 release notes](https://docs.z.ai/release-notes/new-released) 到 2025 年 9 月 30 日；定点主题补查无目标研究原件 | 受阻 | 当期 Research/release 历史目录未恢复，不由现在目录回推当天 |
| SRC-BYTEDANCE-SEED | [Blog](https://seed.bytedance.com/en/research) 和 [Publications](https://seed.bytedance.com/en/public_papers) 2025 年 US 接口按倒序核，论文、Blog 均跨过窗口；论文 5 月 31 日一个明确范围外条目 | 已检查 | 站内 `PublishDate` 只是目录日；不能赋旧论文首公开 |
| SRC-BAIDU-ERNIE | [Research](https://ernie.baidu.com/research/) 和旧 [中文 Blog 终页 2/2](https://ernie.baidu.com/blog/zh/page/2/) 均止 6 月 30 日 ERNIE 4.5 开源，核具名官方仓库而不扫全历史 | 受阻 | 找不到 5 月 31 日研究目录；6 月事件不补本窗 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) 8 个 Paper 条目覆盖 6 月 4 日与 5 月 12 日；具名 MiMo-7B-RL-0530 / MiMo-VL 作者卡、权重与精确 PDF Git 历史确有 5 月 30 日活动 | 受阻 | 具名近窗事件已关闭；当前 Blog 未恢复 5 月历史切片，不能据此排除其他项目 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)和 [中文](https://www.minimax.cn/blog)目录各 16 个时间字段，及 [Agent Tech Blog](https://code.minimax.io/docs/techblog)；定点核 V-Triune 作者 README、精确 Git 与数据提交 | 已检查 | 一个家族；新工件、作者修订、旧论文与权重分开 |
| SRC-ARXIV | 2025 年官方日程；五月官方月归档与本地邻接批次；按模型/训练/系统/Agent/多模态主题定点核当前及历史异常线索，并验证 APD、BenchHub 两份确切 v1 的日期组合 | 受阻 | 已确认无常规 5 月 31 日 BJT 批次；历史异常/延期公告切片未恢复，不能把它写成全学科零项 |
| 表外：[Google Maven LiteRT](https://maven.google.com/web/index.html#com.google.ai.edge.litert:litert:2.0.1-alpha) | 定点比较 2.0.0-alpha.1 与 2.0.1-alpha POM/AAR，旧新 `classes.jar` 同哈希，六个 JNI 二进制哈希不同；官方包端 `Last-Modified` 换算落窗 | 受阻 | 无独立首发日期与可归因的原生语义变更，工件不入选 |
| 表外：[AnyTop](https://github.com/Anytop2025/Anytop) | 作者 release timeline 与 5 月 31 日精确祖仓提交；读编辑、collate、denoiser、评价代码与旧论文必要段 | 已检查 | 一项工件事件；未跑模型，不能确认复现或实际产出 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [V-Triune：训练工件发布与作者版评测勘误](https://github.com/MiniMax-AI/One-RL-to-See-Them-All/commit/2de4b129f92950502a5c283a1248c140b8de9c4f) | 2025-05-31 | 将异构任务的 verifier 选择、参数、奖励聚合及诊断写入可检查的共同 GRPO 数据流；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 比较人口与异构 Reward](../../../../books/part-04-training-system/33-grpo.md#比较人口baseline-与尺度必须分开检查) |
| [AnyTop：动作补全及评价工件](https://github.com/Anytop2025/Anytop/commit/6b8fd974b64640dc2ddb1266f19e402fac6e4170) | 2025-05-31 | 将固定前后帧和固定其他关节化为同一采样器的两种 mask，并让“强制保留”是否真读到原始动作可检查；2 + 1 + 2 = 5 | 深入完成 | 仅报告：版本级实现/样例边界，不作为已复现的一般编辑机制 |

## 4. 证据与知识整合

### [V-Triune：训练工件发布与作者版评测勘误](https://github.com/MiniMax-AI/One-RL-to-See-Them-All/commit/2de4b129f92950502a5c283a1248c140b8de9c4f)

统一 rollout 不等于统一判题。公开实现从每条样本的 `reward_model` 读取 verifier、真值、权重和配置，连同训练步数发给 reward worker；服务端按 verifier 类型分别计算格式/正确性并按权重归一，训练端把标量写入最后一个有效 response token，然后按既有 GRPO 路径消费。训练日志可按 `data_source` 查看，而不是只看混合均值。定位任务的 Dynamic IoU 由训练进度切换，不能把它读成按模型实时精度或图片难度校准阈值；代码留有固定阈值与 `average` 分支。需要分别检查判题成本、跨任务奖励含义和失败状态：服务端一个异常路径返回零值结构，若原样进入组均值，零值不再一定表示答错。上述均为静态代码/精确树证据，未运行训练或审计整个数据内容。[工件与位置](../_sources/daily-20250601/RESEARCH.md#v-triune)。

作者 v250531 的 §3–5 用 Qwen2.5-VL 7B、两个 32B checkpoint 做比较，沿用冻结视觉编码器与连接器的设置，rollout batch 1,024、每题 8 条；on/off-policy 的 backward batch 和学习率不同，曲线差异不能归因给是否 on-policy 这一个变量。COCO multi-object 的动态阈值比较支持该设置的训练信号取舍，不支持跨任务普遍提升。正文仍可见个别分项退步；这里不采纳服务延迟、训练可移植性或性能保证。不报效率数字；服务硬件、精度、并发和 SLO 对本次静态机制判断不适用，未独立复跑作者配置。

同日 [v250531 作者 PDF](https://raw.githubusercontent.com/MiniMax-AI/One-RL-to-See-Them-All/365e5ca4b14740729660351ccbb61c9be2b8e3e6/MiniMax-One-RL-to-See-Them-All-v250531.pdf) 与仓库 v250523 的 p.16 表 2 对读确认：`OCRBench` 更正为 `OCRBenchv2`，列中的六个分数不变，§5.1.3 原先已指向 v2。图 1 的 32B‑0321 起点标注从 11.9 改为 11.8，以表 1 口径理解；不算一次更优结果。作者仓这个修订事件和 arXiv [v2 提交](https://arxiv.org/abs/2505.18129v2)不同，后者的提交日期不是该站公开日；2026 年 v3 不回填。作者版勘误是同一家族的修订，本节深查该评价身份，不重复评分。

Books：[Ch33 的比较人口段](../../../../books/part-04-training-system/33-grpo.md#比较人口baseline-与尺度必须分开检查)已要求把 judge 失败或缺失同语义失败分开，指出异常零值即使有 loss mask 也可能污染组均值/方差；[异构 Reward 段](../../../../books/part-04-training-system/33-grpo.md#group-relative-更新还要管理-token-covariance-与异构-reward)已把异构证据与稳定消费边界分开。V-Triune 提供该原则的可定位实现与反侧，不把某个服务或阈值版本升格为新的长期设计要求，不写入 Books。

### [AnyTop：动作补全及评价工件](https://github.com/Anytop2025/Anytop/commit/6b8fd974b64640dc2ddb1266f19e402fac6e4170)

旧论文 [2502.17327v1 §5 Editing 与 §6](https://arxiv.org/html/2502.17327v1#S5) 厘清要验证的命题：同一骨架动作去噪器在每次预测无噪声动作时，把指定片段写回，然后只为其余位置生成。一天发布的 [编辑入口](https://github.com/Anytop2025/Anytop/blob/6b8fd974b64640dc2ddb1266f19e402fac6e4170/sample/edit.py#L60) 确能构造两类 mask：放开前后缀之间的帧，或沿骨架父子关系放开指名子树；[采样器](https://github.com/Anytop2025/Anytop/blob/6b8fd974b64640dc2ddb1266f19e402fac6e4170/diffusion/gaussian_diffusion.py#L354) 仅在 `START_X` 路径把 `True` 位置替换为 `inpainted_motion`。但该入口的 `prepare_inpainting_inputs` 读取动作长度后构造零值样本，[collator](https://github.com/Anytop2025/Anytop/blob/6b8fd974b64640dc2ddb1266f19e402fac6e4170/data_loaders/tensors.py#L104) 传递的正是该零值字段。因此这条示例不能静态支持“写回原始输入动作”；它不是 mask 定义错，也不反驳论文的条件性构造。关节条件、时序长度和原动作数值必须分别核验。

同日 [评价目录](https://github.com/Anytop2025/Anytop/tree/6b8fd974b64640dc2ddb1266f19e402fac6e4170/eval)确实公开了按骨架的覆盖率与多样性检查；入口要求每条生成 120 帧，生成总帧数至少是真值两倍，README 要求真值动作和相应分组。论文 Fig.10 的编辑结果是定性例子，表 2 是生成覆盖/多样性测试，不替上述路径验证。作者目录另将预处理数据列为因许可问题暂未发布；未取到编辑运行读回，不把数值输入问题外推到全部生成路径或后来修复。该工件限定在版本级核查，只留日报；不改变 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的条件输入与生成义务，也不引入新的 Books 机制。

## 5. 缺口与下一步

本窗终态保留项：Anthropic Research、Google Publications、Meta Publications、Z.ai、ERNIE、MiMo Blog 的当期目录/首公开切片，以及 arXiv 非例行公告/延期切片，详见 §2 和[追踪](../_sources/daily-20250601/RESEARCH.md)。只在取得当期官方主题清单、公开日清楚的具名作者原件或异常公告时重开对应来源；不以当前目录替代历史，不支持正面证据、Books、性能保证或无遗漏断言。腾讯混元的既有访问停止继续有效；本轮未发出材料请求，也不设自动重试。

LiteRT 2.0.1-alpha 也是本窗终态保留项：需该唯一版本的官方首发记录及确定原生变更语义的 changelog、源码映射或同等原始证据，才能判断有无本窗应收的接口/正确性变化；此次不采用。AnyTop 工件已知判断不等待重跑；如后来取得作者修正过的精确示例和可比输入/输出，则只重新验“固定片段来自输入”这一命题。

窗外线索：BenchHub `2506.00482v1`、APD `2506.00413v1` 的 arXiv 公开日期限定在 BJT 6 月 3 日，对应 6 月 4 日 Daily；Skywork-OR1 作者公告 5 月 29 日、MiMo 具名发布 5 月 30 日，均不移入这天。不顺带创建或重跑其它报告。

## 6. 复核

复核者：`/root`（非本日报作者）

结论：通过

独立核对作者所列 5 月 31 日发布和旧正文的关系，并打开两个精确提交：V-Triune 对外提供的判题服务确有异常返回零值结构的分支，AnyTop 样例确实用输入长度构造零张量再传给编辑路径。两项只采版本可检查命题，不采模型已复现或训练更强的结论。评测标签更正与同日工件归为同一 V-Triune 家族；已有 Books 已解释零值失败与信号含义冲突，没有因发布本身改书。复查代表排除项的目录边界、官方时钟和 LiteRT 工件日期不足，缺口保持隔离。
