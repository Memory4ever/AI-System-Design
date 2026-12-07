# 2025-08-15 Daily · 独立首批准入

Mencius（非日报作者）。只核 2025-08-14 BJT。[作者 8+3 提名与 4 项代表排除](CALIBRATION.md)的独立结论：**arXiv 7 项可入，1 项技术门通过、当窗归属暂缓；机构 3 项按窄发布差额可入；四个代表维持排除。** 此签字只到准入，不是标准证据、Books 或 DAY。

## 公告身份

从 `/tmp/asd-0815-cs.html` 独立解析 [官方 CS 日榜缓存](https://web.archive.org/web/20250814115517id_/https://arxiv.org/list/cs/new)：页头 `Thursday, 14 August 2025`，441 New / 49 Cross / 333 Replacement，序号 1–823 连续，823 个唯一 arXiv ID；2,516,947 字节，SHA-256 `4de63f6e027075cc8e649e625173422acf243b877a00bd533e77a2b335c5422c`。按合同采用官方原榜归属；原榜回放不是精确发布时刻，2025 日程只作最早界。独立读取下述 12 条的榜上全摘要，并定点核精确 v1 身份；没有把 823 条当审阅队列。D2F 是本窗公告但不是无反证的当窗首披露。

## 八项 arXiv 提议

| 精确版 | 准入与待核的判据 |
| --- | --- |
| #40 [D2F v1](https://arxiv.org/abs/2508.09192v1) | **技术门 2+2+2；当窗不先计。** 块间因果保 KV 接口，未完成前块允许后块开始，非只有块内并行。作者[仓库 News](https://github.com/SJTU-DENG-Lab/Discrete-Diffusion-Forcing#-news)明确标 08-08 释放推理代码、08-20 才释放训练管道；当前 README 的同核心描述和回填日期不能证明 08-08 README 逐字内容。官方 v1 提交 08-08 与本日 New #40 都不解决该反证；本轮日期限窗提交 API 403 即停。只对可定日的早期 README/代码和 v1 的非对称蒸馏训练、冻结/流水调度对照找出可分离的论文披露差额；若无差额，本日只记收录。不能由训练代码晚到推断此前未披露训练方法，不修改既有归属。 |
| #61 [Topology-Driven Expert Placement v1](https://arxiv.org/abs/2508.09229v1) | **入 2+1+2=5。** 固定模型下改专家落位，不改动态路由；ILP 目标是预期传输**次数**，不自动等于字节、端到端延迟或尾部拥塞。核路由采样、约束、同拓扑基线与样本外变化，再定静态部署假设可用的边界。Ch56 路由可用。 |
| #87 [ParallelSearch v1](https://arxiv.org/abs/2508.09303v1) | **入 2+2+2=6。** 非仅工具并发：从硬串行检索改为训练 Agent 辨别可拆子问，奖励区分答案、拆分及并行收益，依赖查询不默认并发。对照切片、同工具/预算、调用数与关键路径；摘要调用量不是线上吞吐或时延。Ch79。 |
| #187 [GraphGuard v1](https://arxiv.org/abs/2508.09505v1) | **入 2+2+2=6。** 逐步推断顺序规格输出可由分布式输出重构的关系，区别只测最终数值；迭代重写能证明的是所设关系和假设内 refinement，验证未证不等存在错例。核算子、浮点和覆盖边界，只核静态正确性评价，不取攻击或复现路径。Ch36。 |
| #307 [GFPO v1](https://arxiv.org/abs/2508.09726v1) | **入 2+2+2=6。** 把较大训练采样群体、按响应长度或 reward/token 过滤、更新与推理长度联系起来；不把减少相对 GRPO 的长度膨胀读成绝对长度降幅、质量保持通则或净节省。单列难度分配，核大组不筛和等训练预算反侧。[微软作者页](https://www.microsoft.com/en-us/research/publication/sample-more-to-think-less-group-filtered-policy-optimization-for-concise-reasoning/)只给 August 2025，不能推更早日期。Ch33。 |
| #321 [MoE μP v1](https://arxiv.org/abs/2508.09752v1) | **入 2+1+3=6。** 宽度放大要同时检查 router 和专家学习，摘要报告两者的 width 理论，而专家数与 granularity 对最佳学习率是另行实证。核证明允许变化的量及路由假设，不将宽度结论推广为任意专家结构的 μTransfer。Ch21。 |
| #376 [PRELUDE v1](https://arxiv.org/abs/2508.09848v1) | **入 2+1+2=5。** 核前传与原著一致性将找证据、间接合证据和理由正确性分开；题摘确有答对但理由有误的反侧，不是小说换域即入。核 88% 多段需要的标注分母、同篇答案/理由和熟悉原著的控制。[高校作者归档](https://researchportal.hkust.edu.hk/en/publications/prelude-a-benchmark-designed-to-require-global-comprehension-and-/)也标 08-14；当前项目页及摘要索引不作更早发布证据。Ch66。 |
| #439 [LLMC+ v1](https://arxiv.org/abs/2508.09981v1) | **入 2+2+2=6。** 真增量是单轮宽松测试隐藏多轮/细粒度任务的 token 压缩代价，并可把 token 压缩与模型压缩单独、组合对照，不为工具数量或总压缩率给分。核同模型同预算、时间/空间切片及成本实测，不将聚合准确率当逐任务保证。视觉输入削减可暂路由 Ch43，owner 待证据后定。 |

## 三项机构提议

| 事件与结论 | 允许的正面命题及停止位置 |
| --- | --- |
| [Meta DINOv3](https://ai.meta.com/research/publications/dinov3/) · **入 2+2+2=6** | Research 与[官博](https://ai.meta.com/blog/dinov3-self-supervised-vision-model/)同标 08-14；前者确披露长自监督训练的稠密局部特征退化及 Gram anchoring，后者区分冻结主干、下游任务与作者发布。精确 [arXiv v1](https://arxiv.org/abs/2508.10104v1) 08-13 18:00:55Z 提交，晚于夏令时截点，且不在当日原榜；不并成第二候选。实核已有 HF 元数据缓存，`createdAt` 08-04、`gated=manual` 不证当时公开可下载；不申请。必要域要核教师/anchor 选择、训练阶段及冻结模型的全局/局部反侧。WRI 只是同家族域应用，不单计。Ch23。 |
| [Google Gemma 3 270M](https://developers.googleblog.com/en/introducing-gemma-3-270m/) · **入 2+1+2=5** | 官博正文及已有 JSON-LD 08-14，确披露 256K 词表、约 170M embedding/100M blocks，以及预训练、指令和 INT4 QAT 的分别交付。窄价值是缩主干时仍选择保留大词表的参数分账，不是发明分词、大词表必优或实测内存。缓存 [作者 API](https://huggingface.co/api/models/google/gemma-3-270m-it) 的 08-14T07:35:07Z 只是 `it` 制品变更，不能标首次公众可用。固定 config 普通读取 401 停止，不申请；未核权重共享或各量化制品的实际文件身份。只留正式披露及 Ch11 取舍，手机作者试验不外推。 |
| [Baidu FastDeploy 2.0](https://ernie.baidu.com/research/posts/fastdeploy2.0/) · **入 2+2+2=6，窄到正式派发语义** | 原文 08-14；混合部署由共享状态支持空闲节点拉取，分离部署以实例周期状态和输入量选低载候选，再随机派发，不能把两者抹平成一套调度。[06-30 官宣](https://ernie.baidu.com/research/posts/ernie4.5/)和 [旧报告 §6.3](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)的官方索引原文已载 EP/PD、RDMA KV、CQE/PCIe 优化、按命中及 token 的负载感知和动态 PD 比例；这些不当 2.0 首发。08-14 文给的是更明确的分模式派发细节及其厂商交付表述，不证明该接口此前从未存在。缓存传输可作上下文，不能再当本项新机制；组合表不归因于调度。遵守精确 GitHub release 429 停点，不拿当前包、XPU 镜像名或论文成绩替历史实现。Ch56。 |

## 代表排除与停止

- #4 [WAAN](https://arxiv.org/abs/2508.09147v1)：真实有半稳定 rendezvous、上下文交接与环境控制案例，但当前证词限 6G 切换，没有证明可改变通用 Agent 的在途状态、重试/一致性或失败语义。按主题边界排除，不称无机制。
- #219 [Edge General Intelligence](https://arxiv.org/abs/2508.09561v1)：综述组织世界模型和 Agent 的边缘方向，完整摘要未给新机制或受控反证。按材料贡献排除。
- #263 [VisFinEval](https://arxiv.org/abs/2508.09641v1)：有专家比较和六类错误，不否定真实评价；摘要没有将视觉模态、金融领域知识、流程负载的混杂分开，当前只支持金融场景诊断，不认作通用评测盲区。按有限迁移排除，和 PRELUDE 的答对/理由失配、LLMC+ 的同目标多轮反侧有别。
- #348 [MeMoSORT](https://arxiv.org/abs/2508.09796v1)：对 MOT 的学习滤波与关联有机制和实验，但不是模型生成或 Agent 状态；按项目范围排除，不以用了 memory 抬升主题。

四项抽样只代表上述理由，不替代后批标题层检查。仅复核指定 8+3 与 4 项样本；未扫 Replacement 或其他来源日频，不重开 M3-Agent 前窗，不访问混元、不用 Catchup、不取受限操作；未写日报、书稿或 State。
