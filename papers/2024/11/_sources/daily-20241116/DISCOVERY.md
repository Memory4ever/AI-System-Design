# 2024-11-16 Daily：来源与筛选

检查于 2026-12-02（北京时间）。报告只覆盖 2024-11-15 的北京时间自然日。

## 公告依据与扫描停止位置

- [arXiv 官方 CS 公告的 2024-11-15 历史快照](https://web.archive.org/web/20241115023719id_/https://arxiv.org/list/cs/new) 返回 HTTP 200、1,685,870 bytes，SHA-256 `65bc175294a7ed8eee7585641f2f2560aae6a665ea19a818bf90c5ea2da52c3a`。原页显示 `Friday, 15 November 2024`，575 条含 312/312 新稿、54/54 交叉分类、209/209 替换；同页、无需翻页。列表含题名、摘要、分类、新稿/替换分段。这个总数是原始 CS 条目而非专题筛选数。以 [2024 年原版公告日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) 解释原始日标签：本批周四美东标准时晚间公告，在北京周五；快照 UTC `02:37:19` 是北京 11-15 `10:37:19`，不是实际公告时刻。论文页的 `Submitted` 只作版本核对，不能代替公告。
- 对源页限定 `cs.CL/LG/DC/AI` 的 model/token/optimization/post-training、long-context/KV/serving/MoE/communication、agent/planning 和评价；补 `cs.CV/RO` 的 VLM、生成、世界模型和机器人策略，`cs.AR/PL/OS/PF` 的 accelerator/compiler/runtime/measurements，`cs.IR/MA` 的 RAG、tool routing、多 Agent；同时浏览同窗旁支的相关标题，补到不是常见术语但实质相关的损失、频域生成等命中。解析 ID、题名、主题与段落，同 ID 归并；按问题读完整相关题摘，不把 575 个原表条目变成逐项关闭队列。替换与新稿分开；公告页无版本号时先关联历史版本，再对具名相关项核受影响的差异。没有使用 Catchup。
- 原事件只查官方源与必要的作者副本；对有具名早稿信号的材料才用 [OpenReview 原 API](https://api2.openreview.net/notes/search?term=ClevrSkills&content=title&limit=5)，取 exact root 的 `odate`、当前 `readers=everyone`、作者和摘要/正文同核。不使用 `cdate`，没有日期的 CoRR 抄录项不提供早稿日期。用户暂停的 source family 未主动定位，未复取其 ID 正文或镜像。
- [Qwen 英文 RSS](https://qwenlm.github.io/blog/index.xml) 的确切 `<link>` `https://qwenlm.github.io/blog/qwen2.5-turbo/` 对应 `<pubDate>Fri, 15 Nov 2024 00:00:03 +0800</pubDate>`；[英文公告正文](https://qwenlm.github.io/blog/qwen2.5-turbo/)与[中文公告](https://qwenlm.github.io/zh/blog/qwen2.5-turbo/)同一事件。stop：相邻前项 Qwen2.5-Coder 11-12；后窗的 2025-01 开放 Qwen2.5-1M 不是该 API 版本。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml) exact `OpenAI en France` 分类 `Company`，`Fri, 15 Nov 2024 00:00:00 GMT` 即北京 11-15 08:00，[原公告](https://openai.com/index/openai-en-france)是开设办公室，无研究增量。相邻 RSS 项 11-13 Estée Lauder/11-19 Rox 均在窗外。
- [Anthropic Research](https://www.anthropic.com/research)、[官方 News 时间列表](https://www.anthropic.com/news?subjects=alignment) 及 [Alignment Science 日期索引](https://alignment.anthropic.com/) 查 11-15 前后产品/研究。News 近邻 11-14 developer-console 提示优化、11-22 与 AWS 公告，月级页面不能证明各篇的公开日；只用已定位原页的明确日期。具体同窗跨时区命中另记，不把整月索引当零结果。
- Google 查 [DeepMind 历史新闻页](https://deepmind.google/blog/page/8/)、[Google Research 发表目录](https://research.google/pubs/)与官网限定 11-14～16 检索。前者同月指向科学类内容，后者未定位新的独立官网长文；不同月份时间序列和arXiv题摘不能证明缺项不存在。仅隔离身份无法与用户暂停项分开的候选，不据此清空可分的 Google 研究。
- Meta 查[官方 publications 第12页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12)近邻 11-14 定理证明综述、11-19 latent preference decoding、11-20 compact safeguard；另核 [FAIR 新闻目录](https://ai.meta.com/blog/?page=10) 2024-11 相关窗口，近邻 11-19 [Open Catalyst](https://ai.meta.com/blog/open-catalyst-simulations-experiments/)是科学应用并在窗外。目录日期不能替代各论文首公开。
- [DeepSeek 官方 API News 11-20](https://api-docs.deepseek.com/news/news1120/) 与[变更日志](https://api-docs.deepseek.com/updates/)回查 2024-11：11-20 R1-Lite-Preview 为窗后，[2025-01 R1](https://deepseek.com/en/news/deepseek-r1/)不是该版本。对本窗未见新的官方模型/推理公告；不称覆盖私有消息或整年论文。
- Moonshot [Kimi 变更日志](https://platform.kimi.com/blog/posts/changelog)中 11-04 cache 全量开放和 12-02 管理条目包夹；[开放平台 Blog](https://platform.kimi.com/blog)和 [MoonshotAI](https://github.com/MoonshotAI) 为窄佐证，11-15 内未找到独立新技术文档。
- Z.ai [官方 Research](https://www.zhipuai.cn/zh/research)与[官方历程的 2024 日期段](https://www.zhipuai.cn/en/about)；记录 AutoGLM 10 月、GLM-Zero 12 月，另定点 [Z.ai 代码组织](https://github.com/zai-org)与[版本说明](https://docs.z.ai/release-notes/new-released)，目录未提供完整的 2024-11 日级档案。没有把检索不足写成零候选。
- Seed [官方论文目录](https://seed.bytedance.com/en/public_papers)英文 2024 第 0 页，有 20 项、下一页 token `20`；倒序靠近窗口的是 ID `166` / `1732032000000`（北京 11-20 00:00）和 ID `157` / `1731427200000`（北京 11-13 00:00）；读到窗口以下即停止。2024 英文 [Blog](https://seed.bytedance.com/en/research)第 0 页最近相关项北京 12-12、10-11 包夹；次页无补充历史条目。本窗没有该两目录标为 11-15 的研究发布。公示日期与论文 v1 仍单独确认。
- 百度 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[千帆](https://cloud.baidu.com/product/qianfan.html)官方 2024-11 版本邻接 11-14、11-20；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)用于限定技术报告与公开实现线索。当窗目录未见原始技术材料；更晚 4.5 报告不外推。
- 小米 [MiMo 作者仓](https://github.com/XiaomiMiMo/MiMo)的首轮 2025 年发布在本窗之后，按当时该材料源尚无归档处理，不据此断言小米不存在任何 AI 工作。
- MiniMax [官网 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)及 [官方新闻近邻](https://www.minimax.io/news/video-01)，补检 2024-11-14–16；[服务条款](https://chat.minimax.io/doc/terms-of-service.html)的 11-14 修改只是 URL/数据与条款文本，不是模型机制；[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)在 2025-01。官网没有公开完整逐日技术目录，结论仅限可见窗口切片。

## 非当窗首次公开的同核线索

| arXiv 事件 | 早稿或独立 artifact 依据 | 归属 |
| --- | --- | --- |
| `2411.08954` Direct CM；对照 ODE 误差与 sample quality | [OpenReview `2p4ES8QPUi`](https://openreview.net/forum?id=2p4ES8QPUi)，`odate=1728563138278`，`everyone`，同题同作者、共同 Direct CM 与 ODE 误差/质量反向对照 | 北京 2024-10-10；arXiv 非首发 |
| `2411.09009` Cut Cross-Entropy；GPU 端不物化完整 vocab logits | [OpenReview `E4Fk3YuG56`](https://openreview.net/forum?id=E4Fk3YuG56)，`odate=1728008565725`，`everyone`，同题同作者、核心流式 logsumexp 与梯度路径一致 | 北京 2024-10-04；arXiv 非首发，代码新增事件另判 |
| `2411.09052` ClevrSkills；机器人技能组合基准 | [OpenReview `64sZtFSOh6`](https://openreview.net/forum?id=64sZtFSOh6)，`odate=1731500244843`，`everyone`，同题作者、ManiSkill2 与分层组合基准一致 | 北京 2024-11-13；arXiv 非首发 |
| `2411.09116` P-MMEval；平行多语言评估 | [作者数据卡 6c46eb…](https://huggingface.co/datasets/Qwen/P-MMEval/blob/6c46eb34444c59105377516eb91e2513c7652e60/README.md) commit 11-13 09:59:18Z，披露同题、任务语种平行原则、数据与主要评估结论；论文 v1 是单独可见的详细报告，不能把已公开的 dataset 重算为新 release | 北京 2024-11-13 同核 artifact；本窗论文是否有独立方法证据见续查 |
| `2411.09153` VidMan；视频动态训练和动作读出 | [OpenReview `YbhHz0X2j5`](https://openreview.net/forum?id=YbhHz0X2j5)，`odate=1730873937777`，`everyone`，同题作者与两阶段 dynamics-aware VDT / inverse-action 机制一致 | 北京 2024-11-06；arXiv 非首发 |
| `2411.09642` 语言生成理论，疑似更早转载 | [OpenReview `JTGLwXk9Vt`](https://openreview.net/forum?id=JTGLwXk9Vt) 为 arXiv 条目，`odate` 缺失；`yXf4gHGQjM` 为 CoRR 条目，同无 `odate`，不能以两条转录推早 | 本窗 v1 公告成立；不宣称互联网绝无更早材料 |

## 代表性排除与边界

- `2411.08881`（多 Agent 伦理原型）：完整题摘比较代码行数，不能区分正确性、依赖安装及实际集成；没有新编排可靠性机制或能定位失效成因的证据。
- `2411.09111`（推理成本）：完整题摘用自定义 GPTs 与不同模型 o1-preview 比较时长/思维链长度，不能把差异归给唯一稀疏 Attention 改动。
- `2411.09134`（ABCI 3.0）：读完整题摘；硬件规划和 FP16 理论峰值是设备事实，不是主线系统对照；2025-01 计划投产也不是本窗验证。
- `2411.09539`（低数据微调指南）和 `2411.09580`（FMware performance engineering）：综述或议题框架；未提出新的可核实验对照、实现语义或纠正机制。
- `2411.09004`（deep-linear geometry）：题摘为既有严谨结果的统一讲解；本窗未见新增适用命题的清楚边界。`2411.09166` 为 open-domain dialogue 综述。
- `2411.09003` 与 `2411.09125` 的核心涉及改变/绕过安全行为，未采用操作性机制；`2411.09259`、`2411.09523` 可分的综述部分仅对风险做归类，不把方法细节或攻击材料纳入；`2411.09359` 暂不采用无法与规避实证分离的命题。`2411.09540` 的可分防御证据只有局部视觉分类检测，未将其输出作通用安全承诺。范围外、攻击材料不落到 Books。
- `2411.08900`、`2411.08909`、`2411.09388` 为生物/分子等科学专域，按 ROADMAP 暂缓，不用通用词汇包装为训练/推理；不展开潜在双用途细节。其他 cross-list 如 `2411.08899` 金融预测，贡献是行业应用，而非一般 Agent 编排机制。
- `2411.09439` 含腾讯共著；公开作者行未区分组织与暂停来源的关系，加上题摘的多个解码器编排尚不能证明跨模态依赖或一致性机制，停于题摘、隔离，未把腾讯整体列为暂停。`SRC-TENCENT-HUNYUAN` 和用户指定的 OpenReview 家族另按授权边界完整暂停，不拿公共宽列表绕过。

### 在题摘初筛边缘、补读后不采用

- 2411.08933 的高置信去噪样本与随机平滑证书分离，但受范数、固定 denoiser、CIFAR/ImageNet 和采样流程限定；没有 foundation model/serving 选择的新增证据。
- 2411.09127 研究 ResNet 单元和整层联合剪枝的局部门值去除条件；没有原生大模型训练如何减少实际 work 或 Transformer 适用的约束/对照，不从参数/FLOP 代理推系统收益。
- 2411.09219 的局部 VFM 特征拼接后由 SAM 聚合，在 open-vocabulary 分割任务有效；不支持可迁移到其他模型的 token / 图文接口或跨块时序机制，不把模型装配成果升格到主线。
- 2411.09543 读 exact-v1 §§2–4。配置预装与 scratchpad 减少短 GeMM 空泡，但受测是微控制器/固定 chip layout，倍率用归一化算子/面积条件，不是大模型端到端设备比较或可用性边界。2411.09159 的专用 crossbar CNN 编译与作者 [2023 PIMCOMP](https://ieeexplore.ieee.org/abstract/document/10247928) 同核；当窗稿更多模板和 conv 对照没有验证到大模型编译/并行。
- 2411.09265 可分部分统一视觉蒸馏/鲁棒性测量，未找到其指标组合如何揭示 foundation model 数据筛选特有混杂，不采用操作性攻击设置。2411.09213 侧重医疗问答特定数据与应用，不跨推临床或通用机制。2411.09703 将意图推断与可绘制区域约束组合到图像编辑流程，未证明意图和编辑状态接口改变通用的生成机制或能力验收。

### 替换：用公告日期配 arXiv Submission history

公告中的 replacements 是在北京 11-15 发生的事件；把原始摘要、精确文章版本和历史记录按 ID 核到同一条，不能按 abs 最新版本、也不能把 11-14 UTC 提交日期当公开日。对决定候选的差异，仅比较上一精确版本和当窗精确版本的关键块。

- 入选并深入：2311.10126 v2 §5.2 替换对照的失稳例；2401.09417 v3 Appendix C 增 Hier-Vim；2404.03862 v3 Table 3/6 增模型家族和一般能力回归；2404.07940 v3 §2.4/App. C 增人类校准；2406.03230 v4 Table 9 增非操作性的未知分布防御反证；2406.18406 v2 Appendix G 增离线识别费用；2407.04573 v2 §4.2.2 增下游问答核验；2410.17897 v2 App. A.2–3 增 baseline 敏感性；2411.04872 v3 修正题面缺陷数与审题流程。精确来源与边界见[报告 §4](../../16/README.md#4-证据与知识整合)。
- 无新机制/评价边界：2402.06900 v5 与 v4 主文未变；2409.12514 v4、2409.14411 v2 增致谢；2411.01075 v2 主文未变；2411.04997 v2 改语法；2411.06493 v2 增署名；2411.07176 v2 增署名；2411.07635 v2 主文未变；2411.06503 v2 文案与引文编校；2411.07668 v2 加污染警示和引文但不产新证据；2411.07870 v2 重写例子表述、删短价格举例，不改变系统判断。
- 2410.02367 v2 澄清当时 FlashAttention 3 的 Hopper FP8 支持范围及修辞编辑，不代表后来的 SageAttention-2；未见此版本引入新 kernel 或实测设定。2410.19258 v3 的文本把“将公开”换成 GitHub 地址，原机制和评价没变；仅由论文链接建立版本联系，不声称该日首次公开或运行。
- 2403.04783 v2：核心多 Agent 防御、既有主要 FPR 改善在 v1 已出现，v2 增不同防护模型及扩展展现；仅核可分防护指标，不把额外对照当普遍保障，不重复收操作材料。2406.11214 v3 主要是标题、重组和例子标识变化，原 Table III 的受测模型、排序、GPT-4 evaluator 未变；旧结果不证明词元造成训练或安全表现的因果。2405.14131 v2 领域泛化比较由 Appendix 移到 §5.3，exact-/over-specified 重排，旧有可识别性条件未取消，不重开理论证明。2409.14055 v3 增机构采用 drill 的激励论述，未加改变非模拟监督可靠性的新测量。

### 特殊家族的实质证据与公开事件

- P-MMEval 的[11-13 作者卡](https://huggingface.co/datasets/Qwen/P-MMEval/blob/6c46eb34444c59105377516eb91e2513c7652e60/README.md)可读平行数据与主要定性结论，但没有论文 §3、§6.1/Table 4/App. D 的定量复算方案：在相同模型系列或相近规模内，令成对模型用同样本测显著差异并划分表现桶，按可区分的桶给数据选择效度；不同语言/模型组可能得到不同选择。本窗仅视为已公开 artifact 家族的新评价证据、不重复评分；11-15 README 与 data viewer 修补不另算 release。
- [LLaMA-Mesh 作者项目页](https://research.nvidia.com/labs/toronto-ai/LLaMA-Mesh/)记 Nov 14 Project page released 和较后的 11-17 weights；[作者 GitHub 原稿](https://github.com/nv-tlabs/LLaMA-Mesh/blob/229078fc9455f8a4f0e271e7f750176b8ced3d2c/README.md)有 11-14 03:07:53Z 的同核模型与网格正文。独立复核补得公共 `CreateEvent` 11-14 00:35:06Z、当时主分支连续四次 `PushEvent`（最后 03:07:54Z，与 README 版本相邻 1 秒），与项目公告共同约束：可公开访问的作者正文在本窗之前，不能按 11-15 的 arXiv 分发当首次。只作较早界，不把提交时刻或非版本化目录日期当精确首公开。
- [Apple 初始代码提交](https://github.com/apple/ml-cross-entropy/commit/af5f96a)是 11-13 20:04:12Z；新核公共 `PublicEvent` 是 11-13 22:04:51Z（北京 11-14 06:04:51），不是仅依 commit 时钟推定。北京 11-15 的 `PushEvent` 13:38:54Z 与作者[更新 arXiv 链接提交](https://github.com/apple/ml-cross-entropy/commit/e43af99cb21ea27e4afe0c90c04e66f9abfd47c6)的 13:38:45Z 相合；没有新实现，不重计代码发布，不改变早期论文的公开归属。

可复查的事件日志：[GH Archive](https://www.gharchive.org/) 经 [公开查询入口](https://play.clickhouse.com/) 的 `github_events`，用 `repo_name IN ('nv-tlabs/LLaMA-Mesh','apple/ml-cross-entropy')`，`created_at` 在 `2024-11-12 00:00:00` 到 `2024-11-16 18:00:00`（UTC），`event_type IN ('PushEvent','PublicEvent','CreateEvent','ReleaseEvent')`，按 `created_at` 升序。事件只证可见活动，作者不可变正文和提交差分证内容，不能拿日志代替论文技术证据。
