# 2023-08-27 Daily：来源和筛选停点

北京时间 `[2023-08-26 00:00, 2023-08-27 00:00)`，UTC `[08-25 16:00, 08-26 16:00)`，美东夏令时 `[08-25 12:00, 08-26 12:00)`。本对话仅负责本日期日报与其来源文件，不写 Books、Learning State 或共享索引；未使用 Catchup，混元暂停。

## arXiv 公告和邻榜

- [2023-08-03 版官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：美东周四 20:00 和周日 20:00 分别换算为北京时间 08-25、08-28 08:00。08-26 未落入常规公告时隙；2023 假期表在近邻只列 08-17 和 09-04，不由此断言没有临时例外。
- [08-25 11:15:59Z CS 原档](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new)真实页眉 Friday 25 Aug，New #1–292、Cross #293–324、Replacement #325–504。另回放同日 [CV 11:20:27Z](https://web.archive.org/web/20230825112027id_/https://arxiv.org/list/cs.CV/recent)首屏 25/106 及 [CL 11:17:29Z](https://web.archive.org/web/20230825111729id_/https://arxiv.org/list/cs.CL/recent)首屏 25/32。三份都是前一北京日的有限旁证，不当作本窗分榜，也不逐条建审阅队列。
- CS `/list/cs/new` 的 exact CDX 用 `from=20230825160000,to=20230826155959,filter=statuscode:200`，HTTP 200 空数组；补查 08-27～08-30 的精确 CS new 回放同样空。十二分类使用同样口径；OS/MA 原请求未返回需用结果，重试后与其余十类一样为 HTTP 200 空数组。按窗口、常规日程及具名回查收口；只有取得例外公告、当期邮件收据或真正写明本窗的原榜才定点重开。
- 邻榜 #278 [Code Llama v1](https://arxiv.org/abs/2308.12950v1)提交 08-24 17:39:13Z、[DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2308.12950) 08-25 01:21:00Z；#288 [Qwen-VL v1](https://arxiv.org/abs/2308.12966v1)提交 08-24 17:59:17Z、[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.12966) 08-25 01:21:23Z。两项都有 08-25 的实际 New 榜位，所以不归到周六；Qwen-VL 权重有更早的独立公告，分论文与权重事件，不合并成当天首发。#489 的 SeamlessM4T 为旧榜 Replacement，不以公告前一天近邻替本窗复收。

## 机构切片

- OpenAI [RSS](https://openai.com/news/rss.xml)解析 1,470 条有日期记录并转北京日；08-20～08-31 有 08-22、08-24、08-28、08-31，无 08-26。Anthropic Research/News 的 2023-08 日期切片见 08-08 [influence functions](https://www.anthropic.com/research/influence-functions)，不把当前索引当全历史。
- [Google Research 8 月目录第一页](https://research.google/blog/2023/08/)列 08-25 的公平主题回顾及 08-28 的 RO-ViT，保存相邻题材用于复查，不把观察日归入本窗。[Meta 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)含 08-24、08-25、08-30，往后一页落在 08-22 以前；[Code Llama 作者公告](https://ai.meta.com/blog/code-llama-large-language-model-coding/)标 08-24，不能被同平台衍生制品重分日期。
- [Qwen-VL 基座 main](https://huggingface.co/api/models/Qwen/Qwen-VL/commits/main) UTC 最近在窗前 `19a0f758`（08-25 09:39:36Z），窗后 `a09908e9`（08-28 06:18:42Z）；[Chat main](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)是 `548275c8`（08-25 09:58:37Z，调低 top-p）与 `ef917c89`（08-28 06:17:46Z）。按仓库与可执行配置复查，不以上传日期证明其他平台可见时点。
- Seed 接口用 `x-tt-locale: US`、`publish_year=2023,count=20,page_token=0,order_desc=true`；论文类型 `total=11,has_more=false` ，博客类型 `total=0,has_more=false`。北京日题名边界是 06-13 PolyVoice、08-28 MagicEdit。百度平台页必须切到 `h2=2023年8月` 后的表再读，别被其他年份的 08-26 行混入；当表末条 08-25 的 ERNIE-Lite-8K-0725 是 SFT+LoRA 私有资源池，不是本窗新机制。
- [GGUF 首合并 #2398](https://github.com/ggml-org/llama.cpp/pull/2398)标 08-21；[上游 #2812](https://github.com/ggml-org/llama.cpp/issues/2812)是 08-26 转换问题讨论，不视作第二次格式发布。无该 issue 触发的独立机制候选。

## WizardCoder 固定资产和评测

- [模型提交 API](https://huggingface.co/api/models/WizardLMTeam/WizardCoder-Python-34B-V1.0/commits/main)列 08-26 03:59:07Z 创建初始 Git 历史、05:06:51Z `d27ccedb` weight tree、08:09:13Z `42d8085f` 固定目录、14:24:41Z `673525f6` 该日卡片，均为北京 08-26；[原仓公开讨论 #2](https://huggingface.co/WizardLMTeam/WizardCoder-Python-34B-V1.0/discussions/2)的 API 开放时间 11:29:17Z 已引用该模型，团队 11:32:36Z 同帖回应。制品出现与公开讨论上界同落北京 08-26，支持[作者标日公告](https://github.com/nlpxucan/WizardLM/blob/main/WizardCoder/README.md#news)；不把任何一个字段称作精确首发时刻。同模型的 [第三方 GGUF 讨论](https://huggingface.co/TheBloke/WizardCoder-Python-34B-V1.0-GGUF/discussions/1)于 08-26 16:54:33Z（北京 08-27）开启，不是原版权重的日期证据。
- 比对 [05:06 树](https://huggingface.co/api/models/WizardLMTeam/WizardCoder-Python-34B-V1.0/tree/d27ccedbbf257cd64446362341716aba77ac98a9)和 [08:09 树](https://huggingface.co/api/models/WizardLMTeam/WizardCoder-Python-34B-V1.0/tree/42d8085fe4dfc38346f26788aa91a21135fc5809)：七个权重分片 LFS OID 全部一致，末片 9,190,005,097 字节；08:09 的 `pytorch_model.bin.index.json` 记录 total_size 67,487,979,520 与 483 个 tensor key，映射值恰为七分片。tokenizer 配置文件大小发生变化；未实取权重、未推断 tokenizer 修改对质量的影响。16,384 是配置字段，不审批实测上下文。
- 同日固定卡片的 HumanEval 数字及其 3 月报告／8 月 API 比较口径见[日报 §4](../../27/README.md#4-证据与知识整合)。旧论文 v1 的六月 StarCoder 机制与八月 CodeLlama 权重分开；当前 leaderboard、2024 正式稿及 2025 arXiv v2 都不代当期卡片。

## Phind 固定资产和评测

- [通用提交历史](https://huggingface.co/api/models/Phind/Phind-CodeLlama-34B-v1/commits/main)模型上传 08-25 20:55:47Z，公开[讨论 #1](https://huggingface.co/Phind/Phind-CodeLlama-34B-v1/discussions/1)的 API 记录 08-26 00:11:28Z；[Python 历史](https://huggingface.co/api/models/Phind/Phind-CodeLlama-34B-Python-v1/commits/main)上传 08-25 21:17:25Z，公开[讨论 #1](https://huggingface.co/Phind/Phind-CodeLlama-34B-Python-v1/discussions/1)为 08-26 02:27:30Z。上传下界与公共讨论上界都落在北京 08-26。v2 版本仓初始为 08-28 21:29:09Z，不从后版的讨论倒推 v1 性能或训练事实。
- [通用固定卡](https://huggingface.co/Phind/Phind-CodeLlama-34B-v1/blob/5628b57f5f8f1acddcf4823a9d035058d04a3275/README.md)和 [Python 固定卡](https://huggingface.co/Phind/Phind-CodeLlama-34B-Python-v1/blob/b6c254180307b532b3e9abce45c8fecf5b986e73/README.md)分属 08-26 03:06:30Z 与 03:05:48Z，解释同一次发布的两种底座。固定卡中的 Python 示例指向通用 ID；即使按自报的解码和后处理设置可重跑，也不是 Python 版本的现成复现。早期作者确认自有数据未释出，因此不以网络评论或去污染声明作独立训练证据。
