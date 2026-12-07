# 2026-12-02 Daily：来源与日期边界

本次查北京时间 2026-12-01 自然日。相邻窗口只用于识别续发、旧稿和错位日期。

## arXiv

[公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)按 America/New_York。11-30 20:00 EST 的常规批次为北京时间 12-01 09:00，12-01 20:00 EST 批次属于次日报告；[假日安排](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)推迟的那一批属于上一报告。目录日期不是提交日期；以本次实际带有 Tuesday, 1 December 2026 标题的官方 `/new` 分组为锚点，具名样本再核 exact v1 和同 DOI 可发现登记。登记是公告最晚界线索，不是精确首发时点。

实测部分[日期归档入口](https://arxiv.org/catchup/cs.CL/2026-12-01)为空或条目少于当天 `/new`。例如 CL 正式页返回 New 142、Cross 78、Replacement 124，OS 返回 0 / 2 / 1，不采用归档空响应作为零命中。十二类的实际停止位置见 [ML 切片](./ARXIV_ML.md)和[系统切片](./ARXIV_SYSTEMS.md)。宽分组作为定位与有界近邻补检；先由机制与相近表述筛，再核题摘和原件，只计本窗唯一家族。

## 机构与补检

- 用公开查询首批结果点查「December 1, 2026」「2026-12-01」加模型、Agent 运行契约、训练/推理；回到原始公告、精确代码或作者稿。聚合页的抓取时间、更新日和模型卡被置顶都不证明首次披露。不扩查每周来源或已暂停领域。
- [Anthropic Skills 捐赠原文](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)为 10-22；News 栏页眉的日期不是各文章日期。Google 当窗可见技术文章的主题属已暂停领域；不以可读研究卡片代 Google/Meta 全论文日目录。
- Qwen 比较上一日稳定版与 12-01 首个目标 nightly。预览 `v0.29.2-preview.0` 的 UTC 12-01 夜间映射北京时间 12-02，`v0.29.2` 稳定版也在次日。Kimi 只比较本窗有新状态或正确性边界的 canary，与[前一日报告](../../01/README.md)的同家族证据对接。不把跨平台 tag 或可下载文件混成稳定交付。
- StepFun 的 [11-30 Vercel 发行记录](https://vercel.com/changelog/step-5-now-available-on-ai-gateway)和 [12-01 厂商公开公告](https://publish.twitter.com/oembed?url=https%3A%2F%2Fx.com%2FStepFun_ai%2Fstatus%2F2127593712020799889)是不同事件。只采用后者联系当窗证据，不主张第一次可调用。Seed Audio 1.5 的[研究介绍](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)标题页日期 11-30；[火山的计划](https://docs.volcengine.com/docs/doubao-voice/audio1-5marketingplan?lang=zh)另写 12-02 正式上线，不从 12-01 转载推新的技术事件。另点查 TTS 3.0 当前模型目录，未见可改变机制决策的当窗技术报告；供应商列出的风格与标签是接口事实。
