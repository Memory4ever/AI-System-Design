# Daily Research — 2026-09-06

**规范：** V3
**窗口：** 2026-09-05T09:00:00+08:00 ～ 2026-09-06T09:00:00+08:00
**窗口说明：** 按用户授权保留原滚动窗、候选判断与有效证据，只补前一自然日遗漏。
**补充窗口：** 2026-09-05 ～ 2026-09-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T21:55:00+08:00

## 1. 结论

增补确认 **1 个材料家族（Qwen Code 同日夜版及预览版）**，因实际发布与安全约束改变而定点深入，已通过独立终审。跨会话消息是否投递，不等于它能授权工具执行；长任务何时结束一轮以交给核验器，也不等于任务已完成。这次预览版还把 Skills 的工作区配置与活跃运行时目录分开。均只保留精确版本与证据，不改 Books。

**原滚动窗历史结论（原检查 2026-09-07T11:32:46+08:00）：** 原检查没有通过贡献筛选的材料家族。arXiv 原滚动窗没有计划内公告；Google 年度目录原有 235 项已找到起点之前的完整公开观察，无须以逐篇精确首发日替代这一证据。

原滚动窗排除了四个易误计的线索：Google 新上架的 CSIG 原始出版在 08-11；Meta 09-06 卡片 Text-Audiobox 的同一论文已于 09-04 公告；OpenAI 同为 09-06 页面日期的 Research acceleration 与 An Alien Mind 由官方 RSS 分别定位到 16:00 和 17:00+08，均晚于原滚动窗截止。原报告未对窗外材料重复评分，没有 Books 写回；当时补入的六个厂商入口、已恢复的 MiMo／MiniMax 日期和浑元目录限制均保留，原独立验收不延及本次补窗。

## 2. 来源覆盖

下表保留原滚动窗的检查证据，并补记 09-05 北京自然日的日期水位。实际入口、分页／停止位置、发布与筛选依据见[增补记录](../_sources/daily-20260906/SUPPLEMENT_20261121.md)和[官方 arXiv 日页／RSS 初始核查](../_sources/daily-20260906/DISCOVERY_20261121.md)。补查重用有效的历史原件观察，不继承旧候选结论或验收状态。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/)与[RSS](https://openai.com/news/rss.xml)交叉核对。原 RSS 把 Research acceleration、An Alien Mind 定位到 09-06 16:00、17:00+08，归 Sep07；补查 RSS 1,421 条按日转换，09-05 无命中 | 已检查 | 限官方索引、RSS 和两篇已定位原件 |
| SRC-ANTHROPIC | 原 FLT 的官方 `publishedOn` 属 Sep05 日报；补查[日期目录](https://www.anthropic.com/research?hsLang=en)相邻 09-09、09-04、08-28，没有 09-05 独立题目 | 已检查 | 无 |
| SRC-GOOGLE-AI | 原研究目录 16 页 236 项，原 235 项的公开详情于 09-04 12:04～12:07+08 获 HTTP 200，URL、标题与 payload 哈希逐项匹配；新增 CSIG 原始日期 08-11。补查 DeepMind、Google Research 两 RSS 各 100 条，无 09-05 日期命中 | 已检查 | 旧观察排除已见项目的当日首发，不排除未收录或后补登记 |
| SRC-META-AI | [官方 publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)原结果第 1–2 页已至 5 月；可见近邻 09-07／09-06／08-04，无新增 09-05 卡片。09-06 Text-Audiobox 是 Sep04 已公告同一家族 | 已检查 | 限相关目录卡片，不能由收录日推断论文首发 |
| SRC-QWEN | [英中 Research API](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)各 41 条，目标日邻项 09-03／09-18。Qwen Code GitHub 有两次当日发布，npm 核到相应制品；按家族归并，晚版 npm 跨午夜不重计 | 已检查 | 版本证据，非运行时验证 |
| SRC-DEEPSEEK | [官方更新日志](https://api-docs.deepseek.com/zh-cn/updates/)09-10→08-21，无当日条目；原官网研究与 08-21、08-13、07-31 发布线索不变 | 已检查 | 无 |
| SRC-MOONSHOT | 两官方博客及原 43 仓库 release 相邻观察不变。补查 kimi-code／kimi-cli 的发布首页各到窗口以前，kimi-code 相邻 `0.41.0` 为 09-04、`0.42.0` 为 09-09；Kimi Code npm 无当日制品 | 已检查 | 限模型／研究与具名 release、npm；push 不等于 release |
| SRC-ARXIV | 原四主类与公告日程不变；09-05 [Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-05)实查 12 类均无 New／Cross／Replacement 分组，09-04 有分组为正对照 | 已检查 | 不以提交日期或空查询推断全领域无论文 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)原用户截图九行最上 08-28；既有停止有效，本轮未复访 | 受阻 | 需涵盖 09-05 的“全部”列表官方导出／截图或当日具名官方条目 |
| SRC-ZAI | [研究时间列表](https://www.zhipuai.cn/zh/research)已到 08-26、08-14；官方发布说明同样已到 08-26、08-18 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)对应官方论文目录，按日期降序首 20 项从 09-19 越至 09-01／08-31；实际检查的五个相关博客分类页日期卡均无 09-05 | 已检查 | 限相关官方目录和有信号的发布，非机构全历史 |
| SRC-BAIDU-ERNIE | [官方博客](https://ernie.baidu.com/blog/zh/)11-05→05-09，原 04-30／02-09 条目不变；官方代码 release feed 无当日项 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [Paper／Blog](https://mimo.xiaomi.com/)原日期证据至 06-29 和更早；`0.1.14` npm 公开是 09-02（归 Sep03 日报），GitHub 09-23 后发；[npm 历史](https://registry.npmjs.org/@mimo-ai%2Fcli)无 09-05 制品 | 已检查 | 限具名 release，不扫描普通提交 |
| SRC-MINIMAX | [中英研究](https://www.minimax.io/blog)10-19→08-13，Code 技术博客最早 09-19；原 05 月 Agent Team 日期已恢复 | 已检查 | 无 |

没有触发其他按需来源，未扫描周频来源。明确窗外的材料不为本日报重新深入审阅；真实归属由公开日期决定，不以补查日期或版本字符串替代。

## 3. 候选与判断

原滚动窗历史候选为 0；以下是一条增补家族，不把夜版、预览版及其 npm 分发计成多个候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code 09-05 发布家族](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.0-nightly.20260905.e3d26283e6) | 2026-09-05 | 夜版及[同日预览版](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1-preview.0)将跨会话入站分类、工作区 Skills 的版本和 Goal 终态前核验落实到运行时边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：版本特定实现与回归证据，不修改现有平台知识边界 |

## 4. 证据与知识整合

### [Qwen Code 09-05 发布家族](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.0-nightly.20260905.e3d26283e6)

**早版改变入站消息的准入，不改变工具授权。** [#11026](https://github.com/QwenLM/qwen-code/pull/11026)将默认即时投递限于同审批类别；跨类或未声明类别先留置，接收方策略变化后仍可能重新判定。可信工作区可把上层设置收得更严，不能放宽；系统级策略仍优先。维护者的 Linux 实机 socket 与 gate 回归支持这一路由，不证明发送者身份、消息已读或动作已被批准。自动策略误拒后的人工确认仍只对相应动作有效，[#11025](https://github.com/QwenLM/qwen-code/pull/11025)没有将它升级为持续授权，确定性保护仍优先。

**晚版增加两条此前夜版未含的边界。** [#10697](https://github.com/QwenLM/qwen-code/pull/10697)分开 workspace 的持久 Skills 配置与运行时发现目录，用配置 revision 与 runtime epoch 拒绝迟到的旧结果；发现未就绪仍可返回配置目录，旧 daemon 保留既有路径。[#11011](https://github.com/QwenLM/qwen-code/pull/11011)修正 ACP 未结束 Goal turn 导致独立验证迟迟未启动的问题；证据目录饱和时可先保存检查点，不记终态提案。每批工具响应要先保全，权限取消与循环保护仍优先，渠道交付另有最终回复约束。维护者测试支持这些局部状态迁移，不等于 UI 全平台验收或实际长跑复现。

两个版本公告还包含更早公开合并的 [writer lease](https://github.com/QwenLM/qwen-code/pull/10924) 与 [连接日志防护](https://github.com/QwenLM/qwen-code/pull/10945)，只说明当前制品的继承边界：仍是原单 daemon 所有者模式，不能证明多写；日志修复防止新泄漏，不清理历史产物。预览版 09-05 23:56:57+08 已在 GitHub 公开，09-06 00:12+08 的 npm 是同一事件的第二种分发。精确 UTC、对照与排除样本见[增补记录](../_sources/daily-20260906/SUPPLEMENT_20261121.md#qwen-code同日两次发布一个家族)。

**Books 不变。** `AGENT-PLATFORM` [Ch84 的 Workspace 与会话生命周期](../../../../books/part-07-agent/84-agent-platform.md#workspace-是长期行动的隔离单元)已明确 scoped policy、恢复不继承权限，以及受理／收尾与执行结果的区别。本次补的是 Qwen Code 具体 host 和版本的兑现与兼容性，不从局部回归推广通用 ACL、跨环境迁移、可恢复性或性能保证。

### 原滚动窗有效证据：四项日期或身份排除

原滚动窗没有候选进入证据审阅，因此没有此范围内的 Books 写回。

- [CSIG: Congestion Signaling for Datacenter Transports](https://research.google/pubs/csig-congestion-signaling-for-datacenter-transports/) 是Google目录235→236的唯一新slug；出版方提交的[DOI元数据](https://api.crossref.org/works/10.1145/3789240.3829179)给出online date 2026-08-11、print date 2026-08-17。目录插入不能替代论文首次公开，也没有发现本窗的重要修订事件。
- [Alignment-Free Text-Audiobox](https://ai.meta.com/research/publications/alignment-free-text-audiobox-for-voice-dubbing-and-full-duplex-dialogue-synthesis/) 的Meta卡片只写Sep06，不能提供09:00边界；同一[arXiv:2609.03992v1](https://arxiv.org/abs/2609.03992v1)已由Sep04官方cs.CL公告列表与公告日程定位到08:00+08。因此在Sep04家族内处理，不能因公司再次上架就在本日重复准入。
- [Research acceleration: The view inside OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/) 页面只显示Sep6日期，但官方RSS的`pubDate`为`2026-09-06T08:00:00Z`，即16:00+08；正文含内部研究加速测量，贡献筛选留给Sep07，不能在本日报提前准入。
- [An Alien Mind](https://openai.com/index/an-alien-mind/) 页面同样只显示Sep6日期，但官方RSS的`pubDate`为`2026-09-06T09:00:00Z`，即17:00+08；正文是实质性Safety/Research论述，贡献筛选同样留给Sep07。

Google原235项另由窗前完整公开观察排除本窗首次公开；其精确首发日仍可能影响更早日报，但不再影响本窗。存储对象的创建时间并不证明当时已公开，本轮没有用GCS timeCreated替代公开访问证据。没有论文原文阅读、实验复现或Books整合由此被虚构出来。

## 5. 缺口与下一步

浑元 Research 的既有平台停止保留：用户截图九行均窗外，不能证明未显示部分没有 09-05 事件。本轮没有复访、换入口或重复索取。该本窗终态保留项不用于正面证据、Books 或无遗漏断言；定点重开条件为收到覆盖北京时间 09-05 的官方“全部”列表导出／截图，或该日具名条目的官方链接。

只复用 Google 起点以前的公开观察以约束已知条目，不代替更早日期的首发复核。补窗一个家族已处理，Books 与独立复核无待办。

窗外线索：Text-Audiobox 的 09-04 arXiv 归属与贡献关闭理由见[前日报](../05/README.md#2-来源覆盖)；Research acceleration、An Alien Mind 及 09-06 09:00 后的代码活动留相应窗口，不在本日报提前研究。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

补窗核 12 个周六官方日页、三个 RSS 与当日实际两次 Qwen Code 发布。复查夜版入站与授权分工、预览版的 workspace Skills 和核验终态；晚版先在 GitHub 可取、npm 跨午夜不重计，早些合并的继承行为不是本轮新事件。抽查 Text-Audiobox、MiMo 精确日期及仅界面改动；实际对照 Ch84 的 workspace / policy / 运行态分责，无必要书稿写入。V3、链接和限定范围差额检查通过。

`/root/screen_sep01` 的原滚动窗验收与原窗口四项日期／身份证据仍保留，不能替代本次补窗复核。
