# 2023-12-23 七项视觉、语音确版复核

复核：批次协调者（非日报作者）。用[作者原榜与日期归属](SCREENING.md#生成与稀疏模态的具名补判)，未换日期、未重扫名单。独立重读七项最小证据，另从固定公开 SHA 实取 Paint3D 和 NPCD 的旧 README；沿用作者对公开事件时钟的原始回执，不另宣称重建全部 Git 公告。

| 原榜 | 独立可用范围与 Books 决定 |
| --- | --- |
| #106 LLM-ST | [v1 §2.4/T6–7](https://arxiv.org/html/2312.13585v1#S2.SS4)，模型产生时间 token 推进 30 秒窗口，舍弃前缀，可附旧文本；长视频相对商用比较 37.6<41.0 BLEU 而 82.8>81.8 COMET，F1 86.52 vs 80.71 是 Whisper 时间定位对照，不能混用。35 个平均约两分钟的视频片段、英中受测，未测跨切片误差的生产可控性、成本或无限上下文。仅报告，Ch23。 |
| #140 DreamTuner | [v1 §3/§4/T1/§4.4](https://arxiv.org/html/2312.13691v1#S4)分紧凑主体信号与参考细节注意；同单张参考的 CLIP-T .281 不及 MasaCtrl .296，CLIP-I .767 不及 DreamBooth .788。附录的主体编码器训练与每主体 800–1,200 次再适配不是同一费用；可插拔不等不用训练。局部定性失败包括权重过大丢编辑性。仅报告，Ch24。 |
| #166 Align Your Gaussians | [v1 §3–4/App. E–F/C.9](https://arxiv.org/html/2312.13763v1)不同 teacher 约束单视角、动态、多视角，仍需拟合实际场景表示。App. E 明示人评只看运动前景，App. F 在 300 固定 prompt 的 4D-stage R-Precision 81.7 对 MAV3D 83.7 不是时间一致性指标。项目页 curation/加训不替论文的主对照；不作为物理真实或环境反馈保证。仅报告，Ch24。 |
| #219 Paint3D | [窗前固定 README](https://raw.githubusercontent.com/OpenTexture/Paint3D/9adbb85e3b4eab0793fd75f30c4a77a8623a1e87/README.md)已完整说 depth-aware 多视图融合、UV inpainting/UVHD，没有量化表。只收 [v1 §4.2/T1](https://arxiv.org/html/2312.13913v1#S4.SS2)比较差额：同文 Text2Tex 38.93/7.94 对 27.28/4.81（FID/KID×10^-3）；60 个网格、30 人对质量与 prompt 评分不认定真实材质或光照，图像条件 T2 不合并。还需多视角采样、两 UV 模型及部署成本，无原法再首发，不改 Ch24。 |
| #273 LiDAR-LLM | [v1 §3/§4.4/§4.6](https://arxiv.org/html/2312.14074v1#S4.SS6)六视向编码的 BEV 跨模态桥，三组训练；T4 的 11.37/15.41/19.26 是描述消融，不等定位。T2 Car BEV mIoU 14.3 无同表基线，附录 T7 有不同 Car 值且未获一致评测身份，勿把两表并为一个数字。以构造语料与 nuScenes 阶段任务限制，不批准控制安全。仅报告，Ch23。 |
| #276 HD-Painter | [v1 §3–4/T2](https://arxiv.org/html/2312.14091v1#S4)用提示改局部注意与采样权重，超分是后一阶段。10,000 MSCOCO 2017 triplets 下 RASG 单用/组合 Acc 62.0/61.4、CLIP 25.85/26.34，两尺反向；细层 attention 增成本却未获收益。保作者对代码时钟的限制，不将 Git 作者时间当首公开，不断言未编辑区的逐像素保真。仅报告，Ch24。 |
| #281 NPCD | [窗前固定 README](https://raw.githubusercontent.com/lmb-freiburg/neural-point-cloud-diffusion/8b18aee2b308b77cc29efde1a9f53a4c266e6119/README.md)只有题名及占位；[v1 §3–4/Fig. 3/T1–2](https://arxiv.org/html/2312.14124v1#S4)的固定坐标换附着属性限制比标题真正新增。T2 SRN Cars SSDNeRF 11.08 对 NPCD 28.38 是无条件 FID、不是同解耦要求；Fig.3 只是可控演示，支撑范围不扩到真几何。Point-NeRF、联合扩散及渲染费用尚在。仅报告，Ch24。 |

均无需 Books 写入或扩大阅读；只复核这些具名候选，不替整日 §6。
