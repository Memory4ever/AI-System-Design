# 2023-05-10：ImageBind 定点独立准入与写前复核

复核者：本轮主协调，非日报或书稿作者。通过当窗**项目公开**和受限机制，准入 3+2+2=7；实际论文首公开时间仍不同，不能由此票更改确版归属。

- 实读 Meta [原发布](https://ai.meta.com/blog/imagebind-six-modalities-binding-ai/)官方日期 05-09，[独立 GitHub fork 元数据](https://api.github.com/repos/notoctosting/ImageBind) 的 `created_at=2023-05-09T15:53:26Z`、`private=false` 和官方 parent，以及冻结 README 正文。[实际官方 README diff](https://api.github.com/repos/facebookresearch/ImageBind/commits/da5a048629d848d73d14072d9f129bac1bb3fc6d)只把顶部 `Paper` 链接从 TBD 改为项目页，下面的详情仍 TBD；能支持北京时间 05-09 的实现公开锚，不能把当日 Paper 链接存在等同全文已可下载。503 的旧仓页不参与证据；05-10 00:03 的 PDF 捕获上界不回填，后续 arXiv 归属按其自己的真实公告审计，不重复采用本处同机制。
- 实读 [作者 PDF §§3.1–3.2、4.1–4.2/Tables 2–3](https://dl.fbaipublicfiles.com/imagebind/imagebind_final.pdf)。图和文本 OpenCLIP 编码器冻结；新模态分别与真实配对的图像相对训练，未要求把每种新增模态直接彼此配对。只允许“共同图像锚能让某些未显式训练的模态对做检索/分类”，并保音频例的零样本 66.9 对有音频和文字监督的 AudioCLIP 68.6；两者预算/监督不配平，不能从同一 embedding 对应事件、完整表征或生成输出真值。没有打开或生成媒体。
- 实读 [Ch23「软关系与 Pivot 不能冒充缺失观测」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#软关系与-pivot-不能冒充缺失观测) 及其前后：相邻的 Procrustes 需要共同样本，后面的伪逆是部分配对的跨数据约束，另有 English latent transfer。未见这一段用固定公共**图像 encoder**与各独立真实配对边教多个生产者且部署比较不必读取图像。可在 Pivot 小节开头、SOTAlign 之前融合一个短段作图式直觉，清楚交代真实图—模态配对仍要构造、缺边不等事件对应/逐帧补观测、需要见过模态对和自然域的持出任务双验。不得把主线扩成方法清单或复述现有几何；仅该位置，另做实际 POST。
