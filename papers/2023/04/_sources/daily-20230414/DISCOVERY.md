# 2023-04-14 Daily：04-13 北京时间首批校准包

- [真实 20230413010940 重放](https://web.archive.org/web/20230413010940id_/https://arxiv.org/list/cs/new)取自 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230413&to=20230413&output=json&filter=statuscode:200)；[原件](20230413.arxiv.20230413010940.html.gz)三段都标 `Thu, 13 Apr 23`，New 252 / Cross 31 / Replace 197，1–480 单页。主题以十二类模型、训练、并行、跨平台 compiler、评价、机器人和生成入口收窄；跨列按 ID；只对相关且安全的线索读完整题摘，不把 480 条作为逐篇审阅队列。
- OpenAI News RSS 1492 条按北京时间无 04-13。Google 日期 Atom 恰为 [UniPi 博客](https://research.google/blog/unipi-learning-universal-policies-via-text-guided-video-generation/)，原 `2023-04-12T13:04:00.000-07:00`，BJT 04-13 04:04。读博客机制并对照 [UniPi v1 §3–4](https://arxiv.org/pdf/2302.00111v1)：文本条件视频及 inverse dynamics 消费预测图像而得到动作、模拟/实机条件与同一论文已报道，不把 04-13 博客重复计为论文首次。v1 唯一提交 `Tue, 31 Jan 2023 21:28:13 UTC`，纽约次日 20:00 最早；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2302.00111)原 `registered=2023-02-02T01:49:25.000Z`、`findable`、关系 `arxiv.content`，两界均北京 02-02，排除晚博客首发。暂未识别博客的实质新实验。
- 机构 CDX 以 `from=20230412160000`、`to=20230413155959`、`statuscode:200`、`limit=12`；常规 OpenAI、Anthropic、Google、DeepMind、Qwen、DeepSeek、Kimi 当前路径 200 空；Meta FAIR 历史有 `20230413072434`，重放 TLS 错，当前 Research 空；智谱、Seed、文心、MiniMax CDX TLS 错。尚待另核能使用的官方年档与项目发布，故不宣布全部来源关闭。

## 首批拟准入

以下已读完整同期榜摘要，日级初筛不是证据或 Books 独立签字。

| ID | 约束及实际增量 | Books 对照 owner |
| --- | --- | --- |
| [2304.05430](https://arxiv.org/abs/2304.05430v1) 跨硬件张量程序调优 | 单设备训练的 cost model 迁移代价，联合硬件与计算图特征、约束 TenSet 切分并减少调优测量；需核训练数据泄漏与 wall time 协议。 | `INFER-TENSORRT-LLM` Ch49 的计划与跨设备运行资格，不是 TensorRT 产品发布 |
| [2304.05511](https://arxiv.org/abs/2304.05511v1) 稀疏 GPT 训练 | 非结构化稀疏节省算术但可损访问规则与利用率；数据流硬件端到端对照连质量复测，需拆稠密硬件 vs 稀疏、质量与 budget。 | `TRAIN-PRETRAINING` Ch28 的同质量训练效率 |
| [2304.05501](https://arxiv.org/abs/2304.05501v1) L3MVN | 环境低观测时在地图上以语言语义选择长程 frontier，不能替代低层控制；定点核地图/分割条件和真实实验限制。 | `MULTIMODAL-EMBODIED-VLA` Ch26 |
| [2304.05845](https://arxiv.org/abs/2304.05845v1) FewDR | 随机抽少样本不等测试未见意图，按类划分 base/novel 减少可见性混淆；核预训练和生成负例不能保证零污染。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.05907](https://arxiv.org/abs/2304.05907v1) 非高斯扩散 | 将位置-尺度噪声放到可比框架，保所测 Gaussian 有利的负结果；不能在不同架构调优预算下宣称理论最优。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 |
| [2304.05970](https://arxiv.org/abs/2304.05970v1) Boosted prompts | 不是同一 prompt 增采答案；按前一轮不确定性选择提示例、让若干提示互补，需区分示例排序、调用量及仅可获得的标注。 | `AGENT-PROMPT` Ch74 |
| [2304.05977](https://arxiv.org/abs/2304.05977v1) ImageReward | 人偏好评分与模型内部相似度不是同一量，prompt 条件下评分/排名制备、模型与评估人口边界值得核验。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.06027](https://arxiv.org/abs/2304.06027v1) C-LoRA | 连续个性化不只是多个独立 LoRA，将更新限制在已有受保护方向之外，核概念相似时遗忘与被保护表示的身份。 | `TRAIN-LORA` Ch30 |
| [2304.06028](https://arxiv.org/abs/2304.06028v1) RECLIP | 用低分辨率消化大批配对，再解锁较高分辨率；需要绑定相同训练样本/epochs、全训练费用和短分辨率的质量损失。 | `MULTIMODAL-REPRESENTATION` Ch23 |
| [2304.05884](https://arxiv.org/abs/2304.05884v1) Unicom | 超大伪类库将多义冲突传给分类器，在类别和向量维度分别抽样，核冲突消融与紧凑维度的实际检索边界。 | `MULTIMODAL-REPRESENTATION` Ch23 |

代表性排除：[2304.05406](https://arxiv.org/abs/2304.05406v1)完整摘要是天文论文聊天的窄应用，叙述压缩后仍可回答不足以修正通用长文证据策略；[2304.05774](https://arxiv.org/abs/2304.05774v1)事后为生成文本的实体补链接，未建立原 prompt 证据参与或断言级真值的对照；UniPi 同上为原机制二次传播。待第二批明确的同窗题摘增量：[2304.05544](https://arxiv.org/abs/2304.05544v1)TinyML 的访存模型是否直接改变本项目端侧设计、[2304.05568](https://arxiv.org/abs/2304.05568v1)双 encoder 将文字拼写与风格分职责、[2304.05613](https://arxiv.org/abs/2304.05613v1)多语言评价中是否揭示除地域成绩外的迁移协议盲点、[2304.05985](https://arxiv.org/abs/2304.05985v1)Sedna 具体版本发布与旧实现。

具名按需已恢复：作者仓 [PR #3185](https://api.github.com/repos/deepspeedai/DeepSpeed/pulls/3185) 显示技术博客提交 04-11 17:19:41Z、merge 17:22:43Z（北京 04-12，窗外），独立事件是 [v0.9.0 官方 Release](https://api.github.com/repos/deepspeedai/DeepSpeed/releases/tags/v0.9.0) `published_at=2023-04-13T15:33:42Z`（北京本窗 23:33:42）。读 [tag 文本原件](https://api.github.com/repos/deepspeedai/DeepSpeed/contents/blogs/deepspeed-chat/README.md?ref=v0.9.0)及 [tag 实现](https://github.com/deepspeedai/DeepSpeed/blob/v0.9.0/deepspeed/runtime/hybrid_engine.py)，仅审 Hybrid Engine 模式切换、参数与 workspace 的发布版本。不用现在 master 或 8 月论文替代，也不将 PR #3216（北京 04-14）补回本窗。此按需检查不扩扫 DeepSpeed 周档。

第二批定点：MEMA 的模块实见 MCU 上的外部片存与片上调度，未建立 LLM token/权重路径，排除。多语种 ChatGPT 表中英文与目标语任务提示不同，且 XLM-R 有监督基线，不适合证明语言资源量的因果作用；但同一会话模型的提示语言是实际可审对照。场景文字编辑的双编码器对字符与字体/颜色分责，与普通整体文本条件不同；作者报告仅采用限定图像编辑对照。[Sedna v1](https://arxiv.org/pdf/2304.05985v1) 四页 PDF 已恢复，首页标《自动化博览·边缘计算专辑》2022.02，第 72 页，不以同日 arXiv 重发认首次，也不以应用文立新的系统对照。

## 替换版本定点

- [Decomposed Prompting v1](https://arxiv.org/html/2210.02406v1) → [v2](https://arxiv.org/html/2210.02406v2) 增加闭域答案抽取与小模型对照；[SIGE v2](https://arxiv.org/html/2211.02048v2) → [v3](https://arxiv.org/html/2211.02048v3) 增加所列移动工作点。各只计 §4 的实质新控制，不以早版机制重复计分。
- [TemporalWiki v2](https://arxiv.org/html/2204.14211v2) → [v3](https://arxiv.org/html/2204.14211v3)：例子移入新附录、限制重排到 §7；双版快照对照、主实验表和 QA 评估均已存在，表的列与数字未给新的训练/评估控制。排除重记。
- [2207.14502 v3](https://arxiv.org/html/2207.14502v3) → [v4](https://arxiv.org/html/2207.14502v4) 对可见正文、表、图题的比较只新增致谢；[Semantic Consistency v1](https://arxiv.org/html/2211.05853v1) → [v2](https://arxiv.org/html/2211.05853v2) 同范围只加现有 TruthfulQA 改写样本的复现仓链接，未重跑实验。既有方法与分数不重记。
- [Continual Pre-Training v3](https://arxiv.org/html/2302.03241v3) → [v4](https://arxiv.org/html/2302.03241v4) 的正文差集中在开头两段；[Seer v1](https://arxiv.org/html/2303.14897v1) → [v2](https://arxiv.org/html/2303.14897v2) 和 [Diffusion PEFT v1](https://arxiv.org/html/2303.18181v1) → [v2](https://arxiv.org/html/2303.18181v2) 的正文差集中在摘要。所核方法段、实验正文和结果表未变，不拿摘要修辞当机制增量。
- Replace #456 [2304.03031 v3](https://arxiv.org/html/2304.03031v3) → [v4](https://arxiv.org/html/2304.03031v4)：同题正文、图题与表相同，原 HTML 差只见站点确版链接、页眉日标和图片资源路径前缀；没有新增结果来重计。未比较图片二进制，不声称 PDF 字节相同。

## Beauvoir 准入回执后的作者修订

- [ADMISSION_INDEPENDENT](ADMISSION_INDEPENDENT.md)只通过准入。作者读原表逐列复算：数据流 Table 1 在 87.5% 稀疏，Ideal/KBK/DF 顺序 8/6.65/7.9；L3MVN 固定 Exp 的 LLM 消融 0.518→0.542，不误把 0.490 当未用 LLM，保 Jackal 工况及限制。[ImageReward 0.9 的 PyPI 对象](https://pypi.org/pypi/image-reward/0.9/json)公开 wheel 记录 04-08 09:02:09Z，实读 metadata 和包路径表明同模型实现家族；没检验该时刻权重可访问性。采用本日论文支持的偏好评估，无重记软件。DeepSpeed tag 已记 ZeRO-3、pin、TP > 1 的分组物化条件、独立 workspace 回收及先前公告区分。
- [MEMA §§3–4](https://arxiv.org/html/2304.05544v1#S4)实际有 tile/loop order 双层选择和实机 Cortex 性能；受测静态矩阵外层积、寄存器／本地存储和 roofline 工况尚不改本项目端侧工作集及调度选型，不因没有 LLM token 或无机制排除。Sedna 的[独立 v0.3.0 Release](https://github.com/kubeedge/sedna/releases/tag/v0.3.0)是 2021 发布，实际 v1 PDF 是 2022.02 期刊，不计本窗首次或写 Books。
- 机构复查：十一固定精确 CDX 在本窗重跑均为 200 空；另一个准确 URL 的 [Meta 旧目录 07:24:34Z](https://web.archive.org/web/20230413072434id_/https://research.facebook.com/publications/)实际 200，保留[原件](20230413072434.meta-publications.html.gz)。首屏 10 条后日标称卡和 Load More 不证本日覆盖。ERNIE develop API 200 空，不代同期公开目录。
- 智谱 [GH Archive 05Z](https://data.gharchive.org/2023-04-13-5.json.gz)、[08Z](https://data.gharchive.org/2023-04-13-8.json.gz)和 06/07Z 的压缩流均已读至 EOF，05/06/07/08Z 分别 145964/174329/172380/175187 行。只保留 [三个原事件实体](chatglm-public-push-three-events.jsonl.gz)：`28383127237` 05:56:13Z（`5fb705cd`）、`28385686727` 08:02:10Z（`9ac7187c`）、`28385902769` 08:10:47Z（`5ade1e40`），均 `public=true`、`THUDM/ChatGLM-6B`、`refs/heads/main`。实际 `_save` 的普通 `save_pretrained` 分支现在区分 prefix/full，不说旧全参文件为空，旧训练模式所有参数需要梯度时仍可能含所有命名参数。后续新增评测封装和 prefix namespace guard 作为同族范围，不计首次能评估或任意兼容。其他公开同仓 Push 的社区链接和示例说明不作新机制；不宣称扫完整源窗。
