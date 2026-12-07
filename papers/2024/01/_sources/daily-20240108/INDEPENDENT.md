# 2024-01-08 Daily 非作者复核

复核者：Aquinas（非作者）。读实际[日报](../../08/README.md)与[作者发现记录](DISCOVERY.md)。唯一来源窗：北京时间 2024-01-07，UTC `[2024-01-06T16:00Z, 2024-01-07T16:00Z)`。未用 Catchup，未访问暂停混元。

## 四项候选与 Books

| 原件及日期 | 直接证据、止点与处置 |
| --- | --- |
| [llama.cpp #4798](https://github.com/ggml-org/llama.cpp/pull/4798)，01-07T06:45:26Z 合入 | [6798492 精确补丁](https://github.com/ggml-org/llama.cpp/commit/67984921a70a7e680a24494aeb7575a66e90685d.patch)把 `n_decoded` 从把旧 token 排入下一 batch 改到当前 sample 在 sampling state 接受之后、`process_token` 之前。两级配置都是 -1 才走无限分支；有上限时 request 优先，再检查余额 >0，不把算出来的 -1 当无限。同版 [`process_token`](https://github.com/ggml-org/llama.cpp/blob/67984921a70a7e680a24494aeb7575a66e90685d/examples/server/server.cpp#L1096-L1124) 的 UTF-8、stop 字串和 partial send 可先于限额标记，EOS 另判；不等于采样前拒绝零预算或每个计数 token 已送达。6 分，纠错受影响域深核。[Ch44 停止与恢复](../../../../../books/part-05-inference-system/44-decode.md#停止与恢复信号的执行边界)已经分别检查预算、交付、协议与终止，维持已有覆盖。 |
| [llama.cpp #4796](https://github.com/ggml-org/llama.cpp/pull/4796)，01-07T09:21:53Z 合入 | [3c36213 精确补丁](https://github.com/ggml-org/llama.cpp/commit/3c36213df850a2353e95572b3636797c79b7c815.patch)在八处 graph 构建函数只删 KV 投影总宽等于 hidden width 的断言，邻近 K/V 单头宽相等的前提仍在；[同版 hparams](https://github.com/ggml-org/llama.cpp/blob/3c36213df850a2353e95572b3636797c79b7c815/llama.cpp#L1338-L1348)已有单头宽乘 KV head 数的含义。只采这八条路径的兼容纠错，不授任意形状或新算法。5 分，纠错受影响域深核。[Ch15 MHA/MQA/GQA](../../../../../books/part-02-model/15-multi-head-attention.md#mhamqagqa-为什么出现)已以 KV head 数而非 Q 总宽定义共享条件，维持已有覆盖。 |
| [llama.cpp #4787](https://github.com/ggml-org/llama.cpp/pull/4787)，01-07T06:52:42Z 合入 | [63ee677 精确补丁](https://github.com/ggml-org/llama.cpp/commit/63ee677efd92060b14894b984597c62e3742b8da.patch)在 `__dp4a` 将仅 `gfx1100` 改为同版 HIP 分支的 `RDNA3` 宏，覆盖 gfx1100–1103、gfx1150/1151；`sudot4` 调用未变。这个 change 不证明目标均可编译、数值等效、运行或速度。5 分，目标范围变更深核；维持仅报告。 |
| [Mixtral 工程对照 #4800](https://github.com/ggml-org/llama.cpp/discussions/4800)，根贴 01-06T17:25:37Z 即北京 01-07 01:25:37 | 仅采用根贴同基础 Mixtral-8x7B、Wikitext、512 context 和 INT8 参考；Q2_K PPL 7.4660→5.0576，参考 4.1049，表中的两个相对退化是相对 INT8 的 81.9%/23.2%，不是 FP16 或绝对百分点。无 FP16 对照、同字节预算或服务质量/吞吐证据。5 分标准审阅；仅报告。相关方法、评论与 GGUF 对象提交不再重复计发布，权重首次公开归属另隔离。 |

## 来源边界与分层排除

- [独立重取早档](https://web.archive.org/web/20240107050325id_/https://arxiv.org/list/cs/new)与[右缘档](https://web.archive.org/web/20240107152421id_/https://arxiv.org/list/cs/new)：均是 Fri, 5 Jan 24 三栏 206/27/168、401 个身份，分别与 01-05 原榜核有序 ID 与 `dd` 归一化文字，三份内容摘要同为 SHA-256 `b2b5a0c2f37f5e6ddcdc897e0c1a447915b796eaa17ccfc5d030dfd40284b5ae`。代表 New `2401.02412` 与 Replace `2312.12728` 不重列；右邻 Mon 01-08 218/29/166 不搬窗。重跑[同窗登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2024-01-06T16:00:00Z%20TO%202024-01-07T15:59:59.999Z%5D&page%5Bsize%5D=2)为 0/0，OAI Jan 7 UTC `cs` 为 `noRecordsMatch`；只验例行 CS 公告，不替代单篇极端时间或架外公开。
- 主线原响应七条，按精确 SHA 读完三入选四排除：[`9dede37`](https://github.com/ggml-org/llama.cpp/commit/9dede37d812604897496dd9d276ae9fbe13d1042.patch)只清理 #4796 已不用的两个局部变量；[`d117d4d`](https://github.com/ggml-org/llama.cpp/commit/d117d4dc5dadb46831036bfa4d6e5e8c86babaf1.patch)的日志代码在 `#if 0` 下；[#4805](https://github.com/ggml-org/llama.cpp/pull/4805)加 Xcode 示例目标；[#4804](https://github.com/ggml-org/llama.cpp/pull/4804)把 SwiftUI 示例从直接构建切到既有 SPM 包，涉及源文件与资源铺设，但不产生另一个执行机制或设备性能证据。无分支全扫。[#4773](https://github.com/ggml-org/llama.cpp/pull/4773)开 PR 是 01-04T13:17:46Z，合入是 01-08T15:02:32Z；两事件都不在本窗。
- [ChatGLM3 #710](https://github.com/zai-org/ChatGLM3/pull/710)核 01-07T15:04:28Z，提交与合并是同一 PR。样例将解析描述的分隔先后改动、换了示例答句；工具参数结构和核心 runtime 不变。按局部纠错深审后排除，不推工具协议或权限能力。
- 14 个每日来源逐行对照实际查询与结果、再核触发的 llama.cpp 与表外 #4800；未检查非触发按需或每周组。OpenAI RSS 解析 1,441 个日期，UTC 01-04 08:00 和 01-08 08:00 之间无落窗项；另重取[真实 01-07 10:20:20Z Research 页](https://web.archive.org/web/20240107102020id_/https://openai.com/research)，解压 334,778 B，实为 Research index，前列可核标题是上年研究，限该索引的可见面及 RSS。并非 OpenAI 全站发稿账。
- 机构原件样本：Google 当窗论文库 gzip 解压 175,470 B，提取 15 条不同论文详情路径，含与 [2023 MetaMix 原稿](https://arxiv.org/abs/2311.06798v1)相同的旧工作，索引出现本身不形成候选；DeepMind 可见近邻与普通库缺日字段仍分开。Meta 精选解压 246,589 B，Anthropic 98,272 B 实读 Research 含 01-14 条目，均未夸作历史精确清单；Kimi 4,522 B 解压后仍是前端壳。Qwen/Qwen-VL、DeepSeek-LLM、ERNIE 四个项目切片原响应实为空，仅限所查主线。Seed 末页 US 重验返回 10 条且 `has_more=false`，其中最早北京 01-19，与实返 47/声明 52 的作者计数相容；博客和未返实体不作零断言。百度产品表、Z.ai 当前页、MiniMax 日志与 MiMo 项目起点均保各自止点，不重拉整个机构历史。

结论：四项静态证据和 Books 处置通过；无必要 Books 修改。隔离权重日期与真实外部档案缺口，不作无遗漏、编译设备、运行回归或端到端性能保证。
