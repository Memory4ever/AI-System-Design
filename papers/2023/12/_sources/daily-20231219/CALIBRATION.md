# 2023-12-19 独立首批准入校准

复核者：相邻日期作者（12-11～12-15，非本日稿作者）。检查 2026-12-09 22:30～22:34 +08:00。范围是首批准入、代表排除和追加的 CogAgent-VQA 工件；不是证据/Books Gate 或 §6 验收。

## 日期及覆盖

来源日 BJT 12-18，即 UTC [12-17 16:00Z, 12-18 16:00Z)。重取 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231218&to=20231218&output=json&filter=statuscode:200)，98 个索引行；[05:19:49Z](https://web.archive.org/web/20231218051949id_/https://arxiv.org/list/cs/new)、[15:36:51Z](https://web.archive.org/web/20231218153651id_/https://arxiv.org/list/cs/new)均 200，1,196,423 / 1,196,485 B；SHA-256 `0d7ba011b280fbe5cd5f270066e23588a17f851c418826b3357f76bd3543a13a` / `91eb65a59663c5e8581c1f219a6f2d1360de1406333a609917dc970a55c3c59b`。两榜三栏 Mon 18 Dec：324/63/204，1–591；New/Cross 的篇名、摘要和顺序一致，抽核关键 New 编号全符。不把完整榜单当 591 篇均已筛和深读；作者限定到 12 类内的主题、其余切片尚待闭合。

重取 [arxiv.content 的 12-18 UTC 日登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-12-18%20TO%202023-12-18%5D&page%5Bsize%5D=1000)，779/779，一页，不代 BJT 公告总量。以下范围内的首批 9 项均核了精确 v1 与原榜 New 栏；提交从 12-14 19:08:56Z（周四 14:08:56 EST，超过当日截点）至 12-15 18:59:59Z（周五 13:59:59 EST），[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)最早统一为 12-18 01:00Z，所核 DOI 登记在 02:38:26～02:56:56Z，落同一 BJT 日；原榜是直接日期依据。不将填报时钟或 DOI 登记当精确实际公告时间。

## 逐项校准

| 材料 | 独立判断及须保留的取舍 |
| --- | --- |
| [N7 Weight Subcloning](https://arxiv.org/abs/2312.09299v1) | 标准 6，支持准入：神经元排序与删块改变小网初始化，不是只报蒸馏精度。核同终点损失、继承 teacher 的训练和小模型再训练是否分别计入。 |
| [N8 Self-Evaluation](https://arxiv.org/abs/2312.09300v1) | 标准 6；开放生成不是直接用 sequence likelihood，点评/组内比较和拒答选项改变选择性预测决策。真值、候选顺序与空选项开销分开，不把模型置信作校准通过。 |
| [N118 Semantic Compression](https://arxiv.org/abs/2312.09571v1) | 标准 6；前级压缩使更多原文能经处理进入固定模型长度，不扩大实际位置窗。单独核首级开销、破坏证据依赖与最终任务效果。 |
| [N136 Faster Diffusion](https://arxiv.org/abs/2312.09608v1) | 深入 7；跨步 encoder 更稳只是作者观察，分清 encoder 复用、部分 decoder 并行和噪声补偿三件事，各自核可比采样步数/纹理反侧与 end-to-end。 |
| [N303 LoRAMoE](https://arxiv.org/abs/2312.09979v1) | 标准 6；冻结主干保存参数，不保证可调用知识；局部负载约束与专家分工才是待核增量。保 LoRA 容量、数据量、推理路由对照。 |
| [N312 ReST meets ReAct](https://arxiv.org/abs/2312.10003v1) | 标准 6；对工具互动轨迹做反馈筛选和重训练；不能说可微检索、纯零样本或无需教师/额外工具调用。只核作者的组合 QA 及轨迹采集分母。 |
| [N321 Challenges](https://arxiv.org/abs/2312.10029v1) | 确认纠错，建议 3+2+3=8、`PLATFORM-EVALUATION-SYSTEM`（无监督真值评估的可辨识性），不要把 CCS 反例泛化为所有 probe 无效。[DeepMind 目录](https://deepmind.google/research/publications/66937/)标 12-15 仅连 arXiv，[首作者可见 PDF](https://sebastianfarquhar.com/assets/papers/farquharChallenges2023.pdf)封面 2023-12-19，不能作 12-15 正文证明。New N321 + 12-18 02:56:48Z 同 DOI 可采用为 arXiv 事件；重开早稿需要连正文、版本及真实可见日期。 |
| [N322 Osprey](https://arxiv.org/abs/2312.10032v1) | 标准 6；mask 对齐不是只有更密视觉词表，单独核 mask 数据、提取器与 region 测试，不能推全图或对不正确 mask 同样鲁棒。 |
| [N324 PTv3](https://arxiv.org/abs/2312.10035v1) | 标准 6；点序列化替 KNN 的 locality/scale 取舍直接支撑三维表示；将模型扩大、多数据和计算效率分开，不能外推文本注意力。 |

- **改判 N103 Marathon：建议标准 5（2+1+2）**，owner `PLATFORM-EVALUATION-SYSTEM`。 [v1 §§3、4.1–4.3/T2–3](https://arxiv.org/html/2312.09542v1#S4)不是只报排行榜：同底座相对 vanilla 的两种检索/一种压缩出现有正有负的工作点，散布证据的排序和计算低分持续；另有 JSON 服从率和内容正确度不同的实例。只采用指定选择题及各采样/重排的比较约束，不宣称隔离了长度、任务难度、有效输入 token 或输出解析偏差。若答案提取与不同格式缺乏清晰分母，要收窄，不用劣化数字证明因果。源榜 N103、DataCite 登记 02:44:26Z，唯一 v1 提交 12-15 05:30:14Z。
- [N35 Arabic Mini-ClimateGPT](https://arxiv.org/abs/2312.09366v1)维持排除：气候域数据、已知 RAG 与回答偏好未给出基础模型/系统的可迁移新证据。N76 只保留服务资源高层失效信号，不采用或复现攻击方法；不能从现存信号推出生产配置固定时延保障。OpenAI 准备度 Beta 当前 RSS **没有**可对应的 12-18 独立条目，只有同主题的 10-26；[同期报道](https://www.axios.com/2023/12/18/openai-ai-safety-risk-catastrophic-preparedness)链接原框架的发布时间 18:00Z 属 BJT 12-19，只能给原件公开上界旁证，不能推出早于右界 16:00Z。维持缺口，须同版作者发布或原站同期快照能定窗。

## CogAgent-VQA 追加发现

独立从 [HF 官方历史 API](https://huggingface.co/api/models/zai-org/cogagent-vqa-hf/commits/main)实得三条日期：03:00:30Z、03:07:05Z、10:49:34Z。统一换行后重取父版和两个改动的模型文件：[03:00 文件](https://huggingface.co/zai-org/cogagent-vqa-hf/blob/8523fb2e9d1d67b306439b19e60059545f5882cc/modeling_cogagent.py#L282)已停用旧 import、给自注意力换 PyTorch RoPE，却保留 `CrossAttention.__init__` 对旧类的未绑定引用；该构造器由 decoder layer 直接实例化。静态可知这一步不满足加载路径的源代码约束，不做运行复现。[03:07 文件](https://huggingface.co/zai-org/cogagent-vqa-hf/blob/7a08d82665a04ec7365529da9a80c167310e1954/modeling_cogagent.py#L282)净差只删该残留与一行注释，没有删主 self-attention 中的新 RoPE；必须以 7a08d82 为可采用候选端点，而非中间 8523fb2。兼容性/正确性应深审，同时区分公开可访问时钟和提交时间（需要同期可见 release、可定位 snapshot 或公开权重调用方原件）；只有提交时钟时保持在 §5、不列已确认窗内新候选。10:49 权重版本不是该代码变化的性能证据。

检查了首批 9 项全部、Marathon 及两项代表排除/受限信号、两个组织侧线及追加模型仓三节点。未覆盖其余每日来源、后续切片、重要修订、完整候选证据或所有 Books 决定；不准据此签 §6。
# 补批：12-18 BJT Replace 的独立准入

复核者与本文件首批相同（非本日报告作者）。重新定位 [当窗原榜](https://web.archive.org/web/20231218150532id_/https://arxiv.org/list/cs/new) 的 R521，不以提交日或 2024 版本代当窗。

- **R521 Missing U：通过，仅审修订新增证据，不重复评分旧机制。** [v2 §2–3](https://arxiv.org/html/2310.20092v2#S3)已披露连续动态块、cU-Net 及三个数据集的生成/时延表；[v3 §4.2、表 2–4](https://arxiv.org/html/2310.20092v3#S4.SS2)新增 300 张图的多噪声去噪实验。表 2 的 400 个加噪步，U-Net 和 cU-Net 的 SSIM 依次为 0.58 / 0.44、LPIPS 为 0.184 / 0.146（低为优）；50 步两项反而都偏向 cU-Net。不同失真/感知目标对同一轨迹的选择会分离，不能说所有噪声处 SSIM 均下降。[v3 表 1 与脚注](https://arxiv.org/html/2310.20092v3#S4.SS1)保留的是已有生成测量、CPU 耗时且采样步数不同，CelebA 的 FID 19.75→21.44 也不是无损；表 3 是各自最佳指标位置的时间，不是相同目标阈值或配平 GPU 测试，也未建立可在线知道最佳点的控制策略。仅审该适用边界，owner `MULTIMODAL-GENERATIVE-PARADIGMS`。
- **明确排除抽检**：重取 R575 TigerBot 精确 v1/v2 PDF，15 页各 7,297 个归一空白 token，文本仅 header 版本号与日号两处变更；R590 low-precision outliers 7 页各 4,193 token，差为两处拼写/大小写与 header 两变更。R562 PaperQA 两 PDF 20 页，正文文本差分含署名/日期、引文格式、断词/重排；原评估人口仍为科学全文问答，未把版式差异或科学工作负载重新纳入。此为四个具名修订的校准，不是其余 Replace 或日级验收，也无 Books 写后结论。
