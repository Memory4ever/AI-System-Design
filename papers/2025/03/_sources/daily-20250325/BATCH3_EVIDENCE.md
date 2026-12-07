# 03-25 第三批作者证据

Harvey 作者续审。[独立回执](INDEPENDENT.md#03-25-第三批九项与具名排除)已通过本批九项标准证据、非写入 Books 决定及 #129 具名排除，不签整日。以下是 [官方 New](DISCOVERY.md#1-原榜和主题入口) 的原交接，各条只读支持命题的 v1 必要段。原件文件名为完整 ID 加 `v1.html`，目录 `/private/tmp/codex-daily-20250325.SWJMR1`。未写共享 Books。

下文保留原证据交接时的 Books 判断。四个当时待定项的现正文对比和最新作者决定见 [Books 定点交接](BOOKS_HANDOFF.md#其余暂定项的实际-owner-比对)；不改变本批的独立范围。

## #142 3D Worlds

[2503.16611v1](https://arxiv.org/html/2503.16611v1#S3) §§3.1–3.3、4.2–4.3、5，Tables 2–3。SHA-256 `830e04120bb392ca71d325388acc2d324881a6916b04f2c5b65988b033bc7d51`。单图先扩全景（仅旋转），以重叠视图的 metric depth 建点云，再渲染新位置给 inpaint 并用 3DGS 重建；遮挡补全不是环境观测。Table 2 头列标 PSNR、正文同按 PSNR 解释但表注另称 MSE，不交换两个指标；forward-backward warp 对齐趋势只在该协议成立。§4.3 的视频基线另需估相机姿态/重建，各阶段成本不同；§5 明言超过约 2 m 更难、物体背面不可补。拟 2 + 2 + 1 = 5；仅报告，Ch25 把可重建视角和可推进动力学分开，图像质量不改变该边界。

## #159 iFlame

[2503.16653v1](https://arxiv.org/html/2503.16653v1#S3) §§3.3–3.5、5.1–5.5，Tables 1–3；SHA-256 `aabe6c7edf6bf0c83b86dc9a0e10ad59c744ae669ed273fb645dc453c3ac6db6`。mesh 的坐标/顶点/面分级，每个、每 3 个、每 9 个 token 更新对应层，并需要不同层状态缓冲；全/线性注意力交替，不从模型结构推出所有缓存都可丢。Table 2 的 batch 4、36000 token，full-attention→I+S+H 为 22.2→12.2 ms/token、6.6→0.8 GB KV；I+S 仍 24.3 ms/token，不能把联合收益归因于交替本身。Table 3 face accuracy 78.3→78.1%，纯线性 71.9%；另有训练峰值和时间，不能与推理资源相加。拟 2 + 2 + 2 = 6；暂缓，定点比较 Ch24 三维表示分级与 Ch22 混合状态，不把固定 mesh 序列推广为文本或动态拓扑。

## #232 DyWA

[2503.16806v1](https://arxiv.org/html/2503.16806v1#S3) §§3.2–3.6、4.1–4.3，Tables 1–4；SHA-256 `f721513a0a538d4f7b85b74295b0c3451caf46003574c7e33581d821eac9f0ea`。训练端看完整点云与物理参数的 teacher，用历史局部观测/动作估计可部署 dynamics 变量，再调制同一 state/action 预测模型；估计的是对任务有用条件，不签物理真值。Table 1 单视角、未知状态、未见对象 CORN(PN++) 49.4%→75.0%，已知多视角则 84.3→85.0%，反映条件依赖。Table 2 去 world model 或 FiLM 均有明显退步，不能只给一个模块全额归因。Table 3 真机 CORN with tracking 18/50，DyWA 34/50，10 对象每种五试，不宣称泛化保证或物理安全。估状态、历史、训练仿真和闭环重试全计。拟 2 + 2 + 2 = 6；暂缓，需与 Ch26 闭环 VLA 和 Ch25 部署观测/仿真特权条件分责定点比较。

## #297 TEMPO

[2503.16929v1](https://arxiv.org/html/2503.16929v1#S2) §§2.2–2.4、3.1–3.3，Tables 1、3–4；SHA-256 `c07c4ca532a8e879cc901e362e6db4101701ee63f795c6bd4afcda07e648e7e4`。对 drop/shuffle/reverse 构造不同难度的时序负例，另比较先 DPO 后 SFT 的阶段安排；二者不是同一因素，生成负例也不保证只改变时间语义。Table 1 的 Qwen2-VL-2B VideoMME overall 为原模型 55.2、SFT 54.6、TEMPO 55.1，非全面优于原模型；Table 3 Qwen2.5-VL-7B 的 MLVU 原 64.0→67.3，但 Vinoground 平均 31.3→27.5，Table 4 的 7B 生成数据迁移到 2B 也有退步。生成、分难度、两段训练和独立时序回归都付费。拟 2 + 2 + 2 = 6；仅报告，受控阶段与弱迁移，不把 pre-SFT 偏好当普适顺序。

## #380 NSVD

[2503.17101v1](https://arxiv.org/html/2503.17101v1) 的 Nested low-rank approximation、Eq.5–6、Tables 1–4 与 Other failure trials；SHA-256 `d33be31546972a96bb5e6f1c28b2c32472792ff0e7953380702e204596b0af37`。同总 rank 下先按校准 activation 度量取低秩主项，再用第二部分 rank 近似原权重残差，不把校准人群外的方向全部交给第一阶段；未证明任意 shift 或硬件速度。Table 1 的 10% 压缩 ASVD-I→NSVD-I，WikiText-2 PPL 7.07→7.08，CMRC 14.05→12.54，原未压缩 CMRC 为 5.77。Table 2 的 activation cosine 是校准覆盖代理；Table 4 的 NID 替代并非必好。分解/校准费用与实际两路低秩算子、布局和完整请求计费分开，式(6) FLOPs 相同不等实测时延。拟 2 + 2 + 2 = 6；暂缓，Ch49 要只比较“分配两个 rank 目标”而不重复激活感知低秩。

## #431 FactSelfCheck

[2503.17229v1](https://arxiv.org/html/2503.17229v1#S3) §§3.2–3.5、4.2、5.1–5.3、Limitations/App.B，Tables 1–4；SHA-256 `7a91b8b01c0cad760c857046f776ce8cdaa93c1b68bf6bbdd56d03e6c1e6fda9`。抽原回答的事实三元组，以重复生成文本或其图对同一事实打分；事实粒度便于指定纠错目标，不把多样本一致当真值。WikiBio 的句级/段级人工标签不直接标三元组，Table 1 的句级 AUC-PR 92.45 低于 SelfCheckGPT Prompt 93.60。Table 4 的 fact-level 93.41 vs 86.18 来自 5488 条模型按外部百科作支持标注的代理，不能冒人工；Table 3 GPT-4o 纠错的 factual 比例 0.23→0.31 是约相对 +35%，不是检测准确率 +35 pp。多次生成、抽事实、语义匹配、额外 judge 与失败回退另计。拟 2 + 2 + 2 = 6；仅报告，Ch66/80 本已区分指标粒度、自评与独立证据。

## #471 Reward Features

[2503.17338v1](https://arxiv.org/html/2503.17338v1#S4) §§4.1–4.2、5.1–5.2、7；SHA-256 `a5975185b8541c3826f5ef6173c8fadc6c208e1f66838c81a6a2eb81b445952b`。联合学共享 reward feature 与已见 rater 的线性系数；新用户只用反馈适配系数，需个体标签和共享基底可辨方向。§5.1 用 GPT-4 产生的 UltraFeedback 属性构造合成 raters，§5.2 也用现成 reward models 模拟评分者；多样性高才较能拉开，与普遍真实个体拟合同义不成立。数据制备、支持样本、拟合和分群回归均成本。拟 2 + 2 + 2 = 6；建议已有覆盖，[TRAIN-RLHF Ch31 的共享 basis 与少样本系数](../../../../../books/part-04-training-system/31-rlhf.md#reward-basisjury-与时间权重是三种不同状态)已承载分责与身份。邻段引用同家族更晚材料的 block sampling 上界，不回填到本 v1；只把此 v1 的代理实验留报。

## #479 OpenVLThinker

[2503.17352v1](https://arxiv.org/html/2503.17352v1#S4) §§4.1–4.4、Appendix A，Tables 1–4；SHA-256 `a4e687b611e66b8cf0ab3357fb799074021f8494a6f5f01703f7a895a8d1f3b6`。先用 caption 代图喂文本 R1、从多条中选答案可验的 trace 做种子 SFT；再用真的图像做 GRPO，所得视觉模型生成下一轮 SFT trace，数据与 checkpoint 都变。Table 3 MathVista 原 68.5，未筛 SFT 48.4、过滤后 62.5，不能说初始 SFT 保能力；Table 1 末版 70.2，高于原，但 MathVision full 25.3 仍低于表中 GPT-4o 30.4；这些跨模型参照不作同预算。单轮 caption 反馈提升有限，最终答对不认证中间 trace 忠实。拟 2 + 2 + 2 = 6；暂缓，Ch29 已分 trace/真值，进一步只比 caption 作为早期监督与直接视觉 rollout 的阶段转接。

## #485 PANEL

[2503.17363v1](https://arxiv.org/html/2503.17363v1#S2) §§2.1–2.2、3.2–3.4、Limitations，Tables 1–2、Fig.3；SHA-256 `35764bbf1370403fc23a75b2245bbcf75c284b850bc7cc5846c57cc99f507d1b`。步级提出多条候选、生成自然语言 critique，再用该内容作选择输入，比只用标量多一条可读但不保证可靠的信息路径。Table 1 8B AIME all 的 step scalar 与 PANEL 都 4.4，均低于 solution-level + NL 的 8.9；70B GPQA all 的 step scalar 51.5、PANEL 54.5，非跨配置全胜。Table 2 外部 70B critique 并非所有层粒度或任务都更好。Fig.3 的 pass@k 是产生 k 个尝试，不把候选、critique、打分及生成长度统称 matched compute。拟 2 + 2 + 2 = 6；仅报告，未改变 Ch79/80 将提案、成本与独立 verifier 分责的结论。

## 代表排除：#129 World Knowledge from AI Image Generation

[2503.16579v1](https://arxiv.org/html/2503.16579v1#S4) §§3.1、4.1–4.2、5；SHA-256 `7e670b910f38f18ba39c5c5e36440d462219adf8f80837fbaeccbfb362359fcf`。两种仿真/示意案例说明生成目标图像可作候选空间布置，再靠已知场景量与检测映回任务。没有可归因的控制机制比较或匹配预算的闭环概率，未证明目标图转真实动作的必要条件；只作概念验证，不新增候选、不评分。与 #232 的真实闭环对照和 #142 的三维表示机制两种理由分开。
