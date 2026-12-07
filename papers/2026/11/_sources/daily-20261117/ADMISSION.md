# Nov17首批准入校准

作者 nov17_fresh；窗口2026-11-16北京时间自然日。原件本日RAW/REQUEST；仅daily来源。此处为拟判断，不替代root独立校准。

## 拟入选

1. **Qwen4-Max: Your New Teammate Has Arrived**，官方 `https://qwen.ai/blog?id=qwen4-max`，本日RAW_qwenarticles，`data.articles` 41条中的UUID `6343e379-cf85-4bc9-b13c-98350d483a75`。完整核心Pre-training已读：2.4T backbone/71B active，另328B N-gram embedding；每个QSA对应三个GDN层，micro-block indexer选择上下文；四并行residual branches经动态读写门；第二层context lookup。准入链：显式attention历史与固定状态不能等同 → 官方披露这两种状态按3:1混合并叠加独立局部lookup/残差分支 → 需要区分总容量、活动计算与序列历史成本，不能将1M窗口归因于参数量。拟2+2+2=6，标准审阅；安全段仅在实际采用安全主张时局部处理，不用“发布”标签升级全部。发布日期extra.date Nov16T10+08及官方集团Nov16公告；嵌入旧Hugo meta为Aug3与extra冲突，必须明示，不能认Aug3为本事件首公开。Nov11 preview为不同事件，不自动重复。性能数字无受控消融，不拟作为组件因果证据。完整原文含领域demo，但AI for Science段不纳入。
2. **AI Reviews Are Biased Towards the Appendix**，2611.17811v1，完整题摘见RAW_appendix：2000篇ACL/EMNLP/COLM/ICLR，GPT/Claude约50%或更多weakness源于附录，人类8.4%；API/CLI/web均观察到；LLM细节批评不一定关乎核心。准入链：自动审阅容易把更多技术细节等同更好的核心评估 → 对批评来源位置的跨入口测量揭示附录依赖 → evaluator需核对批评相关性，不能用批评数代质量。拟2+1+2=5，标准审阅；不预采用“AI导致人类偏移”的因果结论。日期按本日原件unique v1 Nov13 06:47:34UTC+公告规则+arxiv.content findable registered Nov16T04:16:23Z限定Nov16，非提交日归属。
3. **Updating our coordinated vulnerability disclosure policy timelines**，官方Nov16，RAW_anthropic_cvd核心全读。准入链：传统90日缓冲依赖独立重发现低概率 → 因AI发现/修复加快，实际将高/critical disclosure 90→30日，其他45日，并改无人响应升级与patch后技术公开期限 → AI漏洞工作流的报告、human-review与维护者响应边界必须分开。拟2+2+2=6，因实际安全披露合同改变而深入受影响内容，非因安全标签。2027Jan1起报告生效，存量保留原期限；active exploitation七日不变；spec/RFC/critical infra可协商；未经human review的AI finding（如OSS Scanner）不适用。本次不声称重发现率实测或30日是普遍最优。

## 代表性前置排除

- OpenAI Nov16 **Broadening access to AI for scientists**：目录完整标题明确科研访问扩大，不因机构/模型关键词准入；需核心确认是否仅科学资源政策（尚待读，不冒已关闭）。
- Google DeepMind November目录 weather datasets / AlphaGenome2 / agentic cheminformatics：标题明确科学领域应用，ROADMAP明确暂缓；不为排日期阅读全文、不评分。
- 所有旧月份研究目录条目仅用于导航，不视作本窗候选，也不逐项制造负面贡献队列。

## 当前普通待办

首批准入root独立校准；arXiv本窗相关主题/标题补检；其余daily来源停止范围实际核验；候选证据审阅和Books判断。Meta/Google Pubs未有日级目录、Hunyuan平台Stop不能绕行，是精确来源限制，不代替普通待办。
