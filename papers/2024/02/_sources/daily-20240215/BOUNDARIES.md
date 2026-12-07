# 2024-02-15 Daily｜来源与修订停点

来源窗北京时间 2024-02-14，UTC `[2024-02-13T16:00:00Z, 2024-02-14T16:00:00Z)`。本文件是作者检查记录，不签 §6。

## 主批次

[首批准入](CALIBRATION.md)有可读原榜实体、SHA-256、首尾与三段定位。新条/交叉条包含题摘，替换栏只用标题和具名精确版本定位。按长上下文/模型规模、系统执行/量化、对齐和评价、智能体/检索、多模态/世界模型、具身任务的主题路径看原榜；不是将 636 个不同 ID 当逐篇任务。跨栏主题用同一个 arXiv 正式 ID 去重，不跟随学科重复计数。

- 第一组 N82/83/115/155/186/281/317，主会话已做准入与指定 v1 原件局部复核。第二组 N26/28/38/107/153/276/279/339/340 已对精确 v1 的正文及直接相关图表读审，日级仍待非作者。
- 暂停 AI for Science 与领域专用应用，交叉榜 C341 结构已核但领域不纳入；另见 N2/N19/N39 样本。N222、N286、N292、N338 等含攻击信号仅作范围/安全排除，不提取攻防执行细节，不用名称多或结果高推新防御保证。OpenAI 的披露只保平台防御事实，不转载对手行为路径。
- N155：原 [RingAttention](https://arxiv.org/abs/2310.01889v1)2023 年已有独立原文，技术系列不是本日首次。 [LWM 项目页](https://largeworldmodel.github.io/lwm/)和当前作者仓与 N155 对齐。组织主页链接作者发布帖，但当前工具无法读该帖正文；仅按 [作者链接的 status ID](https://twitter.com/haoliuhl/status/1757828392362389999)推对象生成时标为 `2024-02-14T18:05:22.268Z`，即北京 02-15；这是字段推断，不能证明任何资产当刻首次公开。02-14 采用原榜的 v1 公开事件，仅取视频/文本课程与组合训练对照，不另计权重首发。
- N317：[abs 版本史](https://arxiv.org/abs/2402.08644)和[精确 HTML](https://arxiv.org/html/2402.08644v1)均实得 HTTP 200，官方 v1 提交 02-13 18:24:08Z、v2 至 v4 是之后的修订，所查版本史/页面无撤回标记。[正式 ICML](https://proceedings.mlr.press/v235/s24a.html)用于对齐作者和家族身份，不替 v1 表数据或公告。T2 的 num-samples 1/4 是同一 query 响应数，不是部署并发。T4 只给单响应的自适应结果。
- 末批追加 N44/N76/N99/N129/N133/N161/N194/N247/N300/N311、C359，位置在 §3/§4；N247 只采用评估人口和防御结论，不转载制备定向输入的方法。N17 [v1 PDF](https://arxiv.org/pdf/2402.07925v1)的 §3–4 是交互原型和定性例图，§5.1–5.2 将人评和更系统评估留作后续；未建立超出既有布局/区域条件的可迁移评估结论，作为具名普通关闭，不报精度。具名原件缓存 `/private/tmp/asd-author0215-main-<arXiv ID>.html`，追加原件 `/private/tmp/asd-author0215-more-<arXiv ID>.html` 与 N17 对应 `.pdf`。
- C359 原榜为 Cross，官方 [abs](https://arxiv.org/abs/2402.08164)主类 `stat.ML`、v1 提交 02-13 01:52:15Z（美东周一 20:52），晚于周一截止。按[发号时刻与公告规则](https://info.arxiv.org/help/availability.html)名义最早 02-14 01:00Z，[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2402.08164)由 `arxiv.content` 登记为 `findable` 的 `registered=2024-02-14T02:38:41.000Z` 给最晚界，两端均本窗。原榜与同日主类不另计，原件缓存 `/private/tmp/asd-author0215-c359-{abs.html,doi.json}`。

作者交接时重新把正文 32 个材料的 §3/§4 链接逐项对回来源：New 26、Cross 1、Replace 4、OpenAI 官方来源 1。31 个 arXiv 采用版和四项替换的前版均可定位到本地精确版本，未变更日期、评分或准入。7 项已有非作者证据记录，剩余 25 项和来源/排除抽检供独立复核；作者交接不代签。复读比较时特别区分 N38 奖励分数进入软/硬偏好目标（非单纯过滤）、N107 表 2 只测 ALFRED、N279 图 6/8 的 critic 与 policy 反侧、N340 表 1–4 分别测忠实度/拟合消融/帧数消融/模型调用。只写了 N317 的获准 Books 单段，实际 POST 待非作者。

## 替换栏定点

下表配版均由原榜 Replace 位 + arXiv submission history 确认；不取当前默认最新版。

| 原榜位 | 精确版 | 观察与处置 |
| --- | --- | --- |
| R440 | [v2](https://arxiv.org/html/2304.08467v2)→[v3](https://arxiv.org/html/2304.08467v3) | Gist token、训练 masking、评估与延迟已有；题摘/图 1/3 等有润色，未见本窗重要评价更正。 |
| R496 | [v1](https://arxiv.org/html/2309.07462v1)→[v2](https://arxiv.org/html/2309.07462v2) | 旧稿已有 PA、类别偏正和扰动对照，新版加 T2 weighted F1、附录 T3 Fleiss κ 与对齐人审的分布检查；入选重要修订。 |
| R509 | [v1](https://arxiv.org/html/2310.09518v1)→[v2](https://arxiv.org/html/2310.09518v2) | 原 interleave / spiral 机制及宏观平均、MMLU 分组稳定性已存在；新增方法对照及按类别分解表；入选重要修订。 |
| R550 | [v1](https://arxiv.org/html/2401.01335v1)→[v2](https://arxiv.org/html/2401.01335v2) | SPIN 目标和 Theorem 5.2/5.4 的前提与主表结果没有看到实质变化；追加相关工作、移动示例及公式编号，不重复。 |
| R563 | [v1](https://arxiv.org/html/2401.11911v1)→[v2](https://arxiv.org/html/2401.11911v2) | 偏好生成内容和 completeness 已有；新增 A.10 的 counter-memory 子集量，细化候选支持与相似度/记忆混淆；入选重要修订。 |
| R570 | [v2](https://arxiv.org/html/2401.14887v2)→[v3](https://arxiv.org/html/2401.14887v3) | 题摘、模型列表和说明文字在有界比较中改变，受限短输出/随机内容对照的主结论仍是旧项；不由版本号重收。 |
| R583 | [v2](https://arxiv.org/html/2402.00559v2)→[v3](https://arxiv.org/html/2402.00559v3) | 更正原排除：表 1 仅主评测 Reveal-Eval 列变化，证据对 3502→3608、逻辑步 1250→1390、逻辑正确 1063→1070、全对 CoT 200→204；总 CoT 1002、Reveal-Open 及表 3–4/6–8 分数不变。是主评测分母/计数的重要修订，不证明两版行级身份或已经重跑；已补入正文。 |
| R585 | [v2](https://arxiv.org/html/2402.00786v2)→[v3](https://arxiv.org/html/2402.00786v3) | 更正原排除：法语 §4.2.2 和表 4 都从 Easy 改成 Challenge；[作者数据发布](https://huggingface.co/datasets/manu/french_bench_arc_challenge)的任务名与例项 ID 支持 Challenge。表 4 数值及均值逐格不变；因影响 5-shot 基准身份和可比性，本窗作为评价纠错单记，已补正文，不重计模型或声称重跑。 |
| R593 | [v1](https://arxiv.org/html/2402.03181v1)→[v2](https://arxiv.org/html/2402.03181v2) | 抽取正文、标题及图表题注一致，未见新风险界或适用条件；不称二进制相同。 |
| R595 | [v1](https://arxiv.org/html/2402.03666v1)→[v2](https://arxiv.org/html/2402.03666v2) | QuEST 低位扩散微调已有，摘要的位宽/术语重写不等新硬件配置；方法/表格无实质差额信号。 |
| R604 | [v1](https://arxiv.org/html/2402.05643v1)→[v2](https://arxiv.org/html/2402.05643v2) | T1 重排 STORM/DreamerV3/TWM 并改 TWM 值；REM 本身的 IQM 和均值未变。主比较意义改变，入选重要修订。 |
| R608 | [v1](https://arxiv.org/html/2402.06126v1)→[v2](https://arxiv.org/html/2402.06126v2) | 正文抽取一致；同架构、数据及表述未见新稀疏机制或可量化比较变化。 |

这些是有题名/版本信号的差分，不表示已逐项对读 250 个替换版本；出现具体勘误或机制修订线索再定点核对应两版。缓存命名 `/private/tmp/asd-author0215-rabs-<ID>.html` 与 `/private/tmp/asd-author0215-rver-<ID>v<N>.html`。

## 来源实际停止点

- OpenAI [RSS](https://openai.com/news/rss.xml)同批缓存 `/private/tmp/asd-author23-openai-rss.xml`，02-13 Memory `00:00 GMT`、02-14 防御披露 `08:00 GMT`、02-15 Sora `08:00 GMT`。RSS 作为日期原字段，不把日期标准化精度解释为精确部署时刻。Google P6 与研究 Blog 的邻接和同日具名材料见正文 §2，后者链接旧 `2212.05908`，不是第一次公开旧机制。
- Google 的 [Premise Order 目录](https://deepmind.google/research/publications/75421/)写 02-14，有摘要而全文按钮仅链同一 arXiv。[v1](https://arxiv.org/abs/2402.08939v1)提交 `2024-02-14T04:50:18Z` 即周二 23:50 EST，晚于 14:00；[公告和发号规则](https://info.arxiv.org/help/availability.html)给下界 `2024-02-15T01:00:00Z`，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2402.08939)为 `arxiv.content`、`state=findable`，`registered=2024-02-15T02:27:07.000Z` 给上界。二者均为北京 02-15，仅关闭 arXiv 当窗归属；独立的机构同期全文没有证实，仍保留恢复条件，不转写他日。缓存 `/private/tmp/asd-author0215-datacite-2402.08939.json`。
- Anthropic 可读 [旧 Newsroom 过滤入口](https://www.anthropic.com/news?subjects=alignment)显示 02-16/12-19 邻接；缺同期 Research 可读记录，不能写 02-14 机构零命中。Qwen 英文 P8 的直接邻接为 03-28 MoE 与 02-04 Qwen1.5；Meta Blog P8 及具名 V-JEPA 为后日，发布卡片不是全部研究。Meta P19 复用缓存 `/private/tmp/asd-author0209-meta19.html`。
- Seed 官方游标 US/论文页 0、20、40 的实际返回 19、18、10，均报告总数 52；CN/论文 0、20、40 有游标无实体；US/博客 0、20 实返 2、0；CN/博客 0、20、40 实返 2、0、0。按本日 Asia/Shanghai 过滤 `ArticleMeta.PublishDate`，并用 `ExternalLinks` 中 arXiv ID 与原榜复算：两者均未命中。原件 `/private/tmp/asd-author23-seed-{US,CN}-*.json`；不把不完整回传记零。
- DeepSeek 三仓、ChatGLM3、ERNIE、Qwen1.5 以 UTC `since=2024-02-13T16:00:00Z&until=2024-02-14T15:59:59Z` 查询各自 GitHub 默认主线；缓存 `/private/tmp/asd-author0215-gh-*.json` 均是 200 空数组，仅证明所查窗口与分支。MiniMax 中文新闻末页用同批 `/private/tmp/asd-author0209-minimax.json`，最低 `2024-10-23T09:11:47.380Z`、`hasMore=false`。Moonshot 停在本窗之后的现有官方博客/变更日志；缺口保留恢复条件。
