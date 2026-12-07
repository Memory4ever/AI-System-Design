# 2026-08-26 Daily 补查：官方初始发现

补窗：北京时间 2026-08-25 自然日。原 08-25 09:00 至 08-26 09:00 窗口及原 55 项冻结；08-25 已收录事件保留原归属、不重计。以下是初始发现和来源实据，不表示已有审阅、Books 判断或当日验收。检查于 2026-11-21 20:32–20:34 +08:00。

## arXiv 官方日期页

[实际查询](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-25)固定 `date=2026-08-25`、将 `subject` 换成下表 12 类，逐次读公告标题和 New / Cross / Replacement 边界。每个数字均是页面显示数等于原分组总数，已到当日列表结尾；跨列和不同类别相互重叠，既不是今日新增唯一数，也不当候选分母。

| 分类 | New / Cross / Replacement | 分类 | New / Cross / Replacement |
| --- | --- | --- | --- |
| cs.CL | 141 / 64 / 128 | cs.LG | 164 / 131 / 195 |
| cs.AI | 165 / 200 / 223 | cs.CV | 185 / 49 / 119 |
| cs.DC | 13 / 9 / 21 | cs.RO | 80 / 13 / 53 |
| cs.AR | 10 / 6 / 5 | cs.PL | 7 / 4 / 5 |
| cs.OS | 1 / 1 / 1 | cs.PF | 1 / 2 / 2 |
| cs.IR | 26 / 18 / 26 | cs.MA | 8 / 13 / 11 |

先排除 08-25、08-26 原报告中已有的同号行（仅定点交叉去重，不移动日期），再用 `KV cache / speculative decoding / GPU kernel / inference engine / MoE / post-training / test-time scaling / agent memory or harness / world model / VLA` 等词在日期页定位少量题目。词只找线索。新刊具名题摘待核：`2608.21840` 专家数与 SSM 动态反证；`22191` 软件 Agent 的探索/提交路由；`22215` 快写与慢整理的记忆生命周期；`22364` 世界动作模型的视频与动作后训练；`22419` 固定条件下 VLA 输入缺失对照；`22750` 对象动力分解；`22764` 世界模型表示稀疏条件；`22767` memory retrieval 经验分摊；`22898` diffusion LM 自蒸馏；`22971` 并行模型预算与 embodied 评价；`23070` 仿真有效性而非仅生成外观；`23167` diffusion LM suffix 机制；`23189` 交互世界模型；`23268` 多模态上下文信用；`23552` 自改进 harness；`21740/23478` 反事实和意图蒸馏区分具体状态/对照。医疗世界模型、交通风险/桥梁检测、临床分类等标题范围明确的应用不形成候选；安全信号只核安全合同/防护边界，不展开攻击方法。

Replacement 先查当前 exact version 的实质信号，拒绝以出现于替换列表作为准入。定点高信号待核：`2608.01347` harness 成本；`2608.05687` diffusion LM commitment 顺序；`2606.14782` VLM KV；`2607.12550` KV rank/bit；`2608.11829` OPD；`2509.23928` VLM speculative；`2606.28455` 世界模型状态诊断；`2608.07265` 潜在几何；`2606.03770` serving。不复看早版全文；只有明确贡献、撤回、纠错或实质修订才处理影响区。若只是表记、代码链接或局部对照不改变原判断，不另计事件。

## 日频机构 / 制品高信号

- [OpenAI RSS](https://openai.com/news/rss.xml) 1,421 项中 4 项落窗：[Jalapeño 首次测试](https://openai.com/index/jalapeno-first-results/) 15:00、[同日全栈解读](https://openai.com/index/the-full-stack-behind-abundant-intelligence/) 15:05、[Admin 插件](https://openai.com/index/introducing-admin-plugin/) 与一则影响活动披露均为 08:00（均 +08:00）。优先 Jalapeño：明确讨论 prefill/decode 的不同资源压力、状态显式放置与局域性、同一联网域与可按阶段调度的资源；有同一用户延迟点的评价主张，但每瓦比较混合公布额定 chip 功耗与其自测功率解释，不能写整柜能源或通用胜负。评价核附录的固定模型、硬件、精度、长度、batch/concurrency 与 SLO；字段缺失就不搬倍率。解读同一结果，不重复计。Admin 检查产品操作是否只复用已有租户角色和审批、不披露可迁移机制；影响活动披露不转述方法，不先作候选。
- [Qwen Code npm registry](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 仅命中 `0.22.0-nightly.20260825.22bb5e8b9f`（`2026-08-25T00:51:44.346Z`）；[官方精确 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0-nightly.20260825.22bb5e8b9f) commit `5317d40…`。与 08-24 发布列表对比，08-24 的 #9499/#9098/#8992/#9763 在两版都出现、不重计；只定点核 08-25 新的 #9806/#9837 显式用户启动与 grant scope、#9793 嵌套批准接收者、#9471 fork 缓存隔离、#9425 创建子会话的宿主能力边界。前两组大概率同一发行家族；非独立发布、UI、更名/日志不当候选。未验证交付快照与更早实际版本时不可当定论，也不复述利用链。
