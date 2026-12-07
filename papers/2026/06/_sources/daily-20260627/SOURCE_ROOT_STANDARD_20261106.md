# Jun27：两项扩散缓存的标准必要审阅

独立非Report作者：root。访问2026-11-06；只处理本日已通过准入/日期门的26769与26778，均保2+2+2=6。原始精确HTML已实际取得并保存为 `ROOT_BODY_2606.<ID>v1_20261106.html`，不是只看摘要。标准审阅到关键机制、评价和直接反侧为止，未核代码、复现、全部附录/引用或图像像素；Books由唯一writer比较实际owner后决定，不预设整合。

## [ResilPhase](https://arxiv.org/html/2606.26769v1)

实际读§3.1–3.6、§4主对照/消融、§5及补充A.1/A.2硬件与配置说明。原来按层预测feature；本分支改为预测端到端输出与当前输入之差，在anchor full-forward，跳步用历史差额的barycentric外推并加回当前输入；time坐标可选Chebyshev或tanh balanced映射。其差额不是“真实ODE积分已经精确完成”。同节点下Lagrange/有限差分写法的区别不自动消除样本噪声；映射后节点乘积变小也不单独证明完整误差变小，函数导数、外推范围、节点/分母条件仍必要。单个macro误差的代数等式不证明网络深度/跨步误差已被普遍消除。

评价是作者50-step FLUX.1-dev、SDXL、HunyuanVideo、DiT-XL/2任务及所选skip/order，非原分布等价。DrawBench200、视频946prompt、ImageNet FID-50k；A.1称视频VBench用4张A100、其余单A100，A.2称至少3seed/视频5seed；未披露的precision、分辨率/长度、batch/并发/SLO不补造。FlashAttention除ToCa外启用，故不是所有baseline同kernel。主要对照和Table4支持这些任务下的速度/保真取舍，不能由经验适配度或作者“严格降低误差”措辞授全轨迹稳定证书。各metric有取舍，不能写各项全面支配。保留full anchor、历史张量/weights、映射/外推、误差回归与回退费用；只有缓存对象少了，不是无状态或零内存。可形成缓存“预测什么/在哪个坐标系”的有限替代分支；实际owner是否已有覆盖由writer核，不能仅因新名称补一段。

## [LearniBridge](https://arxiv.org/html/2606.26778v1)

实际读§3核心式5–14及训练/推理、§4关键评价、§5全部三类消融、§6结论。full trajectories制备最后block输入/跳过步的完整输出监督，冻结base、训练该末block线性层LoRA；推理周期full-forward，其余步复用anchor末block输入，再执行带adapter的末block，并非把整个目标步输出无损重用。3–5prompt是校准样本量，不是总制备/训练成本。

100prompt的谱衰减/组间小subspace角是有限人口观察；近似低有效秩不等于精确低秩，pseudoinverse可放大小奇异值，式11的严格rank资格不能由“衰减”单独推出，更不证明所有prompt/层/新sampler不变。Table5以5prompt后多指标趋平为局部证据；不同prompt长度、rank和模块消融都改变结果，支持继续做人口/配置回归而非普适3–5条足够。

硬件为Ascend910B，FLUX DrawBench200及两个视频模型/VBench946prompt各5样本。主表和正文/摘要速度措辞不同（如FLUX表1最激进档6.17×而正文5.87×、Hunyuan表2末档6.15×而正文5.75×），保原字段冲突，不选宣传值外推；本轮不采用速度headline。视频指标低于完整baseline且不同metric并非全面占优。precision、分辨率/帧长、batch/并发/SLO、校准训练时长与独立模型seed不确定性未给完整可比条件；不能与26769的A100协议直接比快慢。可能采用的长期差额只是把“历史预测”换为“校准过的末block重执行”，并绑定checkpoint/条件/skip schedule的质量回归；此绑定是系统推断，非本文已实现服务身份协议。完整轨迹、训练、adapter存储/执行、缓存、换配置重校准及回退全费，适用人口外保full compute/更小skip。

以上两项的标准必要已足。若writer确认真实长期缺口，可仅深入上述采用命题；未请求全证明/旧版diff/代码/新实验，不因6分或想写Books默认升级全篇审阅。

## 实际采用核回

root随后读取Books三份写作/项目合同、Ch23/25开篇交接，以及Ch24完整cache base、双层修正/PoST、EMA趋势、低秩/频率分支。现有论证没有上述具体预测对象或末block校准consumer，唯一 `MULTIMODAL-GENERATIVE-PARADIGMS` 承载合理。对采用命题的核验已包括实际构造、数学资格/直接反侧及相邻机制比较，不要求为6分再读全附录。26769深入域仅output-input代数与phase/error资格，26778仅末block监督/执行与rank/prompt及表文资格；其余未采用的全理论/生产优势不扩审。

writer保存后root从磁盘实际读回Ch24两整段/唯一SF marker、24870完整前肩与26244/PoST完整后肩、两本人注及其邻注；拟稿与实文一致，旧机制未覆盖或删除。Report两同ID日期/6分未变，§4两完整采用段与本笔记、实际Ch24位置一致，原表文/理论反侧未遗漏。上述范围通过实际Books写后与Report采用复核；新采用计数由唯一writer维护，不授全日DAY/FINAL。限定三文件 `git diff --check` 已通过，未stage/commit/push。
