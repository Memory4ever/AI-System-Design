# 04-10：SRC-OPENREVIEW 定点触发结果

本窗只因 #537 MTAD 与 #553 BFPO 的正式 arXiv Replacement 查 [OpenReview](https://openreview.net/)；两个对应论坛、附件和已知差额，不扫 ICLR 会场。论坛首公开、PDF 的固定版本、arXiv 公开和代码日期分别保留。

## #537 MTAD：原榜有改版，但所查新表已经公开

[04-09 原榜](DISCOVERY.md#replacement-末次具名补检)的 [2407.09722v3](https://arxiv.org/html/2407.09722v3#S5) 相对 arXiv v2 将 Llama 3.1/3.2、HumanEval 和更多解码基线的实测纳入 §5 Tables 4–5。实际取 [OpenReview 2024-12-25 04:02:36Z 的 PDF 回放](https://web.archive.org/web/20241225040236id_/https://openreview.net/pdf?id=ZHhBawo3k5)：HTTP 200、application/pdf、634,353 B、SHA-256 `569b6e3969da71ca423fc1a6b73eb68e42efcaeeedf06b8f314fca4933136ba3`。PDFKit 读出附录 C.2 和 Tables 9–10，明说这组新增实验拟在后版并入正文。抽验表中两种 Llama、Spider/MT-Bench/HumanEval 的行标题及三端点，尤其 HumanEval instruct 的 MTAD 24.8 token/s、7.6 J/token、38.4 pass@1 与 arXiv v3 Table 5 完全对应；不能将该组旧试验在正文中重排当本日要重新采用的证据。数值只用于版本身份交叉比对。

**论文处置：** 有可读在先原件，去重，不评分、不写 Books；不追全球首发。另一个事件是[作者仓 README](https://github.com/ZongyueQin/MTAD) 回顾式列 04-09 的多候选实现；当窗默认分支查询为空，没有实际固定 artifact 可与该日期拼接。**代码处置：** 外部时间/版本保留；不支撑正面证据，只有当窗的固定树、tag 或同期公开的实际实现证据到达才重开。不能将后续 v4 方法倒灌。

## #553 BFPO：可核 arXiv v2 附录差额

实取 [OpenReview 2025-02-19 03:18:38Z 论坛回放](https://web.archive.org/web/20250219031838id_/https://openreview.net/forum?id=GjM61KRiTG)，解包 42,419 B，SHA-256 `aefaab5d56cd18e32632e202386bed1211f852a2f9a36b7953e7f02e54e10bf2`。其原 `__NEXT_DATA__` 指向 `ea33a8d6175023fe079897eba2dbd00dbaf7121d.pdf`，公开字段 01-22 16:13:02.065Z、该记录修改字段 02-11 08:13:29.919Z；字段不替单个实验单独宣布日期。实际取 [同论坛 02-19 03:20:32Z 的 PDF 回放](https://web.archive.org/web/20250219032032id_/https://openreview.net/pdf?id=GjM61KRiTG)，HTTP 200、1,002,439 B、SHA-256 `a37bf1f46edd33817acc8876944aeeeb0b58501f0f7738160ece4daf7ba2f24e`。PDFKit 读 25 页；早稿 C.3 是完整结果，Tables 6–8 是旧结果明细，没有 LoRA 同设置比较或后来 C.3 的超参表。

[04-09 原榜对应 arXiv 2408.15313v2](https://arxiv.org/html/2408.15313v2#A3.SS3) 相对该早稿及 arXiv v1 新增 LoRA 与超参消融，已在当窗原榜直接证实这是一个 arXiv 重要修订；[较晚正式 ICLR 稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/ad77a15531fbccefa8be5e434b4b7908-Paper-Conference.pdf#page=23)也有该附录，不从日期不明的 camera-ready 倒推早于本窗。只标 arXiv 差额，不给跨渠道首日，不重复评分。

**受影响证据：** C.3 Tables 6–9 在一个 Mistral/既定训练设定下补了 LoRA 的 BFPO/IPO 和几种训练参数敏感性。Table 6 的同 LoRA 配置中两项指标都朝 BFPO 方向变，但作者承认 LoRA 需要额外调参；Table 6 的 selective BFPO Alpaca 写 3.33，而主 Table 1 为 13.33，绝不静默订正或据此判断 LoRA 相对 selective 的胜负。用 Table 7 的安全／帮助度两轴看到取舍，不能从单个 safety 数授通用稳健性、参数化普适性或通过越权行为。额外调参、训练与独立判分均付费。不展开论文的风险样例。**仅报告**：Ch34 的偏好目标与代理验收不变，本窗没有新机制或需修订书稿的因果论断。本条新增证据、边界和仅报告处置待非作者定点核；原 26 项不重审。
