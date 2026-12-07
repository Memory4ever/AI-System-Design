# Daily 2026-11-09：本窗来源与筛选依据

窗口仅2026-11-08北京时间自然日；执行2026-11-09，作者`nov09_daily_author`。本次重新读取AGENTS、Research/Report合同、每日来源说明和arXiv主题范围、统一Prompt、ROADMAP及本日LEARNING_STATE停点。不继承历史长队列、不创建Weekly、不写Books/State/REVIEW、不动既有working/index。

使用using-agent-skills约束范围与证据验收；报告格式按仓库合同。写作风格技能已检查，可用工具无个人写作检索接口，未声称取得个人风格样本。原件为本次网页返回`WEB_A`～`I`（保留实际URL、行和查询）及CLI有界提取；`.txt`/部分JSON是明确的字段/列表提取，不冒充完整原始HTML。

## 每日来源：实际入口与停止位置

| 来源 | 本次执行范围与原件 | 结果与界限 |
| --- | --- | --- |
| SRC-OPENAI | Research→Index，WEB_A/B/E；实际9卡Nov06→Oct26，Load more前停止 | 无确认Nov08卡；最上BioBasicsBench为Nov06，不重审旧发布 |
| SRC-ANTHROPIC | Research Most recent首Nov06科学/Agent memory→Nov05→Nov04→Nov02→Oct27，WEB_A/B；定点News全文列表提取`anthropic-news.txt` | 所见无Nov08。搜索“Nov08科学合作”误把Newsroom当前日期当卡日期；官卡实际Oct28、科学合作范围暂缓，不计本窗N/事件；不需追全文 |
| SRC-GOOGLE-AI | DeepMind Publications页1/9首Oct27；News页1/19，November Omni1.2/cheminformatics两卡；GoogleBlog页1/136首Nov05→Oct05（WEB_A/B/D）。Omni官页本次提取Nov05，Science卡范围外。Pubs默认页1–15/11658、778页，年序含2027/2026，`google-pubs-range.txt`/`google-pubs-slice.txt`及WEB_A/B/F | DM/Blog所见无当窗项；Pubs新增/年序不能推出首次公开日，Nov08相关发布片未恢复。WEB_F精确日期+主题站点补检未给出确定原始当窗事件，隔离Pubs日片、不记零或全覆盖；不扫778页 |
| SRC-META-AI | Research网页零可读行后，CLI实读官方`https://ai.meta.com/results/?page=1&content_types%5B0%5D=publication`，`meta-pubs.txt`：24卡首Nov04 GSLM2、Oct20 retrieval、Oct19 on-device、Oct14科学条目，再2019等历史混排，有Next；WEB_F日期/主题官方站限定补检 | 本日实际恢复当前可解析列表，而非照抄旧失败。但默认混排并不能穷尽Nov08，精确发布片仍未知；不逐页扩全机构历史 |
| SRC-QWEN | qwenlm当前明确迁新qwen.ai（WEB_C）；本次请求公开站点article retrieval，`type=qwen_ai&language=en-US`，`qwen-dates.json`：success、data只含articles、40条完整id/title/extra.date | 40条最大Sep20，无Nov08日期；只授当前返回集合，不宣全渠道。首次直接保留content输出被截断，已以完整有界日期字段替换并删除无效临时提取，未拿截断内容证明零 |
| SRC-DEEPSEEK | 主页→Research/News（WEB_C/D/E），动态首Sep10、研究索引首Jun24，各可见段向旧停止 | 无当窗相关卡；未遍历旧报告 |
| SRC-MOONSHOT | Blog26条最新2025Nov07（WEB_C）；官方org updated排序per_page100实返43库，`moonshot-repos.txt`，仅kimi-code Nov08 push线索。定点默认main本窗commits为空（`kimi-commits.json`），当前SHAeb2035f/committerNov06、首10 release最新发布Nov06（`kimi-main-summary.json`/`kimi-releases.json`） | push不等公开新研究；没有新默认分支commit/release线索，不把旧patch/body全变待审，也不宣所有branch历史已查全。TCSExam/Vendor push为Nov07，不重读昨日技术层 |
| SRC-TENCENT-HUNYUAN | 本次未发请求、未换浏览器/API | 既有CUA平台明确Stop限制未解除；Research“全部”的Nov08片未检，不是零。不判断Hunyuan材料本身违规；需原平台解除限制或合法授权官方导出才重开 |
| SRC-ZAI | Research全部/时间排序首15卡Aug26→2025Dec09，查看更多前停止（WEB_C）；官方release notes首Aug26（WEB_F/H、`undated-card-dates.txt`） | 当前所见无Nov08；不用超时/空壳代替检查 |
| SRC-BYTEDANCE-SEED | Publications Newest→oldest页1/13、1–20/247，首Oct25即越过窗口（WEB_C）；Research Blog featured另定点官方原页SeedRealtime Aug05（WEB_D/E/F、`undated-card-dates.txt`） | 无确认Nov08；不扫旧13页、不收Science |
| SRC-BAIDU-ERNIE | Blog→Research All，featured Nov05，其后16卡May09及以前，View more前停止（WEB_C/D/E） | 可见无当窗；“No articles found”同时是空态模板，未当零结果 |
| SRC-XIAOMI-MIMO | 首页8Paper/15Blog（WEB_C/D）；无日期的相关最新卡本次精确原页日期（WEB_H）：tool-repetition Sep27、V2.6 Sep22、Code Jun10、Inference May30、UltraSpeed Jun08 | 所见无Nov08；新材料研发为范围暂缓。未用昨日Jun09等旧提取替代本次原页Jun08，也不扩旧方法稿 |
| SRC-MINIMAX | 英Research14卡（WEB_C），中Research15卡（WEB_F/H及`undated-card-dates.txt`），最新Oct22/Oct19；Agent→Code techblog首Nov05→Sep19可见日组（WEB_C） | 所见无Nov08；中英同家族去重，不展开旧文章 |
| SRC-ARXIV | WEB_E官方availability规则173/183–187；12分类recent本次只提日期头与show范围，`arxiv-cs.*.txt`均最新Fri6Nov | Nov08 BJT对应美国周六/周日日间，无常规公告；周日20:00 EST是Nov09 BJT09:00，绝非本窗。未把今日/周末提交或旧列表搬入本日，未跑月级DataCite或全分类题摘队列 |

arXiv主线主题为模型/表示/Transformer/MoE/优化，训练/后训练/并行通信，推理/KV/kernel/编译调度，多模态生成/world model/VLA，评价可靠性及Agent/tool/RAG/memory/协作。窗口无常规公告段，不把当前旧50条逐项关闭；12分类为CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA。没有会议发布或协议变化批次触发，不扫每周组。

## 有界补检、准入校准与去重

WEB_F记录本日精确日期和主线术语查询、GooglePubs/Meta官方站限定搜索；搜索仅发现/恢复身份，不能替代官方日期。第三方日汇编不能直接成为本日候选池；仅恢复与主线、纠错或安全有具体关系的原始命中。root本次另作同类日期查询，精确原件判读见本日REVIEW，不声称遍历第三方每日汇编全部内容。

- P1，vLLM PR66190默认main采纳事件。旧image-based视频估算→processor视频限制与dummy一致化，区分admission不足和已准入但profile峰值不足→修正当前Omni路径的兼容/容量决策。2+2+1=5，Durability仅版本实现价值，不把成熟预算原则重算新增长期知识。首次PR/实质commit公开在Nov07 BJT；API `merged_at=2026-11-08T05:36:26Z`，merge SHA `73d0083d282081e5fe8236338f36f03c19d34a01`，本窗只记默认main采纳，不移论文或方法首发。root已实际校准这个artifact事件与分数；范围限必要correctness域。
- N1，TwIL-8B，root实际读官方[model card](https://huggingface.co/webAI-Official/TwIL-8B) How built/Limitations/protocol：SFT→GRPO/DAPO、按domain length reference奖励，未给新的算法、成立条件或匹配消融，模型/variant/harness/LCB版本并非一个可直接归因对照。明确贡献前排除、不评分、不采用排行榜数值。此处是日期补检命中的一项具体N，不宣已证明Nov08首次公开；日期不影响处置，不无限追history。
- 窗外J：root精确读Xinference4.2.0 API `published_at=2026-11-07T13:07:47Z`（BJT Nov07），不因Nov08汇编改日；Inkling2Small原页Nov05、Bridgewater Tinker原页Jun30，均不评分、不补旧日、不重方法。搜索命中ACLAACL conference Nov08 schedule不是正文公开日，无会议扫描触发。
- KVGuard2611.06138与ACCA2611.05632：WEB_H仅索引找身份，随后本次官方abs（WEB_I）各仅v1，无撤回/重要修订信号；官方[cs.CR recent](https://arxiv.org/list/cs.CR/recent?show=2000)的Thu5Nov日期段实际列出两精确ID（`arxiv-specific-dates.txt`）。两者已有Nov05官方公告而非Nov08新事件，停止、不读全方法或回补旧日报。首次尝试月页提取无日头，保`arxiv-target-list.txt`作路线失败，不以空提取授零，已用recent精确恢复。
- 第三方Rosetta日汇编web不可达/CLI返回Vercel checkpoint（WEB_G、`rosetta-links.txt`），没有重试绕过；经独立公开索引仅恢复上述两个具名身份。汇编本身不是必到原始来源，不以其失败宣布必要论文缺失，也不把其余未知条目伪称已审。

## P1必要证据与Books处置

原始[PR66190](https://github.com/vllm-project/vllm/pull/66190) core151–188/validation及API meta、4commit日期和[精确文件diff](./vllm-pr-files.json)已读，未浏览全部vLLM releases/PR或追66017的方法全文。

实现核到`Qwen2_5OmniThinkerProcessingInfo`新增processor kwargs合并、视频size/resize路径，`get_max_video_tokens`按seq_len计admission，按实际video temporal patch和tokens-per-step生成profile dummy；尺寸hint使用与processor同一resize策略，`do_resize=False`保实际尺寸。Qwen3-Omni继承该实现并改为各自kwargs类。只读实际采用域，不扩到共享Qwen2-VL所有问题。

测试diff把预算到达max_model_len、真实processor产生的视频embeds不越预算、dummy填满预算及不同hint尺寸匹配、image budget不变分开断言。它支持“本patch针对两个不同契约失配”这一静态判断；作者所报测试通过和A10运行仍是作者证据，本地未运行、未下载模型、未GPU复现。平台检查页面状态也不是独立复现。

作者评价限Qwen2.5-Omni-3B、NVIDIA A10 23GB、合成random-pixel视频、image0/video1/audio0、max_num_batched_tokens8192/default gpu_memory_utilization、同wheel只换一个模型文件；precision、并发/batch、输出长度和serving SLO为Not Disclosed。24k案例是错拒绝，32k案例是profile低估导致encoder OOM，不能混为同一入场错误。增大encoder预留会挤占KV容量，较短视频可用受支持hint收窄，不能由served推出普遍吞吐提升/语义质量/所有设备安全。image路径未改；Qwen3/Clef无hint profile并未宣称普遍改变，Clef部分no-resize原有限制和共享VL后续问题仍留在边界内。

Books：仅报告。实际定位`INFER-VLLM` Ch50的request/KV/worker state contract、实现版本与dispatch/profile边界，但不声称该章已逐项覆盖此Omni patch。新命题是精确默认主干采纳事实、当前实现合同和模型修订，证据没有新增一种需长期独立保留的预算机制或已确认长期缺口；不为版本补丁强造gap。无Books写入、无待POST。最终独立证据/处置由root写REVIEW后验收，不由作者自签。
