# 2024-02-02 Daily：发现与停止点

来源窗为北京时间 2024-02-01 00:00 至 02-02 00:00（UTC 左闭右开 `[2024-01-31T16:00:00Z, 2024-02-01T16:00:00Z)`）。此文件是作者证据和接手点，不是独立验收。

## 公告原榜

- [arXiv cs/new 影印](https://web.archive.org/web/20240201020529id_/https://arxiv.org/list/cs/new)；同批可读缓存 `/private/tmp/asd240102-boards/20240201-20240201020529.html`，SHA256 `c6f705839d67387da29501fd4b906c0b7c0dae57530fe507c3178961c95a7cf2`。标题与三栏均标 Thu, 1 Feb 24；原始位置 1–290 New、291–332 Cross、333–530 Replace，530 个 ID 去重仍 530。影印时刻不是单篇首次公开时刻。刊出组以原榜为准，版本历史只配合确认哪一版，不用当前最新版反填。
- 按标题/题摘定点筛训练与推理、评价/工具、世界模型、跨模态系统和编译/硬件。首批及可抽查的领域排除见 [CALIBRATION](CALIBRATION.md)。新增 Cross 代表：C301 有并行数值实现贡献，但 [CLAIRE 原题摘](https://arxiv.org/abs/2401.17493v1)的对象是三维配准专用求解器，不是通用模型执行；C311 EnCLAP 读原文纳入；C326 EEG-GPT 以受限脑电下游分类/解释为目标，不据 GPT 题名自动入选，若后续核出可复用传感表示桥接再重查。N27 多头 ICL 线性回归工作有受限理论价值，但原假设与窄分布模拟不足以支持本窗一般模型设计或资源取舍，不外推模型/硬件应配更多 heads。
- N280 RAPTOR 的 [arXiv v1](https://arxiv.org/html/2401.18059v1)刊出事件明确；[ICLR 页面](https://openreview.net/forum?id=GN921JHCRw)是待恢复的早期公开版本线索。对同日 DeepMind 目录也只承认已查到的目录事件；重开条件见日报 §5。

## 修订实查

| 原榜 | 取证版本 | 观察与处置 |
| --- | --- | --- |
| R410 | [v1](https://arxiv.org/html/2309.08958v1) → [v2](https://arxiv.org/html/2309.08958v2) | v2 新增四语人审数据、系统级 agreement；预算和多语 LoRA/FFT 旧设计不重收，重要修订进正文。 |
| R437 | [v1](https://arxiv.org/html/2310.20703v1) → [v2](https://arxiv.org/html/2310.20703v2) | Theorem 1、PPO/GRUE 与少量 SFT 主机制已在 v1。v2 §6.1 显式限制小/中模型及非人类偏好奖励，附录把奖励函数改表列并补说明，不能把 v1 已有的低 reward spread→小期望梯度归本窗，不计重要新证据。 |
| R454 | [v2](https://arxiv.org/html/2312.06353v2) → [v3](https://arxiv.org/html/2312.06353v3) | 有限随机 seed、按 seed 累加、18 KB 不是新机制；v3 加 §4.2.1 图 4 和 F.2 图 10，支持有条件的对照收敛，不产生普适结论，重要修订进正文。 |
| R504 | [v2](https://arxiv.org/html/2401.15443v2) → [v3](https://arxiv.org/html/2401.15443v3) | 两份 HTML 容器哈希不同；抽取的 125 个标题、段落及图表说明相同，未见足以重收的正文信号；不称原 PDF 二进制同一。 |
| R514 | [v1](https://arxiv.org/html/2401.15970v1) → [v2](https://arxiv.org/html/2401.15970v2) | 定点比 §III–IV/附录 B/E–G，差异主要是术语和引用，Bit-width、压缩、LAN/WAN 证据口径仍属原有机制；不以标题“private”或版本号新计，不增加攻防步骤。 |
| R389 | [v1](https://arxiv.org/html/2307.08775v1) → [v2](https://arxiv.org/html/2307.08775v2) | 新增 §5.2、§6.2 及附录 E 的 retriever/规模对照；工具库扩张及小模型路由是旧贡献，重要修订进正文。 |
| R412 | [v2](https://arxiv.org/html/2309.12862v2) → [v3](https://arxiv.org/html/2309.12862v3) | v3 增补 §4.4 单块组件对照和 §4.5 初始化，旧版已有受限写入、balance loss 与 Hopfield；重要修订进正文。 |
| R444 | [v1](https://arxiv.org/html/2311.09048v1) → [v2](https://arxiv.org/html/2311.09048v2) | 旧版已有两层任务与开放问法，v2 增补 one-shot/CoT 人口和 §4.4 人类参照；重要修订进正文。 |
| R452 | [v1](https://arxiv.org/html/2312.00949v1) → [v2](https://arxiv.org/html/2312.00949v2) | 同一 Llama-2-7B LoRA BBO；两版主文表 1 与附录表 4 已分选 validation loss 及下游多题型。v2 明确列出 DROP 的 top-ten 平均差异，未改损失更低不等下游更优的适用条件，也未增加训练机制，不重计。 |
| R458 | [v1](https://arxiv.org/html/2312.12431v1) → [v2](https://arxiv.org/html/2312.12431v2) | 题摘、sequence-aware loss、累积估计差上界及图表比较的正文已在 v1；正文提取几乎全同，v2 的 AAAI 备注不是训练机制或重大证据更正。 |

这些是主题触发的差分，不声称逐个核读 198 个替换正文。后续若有可识别的实质变更、纠错或漏项，按原榜号和精确版本定点重开。

## 官方历史入口

- OpenAI 主 RSS 可读缓存 `/private/tmp/asd-author23-openai-rss.xml`，同一实体 01-31/02-13 相邻；[API Changelog](https://developers.openai.com/api/docs/changelog#february-2024)保留 02-01 实际上线，不复计 [01-25 预告](https://openai.com/index/new-embedding-models-and-api-updates/)。Anthropic 同期可读 [Research 01-31](https://web.archive.org/web/20240131175852id_/https://www.anthropic.com/research) 与 [News 02-02](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)不是完整数据库证明。Meta、Qwen 停于日报 §2 所列的官方日期邻接。
- Google 的 [Bard](https://blog.google/products-and-platforms/products/gemini/google-bard-gemini-pro-image-generation/) 和 [Imagen 2](https://blog.google/innovation-and-ai/products/google-imagen-2/) 梳理同一公开产品队列，不重复评分；原页 JSON-LD 均 `2024-02-01T15:00:00+00:00`。降低合成图溯源对平台内字段的依赖是设计方向，公告里的产品覆盖并未披露足以复验的检出率和地面实测。DeepMind 原件目录与早稿日期另隔离。
- Seed 用同批 `/private/tmp/asd-author23-seed-*` 已返回的公开游标实体，按本日时点重新过滤，提取条目所带可识别 arXiv ID 再同原榜取交集：US 论文 `19+18+10=47`，接口自报 52；CN 论文没有返回实体，US/CN 博客各 2；日期与 ID 两种检索均无本日命中，不把缺失部分计零。没有重新访问混元。
- Moonshot [官方 Blog](https://platform.kimi.com/blog)尾卡 2024-05-29，[平台变更日志](https://platform.kimi.com/docs/changelog)尾段 2024-04、05 段说明 Blog 空间上线，均止于窗后。MiniMax [中文新闻 p9](https://www.minimaxi.com/api/news?page=9&locale=zh)同批缓存 `/private/tmp/asd-author0209-minimax.json`，5 条、`hasMore=false`、最早 `2024-10-23T09:11:47.380Z`。DeepSeek、Zai、ERNIE 的 GitHub 主线 200 空仅证所查三组主线、所给 UTC 窗，不推出整机构无发布。
- OLMo 合作者原页缓存 `/private/tmp/asd-author0202-databricks-olmo.html`：[Databricks](https://www.databricks.com/blog/ai2-olmo-is-here) JSON-LD `datePublished=2024-02-01T15:45:00+0000`，正文声明正在发布且链接 7B 卡与 Ai2 公告。相对于 [Ai2 日期级公告](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580)补上 BJT 窗内证据；HF 创建/commit 时间不作此前仓公开证明。GitHub 软件 v0.2.3 和 [02-01 18:28:55Z 后提交的 arXiv v1](https://arxiv.org/abs/2402.00838v1)分别登记，不借数学/性能主张补模型发布正文。
