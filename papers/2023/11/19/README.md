# Daily Research — 2023-11-19

**规范：** V3
**窗口：** 2023-11-18 ～ 2023-11-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:07:53+08:00

## 1. 结论

无可核定为当窗公开且通过贡献筛选的材料家族。北京时间 11 月 18 日的两份完整 arXiv 快照均保留周五旧批。MagicDance 的项目页更新未改变技术机制，PixelDance 的现行目录日期不足以确定正文当窗公开。SC23 的 CachedArrays 讲义确版在此窗可见，但关键反例已见 2022 年作者论文；Chameleon 也有更早的同机制稿。机构档案缺口不计零，无候选证据审阅和 Books 写入。

## 2. 来源覆盖

原始查询、日期换算、停止位置与代表排除见 [DISCOVERY](../_sources/daily-20231119/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 解析 1,457 条，邻界唯一命中 11-17 人事公告；Research 当窗回放 `20231118013554` payload 429 | 受阻 | 当窗同期 Research 发布载荷 |
| SRC-ANTHROPIC | Research 模型、可靠性与 Agent 日期检索；旧公告路径 exact CDX 空 | 受阻 | 可定日同期研究索引 |
| SRC-GOOGLE-AI | Google Research Blog 11 月 12 张日期卡片至月末，邻界 11-17/21；DeepMind 同主题日期补检 | 受阻 | Blog 切片已查；同期论文/DeepMind 发布切片不可得 |
| SRC-META-AI | 官方搜索第 10 页读 11-15/16 与 11-30 邻界；核相邻 Emu 公告；FAIR Research exact CDX 空 | 受阻 | 当窗 FAIR 论文公开切片 |
| SRC-QWEN | 旧 Blog 至最后 p9，跨过 2023 的档案空段；Qwen 当窗默认支 API 403 | 受阻 | 同期模型发布目录或精确变更 |
| SRC-DEEPSEEK | Research & News 可见切片晚于目标日；[DeepSeek-Coder 当窗默认支 API](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-11-17T16:00:00Z&until=2023-11-18T15:59:59Z&per_page=100) 复核重取有效空数组 | 受阻 | 仓库 branch 空不证明无发布；缺同期研究目录 |
| SRC-MOONSHOT | Kimi 长上下文与 Agent 原源日期补检；`moonshot.cn` exact CDX 空 | 受阻 | 当窗可定日的研究索引或原文 |
| SRC-TENCENT-HUNYUAN | 按用户指定继续暂停，未访问 | 受阻 | 只在明示恢复后补查 |
| SRC-ZAI | 现行 Research；ChatGLM3 当窗默认支重取得两条 Git 记录，为 [#355](https://github.com/zai-org/ChatGLM3/pull/355) 的修正与合并；CogVLM 当窗目录未恢复 | 受阻 | 历史 Research/CogVLM 日期索引；#355 技术边界已按确版核查 |
| SRC-BYTEDANCE-SEED | 2023 论文目录 API 宣称 12、实得 11、末页无 token；逐点查 PixelDance 及另源 MagicDance | 受阻 | 缺 1 条目录结果与同期可定日发布原件 |
| SRC-BAIDU-ERNIE | 技术博客 exact CDX 空，PaddlePaddle/ERNIE 当窗默认支 API 403 | 受阻 | 同期技术目录或当窗具名变更 |
| SRC-XIAOMI-MIMO | [小米 2025 中报 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记 2025-04 首次推出开源推理模型 MiMo | 不适用 | 不代表其他小米研究 |
| SRC-MINIMAX | 中英文来源按 Abab、长上下文和模型架构补检，旧中文域 exact CDX 空 | 受阻 | 可定日的早期技术目录或原件 |
| SRC-ARXIV | [早](https://web.archive.org/web/20231118050415id_/https://arxiv.org/list/cs/new)、[晚](https://web.archive.org/web/20231118155453id_/https://arxiv.org/list/cs/new)均为 11-17 旧批，三栏 409/41/187；[同期官方时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)当天无常规批次 | 已检查 | 637 是旧榜栏位，不是本窗产出；不据此排除特殊事件 |
| 表外：[SC23](https://sc23.conference-program.com/) | Denver 11-17 09:00–12:00 MST；定点查 GPU、稀疏训练、异构内存、分布式训练、检索与编译；复查 Chameleon、RISA 和 CachedArrays 的同机制早稿 | 已检查 | 仅有日程或概述的其他讲目不能支持当窗论文首发或新实证 |
| 表外：[MagicDance 作者项目](https://github.com/Boese0601/boese0601.github.io/compare/eacb3d8...77ce214) | 作者回顾、跨窗 Pages 版本、精确 arXiv v1 与 DOI 相互核验；当窗网页改动不属重要修订 | 已检查 | 无当窗论文 PDF 或等价同期发布载荷，见 §5 |

## 3. 候选与判断

无已确定候选；日期冲突和可恢复材料单列 §5。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

CachedArrays 的 HMEM 讲义确在本窗公开，但机制和拟采用的非单调预取对照均已见作者 2022 年原件；按重复事件排除，不评分，日期与证据见 §4。

## 4. 证据与知识整合

无候选进入证据审阅或 Books，无共享文件改动。

### [CachedArrays: API and Framework to Optimize Data Movement for Heterogeneous Memory Systems](https://hmem-workshop.github.io/hmem2023/hmem-sc23/slides-papers/lowe-power-cachedarrays-hmem-workshop-sc23.pdf)（重复排除）

- **日期与版本。** [HMEM 原始日程](https://hmem-workshop.github.io/hmem2023/#program)列 Denver 2023-11-17 11:00–11:30 MST（北京时间 11-18 02:00–02:30）。不把排期当确版上线时间：[组织者公开仓提交](https://github.com/hmem-workshop/hmem-workshop.github.io/commit/bb40db6b6a5ffc02624b5101fe8a4df6661629d6)同时添加 PDF 与日程链接；[GH Archive 22Z 原始事件档](https://data.gharchive.org/2023-11-17-22.json.gz)中该仓 `refs/heads/main` 的公开 `PushEvent` 在 22:13:44Z（北京时间 11-18 06:13:44），同提交为 push head。其 PDF 与 HMEM 讲义的 SHA-256 同为 `74c90c03d892ea35f7fea2f7c884cd3b3cc65614d1ae9095742503c65776d61a`。这证明公开仓在窗内已有确版载荷，不声称 GitHub Pages 部署或演讲逐页时刻。
- **同一机制和同一反例均已公开。** 讲义 pp.11–14 把程序对对象的使用/退役提示与实际放置、搬运分开；pp.18、20 的 DenseNet 264 对照在本地 DRAM 分配（L）与提早释放（M）之上开启预取（P），单步从 131 s 变为 143 s。作者 [2022 年博士论文 §4.4、图 4.5(a)、§4.7](https://escholarship.org/content/qt7k32s3tv/qt7k32s3tv.pdf#page=97)已给出同一对象机制、六柱完全一致的 291／211／216／178／131／143 s 和同一解释，且 VGG 416 的对应预取反而从 365 s 降至 353 s。原实验是单 socket Intel Xeon Platinum 8276L、180 GB DRAM＋1300 GB Optane 持久内存测试上限、Julia/oneDNN、随机输入的 DenseNet 264（batch 1536、约 526 GB 工作集）训练迭代；精度未从讲义核定，不外推到 GPU、LLM KV、端到端训练时限或服务 SLO。论文同时记录预取减少慢层读却增加快层读，且可能搬入对带宽不敏感的只读对象、驱逐其他数组。p.22 的 DLRM 图引用 [2023-05 ISC CachedEmbeddings](https://arch.cs.ucdavis.edu/memory/2023/05/22/cached-embeddings)，也是旧证据。故本窗是旧结果的讲义再发布，无新技术候选；[Ch54 的有界预取讨论](../../../../books/part-05-inference-system/54-gpu-memory.md)不因这次再发布增加证据或写入。

## 5. 缺口与下一步

- **本窗终态保留项：机构档案。** 恢复 §2 所列同期索引或可定日的具名原始载荷后，仅定点重开相应来源。Seed 接受能复核第 12 条身份的历史响应或可解释差额的公开目录。不把缺条、HTTP 失败或 CDX 空推成零；混元仅在授权恢复后补查。
- **本窗终态保留项：MagicDance。** [当窗 Pages 原件](https://github.com/Boese0601/boese0601.github.io/blob/77ce214/magicdance/index.html)的论文链接为空；[较早版本](https://github.com/Boese0601/boese0601.github.io/blob/eacb3d8/magicdance/index.html)承载同一方法，空链接不排除其他渠道。只有取回 11-18 BJT 可识别的同稿首发原件或足以反驳早稿公开的证据，才定点重开；若只是邻日 arXiv 公告，不移动到本窗。
- **本窗终态保留项：PixelDance。** 只用 11-18 BJT 带正文的作者发布、可绑定公开部署与同稿的同期载荷，或邻界原始 arXiv 名单定点重开。11-18 目录显示时间与提交时钟不授公开资格，最早名义公告和 11-21 DataCite 登记跨日；若确认窗外，只在真实归属日点验。
- **本窗终态保留项：SC23 个别谈话。** 若取得已列相关演讲的新增技术讲义、具日期制品或独立发布原件，再按其增量定点重开，不从排期、既有综述或旧结果重发推出新实验。以上保留项均不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

核两个窗内原榜的完整性、内容一致性、EST 周末时钟；核 MagicDance 两版真实差异和晚加入的 arXiv 链、PixelDance 确版和 Seed 目录原字段、可见 11/12 及末页停止点。抽核 SC23 的稀疏综述和异构/资源池材料，具名补查与排除详见发现记录末段；其中独立核了 CachedArrays 公开事件原始 PushEvent、PDF 哈希与 2022 年图 4.5 的旧结果。另补核 DeepSeek/ChatGLM3 已恢复的默认支切片与 #355 确版，修正原停点；其他机构仅核据以定位的有限切片，不宣称取齐档案。没有本窗候选或 Books 写入。

机器检查：`python3 -B scripts/validate_research.py --report papers/2023/11/19/README.md` 通过，仅检查结构和一致性。
