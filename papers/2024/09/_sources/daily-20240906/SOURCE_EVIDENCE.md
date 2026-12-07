# 2024-09-06 Daily 来源与日期依据

窗口为北京时间 2024-09-05。只用该窗口内的公告和正式发布定位候选。

## 原榜

美东 09-04 周三 20:00 公告对应北京时间 09-05 08:00。[当年原日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)与 [Labor Day 例外](https://blog.arxiv.org/2024/08/29/attention-authors-temporary-changes-to-announcement-schedule-due-to-labor-day-holiday/)核定了窗口，后者调整的是此前两个批次。

| 原件 | 本期分栏或响应 | SHA-256 |
| --- | --- | --- |
| [原 HTML，15:00:42 UTC 捕获](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new) | 内页 Thursday, 5 September 2024，319 New / 50 Cross / 245 Replacement，1,831,766 字节 | `456cb06c78d91f2d8804d5a5fb9598502843e7e8069cd2619c8753b53d28d7f6` |
| [归档页，11:33:12 UTC 捕获](https://web.archive.org/web/20240905113312/https://arxiv.org/list/cs/new) | 同期完整页面，2,057,934 字节 | `1e39b65929a235dcaa1274002b8174b0e0625d7e560b74bae079d0cda1fb9b79` |
| [登记方及窗口正交对照](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-04T16%3A00%3A00Z+TO+2024-09-05T16%3A00%3A00Z%7D&page%5Bsize%5D=5) | arXiv 登记方结果 811 条，页长 5。该查询覆盖数据库登记事件，包含非 CS 分类和登记滞后。 | 只用来核对发行轮次。 |

在登记的 12 个 CS 分类提取主题线索，涉及语言模型、推理与训练效率、稀疏和参数适配、GPU/体系结构、多模态与安全评估。标题定点产生 102 New、9 Cross、79 Replacement 线索，另按原榜位置定点查公告、版本、撤回及安全信号。主题明确的医疗应用、分子/材料专用、目标跟踪与一般优化等限身份；意义含糊时阅读全文题摘。保留的技术家族和前后证据在 [日报](../../06/README.md)。

## 第一方发布

- [DeepSeek API 官方发布](https://api-docs.deepseek.com/news/news0905/)列 V2.5 在 Web 与 API 公开。保存了[作者仓库提交清单](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)，首个权重工件 `a05fd5f7de7b873944d01cb0270caedd53e07570` 的提交日期 09-05T12:13:09Z。[同 SHA 配置](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/resolve/a05fd5f7de7b873944d01cb0270caedd53e07570/config.json)为 `DeepseekV2ForCausalLM`，并保留该代 MoE 和 latent KV 参数。原发布没有独立披露权重合成算法。其后 tokenizer 工件不应倒填。
- [Yi-Coder 官方原项目](https://github.com/01-ai/Yi-Coder#news)明列 09-05 对外开源，[DevRel 技术文](https://huggingface.co/blog/lorinma/yi-coder)的 JSON-LD 原字段 `datePublished=2024-09-04T12:46:25.050Z`、`dateModified=2024-09-06T09:28:25.311Z`，北京时间公开日在 09-04。[9B Chat 原仓提交](https://huggingface.co/api/models/01-ai/Yi-Coder-9B-Chat/commits/main)的对象早于公告，现有 HEAD 和最早提交时间不足以单证发布日。原指向的 01.AI 博客旧站 404，仓库历史中 09-05 的 README 提交自身不证明公开时刻。只以原稿日期路由技术公开，若有 09-05 独立传输渠道公告或带 hash 权重正式放开的事件，再恢复版本差额。
- [OpenAI RSS](https://openai.com/news/rss.xml)把 [Ada 案例](https://openai.com/business/customer-stories/ada/)列为 `Thu, 05 Sep 2024 08:00:00 GMT`。原文说明采用已有 GPT API、微调和置信参考，但缺置信定义、对照与执行成本，无法判断对模型或运行机制的新约束。本窗不从旧案例提取新模型。
- [GLM-4 #542](https://github.com/zai-org/GLM-4/pull/542)主干合并 09-05T01:52:59Z，原 PR 分支为上一日的 vLLM LoRA usage/demo。变化没有新 kernel、调度语义或类型契约；[09-05 数据提交](https://github.com/zai-org/GLM-4/commit/06bf1bb754cb0c716c1d9e000c86d9dde3452435)新增 AdvertiseGen 等训练样例，无独立受控训练机制。
- [Qwen qwen-vl-utils](https://github.com/QwenLM/Qwen3-VL/commit/005e61a94f0ba82460f6a4ff40f9bbff62fd7927.patch)和[Web Demo 依赖表](https://github.com/QwenLM/Qwen3-VL/commit/56dd321c94c5fd437a0318d166bd5f0ed41d0c90.patch)同在 09-05 作者时间把依赖名 `vq` 改成 `av`。原差分只改依赖名，未改变视频读取实现或输出。PyPI 可见 0.0.3/0.0.4 上传均为 09-02，未见 09-05 PyPI 发布。GitHub 公开主干记录能定位该字节，但不能单独判断对外 push。这个局部声明差额不作为视频执行或版本首发的正面证据。
- Kimi、混元、Google Research、FAIR、Seed、智谱、ERNIE 和 MiniMax 的实际停止和适用范围见 [正本 §2](../../06/README.md#2-来源覆盖)。只查过相关入口和时间夹窗。腾讯暂停涵盖整源与同身份，未访问。

## 正筛边界及代表性排除

| 原榜身份 | 本窗判断及实际停点 |
| --- | --- |
| New #36 [2409.02228](https://arxiv.org/html/2409.02228v1) | 可确认本日 arXiv 正文及测试窗／表示探针分别判断忘却，但原榜已有 COLM 接收信号。会议录用目录提供 `Ukf4301hXm` 身份，开放网页环境验证触发停查。未核早期同稿公开时间，保留在 §5，不按本窗的全球首发入选。 |
| New #41 [FastVoiceGrad](https://www.isca-archive.org/interspeech_2024/kaneko24_interspeech.html) | ISCA 最终手册第 113 页有 09-02 12:30 希腊本地报告，NTT 同日官方公告已有同一技术题目、结论；本日 arXiv 未识别新的良性应用相关差额。 |
| New #24、#68 与 Cross #328/#334/#354/#367 | 电网、通用时间序列域应用、分子搜索、医疗/材料，没有本项目主线上的训练/推理增量，不扩查实现及材料。 |
| New #180 [Addition Bias](https://arxiv.org/html/2409.02569v1) | §§3、4.4 先排除无效答复，再比较剩余作答；任务、模型与解决手段变化时偏好方向可逆。作为本分布的有限比较，没有独立的新测量或校正机制。 |
| New #89/#92/#102/#129/#137/#183/#202/#210/#230/#279/#281/#303/#319 | 题摘与具名 v1 方法/评价定点查。情绪或组织合规指标、3D 任务管线、跨模态 KD、侦探文本/图表题库、逆问题、机器人运动 encoder、因果名称下的 PEFT 及模块化分工，分别受任务设置、模块共变或弱基线限制。没有把问答/运动/训练任务结果记作新系统接口或普遍可验证的边界。 |
| New #245 与 Replacement #448/#466/#534 | 身份和安全信号核查到题名、版本角色。只针对规则设定保留范围标记，未采用可操作攻击、萃取或绕过。 |
| Replacement #411 [2311.00208](https://arxiv.org/html/2311.00208v3) | 核 v2/v3 §5.1 的确定型/非确定型模型与复杂度包含关系仍相同，邻接主表达式无改变。原榜小改说明不作新结果或证明证据。 |
| Replacement #434 [MOKA](https://arxiv.org/html/2403.03174v3)、#528 [并行投机](https://arxiv.org/html/2408.11850v2) | exact 两版本，前者可见正文仅版本行变化；后者作者和摘要细小编辑，原方案、速度与结果边界保持。 |
| Replacement #478 [Zyda](https://arxiv.org/html/2406.01981v2) | 4.8M 文档对误判估计在 v1 B.4 已出现，v2 E.4/Fig.8 重列。App B 扩充 1.4B、50B-token 消融的作者复现实验条件，原核心训练与误判边界保持，表内可疑维度不用于实施。 |
| Replacement #483 [HIRO](https://arxiv.org/html/2406.09979v2) | v1/v2 QuALITY Table 4 相同，HIRO 在此比 collapsed tree 的 F1 低（.44546 对 .480011）。v2 的章节与复现说明重写，原任务对照不是本次新增。上下文长度调整的比率也不等墙钟测量。 |
| Replacement #484 [BiKC](https://arxiv.org/html/2406.10093v2) | exact v1/v2 再核模拟及实机 Tables 1–2。版本更换了会议说明和排版，3 seeds/50 rollouts 模拟、20 rollouts 的真机结果及 keypose 接口沿用。 |
| Replacement #550 [否定盲点 v1](https://arxiv.org/pdf/2409.00105v1)／[v2](https://arxiv.org/pdf/2409.00105v2) | exact HTML 两版 404、原 PDF 完整下载超时；用原服务器 HTTP 206 Content-Range 恢复 exact PDF。v1 13,370,402 字节 SHA-256 前缀 `97ed66ad68e1`，v2 13,367,689 字节 `9a119842b3bc`。两版 15 页，同一 PDFKit 设置对照仅 p1、p5 改。p5 Figure 2(a) 把 Query 4 分支误标的 Query 5 改正，§3 Q4 输入和之后的样本条件未改。仅保留图标注纠错。 |
| Replacement #553 [2409.00369](https://arxiv.org/abs/2409.00369) | 当前官方记录 v3 withdrawn，并归回 2305.14450v2。同一重复稿清除任何采用链。 |
| Replacement #555/#557/#559/#560/#568/#572 | LongRecipe、MARLHF、Aryn、MarsCode、句编码提示压缩、VLM 视觉提示，与相邻精确版本比对。题字/署名/格式/摘要句编辑，无新对照或机制。MarsCode 不采用漏洞或攻击工作流。 |
