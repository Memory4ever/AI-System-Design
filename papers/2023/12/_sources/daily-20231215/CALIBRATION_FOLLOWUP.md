# 2023-12-15：新增准入与早公开独立复核

复核者：非本日作者（12-06～09 作者）。只核 [作者增补](ADMISSION_FOLLOWUP.md) 的具名项和代表边界，不重做 Qwen、Imagen、Books 回执或签 §6。Petals 局部返修另见[回核](EVIDENCE_LAST_THREE.md#petals-返修回核)。

北京时间 12-14，UTC `[12-13 16:00, 12-14 16:00)`。[早原榜](https://web.archive.org/web/20231214050240id_/https://arxiv.org/list/cs/new)和[右缘原榜](https://web.archive.org/web/20231214154741id_/https://arxiv.org/list/cs/new)的 14 个具名位置首个 `list-identifier` 相同。N160 原始 ID 为 `2312.07910`；同条 comments 链 `2306.04528` 是前身而非此公告 ID。该检查只证取样、栏目和 arXiv 公告，不代表全部学科、所有来源或外站首发。

## 定点判断

- **N264 Clockwork Diffusion：准入。** [v1 §4 和 Table 1、附录 B T5–6](https://arxiv.org/html/2312.08128v1)给周期性完整刷新与训练 adaptor 预测当前低分辨率路径的差额，不是减 solver 步或直接复用旧输出。T5（Distilled Efficient UNet，8 步、clock 2）仅用前一步输出加时钟为 FID 24.76、再加本步输入 24.45；只用本步输入加时钟 40.73，不声称历史与本步条件贡献等大。T6 的 RTX 3080 和 A100 结果来自各 10 次、同 8 步 DPM++；SD v1.5 的 CFG batch 2，蒸馏版 batch 1，不能跨行当同批；T1 的 CLIP 0.300→0.295 要保留。编辑中的 identity adaptor 属另外的 DDIM 逆演设置，不用来主张训练预测器免费。与块缓存/整份旧 score 混合分开，只用 2023 v1，不以 [CVPR 2024 版](https://openaccess.thecvf.com/content/CVPR2024/html/Habibian_Clockwork_Diffusion_Efficient_Generation_With_Model-Step_Distillation_CVPR_2024_paper.html)补旧数。
- **R88 / #487 DPO：内容差额通过，归属只按 Replace。** 独立取 [v1](https://arxiv.org/pdf/2305.18290v1) 26 页、[v2](https://arxiv.org/pdf/2305.18290v2) 27 页，只有 v2 新 §6.3/Table 1 的 CNN/DailyMail 新闻：Reddit TL;DR 策略在温度 0/.25，GPT-4 对真值摘要成对打分为 DPO .36/.31、PPO .26/.23。均小于 .5，不与后节人评或新闻任务训练混用。[会刊](https://papers.nips.cc/paper_files/paper/2023/file/a85b405ed65c6477a4fe8302b5e06ce7-Paper-Conference.pdf#page=9)同表；[OpenReview `HPuSIXJaa9`](https://openreview.net/forum?id=HPuSIXJaa9)返回验证页，notes/API 无实际正文，精确 PDF CDX 09-01 至 12-14 返回 `[]`。不认证此实验首先于当窗公开，作者只可说本次可证的 arXiv 版本差额。取得 BJT 12-14 左界前已公开的同表正文才重开去重；不重算五月训练目标，不改 Books。
- **R #516 Norm Tweaking：窄准入。** 独立取 [9 页 v1](https://arxiv.org/pdf/2309.02784v1) / [10 页 v2](https://arxiv.org/pdf/2309.02784v2)。Table 9 的旧损失对照数据不变；v2 Table 7 新 Harness 人口中，BLOOM-176B 的 GPTQ 2-bit→Norm-Tweak 2-bit 行确实给 HellaSwag 50.04→54.64、MRPC 54.66→35.29、RTE 57.40→58.84，按原列，不称全面改善或 kernel 结果。仅用于该版本的幅度/方向反证，旧 affine 校准方法不重收。
- **R #572 Fast 2-bit：代表排除。** 独立读 [v1](https://arxiv.org/pdf/2311.16442v1) / [v2](https://arxiv.org/pdf/2311.16442v2) 7→5 页；保留的 2.85-bit Llama2-7B 平均 65.1 和 Llama2-70B A100 50.5 token/s 是旧结果。A100 行已经有运行成本 2.62×；此修订改的是最后一列的硬件成本 `2.42×→2.62×`，同运行工作点没变。删掉的分支与 ChatGLM3 结果不应借 v2 继承，成本格不能证明新的实测收益。
- **N3 Elastic Reset：接受从候选移到排除。** 独立取 [11-21 OpenReview 的 `if_` 真 PDF](https://web.archive.org/web/20231121225213if_/https://openreview.net/pdf?id=6lgugutkin)及[会刊](https://proceedings.neurips.cc/paper_files/paper/2023/file/0a980183c520446f6b8afb6fa2a2c70e-Paper-Conference.pdf)，均 200、1,738,069 bytes，SHA-256 同为 `892c0aa051020592d8f6a2cc1e42604e01e70514f202558125653ca87f08e811`。与 [arXiv v1](https://arxiv.org/pdf/2312.07551v1)逐页 Unicode 词比较，双方 23 页，第 2–23 页相等；不因 12 月另有 arXiv ID 重收机制和主实验。
- **N160 PromptBench：代表排除。** [原 PyPI wheel 元数据](https://pypi.org/pypi/promptbench/0.0.1/json)独立复得 `2023-12-05T14:11:26.631452Z`。原榜 comments 自认是早期稿的扩展，配合已查包结构和早稿，当前只见已发布评价组件的集合说明，未展示足以改判的新协议证据。只留评估职责边界，不采用攻击方法、运行细节或复现。

## 七项新题摘

| 原榜位置 | 独立校准 |
| --- | --- |
| N82 IDKM | 准入。`O(t m 2^b)→O(m 2^b)` 是单个聚类层的内存阶，JFB 则另声称反向时间不依赖迭代次数；分别验证同设置质量与真实峰值，不拿 ResNet18 和较小显存可训练性推 LLM 线上收益。 |
| N127 随机反过程 | 窄准入。将密度轨迹跟踪的 L2 与 ODE Wasserstein 保证按原先假设及度量对照，不能直接说一个范数的界数值更好，更不能用理论逼近证实际离散采样的延迟、FID 或同数据噪声策略。 |
| N153 Learn or Recall | 准入。任务增量提供任务身份、类增量不提供时，读头列空间与表示保存不是一回事；定点核先验强度、旧类可访问数据及参数预算，不以常规分类/抽取试验推普遍不遗忘。 |
| N192 LMD | 准入。预训练 VAE 的潜变量逐级空间掩码与训练重建目标分开于逐步去噪，需把额外 encoder/decoder 和预训练、下游任务设置带上；摘要的 3× 不能当同模型反向 solver 或文生图生成加速。 |
| N226 Compositional Inversion | 准入。嵌入回到核心分布抑制无关特征，空间注意约束避免生成时一个概念独占；核两个控制的独立消融、未见组合、适配每概念成本及保真反侧。与 N287 不同。 |
| N229 Kimad | 准入。可变带宽预算内按层分配梯度压缩而非统一固定比特；须核带宽测量/反馈时机、压缩编解码、误差反馈和目标收敛分母，不直接对生产 collective 或 LLM 并行。 |
| N287 Concept-centric Personalization | 准入。训练专门概念 guidance 并保留原有控制/无条件路径，不等同 N226 插入 token 或无代价组合。核基底、增加的模型/forward、控制和概念保真的分开指标，不外推身份或权限。 |

代表边界抽查为 N62、N105、N146 的范围/安全过滤：不把生物科学工具流程当主线新证据，不把议程当已验证系统，只留防御评价边界，不复述攻击或给运行细节。未重审同页其余代表项、机构全集与旧已确认材料；这是局部准入，不是独立整日验收。
