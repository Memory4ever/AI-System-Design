# Five complete Ch23 proposals for same-sole PRE

Not SAVE/POST. R50/R51 confirmed exact gaps; necessary original domains valid and unchanged, now reused for these adopted interface differences, not universal empirical guarantees. Writer actually read currentCh23 63–75/123–143/800–816/1234–1254 full arguments; Ch24/25 representation/generation/action handoff and background/writing context valid reused. All five uniqueowner MULTIMODAL-REPRESENTATION. Same sole completePRE required; then onsite no samegap/SAVE/fullselfread/samePOST. No wholechapterlock.

## O. 08406 SAM-Body4D

Insert after complete ViTA-Seg paragraph ending marker SF-2025-ARXIV-2512-09510, before `少量有标签support固定后`.

跨帧人体表示还须让对象身份成为下游的输入，而不只逐帧补出完整mask：先形成per-person masklet，将同一人的片段补齐为可批处理序列，再交人体重建器，并以首次可见时的shape/scale和后续平滑维持轨迹。[SAM-Body4D的受限分支](https://arxiv.org/html/2512.08406v1#S4)在遮挡较重时另调用生成补全；这些像素属于生成假设，不是新观测，masklet身份错配也会让后级持续拟合错误人物。应同时保存原帧/可见mask、人物ID、padding、生成区域及人体模型的坐标/尺度来源，而不把一条平滑轨迹认证为真实隐藏人体。

原评价主要给定性稳定性例子，未建立定量HMR真值收益；约2x局部计时明确排除遮挡refiner，不能代表启用全部补全后的总速。分割、生成、每人重建与平滑、全部驻留和独立身份/几何检查均付费，遮挡时长及人数还会增大预算。身份、补位或轨迹质量失配时，保可见区域、独立人物片段、原重建器与Unknown/重观察，不由training-free或更完整轮廓批准隐藏解剖真值和行动安全。<!-- source-family:SF-2025-ARXIV-2512-08406 -->

Own note:

- `SF-2025-ARXIV-2512-08406` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1 §4–6必要有效复用/soleR16/R50；仅masklet身份→per-person padded HMR/first-visible shape-scale/生成补位消费者gap深入。保定性HMR、2x排refiner和全费，不采隐藏人体真值/物理安全；未核代码/复现。PRE/SAVE/POST依实际。

## P. 08410 OneClip-RAG

Insert after standalone SF-2025-ARXIV-2510-02262 marker, before `预算也可以作为独立读出学习`.

检索片段还可以让同一query–frame评分承担两份读出：先由局部峰值向邻帧扩展连续边界，再对形成的clip做maxpool排序，选择交给冻结的视频问答消费者。[OneClip-RAG的受限分支](https://arxiv.org/html/2512.08410v1#S3)先用跨视频、再用同视频负例训练匹配器，改变的是全局区分与局部细节的支持，而非保证高峰附近已包含全部答案。局部连续性有利的题目与需要整片覆盖的题目须分验；更多top clips也不必更好。边界端点式尚未唯一闭合时，不补造可执行扩张规则。

共享评分省去另训一套clip排序接口，却不免全视频加载与候选编码；原表中这两项可远大于分段和检索，约0.67秒不代表完整请求。原视频时间ID、query、评分器/负例人口、边界与maxpool/选取预算须共同保存，并计全部I/O、特征、检索、视觉语言前向及质量回归。短事件、整体覆盖或净费用失配时，保均匀/更密观察、原视频回读和独立支持检查，不由局部相关与连续clip批准长视频无遗漏或服务SLO。<!-- source-family:SF-2025-ARXIV-2512-08410 -->

Own note:

- `SF-2025-ARXIV-2512-08410` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1 §3–6必要/soleR16/R50有效复用；仅共享score→连续边界/maxpool检索与跨视频→同视频负例gap深入。保Eq5端点、整体任务负侧与全部加载/encoder/MLLM费用，不采0.67秒全链；未核代码/复现。PRE/SAVE/POST依实际。

## Q. 08498 multi-camera GS

Insert after complete synchronous-group paragraph inline marker SF-2026-ARXIV-2605-21131, before `已有几何主干也可按当前确实可得的辅助观测选择注入分支`.

同步视图若来自刚性rig，还能给重建增加共享相对外参约束，而不只是形成可双向读取的组：先以中心相机的少量帧初始化，再建立camera-specific对应并联合bundle adjustment，最后按深度一致性合并Gaussian。[受限多相机重建分支](https://arxiv.org/html/2512.08498v1#S3)依赖同步、视野重叠与rig关系；这些支持不能由网络输出自行认证，也不自动恢复绝对米制尺度。Rig/camera/frame身份、相对变换、初始几何与合并规则须配对保存，分别验对应、pose和最终新视图。

重建调度器中的DFT系数范数之和没有平方，也无显式高频选带，不能借Parseval把它解释成总能量或真实细节真值。有限场景的单相机计时不等整场景拟合，某些完整重建还慢于对照，动态对象少的协议也不覆盖任意运动。全部捕获/标定、初始化、对应、BA、优化/渲染和合并均付费；同步、几何或预算失配时，保可信标定、独立相机/原重建和较窄静态场景，不由多相机或局部较低内存批准普遍实时与物理安全。<!-- source-family:SF-2025-ARXIV-2512-08498 -->

Own note:

- `SF-2025-ARXIV-2512-08498` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1 §3–6必要/soleR22/R50有效复用；仅rig相对几何→camera-specific对应/BA→depth merge消费者gap深入。Eq10/11为norm之和非平方，禁Parseval；保同步重叠/scale gauge、整场景负侧和全费，未核实现/复现。PRE/SAVE/POST依实际。

## R. 08511 SubagentVL

Insert after full P2R paragraph inline marker SF-2026-ARXIV-2607-01191, before `另一条分支在部署时仍回读区域`.

视觉子任务也可以隔离在独立上下文中，再只把文字结果交回主轨迹：主模型提出crop请求，同一份权重在只读该区域的subcontext中回答，主context不直接接收这次crop的视觉tokens。[SubagentVL的受限分支](https://arxiv.org/html/2512.08511v1#S4)把输入支持与返回内容分开，训练还对主轨迹中的observation/subanswer tokens遮去loss；这不等子调用免费、从未计算梯度或共享权重以后不会互相影响。主问题、原图/crop坐标、各subcontext、文字返回及loss边界须共同保存。

奖励中要求工具在最终回答前出现，可堵住所见“答后补工具”取分漏洞，却不证明先调用就因果grounded，也不保证文字保留全部区域细节。不同训练数据、rollout和judge预算不能全部归因语言接口，长分辨率与部分任务亦有反退。全部裁图/视觉编码、子调用、共享训练/评分和最终答案回归均付费；区域支持、压缩或净质量失配时，保原图直接阅读、可信crop与独立视觉核验，不由更整齐工具序列批准充分证据和免费视觉搜索。<!-- source-family:SF-2025-ARXIV-2512-08511 -->

Own note:

- `SF-2025-ARXIV-2512-08511` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1 §4–6必要/soleR23/R25/R51有效复用；仅共享权重/隔离crop context→文字subanswer/主轨迹loss mask差额深入，保order-reward漏洞与8K/FCP反侧、全subcall/judge/训练费，不授因果grounding；未核实现/复现。PRE/SAVE/POST依实际。

## S. 08529 MVP

Insert after standalone ZoomClick SF-2025-ARXIV-2512-05941 marker, before `空间attention还可以被明确交给一个定位head`.

多视图也可以不继续串行缩小同一crop，而先由attention提出若干视图，将各次预测映回同一原图坐标，再以多数cluster给出最终位置。[MVP的受限分支](https://arxiv.org/html/2512.08529v1#S3)用边框扰动下的预测变化诊断读出不稳，不证明模型已有正确“内在意图”。原文称K-means但伪码是带阈值和移动中心的greedy聚类，次序与相关错误仍可能影响多数结果；统一坐标是消费前提，未核逆resize/crop算术不能冒已验证实现。

局部attention视图/聚类对照支持静态定位收益，不等完整交互任务完成；增加视图收益会饱和，不同benchmark差额也很不同。须保原截图、view选择/层位、全部坐标变换、聚类阈值和次序，计每次前向、编码、attention收集与聚合，独立验最终坐标。目标截断、共同误判或净预算失配时，保原全图、已验较少视图/高分辨率与独立定位检查，不由多数一致批准动作授权、任意窗口鲁棒和通用点击成功。<!-- source-family:SF-2025-ARXIV-2512-08529 -->

Own note:

- `SF-2025-ARXIV-2512-08529` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1 §3–5必要/soleR24/R25/R51有效复用；仅attention多views→共同原坐标→greedy多数cluster差额深入。保border反例、聚类次序/相关错、逆映射未核与全view费，静态grounding非任务/授权；未核代码/复现。PRE/SAVE/POST依实际。
