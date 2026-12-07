# Daily Research — 2024-06-23

**规范：** V3
**窗口：** 2024-06-22 ～ 2024-06-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:44:44+08:00

## 1. 结论

本窗深入审完一个材料家族。Llama Cookbook 的 RAFT 示例在公开分支上改了上下文边界、无证样本的构造和数据出口。实际代码会丢弃插入拒答样本后返回的新数据集，训练端的闭合标记也与生成端不一致。结论限于所见版本的样本和序列化契约，仅报告。四份 arXiv 原榜都保持前一日 Friday 的 794 / 113 / 505 条，窗内没有新的常规批次。整日报告通过独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗初 Research](https://web.archive.org/web/20240621160152id_/https://openai.com/research/)、[窗中 Research](https://web.archive.org/web/20240622041632id_/https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)及[包历史](https://pypi.org/pypi/openai/json)。两份当期入口的解码正文相同；Rockset 06-21T08:00Z 与 1.35.3 06-20T23:37:17Z 首 wheel 均早于本窗。 | 受阻 | 同期 Research 首页只保专题和索引入口，缺本窗完整研究公告切片；实查的官方日志与发包无新增。 |
| SRC-ANTHROPIC | [目标日 News 原档](https://web.archive.org/web/20240622134810id_/https://www.anthropic.com/news)、[Research](https://www.anthropic.com/research)、[API](https://platform.claude.com/docs/en/release-notes/overview)与[包时间](https://pypi.org/pypi/anthropic/json)。回放近期 Sonnet 3.5 卡片的 CMS 日标 06-21T03:28Z 仍早于本窗，同家族发布在前日已按同期原件处理。 | 受阻 | 该归档给出可见公告，不是完整研究日索引；本窗无新 SDK 文件。 |
| SRC-GOOGLE-AI | [六月技术博客](https://research.google/blog/2024/06/)最近日期 06-18→06-25；[Research 2024](https://research.google/pubs/?category=2024)、[DeepMind 近界博客](https://deepmind.google/blog/page/9/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)及[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。按机构历史目录和六月接口事件比对，显式缓存早于本窗。 | 受阻 | 当期可读月榜有界，DeepMind/Research 论文及旧博客域名均无完整本窗切片；已停止的 Google OpenReview 具名身份继续隔离。 |
| SRC-META-AI | [研究入口](https://ai.meta.com/research/)、[工程六月](https://engineering.fb.com/2024/06/)相邻 06-19、06-24；Llama3/Cookbook 普通页面的有限日期切片与 [RAFT 公开 #569](https://github.com/meta-llama/llama-cookbook/pull/569) 的五个精确前后对象。GH Archive 证明是公开 `raft` 分支的改动与 PR 首开。 | 受阻 | FAIR 当期研究日目录未能恢复；当前 main 历史会包含七月才合入的早期提交，已限用可证公开事件。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/)和 p8 的 Qwen2 06-07→Qwen2-Math 08-08，改名后的 [旧主线](https://github.com/QwenLM/Qwen3/commits/main?since=2024-06-21&until=2024-06-23) 和 [72B](https://huggingface.co/Qwen/Qwen2-72B-Instruct/commits/main)/[7B](https://huggingface.co/Qwen/Qwen2-7B-Instruct/commits/main) 可见工件历史定点查日期。 | 已检查 | 可见文章、该 main 与两个模型公开历史没有本窗新增；不扩至未查其他分支或变体。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 历史](https://api-docs.deepseek.com/updates/)可见 06-14→06-28，V2/LLM main 与 [Coder V2 main](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commits/main?since=2024-06-21&until=2024-06-23)、[Coder V2 模型历史](https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Instruct/commits/main)。 | 已检查 | Coder 两个对象都在 BJT 06-21，模型工件可见历史跨界 06-19→06-24；只覆盖所列入口。 |
| SRC-MOONSHOT | [Kimi 平台](https://platform.kimi.com/blog)、[更新日志](https://platform.kimi.com/blog/posts/changelog)夹住 05-29→06-28，以及 [官方主体](https://github.com/MoonshotAI) 可见研究仓。 | 受阻 | 日志未给本窗新件，缺 2024-06-22 原论文/技术目录以界定研究覆盖。 |
| SRC-TENCENT-HUNYUAN | 用户停止整个来源与已识别相同发布身份。 | 受阻 | 只有用户明确恢复范围或授权可用直接原件，才定点重开。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[旧新闻 p4](https://www.zhipuai.cn/zh/news?page=4)、[发布说明](https://docs.z.ai/release-notes/new-released)，及 GLM-4、CogVideo、CogVLM 主线日界和 [GLM-4-9B-Chat 历史](https://huggingface.co/zai-org/glm-4-9b-chat/commits/main)。主线日期页无本窗项，HF `output_attentions` 对象 06-21T09:30Z 是窗前。 | 受阻 | 机构当期论文索引缺失；正常 Git 工件的历史时间不推导早于对象的技术发布。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、[官方 GitHub](https://github.com/ByteDance-Seed)。2024 分页实返论文 19+18+10、博客 2+0，已核实际 49 个身份，最邻近返回日 北京时间 06-19 和 07-10。 | 受阻 | 接口自报论文 52、博客 31，未返 5 与 29；当前目录不能填完整日级零。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE release](https://github.com/PaddlePaddle/ERNIE/releases)及 develop 历史，[正式千帆旧日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 段 06-20→06-24；qianfan 0.3.17 包为 06-21T01:49Z。 | 受阻 | 目前可见平台日志与 repo 日段无新，文心当时的模型研究公告切片仍缺。 |
| SRC-XIAOMI-MIMO | [MiMo 原论文](https://arxiv.org/abs/2505.07608v1)与[作者仓](https://github.com/XiaomiMiMo/MiMo)的起点在 2025 年。 | 不适用 | 该具名研究来源在目标日尚未存在。 |
| SRC-MINIMAX | [英语技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimax.cn/blog)、[Agent 文章](https://code.minimax.io/docs/techblog)、[官方 GitHub](https://github.com/MiniMax-AI)及中英文 news p8–10。 | 受阻 | 当前入口在所查页未返回 2024-06-22 研究档；无法据此断言该日无原材料。 |
| SRC-ARXIV | [窗初](https://web.archive.org/web/20240621161431id_/https://arxiv.org/list/cs/new)、[变化后](https://web.archive.org/web/20240621183616id_/https://arxiv.org/list/cs/new)、[窗中](https://web.archive.org/web/20240622113701id_/https://arxiv.org/list/cs/new)、[窗末](https://web.archive.org/web/20240622152833id_/https://arxiv.org/list/cs/new) 四份完整原榜。三栏 794 / 113 / 505 ，1,412 个身份与次序相同。DataCite 全窗 0、OAI 当日 `noRecordsMatch`，历史官方日程无周五/周六公告。 | 已检查 | 两版正文差异只涉及两个作者显示字段，精确前榜不算本窗新批。 |

查询边界、日期核验和样本见[来源证据](../_sources/daily-20240623/SOURCE_EVIDENCE.md)。没有证成需要另行扫描的按需来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Llama Cookbook RAFT #569：证据样本构造与导出边界](https://github.com/meta-llama/llama-cookbook/pull/569) | 2024-06-22 | 同题有证和无证标签、文档边界、角色读入及样本导出；重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Llama Cookbook RAFT #569：证据样本构造与导出边界](https://github.com/meta-llama/llama-cookbook/pull/569)

[06-06 日报](../06/README.md)已审同一家族的 Llama 3 对话模板、监督跨度和评估入口。本窗 `af53ee05` 至 `98ee7488` 的五步公开差分改变的是训练样本怎么被写出和读回。`af53ee05` 从随机决定是否保留支撑文档，改成先保存有证条目，再试添同题无证的拒答条目；新增路径调用 `Dataset.add_item` 而丢掉返回的新对象，有证路径则接回。数据集库的 [2.20.0 `add_item` 实现](https://github.com/huggingface/datasets/blob/2.20.0/src/datasets/arrow_dataset.py#L6078) 明确返回新 `Dataset`。`98ee7488` 改正日志和 YAML 的 `orcale_p` 拼写，最终 `raft_utils.py` 的拒答追加仍未赋值。现有证据只支持作者尝试增加配对，以及可能实际漏写的原因，不能报告拒答样本比例、训练质量或效果。

`890d49d4` 以最后一篇文档的闭合标记分开上下文与问题。在公开头 `98ee7488`，producer 写 `</DOCUMENT>`，而 tokenizer 查找的 Python 字符串在斜杠前含一个实际反斜杠。已对真实文件做静态语法读取确认字面不同，普通 producer 输出会面临分界查找失败。`83949271` 去掉旧 Llama 2 模板路径，以词表大小和模板 token 身份约束 Llama 3 路径；`06d6be5f` 恢复训练、生成与评估模板一致的最终答案标记。这是特定示例的兼容性变化，不能从词表阈值推通用 tokenizer 识别。

`98ee7488` 的 `format.py` 分离 JSONL/Parquet 容器与 HF 原表、completion 的 `prompt`/`completion` 或 chat 的 `messages` 字段；两种训练格式都从 `question` 和 `cot_answer` 派生，格式化不会补回未保留的样本。分支中 LoRA 默认从七个模块收回 Q/V，和 PR 打开时 `main` 基线的配置逐字节相同，所以不算独立的主线默认配置变化。所有结论是公开候选分支的静态行为，未执行训练、导出和评测。[Ch76 的补证与拒答边界](../../../../books/part-07-agent/76-rag.md#继续补证澄清与拒答不能共用一个判断)已有区分能否找到支撑与何时停止作答。此版本暴露的问题保留为该示例的证据，不改 Books。

## 5. 缺口与下一步

- **本窗终态保留项。** OpenAI、Anthropic、Google、Meta、Moonshot、智谱、Seed、文心及 MiniMax 的可见切片和各自缺口见 §2。取得目标日完整官方原索引或具名材料的可证发表角色后，在[来源证据](../_sources/daily-20240623/SOURCE_EVIDENCE.md)定点重开。Seed 具体缺 5 篇论文、29 篇博客的原页，未取得的条目不用于正面证据、Books 或无遗漏断言。
- **用户停止。** 混元全源、同一发布身份以及已指定的 Google OpenReview 具名身份均保留停止。只在用户明确解除对应范围或授权可用直接材料后重开。
- **窗外。** RAFT PR 公开头当日证成。后出的 [主线合并](https://github.com/meta-llama/llama-cookbook/pull/569#event-13651856790) 在 `2024-07-25T19:04:46Z`，即 BJT 07-26，只留身份和时钟，本日不作已合并或最终行为的断言。

## 6. 复核

复核者：/root（独立于本日报作者）
结论：通过

- 回读四份实际网页和两次结构变化，三栏 794/113/505、1,412 个身份保持同一 Friday 原榜。检索只对实际日级与具名源负责。对 OpenAI 新闻时间、Anthropic 邻档、Google 缓存旧工件、GLM 相邻对象、厂商包与 Seed 页尾按来源抽检，明确的旧榜无关题未逐篇复读。
- 从原 gzip 找回五个真公开 Push 和 #569 打开的真事件，验证 SHA 与 UTC 顺序。对 98ee 的生成、消费和导出原文件复核 AST，确认未保留 `add_item` 返回值与闭合标记反斜杠的实质约束。对照旧 Llama 3 的标签与主线 LoRA 基线，没把同一默认值当新行为。候选和第 4 节对应，核 Ch76 的既有边界，无书稿改动。
- V3、Markdown 本地链接及工作树 / 暂存区 whitespace 验证通过。实际限制见第 5 节。
