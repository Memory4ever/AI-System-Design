# 2024-10-29 Daily 原始出处

窗口为北京时间 2024-10-28，即 UTC 10-27T16:00 至 10-28T16:00（右端不含）。[返回正本](../../29/README.md)。

## 原始公布与检索

- [02:12:45Z 原回放](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new)与同日 [15:49:28Z 回放](https://web.archive.org/web/20241028154928id_/https://arxiv.org/list/cs/new)均为 Monday, 28 October 2024。原页字节 1,878,866，SHA256 90f366d8ad7df7e74c7da4dc7b45407695661c02c163c8c1c8f7b6a54a8174e6。314 New、66 Cross、261 Replacement 共 641 个不同位置，指定 cs 类对应 252、47、219 项。前一指纹在 01:35:35Z 仍展示 Friday。以模型能力、上下文、评价、训练、多模态及系统效率检索主题，宽榜仅查漏。
- [DataCite 定点查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-27T16%3A00%3A00Z+TO+2024-10-28T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=name) 实为 755/0，前邻北京时间自然日为 0，右邻 1,541。指定类 299 个身份全可与原榜匹配。[OAI 单日](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-28&until=2024-10-28&set=cs) 1,037 条，无续页，元数据活动仅补检身份。
- 106 个 New/Cross 身份进入定点精确稿请求并作临界筛选，遇到 HTML 未提供时用同版 PDF。版本查阅集中到 47 个具名 Replacement，R555、R590、R605 精确身份已恢复而无实质变化。所用原件和筛选见[论文侧记](PAPER_NOTES.md)。

## 机构发布和工程变更

- **Meta。** [Stack 0.0.47](https://pypi.org/pypi/llama-stack/0.0.47/json) wheel 10-28T05:31:00.847978Z，SHA256 1f7f10945736b21d42a24d6be1b425e5b6d3deb41395173fa350c04f2c674794。[Models .47](https://pypi.org/pypi/llama-models/0.0.47/json) wheel 05:30:55.662460Z，SHA256 42775cf72c4915f2fbad148097757ceb4dc43ac5d27e31d286aa8ebf083bb1bc。两代工件验过哈希。非 dist-info Stack 283→291，31 路径增删或字节变化。Models 47→47，只变四个普通/多模态 completion 示例的导入路径，无模型权重。0.0.46 同版 sdist 在 10-27T18:28/18:18Z，不重计。先期主线和既有包见[前报告](../../27/README.md)。
- **智谱。** [#32 原对象](https://api.github.com/repos/zai-org/GLM-4-Voice/pulls/32)实际合入在 09:32:32Z。[09 时公开流](https://data.gharchive.org/2024-10-28-9.json.gz) 250,833 条，事件 43262373558、43262374034 分别为 09:32:33Z 合入和 09:32:34Z main。243,827 条的 [11 时公开流](https://data.gharchive.org/2024-10-28-11.json.gz) 第 43266583452 项以 11:31:17Z 推送 [e4fb10a](https://github.com/zai-org/GLM-4-Voice/commit/e4fb10a6fb053b2da73ec04a4902bb081598aa74.patch)实际撤销。较早提案见[前日报](../../28/README.md)。独立 CLI 代码 053118d 对象时钟属下一北京时间日。f3cb153 只改 README 模型仓 ID，CogVideo [#432](https://github.com/zai-org/CogVideo/pull/432.patch)只变三份 README。
- **Qwen。** [07 时公开流](https://data.gharchive.org/2024-10-28-7.json.gz)中分支 43258288350 是 07:26:23Z，原仓 [#490](https://github.com/QwenLM/Qwen2-VL/pull/490) 打开 43258355098 为 07:28:53Z，绑定 92f296aebb46。仅改 requirements_web_demo.txt 的 Gradio 及 Client 为 5.4/1.4.2，无新模型、demo 逻辑或端到端试验。
- **Google。** [Vertex 10-28 具名日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_28_2024)列 Whisper 两档托管渠道及四个既有模型的管理端微调。另有更新的 notebook 容器支持单机多 GPU LoRA、输入遮罩、模板验证及配额，无可复算实际吞吐和 OOM 适用条件。原 host 最近回放 11-02T17:31:09Z，当前 Atom 30 条无目标日，该日标没有有据时区。历史学术日档未获，已知挑战保持停止。
- **其余。** OpenAI RSS/API、Anthropic API/PyPI 目标切片未见本窗 SDK 上传。Moonshot 日志 09-30→11-04，DeepSeek 接口 09-05→12-10，V2 主线 API 本窗空。Baidu Character-Fiction-8K-Preview 日条仅述角色及剧情能力。Seed US 实返论文 19/18/10/0 和博客 2/0/0/0，总声明 52/31。MiniMax 双语 p8–10 各 6/5/0，末页中文最早 10-23T09:11:47Z、英文 2025-02-09T16:00:00Z。MiMo 首研究稿属次年。混元及已停身份未请求。
