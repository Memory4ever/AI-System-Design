# 2025-04-21 Daily：来源发现与独立复核交接

作者 Harvey。唯一窗口北京时间 2025-04-20，UTC `[2025-04-19T16:00:00Z, 2025-04-20T16:00:00Z)`。只用旧缓存的原始字节，不沿用邻日的判断或评分；不运行 Catchup，不访问腾讯混元。此次独立签收由非作者负责。

## 原榜时钟与首批交接

- [CS 官方原榜的窗末回放](https://web.archive.org/web/20250420154756id_/https://arxiv.org/list/cs/new) 的缓存 `/private/tmp/aisd-0420-weekend.html` 实读 2,151,559 B，SHA-256 `eaecd4ddc3640c26be66910335057845ee19dda9d93a77151bb74c61bd3c7338`。北京 04-20 23:47:56，页头 `Showing new listings for Friday, 18 April 2025`，402 New／41 Cross／261 Replacement 共 704，是旧榜数量。不把旧榜论文或 Replacement 挪进本窗。目标窗 CDX 实有 96 个 200 回放，同为 `NUBWMUVIN6QRKRDSUT2OVTTNSJB7ALXZ`；CDX 只是定位，原榜正文才支持该页头和规模。[邻后 04-21 00:37:43Z 回放](https://web.archive.org/web/20250421003743id_/https://arxiv.org/list/cs/new) 仍同 CDX digest；周日美东 20:00 的正常公告点是北京周一 04-21 08:00。时钟不替代原榜，不遍历 704 条。
- **唯一已具名的首批准入：Kimi-VL 默认生成配置的重要修订。** [Thinking 官方提交列表](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Thinking/commits/main) 与 [Instruct 提交列表](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Instruct/commits/main) 实取。当日初版 Thinking `c95c45308c711a9a7617e1f48b74c68df346c2a2` (`01:27:05Z`) 与 Instruct `b6e11f3a8d61d943e937fbc08551a2fa0c8bee2e` (`01:24:09Z`) 仅给 temperature 0.6／0.2；最终 [Thinking `16681d8`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/16681d8ac24e505088698e4e34ea494dd6e24400/generation_config.json) 北京 20:30:41，[Instruct `7a3c132`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/blob/7a3c132a7b0f1f1677f5a72f258bd3afded7d357/generation_config.json) 北京 20:28:03，均显式加入 `do_sample=true`；两变体是同一旧家族的一件默认策略修订，不计两个新模型，不给旧家族重评分。作者还将核固定 Transformers、仓内示例与反侧。

## 具名排除样本

- 当日 Kimi-VL [Instruct `bd66f6c`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/commit/bd66f6c07bbfc02c9a501b9e32d4e7600ea838e6) `00:43:59Z`／[Thinking `5b6731b`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/5b6731b3d267b64cef49b7f616294c102601f974) `00:46:13Z` 的 tokenizer 提交已与各自父版本实比：`tokenization_moonshot.py` 都只移除两条日志和未被读取的局部 `special_tokens` 拼表，仍从 `added_tokens_decoder` 构建 `self.special_tokens`，不变协议、模型或词表。作为具名非重要修订排除，不与生成变化混算，不声称运行回归已做。
- Seed 论文目录恢复的相邻稿卡为 ID209 04-15 与 ID248 04-22，博客 04-17 UI-TARS-1.5 后的下一日级卡为 04-22。不同目录中卡片和正文各自定日，不用较新的页面把旧发布迁到周日。
- 官方 RSS 的 OpenAI o3/o4-mini 为北京 04-16 18:00，图像 API 官文标 04-23。Anthropic 工程官文 Claude Code Best Practices 标 04-18，Research 新卡 Values in the Wild 为北京 04-21 19:50。这些是真实相邻事件，不计本窗候选，亦不在本次另开各自正文审阅。

## 日级独立请求

作者已完成 [必要代码/配置证据与 Books 判断](EVIDENCE.md)，14 个到期行及实际停点见 [SOURCES](SOURCES.md)，报告 §5 区分外部限制和独立待签。请非作者直接核本日报实际终态：Kimi 两个变体同家族的固定 SHA、时间转换与参数覆盖，tokenizer 具名排除，CS 实榜前/中/后边界，机构来源实际条目及外部限制。未预签整日。
