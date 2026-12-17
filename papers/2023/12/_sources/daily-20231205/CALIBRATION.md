# 2023-12-05 Daily：非作者首批准入校准

复核者：`01a25b22-1b90-7ee0-b169-d41976d98a09`（负责 12-26～12-31，不是本日报告作者）。
结论：17 项题摘通过贡献门槛，可按下面的限定推进；安全两项增加防御性定点候选，须先核当前版本与是否有更早同核心正文。不是 §6 签收。

## 窗口、日期与实际覆盖

- 2023-12-04 BJT，UTC `[12-03 16:00, 12-04 16:00)`。复取 [05:02:33Z](https://web.archive.org/web/20231204050233id_/https://arxiv.org/list/cs/new) 和 [15:47:41Z](https://web.archive.org/web/20231204154741id_/https://arxiv.org/list/cs/new)，都返回 200，摘要校验和与作者记录一致；两次 ID/序号序列相同，三个栏头 Mon, 4 Dec 23，区间 #1–353/#354–410/#411–613。宽榜 613 是栏目条目数，不是窗口候选/无遗漏证明。
- [同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 和独立精确 DOI 响应印证两具名阳性：LinguaLinked 12-01 07:19:42Z 和 SeaLLMs 12-01 17:17:56Z 都早于 ET 周五 14:00，名义最早界 12-04 01:00 UTC，登记最晚界分别 02:28:07Z/02:36:29Z，两 DOI 均 `arxiv.content/findable`，组合全在窗内。AMED 早至 11-30 13:07:19Z 提交，最早 12-01 01:00Z，至 12-04 02:21:01Z 跨日；新稿榜 #69 提供实际公告证据。所有 17 项仅此处核了 arXiv 日归属，未替代站外首公开检查。

## 首批准入：17 项

独立读每项同期 New 栏完整题摘；支持以下封闭命题，不确认完整实验与 Books 采用。

| 榜号与材料 | 校准限定 |
| --- | --- |
| #20 STIP | 三方协议对照单端责任可入；必须区分用户操作少、服务额外开销和威胁模型，不采生产安全主张。 |
| #50 StableKeypoints | 冻结生成器中的 text-embedding 优化定位跨注意力是自监督候选；不能把注意力峰等同于稳定语义或几何真值。 |
| #58 HiFi Tuner | 可入 step-wise 主体条件与 reference inversion 两路；文本 embedding-only 和 full finetune 分别绑定 Textual Inversion/DreamBooth 对照，不拼分数。 |
| #59 SPEC | 可控视觉因素补纯文本测试盲区；“仅单因素变化”是生成/筛选目标，须独立核伪迹与人验。 |
| #60 BAM-DETR | 改变时间 grounding 的 anchor/boundary 参数化，不只是排行榜；提案打分亦变化，不能把增量全归定位参数化。 |
| #69 AMED-Solver | 极少 NFE 学平均方向值得审；“消除截断误差”不可原样采用：近似二维、教师误差和学得方向误差应分开。 |
| #87 10k Words | 视频在片语到长段落的查询粒度变动可作为独立评估轴；人工核查不等合成查询代表真实需求分布。 |
| #118 DREAM | 训练/采样偏差是有效命题；原实证是超分辨率，收敛轮数、采样步和端到端训练费不互换。 |
| #197 LinguaLinked | 可信异构端设备分段、传活化、动态均衡可入；单/多线程与均衡加速的分母不同，设备可信不是隐私证明。 |
| #204 CoLLiE | 多库集成功能本身不足；同库下优化器/PEFT 与吞吐/显存实证可能改变方案，深审验证后才能采用。 |
| #209 Super Images PRVR | 网格打包降低视觉 encoder 调用次数可入；调用数不是墙钟，必须验分辨率、时序、输入 token 与中间状态开销。 |
| #275 Merlin | 用轨迹作预训练目标、预测后再推理可入；只提未来视觉推断，不把无可控行动输入的任务描述成 action-conditioned dynamics。 |
| #297 SPOT | 解码器注意力反哺编码器、打乱 patch 次序以增加 slot 使用；两者都改变，需独立消融，生成/分割不证对象身份真值。 |
| #319 GIFT | 把基座投影权重用作 hypernetwork 条件是具体改变；实验证据限视觉 VTAB/FGVC，不把“Transformer”移作 LLM PEFT 性能证据。 |
| #333 SeaLLMs | 分词、继续训练及指令/对齐共变，仍值得验证 tokenizer 成本；只有具名 tokenizer/受控比较才归因于扩表。 |
| #348 VideoBooth | 粗条件与细粒度跨帧传播可入；无逐样本优化不等免费，首帧外观、长时一致分别比较。 |
| #351 ViP-LLaVA | RGB 可见标记替代复杂区域编码是接口分支；原文是训练过的模型，不能称任意 VLM 零样本或免训练接入。 |

## 排除抽查与新发现

- #309 效率综述、#167 Agent-OM、#83 晶体材料和 #79 电影生产均独立读完整题摘：同意前三项分别为既有知识的组织、特定任务应用、暂缓 AI for Science。#79 可以结束早先范围待判：贡献涉及领域 metadata 提取、语义标注和需求融合；题摘没有新通用检索机制、系统代价对照或传输协议，保留局部实证而不入选。
- #41 [Elijah](https://arxiv.org/abs/2312.00050v1) 和 #145 [Mark My Words](https://arxiv.org/abs/2312.00273v1) 的聚合防御命题不应停在安全提醒：前者对生成模型完整性防御与质量保持作多类模型/采样条件比较，后者将文字标记的效用、检测样本量与稳健性拆开；建议按贡献准入**仅防御评价边界**，非作者还需核材料状态、前发/修订和证据。不要采用厂商/作者的“可安全部署”泛化，也不提取攻击或规避细节。明确排除/风险提醒的其余条目未被本回执穷尽，不签其最终处置。
- [Small Batch DRL 机构目录](https://deepmind.google/research/publications/82494/)的 12-04 标签不能当首发。[arXiv 同题同作者稿](https://arxiv.org/abs/2310.03882)与[NeurIPS 正文题摘](https://proceedings.neurips.cc/paper_files/paper/2023/hash/528388f1ad3a481249a97cbb698d2fe6-Abstract-Conference.html)核心均为 replay/value-based RL 小 batch 的实证反例。[10 月 DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2310.03882)唯一 v1 `2023-10-05T20:31:37Z` 为 ET 周四 16:31:37，最早正常槽 10-09 00:00Z（当时 EDT），`arxiv.content/findable` 登记 10-09 00:57:35Z，组合限定 BJT 10-09。另有 [OpenReview 同题身份](https://openreview.net/forum?id=wPqEvmwFEh)，本次页面拦截，未取得 OpenReview 首发时间；不过 10 月稿足以排除本窗首次公开。只在本窗能证实有改理论/实验边界的发表版差异时重开。
- Meta AI Alliance 源是组织启动，不能把规划中的基准、规范写成截至当日可使用的新制度。机构源恢复、重要替换、其余新增候选和后续 Books 均尚未签收；只对本回执的未变化部分复用。
