# 2023-11-10 Daily 发现与首批准入校准交接

北京时间 2023-11-09 全天，UTC [2023-11-08T16:00:00Z, 2023-11-09T16:00:00Z)。2026-12-11 执行；非独立校准。

[同期原榜](https://web.archive.org/web/20231109155650id_/https://arxiv.org/list/cs/new)、[CDX](raw/arxiv-cs-cdx.json)、[gzip 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/11/_sources/daily-20231110/raw/arxiv-cs-20231109155650.html.gz)。HTTP 200 完整 1,008,760 bytes，SHA-256 `6ab60a8b6f4a9311609c165e37281315a5af346998dcd860ac87ac150420d202`；三个段同写 Thu, 9 Nov 23，519 条，New #1–267、Cross #268–314、Replace #315–519，页脚和闭合 HTML 复核。按 [同期官方时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)，周三 20:00 EST 对应北京周四 09:00；实物榜位标公告，不替全球首发，未用 Catchup。

## 首批完整题摘

主题：模型表示与干预、训练目标与参数编辑、检索评价、长序列、压缩、稀疏路由、多模态、推理/硬件成本、本地验证；实际先对下表及后续显著题摘读原榜。

| 榜位及精确版 | 作者增量判定和证据口 |
| --- | --- |
| #16 [mPLUG-Owl2 v1](https://arxiv.org/abs/2311.04257v1) | 共享 language decoder 中保普通流和模态自适应路径，目标是同一模型保持文本和跨模态能力；拟 Ch23，需同骨干的模态适配与共享减法对照。ModelScope 有 [11-08 更新标记](https://modelscope.cn/models/iic/mPLUG-Owl2)和早制品线索，先定点对固定制品，不拿后版 v2 当初发，也不把制品日期与新增实证混算。 |
| #55 [Circuit Probing v1](https://arxiv.org/abs/2311.04354v1) | 用假设的中间变量找到参数级电路掩码，再定点消融验证其作用，区别只证明读出；拟 Ch5。核共享电路和同一功能多路径、断支后的替代解释，不由 GPT2/合成算术推出唯一解释。 |
| #131 [Loss Masking / SLD v1](https://arxiv.org/abs/2311.04534v1) | 离散 ASR 输入完全 mask loss 放弃学习音频 token 依赖，而直接 CE 不稳定，作者改用平滑标签 KL；核多个 tokenizer 下是否有同配置 WER 与代价，拟 Ch23，不把 token 生成收益写成所有语音下游都涨。 |
| #155 [TEAL v1](https://arxiv.org/abs/2311.04589v1) | 冻结文本骨干，把既有模态 tokenizer 的离散码映入可训练共享空间并以各自解码器还原；区分统一 AR 接口和统一感知解码质量。拟 Ch23；核连续特征对照与代价。 |
| #181 [MALMEN v1](https://arxiv.org/abs/2311.04661v1) | 批量改变事实时，通过最小二乘聚合局部参数改动、解耦 hypernetwork 与模型批大小，拟 Ch28/76 唯一 owner；重点看事实更新相互干扰/旁侧保持。具名 [ICLR L6L1CJQ2PE](https://openreview.net/forum?id=L6L1CJQ2PE)是同核心线索，未核首次可读；当前留日期疑点，不绕挑战。 |
| #246 [Rethinking Benchmark and Contamination v1](https://arxiv.org/abs/2311.04850v1) | 只拟收防御评价：词面去重的检测盲区、近义来源的人工核验，以及新测试集独立性。不采用污染或规避步骤、数据与参数；拟 Ch66，校同 11-07 类材料的不同命题，只点核语义检测分母和误报。 |
| #253 [LongQLoRA v1](https://arxiv.org/abs/2311.04879v1) | Position Interpolation、低比特 PEFT 与 shifted attention 组合都已有；拟收的是单 V100 32 GB 设置下分别核 rank/步数/推理 attention 的对照及能否区分“装得下”和“有效利用”。没有有意义对照则不收成机制，拟 Ch22。 |
| #257 [AutoChip v1](https://arxiv.org/abs/2311.04887v1) | 在普通 Verilog 练习中，把语法/功能仿真反馈变成后续生成输入；是否在给定测试更正确与是否满足完整 RTL 规格、时序或部署相独立。拟 Ch81 的验证分责，不收攻击用途。 |
| #260 [DAMEX v1](https://arxiv.org/abs/2311.04894v1) | 用已知训练数据来源指导 token→expert，区别无监督 router 和每域全拆 head；拟 Ch21 检查相同专家量/数据下域内性能及混合集推理的无域标签语义。 |
| #267 [GBLM-Pruner v1](https://arxiv.org/abs/2311.04902v1) | weight/activation 判断之外加入少量 calibration 梯度的一阶项；不是无反向、训练免调不等零开销；拟 Ch49，需同 sparsity 与 calibration 的质量区别，不声称实际稀疏 kernel 加速。 |

## 代表排除和续核

本节保留首批停点；#80/#184/#189、Cross 与机构续查的当前状态见下方末批或机构结果。

### 12-19 具名公开日期与早期模型卡

- [OpenReview 官方题名查询：Circuit Probing](https://api2.openreview.net/notes/search?term=Circuit%20Probing&content=title&limit=10)与 [MALMEN](https://api2.openreview.net/notes/search?term=Massive%20Editing%20for%20Large%20Language%20Models%20via%20Meta%20Learning&content=title&limit=10)分别实回 `sZq3lDDETp` 与 `L6L1CJQ2PE`，均为 `readers=[everyone]`、`odate=1697213872796`（北京 10-14 00:17:52.796）。当前题摘可确认 Circuit Probing 的参数级定点消融和模块性，以及 MALMEN 的最小二乘聚合与训练计算拆分；不能把二值权重掩码或确切实验规模提前归到 10-14。两条记录均历经编辑，当前 PDF 链进入验证页，未绕过。不按窗内首发收整个家族；只有可定版的同期作者稿与 11-09 特定新增对照可以重开。
- [DAMEX 题名查询](https://api2.openreview.net/notes/search?term=DAMEX&content=title&limit=10)的 `UgSSOpqvPI` 为 `readers=[everyone]`、`odate=1698949759951`（北京 11-03 02:29:19.951）。摘要已披露数据集到专家映射和低数据量混合的对照方向；[NeurIPS 正式版 Table 2](https://papers.neurips.cc/paper_files/paper/2023/file/dc192b3eeffebba21bd1d82f6752b84b-Paper-Conference.pdf#page=8)与 arXiv v1 的 KITTI 100-shot 20.9→23.5 和 Kitchen 46.3→46.0 一致，但现时正式版不能证明 11-03 的精确表内容。只重开窗口内有新增实证的具名差额，不收整个机制为新。
- [mPLUG-Owl2 11-04 12:46:36Z 版 HF README](https://huggingface.co/MAGAer13/mplug-owl2-llama2-7b/raw/eb77f08812aacb89f31156d272d33c6cce53c903/README.md)现可逐字取 372 bytes：仅元数据和训练概览图链接，不含 Table 5–7 的配对数值。该卡与 11-03 权重上传都不等于当时已公开论文。作者 [仓库发布表](https://github.com/X-PLUG/mPLUG-Owl/blob/main/mPLUG-Owl2/README.md#news-and-updates)把权重公告列 11-08；本窗只考虑确版论文中共享与模态分路的新增受限消融。不重复计权重发布。另以 v1 §4.3 Tables 5–7 实审，准备交独立核对。

### 三个具名 v1 的归属续查

- #16 [mPLUG-Owl2 v1 §4.3 Table 5–7](https://arxiv.org/html/2311.04257v1#S4.SS3)：共同指令数据下开 modality-adaptive module，MMLU 51.6→52.8、BBH 43.2→45.0；只用多模态指令时 MMLU 在该条件下为 45.4/46.1。增加视觉 queries 64→128，TextVQA 42.5→44.4，但 VQAv2/其他几列略退，不以更长序列保证收益。[作者 HF 制品史](https://huggingface.co/MAGAer13/mplug-owl2-llama2-7b/commits/main)实见 11-03 的 43 文件、11-04 README、11-08 新的权重提交，ModelScope 也已有较早更新线索；这些不能证明历史公开权限，也不是“本日制品首发”。只需判早期固定可读模型卡是否已有以上同条件实证；不再重复读 Table 5–7。
- #55 [Circuit Probing v1 §3.2 Table 2](https://arxiv.org/pdf/2311.04354v1#page=5)：去共享变量电路在两个合成任务约均为 3.6–3.7%；去 task 1 私有变量区的两任务为 3.2%/28.1%，其影响非完全没有跨任务重叠。证明该干预改变特定小模型行为，不证明真实 LLM 的唯一电路。具名同核心匿名稿 `sZq3lDDETp` 仍须当时公开可见证据及和 v1 的这一对应实验，不把该发现误判成可直接签本日。
- #260 [DAMEX v1 §5.2 Tables 2/5](https://arxiv.org/html/2311.04894v1#S5.SS2)：训练期用数据集映射监督路由推断，不需要用户在推理时指定专家。混合的 KITTI 100-shot 与普通 MoE 对照 20.9→23.5 AP，而 Kitchen 46.3→46.0；KITTI 全量则 68.7→68.5。内容为视觉检测下低资源与局部反侧，不支持自然语言专家路径或端上时延。[微软研究页](https://www.microsoft.com/en-us/research/publication/damex-dataset-aware-mixture-of-experts-for-visual-understanding-of-mixture-of-datasets/?lang=ko-kr)已有同方法、同平均结果且标 October 2023；[同题正式稿](https://papers.neurips.cc/paper_files/paper/2023/file/dc192b3eeffebba21bd1d82f6752b84b-Paper-Conference.pdf)当前实见实验，不能以网页现时可用回推该月某天。只接受足以绑定相同对照或新增差额的旧稿原件，不当本窗首发。

- #42 是课程理论讲义，完整摘要未指向本窗新增机制或设计反例，排除；#184 是 BabyLM 指定预算与任务提交，摘要没证明有较传统 baseline 反直觉的等成本结果，先不纳，若复现反例来自等设置正文再核。
- #129 及 #87 按安全边界只记范围：前者不收漏洞/错误复现路径，后者如有确切防御性能结论也必须限静态检查范围，不展开操作；#3 RuLES 可看只读规则合规测量，不处理越权方法或材料；#58 与 Cross #295 仅医疗范围排除。
- #80 题摘是性能测量线索，还须定位控制误差：区别整机/单算子、不同软件栈与数据格式再定；#189 用户模型是否足以改变生成检索评价还需区分既有综述，非首批准入。Cross 主题待复查；Replace #317/#441/#459/#502 已做[确版定点核](REVISION_REVIEW.md)，不重收题名。
- #55 已定位 [同核心 ICLR 匿名稿](https://openreview.net/pdf?id=sZq3lDDETp#page=1)，摘要已有用可训练二值掩码找中间变量并做定点消融的核心。还需独立验同版首次公众可见性与 v1 是否有新对照；不能从检索日期或后发 COLM 正式稿反推。
- #260 [DAMEX v1](https://arxiv.org/html/2311.04894v1) 的训练域标签监督 router 实际贡献可分于无监督 balance；Table 1 中相对混训 DINO-MoE 的均值增加不等逐域改进，KITTI 方向较差。只采通用路由与共训比较，不采专域数据或指标。[NeurIPS 匿名补充原件](https://proceedings.neurips.cc/paper_files/paper/2023/file/dc192b3eeffebba21bd1d82f6752b84b-Supplemental-Conference.pdf)已含数据-专家专门化，同稿可公开时钟未定，暂不计 v1 为首发。
- [OpenAI Data Partnerships](https://openai.com/index/data-partnerships/)名义 11-09，原公告是征集和未来 public/private 合作意向，没有实际交付可核训练集/数据治理机制；先排为非技术产出，不强求跨时区时钟。Google Research 同期月档的 [CAIR](https://www.research.google/blog/responsible-ai-at-google-research-context-in-ai-research-cair/)作为治理/项目回顾线索先按原文区分新实证与案例；同日量子计算材料按范围排除。不把这两条代 Google/DeepMind 同窗目录。

## 日级机构续查与可接受的恢复范围

以下只查 2023-11-09 北京自然日；日期级 GitHub 列表向两侧取数，读对象原时区再裁剪，不拿 Git 提交时钟当公开时钟。不重新启动暂停来源。旧回执和原榜 gzip 复用。

| 切片 | 实取及作者处置 | 若需重开，仅接受 |
| --- | --- | --- |
| OpenAI | [公开官方 RSS](https://openai.com/news/rss.xml) XML 解析 1,481 个 item；`pubDate` 转本窗恰 1 条 Data Partnerships，`Thu, 09 Nov 2023 08:00:00 GMT`。原公告为征集和规划，无具名数据交付或可核训练方法；已关闭公开公告切片，最近的 [Research 回放 11-07](https://web.archive.org/web/20231107011735id_/https://openai.com/research) 不拿来证明额外 Research 全量。 | RSS 之外若有具名同期 Research 正文，可单项重开，不重复征集公告。 |
| Google Research / DeepMind | [官方 11 月博客](https://research.google/blog/2023/11/)显示 11-09 两条；已读 [CAIR](https://research.google/blog/responsible-ai-at-google-research-context-in-ai-research-cair/)，是案例与项目回顾，不提供局部模型方法独立对照；量子处理器按主题范围排除。[Google 11-26 Publications 回放](https://web.archive.org/web/20231126022028id_/https://research.google/pubs/)实取为通用出版入口，没有本窗可定日分页；[DeepMind 2024-03-07 目录回放](https://web.archive.org/web/20240307025527id_/https://deepmind.google/research/publications/) gzip 解码为完整页面、确有具名索引，但非本窗时间切片；旧路径近窗取得超时。 | 任一出版入口的 11-09 同期有效分页、记录有独立首发时钟的具名 primary article；不以站点导航、邻窗或当月博客外推学术原件全集。 |
| Meta/FAIR | 官方 Publications 实取 HTTP 200 但正文仅 45 bytes；[11-06 Research 实体](https://web.archive.org/web/20231106093741id_/https://ai.meta.com/research/)有闭合历史页面，列六项精选工作，不是 11-09 时间序发布。已对当窗模型、表示、训练原始技术公告定点查，未取得具体新机制。 | 11-09 有日期的出版索引，或本窗已向公众可读的 FAIR 作者稿/公告；不从 11-06 六条断言本窗零。 |
| Qwen | [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-11-08&until=2023-11-10) 一条命中：[ee4b20f2](https://github.com/QwenLM/Qwen/commit/ee4b20f2fa02072f3edcf0c13ef18b695d8a47be.patch)是可选 API 访问控制改动，仅记防御语义；[对应公开 PR #606](https://github.com/QwenLM/Qwen/pull/606)建立在 12-26，提交时钟 11-09 17:18:47+08:00 不能代之前发布。Qwen-VL master 同日期筛选实体为零，官方 [历史发布表](https://github.com/QwenLM/Qwen-VL/blob/master/README.md#news-and-updates)从 9-25 跳到 11-28；[10-31 Qwen 2.0 公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-launches-tongyi-qianwen-2?_p_lc=1)窗外。 | 该提交的同窗公开 PushEvent 或公告载荷，或其他 11-09 具体模型技术发布；不重收 2.0 权重或以该日给 #606 定公开日期。 |
| DeepSeek | [Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-08&until=2023-11-10)截得窗内 5 条，归到 [PR #24](https://github.com/deepseek-ai/DeepSeek-Coder/pull/24)的公开开帖 14:56:10Z、合并 15:26:27Z。其[本次实际 diff](https://github.com/deepseek-ai/DeepSeek-Coder/pull/24/files)首添 DeepSpeed SFT 示例和单独的 instruction HumanEval 路径，见日报。PR #22 的本窗收尾是旧 PR 的 README 改文，[#23](https://github.com/deepseek-ai/DeepSeek-Coder/issues/23) 01:45:07Z 是 Ollama 0.1.7 下单个 6.7B 量化使用故障自报，作者回复在 11-22，不证明 11-09 根因/修复或兼容性普遍问题。主干 11-10 的 instruct 评测 README 更新不回填。 | [11-07 Coder 官网快照](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)为窗外仅具名主页；主干/PR 切片可结项，官网本窗只接受具名技术实体或可复查的模型发布时钟。 |
| 智谱 | [ChatGLM3 main](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-11-08&until=2023-11-10)窗内 5 条 Git 时钟：#232 是 issue/PR 模板；[#239](https://github.com/zai-org/ChatGLM3/pull/239)本窗提出改微调 demo 的工具描述 JSON 序列化空白，不改 schema、损失掩码或权重，无独立效果；[#235](https://github.com/zai-org/ChatGLM3/pull/235)是依赖固定；[#214](https://github.com/zai-org/ChatGLM3/pull/214)原公开提交在本窗之前，次日日期列表不回填。[CogVLM main](https://github.com/zai-org/CogVLM/commits/main?since=2023-11-08&until=2023-11-10)两条 Git 时钟换算北京均 11-09：一条改界面拼写，另一条 [README 固定 diff](https://github.com/zai-org/CogVLM/commit/3c254565408e180207de8a0b69f20473ecd5c157.patch)只预告 DocVQA 81，不给模型卡、设置或对照，不当权重或评测发布。只采正常兼容/正确性范围，不展开越权材料。 | 智谱 Research 同期实体；CogVLM 要公开固定权重/报告与当时评测协议，不能拿预告分当新模型证据。 |
| Seed | [当前官方 2023 论文切片](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)用 `x-tt-locale: US` 返回 total=11；`count=5` 的 tokens 0/5/10 得 5+5+1，与单页相同，已按 `PublishDate` 换算，11-09 无条目，邻项为北京 10-20 ID 16 与 11-18 ID 24。现 [Research](https://seed.bytedance.com/en/research) 和当前分页不证历史覆盖。 | 同期官方技术论文/博客实体、或同窗确定的具名公开原件；不能用现有 11 项倒证历史为零。 |
| Moonshot / MiniMax | [Kimi 平台 Blog](https://platform.kimi.com/blog)现有最早标 2024-05，官方 GitHub 组织现有页面不是 2023 发布日志。[Kimi 12-09 回放](https://web.archive.org/web/20231209014333id_/https://kimi.moonshot.cn/)只是客户端壳，没有可读的 11-09 模型机制。[MiniMax 英文-中文官网](https://www.minimax.io/blog)及[中文迁移入口](https://www.minimax.cn/blog)实取当前文章索引，最近旧入口回放在 2026，找不到可定窗的模型/长上下文技术正文。不把现代模型回填。 | 各自 11-09 技术目录、具名模型/SDK 变更的原件和公开时钟，或该日已可读的历史制品。 |
| 百度 ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)为现行目录，最接近目标的旧站回放是 2025；[develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-11-08&until=2023-11-10)、[release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-11-08&until=2023-11-10) 两分支日期筛选无提交，`hasNextPage=false`。11-09 可搜到的百度经验仅应用操作用户文字，不是模型技术/版本发布。 | 11-09 技术博客同期缓存、具名官方训练/推理机制或 API release note；两仓分支范围不外推整个平台。 |

GitHub REST 本轮统一遇到 public quota 403；以上项目取自正常可读的 GitHub 公开渲染页面、原 payload 分页、PR 时间线与固定差分，不由单一失败接口归零，也不把分支切片冒充所有公共事件。

## 末批原榜主题筛与确版边界

以开头同一份 519 条同期 `cs/new` 为母表。按话题与主题同义表达覆盖 CL/LG 的模型、训练、推理与评价，DC/AR/PF/OS/PL 的模型并行、硬件/算子、故障与代码执行，CV/RO 的视觉语言、音频和视觉表征，AI/IR/MA 的工具、生成检索和协调；使用题名、主题标签、榜内相关题摘与已知原发布交叉补检。Cross #268–314 有界浏览相关题名；对 Replace #315–519 从题名/官方修订说明复筛，以下仅记录进一步读取和影响结论的样本。按编号与精确版本去重；不把同主题给多个分类重复计入，也不把 519 条索引宣称为逐篇证据审阅或全学科召回。

以 UTC 11-09 15:00 为目标在 Wayback availability 请求 12 个 `/list/cs.<category>/new`。CL、LG 无最近记录；最近的 AI 是 UTC 11-06 23:33:40、OS 是 11-11 21:02:32、IR 是 11-27 04:51:10，其余七项落在 12 月或 2024-01，均未当同期覆盖。总榜官方标签计数 CL 86、LG 199、DC 20、AI 126、CV 122、RO 31、AR 6、PL 7、PF 7、IR 15、MA 9；无 OS 标签行只是这份总榜的观察，不是 OS 独立发布为零。替代用总榜主题去重与确版，单分类缺口只在有相同公告批次的有效实体后重开受影响主题。

- New 已落稿：#57 [Syntax-Guided Transformers](https://arxiv.org/html/2311.04364v1#S5.T5)核四格组合与三个重复；[GenBench 出版](https://aclanthology.org/2023.genbench-1.10/)在 12 月，[10-27 固定 README](https://github.com/HLR/Syntax-Guided-Transformers/blob/c63ec2e6424b485e11f61eaef9b4d16f1335ab48/README.md)实取只有标题，未含同表。#80 [GPU/IPU](https://arxiv.org/html/2311.04417v1#S3.T3)核精度/栈对照；#180 [PRESQUE](https://arxiv.org/pdf/2311.04659v1#page=9)走 PDF，因为当前 HTML 到 §4 停、缺结果表；#246 [防御性污染检测](https://arxiv.org/html/2311.04850v1#S5.T5)只取已知真值控组证据；#265 [论元结构实验](https://arxiv.org/pdf/2311.04900v1#page=10)采用 arXiv Table 4。#265 的 [7 月固定仓 README](https://github.com/clay-lab/structural-alternations/blob/bcfbb809d7377a93bcb081dd4735b61a780e4ee8/README.md)已有新名词/动词和 MLM 两类实验接口，但没有此表数值；Git 时钟不能证明仓当时权限。TACL [出版商登记](https://api.crossref.org/works/10.1162/tacl_a_00608)是 11-13 online，作者索引的 11-08 日标邻接 arXiv 提交日，不另计先发布事件。
- Cross：#283 [InstrumentGen](https://arxiv.org/html/2311.04339v1#S5.T1)保留同一 v1 的固定提示乐器集对照，门槛由音色一致性而非单音质量触发。#307 [Diff-HierVC](https://arxiv.org/html/2311.04693v1)的六步消融与 [8 月 Interspeech 正式稿](https://www.isca-archive.org/interspeech_2023/choi23d_interspeech.pdf#page=4)具有同一表头和核心实测行，非本窗新增；不复制早稿。#277、#286、#295 代表传统控制/行业生物或医疗，停止于范围筛。
- #184 [BabyLM 作业稿](https://arxiv.org/html/2311.04666v1) Tables 2、8、9 是任务分数和 100M-token track 的逐 epoch 曲线，同数据额度不等于架构、训练步数、算力、重复采样全相同；不能采为等成本优越性。#189 [生成检索](https://arxiv.org/html/2311.04694v1#S4.SS5)的 statement utility/response aggregation 是有用的形式化，但作者也列已有 SWAN 的逐信息单元→汇总、EXAM 的间接判断；没有独立校准用户停读或真实任务收益，不作本窗新评价实证。#67 是特定 IPU 任务负载不可替代 LLM 算子/服务；#183 的 fMRI 回归不等于模型语音生成或理解。
- Replace 收录 #329、#333、#373、#392、#397、#401、#411、#451–454 的实际版差及条件见日报 §4。代表排除：#364 [v1](https://arxiv.org/pdf/2303.15413v1)→[v2](https://arxiv.org/pdf/2303.15413v2)的 10 页规范化抽取仅两处词形/大小写、机制和表值未变；#463 [v1](https://arxiv.org/pdf/2310.03661v1)→[v2](https://arxiv.org/pdf/2310.03661v2)主要撤匿名链接与脚注重排；#479 [v1](https://arxiv.org/pdf/2310.18471v1)→[v2](https://arxiv.org/pdf/2310.18471v2)署名、排版调整，不见新增模型实验。#482 [v2](https://arxiv.org/pdf/2310.18679v2#page=5)对 [v1](https://arxiv.org/pdf/2310.18679v1#page=5)主要是参考文献与表图迁移，评测结果及原有局限未形成新机制。#505 [v1](https://arxiv.org/pdf/2311.02898v1)→[v2](https://arxiv.org/pdf/2311.02898v2)抽取正文只减致谢、参考号顺延，不重收早版 transducer。#518 [v1](https://arxiv.org/pdf/2311.04155v1)→[v2](https://arxiv.org/pdf/2311.04155v2)去 arXiv 版次戳后 PDF 抽取行一致、HTML 的 161 个标题/表格/图题单位一致；不外推图像像素或制品字节。#381 [Federated Foundation Models v2](https://arxiv.org/pdf/2305.11414v2)是框架和背景/综述扩展，未取当地系统验证为新；受限子题不展开。
- #350 [MarioGPT v2 Table 3](https://arxiv.org/pdf/2302.05981v2#page=5)已有 scratch／adapter 及各 200,000 个样本的训练对照，[v3 Table 1](https://arxiv.org/pdf/2302.05981v3#page=6)重列，不能算新增对照。原路径 MAE 的可玩、不可玩及总计行仅分别由 1.14→1.15、4.55→4.56、1.55→1.56；没有新任务结果或制度改变，维持排除。没有独立假定勘误原因，也不作等预算或等容量判断。
- 安全范围只核允许的防御结论。#3 不采规则越权方法，#87 不采漏洞与利用流程，#129/#465 不处理漏洞复现与攻击实现，#187/#429 不处理受限密码学/保护规避子题。没有从这些排除推导任何安全覆盖。

### 独审点名的作者补证

只处理[非作者点名队列](INDEPENDENT_REVIEW.md)，不重扫原榜。下面的编号仍来自同一 11-09 北京时间公告，非另认提交日或全球首发；正文与 Books 处置在[日报 §§3–4](../../10/README.md#3-候选与判断)。

| 榜位 | 实取确版与处置 |
| --- | --- |
| #110 COVAP | [New v1 Table VII](https://arxiv.org/html/2311.04499v1#S4.T7)；GPT-2／BERT 各自配对时间和质量，不把 Fig. 11 的其他训练扩到这两项。机制选择由 Ch36 关键路径覆盖。 |
| #391 MultiFusion | [v1 Table 2](https://arxiv.org/html/2305.15296v1#S4.T2)到 [v2 Table 2](https://arxiv.org/html/2305.15296v2#S4.T2)增加同模型纯文本输入臂。[OpenReview 同题记录](https://openreview.net/forum?id=9ych3krqP0)已知北京 11-03 公开，当前题摘不载新增臂；历史附件／编辑读取被拒，现稿可见时间与近窗后回放不能代旧附件。只采 arXiv 确版差额，无同表全球首发结论；取得绑定窗前可见时间的原附件并确认同一纯文本臂后重判归属，不重开已核数值。 |
| #484 Long Meeting Summarization | [v2](https://arxiv.org/html/2310.19233v2)无附录，[v3 Appendix A.1 Table 5](https://arxiv.org/html/2310.19233v3#A1.T5)新增 862 个域外片段中同模型的截断／分块重汇总对照，区分 ROUGE 指标反侧及 GPT-3.5、GPT-4 的不同结果。仅报告，不将词面指标改写成事实保真。 |
| #387 Generation Robustness Evaluation | 从 [v1 分类证据](https://arxiv.org/html/2305.14453v1)到 [v2 生成任务 Tables 2/4](https://arxiv.org/html/2305.14453v2#S4.T2)，已核干净分、相对分分母和任务划分；同题 OpenReview 公共公开时钟落在 12 月，较早提交标签不作公开证明。仅收防御测量。 |
| #69 FCVP | [New v1 Table II](https://arxiv.org/html/2311.04390v1#S6.T2)；[作者项目页](https://sites.google.com/view/dressing-fcvp)链接的先行 RSS 方法在本稿是 Vision Only 对照，不是相同的物理约束实证。只收单独约束的试验评价，不取控制参数或实际操作。 |
| #96 SAFE | [New v1 Table III 与 Fig. 5](https://arxiv.org/html/2311.04464v1#S4.T3)；少样本冻结主干、混合读出及 adapter 的收益不在每个域外集同向。只收指定骨干与指标，不把两组模型的差异当成单纯池化层消融。 |
| #288 Blurry Video Compression | [Cross v1 Figs. 3/5](https://arxiv.org/html/2311.04430v1#S4.F3)；同 ID 同族不再复计，分保留模糊的原目标与清晰派生目标；只在同参考下接受率失真对照，不外推下游视频模型。 |

### 先行记录的具名隔离

- #266 GENOME [OpenReview 公开题名结果](https://api2.openreview.net/notes/search?term=GenerativE%20Neuro-symbOlic&content=title&limit=10)匹配 `MNShbDSxKH`，#267 GBLM-Pruner [公开题名结果](https://api2.openreview.net/notes/search?term=Beyond%20Size%3A%20How%20Gradients%20Shape%20Pruning%20Decisions%20in%20Large%20Language%20Models&content=title&limit=10)匹配 `5BoXZXTJvL`，均为 `readers=[everyone]`、`odate=1697213872796`（北京 10-14 00:17:52.796）。当前题摘分别足以识别早期同核心家族，不能证明历史附件的评测逐表相同。#266 不列本窗正面，需能绑定 10-14 或其他窗前可见日期的固定稿，再与 [arXiv v1](https://arxiv.org/html/2311.04901v1)的视觉评测定点比较；#267 保持原 arXiv 日期行及受阻，重开只核早稿 Tables 1–2 对应标志与 v1 独有实质差额。三项原保留 #55/#181/#260 的 `notes/edits` 和可定位历史稿已经有挑战回执，未绕过，恢复条件见前节。
