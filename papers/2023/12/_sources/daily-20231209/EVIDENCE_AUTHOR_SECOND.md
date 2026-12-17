# 2023-12-09 Daily：第二轮作者证据

依据[非作者准入](CALIBRATION_SECOND.md)和 [2023-12-08 BJT 原榜](https://web.archive.org/web/20231208044849id_/https://arxiv.org/list/cs/new)。以下按确版审阅，不构成独立证据签收、Books 写前或整日验收。未核实现运行或复现。

## 多模态条件与评价

- **#25 [MoPE v1](https://arxiv.org/pdf/2312.03734v1)**：§3、Fig.2，冻结两个 encoder，通用 static prompt 与上游模态映射分别注入；用模态摘要混合一组动态 expert prompts，专家是在计算图叶端的 prompt 参数，不是替另一编码器执行整套 MoE。Table 2 中 static+dynamic 在 SNLI-VE 为 71.81%，再加 mapped 为 73.85%；Table 3 dense/sparse 为 73.85/73.00。输入模态移位、路由集中和参数量不代表完整运行成本；作者只给参数和受测分数，不证线速或长期泛化。仅报告，已有参数高效适配与路由分责。
- **#54 [DreamInpainter v1](https://arxiv.org/pdf/2312.03771v1)**：§3–4，取参考对象的局部 token 再选择要保的身份信息；训练另用解耦正则把参考和文字的目标分开，不把粘贴同一姿态当身份保真。COCOEE Table 3 中 baseline→加选择→再加正则：R-FID 17.34→10.33→10.68、F-CLIP 75.02→74.62→76.17，有一项下降再恢复，不能说两模块逐项叠加必然更优。选择 token 数和 reference 质量仍影响复制/背景；近义要求可回原编辑并分别复核身份与文本。仅报告。
- **#188 [VRPTEST v1](https://arxiv.org/pdf/2312.04087v1)**：§2/§3.1 同任务题干改颜色/框/字号/指代位置等表面形式，检查答案变化；Table 2 的 2,275 是题目人口（174 张不同原图、2,088 个变体），不是 2,275 张独立图。Table 3 的 GPT-4V Web 与 API 可用条件和列不同，横比不得补不可用值；关注等价问题内的变化，答案抽取/拒答处理的代理不是完整质量。仅报告。
- **#273 [Prompt Highlighter v1](https://arxiv.org/pdf/2312.04302v1)**：§3 Eq.6 比较包含/减弱高亮 span 两支条件预测，并另试 attention activation。Table 3 的 MMBench dev 从 67.7 到仅指导 68.5、仅 attention 69.5、两者 69.7；与 MME 的改善不混作统一百分比。每步两支预测和相应状态不是零费用，固定高亮信号说明用户优先项，不授输出可靠、可控或跨模型必然有效。仅报告。

## 扩散状态、时间和支撑条件

- **#55 [DiffusionAtlas v1](https://arxiv.org/pdf/2312.03772v1)**：§3.2–3.3，编辑共享前景/背景 atlas 可让不同帧消费同一纹理，但形状变化会破坏原 UV 对应；后段另基于原 UV 结构和扩散信号优化映射。Fig.7 是去掉微调/映射优化的局部画面对比，Table 1 的 CLIP 只平均 4 个编辑视频（本法 30.22、Text2LIVE 31.23），与人评两两口径不同。保映射漂移、遮挡与形状失败；不将样图当严格跨帧一致。仅报告。
- **#71 [AnimateZero v1](https://export.arxiv.org/pdf/2312.03793v1)**：确版 HTML 误返回回复模板，改取 49,424,678 B 的同版 PDF，首页题名/作者与当榜一致。§3.3–3.4 先复用图像去噪过程的首帧 latent/KV 控制外观，再局部化 temporal attention 并纠正位置以调节多帧承接；首帧一致不是整段一致，也不等 AVID 重叠融合。Table 1 相对 AnimateDiff，域相似 0.8081→0.8671、风格距离 0.3809→0.1666，但用于时间一致代理的 Warping Error 从 0.6719 到 0.6562，幅度小；Fig.6/消融仅部分组件和选定例。共享一个首帧可能抑制大运动，且每步仍付 temporal 窗与状态读取；不保实时或长片无漂移。仅报告。
- **#85 [AVID v1](https://arxiv.org/pdf/2312.03816v1)**：§3.4 每步在重叠窗口估计噪声并合并共享帧；全局中帧特征用于跨块身份引导，不等任意长上下文完整互读。§4.2 的公平 16 帧比较明确排除了 zero-shot 长视频路径；§4.3/Fig.8–9 的所选长视频消融对比独立片段身份变化和桥接，不能用 16 帧分数给长序列签同质量。中帧遮挡、主体更换及重叠计算须另计；不合时划短片或降低引导。仅报告，待独核与 RAVE 去重的局部证据。
- **#312 [Smooth Diffusion v1](https://arxiv.org/pdf/2312.04410v1)**：§3–4 正则限制相近初态在单去噪步的输出变化比例，把噪声路径上的训练约束与部署读出分开；Table 1 的 ISTD 是 500 COCO prompt 的相邻插值图像 L2 波动均值，38.63→16.54，FID 12.70→12.10 是另一项分布指标。§4 / 消融中加大权重可反升 FID；插值变化更均匀不保证语义线性、质量单调或全局可逆。只保受测权重与任务，保零正则或原主干。仅报告。
- **#353 [RAVE v1](https://arxiv.org/pdf/2312.04524v1)**：§3、Fig.4 把若干帧合成网格，仅固定组会使远处组的颜色/款式漂移；每次去噪随机交换 latent 与对应条件的分组，再按帧归位。不是 AVID 的重叠窗口多估计或中帧 identity anchor。Table 1 是作者 8/36/90 帧的 10/15/6 个视频、共 186 组编辑，分 CLIP-F、WarpSSIM、CLIP-T、Qedit；长视频端仍受显存、所有分组求值与极端形状变化的细节闪烁限制。[作者仓](https://github.com/RehgLab/RAVE)只标月份，[查至本窗右界的 API](https://api.github.com/repos/RehgLab/RAVE/commits?until=2023-12-08T16:00:00Z&per_page=100)实返 403 限流；当前项目页不作早期正文发布钟。只取本 v1 证据，不重计代码 release，不称首份全球正文。仅报告。
- **#375 [GenTron v1](https://arxiv.org/pdf/2312.04557v1)**：§3.2 / Fig.2、Table 2 固定 XL/2 和一处相同 text encoder，比较全局 adaLN 与保 time/pooled 适配的 token-level cross-attention；后续 encoder 变化、重新缩放 0.9B→3B 不归因到这个改动。T2V 的零初始化 temporal layer 和训练中的 motion-free mask 属另一机制；Fig.8 在数据、迭代与 T2I 起点匹配时仅给示例。Fig.7 的视觉与文字赢/输/平三分量分开（视觉 51.1/29.1/19.8%，文字 42.3/14.8/42.9%），不能拼成统一百分比或 T2V 评分。仅报告。

## 系统、训练和语音

- **#260 [Proxima v1](https://arxiv.org/pdf/2312.04257v1)**：§III–IV 对 graph ANNS 的 PQ 距离、实际候选重排和停止分开，3D NAND 以重新映射和少量 hot vertices 副本减少访问；动态列表/提前停仍可能损召回，按 recall 曲线比较而不是一个最高倍率。§V 的 C++ 比较基于 DiskANN，专用硬件由作者 simulator（3D-FPIM 和 96 层 NAND 参数）估算，而 GPU/CPU 基线另在既有设备测试。Fig.17 的存储误差冲击不同数据集不同，容量、重排 I/O、索引更新时间和实际热度需要独立预算。场景不匹配保精排/CPU-GPU 索引；仅报告，不用仿真给生产 RAG 签收益。
- **Cross #387 [FdeHBO v1](https://export.arxiv.org/pdf/2312.03807v1)**：§2.1–2.3 用仅一阶的投影辅助有限差分估 Hessian/Jacobian-vector product，并用动量更新逐步校正。§3 Theorem 1/Corollary 1 用光滑、下层强凸、随机估计方差等条件，在每步常数样本下给 $\widetilde O(\epsilon^{-1.5})$ 样本和梯度调用阶；这是上层驻点标准，不是两层全局最优或真实训练时间。投影半径及差分误差仍受下层条件影响；当 Hessian-vector 有可靠 autodiff 或下层不强凸时不要挪用该证明。仅报告。
- **Cross #416 [DiaPer v1](https://arxiv.org/pdf/2312.04324v1)**：§3 用 Perceiver latents 和 attractors 取代 EEND-EDA 中的循环式 attractor 建模，以跨时间的 embedding 作输入；说话人数与 frame 活动另读。CH1-2SPK Table VI 在 128 维 4.3M 为 7.96 DER，扩为 256 维 12.9M 到 8.16，不呈单调质量。Fig.6 固定 Xeon E5-2680 v4，短录音反而可较慢，数分钟以上才有明显优势；未知说话人数/重叠、域迁移和 VAD 另需验，不推语音 LLM 吞吐。仅报告。
- **Cross #419 [Speech Enhancement Diffusion v1](https://arxiv.org/pdf/2312.04370v1)**：§III–V 用带 noisy observation 的模型，把网络 preconditioning、目标加权、SDE 和反向 sampler 分开。Fig.3/4 等显示只换 preconditioning 可出现收敛不稳或某指标不如基线；在 VoiceBank-DEMAND 和文中 MultiCorpus 的受测点 EDM 4 步可接近 PC 至少 16 步，不能把任意 sampler 每步次数、耗时和端到端倍率等同。文末仍说迭代扩散比一些判别式方法贵；同一处理目标保独立感知指标及真实费用。仅报告。
- **#83 [Pearl v1](https://arxiv.org/pdf/2312.03814v1)**：§2.1–2.2 将动态可用 action 表示、exploration、history summary 和 replay 的状态交接放成可替换组件；如非 Markov 任务可保存相邻历史供后续 replay，不能拿无历史状态移植训练结论。§4.2–4.3 的受限 bandit/探索反例说明实现层能换策略，Table 4 是应用需求匹配表，不是生产验收、约束安全证明或已达 SLO。Repo commit 不等公开钟；只采本窗原榜 v1 的组件可替换性和受测边界。仅报告。

## 仍不重计或未审完

- PlayFusion、EMMA 不重计，见[独立准入](CALIBRATION_SECOND.md)。FoMo/HPO 待可查同期正文时钟或 arXiv 窗内的实质差额；PECANN 仍未证明可单独用于本项目的索引合同，首轮校准不将其列证据已审。
- 重要 Replace 及纠正另见 [首组](FOLLOWUP.md#替换栏已取得的精确父子版) / [第三轮](FOLLOWUP_3.md#replacements-第二组定点父子版)，须独立核新增证据，日级复核未签。
