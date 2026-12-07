# 2025-W43 每周机构检查

区间 2025-10-19 至 10-25 北京时区。[原始机构查询索引](./ORG_SOURCE_INDEX.json) · [本周定点请求](./EXACT_SOURCE_INDEX.json.gz)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-09 机构消息 → [10-24 AI Studio](https://mistral.ai/news/ai-studio/) → 11-19 后续条目。 | 已检查 | 首方披露 prompt/model/dataset/judge 草稿到运行版本比较、trace/eval/反馈等产品接口，当前公开材料无可核的新状态机、工程实现或净收效。关闭产品公告。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 未提供此窗日期页。[Research 第55–63条](https://allenai.org/research?o=54) 10-16 olmOCR 2 → 10-22 OlmoEarth → 11-04；[Open models impact](https://allenai.org/open-models-impact) 的 October 页定点查案例。 | 受阻 | 历史 Papers 可核日期切片仍缺，Research/Impact 不代替。10-22 OlmoEarth 为地球观测产品。10-24 解读采用实际早稿分责。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 05-29 Kontext → 11-25 FLUX.2；[Blog](https://bfl.ai/blog) 当前可见日期与首方限定补检。 | 受阻 | 主体研究目录穿窗，但 Blog 当期历史段不充分。以可读当期归档或具名材料恢复。 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) 与 [历史 Blog](https://www.pi.website/blog) 最新请求及期内机器人/VLA 限题补检。 | 受阻 | 没有能核 10-19～25 连续范围的历史入口。已证 Apr22 π0.5 与 May28 knowledge insulation 不代目标。 |
| SRC-WORLD-LABS | [Research／Insights](https://www.worldlabs.ai/blog) 10-16 RTFM → 10-28 SplatTransform → 11-10 Marble 邻页。 | 已检查 | 本窗仅目录日期边界，RTFM 复用 W42，后续作品交 W44。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 机构消息 → 2026-07-26 合作。 | 已检查 | 可读当时两侧，无本窗技术正文。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [Newsroom](https://reflection.ai/newsroom) 可查到早侧 08-09 文章和 2026 当前新闻。本周日期切片的模型/API 限定搜索。 | 受阻 | 2026-10-22 status 不能回填 2025，需有日期的历史官网或原技术版本。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 2026-03-10 才正式启动。 | 不适用 | 早于可证对外入口。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 09-29 LoRA → 10-27 Tinker，[News](https://thinkingmachines.ai/news/) 10-01 → 10-29。 | 已检查 | 早期服务和技术文分开，10-27 交 W44。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) Aug27 Environments Hub → Oct27 Environments Program，按官网列表截止。 | 已检查 | 10-27 转 W44，无本窗具名技术事件。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 10-16 日本当地日 ShinkaEvolve 续篇 → 10-30。首方引文日期已与 W42 绝对时区核对。 | 已检查 | 10-15 BJT 后续复用 W42，10-30 所见归 W44。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 首发 2026-05。 | 不适用 | 早于可证对外入口。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早见 2025-12-01，[Publications](https://www.mindlab.im/publications) 后于该日。 | 不适用 | 当时无已证发布入口。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 的 MAGI-1、[项目 release](https://github.com/SandAI-org/MAGI-1/releases) 无 tagged Release，[MagiAttention 第2页](https://github.com/SandAI-org/MagiAttention/releases?page=2) v1.0.4 10-13 → v1.0.5 11-19。 | 已检查 | 既有 MagiAttention 1.0.4 消费 W42，不由 README 后改日期倒投。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 从 09-30 LoCoMo 到 11-18/24/26 的博客日期。 | 已检查 | 只覆盖当前可见技术目录，两侧相关事件分别不进本周。 |
| SRC-METR | [Research](https://metr.org/research/) 10-14 MALT → 11-19，[Updates](https://metr.org/blog/) 10-23 gpt-oss review → 10-28，[Notes](https://metr.org/notes/) 10-06 → 11-04。 | 已检查 | 10-23 保留审阅独立性与评价先纠错再重测的审计边界。危险能力增强内容停止。 |

## 代表性排除与首发分责

- Ai2 10-24 [knowledge cutoffs](https://allenai.org/blog/knowledge-cutoffs) 是对 [2403.12958](https://arxiv.org/abs/2403.12958) 的科普，模型被训练文档新鲜度、困惑度和真实版本身份已有核心。 [Studying how models learn](https://allenai.org/blog/studying-how-models-learn) 指向 [2406.11813](https://arxiv.org/abs/2406.11813)。[Machine unlearning](https://allenai.org/blog/machine-unlearning) 与 [MathCAMPS](https://allenai.org/blog/llm-math-skills) 分别回链 [2504.05058](https://arxiv.org/abs/2504.05058) 和 [2407.00900](https://arxiv.org/abs/2407.00900)。[Olmo and equivalent facts](https://allenai.org/blog/equivalent-facts) 仍是既有研究解释。已读项目没有新增处理协议、训练对照或数据角色。医学个案按范围排除。OlmoEarth 平台按遥感应用范围排除。
- [Mistral AI Studio](https://mistral.ai/news/ai-studio/) 确认产品接口和自托管声明。版本比较、线上轨迹、反馈、评估循环属于既有平台能力，公告没给可复查的新一致性或可量化的净变化。保报告线索，不据后来文档回填首发验证。
- METR 10-23 原审阅仅取过程边界。评价存在过高测量后更正并重测，且文章发布接受保密约束及机构审阅。以此限定“外部审阅”的角色，不采用任何危险能力增强建议、训练方法或者风险达标结论。[公开 Updates 档](https://metr.org/blog/)。
