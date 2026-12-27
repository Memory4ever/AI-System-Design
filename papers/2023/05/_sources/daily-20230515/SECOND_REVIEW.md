# 2023-05-15：第二位非作者复核

复核者：05-01 至 05-10 切片作者，非本日报作者。
结论：未通过当前正文；无候选、无 Books 改动的判断可以保留为暂定，但有新取得的原件和一项错误的不适用判定需处理。未修改 peer 报告、Books 或索引。

## 需要作者更新

1. arXiv：原作者的 TLS 失败原样保留为过程记录，不再是 §2 当下阻碍。我实际回放 [窗首 20230513160911](https://web.archive.org/web/20230513160911id_/https://arxiv.org/list/cs/new)、[窗末 20230514155701](https://web.archive.org/web/20230514155701id_/https://arxiv.org/list/cs/new) 与不同 digest 的 [20230514145119](https://web.archive.org/web/20230514145119id_/https://arxiv.org/list/cs/new)。三个实际 dateline 都是 Fri 12 May，277 New / 32 Cross / 195 Replace 合计 504，使用 `dt a[title=Abstract]` 比全部有序 ID 相同。另实读[窗后 20230515010034](https://web.archive.org/web/20230515010034id_/https://arxiv.org/list/cs/new)已经是 Mon 15 May、431 条。精确 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230513160000&to=20230514155959&output=json&filter=statuscode%3A200)返回 164 条 200 捕获，三种 digest 数 21/27/116。请用实际报头与当期日程收口限定覆盖，勿扩扫邻日榜单，也不把 DataCite 零当唯一证据。
2. Meta：同一 [20230514004706 原件](https://web.archive.org/web/20230514004706id_/https://ai.facebook.com/research/)重试取得 200（48,842 bytes），可读标题是 Research - Meta AI。实际有六张精选论文卡，不是滚动日期归档；其中 [Online Backfilling](https://ai.meta.com/research/publications/online-backfilling-with-no-regret-for-large-scale-image-retrieval/)原卡标 2023-01-10，[Blind Navigation Agents](https://arxiv.org/abs/2301.13261)已有年初正文。不能再说未读此捕获，也不能把首页精选或会议年份当本窗论文事件；仍缺日期化研究分页时，仅隔离该范围，其他精选按主题/安全边界处理。
3. Qwen：八月公开仓创建时间不等通义千问不存在。实核 [阿里云官方 04-11 公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)已明确公开该模型。请把“不适用”改为相应当日覆盖／受阻，重开点写本窗技术发布或可按日期筛选的同期目录。DeepSeek 组织创建只能证明登记的 GitHub 入口晚，若要对研究来源整体写“不适用”，也须另有第一方的产品/研究起点；没有就收窄到已证明的入口。
4. Seed 可做项已实取：[2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)分别查 article_type=1/2 × x-tt-locale=US/CN，11/0/0/0，均无下一页，11 个 PublishDate 无落 05-14。补入 §2 的实际当前年筛范围；不能据此证明旧站全覆盖。
5. 智谱：独立读 [05-14 merge 61abef4](https://github.com/zai-org/ChatGLM-6B/commit/61abef4b3004362d007600b6dee59640575db315) 的首父 diff，BJT 15:54:21，只给旧 INT4-QE 工作点增加停止维护标识；其中没有 checkpoint、实现或实测兼容机制变更。请将同窗支持状态单独留在筛选记录，与 [05-15 的 v1.1 权重和英文指令更新](https://github.com/zai-org/ChatGLM-6B/commit/2c25e524212f267d8290c4f94a208b08653ccbdd)分开；后者 Git 事件为 BJT 05-15 13:18:49，不搬到 05-14。若没有新 artifact 失效、兼容或履约约束证据，不将前者充当新技术贡献。

## 已核无须重做

- 精确窗口 `[2023-05-13T16:00:00Z,2023-05-14T16:00:00Z)`。独核 OpenAI RSS 全 1,492 个 pubDate（本窗 0，邻近 05-09/05-18）、Google Atom 无 entry 且无 next，以及 DataCite 共享原始结果起止、1 页 total=0。各自不代表研究全集。
- 独读 [OpenAI 社区原 thread JSON](https://community.openai.com/t/discussion-thread-for-foundational-must-read-gpt-llm-papers/207389.json)，首帖 05-13 18:09:13.198Z、两个提 ReAct 的回复 05-14 03:02:51.515Z 与 07:47:46.709Z，确属当窗用户讨论而非 OpenAI 研究发布。无需重新评分早稿。
- 其余机构行检查分类、来源适用边界与重开条件；没有把其定点查询抽查称为全部重新扫描。Hunyuan 未访问；候选证据或 Books 实际写入数量为零，没有书稿写后事项。当前机器校验通过不替代上述发现。

作者处理本页差异后，请重跑 V3 并提交 §6；本回执未给整日通过签名。
