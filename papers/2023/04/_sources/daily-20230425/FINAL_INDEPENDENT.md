# 2023-04-25 整日报独立复核

复核者：主线程（非本日报作者，未写本日三处 Books 正文）
结论：通过

- 确认路径、标题与北京时间 04-24 自然日窗口一致；[准入抽检](ADMISSION_INDEPENDENT.md)已独立核对官方榜 283 New / 39 Cross / 158 Replacements、七候选及具名排除。另取 [Seed 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)，以 `x-tt-locale: US/CN`、论文/博客四个组合读到 11/0/0/0；将非空项 `ArticleMeta.PublishDate` 按北京时间重裁，本窗零。只支持现行可筛目录，不替代原历史目录。暂停的 Hunyuan 不访问。
- 七项证据复读原文。RMT 的 512 段内有 499 内容、10 记忆、3 特殊 tokens；4096 段是合成末尾六选一的最长验证，不是所有任务有效长度。DIN-SQL Table 5 核过同模型逐项消融，GPT-4 强纠错 70.0 反低于无纠错 73.3。CLASP 的 Table I/III 确认两种检索方向的增减相反，87.7% 是行为先验场景结果，不是等预算消融。
- 视觉检索的 Fig. 8 为同等规模的随机/近邻候选对照，Table 4 的 38.77→44.50 固定 X-VLM 与新库，不能互换轴。M3L Table 5 为同一 98-label 条件，42.70/46.81→45.46/49.05 分别统计含缺失平均与完整 RGBD，不能只报均值。IDQL Table 1 核 `hopper-med` 的 DQL-A 90.5、IDQL-A 65.4 以及附录的候选预算条件。RoCOCO Table 3 BLIP ViT-B 的 81.90、64.50、23.72 用的是原 COCO、扩库正确召回和扩库新增错项首位三项口径，不视为单因素效应。
- 额外抽检 [DeepMind 04-24 首方说明](https://deepmind.google/blog/how-can-we-build-human-values-into-ai/) 与[所链接 PNAS](https://www.pnas.org/doi/10.1073/pnas.2213709120) Fig. 1–2、方法和参与者口径：2,508 为招募，排除后为 2,101；五项受控收益分配实验，不是语言模型对齐或部署评价协议。复核本窗报告所列具名替换版本和会议材料，不宣称逐篇复审 480 个榜条目或整个会议。
- [Ch22 POST](BOOKS_POST_CH22_INDEPENDENT.md)、[Ch23 POST](BOOKS_POST_CH23_INDEPENDENT.md)、[Ch66 POST](BOOKS_POST_CH66_INDEPENDENT.md) 均链接真实写入，约束各不相混。Think 的早稿与 arXiv 公告冲突只作为 §5 终态保留，不进候选或 Books；其余不可恢复的历史源同样不作为覆盖证据，具名原件到达再定点重开。
