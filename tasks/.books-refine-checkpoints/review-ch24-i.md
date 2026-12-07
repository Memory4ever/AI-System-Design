# Ch24 第二轮独立实质语义复核：i

## 范围与结论

- Owner：`MULTIMODAL-GENERATIVE-PARADIGMS`；唯一正文文件为 `books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md`。
- 本次连续独读正文：当前 L3592「可复用的历史必须先排除标签与未完成状态」至 L3799（DiffuRank 段后空行），包含因果并行块、动态边界，以及完整 L3661「Draft、Verify 与 Correct 不是同一件事」大节。
- 下一真实未审单元：L3800「## 从 Specialist Head 到 Typed Unified Generation」。只读其开头专用 head 基线及 JAVIS 段作接缝定位，不授该大节已审。
- 本次没有发现足以要求正文修补的具体语义问题，正文保持不变。未到章末 `Review notes`，不授全章通过；不把本收据当作前文或后文的通过判断。

## 独立输入与接缝

完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 和 LEARNING_STATE 顶部 Books 授权。只接受本次 Books 复核授权，Research 仍暂停。未打开作者/其他复核收据或 todo/plan，也未继承其结论。

正文直接前文读至 MultiBD 的训练窗口、物理 buffer、连续完成 frontier 与 prefix KV 边界；Ch23 的实际正文交接读取 L5052—5074，确认表示 identity/provenance 与消费者契约；Ch25 开篇读取 L1—50，确认生成质量不等 action-conditioned transition、observed/imagined state 或闭环事实。定位 Ch23 时一次 `tail` 误显示其 Review notes 尾部，随后重新定位并读正文交接；误显的来源/审阅状态未用于本次实质判断。

## 逐段实质判断

### L3592—3614：历史复用、信息集与迁移课程

1. 承接前文 block-causal/cache frontier 后，本节明确把 query producer、KV producer 与 mask 一起作为防标签泄漏条件，未把三角可见性当充分条件，也未把完成 token 等同稳定 hidden。
2. MAGE 段缓存的是历史位置索引而非任意暂态 KV，明确首步 dense probe、后续复用范围、进入下一块重探与 floor/union 预算，收益和漏读/摊销风险处于同一因果链；不把 exact attention 名称转授目标分布精确性。
3. ARMD 的 strict 信息集与普通 causal stream 分开；D-RoPE 位置配对处理 locality，而非同一防泄漏机制。正文主动保留“没有双流直接对照”的证据边界，未由单流反退推出双流必要性。
4. A3 将生成组宽、顺序选择与迁移课程分开，同组条件预测未冒充精确 joint；后续 clean/noisy 双流块迁移明确块内双向，保留 size1 与任意训练后 checkpoint 分布的区别。这条替代分支没有被误写成位置编码的直接演进。

### L3615—3646：因果并行、预测物化与多种 producer

1. MARS 先解释 clean/masked 的因果信息集与 next-token 右移，再解释连续置信接纳、至少前进、clean KV 重算和 batch 等待；目标变化、训练费用与执行收益未混合成无损 speculative verification。
2. PA-BDM 将最大候选窗口、受监督前沿和实际提交前沿区分，包含第一低置信位置而不只筛易例；mask-input 预测与下一轮 clean-prefix KV 物化分开，单样本平均 TPS 未升格整页或并发 SLO。
3. 集合解码明确双向 active state 与 causal 化已完成历史是两种身份；FLARE 再把可见性落实为 recurrent state 的起点、重放和 accepted-prefix commit。两段分别限制适配后分布和近似验证资格，没有由共享 checkpoint 推出共享错误状态安全。
4. TwoTower 进一步拆开冻结 context producer 与 denoiser producer：块内 unmask 不等跨块持久提交，单份 cache 不等单份权重；语音适配段则把共享底座、各自 LoRA/head、CTC 候选与 AR 重排分责，未把旧版本三路搜索重算新贡献。
5. CARD 单流段独立解释 causal、全位置右移监督与 block commit 的选择；soft-tail/权重修改不能补回缺失条件，硬迭代上限与 forced fill 保留重复/质量风险。
6. Fast-dVLM 将 role/modality/turn 纳入块可见性，在 response 终点截断以排除未来轮提示；直接迁移与先改文本基座的初始化差别、长回答反侧和 greedy 验证/任意 sampling exactness 边界均保留。

### L3647—3660：动态边界与前瞻范围

固定块的 static shape/短输出合理性在 learned boundary 之前解释；可变边界引入调度、rollback 和错误自信，不以 entropy 代替正确性。CadLLM 同时改块宽、迭代和候选支集，明确缩词表不自动省 projection，支集又反过来抬 confidence，因而不能用 raw confidence 自证正确。PACE 的 horizon proposal 与不可逆 commit 分开，oracle eligibility 概率/轨迹假设也未混同运行时拟合值；慢分支、关闭部分 KV 优化与固定长度条件均留在收益旁。两类控制各有退回固定块/单位置的路径，接入下一大节的 proposal/verification 分责自然。

### L3661—3706：便宜候选不是原生成轨迹

1. Semantic lock 的权限、尺度、区域和重开条件先于局部计算收益；ResDiT/Scale-DiT 分别以位置/感受野、全局 anchor/局部读取形成替代分支，未把频带命名当语义真轴，也未把局部 attention 写成全局等价。
2. GAN 多尺度判别与生成器自产 anchor 的一致性约束分责：realism 不决定跨尺度同一轨迹，一致性不等真实细节或 runtime lock。preview 分支又明确先筛种子再重跑 HR，而非默认为 LR 状态可无损续算；downsampler/velocity 的局部可交换性只是近似前提。
3. 内部层跳过/activation 缓存、全景长程 preview、固定步长全景扩展与重叠区域融合，各段都写明 producer/消费者和额外计算，未把渲染速度、视觉连续性或重建辅助 GT 当真实几何/永久场景状态。相邻几条路线虽有不同采样接口，但正文逐次说明其不同用途而非宣称直接替代。
4. maze 轨迹早筛、编辑 activation-mask 和 PRISM 带噪 latent 偏好评审分别消费不同代理；空编辑不等高质量、偏好 head 不等生成器天然自评、末帧续接不等真实反馈。终态质量与全候选/训练/判分费用保留，没有以早期排序继承正确性。
5. 受训 latent 跨尺度映射与仅置于 generator/decoder 间的一次性 adapter 又分别说明是否存在 HR refinement；latent、像素和帧差目标不混同，冻结 decoder 仍需输入梯度/大网格最终解码。大节最后明确转向保持指定 target p 的更窄问题，未把前述近似预览当 exact drafter。

### L3707—3774：target 验证、内容修正和 proposal 搜索

1. 独立生成能力先核历史访问：固定 BOS/MASK 主干加无持久状态的一阶 head 不会取得完整 token-history，RNN/迭代反馈/target 验证是独立轴；小模型或单 seed 证据没有被扩为原生 AR/DLM 普遍定理。
2. masked target 的 posterior factorization 与 target-preserving verifier 分属两个问题。any-subset 分支在同一条件、顺序和准确提议/目标概率下使用 min-ratio/正差 residual 的目标语义清楚，不把独立 marginals 当联合分布。
3. 末层混合分支明确内层 exact 不等外层固定 law；主干重算、窗口和接受历史改变整体采样身份，CE 名称也没有自动变为 ELBO。
4. Correction 可重开 provisional tokens，但对外部输入的修复另需明确授权区域。FlashMesh 把共享顶点修正留在 proposal，未用更远偶合覆盖前缀失配；上下文去噪也没有从低自支持授予事实改写权。语义约束与原分布保持均未被“验证/修正”标签偷换。
5. hidden bridge 只负责中间表示 proposal，suffix/head 仍负责 recovery，未宣称独立 diffusion LM；后续显式 edit state 的 insertion/deletion/replacement 则有自身训练、版本/commit 与振荡风险。slot 顺序 look-ahead 搜索还与 target 验证分开，同源 confidence 不充真值。
6. Tree proposal 的 marginals 只给 node budget，target path 概率另算；事后选最佳 budget 不等线上 controller。小结把 breadth、accept/reject、mutable refinement 与 commit/rollback/KV compaction 分给不同 owner，机制边界闭合。

### L3775—3799：可完成性、约束权重与全局有效性

1. 从 AR parser state 到并行 masked provisional sequence，先解释局部合法为何不足，再要求至少一条合法补全；proposal 概率、grammar 可达性和最终 commit 分责。EPIC 的 regular 超集仅筛候选 batch，exact CFG 检查和失败回退未被省去；witness fallback 只保语法，不保原采样。
2. DConstrain 的 successor/固定候选图 max/sum-product 与真实 DLM joint 分开；Diffinity 则对独立 decoder marginals 的接受质量精确，而不是对高噪声下真实条件分布或最终 argmax 正确。soft guidance 与硬 admission 的差别、passing-population 评价和合法率反侧均保留。
3. DiffuRank 用唯一单 token identifier 定义 all-different，逐对接纳与一对一 assignment 是两条有效性路径；`−log P_ij` 最优化的是 slot-marginal surrogate 而非真实联合排列概率。最后回到 relevance、raw/final postprocess、N²/K 轮费用和 AR/确定性排序退路，未把 Hungarian 称为新生成范式。
4. 接缝处下一大节回到专用 head 的类型约束与统一接口成本；它讨论输出类型如何组织，未接管本节 target/grammar/runtime correctness owner。

## 证据边界与 QA

- 本次是连续正文的概念、前置、因果、机制融合、tradeoff/failure 和 owner 接缝复核；没有新增或修正论文/版本/benchmark 结论，因此未扩为旧论文逐篇再审，也没有声称重新核验正文全部 external links、公式原稿或实现。
- 写入本收据前，全章快照：`/private/tmp/books-sem-ch24-i-M1tZyy/ch24-before.md`；快照及当前章 SHA256 均为 `796be4509483b20c288954424c910a89fb3b1b84a1bad65a3c4d6d495c042655`，7796 行。
- 正文修改 0；最终以全章字节 `cmp` 核同快照，因而原文及所有 source-family/semantic-body-binding 标记保持。收据保存后实际完整读回，限定 `git diff --check` 验收；这些机械检查不替代上述语义复核。
- 不修改共享 State/todo/plan、Ch23/25、3592 之前已审正文或其他文件；不 stage、commit、push，不恢复 Research。
