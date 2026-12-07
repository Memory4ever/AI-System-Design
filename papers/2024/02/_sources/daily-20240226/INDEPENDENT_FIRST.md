# 首批独立校准：2024-02-26 Daily

- 接力：`ASD-DAILY-2024-0102-RELAY`。复核者：Codex 续班对话，非本日作者；核查时间：`2026-12-03T15:16:37+08:00`。
- 范围：2024-02-25 北京自然日，对应 UTC `[2024-02-24T16:00:00Z, 2024-02-25T16:00:00Z)`。只复核 [发现记录](DISCOVERY.md) 的 7 个官方主线提交、arXiv 原榜及下列排除层。未检查日报落地、Books 或 §6；不构成整日验收。

## 官方主线：7/7 精确补丁

重新解析 [GitHub 官方提交页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-24&until=2024-02-26) 的 `payload.commitsRefRoute.commitGroups`，25 条，首尾分别为 UTC 02-26 22:15:48（`b11a93d`）和 02-24 11:28:55（`525213d`），均跨过本窗边界。按 `committedDate` 转 UTC 再取半开区间，7 条在窗、18 条在窗外。下文时间为主线提交，不当作 PR 最初公开时间；各 PR 的合并时间也在窗内（#5700 合并记录比提交晚 1 秒）。停止于本页，不检查开发支线。

| 官方主线版本 | UTC | 独立准入校准 |
| --- | --- | --- |
| [#5699 精确补丁](https://github.com/ggml-org/llama.cpp/commit/9e359a4f47c1b2dceb99e29706c9f7403d32ab5e.patch) | 02-24 18:16:04 | **保留：slot 循环进度纠错，深入受影响路径。** `update_slots` 处理完一个 embedding slot 时，旧代码是 `return true`，不是 `break`；新代码释放该 slot 后 `continue`，使当轮后续 slot 仍被处理。对应 [#5655 旧问题](https://github.com/ggml-org/llama.cpp/issues/5655)。补丁把既有并行 embedding 失败用例移入正式并行测试，并增加兼容端点并行及多输入用例。测试源码不证明同一批混合生成和 embedding、普遍无挂起、公平性或 SLO，不把旧 issue 直接当成已审母事件。 |
| [#5708 精确补丁](https://github.com/ggml-org/llama.cpp/commit/d52d7819b8ced70c642a88a59da8c78208dc58ec.patch) | 02-25 12:49:43 | **独立于 #5699，保留两条机制证据。** 一条是请求队列内采样与聚合的观测边界，不因仅接入 Prometheus 准入；另一条是结果投递的唤醒纠错，须深入受影响路径。它们不等于 #5699 的 slot 主循环进度，不能合并判分。详见下文。 |
| [#5703 精确补丁](https://github.com/ggml-org/llama.cpp/commit/69917dfa55674c608360638bb4d6a12a315e2810.patch) | 02-25 09:54:04 | **保留具体转换兼容性纠错，非模型机制或新发布。** [Stability AI 上游配置改动](https://huggingface.co/stabilityai/stablelm-zephyr-3b/commit/8b471c751c0e78cb46cf9f47738dd0eb45392071.diff) 把架构名改为 `StableLmForCausalLM`，且改了旋转比例、归一化 epsilon 键；[官方 PR](https://github.com/ggml-org/llama.cpp/pull/5703) 有旧转换器拒绝新架构名的记录。转换器同时修两处架构分派，保留旧别名，用新旧候选键写 GGUF 元数据；原来硬编码的 epsilon 改为配置值。不等于所有旧配置都有适配，不证明权重、生成输出或性能等价。 |
| [#5702 精确补丁](https://github.com/ggml-org/llama.cpp/commit/12894088170f62e4cad4f8d6a3043c185b414bab.patch) | 02-25 10:53:11 | **限定为目标 ABI 构建纠错，不作架构或性能候选。** 原通用 `armv7` 分支用同一 FPU 选项；新分支对 Android `armeabi-v7a` 改用 `neon-vfpv4`，非 Android（注释为 Raspberry Pi 2）保留 `neon-fp-armv8`，随后的 `armv8` 分支只加注释。源码支持“按目标平台选编译标志”的修正，未核 NDK 构建结果或运行矩阵。不可只拿修复标题按常规排除；若日报以纠错收录或记作旧家族修订，须守住这一兼容边界。 |
| [#5700 精确补丁](https://github.com/ggml-org/llama.cpp/commit/930b1780269a69948d106e2d1b838ab7661f679a.patch) | 02-25 12:50:32 | **排除：日志输出与解析约定。** 不只是文档改名：确实统一 JSON/文本格式并补线程、slot/task 等上下文字段，旧日志消费者应核对格式；未提供独立归因方法、观测采样机制或并发正确性证据。不要用该项冲抵 #5708 的审阅。 |
| [#5697 精确补丁](https://github.com/ggml-org/llama.cpp/commit/ab336a9d5e5352ecdcdf4c12d2d54cf4ef82ce31.patch) | 02-25 10:09:09 | **排除：enum 标识符规范化。** 对 339 个 diff hunk 作静态配对，余项为排序常量重命名伴随空白调整；抽核公开头文件 RoPE 枚举的数值和对应调用方。旧 C/C++ 消费者需要迁移符号名，不等于修改 RoPE、排序/调度行为或证明整体二进制兼容。 |
| [#5618 精确补丁](https://github.com/ggml-org/llama.cpp/commit/7d548a1827f6fc6aece6db74c9d112da42c40d68.patch) | 02-25 15:57:34 | **排除：生态 UI 链接。** 只在 README 增加 Msty 链接，不是运行时集成或推理路径变更。距窗尾 2 分 26 秒，仍在窗内。 |

**#5708 的证据界线**

- 聚合观测：[计数器与 bucket](https://github.com/ggml-org/llama.cpp/blob/d52d7819b8ced70c642a88a59da8c78208dc58ec/examples/server/server.cpp#L314-L346) 分开保存进程累计量与可重置阶段量；prompt 与 generation 分别在阶段切换和结束路径更新。既有健康/slot 查询机制复用同一个 [快照任务](https://github.com/ggml-org/llama.cpp/blob/d52d7819b8ced70c642a88a59da8c78208dc58ec/examples/server/server.cpp#L1443-L1497)，任务建好快照即清阶段 bucket；因此分段速率不是固定墙钟窗口，也可能受其他使用该任务的读者影响。可选导出只称聚合监控；不声称高并发吞吐、低开销或安全隔离。
- 结果唤醒：[结果队列](https://github.com/ggml-org/llama.cpp/blob/d52d7819b8ced70c642a88a59da8c78208dc58ec/examples/server/utils.hpp#L396-L445) 有多个按 task ID 收结果的等待者，共用条件变量；投递改为 `notify_all`，让对应等待者也能重查。它未把等待谓词改成 task 专属，也无扩展性或尾延迟数据。[该版本的测试源码](https://github.com/ggml-org/llama.cpp/blob/d52d7819b8ced70c642a88a59da8c78208dc58ec/examples/server/tests/features/steps/steps.py#L435-L449) 核对导出响应能被解析、有 KV 用量样本，不代证多等待者的修复或阶段计数精度。未运行上游测试。
- 重要修订若要标“不重复评分”，需链接该机制已处理的具体母事件；同仓、同 PR 中捆绑、旧问题或直属父提交本身都不是既有有效审阅。候选证据落地时仍需交代校准后的准入、证据和 Books 处置；此处未替作者定分。

## arXiv：原榜与穷尽边界

- 实读 [回放标识 20240225020011](https://web.archive.org/web/20240225020011id_/https://arxiv.org/list/cs/new) 对应的共享原件 `/private/tmp/asd240102-boards/20240225-20240225020011.html`，本次复算 SHA-256 为 `4977c9b17305dc96a0e5bf4deff06c71c3451c3cf5c581aa4cfd5ef267436f1f`。按各 `h3` 紧邻的 `dl/dt` 计数：New 378（首末 2402.14021、2402.14818）、Cross-list 40（2402.13794、2402.14803）、Replacement 244（2003.03546、2402.13948），合计 662；页面首尾均显示 total 662、每页 2000，仅有 `skip=0` 容量切换链接。三段均写 `Fri, 23 Feb 24`。抓取日期不是公告归属，662 条全部按旧榜日期拦截，不逐篇改判。
- 重新请求 [当窗 DataCite](https://api.datacite.org/dois?query=registered%3A%5B2024-02-24T16%3A00%3A00.000Z%20TO%202024-02-25T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=1)，`total=0,totalPages=0,page=1`；[同参数 BJT 02-23 阳性对照](https://api.datacite.org/dois?query=registered%3A%5B2024-02-22T16%3A00%3A00.000Z%20TO%202024-02-23T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=1) 返回 798，首条 `10.48550/arxiv.2402.14722` 的 `registered=2024-02-23T03:10:26Z`。该统计是全域 DOI 登记对照，不是 CS 条目数，也不能断言旧 DOI 当日无修订。
- [同期官方日程](https://github.com/arXiv/arxiv-docs/blob/13add154e884df8501b38a929340c452660dac29/source/help/availability.md#L10-L43) 无当地周六常规批次；当地周日 20:00 EST 换算为北京时间周一 09:00，已出窗。旧榜实物、排期和登记证据合起来支持本窗无可确认的常规 arXiv 公告。没有用该结论否定有原件的非例行修订；遇到具名窗内版本/公告证据再定点重开对应项，不重扫旧榜。

## 分层排除和未覆盖项

- 官方提交：在窗 7/7 读精确补丁；其中两项并发相关提交及两项兼容性纠错信号均作实质核对。其余三项各代表一层且均复核：日志格式、公开符号迁移、文档/生态链接。窗外 18 条只复算日期，未审机制；定点复核最易错的 [#5691](https://github.com/ggml-org/llama.cpp/commit/bf08e00643fd529f748f0a858fd79f3061e3fa18)：UTC 02-25 20:12:24 即北京时间 02-26 04:12:24，不归本报告。
- arXiv：三段标题、各段首尾及全页终点均抽核，日期拦截 662 条；未以旧公告作本窗逐篇贡献/排除样本，未声称 DataCite 覆盖修订。
- 机构代表样本 2/2：日期再索引层，[DeepMind FLT 目录](https://deepmind.google/research/publications/49969/) 确标 02-25，但链回已有 [arXiv v1](https://arxiv.org/abs/2302.01925v1)，版本历史是 2023-02 v1、2024-04 v2，[出版条目](https://proceedings.mlr.press/v238/choromanski24a.html) 与 [卷发布日期](https://proceedings.mlr.press/v238/) 指向 04-18，目录标签未提供本窗独立正文/修订；社区线索层，[OpenAI 论坛帖](https://community.openai.com/t/threads-page-not-working-turning-blank/653338) 只有用户报告和回复，不能写成官方故障归因、系统研究或已复现结果。未扩查其他机构、其他按需入口或停用来源。
- 后续：待作者通知日报就绪后，核其余来源停点、纠错落实和最终证据，并检查 Books 决定及实际落盘和格式校验。首批所核事实可复用，本文件不签 §6。
