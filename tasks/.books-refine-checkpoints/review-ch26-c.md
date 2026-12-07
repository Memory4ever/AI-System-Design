# Ch26 第二轮独立语义复核：连续段 C

## 范围与授权

- Owner：`MULTIMODAL-EMBODIED-VLA`；只修改 Ch26 本次连续正文与本收据，不写共享 todo/plan/State 或邻章。
- 独立读完 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，并核 LEARNING_STATE 顶部 Books 全书独立语义复核授权；Research 继续暂停。未读取作者或其他复核收据、todo 的通过判断。
- 连续实读：写前 **936–1216**，写后 **936–1215**，从「从模块化机器人到 VLA」至「Action Latent 必须证明自己被使用，而不是只存在于架构图中」完整结束。不是只读标题、标记或来源注。
- 必要交接：Ch26 31–69 的闭环符号/执行权限、916–935 的层级规划直接前文；Ch25 2415–2454 的 World Model → Action authority 交接；Ch27 1–42 的数据/表示 owner 边界。这些是前置与交接核验，不追认此前正文通过。
- **下一真实标题：当前 1216 行「Action-facing Representation 也是 Gradient Authority Boundary」**。1218–1220 只作为停点邻接看见，不计完整论证单元已审；后文未审，尚未走到真正的正文 `Review notes`，不授 Ch26 整章通过。

## 实质判断

传统模块化的显式状态、替换/验证优势与开放语义覆盖压力，先于 VLM 的 grounding 接口引入；逐段检查了几何/检索感知、候选 waypoint、参数调优、离线 skill 与程序监督，未把这些分支强排成单向替代谱系。场景派生语义、GT/估计 state 与 controller 执行权的区分能接住直接前文。

VLA 单元连续读到 action 表示、codec/量化与预测性、语言与动作监督分工、稀疏轨迹/阶段重采样、连续多峰几何、组合 score、动态深度及少步求解。核查了这些机制的输入支持、梯度/训练与部署边界、生成时钟与物理执行时钟，以及各段保留的反退、额外成本和回退方案。固定表示与 continuous head 是条件分支，不以更强 encoder、较低 loss、较少 NFE 或模拟分数互相代签。局部数学论证的连通性/开放禁区、有限密度薄 tube 等前提在正文保留，没有从 proxy 推出物理风险率。

跳步提案与 latent 使用两个自然单元都读至结尾；后者区分训练预算混杂、latent usage 与外部 mask 干预搜索，未把可读 latent 或局部 OOD 成绩当作执行资格。未为没有发现具体问题的段落做风格性改写，也未全量重审旧论文/版本。

## 两处窄修与 primary 依据

1. **当前 1045：离散表示的范围过宽。** 原句把固定长度/固定词表写成全部离散 codec 的共同定义，并把求解步数成本笼统写给所有 continuous policy。现限为本处 OAT 类固定容量接口与 diffusion/flow 连续生成，保留原有瓶颈诊断、闭环对照要求和后文“不普遍否定离散路线”的边界。[Compression Gap v1 §2.1、§3.1](https://arxiv.org/html/2604.03191v1#S2.SS1)明确受测 OAT 的有限词表/latent horizon 与 DP 的迭代去噪；未新增其他 tokenizer 的实现事实或 benchmark。
2. **当前 1202–1204：生成 time 与物理时间混淆，critic 作用被错误压成只排序。** 原文从“逐步生成动作保持连续/长 horizon”直接进入 action jump，未说明被跳过的是内部 ODE；又把 FMQ 训练与 QGBS 搜索合成一个只排序接口。现分清同一 state 下的两生成 time 跳步、FMQ 在线 Q-gradient 训练 target 与 QGBS 的 renoising/排序/梯度细化，并保留独立 controller、12 tasks/7 environments 的证据范围及失配回退。[FMQ v1 §2–3、§4、Algorithm 1–2](https://arxiv.org/html/2605.12416v1#S3)直接区分 transport time 与 MDP time，给出一阶 trust-region target 与两种阶段的操作。没有把一阶 critic 目标升级为真实最优回报或安全证明。

只为上述修正打开这两份 primary；不恢复日报、候选筛选或新研究队列。

## 保存、读回与保全 QA

- 写前完整快照：[26-multimodal-embodied-vla.before.md](/private/tmp/ch26c-semantic-20261117-CCLvfz/26-multimodal-embodied-vla.before.md)，SHA256 `3cb1e5f7f088783bfa0c4836b030168bb550e1963119dbf2c427ffee54039abc`。本轮起点该章已有 `MM`，全部既有 staged/working 内容都按此快照保护；不是声称相对历史首轮基线无损。
- `apply_patch` 只替换上述两处。已实际读回当前 1039–1056、1194–1220 的全部改动及双侧，且完整查看写前快照 → 当前章的差额，恰为两处预定 replacement。
- Perl 逐段字节核对：原 1–1044、1046–1201、1206–EOF 分别与当前对应区间完全相同；所有 HTML 注释（含 source-family / semantic-body-binding）完整同序；代码 fence 数量未变。不存在借改写删除无关材料、旧 source marker 或章末证据。
- 当前整章 SHA256 `6d0e33f2f3925be2a84b851e8894cd3dd63633a99f4f9f8b66fbfbb40676e7cb`，5759 行；行数只定位停点，不作为语义验收证据。
- 新增 FMQ primary 链接已实际打开，`#S3` 对应机制节；本收据使用的本地书稿/快照路径已核。限定 `git diff --check` 通过。纯 Books 整理，无代码/CI、实验复现、stage/commit/push，也未修改研究暂停状态。

结论仅为本连续范围完成独立实读并修正两处问题；接续必须从当前 1216 行自然单元重新开始。
