# 2023-10-15：首批准入校准

对应[日报](../../15/README.md)。北京时间 2023-10-14，UTC `[2023-10-13T16:00:00Z, 2023-10-14T16:00:00Z)`。开工时两条授权路径均无日报或收据。仅这一份历史 Daily，不启动同为周日的 Weekly，不扫描暂停来源或 Catchup。

## arXiv：公告约束与已读旁证

[2023 年有效的官方规则](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)给出周四纽约 20:00、下一次周日纽约 20:00；当周 EDT，分别为北京 10-13 08:00 和 10-16 08:00。本窗纽约周五 12:00 至周六 12:00，虽跨提交截止点，不含发布时隙。规则适用 new / cross / replacement / withdrawal，不用宽列表逐篇替代主题筛选。

Wayback Availability 目标 `20231014120000`，实际回放 [cs.AI](https://web.archive.org/web/20231014144249id_/http://arxiv.org/list/cs.AI/recent)、[cs.CL](https://web.archive.org/web/20231014144323id_/http://arxiv.org/list/cs.CL/recent)、[cs.CV](https://web.archive.org/web/20231014144617id_/http://arxiv.org/list/cs.CV/recent)，日期导航最新为 Fri 13 Oct（前一公告对应列表），均无 Sat 14 项；不以这一侧捕获证明后一公告内容。[DataCite 登记窄查](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.%2A%20AND%20registered%3A%5B2023-10-13T16%3A00%3A00Z%20TO%202023-10-14T16%3A00%3A00Z%5D&page%5Bsize%5D=1000)返回 `total=0`，首屏停止；新 DOI 旁证不能反推旧 DOI 修订或特殊公告。

## 首批拟入选：MiniGPT-v2

原始材料：[固定作者论文 PDF](https://github.com/Vision-CAIR/MiniGPT-4/blob/bf36d7fb89f966e92fdd46a4d7a59c8dfaf461b4/MiniGPTv2.pdf)、[同版发布说明](https://github.com/Vision-CAIR/MiniGPT-4/blob/bf36d7fb89f966e92fdd46a4d7a59c8dfaf461b4/README.md#news)、[公开 PR #373](https://github.com/Vision-CAIR/MiniGPT-4/pull/373)。

- [GH Archive 小时原件](https://data.gharchive.org/2023-10-13-20.json.gz)按 `repo.name == Vision-CAIR/MiniGPT-4`、PR 373 或 PushEvent 查。公开 PR opened `32553523242` 为 20:51:27Z；closed `32553529385` 为 20:51:50Z，`merged_at=20:51:49Z`、`merge_commit_sha=bf36d7fb89f966e92fdd46a4d7a59c8dfaf461b4`。公开 PushEvent `32553529585` 为 `2023-10-13T20:51:51Z`，`refs/heads/main`，before `03e1868741d92764a87e26a2ba451beb4dd3bafc`，head 同合并 SHA。对比两树，作者 PDF 从无到有（4,357,853 字节），且新增 `demo_v2.py`、`minigpt_v2.py` 和 v2 配置。此前私下编写的提交及 PR 派生分支只证明内容存在，不能单独回推公开；作者新闻的 Oct 13 与 GitHub UTC 事件不矛盾。
- 固定作者 PDF 已解析，校验值 `429b0f5e3d70828fd691ef4ffb90c6efa094a8454bf03f8ec00b10fcd443f346`；作者稿 §3.2 / Table 1 是一起进入输入模板的图像特征、任务标记和语言指令，文本格式四坐标归一到 0–100。§4.1 / Table 5 同训练步数、同 4×A100 和 24 小时的两臂，六项 VQA 49.8 vs 48.6（+1.2 pp）；Table 4 的几何比较不隔离标记效应，作者讨论也保留专模反侧。比较同一正文的范围，不以随后版本替换。原稿未单报此消融的独立重复/不确定性。
- [arXiv v1](https://arxiv.org/abs/2310.09478v1)唯一提交记录 `2023-10-14T03:22:07Z`（纽约周五已过 14:00 截止），最早下一常规槽 `2023-10-17T00:00:00Z`；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2310.09478)同 ID `arxiv.content / findable / registered=2023-10-17T02:15:01.000Z`，共同定在北京 10-17，不能用提交日代公告。arXiv v1 PDF SHA-256 为 `ab46fd743aee41d80184cc3350231c0838d1abaf122dec7459895d16cb440bfa`，与作者公开稿不同。
- [当前作者仓 NEWS](https://github.com/Vision-CAIR/MiniGPT-4#news)把训练代码/评估代码另列 10-24/10-31；[作者 Space 的历史](https://huggingface.co/spaces/Vision-CAIR-Admin/MiniGPT-v2/commits/main)首见 `2023-10-15T15:56:59Z`，其权重上传 `ed6d310a4ffbb70b84d776168688f18a04f2be26` 为 10-15 15:58:11Z（均不在北京 10-14）；不否认作者固定发布说明另链外部 checkpoint，也不声称本次验到当窗托管权重或跑通 demo。

## 首批拟入选：Qwen 批推理修订

- [GH Archive](https://data.gharchive.org/2023-10-14-13.json.gz)按 QwenLM/Qwen 的 PushEvent 查，公开事件 `32561406858` 为 `2023-10-14T13:36:58Z`，`refs/heads/main`、head `78352b5a795d1eaedb3babd738d79daa75e7791a`。GitHub 正式 clone 的窗口历史另见 [9d1d0be](https://github.com/QwenLM/Qwen/commit/9d1d0be363407a15bda9950c6dd6f97e0c1e9dfd)仅变更 Gradio demo 依赖的上界，无沉淀机制。Qwen-VL 固定窗 Git 历史无提交，不能据此宣称所有权重/分支没有不同发布。
- [Qwen-7B-Chat 33ae36b](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/33ae36bb2bf75db21f0d43964ec814617c1329b0)服务器提交日期 10-14 13:37:53Z，父版 `e1935c6b389dbcc523b01a3f6216aa13d81f243a`，只改 `modeling_qwen.py`。精确比较了两版模型代码、`qwen_generation_utils.py`、`generation_config.json`、`config.json`；后三个内容未变。mask 走向和 attention weights 的返回行为由精确代码支持，不用当前框架实现回填。
- [示例的变更](https://github.com/QwenLM/Qwen/commit/78352b5a795d1eaedb3babd738d79daa75e7791a)发生在输出已经移走左 padding 之后；未同步调整扫描起点时短行可能漏判早期终止符，不说必然吞掉前若干答案 token。旧例主动传 ChatML stop IDs，新例取消；[固定生成配置](https://huggingface.co/Qwen/Qwen-7B-Chat/blob/33ae36bb2bf75db21f0d43964ec814617c1329b0/generation_config.json)无 `stop_words_ids`，而 `generate` 只在参数或配置给出时安装该处理器。后处理寻找停止符与生成周期提前结束须分别验证；未执行模型。变更前后均有 40% 文案，不能冒认是 SDPA 增量实测。

## 代表性排除与待核

| 材料 | 初筛、日期和停点 |
| --- | --- |
| [Online Speculative Decoding arXiv v1](https://arxiv.org/html/2310.07177v1) / [ICLR 2024 投稿](https://openreview.net/forum?id=Km3Kprwyua) | 早版已公开“用目标模型在线反馈蒸馏小模型”核心。v1 提交 10-11 04:03:42Z，最早槽 10-12 00:00Z，[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2310.07177) `arxiv.content / findable / 10-12T01:28:41Z`，所以 arXiv 落北京 10-12。ICLR 命中不能当首发；不从 2024 ICML 定稿推导 2023 修订。若取得当窗固定 ICLR 版本且有重要新命题，再单审该差异。 |
| [Speechless Mistral 合并权重](https://huggingface.co/uukuguy/speechless-mistral-dolphin-orca-platypus-samantha-7b/tree/d4039b40e842df7f6b8de50532444c8944ea5791) | README 的 10.14 标签不是新 artifact 的证明。[服务器提交史](https://huggingface.co/uukuguy/speechless-mistral-dolphin-orca-platypus-samantha-7b/commits/main)显示已有两份非空分片、索引及 tokenizer 的 `d4039b4` 在 10-13 11:41:41Z（北京时间仍 10-13）；固定说明是四款已有权重合并，表里没有该制品的可对照新评价。11 月追加评价不是本窗事件，不为日期标签另设材料请求。 |
| [轻量 MoE 指令微调](https://arxiv.org/abs/2309.05444v1) / [ICLR](https://openreview.net/forum?id=EvDeiLv7qc) | 九月已可读核心 MoV/MoLoRA 机制；ICLR 的后版 PDF 不证明本次有重要新增。当前只排除“首次公开”，不把未恢复的匿名投稿历史视为不存在。 |

## ICLR 2024：实际触发，仍待题录筛查

[官方 CFP](https://www.iclr.cc/Conferences/2024/CallForPapers)的摘要/正文提交截止和 11 月评审释放都不是投稿首公开。[10-13 18:35:11Z 的官方会场捕获](https://web.archive.org/web/20231013183511id_/https://openreview.net/group?id=ICLR.cc%2F2024%2FConference)已在本窗，HTML 的 `__NEXT_DATA__` 内可读 `tabs: Active Submissions`、`content.venueid=ICLR.cc/2024/Conference/Submission`、`public_submissions=true`，group.mdate `1697213865977`；这些字段确实在历史原件中出现，但 HTML 不含异步题录或单篇文档状态。

按推理（投机/调度）、多模态、LLM 训练/PEFT 与工具/RAG 词检索，先跟进上表约定主题的具名例子。实时 OpenReview forum、notes（v1/v2）、具体 note edits 返回验证 403；revisions 页面能读取模板，不返回单篇元数据。当前不是零命中、也没有给整个会议判日期。下一步优先恢复同期题录/search 结果或确定材料的原始 forum/version 公开字段及其独立先前公开来源；如只取得后期录用册，不当作当时批次完整恢复。单篇有早期正文、日期冲突或重要修订信号就定点判断，不遍历会议全部记录，不把搜索结果排名当准入。
