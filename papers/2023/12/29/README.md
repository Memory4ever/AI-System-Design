# Daily Research — 2023-12-29

**规范：** V3
**窗口：** 2023-12-28 ～ 2023-12-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:34:56+08:00

## 1. 结论

arXiv 常规 CS 榜未在本窗换期。千帆 12-28 公告公布 ERNIE prompt Token 计算和按服务类型列举；较早 SDK 已有 Token 远端客户端，不能说本日首次可用。晚间发布的 SDK 0.2.5 另改变本地并发缺省值并给评估结果建立 workflow 交接。不改 Books，外部历史档案缺失不记零。

## 2. 来源覆盖

实际入口和停止点见 [发现记录](../_sources/daily-20231229/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 1,450 条按 BJT 切片无本窗记录；12-27 官方 Research 实档在窗前 | 受阻 | 缺本窗独立 Research 日期页 |
| SRC-ANTHROPIC | Research 现站、旧 index exact CDX 空；12-07 具名原文日期在窗外 | 受阻 | 缺同期官方技术报告或索引 |
| SRC-GOOGLE-AI | Google 十二月 Blog 12 项；DeepMind 博客与出版索引跨 12-25／01-04，无本窗记录 | 受阻 | Google Research Publications 当日 exact CDX 空，无论文的日级证据 |
| SRC-META-AI | FAIR 现行 Research、旧 Blog 路径复跑 HTTP 200 空和 Audiobox 12-11 官网对照 | 受阻 | 缺本窗具名原件或同期日级索引 |
| SRC-QWEN | 主支与 #881 两个 Dockerfile 差分；Audio/VL 分支与 72B 系列两份分发履历切片 | 已检查 | 限指定代码分支及工件分发 |
| SRC-DEEPSEEK | LLM 主支无提交，Coder 可见 4 条在次日；两份作者模型分发履历本窗无变更 | 受阻 | 缺同期独立 Research 日期页 |
| SRC-MOONSHOT | 本窗历史官网 HTTP 200 壳，官方回顾证开放平台 2024-01-31 公测 | 受阻 | 需 2023 消费端技术原文或日期目录 |
| SRC-TENCENT-HUNYUAN | 维持暂停 | 受阻 | 仅获授权才重开 |
| SRC-ZAI | 现行 Research 与 ChatGLM3 主支切片；临近具名提交归 12-29 | 受阻 | 缺当期 Research 日级目录 |
| SRC-BYTEDANCE-SEED | 2023 API 的 US 头恢复 11/12 项，最新 BJT 12-12；CN 无条目 | 受阻 | 缺差额一条和同期中文/博客范围；需原条目或原发 |
| SRC-BAIDU-ERNIE | 千帆月表、旧链接 exact CDX 和 SDK 0.2.2／0.2.4／0.2.5；ERNIE 原仓与当前研究档 | 受阻 | 千帆接口类别与 SDK 确版可核；旧服务列表和 ERNIE 日证不足 |
| SRC-XIAOMI-MIMO | 小米官方披露首代 MiMo 2025-04，技术目录一致 | 不适用 | 仅针对 MiMo |
| SRC-MINIMAX | 当前技术 Blog 与发行人 abab 6 日期回顾 | 受阻 | 当前表不覆盖 2023，需要同期技术发布 |
| SRC-ARXIV | 三次原榜重放到 15:11 UTC 三栏仍为 12-27；同期表列假日；窗口登记检索 0 | 已检查 | 仅常规 CS 公告，不含非公告事件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [千帆 12-28 API 与 SDK 发布](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) | 2023-12-28 | 平台公布计数和服务列举；SDK 发行另改变客户端 batch 并发缺省值并给评估任务建立结果交接；2 + 2 + 1 = 5 | 深入完成 | 仅报告：`PLATFORM-GATEWAY`（Ch62）已有预算与资格分工，SDK 行为限确版 |

## 4. 证据与知识整合

### [千帆 12-28 API 与 SDK 发布](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)

平台公告的 12-28 API 段列 ERNIE prompt Token 长度、按服务类型列出服务，以及接入已公开的 [tao-8k](https://huggingface.co/Amu/tao-8k/commit/f3fe8d87b84b7f2da8f426a6e0caac60ad4d7470)。旧 0.2.2 wheel 已有提交 prompt、读取 amount 的远端接线，0.2.4／0.2.5 的 Token 和 console service 文件均字节相同。因此这里只说本日公告公布，不推断服务首次可用、与账单一致或该目录授权完备。旧 service 代码只证所见 create/get，不能替代服务列表契约；`trainType` 和评估结果存储字段早已列在 12-21 API 段，不从 12-28 SDK 重计。

[SDK 0.2.5 官方分发](https://pypi.org/pypi/qianfan/0.2.5/json) 是同家族的另一个本窗事件：wheel 与 sdist 分别在 BJT 23:59:32／34 上传。对照 0.2.4、[批处理提交](https://github.com/baidubce/bce-qianfan-sdk/commit/21b20590a7cc14f30790099b0664859c03545b61)及[评估提交](https://github.com/baidubce/bce-qianfan-sdk/commit/c6775130550a6b21c576c983323066b083e39271)：`worker_num` 可省，异步省参不创建本地 semaphore，仍受本地资源和远端策略限制；同步用 `len(tasks)+1` 配本地线程池。新增 `EvaluateAction` 读指定模型/版本或服务并把结果交给 workflow，恢复会重跑评估，不是 exactly-once 或新评估引擎。CLI 入口及工具接线只作附带发行事实；未安装、跑服务或测吞吐。

[Ch62 入口预算](../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设)已有预测、配额和后端可承接性分责；客户端不设自己的门并不移除后端预算。[Ch66 评估身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)和 [Ch81 恢复与幂等](../../../../books/part-07-agent/81-workflow.md#retryidempotency-与-compensation)已有对象、环境、重试与效果之别。此 SDK 仅是具名版本实例，不新增长期知识或修改 Books。

## 5. 缺口与下一步

以下为本窗外部终态保留项，不支持正面证据、Books 或无遗漏断言；仅在取得指明原件后定点重开。

- 限千帆实际服务，旧时服务列表的请求/返回和失败语义、Token 首次在线响应仍需 2023 版 API 原件或同期响应回执；[旧址与恢复记录](../_sources/daily-20231229/DISCOVERY.md#校准后平台精确增量)显示改址或 CDX 空。静态已证 SDK 能力不因此退回未读。
- OpenAI、Anthropic、Google Research、Meta 各需当窗 Research 目录或可核日公开的原文；DeepSeek、Kimi、智谱、ERNIE、MiniMax 各需同窗有日期的具名技术原件或原始发布目录。从[机构停止点](../_sources/daily-20231229/DISCOVERY.md#机构历史补检和停止点)重开对应行，不重扫已界定的论坛、工件或平台段。
- Seed 等待缺失条目真实题名／发布日期或 CN／博客同步原件；不把当前只读条目当全部。混元仅在获得明确恢复授权后检查。

## 6. 复核

复核者：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`（非本日报作者）。

结论：通过

2026-12-09T23:20:17+08:00 复查路径、标题和前一完整 BJT 自然日。复用[独立准入校准](../_sources/daily-20231229/CALIBRATION.md)的同期 CS 榜与日期边界；未把既有 1,023 条或空登记检索当待筛队列或完整来源覆盖。核全部 1 个拟入选家族，包括 API 公告与 SDK 确版两个事件；抽核四类范围边界（Qwen 容器改动、DeepSeek 窄分支和具名工件、ChatGLM3 跨窗、tao-8k 旧卡与平台接入），不逐项判旧榜或未恢复机构目录。

[前次独立发现](../_sources/daily-20231229/EVIDENCE_REVIEW.md)已落实：对照 0.2.2 早期远端 Token 接线，核 0.2.4 与 0.2.5 wheel 的实际摘要和相关文件；0.2.5 确在窗内，异步省参只绕过 SDK 本地 semaphore，同步使用 `len(tasks)+1` 个池 worker，评估恢复重新执行而非恰一次。接受 Ch62/66/81 的既有职责分工及仅报告决定，无 Books 写入。机构缺口、旧服务列表接口和 Token 最早在线响应已隔离，限定 §5 所列恢复条件。

校验：`python3 scripts/validate_research.py --report papers/2023/12/29/README.md` 通过。
