# Daily Research — 2023-12-07

**规范：** V3
**窗口：** 2023-12-06 ～ 2023-12-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:22:23+08:00

## 1. 结论

恢复当日 arXiv 实榜和 Gemini 的 2023-12-06 技术稿。37 个候选家族均已有确版审阅结果，含 9 个重要修订家族；AlphaCode 2 的 Ch79 窄整合已独立写后，其余为已有覆盖或仅报告。训练时引入模态、读出接口和评价目标不保证同向收益；WhisBERT 的早晚训练工作点、LLaVA-Grounding 的双目标消融给出直接的局部反例。潜变量 CoT 只按已证 arXiv 公告事件收，不声称站外首发。Meta Imagine 原始时钟已到北京时间 12-07，不在此归入。机构原档限制见 §2/5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析带时区 1,451 条；近邻 11-29/12-13，当窗无 RSS 条目。[定点复取](../_sources/daily-20231207/COVERAGE_GOOGLE_SEED.md)在 exact CDX 发现三份窗内 Research 捕获 | 受阻 | 实际正文重放 429 或 TLS 失败；RSS 和 CDX 索引都不是 Research 全覆盖 |
| SRC-ANTHROPIC | [Claude 2.1 长上下文提示](https://www.anthropic.com/news/claude-2-1-prompting)当前迁移页及原官方日级日期；复核模型不变下的提示控制 | 受阻 | 同期 Research/News 精确 CDX 超时，保留已证单条 |
| SRC-GOOGLE-AI | [Gemini 早稿](https://web.archive.org/web/20231206151650id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)、AlphaCode 2、TPU v5p 名字级宣布；DeepMind 四个当日标签已定点核。[Google Research 窗内回放](https://web.archive.org/web/20231205214017id_/https://research.google/pubs/)是目录壳，找到确切列表 JSON 路径 | 受阻 | JSON 的 12-01/08 捕获实播 429、当前原路径 404；Concordia arXiv v1 已越右界，未取当窗官方确版，Cloud 规格属下一窗 |
| SRC-META-AI | [Meta AI 原公告时钟](https://about.fb.com/news/2023/12/meta-ai-updates/)确认窗外，Research 精确 CDX 503 | 受阻 | 仍无同期 Research 目录 |
| SRC-QWEN | [72B-Chat 制品历史与非作者确版](../_sources/daily-20231207/CALIBRATION_INSTITUTION_REVISIONS.md)已落实 SDPA 中间态修订；Audio-Chat 主支近邻夹住本窗 | 受阻 | 1.8B-Chat 历史端点 401、同期博客未闭合，不推机构零 |
| SRC-DEEPSEEK | [具名复取](../_sources/daily-20231207/FOLLOWUP.md#机构恢复尝试) LLM/Coder 三条差分，仅引用署名和语言列表顺序 | 受阻 | 官网 CDX 超时，仓库只覆盖具名历史 |
| SRC-MOONSHOT | Kimi 官方博客精确 CDX 200 空数组；具名仓库查询当窗无记录 | 受阻 | 当期官方发布记录 |
| SRC-TENCENT-HUNYUAN | 用户要求保持暂停，未访问 | 受阻 | 不恢复 |
| SRC-ZAI | ChatGLM3 [#526](https://github.com/zai-org/ChatGLM3/pull/526/files) / [#547](https://github.com/zai-org/ChatGLM3/pull/547/files) 当窗合并、实际差分与输出交接边界已入 §3/4 | 受阻 | 同期 Research 精确 CDX 空，CogVLM 同窗主仓无记录，不推机构零 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)：US 11/12、`has_more=false`，夹住本窗的可读实体为 12-04 PixelLM 与 12-12 Vista-LLaMA；CN 报 12 但无实体数组。PixelLM 窗前作者公开证据、窗内实榜与评价差额见 §4 | 受阻 | US/CN 博客查询空、历史目录 exact CDX 空或 503；不能证明全站无记录或把后更新的目录日期当正文首发 |
| SRC-BAIDU-ERNIE | [千帆 2023-12 变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)首日为 12-07，已定点隔离次窗记录；文心研究博客精确 CDX 空 | 受阻 | 同期文心技术博客，不用变更表替代研究入口 |
| SRC-XIAOMI-MIMO | [小米中期报告 PDF p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)明示 Xiaomi MiMo 首个开源推理模型于 2025-04 推出 | 不适用 | 不外推小米其它团队 |
| SRC-MINIMAX | 官方博客路径当日精确 CDX 200 空数组 | 受阻 | 同期技术档或具名可定日原件 |
| SRC-ARXIV | 两份 [日榜实页](https://web.archive.org/web/20231206043253id_/https://arxiv.org/list/cs/new)三栏 364/43/220；按 [Discovery](../_sources/daily-20231207/DISCOVERY.md) 主题、榜位及停止点查 New/Cross/Replace，具名增量、同族和代表排除见 §3–5 | 已检查 | 限同期 CS 榜及有界主题补检，不将原始计数当通读或全学科召回 |
| SRC-OPENREVIEW | 因潜变量训练 CoT 触发；已定位 [forum a147pIS2Co](https://openreview.net/forum?id=a147pIS2Co) 并对照会方及作者目录 | 受阻 | 论坛为验证页，官方 API/PDF 返回 403，无会前可读原件时钟 |

## 3. 候选与判断

以下只列已处理的家族；首批与代表排除可查[发现记录](../_sources/daily-20231207/DISCOVERY.md#首批准入)和[独立校准](../_sources/daily-20231207/CALIBRATION.md)。追加材料与剩余范围见 §5。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemini 1.0 同期技术稿](https://web.archive.org/web/20231206151650id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf) | 2023-12-06T23:00:00+08:00 | 共同训练合同允许不同模态在同一序列交错，不等于所有模态共用原始编码；3 + 1 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 联合训练](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多模态联合训练) 已分开训练合同与冻结接入；报告无足够公开消融补写 |
| [AlphaCode 2 技术稿](https://deepmind.google/AlphaCode2_Tech_Report.pdf) | 2023-12-06T23:00:00+08:00 | 有限正式 judge 预算下，行为簇去重与簇内评分分别减少提交浪费；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79 候选路线与终验预算](../../../../books/part-07-agent/79-planning.md#subtask-parallelism-与-trial-parallelism-解决的不是同一个等待)，独立写后通过 |
| [Claude 2.1 长上下文](https://claude.com/resources/articles/claude-2-1-prompting) | 2023-12-06 | 固定模型，改变答复开头区分长窗证据命中和回复行为的混杂；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 生产评估](../../../../books/part-02-model/22-long-context.md#生产评估不能只看最大长度)已分开窗口、实际利用和任务表现 |
| [ASPEN v1](https://arxiv.org/html/2312.02515v1) | 2023-12-06 | 多训练作业共驻按例隔离底座、增量和实际 padding 成本；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30 多租户训练](../../../../books/part-04-training-system/30-lora.md#多租户-fine-tuning从共享权重转向复用-backbone-执行)已讲冻结底座合批、adapter/梯度与各作业隔离 |
| [EDM2 v1](https://arxiv.org/html/2312.02696v1) | 2023-12-06 | 训练内控制量级和有效更新、训练后选择 EMA 是独立决策；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 快照与权重轨迹](../../../../books/part-04-training-system/35-checkpoint.md#weight-trajectory-extrapolation-只能产生-checkpoint-proposal)上一段已按同族实现覆盖快照和后验 EMA；Ch24 不另写 |
| [PEFA v1](https://arxiv.org/html/2312.02429v1) | 2023-12-06 | 从重训迁移到邻居分数融合，查询条件决定能否离线编入单索引；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给出索引分工和有限召回证据，不以标准深度或同渐近量授生产 SLA |
| [TRICE v1](https://arxiv.org/html/2312.02179v1) | 2023-12-06 | 按 arXiv New 记录，不认定站外首发；保留逐样本已接受轨迹，使以答案为条件的更新不退化为只训练当轮命中的链；2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch29 的监督数据生产边界可由该窄反侧补充说明；本文不主张持久工程收益或共享写入 |
| [Balance Sparse v2：平滑与自适应权重](https://arxiv.org/html/2301.03573v2#A2.SS12) | 2023-12-06 | 重要修订：分验平滑系数与固定／自适应权重，不重复评分 | 深入完成 | 仅报告：99% 稀疏的局部训练诊断 |
| [Shifted Diffusion Steps v4：五步质量反侧](https://arxiv.org/html/2305.15583v4#A9) | 2023-12-06 | 重要修订：新增 precision/recall，五步双退，不重复评分 | 深入完成 | 仅报告：保已有采样退路 |
| [LongLoRA v2：组宽、训练成本与插值](https://arxiv.org/html/2309.12307v2#S4) | 2023-12-06 | 重要修订：另测组宽、训练资源和插值读回，不重复评分 | 深入完成 | 仅报告：训练证据不当线上延迟或一般上下文 |
| [Statler v3：真机和状态读写消融](https://arxiv.org/html/2306.17840v3#S4.SS3) | 2023-12-06 | 重要修订：给真机对照分母及读写职责的局部反侧，不重复评分 | 深入完成 | 仅报告：限设备、任务和感知/操作条件 |
| [Multimodal Forgetting v4：重置与替代判读](https://arxiv.org/html/2309.10313v4#A2.SS2) | 2023-12-06 | 重要修订：新重置反例和 CLIP 读出，不重复评分 | 深入完成 | 仅报告：不把训练准确率或替代打分当独立泛化 |
| [LATS v2：数值勘误与搜索预算](https://arxiv.org/html/2310.04406v2#S5.T3) | 2023-12-06 | 重要修订：更正 GPT-3.5 题集读数和书面 UCT 公式，补预算反侧，不重复评分 | 深入完成 | 仅报告：不据新公式推实际实现或开放自动行动资格 |
| [DMD v3：Eq. 8 权重勘误](https://arxiv.org/html/2311.18828v3#S3.E8) | 2023-12-06 | 重要修订：误差从乘平均绝对误差改为乘其倒数，不重复评分 | 深入完成 | 仅报告：Ch24 已整合原双 score 与配对回归，不依赖此式，不修改旧稿 |
| [Diffusion Handles v1](https://arxiv.org/html/2312.02190v1#S5) | 2023-12-06 | 以代理深度把中间激活编辑从 2D 接到局部 3D，再回到 2D 引导；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24/25，不把像素对照当真实几何 |
| [Progressive Freezing v1](https://arxiv.org/html/2312.02194v1#S3) | 2023-12-06 | 冻结对应 ViT 层后移除支路 decoder，合计训练与质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28/30，组合实验不分摊到单个改动 |
| [Mixed Posit/FixP v1](https://arxiv.org/html/2312.02210v1#S3) | 2023-12-06 | 按敏感度配少量 Posit4 权重，其他权重及激活 FixP4；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，数值格式不等执行支持 |
| [X-Adapter v1](https://arxiv.org/html/2312.02238v1#S3.SS3) | 2023-12-06 | 训练特征桥使旧插件复用，不等直接跨代挂载；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，保双路径运行与测试范围 |
| [ALEXR v1](https://arxiv.org/html/2312.02277v1#S4) | 2023-12-06 | 抽样对偶块与近端原变量的单环更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch4，理论 oracle 不当训练壁钟 |
| [Harmonizing Global Voices v1](https://arxiv.org/html/2312.02401v1#Sx3.SSx2) | 2023-12-06 | 分开违规标签拟合与地区审核员对解释的偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅防御评价，不推政策正确、部署安全 |
| [Accelerating Learnt Video Codecs v1](https://arxiv.org/html/2312.02605v1#S3) | 2023-12-06 | 在同一全局目标内剪枝，按阶段逐层蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 相邻传输 codec，不是生成 latent |
| [C3 v1](https://arxiv.org/html/2312.02753v1#S5.SS2) | 2023-12-06 | 以逐实例拟合和视频上下文交换解码负担；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 相邻传输 codec，MAC 不当壁钟 |
| [Qwen-72B-Chat 6ec89f8](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/6ec89f8f57aacb87d055c8f81c15674be977b987.diff) | 2023-12-06 | 重要修订：消除空 causal mask 的尺寸依赖，不重复评分 | 深入完成 | 仅报告：Q/K 轴与缓存边界已有，保修复中间态 |
| [ChatGLM3 #526/#547](https://github.com/zai-org/ChatGLM3/pull/547) | 2023-12-06 | 重要修订：演示调用的文本输出与工具回执交接，不重复评分 | 深入完成 | 仅报告：Ch78，版本事实不改正文 |
| [PixelLM v1](https://arxiv.org/html/2312.02228v1#S5.T4) | 2023-12-06 | 同核心此前已有可读项目原件，本次保确版的 decoder、实例损失和 token 预算消融；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不用估算 FLOPs 代时钟或以新正文重记早发机制 |
| [Diversify, Don't Fine-Tune v1](https://arxiv.org/html/2312.02253v1#S4.T4) | 2023-12-06 | 合成池多样化、每步抽样与分域统计需分别兼容；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 的图像配方反侧，不推通用合成料处方 |
| [VaQuitA v1](https://arxiv.org/html/2312.02310v1#S3.SS1) | 2023-12-06 | 训练依问题选帧、主测试均匀选帧，边界不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：无端到端在线抽帧收益证据 |
| [Orthogonal Adaptation v1](https://arxiv.org/html/2312.02432v1#S3) | 2023-12-06 | 指定低秩基的训练约束与融合成本，不能约束整个模型的相互影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30，不外推任意既有 adapter 的可加性 |
| [MUFFIN v1](https://arxiv.org/html/2312.02436v1#S3) | 2023-12-06 | 固定输入扩任务，再独立诊断分类扩展和泛化泄漏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29，不把单数据集配方升级为通用原则 |
| [Creative Agents v1](https://arxiv.org/html/2312.02519v1#S3) | 2023-12-06 | 让可解释的想象目标和环境可执行性分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79，有限模拟器与评审一致率 |
| [Machine Vision Therapy v1](https://arxiv.org/html/2312.02546v1#S3) | 2023-12-06 | 估计混淆找易错样本，分开诊断、伪标签和适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目的域数据已参与适配，不称零样本 |
| [Weakly Supervised Detection v1](https://arxiv.org/html/2312.02798v1#S3) | 2023-12-06 | 对正常参考激活做群体质量审计，分开精度、召回与答案真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 的防御评价边界，不含规避或操控 |
| [Rank-without-GPT v1](https://arxiv.org/html/2312.02969v1#S5) | 2023-12-06 | 分开弱教师组序、滑窗和人工标注缺失导致的排名变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76，不报通用排序更优 |
| [WhisBERT v1](https://arxiv.org/html/2312.02931v1#S4) | 2023-12-06 | 同一文本模型增加音频与联合目标，早期与末期的任务排序反转；2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch23，未控制同 FLOPs 或单一模型目标 |
| [StoryGPT-V v1](https://arxiv.org/html/2312.02252v1#S4.SS3) | 2023-12-06 | 固定融合目标比较字幕与视觉交错，另算表示粒度引发的历史状态成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/24，动画人物数据和端到端配方不同 |
| [Representational Similarity v1](https://arxiv.org/html/2312.02730v1#S3) | 2023-12-06 | 验证跨模型表示相似性对任务和度量的不变性；2 + 1 + 3 = 6 | 标准完成 | 仅报告：相似度不构成组件可替换证据 |
| [LLaVA-Grounding v1](https://arxiv.org/html/2312.02949v1#S3.SS6) | 2023-12-06 | 反传 grounding 梯度时，指代定位与纯对话评价可能不同时提高；2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch23/26，不能由 IoU 推动作或零退化 |

## 4. 证据与知识整合

### [Gemini 1.0 同期技术稿](https://web.archive.org/web/20231206151650id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)

§2、Fig. 2 与 §4–5：初版 32K decoder 系列接收交错文本、视觉和音频位置；视频取帧进入窗口，音频经 USM 特征而不只转录为文本，输出图像使用离散 token。作者明确让文本、图像、音频、视频参与共同训练；这不消除各模态 encoder，也不证明每个 API 都开放所有输入/输出。§4 只公开数据族、筛分及后期提升领域权重的方向；缺确切配比和同规模可复核的端到端冻结对照。§5 的多套跨任务结果与 §5.2 质性案例支持可行性，不识别原生联合适配的独立贡献或规模、数据、算力、读取格式的作用。官方初版 §3 指 v5e/v4、Ultra 大规模用 v4；不把另一发布的 v5p 投给 Gemini 训练。Ch23 已解释 native 为训练约束、不等于零初始化或取消 encoder，且保存冻结 encoder + projector 作为数据/成本条件下的替代，无新机制需改书。

### [AlphaCode 2 技术稿](https://deepmind.google/AlphaCode2_Tech_Report.pdf)

pp. 2–3 / Fig. 1：Gemini Pro 多微调策略各分一部分采样份额；每题至多百万 C++ 候选。编译和题面样例约筛去 95%，其余在生成的输入上运行，以输出行为形成签名；从十大簇各保留由另一个 Gemini Pro 微调评分器选中的代表，再交正式 judge。旧 [AlphaCode §4.5–4.6](https://arxiv.org/pdf/2203.07814v1)已有公共样例过滤、行为聚类和每大簇一个代表；新版增量主要是独立学习的簇内正确性评分及与新 policy/数据的组合，不把聚类重记为首创。p. 3 的 12 场、77 道题、每题百万候选/最多十份提交，对应作者 43% vs 25%；pp. 4–5 的排名含模拟时间罚则和采样曲线，不能当人机同设备、同墙钟或只换 scorer 的因果比较。新增代价包括所有生成样本、编译及筛弃执行、测试生成、回放和评分。行为相同只表示在生成的测试集未区分，不等价于语义和正确性。Ch79 只整合行为簇预算、簇内排序及独立终验的分责，主对话保存后[独立写后通过](../_sources/daily-20231207/BOOKS_POST_ALPHACODE.md)。

### [Claude 2.1 长上下文](https://claude.com/resources/articles/claude-2-1-prompting)

原实验是向 200K 材料插入单句，再用预填答复首句要求先定位相关证据；同一模型同类题上作者报道 27%→98%。另一个内容相合的真实原句在洗牌后的论文集位置可读出，也不是相同的人工针分布；作者在调整后提到该示例 90–95%。这支持“答复控制能改变合成测试准确率”，不支持可辨的内部检索率、每个位置或任务的稳定效果，也不披露独立测试分母、置信区间和失败拆分。报告无新窗口架构；Ch22 已要求按位置、单点/多证据、内容冲突、拒答及显式回读分列，无须叠加历史指标进书。

### [ASPEN v1](https://arxiv.org/html/2312.02515v1)

§4.1–4.3 / 式 2：融合样本并保 LoRA id，用一份冻结底座对合批输入做主乘，再按 id 汇合各自低秩分支，训练更新不回写共享底座。对比多个进程各驻一份底座，节省的主要是重复底座，不是各作业的增量、激活或优化器状态。§5 的按长度合批与估计须守各作业训练顺序，Fig.5 的全量按长度排序有收敛反侧，不能把 padding 节省当免费。§6.2 Figs.8–9 的约 +20% 是有效非 padding token/s，和摘要约 +17% 不合并；约 53% 节省对应 A100 相同并发下重复底座基线，不是通用内存或单作业吞吐。`TRAIN-LORA` Ch30 已覆盖各作业 optimizer/step、冻结底座 GEMM、adapter ID/梯度、异长 padding 与隔离退路，[独立复核](../_sources/daily-20231207/EVIDENCE_REVIEW_TRAINING.md)未提出新书稿段。

### [EDM2 v1](https://arxiv.org/html/2312.02696v1)

§2 / 表 1 的 ImageNet 512 无 guidance，50K 随机样本比训练集且每格取三次最小：初始 8.00，架构简化后 6.96，保护可学层量级后 3.75，续做有效学习率控制 3.02，移除组归一化及改固定层到 2.56。是连续配置，不能把整体改善归某一个公式，也不能从 110.4→102.2 GFLOPs 推训练墙钟。§3.2–3.3 / Figs.4–5：训练中留不同平均曲线的参数快照，文中约每 800 万张；事后拟合的是目标时间权重曲线，再将同一组合系数作用于参数，不是对参数反拟合训练目标、从末态重建任意历史或恢复 optimizer。快照密度、离线 I/O 与拟合误差仍付费，配置 B/G 的按张量和共用 EMA 反侧也不授每层普适比例。`TRAIN-CHECKPOINT` Ch35 已按同族官方实现覆盖目标步、曲线、系数、精度、I/O 与重新验收；Ch24 只是生成质量消费者，见[独立复核](../_sources/daily-20231207/EVIDENCE_REVIEW_TRAINING.md)，不复制写入。

### [PEFA v1](https://arxiv.org/html/2312.02429v1)

§3/式 6、8：XL 在查询时通过近邻及稀疏关联加 passage 分数，需要 query/passage 两索引；XS 离线把相连查询聚合进 passage 向量，只保一索引。T2 的 NQ-320K Recall@10/100：本集全参微调的 DPR-base 70.68/85.19，PEFA 不再更新其参数，XS 83.45/92.22、XL 84.65/92.07，无一方全支配。T3 Trivia-QA 属另一人口，未在该数据集微调的同名底座 Recall@20/100 60.69/73.80，XS 82.97/91.06，XL 78.76/89.62，不并表。§4.4 的超参消融不消除标注、库更新与查询读取成本；不从同渐近阶推相同尾延迟或答案正确性。[首批剩余项独立回执](../_sources/daily-20231207/EVIDENCE_REVIEW_FIRST_REMAINING.md)。

### [TRICE v1](https://arxiv.org/html/2312.02179v1)

§2、算法 1：用已知答案约束 rationale 的接受，从更新中的模型提议新轨迹；拒绝时保留该训练样本的上次接受轨迹，而非丢掉本轮未命中的样本。控制变量用提议的得分梯度校正，不是给每条轨迹加人工标签。表 1 同三条 Q-R-A 初始化下，加控制变量的 BBH greedy 为 73.4→76.7，自一致为 75.2→77.6；表 2 GSM8K 的拒绝采样 77.9/87.0 反高于 bootstrapped 加控制变量的 74.7/82.3，不能从图 2 的早点收敛推最终质量普遍更好。方案仍要付提议、答案核对、样本轨迹缓存、训练与自一致评测费用；最终答案正确不证解释可信。该窄证据不上升为监督训练通用建议，不改 Ch29。

### [Balance Sparse v2：平滑与自适应权重](https://arxiv.org/html/2301.03573v2#A2.SS12)

Replace #441。[v1](https://arxiv.org/pdf/2301.03573v1) 已有参考梯度、平滑和与 Adam 对照，不重复评分。v2 App. B.12–13/Figs. 30–31 把两问分开：VGG-C/CIFAR-10、99% 稀疏的训练曲线里，从默认 0.3 改到 0.05/0.5/0.9 差别小；改用固定权重则有只在早期落后，也有全段慢。这不支持所有稀疏度共用默认值或自适应必快；参考梯度、估计和稀疏更新都计费。仅报告补充诊断。

### [Shifted Diffusion Steps v4：五步质量反侧](https://arxiv.org/html/2305.15583v4#A9)

Replace #475。[v3](https://arxiv.org/pdf/2305.15583v3) 已有采样时步移位；v4 的 ADM/CIFAR-10 T7 才补 precision/recall 双轴。DDIM→TS-DDIM 在 5 步为 0.59/0.47→0.57/0.46，**两项都退**；10 步 0.62/0.52→0.62/0.55，20 步 precision 持平而 recall +0.03，50 步一降一升。搜索时钟和正式采样成本另计，分布代理不认证单张真值或跨域。只报告新版边界，不改 Ch24。

### [LongLoRA v2：组宽、训练成本与插值](https://arxiv.org/html/2309.12307v2#S4)

Replace #528。[v1](https://arxiv.org/pdf/2309.12307v1) 已有移位稀疏注意力用于微调，推理仍可用密集因果注意力。v2 的 PG19 validation 16,384 长度组宽对照，密集／1/4／1/8 PPL 7.82／7.86／7.98；Fig. 4 的 7B 由训练 32K 不再训练插值到 48K，33–45K passkey 60–90%（每长度 10 次），不等通用有效上下文。T12 用 8 A100、单卡 batch 1、累积 8、1,000 steps、FA2/ZeRO2，32,768 时 full／LoRA／LongLoRA 为 39.8／36.5／24.6 小时与 68.8／46.5／46.4 GB；无 FA2 的 T13 不合并。训练节省不等推理时延，仍保密集推理预算，只报告。

[三项实际独立证据](../_sources/daily-20231207/REVISION_REVIEW_THREE.md)仅覆盖这些重要修订；不重计父版方法或生成新评分。

### [Statler v3：真机和状态读写消融](https://arxiv.org/html/2306.17840v3#S4.SS3)

v2 已有 UR5 定性轨迹，v3 新增 10 个 UR5 episode：Statler 整轮／逐步 40%／70%，CaP 20%／46%。TIII 是另一组模拟、每领域 20 个 episode；分离读写和统一提示不只改变模块，Auto 前两域更好、重量域更差。失败可能来自感知、操作、读错或错写继承，不能从真机小样本推物理安全。仅报告。

### [Multimodal Forgetting v4：重置与替代判读](https://arxiv.org/html/2309.10313v4#A2.SS2)

v4 App. B.2/Figs.8–9 在受测 ResNet18 重置分类头或优化器/学习率后仍见旧类退化，纵轴是训练准确率，非 held-out。App. D.4 加 CLIP 文本嵌入匹配读出，T7 LLaVA-7B-v0 的 CIFAR-10 三轮 linear→LoRA，本域 92.25→94.59 而 CIFAR-100 34.77→6.06；不可与原 EMT 拼分，D.1 EMT 随机抽训练划分 20%。特征匹配还能给语义错误的输出判正确，故不替真实验收，仅报告。

### [LATS v2：数值勘误与搜索预算](https://arxiv.org/html/2310.04406v2#S5.T3)

GPT-3.5/HumanEval Pass@1 在 T3 由 86.9 修为 83.8；两版 GPT-4 94.4 不变、不混任务。§3.2/Eq.1 明确 UCT 项为平均值，不能据书面更正推旧代码真的多除一次。App. C 的宽深变更有 EM 反侧；T7 66.65/70.60/84.05 为 LATS/RAP/ToT **成功轨迹条件下**展开节点，非总体 token 或等成本结果。仅报告。另 #607 Nash LFHF v1→v2 只改相关工作引文，不重复计；见[四组确版独立回执](../_sources/daily-20231207/REVISION_REVIEW_FOUR.md)。

### [DMD v3：Eq. 8 权重勘误](https://arxiv.org/html/2311.18828v3#S3.E8)

Replace #602。[v2 Eq. 8](https://arxiv.org/html/2311.18828v2#S3.E8)的扩散系数乘空间和通道上的平均绝对误差，v3 改乘其倒数；在扩散系数不变时，对误差大小的加权方向相反，不是换行或断字。双版本 PDF/HTML 均支持文字勘误，但表格与双 score、配对回归主机制未因此获得新实验，不推旧实现、性能差额或零误差处理。Ch24 原段未采用 Eq. 8，不写 Books。[独立确版对读](../_sources/daily-20231207/FINAL_REVIEW_SAMPLING.md)留修正依据。

### [Diffusion Handles v1](https://arxiv.org/html/2312.02190v1#S5)

#23 §§5–7：无需重训，仍需反演、估深和逐次引导。§6 合成集 50 场景，定量用 10 场景及合成深度，SAM 掩码 IoU 0.87 对 Zero123 0.59，是 2D 指标；回转 LPIPS 0.22 对 0.30 含不动区域。大变换及反遮挡仍失败，不授真实占据或视频一致性。

### [Progressive Freezing v1](https://arxiv.org/html/2312.02194v1#S3)

#26 §4 T1：单 V100 32 GB、100-epoch ViT-B/HOG ImageNet-1K，预训 48→42 GPU 小时，微调 Top-1 83.2→82.5、Top-5 96.6→96.2；取主表而非摘要，T2 跨论文估算不采。组合还改各层 warmup，冻结不免前向，不推多卡速度。

### [Mixed Posit/FixP v1](https://arxiv.org/html/2312.02210v1#S3)

#40 §§III–IV：量化感知重训，混合 MAC 的累加位宽示例为 24 vs 18。T2 GPT-2 WikiText-2 loss：FP32/FixP4/Posit4/mixed 3.40/5.9/3.45/4.26；BERT MNLI mixed 80.0 介于 77.2 与 83.7。45 nm 单 MAC 估算与假定 MAC 不超过系统能量 10% 的估算不同，无实际端到端硬件结论。

### [X-Adapter v1](https://arxiv.org/html/2312.02238v1#S3.SS3)

#62 §§3.3/4.2–4.5：先后对齐 latent，旧 decoder 特征通过映射桥进入冻结新版。T2 五名评估者对受测 SD1.5→SDXL ControlNet 条件保真给 3.92，SDEdit+SDXL 2.46，旧模型 4.21；§4.5 IP-Adapter 仍可能失身份，没有线上成本证据。四项见[独立确版](../_sources/daily-20231207/CALIBRATION_NEW_SHAPES.md)。

### [ALEXR v1](https://arxiv.org/html/2312.02277v1#S4)

#374 §§3–5、6.3：耦合有限和复合目标不必全块更新或套内环。CVaR 比较中 SMD 迭代界较好，但单步为 O(n) oracle；该对比的 ALEXR/OOA 单步为 O(1)，彼此差距仍依赖条件。§7 下界只限指定随机一阶算法、实例和内批量，无一般非凸、RL、训练壁钟保证。

### [Harmonizing Global Voices v1](https://arxiv.org/html/2312.02401v1#Sx3.SSx2)

#381 用内部预筛 podcast 片段，主标注地区为美英澳加；澳洲评估本地模型 AUC 0.918 对英国模型 0.925，未证本地更好。解释盲排另以每地区 20 条、英美各 3 人、澳加各 2 人比较，不能与分类分母相混，不采内容实例、操作或规避。

### [Accelerating Learnt Video Codecs v1](https://arxiv.org/html/2312.02605v1#S3)

#391 T I DCVC-HEM 目标稀疏度 75%：MAC 2.55T→0.84T，HD P 帧 519→265 ms（RTX 3090，含 i7-12700 算术编码，不含磁盘 I/O）；UVG/MCL-JCV BD-PSNR 少 0.24/0.29 dB、BD-rate 多 10.9%/11.51%。T II 25% 时全蒸馏 BD-rate 增 0.89%，稍好过逐层的 0.90%，不授全面支配。

### [C3 v1](https://arxiv.org/html/2312.02753v1#S5.SS2)

#396 COOL-CHIC 已有逐实例拟合；新证据是量化感知优化加视频局部上下文的工作点。UVG-1k 七个 HD 视频，以 RGB PSNR 评估，约 4.4k MAC/pixel 与 VCT 率失真相近，仍弱于 HiNeRV/MIMT；V100 的 29–457 秒/千次跨配方，不是同尺寸倍率或全量编码时间。[Cross 独立原件](../_sources/daily-20231207/CALIBRATION_CROSS.md)另记 #383/#400 排除。

### [Qwen-72B-Chat 6ec89f8](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/6ec89f8f57aacb87d055c8f81c15674be977b987.diff)

官方主支时钟 03:36:11Z。限非 Flash torch SDPA、非量化 cache 且有外部 attention mask。Q/K 不等时无 causal_mask；改读 key_size 避免访问空对象，却尚以 K 填 Q 轴。12-07Z 的 c23acd5 修 Q 轴，只作本日的失效反证，不冒称 decode 完整修复，未运行。

### [ChatGLM3 #526/#547](https://github.com/zai-org/ChatGLM3/pull/547)

[#526](https://github.com/zai-org/ChatGLM3/pull/526/files) 02:32:30Z、[#547](https://github.com/zai-org/ChatGLM3/pull/547/files) 09:05:15Z 两个实际合并在同窗，归同一制品族：前者分开普通流式文本与加入工具结果后的另一轮答复，后者用空占位替换内建派发。流式回复不能证明工具已执行、回执有效或动作已授权；本地 prefix 配置默认仍 128，不另计贡献。两项见[机构非作者确版](../_sources/daily-20231207/CALIBRATION_INSTITUTION_REVISIONS.md)。

### [PixelLM v1](https://arxiv.org/html/2312.02228v1#S5.T4)

12-05 BJT 作者公开仓两次 PushEvent 接固定 README 已有多尺度 token、pixel decoder、MUSE，不将这些当本窗首次公开。新增 Table 4 在 7B/MUSE val 无融合与细化→两者都有是 gIoU/cIoU 39.9/48.0→42.6/50.7；每组 3→4 token 有 gIoU 上升、cIoU 下降。附录 FLOPs 是固定 512 生成 token 的估算，不是实测时钟。Seed 当代目录项不能替代源码公开回执；只报定量分母和既有机制的取舍。[确版与同族核](../_sources/daily-20231207/CALIBRATION_PIXEL_DIVERSIFY_VAQUITA.md)。

### [Diversify, Don't Fine-Tune v1](https://arxiv.org/html/2312.02253v1#S4.T4)

不微调图像生成器，但仍训练识别器；解类别歧义、扩上下文/风格、真实与合成共同训练、CNN 分域 BN 分开计。T4 固定 2.4M 合成加真实，ResNet-50 共享→分域 BN 的 ImageNet-val 78.32→78.93；附录固定总量的混合提高该验证集，纯风格数据反在 Sketch/Rendition 略好。不将标准条件外推到净节省、ViT 或 LLM 造数。

### [VaQuitA v1](https://arxiv.org/html/2312.02310v1#S3.SS1)

训练时混合均匀帧与问题相关帧，主测试为成本回到均匀抽帧；采到的帧才参与特征融合。Table 2 固定特征对齐、禁用提示，增数据对齐使 MSVD-QA 70.8→74.4、ActivityNet-QA 47.4→47.7，均用 GPT-3.5 代理判分。补件推理改抽帧只有定性片例，无同预算端到端对照，不推补回未观察事件。

### [Orthogonal Adaptation v1](https://arxiv.org/html/2312.02432v1#S3)

训练时固定输入侧低秩基，在同底座合并；抽列可能重合，不等全网络独立。12 个扩散身份各 16 图的受测组合，Table 2 ArcFace .745 对 FedAvg .706、梯度融合 .717，合并不足 1 秒对梯度融合约 15 分钟；单身份仍需训练。Text Alignment 原值和差值列矛盾，不使用差值。[非作者确版](../_sources/daily-20231207/EVIDENCE_REVIEW_NEW_COMPOSITION.md)。

### [MUFFIN v1](https://arxiv.org/html/2312.02436v1#S3)

同一输入扩任务，与从任务扩输入区分；复配及分类扩展不是同一步。T5-3B/SuperNI 验证同 11.5k，Table 5 加分类扩展时该类 EM 29.77→32.77；Table 2 在 BBH 是 14.25 对 Self-Instruct 20.53。平均嵌入相似度不能排除个别同源问题或预训练污染，作者造数 API 账不是端到端数据成本。

### [Creative Agents v1](https://arxiv.org/html/2312.02519v1#S3)

想象目标为控制器提供参考，而非执行回执；Minecraft 的实心房屋及不可放置结构显示差距。20 条指令上目标模态和控制器一起变化不能单归视觉；49 位人评者的多数偏好与 GPT-4V 成对一致 62.5%，功能维度一致 52% 不是任务成功率，也不推真机行动。

### [Machine Vision Therapy v1](https://arxiv.org/html/2312.02546v1#S3)

估计混淆选易错类，从具名样本取得冻结 MLLM 的改判，再适配视觉读出。Table 5 的 ViT-L/MNIST：CLIP 76.4，未微调改判 53.0，再微调 79.2。目的域一部分已供适配，最后独立测试；选例、模型调用、训练及换诊断器的失败反侧另计。[非作者确版](../_sources/daily-20231207/CALIBRATION_NEW_EVAL_AND_RETRIEVAL.md)。

### [Weakly Supervised Detection v1](https://arxiv.org/html/2312.02798v1#S3)

正常参考选定后比较测试群体，评价仍用标签和 10% 异常混合。Table 1 的 OPT 第 24 层十次集合平均 precision/recall .693/.418，监督基线 .274/.752；BERT 第 12 层没有同样精度优势。只作防御测量：参考污染、分层、访问成本和误报需独立验，不能判断每条答案真值或作因果定位。

### [Rank-without-GPT v1](https://arxiv.org/html/2312.02969v1#S5)

先 pointwise teacher 排组，再教 listwise 读出。固定 RepLLaMA top-100，DL-20 补标 listwise 71.7、pointwise 76.2 nDCG@10；DL-19 同一 listwise 因补标由 73.0 变 75.2，不是重训收益。Fig.5 的窗口重叠与块边界改变候选曝光；同召回深度不代表相同调用或时钟。

### [WhisBERT v1](https://arxiv.org/html/2312.02931v1#S4)

100M 英文转录词加配对语音，从头训音频支路。Fig.1 第一轮时 MM 在 11/17 项领先，五轮 Table 1 反为 text-only 在 12/17 项赢，ellipsis 仍是 83.14 对 88.68%。固定文本量不等固定目标、FLOPs 或音频质量；导言不能替代对应训练时点的表。ACL 同核心正文与公开时钟边界见[独立同族核](../_sources/daily-20231207/CALIBRATION_WHISBERT.md)。

### [StoryGPT-V v1](https://arxiv.org/html/2312.02252v1#S4.SS3)

角色条件与 LLM 对齐分开训练；Table 4 固定融合 embedding 时仅字幕→图文交错，Char-Acc 71.77→87.96、FID 24.79→21.71；相同交错下换融合则角色指标变好而 FID 略差。Fig.6 的 80 GB A100 整方案对比含四个视觉 token/帧与全 latent 历史的差别，不单归压缩或支持一般视频理解。[非作者代表复核](../_sources/daily-20231207/CALIBRATION_REPRESENTATIVE_DELTAS.md)。

### [Representational Similarity v1](https://arxiv.org/html/2312.02730v1#S3)

固定所测 7B 模型与表示抽取，Winogrande 与 HumanEval 的模型对相似度热图平均 Spearman 0.34，并且 GPT-J 的相对位置因任务与度量变化。评价先绑定任务、表示读出及所保不变性；相关性不签模块替换、参数融合或因果机制。

### [LLaVA-Grounding v1](https://arxiv.org/html/2312.02949v1#S3.SS6)

T14 比较是否切断从 grounding 到 LLM 的训练梯度：保留时 grounded F1 35.1→43.2、召回增加、精度及 chat All 下降，43.2 对应 T4 的 30 图列，不移作 1000 图结果。T12 要求出定位还是纯文本是另一种输出协议对照。聊天、定位与真实动作各自验；当前不支持改 Ch23/26。

## 5. 缺口与下一步

- **筛选收束：** [第二轮 New](../_sources/daily-20231207/DISCOVERY.md#第二轮-new-原榜题摘)的具名后续、[四项 Cross](../_sources/daily-20231207/CALIBRATION_CROSS.md)、[两项机构修订](../_sources/daily-20231207/CALIBRATION_INSTITUTION_REVISIONS.md)、#441/#475/#528/#497/#526/#538/#602 的可采差额已回填；#607、#32 等代表排除依据见[分层复核](../_sources/daily-20231207/FINAL_REVIEW_SAMPLING.md)。WhisBERT 的 ACL 资料只有月、会期和 DOI 建档日期，未证明窗前同核心公开，仅以可定时公开正文重开该家族。
- **机构终态保留：** [Google/Seed 实际复取](../_sources/daily-20231207/COVERAGE_GOOGLE_SEED.md)未恢复同期目录范围。Google 只在取得可读的原列表载荷或同等同期目录、带可信公开时钟的 Concordia 等官方稿/制品时重开对应项；Seed 只在取得缺失实体及同期官方 Research/Blog 或具名可定日原件时重开覆盖，更早完整的 PixelLM 评价只重判已采用差额。其余机构按 §2 与[具名恢复条件](../_sources/daily-20231207/FOLLOWUP.md#机构恢复尝试)定点重开；例如 OpenAI 需能重放具体 Research 捕获，混元保持暂停，未授权前不查询。缺档部分不支持额外正面证据、Books 或无遗漏断言，已核具名材料权限不变。
- **外部恢复条件：** [后续记录](../_sources/daily-20231207/DISCOVERY.md#证据与时钟后续)记 TRICE 作者仓库较早提交已含主算法、指向同一论坛，但提交日不能证当时对外可读；如取得 `2023-12-05T16:00:00Z` 前可公开访问的同核心论文／论坛 note 或早期 notebook 的可验证发布时钟，按各自公开内容复核去重及 v1 净增量，不用缺证作不存在。TPU v5p 只保当窗名字级宣布；详细规格页原字段落下一窗，不借该页支持本窗新技术证据。
- **分批证据与 Books：** ASPEN、EDM2 [独立复核](../_sources/daily-20231207/EVIDENCE_REVIEW_TRAINING.md)已核已有覆盖，分别为 Ch30、Ch35，无共享写入。AlphaCode 2 的 Ch79 差额[独立写前](../_sources/daily-20231207/BOOKS_PRE_ALPHACODE.md)通过，主对话写入，非写者[实核正文及相邻段](../_sources/daily-20231207/BOOKS_POST_ALPHACODE.md)通过；不代整日复核。
- **不属于本窗：** Meta AI 公告明确北京时间 12-07，交下一发布日按原件与机制独立判断，不在此处计候选。

## 6. 复核

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`（非报告作者、非 Books 写者）。

结论：通过

- **窗口与覆盖：** 用报告日的前一完整北京时间自然日（2023-12-06），复算两份实际 CS 日榜的 SHA 和 627 个同序位置（364 New / 43 Cross / 220 Replace），核 14 个每日来源行及实际触发的 OpenReview。Google、Seed、OpenAI 的未恢复原档按 §2/§5 隔离，Meta 和 TPU 规格不跨日合并，混元未访问。榜的全数比对不是题摘或全文通读。
- **证据和排除：** 实际逐项核 §3/§4 的 37 个家族（9 个重要修订），复用 [首批准入](../_sources/daily-20231207/CALIBRATION.md) 与各组独立精确证据，核最后合入保持 PixelLM 早发去重、VaQuitA 只证训练选帧、WhisBERT 早晚反转、LLaVA-Grounding 不混 30/1,000 图。覆盖具名高信号与 [分层样本](../_sources/daily-20231207/FINAL_REVIEW_SAMPLING.md) 的 6 个 New、2 个 Cross、4 个 Replace 边界；未逐篇检查所有普通排除。DMD #602 已以实际 v2/v3 Eq. 8 更正并记重要修订，不改前窗或重评分；#605/#607/#627 无相应新增证据，不重计。
- **Books 与校验：** 对照 §5 写前/写后回执与 Ch79 实际正文及双侧，唯一写入 `SF-2023-GOOGLE-ALPHACODE2` 把行为分组、簇内评分和外部终验分开；其余无共享正文待写。V3、本地链接和空白检查通过；机器结果只验证格式与一致性，不替代上述判断。
