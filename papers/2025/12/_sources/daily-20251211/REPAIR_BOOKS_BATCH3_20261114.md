# Two exact Ch24 delta proposals for same-sole PRE

Not SAVE/POST. Old candidate necessary evidence passed R14/R22. Current owner/adjacent context read now: ROADMAP Ch23/24/25, PROJECT_CONTEXT, LEARNING_PHILOSOPHY, WRITING_GUIDE; Ch23 opening representation contract, Ch24 ShowMe/neighboring frame-condition body and Output Decoder complete opening/next decoder branch, Ch25 observed/belief/imagined and action-transition handoff. No entire-chapter lock or third approver. After complete PRE, writer must reread onsite anchors/no samegapcollision, exactSAVE/fullselfread, then SAME sole actualPOST.

## I. GeoDiffMM08325, MULTIMODAL-GENERATIVE-PARADIGMS

Existing specific argument: Ch24 ShowMe paragraph begins `帧内与跨帧模块还可按训练任务分阶段启用` and ends SF2511.17839. It separates spatial editing low-noise depth/edge from temporal high-noise flow-magnitude distribution, with model-proxy/freeze/fullcost limits. Neighboring DGAF-VSR preserves warped noisefree estimates, frame direction and codec scale. Neither explains a deliberately clean synthetic MOTION field versus background perturbation as two training roles before magnification, followed by a separately trained RGB synthesis consumer. New delta is that signal/noise provenance distinction, not a new photon-noise identifiability guarantee or proof that actual captured micromotion was recovered.

Exact insertion: after entire ShowMe paragraph/source marker, before paragraph beginning `另一条流式视频分支不将所有历史立即压入同一 recurrent memory`. Two paragraphs:

弱运动还会遇到另一重压力：如果估计器把背景扰动也当作运动，后续放大器会一起放大它，单纯增加时序一致性约束不能说明保住的是信号还是噪声。一条受限替代先用形状、mask和方向构造可控的干净flow，再加入单独生成的背景扰动，并与真实视频的估计flow交替训练；条件扩散先产生放大后的flow，另一生成阶段才将它变成RGB视频。[GeoDiffMM的有限分支](https://arxiv.org/html/2512.08325v1#S3)因此把运动目标、输入扰动与画面合成分成不同消费者，而不是让同一个像素重建loss同时解释三者。合成标签只在其构造范围内有干净运动身份，真实视频flow仍含估计误差；频谱条件也不能从数学上保证真实运动与传感噪声可分。

这一分工换来可控的训练压力，却另付合成、flow估计、两阶段训练和完整扩散/渲染成本。十段合成视频与十二种真实场景中的SSIM/LPIPS和无参考画质指标不能合成真实微运动精度；局部消融改善很小，遮挡、深度变化和大运动仍会破坏条件。较小denoiser FLOPs也不代表含估计器与合成器的全链更快。应保存干净目标与扰动的制备身份、真实flow来源、放大系数、两阶段checkpoint和全部采样预算；运动支持或最终保真不足时，保原视频、较小放大、直接flow/传统放大及独立运动量测，不让更清晰的画面自证恢复了不可见的真实运动。<!-- source-family:SF-2025-ARXIV-2512-08325 -->

Exact end Review note (only in final global Review notes):

- `SF-2025-ARXIV-2512-08325` — Daily2025-12-11补Dec10；2+1+2=5，exact-v1 §3/4.1–4.3/5/C1标准必要，soleR14。仅合成干净flow/独立背景扰动与真实估计flow交替→放大flow→RGB双消费者差额；保10合成/12真实、指标人口不同、微小消融收益/遮挡大运动与完整估计/采样/合成费用，不采真实微运动可识别、光子噪声分离或净加速；未核代码/运行复现。PRE/SAVE/POST由实际对应记录另核，不预填完成。

## J. Visionary08478, MULTIMODAL-GENERATIVE-PARADIGMS

Existing specific argument: Output Decoder opening versions latent producer and latent-to-pixel decoder together, then temporal-aligned 2D skips at lastupsampling blocks. It does not express a generator PROGRAM taking camera/time/pose and yielding typed packed Gaussian parameters to a reusable render runtime; no existingGaussianGenerator/WebGPU/ONNX body found in narrowkeywordroute. That searchabsence alone is not coverageproof: actual opening/adjacent argument read confirms current interface is latent-to-media transform, not executable primitiveproducer/renderer separation. Ch23 owns observation representation identity; Ch25 explicitly denies that time-indexed plausiblevideo already supplies action-conditioned transition. Proposed delta stays in Ch24 output-artifact boundary.

Exact insertion: after first paragraph under `### Output Decoder 是独立的版本化 Generation Artifact` ending `只有最终媒体通过质量和格式 gate 后才算 committed output。`, before `Decoder 的条件接口还须保留时间对应。`. Two paragraphs:

输出artifact也可以不是一份待解码latent，而是一段按条件生成可渲染primitive的程序。固定场景或形变序列若都要求专用渲染器，就把模型替换、资产交付与设备适配耦合在一起；替代分支让生成器读取camera、time或pose，输出带类型和布局约定的Gaussian参数，再由独立运行时完成缓冲管理、排序、深度合成与可选后处理。[Visionary的受限接口](https://arxiv.org/html/2512.08478v1#S3)用ONNX生成器连接WebGPU渲染，将神经producer与renderer分开，却没有让primitive成为真实几何或可控环境状态。时间或pose只是本次资产生成条件，不自动等于外部action下的状态转移。

这种交付必须同时绑定输入坐标与时间单位、输出字段/packing/精度、生成器版本、渲染与排序规则及后处理；只保存权重或一个可打开的页面不足以重现最终输出。静态render的局部capture/replay速度不能替代动态生成器、上传/驻留、排序、后处理与整帧交付的总成本，多avatar和较重动态资产仍可能达不到实时。中心深度排序也不证明全部透明交叠精确正确，浏览器内存、后端算子和数据布局仍可能不兼容。接口或质量预算失配时，保原生renderer、预烘焙资产或更小场景并独立验最终画面，不由统一程序接口和单帧microbenchmark签发任意资产的生产SLO。<!-- source-family:SF-2025-ARXIV-2512-08478 -->

Exact end Review note:

- `SF-2025-ARXIV-2512-08478` — Daily2025-12-11补Dec10；2+2+2=6，exact-v1 §3/4.1/4.2/4.5/4.6/5标准必要，soleR22。仅GaussianGenerator(camera/time/pose)→typed packed参数→独立WebGPU renderer/后处理契约差额；保FP16字段与后处理分责、4090同资产代表帧PIX replay非p99、动态/10avatar反侧及全生成/驻留/排序费用，不授物理transition、全部透明排序精确或生产实时；未核浏览器demo/代码或复现。PRE/SAVE/POST不预填。
