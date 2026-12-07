# 2025-W25 机构来源

窗口北京时间 2025-06-15～06-21。官方技术入口按各自列表的邻接日期和实际主题查阅。请求与可读页面位置留在 [原件定位](ORIGINAL_INDEX.json)。沿用跨过本窗的已核邻接边界时，保持其来源范围。用户停查的整源与单项另见 [Daily 复用](DAILY_REUSE.md)。

| 来源 | 实际入口和停点 | 结果 |
| --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/)实际相邻 06-11 Compute→07-03 AI for Citizens。[版本日志](https://docs.mistral.ai/resources/release-notes)另有 06-10 Magistral→06-20 Small 3.2 模型→06-23 Small 3.2 API。 | 版本日志扩展了新闻列表，公开模型和 API 事件不合并日期。 |
| SRC-AI2 | [Research 第 73～81 条](https://allenai.org/research?o=72)的 06-13 ACE → 06-24 OMEGA 跨窗；以前的 06-03 CBS 不移入本窗。[Papers](https://allenai.org/papers) 无具日历史顺序。 | 文章邻接已核，研究论文历史整段待具日入口。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 与 [Blog](https://bfl.ai/blog)的 Kontext 05-29 及 06-26 dev 公开卡相邻。 | 首方可见技术切片未见本窗独立公开。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) W24 的普通请求 429，保持该入口停止范围。[Knowledge Insulation](https://www.pi.website/research/knowledge_insulation)沿 W22 已核 05-28 技术原件。 | 缺实际六月份目录，需带本窗的直接官方档或具日作者原件；这次没有重新请求受限端点。 |
| SRC-WORLD-LABS | [Blog](https://www.worldlabs.ai/blog)技术条目 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds，相关访谈 2024-09-20 → 2025-10-28。 | 技术与访谈可见段均跨窗，日期切片限本站。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)全三条，2024-09-04 至 2025-07-03 为相邻边界。 | 当前公开目录无本窗技术条目。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)载入最早可核 08-09，当前 [News](https://reflection.ai/news) 首屏后于目标期。 | 可见段未到 06-15～21，须有当期可追溯原件或目录。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)可证公开成立始于 2026-03-10。 | 目标周不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)末项 09-10，[News](https://thinkingmachines.ai/news/)末项 10-01。 | 缺夏前具日可见历史；普通请求一度 503，已核公开页面仅给上述可见切片。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)相邻 05-20 PCCL→06-23 SYNTHETIC-2。 | 06-23 按原地归 W26，当前可见两条之间无本窗技术条目。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-12 Text-to-LoRA→06-17 ALE-Bench（双语一事件）→06-23 Learning Teachers of Test Time Scaling。 | 定点比较 ALE 论文、作者博文、当前数据和代码记录，详见下面。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates)与 W24 查得 2026-05-13～14 公开机构，首批研究 2026-06。 | 目标周不适用。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates)公开末项 2025-12-01；[Publications](https://www.mindlab.im/publications)最早 2026-05-12。 | 目标周早于已核机构公开范围。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/)当前条目由 2025-04-21 至 2026-06-10；[MAGI-1 公开 Releases](https://github.com/SandAI-org/MAGI-1/releases)0 条；[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2)5 条，其中 05-28 1.0.2→07-30 1.0.3 相邻。 | 无本窗具名版本差额，发布列表不代表所有主分支提交。 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs)可见日期末项 09-30，[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases)末项 2026-06-06。 | 需到本窗的技术目录或具日原件。 |
| SRC-METR | [Research](https://metr.org/research/)相邻 06-05 Reward Hacking→06-27 DeepSeek/Qwen evaluation；[Updates](https://metr.org/blog/)核到 06-27 与 03-15，Notes 可见最早 08-22。 | 限原站历史公布段，06-05 已由 W23 审阅。 |

## Mistral Small 3.2 的具体兼容边界

[作者 release 目录](https://docs.mistral.ai/resources/release-notes)与 [HF 公开历史](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506/commits/main)的主版提交 2025-06-20T15:54:57Z 对应北京时间 06-20；创建时间较早，不能作为一次独立可下载事件。后来的 README 修改不追溯为另一版。原 [模型卡](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)将 function-call 模板变更与模型一般指令质量分开，Transformer 路径使用 `mistral-common>=1.6.2`。卡指向的 [精确 tokenizer 实现](https://github.com/mistralai/mistral-common/blob/535b4d0a0fc94674ea17db6cf8dc2079b81cbcfa/src/mistral_common/tokens/tokenizers/instruct.py)中 V11 把工具名、可选 call ID 和参数各作为显式标记段。[3.1 native tekken 配置](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503/raw/main/tekken.json)和 [3.2 native tekken 配置](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506/raw/main/tekken.json)公开 JSON 分别为 v7 和 v11。v11 公开配置列出 `[ARGS]` rank 32、`[CALL_ID]` rank 33，旧 v7 无这两个控制符。SHA-256 分别为 `c604f35d1035f534519622c0ec83fed6184978d4fdee92a5bd2a50bc05438094`、`6e2501687ccd0e1f30f36319eaf2b46958b897811e246cd8eb5d385b9e3de7d1`。 模型 3.1／3.2 的现有 `params.json` 在本次取得的精确对象相同，模板与权重路径分别接受兼容检查。文卡的内部无限重复结果表为 2.11%→1.29%，不能用“约减半”代替原定义或推广到开放真实请求；未给出固定模板+固定权重的析因实验，因此仅采用这一可验协议边界。

## Sakana ALE-Bench 同家族

[06-17 作者公告](https://sakana.ai/ale-bench/)对后验解释、两个实场排名和长预算弱点作描述；[精确 v1 §3/5 与 Appendix C](https://arxiv.org/html/2506.09050v1)中已说明四小时、公开训练反馈与私有评分、轻量/完整任务及 AtCoder 真实赛对照。日期和旧评审见 [06-12 Daily](../../../06/12/README.md) 原 06-11 公告。HF 当天 README 两笔提交只改说明和 typo，数据树先有 05-15 创建提交，其时间不授五月当时公开；现场榜单结果只按同一比赛和许可范围衡量。未把两个有限实场结果或 06-17 博文当作新的长期评价机制。若发现此次独立的新可运行工件或实证变化，留其精确发布日期与真正新增的控制再复核。

## 跨入口的 Daily 结果

[MiniMax M1 作者报告](https://huggingface.co/MiniMaxAI/MiniMax-M1-80k/resolve/6da552b5842f6a88fa98b109140d0e4859133640/MiniMax_M1_tech_report.pdf)与 [arXiv 06-17 v1](https://arxiv.org/pdf/2506.13585v1)抽取全文比较，实质正文、表格和 CISPO 实验对应。PDF 封面标识、链接呈现与个别图注断行有差别。六月 16 公告已经评审，v1 事件在次日本周同一家族，无新增评分。Gemini 2.5 正式切换与 Flash-Lite 省略 thinking 设置的行为以 [06-19 Daily](../../../06/19/README.md) 证据为准；主公告原字段 UTC 06-17T16:00，对应北京时间 06-18。未用系列 GA 回填早期 preview。

## Kimi-Dev 技术页恢复与权重可见时间

[06-17 Daily 的具名保留](../../../06/17/README.md#5-缺口与下一步)此处按[次日独立日期核查](../../../06/_sources/daily-20250618/DISCOVERY.md#moonshot-kimi-dev作者技术页历史制品可见时点)重开技术页。GitHub [部署状态 2628751874](https://api.github.com/repos/MoonshotAI/Kimi-Dev/deployments/2628751874/statuses)的 `success` 发生于 2025-06-16T15:53:05Z，[固定提交 fde7bfe](https://raw.githubusercontent.com/MoonshotAI/Kimi-Dev/fde7bfe7fb1224b3af4d9e976303011f0ebcd1f6/index.html)含作者日期、两个角色与训练／评估段落。官方网页 06-16 当时已公开；正式 technical report 当时仍标即将提供。已按普通软件修复和测试解读该范围。HF 精确树历史与跨午夜的公开互动界定两个北京日，首次精确权重分发时点仍需原日公开可读证明；不把纸面发布词和 commit 时刻替成该证明。
