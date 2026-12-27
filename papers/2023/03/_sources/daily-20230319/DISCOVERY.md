# 2023-03-19 Daily：来源物证与排除

独立窗口：北京时间 2023-03-18，UTC 半开边界 `[2023-03-17T16:00Z, 2023-03-18T16:00Z)`。本记录只覆盖当日 Daily。

## arXiv

- 实际查看[原始榜回放](https://web.archive.org/web/20230318190753id_/https://arxiv.org/list/cs/new)公告明标 Fri 17 Mar，New/Cross/Replace 从 #1/#323/#380 开始，止于 #597；597 个榜项、按 Abstract 链接去重也是 597。宽榜只核刊首与事件段，未变成窗内逐项审阅队列。同窗 CS 与 cs.AI CDX 实返空；次日早段实际旧榜仅支持例行状态。
- 旧榜原件取到 UTC 03-18 19:07:53，略晚于 UTC 窗端；此回放本身不能证明之前全部事件，不用抓取时间推发布日期。
- [历史公告规律](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)在 EDT 仍无美东周五/周六例行公告；上一轮北京 03-17 08:00，下一轮时段北京 03-20 08:00，都不落本窗。日历只支持例行事件判断。[精确 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-17T16%3A00%3A00Z+TO+2023-03-18T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100&page%5Bnumber%5D=1)实返 total=0，不替代公告或非例行版本账。

## 机构入口

- OpenAI RSS 实际 1,492 条，原发布戳转换北京时间后本窗无条；Meta Newsroom 当窗实物 `[]`。精确查询 Anthropic、Google Pubs、DeepMind、FAIR 的旧官方入口 CDX 均为空；有定位的近邻回放另遇 TLS 错误，不能据此归零。
- [Anthropic Claude 原发](https://www.anthropic.com/news/introducing-claude)03-14 界于本窗之前；Research 最邻近定位 20230316032318，实际回放 TLS 失败。FAIR 定位 03-16 22:25:22Z、Google Pubs 03-21 08:20:17Z，回放 TLS 失败，仅用于登记停点，不用作内容覆盖。DeepMind 旧 Blog 缺本窗可读原件。
- Google Atom 唯一 Vid2Seq 给出发布时间 03-17 10:52:00.001 -07:00，即北京 03-18 01:52。读[作者明确提及代码的博文](https://research.google/blog/vid2seq-a-pretrained-visual-language-model-for-describing-multi-event-videos/)和[原论文 v1](https://arxiv.org/abs/2302.14115v1)：用离散时间 token 给长视频叙事做共同序列，以及从 ASR 句子生成伪边界，早稿已有。再读 [03-16 14:57:04Z 的官方仓实际回放](https://web.archive.org/web/20230316145704/https://github.com/google-research/scenic/tree/main/scenic/projects/vid2seq)，已明确包含数据处理、模型、训练入口/配置，README 明称该预训练及适配代码已开放；后邻 [PR 724](https://github.com/google-research/scenic/pull/724)事件也是窗前。博文没声明额外模型权重；当前 Model Zoo 不能反投，项目提交史显示提高对权重可用性的更新在 05-04。重复/解说不作第二候选。
- Qwen、Kimi、MiMo 按日报所据目标项目路径；DeepSeek 后建现名仓不能判断同期官网全量。MiniMax 现行技术 Blog 没有足以确定本窗的原始题录。
- Seed 2023 公开英语论文切片有 11 个日期标签，早端两条 02-20/05-25，本窗其间无行；目录标签并非发表日期，渠道外不外推。GLM-130B、ChatGLM-6B、ERNIE 官方仓之历史日端点实返 403 限额；按原协议到此，不要求绕过；腾讯混元确实未查。
- 只按各源恢复条件重开。上述有界窗口、旧榜和两个机构的已读切片不证明不存在其它可发布事件。
