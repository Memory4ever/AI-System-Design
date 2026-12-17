# 2023-12-14：具名终段交接

BJT 2023-12-13，UTC `[12-12 16:00, 12-13 16:00)`。前次三份官方原榜（05:02:44Z、06:13:06Z、15:55:56Z）留存，定点复查相同的位置和 ID。本页不代作者证据、独立 POST 或整日 §6。

## 请独立核对的三篇

| 已见原榜/确版 | 待核实际差额 |
| --- | --- |
| N55 [Model Breadcrumbs v1](https://arxiv.org/pdf/2312.06795v1) | 同一底座的任务差值先去小量和极端量，后作加权合并；核与不去极端量的基线、任务数变化及是否每任务重新调参。只把任务冲突、评估和存储入账，不推任意模型或训练数据等价。 |
| N168 [Rethinking Compression v1](https://arxiv.org/pdf/2312.07046v1) | feature-space 降秩与 weight-space 变换需要分辨其数学约束、校准数据/构建费用、离线空间及部署表现；仅看相同任务、预算/模型，不能从较少参数推出同质量实时。 |
| N176 [MaxQ v1](https://arxiv.org/pdf/2312.07061v1) | 多轴门控、逐步训练和最后的静态 N:M 形状分开；核权重掩码能否折入、稀疏支持和部署是否实测。CNN 实证不自动排除，亦不推实际 LLM 或无条件稀疏加速。 |

## 已做的定点代表处置

- **R626 FP8-BERT：** [v1](https://arxiv.org/pdf/2312.05725v1)/[v2](https://arxiv.org/pdf/2312.05725v2)各实取 HTTP 200、183,741 bytes、5 页，同一解析器分词各 5,926；只有 arXiv 页眉 `v1→v2`、`10 Dec→12 Dec` 两个替换。无方法、格式证据或实测变化，不重计。本窗归属依据已有官方 Replace，不用 v2 提交日替换本窗。
- **N4 Llama Guard：** [12-07 15:20:46Z 作者论文页真回放](https://web.archive.org/web/20231207152046if_/https://ai.meta.com/research/publications/llama-guard-llm-based-input-output-safeguard-for-human-ai-conversations/) HTTP 200，题名、作者论文入口及下载对象 `408725049_3688557441468029_8103913771964668529_n.pdf` 已可见。回放同一对象正文未取到（404），[现作者页](https://ai.meta.com/research/publications/llama-guard-llm-based-input-output-safeguard-for-human-ai-conversations/)仍链接相同 media ID，实取 15 页、934,435 bytes、SHA-256 `f8e138b85ffa1c7ba97d2b564780bacf921fa4111c1b5e9eab2f7cea81b97ddd`。[确版 v1](https://arxiv.org/pdf/2312.06674v1)为 15 页、1,012,622 bytes、`fc5a3690f3a7771d7c429b6deb73e9e95ac4aa879fce490563c5eeb4f7ad2f33`。逐页比较 11 页词序完全一致，其余为链接/页首、训练描述补一字段、附录 `624→626` 与评价来源措辞从内部到外部演练承包者、个别样本描述调整。保来源字段与分母不能静默混用的反侧，不确认新防护机制或独立可比实验，不记录操作性例子。该组证据支持同媒体对象/核心去重；没有旧 PDF 重放，不说 12-07 PDF 已比过字节。只有可定日的不同版本、防御性对照或明确勘误才重开。机构同期目录的缺口仍独立存在。

## 机构与触发

- Google 旧 Pubs 12-12～13 UTC exact CDX 实为 200 `[]`；同官方 Research 月档、DeepMind p7 的标题边界与已收 Gemini API 同台；不将晚窗 Imagen 2 移回。只随同期可枚举 Pubs 或具名技术原件定点补。
- 智谱 CogVLM `b7aa26f18bc4` 公共 commit 页 200，当前没有可解析的关联 PR；`/pull` 404、关联官方 API 403 rate limit。已取 Git 补丁不作公开发布钟。仅在实际当窗 PR/发布或当期可读差分出现时重开；现静态线索不入候选。百度旧技术博客同段 exact CDX 200 `[]`，所见千帆 `flag` 仍是已证的公告事实，不作 schema/运行。
- New Orleans 落在 12-12 10:00～12-13 10:00 CST，右界 12-13 的 Oral 3 非本日。官方 [Poster 1](https://neurips.cc/Conferences/2023/Schedule?showParentSession=74069)（10:45～12:45，599 条题名）、[Oral 2A](https://neurips.cc/Conferences/2023/Schedule?showParentSession=74037)（15:40 起）、[Poster 2](https://neurips.cc/Conferences/2023/Schedule?showParentSession=74070)（17:15～19:15，588 条）均实取 200。定点对照有效早稿：[QLoRA](https://arxiv.org/abs/2305.14314v1)、[Monarch Mixer](https://arxiv.org/abs/2310.12109v1)、[H2O](https://arxiv.org/abs/2306.14048v1)、[UniPC](https://arxiv.org/abs/2302.04867v1)、[DPOK](https://arxiv.org/abs/2305.16381v1)与[Elastic Reset 11 月 PDF](https://web.archive.org/web/20231121225213if_/https://openreview.net/pdf?id=6lgugutkin)。只作受测主题/去重，不将场次、目录数等同首次公开数量。主题相邻 Poster 2 的 TDQ 等可定点复用确版事实，不能把会期充首发。

## 独立终筛反馈的四项 New

早、晚真实原榜同位置；v1 PDF 均实际 HTTP 200；以下 DOI `registered` 为 UTC 辅证，不作首公开日，提交时间亦不作公开钟。以下为定点准入提案，不是深审或 Books 写前。

| 原榜和原件 | 同族/相邻边界与拟处置 |
| --- | --- |
| N257 [USF v1](https://arxiv.org/pdf/2312.07243v1)，39 页，35,496,063 B；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.07243) 12-13 02:36:19Z | 从已有 [OMS-DPM](https://proceedings.mlr.press/v202/liu23ad.html) 的模型调度、[UniPC](https://arxiv.org/abs/2302.04867v1) 的统一 predictor/corrector 区分出逐时间点选择数值求解策略并离线搜索。拟收受限同 NFE 质量/搜索代价比较，非训练新 denoiser 或无条件墙钟加速。已有同族 [ICLR forum](https://openreview.net/forum?id=W2d3LZbhhI)，窗前至 12-13 的该论坛与 PDF exact CDX 均实取 200 空数组；现有 [USF 仓](https://github.com/thu-nics/USF) 描述后续扩展，不倒灌 v1。尚未证论坛较早公开或全球首发。 |
| N328 [ICL Markup v1](https://arxiv.org/pdf/2312.07405v1)，20 页，769,521 B；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.07405) 12-13 02:40:50Z | [R0-FoMo 主办方](https://sites.google.com/view/r0-fomo/accepted-papers) #47 已确认同家族；[同题 OpenReview PDF 的索引原文](https://openreview.net/pdf?id=lfIXPclVHj#page=3)已有共享标签预训练、保留主模型、新任务免再调，不能作两项或把通用机制归于会场。实际 PDF 与 API 403/验证页；forum/PDF exact CDX 200 空数组；会期 12-15 不说明此前载荷时钟。拟只审本窗 v1 是否有能与 workshop 已知内容区分的评估及反侧，不以模型更名、篇幅或窗口缺件充技术差额。 |
| N329 [Turbo v1](https://arxiv.org/pdf/2312.07408v1)，13 页，1,115,282 B；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.07408) 12-13 02:40:56Z | 已有 [ToMe](https://arxiv.org/abs/2210.09461v1) 不能当新；拟审同一 VLM 推理的冗余与语义价值二因素是否改变给定 token 预算的输入压缩选择，明确压缩操作及质量/开销分母。[后届 ECCV 同族](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/06301.pdf)不得代当期 v1，也不是第二候选。 |
| N383 [diff History v1](https://arxiv.org/pdf/2312.07540v1)，11 页，1,639,152 B；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.07540) 12-13 02:44:59Z | Unix diff 不新，拟收同一上限下按相邻文本观测差分组织轨迹、相对保留完整观测/只留有限历史的选择。单独区分观察抽象、上下文预算与保留步数，并检验分截场景，限 NetHack；不取同家族后续改题版本的 1800× 训练样本数字。 |

另见[非作者六组 Replace 定点终核](REVIEW_SCOPE_LATE.md)：R563、R585、R626、R642、R644、R533 已判不重计，不纳入这四项的待执行范围。
