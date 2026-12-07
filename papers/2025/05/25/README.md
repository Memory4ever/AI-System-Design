# Daily Research — 2025-05-25

**规范：** V3
**窗口：** 2025-05-24 ～ 2025-05-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T14:11:00+08:00

## 1. 结论

本窗有 1 个候选家族，完成 1 项针对部署和安全边界的深入审阅。OpenAI 宣布 ChatGPT Operator 更换为 o3 版，而 API 仍基于 GPT-4o；新版本继续使用浏览器动作专用的确认、拒绝及监控，不能把聊天模型更强或同一品牌名称当作代理部署已继承相同验收。系统卡提供同一确认测试的有限比较，不提供线上动作安全率。长期控制机制已由 Books 覆盖，未改书。

arXiv 本窗无常规公告；机构来源另行检查。历史目录的未恢复范围与明确停查项隔离，不能据本报告推出无遗漏。原始日期、检索停止位置及排除理由见[来源记录](../_sources/daily-20250525/SOURCES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research / News 的模型与安全子类；公告与系统卡原件定点恢复，`@OpenAI` 公开记录确认 o3 Operator 一项 | 已检查 | 旧 News 分页未返回目标年月；范围限于可定位的模型、系统与安全材料 |
| SRC-ANTHROPIC | Research / News 及相邻 Claude 4、ASL-3 原件，均原载 05-22；窄检 05-23～05-25 的模型与部署说明 | 已检查 | 当前 Research / News 首屏不能代表历史完整列表 |
| SRC-GOOGLE-AI | DeepMind News 第 7 页 May 2025 段至 April（第 8 页已进入 March）；Google Research 的 May 2025 月档与 Publications 入口 | 受阻 | 年索引不等于逐日记录；无法排除一条目录结果与用户指定停查单件同族，因此隔离，不采信初检处置或继续追查 |
| SRC-META-AI | Research → Blog `page=4` 与 Global Search `page=5` 的 05-21～05-27 附近主题项；无拟纳入发布 | 已检查 | 只对有日期的模型、架构及研究发布判断，不把入口页首屏当作历史全集 |
| SRC-QWEN | 旧官网 Blog 第 2 页从 06-05 跨过本窗至 04-29，核 Qwen3 技术报告链接和 Qwen3 Releases；无独立窗内事件 | 已检查 | 无 |
| SRC-DEEPSEEK | 官方 News 的 DeepSeek-V3-0324 → DeepSeek-R1-0528 边界及 DeepSeek-V3 Releases；未见 05-24 事件 | 已检查 | 无 |
| SRC-MOONSHOT | Kimi Platform Blog 的 05-06 → 07-11 段及 Moonlight Releases；组织在 UTC 窗内无新公开 repo 返回 | 已检查 | repo 创建查询不覆盖既有 repo 的非 Release 提交 |
| SRC-TENCENT-HUNYUAN | 按用户授权停止整源及替代入口查找 | 受阻 | 仅在用户恢复授权后重新检查 |
| SRC-ZAI | 官方 Research 可提取列表止于 12-09，发布说明也未回到目标日；另核 GLM-4 Releases、窄检 05-23～05-25 | 受阻 | 历史 Research 目录未恢复；不把既有仓库或搜索结果等同于旧目录 |
| SRC-BYTEDANCE-SEED | Foundation / Visual / Audio / AI Infra / Frontier 官方博客的 2025-05 相邻段；论文页、已定位的 MMaDA 原件及 Seed1.5-VL Releases；无新增候选 | 受阻 | 论文目录仅返回较新批次；官方研究博客覆盖与论文目录缺口分开 |
| SRC-BAIDU-ERNIE | 旧中文博客跳现首页；当前 Research 最早可见 06-30，PaddlePaddle/ERNIE 窗内 commits 为 0、可列 Release 无 05 月发布 | 受阻 | 05 月旧技术博客目录未恢复，不能由仓库记录推出目录零命中 |
| SRC-XIAOMI-MIMO | 官方 Research 的 MiMo 05-12 → MiMo-VL 06-04、MiMo Releases 与 UTC 窗口新 repo 检查 | 已检查 | 无 |
| SRC-MINIMAX | 中英文博客当前均未回到本窗；补 GitHub MiniMax-01（01-15）及 MiniMax-M1（06-14 公告线索）、Agent Research 目录及仓库发布 | 受阻 | 05 月旧技术博客目录未恢复；现有仓库证据不外推 |
| SRC-ARXIV | [2025 年有效的官方公告表](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)覆盖所有指定分类：本窗对应纽约周五中午至周六中午，无常规公告；复核一条 HF 日期冲突线索 | 已检查 | 无具体异常公告线索；不对站外首公开作结论 |
| SRC-LLAMA-CPP | 补检触发：官方音频支持 discussion `#13759` 与 `#13623/#13714/#13760` 实际公开/合并日期；均窗外 | 已检查 | 只核触发的音频路径，不逐项扫描 PR |
| 表外：[第 28 届 ChinaSys 研讨会](https://www.cqu.edu.cn/info/1111/60161.htm) | 只核 05-24 的 SimAI / KTransformers 报告，作者记录与已有成果对照 | 已检查 | 可核材料确认研讨报告，不提供本窗一项可证的新增实现或研究结论 |

其余按需来源无已发现的当窗触发。每周来源未扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGPT Operator 更新至 o3：OpenAI 官方公告](https://x.com/OpenAI/status/1925963018791178732) | 2025-05-24 | 从 GPT-4o 更换浏览器代理骨干，但 API 留在 4o 且浏览器代理继续使用动作专用训练和运行期防护，因此模型、产品入口及动作约束应分别验收；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 Human-in-the-Loop](../../../../books/part-07-agent/81-workflow.md#human-in-the-loop)、`PLATFORM-SECURITY` [Ch72 工具安全边界](../../../../books/part-06-ai-infrastructure/72-security.md#prompt-injection-与-tool-boundary)；仅保留该版本的部署和对照事实 |

## 4. 证据与知识整合

### [ChatGPT Operator 更新至 o3：OpenAI 官方公告](https://x.com/OpenAI/status/1925963018791178732)

作者机构的部署公告由[平台官方嵌入记录](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FOpenAI%2Fstatus%2F1925963018791178732)确认身份，公开时间来自[平台 syndication 原件](../_sources/daily-20250525/SOURCES.md#openai-o3-operator)。北京 05-24 是公告日期，不是系统卡网页上 `May 23, 2025` 的推定时刻，也不证明全部账户何时切完。

[May 23 系统卡增补 PDF](https://cdn.openai.com/pdf/4375e605-f9a6-438d-bcc8-190599c183a6/o3_cua_system_card.pdf)引言、§2 表 3 及 §§2.1–2.3：当时的 ChatGPT Operator 从 GPT-4o 版切至 o3 版，API 版仍为 4o；o3 Operator 不具备原生代码环境或终端。既有多层防护未因底模替换而取消。卡片描述对浏览器代理专门调优的拒绝、动作前确认、特定高风险网页的 Watch Mode、以及发现可疑迹象时暂停的运行期监控。模型内训练与产品外部控制两层并存。这里的证据支持要求对实际产品执行路径重测，不能从底模分数推导 API 或代理的动作安全。

§2.2.3 将 o3 Operator 与旧 4o Operator 放进同一个作者的确认测试，报告需确认动作的确认率为 94% 对 92%；这是该测试中的确认行为，不是所有任务的安全率、执行成功率或底模替换的单因素消融。测试总样本量、重复次数/区间、评估器细节、硬件、精度、推理批量与并发未披露；调用长度和延迟 SLO 也未用于该指标。更换骨干、专门安全调优和产品防护不能从这组比较分离归因；监控误报成本、用户等待和线上残余风险没有可量化的结论。未核内部实现或线上复现。

Books 不改。[Ch81 Human-in-the-Loop](../../../../books/part-07-agent/81-workflow.md#human-in-the-loop)已经把批准绑定到待执行对象和当前状态，并区分询问、接管与交还；[Ch72 Prompt Injection 与 Tool Boundary](../../../../books/part-06-ai-infrastructure/72-security.md#prompt-injection-与-tool-boundary)已把外部内容、权限和执行核验分层。系统卡是同类机制的一次已披露产品切换，不新增独立控制机制，也不证明普适的监控阈值或权限保证。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；只在取得相应材料或授权后定点重开。

- 腾讯混元按用户指令不查整源或替代入口。Google 的指定单件和月档中的可能同族项均隔离；不采用该月档条目的初检结论，不继续追查身份或替代原件，仅在用户明确授权后恢复。
- 本窗终态保留的历史目录切片：Z.ai 历史 Research、Seed 历史论文目录、ERNIE 旧中文技术博客、MiniMax 2025-05 旧技术博客。现有官方入口、定位材料及失败范围见[来源记录](../_sources/daily-20250525/SOURCES.md)。只缺可定位到本窗的原始列表批次或带确切同日公开依据的相关作者原件；目录页未恢复不计为零命中，不进入候选、Books 或覆盖保证。取得后只重开对应来源在 05-24 的模型与系统切片。

## 6. 复核

复核者：root（非本日作者）

结论：通过

逐项核对唯一候选：官方发布者及北京时间、系统卡 §2.2.3 的同一确认测试、产品与 API 的范围，以及 Ch81、Ch72 对审批和运行期权限的具体承载。检查同窗 arXiv 官方日程及 HF 相邻日重收录，未把周末无公告误用于站外首公开。Google 月档初检中可能涉及用户停查的结果改为隔离，不把目录缺口当作零命中。未逐页重扫机构全量历史档案，未验证线上安全率；机器校验另核结构和字段一致性。
