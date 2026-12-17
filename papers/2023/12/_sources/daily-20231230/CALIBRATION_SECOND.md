# 2023-12-30 Daily：第二批独立校准（资源与多模态）

复核者：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`，非本日报作者。BJT 2023-12-29，UTC [12-28 16:00, 12-29 16:00)。分组审 [具名第二批](DISCOVERY.md#右界榜第二批候审)，不重做首批 13、接口或 Books，不签日报。

原 New 榜 #275/#286/#385/#405 的 arXiv 公告证据仍有效；实取四条 DataCite，均为 `arxiv.content/findable`，UTC 登记上界依次是 03:09:19、03:09:52、03:16:29、03:18:06。配合同期周四 ET 20:00 才得 01:00Z 的最早常规界；登记不是时钟，更不能延后已有作者工件/技术活动。

| 榜位 | 独立准入和关键反侧 |
| --- | --- |
| **N275 TinyGPT-V** | **修正为精确论文证据事件待比较，不重计核心首发。** [作者模型履历](https://huggingface.co/api/models/Tyrannosaurus/TinyGPT-V/commits/main) 已有窗前 12-28 08:03:12Z Stage 4 上传；09:37:34Z [确版 README](https://huggingface.co/Tyrannosaurus/TinyGPT-V/raw/77efdbe0dbd1445a5807189bc1aaa5b8101d5a16/README.md) 明示 12-28 释码、Phi-2、四阶段 checkpoint、约 8G GPU 与 8-bit 低资源选项，技术入口和阶段制品不是纯空卡。[本窗 02:03:40Z 确版卡](https://huggingface.co/Tyrannosaurus/TinyGPT-V/raw/82e7ec83ff8c9ed52e2f6bdba2b23fd16d6a4d5e/README.md) 才放有效 arXiv 链接，也保相同接口。履历记录版本时钟而非另行证明每次初可访问的秒数；作者 12-28 明示及确版足以停止把既有低资源路径当新。可继续只审 [v1 §4/T2](https://arxiv.org/html/2312.16862v1#S4) 是否提供会改变采用的独立对照：24 GB RTX 3090 是训练配置，VSR 53.2 但 GQA 33.6 低于所列 InstructBLIP 49.5；论文标题的 8G CPU/GPU 没有与 MobileVLM 同口径的端侧实测/持久记忆证据，不作统一容量保证。 |
| **N286 MobileVLM** | **准入。** [v1 §4.5/T5–6](https://arxiv.org/html/2312.16886v1#S4.SS5)的训练骨干、视觉 token 下采样、低比特部署三个命题分开。336×336 下视觉 token 576→144；v1 T6 仅语言端 4-bit，视觉 encoder/projector 原精度。Snapdragon/Jetson 小骨干输出约 21.54/65.27 tok/s，非同 GPU 或同硬件 uplift，更不是 TTFT；同表较大 LLaVA 一行输出 51 token，其他 256，不拼总时长倍率。T5 是纯语言受控 400 token；[作者仓公告](https://github.com/Meituan-AutoML/MobileVLM#-release)用 12-28 裸日期指向 arXiv、12-29 的 MobileLLaMA 权重另计，MobileVLM 权重列 12-31，不把作者裸日期当 BJT 早稿或直接运行复现。 |
| **N385 Unified-IO 2** | **准入。** [当窗 04:53:54Z 作者项目](https://web.archive.org/web/20231229045354id_/https://unified-io-2.allenai.org/)真回放 200/5,285 bytes，真实原题并给单 encoder-decoder 的图、文、音频与 action 接口；项目捕获不代 arXiv 公开时钟、repo 或权重时钟。[v1 §3 / App. B](https://arxiv.org/html/2312.17172v1#S3)继续核模态 codec/头、混合去噪目标及动态 packing 插在模态编码与主 Transformer 之间。Fig. 3 是改架构前的混合训练不稳，不把改后 Fig. 4 或 packing 收益归给单一正则；没有语言、视觉、音频和真实动作共享错误/安全门槛。候选的后到证据不借 2024 的 JAX 音频 tokenizer/PyTorch 工件倒填。 |
| **N405 LISA++** | **准入后继版本差，不重计 LISA 基础。** [旧 LISA v1 §4.1](https://arxiv.org/html/2308.00692v1#S4.SS1)已有 `<SEG>` 的 hidden-state 读口与多轮演示；后继 [v1 §3–4/T2–3](https://arxiv.org/html/2312.17240v1#S3)新增同类多实例双分配与在谈话中间联接具体实例掩码的监督，而不是首次对话/掩码。T2 以同 LLaVA v1.5 的 7B 比较 mAP 40.4→54.0；T3 语义和 SiD 的定性示例不是同评价。ReasonSeg-Inst 约 62K 训练、1.3K 测试，有 512×512/400 像素过滤，旧视觉图像来源不等旧监督相同、或小目标也受同样覆盖。[实例](https://huggingface.co/api/datasets/Senqiao/LISA_Plus_Instance_Seg/commits/main)和[对话](https://huggingface.co/api/datasets/Senqiao/LISA_Plus_Conversations/commits/main)当前所见仓首版均 2024-12-29（非 2023），不作本窗制品公开证据。 |

LISA++ 的「双分配」特指预测实例与标注间的二分图配对；TinyGPT-V 的 8G 出现在摘要及正文，不是标题中的设备配置。两者都不据标签扩大实测范围。

同轮复查作者最终措辞：日报 §4 的 SwapMoE 正确保留 v1 已有 exchange/skip，v2 数据反侧和不保持原 gate；Math-Shepherd 已分开 greedy T2 与 256 候选 T3，并保 PPO 后纯 PRM 的 MATH500 反退。两项确版证据最后措辞通过，不重复评分、不改 Books。

## 其余八项的独立准入

实取 [15:33:01Z 右缘现存榜](https://web.archive.org/web/20231229153301id_/https://arxiv.org/list/cs/new)，SHA-256 `82faaac8ab6693c4e8fb9d7236ed2078085409f77282e2521740fb0964049ae3`，标 Fri, 29 Dec 23。以下八个身份、序号都在 New（不是 Cross/Replace）；本次独立取早档遇 18 秒超时及重试连接重置，不覆盖作者已成功取得的早档。不把[#17/#82 的登记上界](DISCOVERY.md#右界其余八项的-doi-阳性复算)单独当公告时钟；日期采用实际榜。核完整题摘和所引确版反侧，下列准入不等于已核作者最终 §§3–4。

| 榜位 | 准入、最低证据与反侧 |
| --- | --- |
| N17 [IP-RLDF v1](https://arxiv.org/html/2312.16204v1#S5) | **准入 Ch24。** 侧重点不是把错图加一个更复杂的分数，而是检测结果改变错误图像对应的文本监督，迭代再生成并训练。§5/T1 的 15.22 个百分点是 SDv2(2) VISOR 空间准确率相对 RLDF，不是通用图文对齐；SDv2(1) 的 RLDF 在 CLIP 分数反而较优。核哪段对照同时变化重标、迭代或训练分布，算检测、再采样与再训成本，不能由检测器代理认证复杂空间语义。 |
| N82 [Factoscope v1 PDF](https://arxiv.org/pdf/2312.16374v1) | **准入 Ch66 内部信号代理的窄边界。** 下载 PDF，纸面题头 Factoscope，abs/New 同 ID 的 Polygraph 是元数据别名而非另一个框架；只计一个家族。§3 用实体/关系/目标匹配作标签，模型内部轨迹是特征，预测读出依赖带标签支持集；T2 的 96.1–98.3% 是作者对所测绑定配置的数据表现，不是单一探针跨模型移植；T3 留关系测试只覆盖三类可构造关系，须保差异，不可当开放域、医学或法律事实保证。ACL 最新版不倒填 v1。 |
| N211 [Tabular Understanding v1](https://arxiv.org/html/2312.16702v1#S6) | **准入 Ch66 输入保持与聚合预算。** 相同单元内容的表扰动不保证相同问答语义；v1 §6 全集比较刻意关掉重排序，因按行问题真值会变，不能以一套强制规范化跨所有问题。T6 73.6% 是完整 WTQ 的 GPT-3.5 + Norm/Mix，而不是表重排的单变量增量；Codex 基线及更多样本路径不是等模型等调用，Wikipedia 暴露列为限制。 |
| N337 [Experiential Co-Learning v1](https://arxiv.org/html/2312.17025v1#S4) | **准入 Ch81，限固定良性软件任务的历史经验复用与负例治理。** T1 的 Autonomy 不是观测人工接管次数，而是完整性、可执行性、嵌入一致性的组合代理；ChatDev→Co-Learning 的 Consistency .7909→.7970，远小于其他代理变化；122.775 秒仍慢于单 Agent 15.6 秒，查离线经验建设成本是否计入。作者确版仓说明只预告集成，不作已交付；不转写自动漏洞利用或不可信代码执行流程。 |
| N354 [Reason about Reasoning v1](https://arxiv.org/html/2312.17080v1#S4) | **准入 Ch66。** 将通不过、首错定位、首错与原因一并正确分开；T2 GPT-4 在 1,573 错解中分别 1,374/784/644，非所有问题分母或一般认知能力。错误来自 MetaMath-7B 候选、经人标，不足以覆盖人工或任意生成器错误。T3 的答题 GSM8K 分数与诊断不是单臂因果；各模型 prompt 实例数不同，不由诊断差额推出基础能力排名。 |
| N364 [SimulateBench v1](https://arxiv.org/html/2312.17115v1#S4) | **准入 Ch66 的评价边界，不作人类实验。** §3–4 将画像中已知/不足信息先分标，再用画像局部修改、同步重建 gold 的准确率变异系数 RCoV。T1 56 画像、8,400 问题，不是 8,400 人；RCoV 分母即平均准确率，低变异不自动等于高一致性，T3/4 相关不能认证机制因果。确版原仓入口不可取不阻塞论文的范围限定，不能称数据已下载或复现。 |
| N366 [Grounding-Prompter v1](https://arxiv.org/html/2312.17117v1#S4.SS4) | **准入 Ch23。** 视觉和语音先变文本证据，多尺度边界提示决定输出开始/结束；不是 LLM 原生读视频。§4.4/T3 同任务移掉 CoT/ICL，或从示例与测试一起移除视觉和语音之一；保持对应人群与尺度，不把小分母的严格 IoU 倍数写成绝对增益。T2 的监督 Moment-DETR 在若干 IoU 指标更强，不能引用其可能利用分布偏差来删除基线反侧；与 N402 的端任务、局部证据和主要表分开。 |
| N402 [LLoVi v1](https://arxiv.org/html/2312.17235v1#S4.SS2) | **准入 Ch23。** 先由短 clip captioner 出文字，再由纯文本 LLM 聚合，比较先摘要与直接作答。T1 固定 GPT-3.5 的 EgoSchema subset，Oracle 字幕比 LaViLa 高 14.0 个百分点，不由此给全榜/换架构保证；T2 更换 LLM 是另一实验，Appendix 的关键动作缺字幕反侧保留。12-23 确版作者项目仅题名待发，不移动当窗同核心方法/评价归属，不借后版仓或模型卡。 |
