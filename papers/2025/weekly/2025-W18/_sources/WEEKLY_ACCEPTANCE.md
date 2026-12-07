# 2025-W18 周报独立复核

复核者：`/root/week_acceptance`
结论：通过

北京时间 2026-12-02 核对 [本周报告](../README.md)及实际书稿。我未撰写周报、候选证据或书稿。通过范围为本周实际恢复的来源、50 个候选处置和六项 Books 写入。§5 所列外部材料按各自重开条件保留。

## 窗口与来源

- 周窗为北京时间 04-27～05-03。亲查 04-28、04-29、04-30 三份 Daily 路径均无正文，对应缺段为 04-27～04-29。04-30～05-03 逐日复用 05-01 至 05-04 报告的单日补充窗及其复核结果。重数 §3 表行是 70、46、70、0，按精确 arXiv ID 或原始 URL 并合并 OpenAI 同事故的初报、复盘，得 186 行、185 个机械身份，本周候选与这些键无重叠。复读 OpenAI 原 RSS 时区及作者日期，初报页面显示 04-29，RSS 归北京时间 04-30。旧稿正文 hash 与 `2040758` 的 blob `c993b348bc0c0788e0c76495162915791d79337d` 相等。[Daily 复用与同事故证据](./DAILY_REUSE.md) · [日级补查](./DAILY_DELTA.md)
- 对照来源表的 14 个每日、29 个每周、7 个按需与 4 个表外入口。核对每日原件、机构日期卡与分页停止、工程发布和包上传日期之间的边界。表外按触发项定点，其中 NAACL 只核具名长文、卷公告及 Phonemes，ICPC 只核具名预印本及该会议信息。目录缺段按各源的实际入口和重开条件记录。Hunyuan 沿既有全源 Stop，Physical Intelligence 本次所采用的是普通公开主页与其直接公开导航恢复的日期段。工程条目以发布、具名修复和 artifact 各自为界，旧 tag 或后来的代码均限各自角色。[机构实际停止位置](./WEEKLY_ORG.md) · [工程实际停止位置](./WEEKLY_PROJECTS.md)
- 重新解析第一批原件的 Advanced 四页，返回 67、3、20、1 条且各页到结尾。重算第二批 12 类月索引的实际行数与分页声明，各类一致，目标切片跨分类去重为 844。用随档保存的历史页面核对 04-28／29 日组和部分替换保存范围。844 是检索元数据交集。04-27 异常公告和其余缺失历史分页仍按具名原始日告或等价快照重开。[查询与分类实际停止点](./ARXIV_DELTA.md) · [四组查询原件](./ARXIV_PRIMARY_01.json.gz) · [分类与日公告原件](./ARXIV_DISCOVERY_02.json.gz)

## 候选、排除及精确版本

- 逐项对账 §3 与 §4 的 50 个精确链接和对应独立证据。本周 38 个为 arXiv 身份，原件的版本、事件或覆盖理由均能沿记录追到。复用不变的分批独立判断，回读本周正文实际限定。26 项深入、24 项标准，37 项已有覆盖、7 项仅报告、6 项整合。需要 Books owner 的 43 个条目对应 ROADMAP 的具体章节。Fast-Slow、TLoRA、TD-EVAL、长文本幻觉探测、Max-Affine 已将公式或图表反证与主张边界写回，并按已做的定点审阅标深审。[首批、机构及书稿复核](./ARXIV_ADMISSION_REVIEW.md) · [Qwen3 与 Prime](./INDEPENDENT_QWEN_PRIME.md) · [六个工程家族](./PROJECT_INDEPENDENT_REVIEW.md) · [04-29 证据](./INDEPENDENT_APR29_EVIDENCE.md) · [第二批证据](./INDEPENDENT_ARXIV_BATCH02.md) · [第二批其余证据](./INDEPENDENT_ARXIV_BATCH02_REMAINDER.md)
- 明确排除抽查 15 个身份。每日与机构 4 个（Anthropic 使用观测、Meta LlamaCon API 预览、Ai2 Atlantes、Olmo 2 1B），覆盖样本归因、发布重复、专用场景、已公开训练机制。工程 5 个（Transformers Llama Guard 预览、vLLM v0.8.4、SGLang v0.4.5、SGLang post3、PyTorch v2.7.0），覆盖同族配套、窗口前后和 release 口径。arXiv 6 个（PowerSensor3、AGILE、SORT3D、VLM 3D detection 综述、PRIME 伦理测试、Auto-SLURP），覆盖通用测量、领域运行环境、专项定位、综述与 benchmark 扩展。按源和主题抽查，其余明显范围外标题、机构全部历史条目与未返回目录仅沿已记录范围。SORT3D 的同一 GPT-4o 对照显示 caption 对 3D grounding 的作用，单房间导航只有定性实例，未证新的闭环执行机制。FedE4RAG 另按安全信号精读 v1 §IV 与 §VI。其五客户端测试可观察检索效用。威胁假定为被动、协议忠实且已认证通信，主动偏离、串谋与额外隐私保证超出证据。[日级排除](./DAILY_DELTA.md) · [周级机构排除](./WEEKLY_ORG.md#代表性排除与日期纠错) · [工程排除](./PROJECT_INDEPENDENT_REVIEW.md#排除与范围) · [论文补检与停止点](./ARXIV_DELTA.md)
- 复核重要修订、纠错和安全限制。UQLM 的几何平均指数确有更正，修订等具名公告；BrowseComp-ZH 的 289 题、方法和原对照一致，v2 增两种 Qwen3 模式各一行，证据只说明新增模型评测。BadMoE v2 有 04-30 精确公开列示，精确 v1/v2 两个 ABS 的摘要长不同，但各自 URL 返回的全部 HTML `article` 仅归一版本及提交日期后 361,954 字符完全一致。可采用的防御证据无新增正文差额，v1 首次公告仍待定。LlamaFirewall 04-29 官方发布与摘要限架构，现可读 PDF 的文件日期归北京时间 05-06。Llama Guard 4 主要模型发布与 Transformers 次日 artifact 同属一族。Anthropic 的事件报告只支持防守职责的具名案例；Leaderboard Illusion 对比平台回应后采用模拟可能性，真实平台因果和份额仍悬置。[修订停止点](./ARXIV_DELTA.md#分类补检的具名差额及最终停止点) · [UQLM 复核](./INDEPENDENT_APR29_EVIDENCE.md#uqlm-v2-日期恢复) · [机构材料与反侧复核](./ARXIV_ADMISSION_REVIEW.md#w18-正文定点独立复核)
- 具名早稿逐项读回。Meta 04-25 的 ReasonIR 作者说明已明确描述该训练和生成机制，Meta PDF 与 arXiv v1 的 §4–5 关键设计和结果一致。Phonemes 窗前 v2 与当期 NAACL 的 IPA／Romanization、All-ICL §6/Table 10 关键控制一致。ICPC 同题作者稿的匿名预览在北京时间 04-25 已可见，确认公开文件 ID、文件名和同尺寸；同 ID 当前 PDF 的题目、作者和主要训练内容相符。归档二进制未返回，历史字节等同性仍不明。FineQ、PARD、DriVerse、EMPG、ARTIST 的日期或同版对照缺口逐项保留，并核对旧稿其它 5 月 5～7 日论文的窗外线索和相应证据限制。[具名早稿与旧稿对照](./DAILY_DELTA.md) · [ICPC 历史原件](./ICPC_19444_PREPRINT_DATE.json) · [具名日期](./ARXIV_DELTA.md)

## VideoHallu 冻结数据回读

[作者发布日志](https://wuxiyang1996.github.io/)与[提交原件](./VIDEOHALLU_DATASET_COMMITS.json)支持 05-02 artifact。用标准 HTTP Range GET 读[精确提交的 CSV](https://huggingface.co/datasets/IntelligenceLab/VideoHallu/resolve/e41764e8681f58d95a6bcb98f70cb5be45e3c0df/data.csv)，按 262,144 字节依次取到文件末尾，核对五份响应均为 206 且 Content-Range 起止连续。得到 1,057,768 字节，SHA-256 `b2bd63115d27256901e638e4b8e81827bc0d59bd4a6c545ba28663771cfdad50`。按标准 CSV 解析得到 3,233 条 QA、549 个唯一视频路径、13 个 `Model` 值，`annotator` 非空 1,629 条。文件无实验划分或训练样本字段。分别计数分类列，`Categorization-1` 的 Alignment、Physics、Spatial-temporal consistency、Common sense reasoning 各 1,687／782／653／111，`Categorization-2` 有 13 个标签。两列的计数不能按名称前缀直接归并。当前[精确提交树](https://huggingface.co/api/datasets/IntelligenceLab/VideoHallu/tree/e41764e8681f58d95a6bcb98f70cb5be45e3c0df?recursive=true&expand=false)共 862 个 MP4，549 个 CSV 路径均可按完整仓库相对路径的后缀匹配。后来的论文只作为具名设计解释及未来窗口线索，首表只支持所测问答、文件和字段。

## Books 写后验收

逐项看了范围内实际 diff、相邻论证及精确来源。Softpick 保留负项占分母、全负行零读出和 passkey 反侧，[Ch14](../../../../../books/part-02-model/14-self-attention.md#softmax-分配权重value-完成读取)通过。SwiftMoE 保留逻辑 optimizer owner／当前归约／下一步消费映射的先后和规划费用，[Ch39](../../../../../books/part-04-training-system/39-zero.md)通过。Ch55 的 Semi-PD 只采用相同 TP/PP 内预定切换并保留 DeepSeek-V3 MATH-500 P90 TTFT 反退；EcoServe 只采用已有请求 KV 保留原实例与错相位准入，并保留短输入和余量过期反侧，[Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)两处通过。Ray 的两份 CPU bundle、初始单 worker 回归只支持暂缓回收，[Ch63](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md)通过。Leaderboard Illusion 的四模型模拟及开发候选选择预算用于审查比较图，无关于真实平台的新增归因，[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)通过。Ch14、Ch66 的其他现有改动未计入本周。Ch55 与 Ch66 既有 index 对象仍为 `7fe9a639c03ff96681f6812660dfb0c9eb6c482d`、`bb7182b5e83dcb002377ca47dc4de6175721fa2c`。

独立回执覆盖周报候选、来源缺口及书稿实际变化。V3 周报结构校验、42 项窗口回归测试、Markdown 链接目标和工作树及既有索引的 `git diff --check` 已通过。
