# 2023-12-21 独立日级复核

复核者：12-16～12-20 日期作者（非本日报作者）。BJT 来源窗 2023-12-20，UTC `[12-19 16:00, 12-20 16:00)`。当前作者已消费 [末批三项](CALIBRATION_LAST_THREE.md)；复用此前证据和 [Books 实际写后](BOOKS_POST.md)，不重做原候选实验，也不在可执行差额未消化前签 §6。

## 覆盖与代表排除

- 实取 [08:49 BJT 旧榜](https://web.archive.org/web/20231220004909id_/https://arxiv.org/list/cs/new)及 [13:03 BJT 新榜](https://web.archive.org/web/20231220050314id_/https://arxiv.org/list/cs/new)均 HTTP 200；实际标题分别 Tue 19 / Wed 20。新榜 1,430,124 bytes，SHA-256 `b0f5c3aa0b6ccab5ce6d74185e4e10abe57bf002bcc263531f0a13318f2f86f7`；对照本地实取右缘的 415 New、45 Cross、255 Replace。当日标题/分类扫描按 12 类主线；四路 DOI 的 131 行/112 个去重身份仅为发现切片，不逐条推首发，不把全榜当逐篇深审队列。
- **重复和版本：** #33 的 [ACL 公共合入](https://api.github.com/repos/acl-org/acl-anthology/pulls/2905)本轮独立 200 `merged_at=2023-12-08T00:31:12Z`， [12-19 归档 PDF](https://web.archive.org/web/20231219055831id_/https://aclanthology.org/2023.emnlp-main.914.pdf)亦 HTTP 200、2,673,700 bytes，SHA-256 `d273c2160d7aff5d3247762489004dfbbc4afa286463c87c7e00ee9154abb319`；[ACL](https://aclanthology.org/2023.emnlp-main.914/)与 [arXiv v1](https://arxiv.org/html/2312.11521v1)同一元组设计及 HiTAB/AIT-QA。#213 的 [机构附件](https://research.colfax-intl.com/wp-json/wp/v2/media/9110)独立实取 200，发布及修改均为 12-19 07:10:24Z；[PDF](https://research.colfax-intl.com/wp-content/uploads/2023/12/colfax-flashattention.pdf) 200、704,051 bytes，同核心但不代首字节版。#394 的[窗前固定 README](https://raw.githubusercontent.com/amrnag/ICPC/d5a261253bf6d5288764ebdeac5e446523d79466/README.md) 200、1197 bytes；仍无该提交在窗前公示的确切事件，不从提交否认证论文时钟，也不把它说成窗前已公开。三项维持作者有界处置。
- **评价门槛：** 独查 [#25 v1 §VI](https://arxiv.org/html/2312.11511v1#S6)：MBPP 复杂度分类和按 API 价格假设的成本计算，不是面向同目标质量的部署路由实验。独查 [#48 v1 §§3–4](https://arxiv.org/html/2312.11539v1#S3)：60×64 是每张图每模型的检查轮次和 batch，不是同样的独立边数；胜率只以实际检查的边为分母，拒答计错。可作主动发现，不足以据 T2/T3 定总体知识、独立校准或同预算覆盖收益。主管作者以此作代表排除合理。范围层对照 #50 医疗摘要、#335 遥感 EarthVQA、Cross #428 材料预测、#315 PEFT 分类综述；限制是领域或贡献，不当作没人发表。安全类仅核是否有可独立保留的防御意义，不重现、复述或采用操作流程。

## 本轮发现的可执行差额

- **智谱。** [CogVLM #221](https://api.github.com/repos/zai-org/CogVLM/pulls/221)实际 `merged_at=2023-12-20T03:43:25Z`；[两提交的最终 PR diff](https://api.github.com/repos/zai-org/CogVLM/pulls/221/files)只有 `basic_demo/cli_demo_hf.py`，空图片路径可进入纯文本分支，`template_version='base'`、`images=None`，多轮手拼历史；移除旧图片提示 `stop` 分支。是 CLI 输入合同的可证兼容改动，不是模型能力/多轮一致性验证，不从 HF 工件无变更推 GitHub 主仓无新增。ChatGLM3 同窗主支实得 200 空。
- **Qwen。** Qwen 基础仓同窗主支 200 空；Qwen-VL 主支四条 (`77d087b5`/`e959b055`/`ec9559e6`/`991f9247`)，逐确版 diff 只动中英文 README。主要是既有 Plus 对照表增加 split 和比较行、保既有成绩的取整、移去同表 SEEDBench、增加像素输入不使用外部 OCR 的说明与 API 链；不据这组文档变化推权重、模型内部机制、统一评价配方或首次交付。§2 应明确区分官方主仓和原 HF 工件。
- **有限阴性。** Moonshot 已知的 Cookbook、站点与组织配置三仓在同一 UTC 半开窗的默认分支接口均 200 `[]`；与现 Blog/旧根缺档并列，非机构研究零。Seed 四组 2023 年版本请求均 200，本轮顶层只给 `next_page_token/has_more/total/BaseResp`，无实体列表；不补写不存在的题名或从计数作无遗漏判断。
- **作者原已标记需定点处理的训练/系统题名。** [New #337 v1](https://arxiv.org/html/2312.12226v1) 不是只做无限宽推导：K-FAC 与 Shampoo 的学习率/阻尼按宽度改记账，Fig.6 及附录 F 的迁移证据、ImageNet ResNet50 同 LR 网格的反侧可实读；其中宽度倍率 2 的 `.2` 为 78.79、`.4` 降至 47.64。至少有可限定的参数迁移对照，不能按纯理论直接排除；不可外推 LLM、大模型预条件器开销或收敛。[New #123 v1](https://arxiv.org/html/2312.11742v1) 给出扩展集体操作无需重综合的机制及 CPU offload/卡间执行两类工作负载，2021 ACCL TCP 原型不证明当前 RDMA/stream 增量已覆盖；[ETH 同作者 REST](https://www.research-collection.ethz.ch/server/api/core/items/22f9bdc8-6aa8-46de-aceb-11182bd29a7f) 实取 200：12-18 只是 `dc.date.issued`，`ethz.date.deposited` 和最早 `dc.date.available` 均 2024-01-15T12:57:18Z，不构成更早 ETH 公开。Figs.10–11 对照 8 张 Alveo-U55C，直接卡间受益而 host 路径的 reduce/all-to-all 可输 MPI；Fig.13 的 TCP/XRT 主机缓冲拷贝另计。请作者窄判是否投资界内可比较的新证据（不据 FPGA 题名判范围，也不扩为其余题名的全扫）。

## 返稿终验

作者已消费以上四处差额，回核当前实际稿：#337 的 Fig.6 为 1,024 样本学习率迁移，Fig.7 是全量 FashionMNIST 的阻尼，附录 F.3 的宽度 2 反侧仍在；#123 保 F2F/H2H、host 路径反侧与 ETH 公开时钟界限；#221 限输入与退出合同，Qwen-VL README 不入选。Moonshot 只记录三个主支的有限阴性。未复核未变化的用户末批、工程协议或 Books 写后第二次；§3 的 20 行和两项具名修订与 §4 的 22 段一一对应，日期、两个真实书稿写后和 §5 外部隔离均符合。本日独立通过，以[正式 §6](../../21/README.md#6-复核)为准。
