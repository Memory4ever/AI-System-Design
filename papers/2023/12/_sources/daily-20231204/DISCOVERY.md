# 2023-12-04 Daily：2023-12-03 来源窗

只查 12-03 BJT，UTC `[2023-12-02T16:00Z, 2023-12-03T16:00Z)`。未访问混元、未用 Catchup。

## arXiv：直接档案与相邻阳性对照

- [CS exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231202&to=20231204&output=json&filter=statuscode:200) 返回三天 306 个回放索引行。实际 HTTP 200 取得 [05:06:02Z](https://web.archive.org/web/20231203050602id_/https://arxiv.org/list/cs/new)、[15:03:44Z](https://web.archive.org/web/20231203150344id_/https://arxiv.org/list/cs/new)、[15:17:43Z](https://web.archive.org/web/20231203151743id_/https://arxiv.org/list/cs/new)，都是 1,394,786 bytes、SHA-256 `05044563b0dee90d33c59ccf20f1af27637e83bfd1d6f4548f925f6b5c637404`。三栏栏头全是 Fri, 1 Dec 23（385 新、68 cross、243 replace，末项 #696）。这只能确认本窗目标范围没有看到新批次，**不重审 12-01 榜**。15:48:32Z 备选 replay 429/TLS，未计正文。
- [窗后 12-04 05:02:33Z](https://web.archive.org/web/20231204050233id_/https://arxiv.org/list/cs/new) HTTP 200，1,244,598 bytes，SHA-256 `64a5871281e7bbac6201173405b20f5f57f3021ba1ff5bfd716c870a6da2949b`，三栏转为 Mon, 4 Dec 23，仅用栏头核新榜边界，不重跑其他日。[当期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 没有周六 EST 的 12-03 BJT 通常批次；12-03 美东周日晚的正常批次归北京 12-04。
- [DataCite arXiv 2312 DOI 登记切片](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A+AND+registered%3A%5B2023-12-02T16%3A00%3A00Z+TO+2023-12-03T16%3A00%3A00Z%7D&page%5Bsize%5D=1) HTTP 200 返回 0；[同谓词相邻检验](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A+AND+registered%3A%5B2023-12-03T16%3A00%3A00Z+TO+2023-12-04T16%3A00%3A00Z%7D&page%5Bsize%5D=1) 返回总 786，首件 `2312.00011` 的 registered=12-04T02:18:56Z；不是项目命中统计。另查 [cs.CL exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.CL%2Fnew&matchType=exact&from=20231202&to=20231204&output=json&filter=statuscode:200) HTTP 200 空表只代表该快照索引没有对象，非零证据。此次模型、训练、推理和并行、Agent/IR、多模态等主题经普通 CS 批次覆盖；不证明任何未见短时特例或其它领域、机构作者首发。

## 日频机构：查询和停止位置

Wayback exact CDX 按表中历史路径查询 `from=20231202&to=20231204`，状态过滤 200、输出 JSON；GitHub 默认分支 GET commits 用上述 UTC 区间（右界以 15:59:59Z 表示）和 `per_page=100`。空数组只证列表切片。

| 来源 | 原始入口与实见的记录 |
| --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,450 item，按 pubDate 转 BJT，12-03 无 item；[官方 changelog](https://developers.openai.com/api/docs/changelog#december-2023) 12 月时期列表逐项到 12-14，无 12-03。论坛 DALL-E 提示讨论不是官方研究发布，不替掉 Research 档。 |
| SRC-ANTHROPIC | 同期 News exact CDX 实得 `[]`；Research 的 12-03 10Z replay HTTP 403，无可验正文；官方近邻 Claude 2.1 11-21，API 改善 12-19，不把跨度当无记录。 |
| SRC-GOOGLE-AI | [Google Research 12 月档](https://research.google/blog/2023/12/)实读 12 个条目，无 12-03，最近 12-01 和两篇 12-04；[Publications CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20231202&to=20231204&output=json&filter=statuscode:200) 6 个索引行，本窗尝试 14:58:48Z 回复 429；DeepMind 原站未给 12-03 可检的刊目列表。 |
| SRC-META-AI | [近窗 Research 12-04 00:51:20Z](https://web.archive.org/web/20231204005120id_/https://ai.meta.com/research/)实取正文为精选卡，日期多按年，时间在窗外；11-30 公告与 12-04 联盟原文仅作实际界标，不足以确认 12-03 论文目录。 |
| SRC-QWEN | [Qwen](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-12-02T16%3A00%3A00Z&until=2023-12-03T15%3A59%3A59Z&per_page=100)、Qwen-Audio 默认分支本窗均 `[]`，但 [72B Chat 官方分发 history](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main)名下有同日 1 次实现修订，见下。 |
| SRC-DEEPSEEK | [本窗 05:53:25Z](https://web.archive.org/web/20231203055325id_/https://www.deepseek.com/)有 2,840 字节站点壳、无研究卡；DeepSeek-LLM 公开 Git 默认分支本时间切片空，不能替研究档。 |
| SRC-MOONSHOT | 当前 [Platform Blog](https://platform.kimi.com/blog)显示后年目录；旧 `kimi.moonshot.cn/` exact CDX 空，缺本窗技术正文，不作无命中断言。 |
| SRC-TENCENT-HUNYUAN | 暂停中，不访问、不换入口；只有用户授权恢复。 |
| SRC-ZAI | 现行 [Research](https://www.zhipuai.cn/zh/research)与 2023-12 exact CDX，后者无目录对象；ChatGLM3 默认分支本窗空，仅对该分支成立。 |
| SRC-BYTEDANCE-SEED | 当前 [Public Papers](https://seed.bytedance.com/en/public_papers)不能外推 2023 年，旧页 CDX timed out；缺同期带日期的具名论文。 |
| SRC-BAIDU-ERNIE | [千帆官方更新史 2023 年 12 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)核同月日期，不见 12-03；ERNIE Blog exact CDX 空，公开仓这段默认分支空。千帆更新史证明的仅是产品条目，不代表研究。 |
| SRC-XIAOMI-MIMO | [小米开源史](https://tech.mi.com/opensource)可访问，既有[首代官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)与 2025-04 产品身份一致；本次原 PDF 重取 403，不扩张为小米全公司不适用。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)为现行列表，中文 Blog exact CDX 空，需早期带日的正式技术文章或作者制品。 |

## 具名发现与证据

- Qwen-72B-Chat 的作者分发 API 列 `a8860bb21ed0d7fee0ee86a59553c983a3b29cbf`，记录 `2023-12-03T14:51:40Z` 为北京时间 12-03 22:51:40；[上一确版文件](https://huggingface.co/Qwen/Qwen-72B-Chat/resolve/2cd9f76279337941ec1a4abeec6f8eb3c38d0f55/modeling_qwen.py)与[当日文件](https://huggingface.co/Qwen/Qwen-72B-Chat/resolve/a8860bb21ed0d7fee0ee86a59553c983a3b29cbf/modeling_qwen.py)均 HTTP 200。该时钟属于分发工件修订，不代表模型家族初发或完整权重首次公开。
- 文件静态差分仅第 527 行：组合 pad/additive mask 与 causal mask 的分支改由调用原地填充，上一版非原地返回值未保留，后续传给 SDPA 的仍是旧张量。影响受限于 non-flash fallback、未启用 cache quantization、PyTorch 2、传入独立 mask，且此路径要核方阵与广播；不能从一行改动宣称已修所有后端、所有入参或已跑通。尤其 `expand` 后可能别名，不能从分支名推安全原地修改；未实跑。书稿 Ch14 已分开 causal 和 padding mask，这是一次具体工件接线纠错，是否需要补可验证不变量由非作者核实际 owner。
- 无其他从原件确定需要启动的会议或工程触发。范围外线索只在社区帮助帖子发现，不能取代一层作者研究；录入评级后仍需复核 §6。
