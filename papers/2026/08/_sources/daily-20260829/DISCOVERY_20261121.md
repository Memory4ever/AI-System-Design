# 2026-08-29 Daily 补查：初始发现

补北京时间 2026-08-28 自然日；原 08-28 09:00 至 08-29 09:00 窗口、四项原候选与证据不动。原窗在周五早公告结束后起算，原无新 arXiv 不代表自然日早段无新刊。这里是已执行的查漏入口；不是验收。

## 日期页边界

[arXiv 08-28 日页](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-28)，12 个项目日频分类固定日、只换 `subject`，各显示数等于该段总数，不加总、不将整个公告页列为逐项审查分母。— 表示当前页无该段。

| 分类 | New / Cross / Replacement | 分类 | New / Cross / Replacement |
| --- | --- | --- | --- |
| cs.CL | 118 / 36 / 82 | cs.LG | 77 / 80 / 95 |
| cs.AI | 96 / 101 / 116 | cs.CV | 93 / 22 / 70 |
| cs.DC | 8 / 6 / 7 | cs.RO | 35 / 11 / 23 |
| cs.AR | 6 / 3 / 3 | cs.PL | 3 / 2 / 1 |
| cs.OS | — / — / — | cs.PF | 4 / 3 / 4 |
| cs.IR | 15 / 9 / 21 | cs.MA | 5 / 11 / 5 |

按项目题目同义词（如 speculative / LLM serving / GPU kernel / KV cache / OPD / world model / VLA / Agent memory）找相应标题，和 08-28、29 的原候选以精确编号去重。New 待定点题摘：`2608.26374` diffusion 生成长度控制、`26735` 多师蒸馏通用能力、`27409/27420` RLVR 合并/探索、`26453` 网络训练数据流、`26190` action-conditioned rollout、`26983` 长期记忆证据检索、`26872/27065` 流模型与视频自蒸馏、`27328` revisit consistency、`27367` encoder 成长、`26239/27406` 长期世界建模与跨本体控制。纯乳腺/医疗、茶叶、投研等领域案例不要列进来；有暴力或可操作攻击含义的条目不追方法。Replacement 定点信号：`2607.07050` tool-call 蒸馏、`2608.25553` 记忆验证、`2608.25643` 前一天新候选需避免重复、`2608.04893` latent 通信、`2606.08357` diffusion 循环、`2605.26678` KV 路由。只处理明确改变结论的当前精确版本，不遍历版本或全量论文。

## 机构和候选工程源

- [OpenAI RSS](https://openai.com/news/rss.xml) 1,421 项中 08-28 两项：[Cursor 供应决定](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) 14:00 +08:00（原日报已审，不改原时间），泰国支持创业 10:00 +08:00（业务，不纳）。
- [DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 项： [Gemini Omni 1.1 Flash](https://deepmind.google/blog/gemini-omni-1-1-flash-lets-you-build-with-more-control/) 原字段折 08-28 00:11:32 +08:00，原日报未列。需判断相对旧 Omni 真有编辑/控制可外部核验的接口差分，模型名、区域或规格不算机制。日期页的其它时区表述附记，不回改原候选日期。
- [Qwen Code npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 本窗仅 `0.22.2-nightly.20260828.7357136dd1`（08-28T03:37:30.887Z，`gitHead=27e3250147647e0eb805a7800df6957ce569eeb3`）。用 [精确 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.2-nightly.20260828.7357136dd1) 与上一已发行版核实际新边界，勿合入所有变更。
- [Kimi Code 作者 npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) 本窗 `0.39.1`（08-28T10:01:03.520Z）；[官方日志](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)在 0.39.0 段标出 0.39.1 的跨会话权限状态修正，二者不合并归属。只以可复查原件验证会话身份/状态隔离，禁写触发、绕过或操作；不以 release note 自证权限安全。
- 腾讯混元动态 Research 明确停止，不能再次进入该目录或绕路；原 Hy4 项及旧证据冻结，不衍生补扫。Anthropic 原两个评估家族同理按精确身份去重，不重开已验原结论。
