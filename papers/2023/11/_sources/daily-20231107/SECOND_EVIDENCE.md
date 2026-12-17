# 2023-11-07：第二批确版证据定位

仅本窗第二批，消费 [发现与拟准入](DISCOVERY.md#第二批题摘与日期校准交接)。用于非作者校准后的证据处置；暂不代表通过、无早发或入书。没有复现实验。

| 原稿 | 已核到的证据与不能外推的条件 |
| --- | --- |
| [SeqMatch v1](https://arxiv.org/html/2311.01570v1) | §§4–5 对合成训练子集逐阶段配准，先固定前段，后段匹配专家轨迹中更晚学习的现象。Table 1 在 CIFAR-100 用 MTT/IDC 作者复跑，同图像配额比较；其他基线有引用结果。Table 2 的跨架构只是 CIFAR-10 `ipc=50`，不是大模型/生产数据复用。§5 对每样本损失变化是学习阶段的 proxy，不等加入样本的因果证明。作为数据选择的限界例，建议仅报告。 |
| [MetaReVision v1](https://arxiv.org/html/2311.01580v1) | §§3–4 对未见概念的任务以候选组成原语组织 support set，用 episodic meta-learning 学适应；Tables 1–2 区分 CompCOCO/CompFlickr 的未见与已见组合、对象/属性/组合准确率。作者明确是 offline setting，因此不套 continual learner 的遗忘论证；为新组合调整参数依然有成本，不能说仅凭语言/向量近邻即可普遍获取新概念。建议仅报告特定数据机制。 |
| [DFKD-T³ v1](https://arxiv.org/html/2311.01689v1) | §§3–4 以一般域语料、出题任务及老师条件产生蒸馏文本；Table 2 拆任务特异性和可多样化的损失，在实体提取给定 schema 时多样性项并非叠加有效。§4.4/Table 6 的 SST-2 使用生成文本去蒸馏 BERT-base→mini，因为与原 T5 路径不能直接比较；差别不等原语料无依赖、任务一致或通用生成能力保真。建议仅报告任务制备与边界。 |
| [CaRot v1](https://arxiv.org/html/2311.01723v1) | §2 的校准目标和慢更新 teacher，§3 Table 1 对 CLIP ViT-B/16 分开 ImageNet-1K ID 准确度、五套 OOD 平均与 ECE（10 bins），另有事后温度校准列。CaRot 比普通 FT 的 OOD ECE 更好，但 OOD accuracy 仍低于 WiSE-FT；OOD ECE 仍不及零样本 CLIP 的某些列。Table 2 的更新频率不是无差异，快更新难增益。只支持 accuracy 和 confidence 分开验，不推出所有 OOD 与高风险场景可信。建议仅报告。 |
| [Proto-lm v1](https://arxiv.org/pdf/2311.01732v1.pdf) | §§3–4 的 prototype 相似度参与任务预测，解释以训练样本为锚；Table 1 比 BERT/RoBERTa/BART 微调分类准确度，结果并非每格均增。Table 2 的人能否根据解释模拟分类，与功能忠实、开放生成解释及因果解释不同。限制适用到分类头及代理指标；建议仅报告。 |
| [TinyFormer v1](https://arxiv.org/pdf/2311.01759v1) | §§III–IV 联合硬件约束搜索、稀疏训练和码/索引对应 MCU 调度；Fig.11 是 CIFAR-10 上 CMSIS-NN 与稀疏实现的测试，正文的 STM32F746 延迟仍在秒级，不能当 GPU 或语音/VLA 实时性。需分别算 Flash 容量、SRAM 峰值和算子承载，用小模型证据只支持部署约束，建议仅报告。 |
| [PPTC v1](https://arxiv.org/html/2311.01767v1) | §2.3 将实际 PPTX 对象属性与相对位置和目标制品比，而不是 API 文本比；§3 的创建任务 turn 75.1% 与该任务 session 22.7% 不等摘要 6% 所概括的整体难例。连续状态下的成功分母须分开，结构裁判也不保证美学或如此修改的唯一性。作者仓更早创建，本次论文时间仍待公开正文时钟。 |
| [FETV v1](https://arxiv.org/html/2311.01813v1) | §2 619 prompts 按内容/属性/复杂度并加时序，§3–4 将样本级图文一致性与分布级视频度量区分，CLIPScore、FVD 与人评关联并不互换；改用 UMT 特征的提升不是“已解决全视频评估”。NeurIPS D&B/作者仓早线索仍待具名同源 public timestamp，未判当日论文候选。 |
| [HICL v1](https://arxiv.org/pdf/2311.01949v1) | §2 区分测试时从演示生成 hint 再拼回的额外调用，以及离线以 hint 反标正负例训练选例器。Tables 1–2 对两种 LLM、三套 open QA 以及若干 retriever，单模型/单数据改善不能推出统一预算提高；既未给充分端到端花费，也不把 cue 当引用证据。仅报告。 |
| [Language of Prompting v1](https://arxiv.org/html/2311.01967v1) | §§3–6 对 LLaMA / OPT / OPT-IML 的语法和词汇改写做同任务精度分析，Table 5 分 Spearman/Pearson，低 PPL 跨组合不能一致解释更高准确率；LLaMA-30B 部分还反向，prompt length/frequency 也不通用。限定为研究所选分类任务/措辞，不能反推任何更低 PPL 都无意义，建议仅报告语言 prompt 取舍。 |

## 已恢复的精确原件

- #118 [Point Diffusion Implicit Function v1](https://export.arxiv.org/pdf/2311.01773v1)，13 页，SHA-256 `ff6b77c079a02bc7a4b9ac109cdac94553e6ea578667f2950343be1604069f1f`。§3/Fig. 2 用增密的场景表面作为前景采样门槛，仍需独立表示无界背景；§4.3 Table 2 单个 OMMO 场景：两支均无 9.28 PSNR、只有背景 21.05、只有 diffusion 22.93、两支 27.58；Table 3 是另外的三场景聚合，对同设置的 GAN 上采样 24.83、diffusion 28.60，不能与前表混比。训练是每个场景单独建模，没证明跨场景可复用、全流程省时或相同质量下可预先固定采样预算。保留实质贡献线索；[同题 NeurIPS 论坛](https://openreview.net/forum?id=k8U8ZijXHh)请求验证，此前公开时间及同内容到达时间待核；[会议正式稿](https://papers.neurips.cc/paper_files/paper/2023/hash/0073cc73e1873b35345209b50a3dab66-Abstract-Conference.html)不替本窗 v1。
- #128 [Diffusion Generalization v1](https://export.arxiv.org/pdf/2311.01797v1)，42 页，SHA-256 `11807c32b9e08bcc76dcef3e59da3e0ad219e63da659e09be67af111f39edab3`。§§2–3 固定随机特征、只训练线性读出；Theorem 1 假设目标有紧支撑及光滑性，`KL(目标 || 学得分布)` 上界含随时间增长的采样/特征项、衰减的优化项、score 逼近与终端先验残差。§3.2/Theorem 2 把目标改成单位方差的一维双高斯族，界增加模态间距依赖；§4 图 3–5 的合成实验只支持该模型类的早停与分离效应，不能把上界写成真实大模型的 guaranteed error、模型都必然记忆或得到隐私保证。保留实质贡献线索：[同题 NeurIPS 论坛](https://openreview.net/forum?id=hCUG1MCFk5)请求验证，需可核的首次公开日期与当时的假设/定理版本；[正式稿](https://papers.neurips.cc/paper_files/paper/2023/hash/06abed94583030dd50abe6767bd643b1-Abstract-Conference.html)不回填 v1。
