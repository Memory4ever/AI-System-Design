# 2023-10-09：来源与筛选记录

对应[日报](../../09/README.md)。北京时间 2023-10-08；请求 UTC `2023-10-07T16:00:00Z` 至 `2023-10-08T16:00:00Z`，右界不纳入。UTC 字段用来复算日期，不等同真实公开秒。未访问暂停来源、Weekly 组或 Catchup。

## arXiv：先查公告槽，再查所属栏目

- [2023-08-03 版 arXiv 官方规则](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：本窗为纽约周六 12:00 至周日 12:00 EDT；最近常规公告是纽约周四 10-05 20:00 和周日 10-08 20:00，换算为北京时间 10-06 08:00 和 10-09 08:00。规则覆盖新稿、replacement、cross、withdrawal 及 journal-ref 当批处理；2023 deferred list 没有 10 月条目。规则约束常规时隙，不单独认证某篇的首次公开，也不穷尽特殊消息。
- 向 Wayback Availability 请求每类 `arxiv.org/list/<cat>/recent`，目标 `20231009150000`。实际回放 [cs.LG](https://web.archive.org/web/20231009053548id_/http://arxiv.org/list/cs.LG/recent)、[cs.AI](https://web.archive.org/web/20231010010948id_/http://arxiv.org/list/cs.AI/recent)、[cs.CL](https://web.archive.org/web/20231009144220id_/http://arxiv.org/list/cs.CL/recent) 的标题日期导航从 `Mon, 9 Oct 2023` 回跳 `Fri, 6 Oct 2023`（CL 重试实际正文，非 Availability 响应）。cs.DC、cs.CV、cs.AR、cs.PL、cs.OS、cs.PF 所读回放是 10-07 UTC 的前沿旁证；cs.IR/cs.MA 的可见捕获也在 10-07 UTC，不能给出跨窗两侧；cs.RO 的 Availability 无近邻，另用[10-07 回放](https://web.archive.org/web/20231007143132id_/http://arxiv.org/list/cs.RO/recent)确认前侧。上述回放日期不等于论文日期。
- [DataCite 窄查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.%2A%20AND%20registered%3A%5B2023-10-07T16%3A00%3A00Z%20TO%202023-10-08T16%3A00%3A00Z%5D&page%5Bsize%5D=1000)，返回 `meta.total=0`，`data=[]`，首页即结束，含该查询的右界也无条目。只补查登记，不查旧 DOI 的替换。项目主题是语言/多模态模型、训练系统、推理/资源、Agent/RAG/工具；在无当窗常规日块时停止于日期导航，没有把边界页标题当成待筛论文，也未从提交 API 推出公开覆盖。

## ToRA：一个制品事件

[当日作者公告与运行说明](https://github.com/microsoft/ToRA/blob/77570b20e6e823637d357cab0da0301d76fc85a3/README.md#-news)关联 [llm-agents](https://huggingface.co/llm-agents/models)。分别读 `/api/models/llm-agents/<repo>/commits/main`、固定发布提交的 `/api/models/llm-agents/<repo>/tree/<SHA>?recursive=true` 和同 SHA 的 `config.json`。各仓更早的 initial commit 不是权重发布，之后补写模型卡也不重计。下表为服务器上传字段，不推断秒级首公开；作者当天公告补足事件含义。

| 模型与固定制品树 | 上传 UTC（均 2023-10-08） | 非空权重分片 | 固定 config 的模型类型 |
| --- | --- | --- | --- |
| [tora-7b-v1.0](https://huggingface.co/llm-agents/tora-7b-v1.0/tree/547ea2198e45d832ebc37bbc34fc1be04d6d7a36) | 05:20:57 | 2 | LLaMA-2 7B |
| [tora-13b-v1.0](https://huggingface.co/llm-agents/tora-13b-v1.0/tree/9c69a9d347704fd3807e0aa9ae4a4be83fd51f0a) | 05:33:54 | 3 | LLaMA-2 13B |
| [tora-70b-v1.0](https://huggingface.co/llm-agents/tora-70b-v1.0/tree/fa07e2a68b225c66a9a8c2c79ffee5faf7e27715) | 06:10:31 | 15 | LLaMA-2 70B |
| [tora-code-7b-v1.0](https://huggingface.co/llm-agents/tora-code-7b-v1.0/tree/42f4d8e405fdfb7b5d66f7700546df6ea6bece8a) | 05:17:16 | 2 | Code Llama Python 7B |
| [tora-code-13b-v1.0](https://huggingface.co/llm-agents/tora-code-13b-v1.0/tree/d47680a6034efb3048b38c6938082233211a73fd) | 05:26:43 | 3 | Code Llama Python 13B |
| [tora-code-34b-v1.0](https://huggingface.co/llm-agents/tora-code-34b-v1.0/tree/f8a2b426be8391e0ca7d593f39a2b48cfb1f50f3) | 05:57:40 | 7 | Code Llama Python 34B |

六套都标为 `LlamaForCausalLM`、`bfloat16`，包括 `pytorch_model.bin.index.json`、`config.json`、`generation_config.json`、`tokenizer.model` 和特殊 token 配置；这是文件树与小型配置证据，不是已验证全部权重字节或可运行性。

- 旧事件：[10-03 日报与作者正文收据](../../03/README.md#4-证据与知识整合)核到作者正文日期 10-02 北京；[arXiv](https://arxiv.org/abs/2309.17452) v1 提交 09-29 17:59:38Z、[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2309.17452) `client=arxiv.content`、`state=findable`、`registered=2023-10-02T01:38:37Z`；按同期日程最早 10-02 00:00Z，均落在北京时间 10-02。作者 README 自称 09-29 发布，与可回查的作者正文/论文平台记录记作不同口径，不把 README 标签当公告时钟，也不改原归属。v2 提交 10-04 08:13:03Z、Updated 10-05 00:20:12Z，作为已存在的对照，不算 10-08 新稿。
- 作者 Git 仓窗口终点前的 [77570b2](https://github.com/microsoft/ToRA/commit/77570b20e6e823637d357cab0da0301d76fc85a3)固定 release 内容，输出提交含 [4a90bf7](https://github.com/microsoft/ToRA/commit/4a90bf71ed044fd669f65456c84b132b5845ca0f)。[Code-34B MATH metrics](https://github.com/microsoft/ToRA/blob/77570b20e6e823637d357cab0da0301d76fc85a3/src/outputs/llm-agents/tora-code-34b-v1.0/math/test_tora_-1_seed0_t0.0_s0_e5000.metrics)与[70B MATH metrics](https://github.com/microsoft/ToRA/blob/77570b20e6e823637d357cab0da0301d76fc85a3/src/outputs/llm-agents/tora-70b-v1.0/math/test_tora_-1_seed0_t0.0_s0_e5000.metrics)是各自的 aggregate 回执；四份 JSONL 实际解析，GSM8K 每份 1,319、MATH 每份 5,000 条，均无逐题 `score` 字段，不能从行数复算作者分数。评估脚本和原始产物允许另行复查，未执行作者脚本。34B 的 51.0 vs v2 的 50.8 不视作勘误或改进；无明确可核的重评分说明。

## 筛选样本

- **Qwen。** [窗口请求](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-10-07T16:00:00Z&until=2023-10-08T16:00:00Z&per_page=50)返回 20 条，未到分页上限。代码变更核到 [服务示例 54189ac](https://github.com/QwenLM/Qwen/commit/54189acc41ff3d396f2b8de7f93b5a8e46631d8a)只改默认模型仓 ID 大小写，[训练示例合并 b47506b](https://github.com/QwenLM/Qwen/commit/b47506b1d0c3b7fc25a458eb3bb806a1eb5e9ae8)与另外 3 个脚本将示例学习率从 `1e-5` 改为 `3e-4`；其余窗口内提交是文档、引用与这些合并分支。不把默认值更新当作新的稳定性、质量或性能结论。[官方 NEWS](https://github.com/QwenLM/Qwen#news)中 09-25 的 14B 与 10-17 的 Int8 分在窗外。
- **Qwen-VL。** [窗口提交](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2023-10-07T16:00:00Z&until=2023-10-08T16:00:00Z&per_page=50)共 3 条，都是 README。英文 [240d8ec](https://github.com/QwenLM/Qwen-VL/commit/240d8ec1846480e688a2f046f99f6f9c4b7b0690)给出实际影响明确的说明：在这个版本从 base 引入 ChatML token 时，普通 LoRA 脚本还训练输入 embedding 和 LM head；Chat 路径不保存这两层，作者的 Int4 QLoRA 示例不承诺新 token 学习。定点复核[父版代码](https://github.com/QwenLM/Qwen-VL/blob/edb6a3e6afdc1043df9855c9f8de5815c6214a74/finetune.py#L326)已有 `modules_to_save` 分支，[父版 README](https://github.com/QwenLM/Qwen-VL/blob/edb6a3e6afdc1043df9855c9f8de5815c6214a74/README.md#profiling-of-memory-and-speed)已有同表值，如单 A100-SXM4-80G、每样本一图、batch 1、累积 8、1024 长度的 Base/Chat/QLoRA 38.7/25.1/18.2G。未新增数据或变更训练机制；旧三组不同配置也不能隔离单一因果。对父版与文档差异作排除后停止，未把它推广为所有 QLoRA 的限制。
- **Llama-Chinese / JittorLLMs。** [2e60e51](https://github.com/LlamaChinese/Llama-Chinese/commit/2e60e514b5e76e3c59c68c9cd22b652f99093928)在 10-07 10:15:31Z 合并，只是 README 和 96 行示例文档；10-08 06:44:46Z 的 [e8d1f0b](https://github.com/LlamaChinese/Llama-Chinese/commit/e8d1f0b6d8137b9a742363caac656420476c5f29)更新首页导航与 NEWS，另外两条改盘链接或上传社群图。底层 [JittorLLMs 原始发布](https://cg.cs.tsinghua.edu.cn/jittor/news/2023-04-07-08-50-00-00-jittorllms/)更早。没有新增运行时、适配实现或对照。
- **Lion。** [作者 NEWS](https://github.com/YJiangcm/Lion#news)把 10-08 写为录用消息；[arXiv 原件](https://arxiv.org/abs/2305.12870)五月已有全文，作者又记录五月公开代码与权重。[会议日历](https://2023.emnlp.org/)的 acceptance 是状态通知，[ACL 正式条目](https://aclanthology.org/2023.emnlp-main.189/)是十二月出版。作者 10-08 行不承诺实质修订，未把录用当论文首发。
- **Symbol-LLM：日期保留，不评分。** [README NEWS](https://github.com/xufangzhi/Symbol-LLM#-news)两行链接交叉：10-08 的“权重”连到数据集，12-28 的“数据”连到 7B 模型。[数据集](https://huggingface.co/datasets/Symbol-LLM/Symbolic_Collection/commits/main)初始化 12-28 02:45:11Z、首个内容上传 12-28 11:14:09Z；[7B](https://huggingface.co/Symbol-LLM/Symbol-LLM-7B-Instruct/commits/main)初始化 12-04 06:43:17Z，[13B](https://huggingface.co/Symbol-LLM/Symbol-LLM-13B-Instruct/commits/main)初始化 12-05 11:49:43Z、第三份补齐分片的上传是 12-21 04:45:57Z。原 [arXiv 论文](https://arxiv.org/abs/2311.09278)另为 11 月，无法证明 10-08 有可用制品。这些证据不排除更早另址，不擅自把作者标签改成 12 月。只在获得同期作者发布和对应固定权重时重开此项。

## 目录缺口

以 2023-10-08 北京日期及邻接条目为界，查清单的当前注册入口、Wayback Availability `timestamp=20231008080000`、能定点关联的 Git 窗口请求或官方原件；站内/站点限定搜索只核目标日和明确线索，没有将当前官网首页或搜索摘要用作完整索引。

| 来源 | 当前停止处 | 可接受的窄恢复材料 |
| --- | --- | --- |
| Google Research / DeepMind | [Google Pubs 10-01](https://web.archive.org/web/20231001193915id_/http://research.google/pubs/)是早侧；DeepMind 当前第 9 页见 10-07 图随机特征与 10-09 [Step-Back](https://deepmind.google/research/publications/50274/)，不将相邻日期条目移入；DeepMind 根最近返回 2024 年快照 | Google Research/Pubs 同期可按日期重建的结果，或确切候选的官方原始版本与公开日期 |
| Meta / FAIR | [10-04 Research](https://web.archive.org/web/20231004124638id_/https://ai.meta.com/research/)可读但先于窗口；当前索引不是同期结果集 | 可读的 10-08 FAIR 目录或同日具体主线发布原件 |
| DeepSeek | [11-07 官网](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)是 DeepSeek Coder 入口；官方 GitHub 组织 10-18 建立，Coder 查询无窗内记录 | 10-08 DeepSeek 旧站/官方账号的技术发布或可复查同期目录 |
| Moonshot | 组织 03-28 建立；官网仓查询为空。平台博客快照服务最近返回现代页面；10-09 Kimi 产品日期只见同期媒体线索，不采用作研究证据 | 当日旧站发布目录或同期作者技术原文及日期；后一天的产品条目不补本窗 |
| Z.ai | 旧站名下 Research 未恢复历史目录；现有 release notes 与迁移后的 ChatGLM2/3 当窗 Git 查询不提供当日原件 | 旧 Research/作者原仓、官方技术公告或入窗内容的原始快照 |
| Seed | 当前 Papers 可打开，但快照查询返回 2025 年；官方 GitHub Git 组织建立字段为 2025-03-12，早期团队沿革不等于当日目录 | 2023 年豆包/Seed 首方公开目录或同日作者原件，须能确认团队及日期 |
| ERNIE | 当前博客和 2025 年捕获不能回推旧站；开源仓当窗 Git 请求为空，文心 4.0 属 10-17 | 10-08 文心旧技术发布页、同期可核原始报告或同范围目录 |
| MiniMax | 四个当前入口，博客捕获晚至 2026 年；公司披露的产品/研究里程碑只是边界 | 10-08 MiniMax 早期技术目录或同期官方技术正文和日期 |

OpenAI 的 [10-10 Research 快照](https://web.archive.org/web/20231010091610id_/http://openai.com/research)初次 HTTPS 原站路径回放超时，重试 HTTP 原站路径返回 Brotli，解压得正文。首屏逐条日期单调递减，20 条从 10-03 到 2022-05-28，窗口在首条之前，未向更早分页。Anthropic 的 [10-12 研究页](https://web.archive.org/web/20231012153844id_/https://www.anthropic.com/research)已取回并解压，页面近邻列 10-04/10-05；再核当前目录及日期原件，停止在该历史目录与后续 10-24 条目。两者都不声称完整发布数据库。MiMo 不适用只依据首款项目发布，腾讯混元未访问。以上外部保留项全部只定点重开原来源的 §2 和对应候选，不重跑其他日期。
