# 2023-02-02：日级独立复核

复核者：Laplace（非本日报作者）。

结论：通过

- **来源与停止范围。** 独立读实际 CS 回放 [01:25:11Z 旧榜](https://web.archive.org/web/20230201012511id_/https://arxiv.org/list/cs/new)及 [03:21:39Z 正榜](https://web.archive.org/web/20230201032139id_/https://arxiv.org/list/cs/new)，只有后者显示 `announced Wed, 1 Feb 23`。核 New/Cross/Replace 的范围、报告 19 个当窗首发家族和 6 个实质更版的 ID；511 是原始宽榜行，不是投入审阅数量。DataCite 的 4 条主题补检只作身份及登记辅助。复查 OpenAI Plus 非机制、Flan 博客原 `published` 化北京次日、FAIR 导航具名早稿（公开论坛及可读 PDF 首页，不称全文）、Meta Newsroom 原响应按 `date_gmt` 裁剩一条非研究动态；未将 Seed 当前回填、GLM/ERNIE 默认分支空项或邻近机构目录当全覆盖。Hunyuan 保持暂停。
- **证据与改判。** 首批 8 项独立准入判断继续有效；对 19 个 v1 核对作者证据的源和受影响段落或对照锚点。重点复核 AltUp 活跃块与 T5-base 吞吐反侧，A2Q 的整数操作数/部分和与 FINN 原型限制，仅普通任务的 Faithful CoT solver 对照，Visual ICL 的 Pascal/COCO 协议，Flan 的 MMLU 与 BBH 反侧，UPop 三组并非同实际 FLOPs，FROMAGe VIST 的纯文本及图文检索切片与输入输出分责，Attend-and-Excite 的对象代理和受限偏好研究。尾批核 EAGL/ALPS 的异设备局部算费，RL 尺度定义，ASET 模拟响应，联合扩散分类消融、中间观测桥、DisDiff detach，DySI 训练课程，FLAME 去重反侧，PAC-ML 阻塞率口径，Dater 分拆，摘要参照与人评。这些对照都不升级为工程复现、吞吐/SLO 或超出受测人口的保证。
- **六件更版及有影响的排除。** 对照 FCM 两遍掩码与训练时间、InstructRL 移除十任务直接对照、Difformer 固定训练倍率后的采样反侧、GFlowNet 新反向目标及 DDPM 示例、FP-Diffusion 新残差与密度估计、HyperLDM 的部分训练任务文字条件。FP-Diffusion App. E.4 Table 5 原件的 Vanilla 保持 `0.17 s / 23.48 GiB`，FP-Diffusion 为 `2.08 s / 49.01 GiB`；作者纠正了多抄一位小数。排除中复核 ERA-Solver 精确 v2 撤回、Insertion v3 把已有 Fig. 2 数字表格化、Embedding Recycling 的对照上移、Diffuser 表行不变；CQR v2 重新组织并有 Criteo AUC 视图，但未新增可迁移到本项目的基础模型机制/对照；PromptMix 与 Self-Compressing 未见改变既有处置。MOAT v2 确有新增 TPUv4 峰内存和 V100/timm 吞吐实物，作者补入侧记；同模型分辨率曲线不提供同硬件、精度和分辨率的跨骨干归因。其余明确排除按编译、视觉任务、同族早稿、非技术产品四类抽核，不声称重读余下宽榜或受限材料。
- **Books 和终态。** 书中三段均实见：FROMAGe Ch23、Flan Ch29、早稿同族 A2Q 的 Ch49 产物声明。复用协调者 [Flan/A2Q 手续](BOOKS_REVIEW_COORDINATOR.md)、[FROMAGe PRE](FROMAGE_PRE_INDEPENDENT.md)和[非作者实物 POST](FROMAGE_POST_INDEPENDENT.md)，核未重写既有 owner 或把资格证据当机制复现。日报 §5 的同期机构缺口继续隔离、不作正面证据或完整性保证，仅可按具名匹配原件重开。请作者随状态同步 §1/§5/§6，区分实际 POST 责任：FROMAGe 由 Laplace，Flan 与 A2Q 由总协调；已结束的执行项不留作待办。

本次 `validate_research.py --report` 和定向 `git diff --check` 通过；语义判断来自上述材料，不是校验器输出。未修改日报、书稿或游标。
