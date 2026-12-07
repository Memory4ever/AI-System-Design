# 2026-08-27 Daily：增量补查初始发现

北京时间 2026-08-26 自然日。原滚动窗及 32 个原候选冻结。以下是已执行的入口和停点，待本日作者确认准入、审阅、Books 处置与独立终审，不是完成声明。

## arXiv 日期页与主题补查

[arXiv 08-26 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-26)，同日期置换 `subject` 检查 12 类。按原页分开 New、Cross、Replacement 段；分组显示数均等于该段总数。重叠不加总，没有三段的类别按本次回显记 `—`。通过标题主题只找到线索、不直接准入；与 08-26/27 冻结表做精确编号去重，不搬已有日期。

| 分类 | New / Cross / Replacement | 分类 | New / Cross / Replacement |
| --- | --- | --- | --- |
| cs.CL | 52 / 37 / 75 | cs.LG | 85 / 71 / 122 |
| cs.AI | 117 / 112 / 126 | cs.CV | 95 / 17 / 82 |
| cs.DC | 10 / 9 / 8 | cs.RO | 32 / 11 / 35 |
| cs.AR | 9 / — / 5 | cs.PL | 3 / 4 / 8 |
| cs.OS | — / — / 1 | cs.PF | — / 5 / 4 |
| cs.IR | 13 / 8 / 15 | cs.MA | 3 / 10 / 11 |

定点题摘候选线索都是 08-26 `New`，仅在确认机制、证据和身份后入：`2608.23806` MoE embedding 的服务吞吐边界；`24024` 搜索 Agent 档位的取证校准；`24310` 搜索蒸馏及 RL 控制；`24314` voice-agent judge 的可靠性/校准而非榜单；`23720` 同一世界与不同架构的表示一致性；`24646` 扩散 on-policy 自蒸馏；`24680` 游戏实轨迹作为世界模型训练接口；`24855` 生成式 latent planning；`24042` VLA 技能检索与迁移代价；`24603` 夹爪适配是否超出个别硬件方法。`23953` harness convergence 或 `07265` 只是 Cross 时，不因另一类索引重开首次公开。`2607.04469` joint commitment、`2603.00188` ST-Lite、`2606.18974` Visual-OPSD、`2608.01381` DreamTrajectory、`2608.11668` HBF 在 Replacement 中，只检查具名且会改结论的版本，不用修订数扩池。清楚的领域应用、缺少差分的纯 survey 或局部 benchmark 停在初筛，不访问攻击方法。

## 官方机构与项目

- [OpenAI 原 RSS](https://openai.com/news/rss.xml)（1,421 项）有 4 个本窗 `pubDate`，两则教学类均 08-26 18:00 +08:00，一则产品客户用例与 [Hugging Face 评测事故](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) 08:00 +08:00。事故在 08-27 原报告已审，仅去重；教学/产品客户见原题，若非技术机制，不为零申报。GLM-5.3-Flash 也在 08-27 原候选，机构重复披露须定点去重。
- [Qwen Code npm 注册表](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 08-26 BJT 命中 `0.22.1`、`0.22.0-nightly.20260826.a6d30ebc6b`、`0.22.2-preview.0`、`0.22.2-preview.1`、`0.22.2`，原 UTC 分别 `2026-08-25T17:45:44.326Z`、`2026-08-26T00:47:16.592Z`、`01:48:18.876Z`、`06:11:32.845Z`、`12:55:44.532Z`。同日同机制不当五个家族；`v0.22.2` [官方 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.2) 以相邻 08-25 的夜版先筛重叠提交。定位 #9723 可控构建环境、#9873 注册前编译要件、#9626/9705 会话生命周期、#9962 MCP 恢复先作为假设，不把清单视为实现，不复述安全边界突破。两个更早同日 tag 的 release HTML 未返回可比较的变更段，不以空响应证明无更早同日发行；需要时从 npm 对应 `gitHead` 和 exact 文件判断。优先核实本日一个发布家族及 1–3 个实际新增合同，不走整 release 安全审计。
