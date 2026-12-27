# 2026-11-06 中国机构切片

窗口：北京时间 2026-11-05 自然日。实际检查：2026-11-06 09:10～09:40 +0800。执行者：nov06_org_china。只写本切片和 `china-*` 原件，不写 Report、Books 或 State。启动重读 AGENTS、研究合同、Report 合同、统一 Prompt、每日来源及 ROADMAP；未扫描周级来源或旧日报材料。

## 本窗结论及准入校准

两项拟入选家族：ERNIE 5.5 Flash Base 的发布技术正文，以及 BYOB Table Protocol v0.1 的 Nov05 技术博客事件；一项同日明确排除：Why You Should Be in AI。两 K / 代表 N 已由 root 独立校准。ERNIE 原拟 8 分被纠正为 **2+2+2=6，标准审阅**：组件数量和模型规模不能推高 Design Delta/System Reach；BYOB **2+2+2=6，标准审阅**。不因要做 Books、安全术语或发布标签默认深入。

两项已读官方完整核心、关键评价/示例与限制；标准必要内容见下。未运行模型、代码或测试，无生产保证，Books 判断由日报作者按实际长期差异接续。

## 来源覆盖与实际停止点

| 来源 | 实际入口、范围和停止依据 | 结果与限制 |
| --- | --- | --- |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research) 首查得到 SPA。实际抓取本日部署 `index-Dr8C0KDG.js` → `/blog` 组件 `index-BfGtJd3Q.js` → `index-MnB2Tsbl.js`，确认 All=`renderType:0`、默认 pageSize=1000、中文 header 为 **`accept-language: zh`**，baseURL=`https://api.hunyuan.tencent.com`。POST `/api/blog/publicList`，body `{"pageNum":1,"pageSize":1000,"renderType":0}`，得到 `code:0,totalNum:13,list.length:13`，全部 `lang:zh`。本日完整响应为 `china-hunyuan-zh-all-api.json`；config `hyResearch.enable/enEnable=true`。13条 displayPublishTime 日期逐项核过，最新 Hy4 为 Nov04、次新 Hyra2 为 Nov02，无 Nov05。 | 约定中文 All 目录已实际检查，0 当窗条目；不是全机构论文/版本史无遗漏。Hyra 科学应用不重新引入。起初错用网页主机 `/api/` 的404原件保留为 `china-hunyuan-zh-all.json`，不充有效覆盖。HTTP/API已取实际目录，不依赖不可用 IAB，也未申请 Chrome。 |
| SRC-ZAI | [中文 Research](https://www.zhipuai.cn/zh/research) SSR 真实15卡片，默认降序，Aug26 GLM5.3Flash → Dec09 2025 GLM-ASR-Nano；`blogsItems`/`nextPage:2,hasMore:true` 和本日页面 JS 确认 load-more 参数为 `?page=`。当前首降序页已穿过窗口，故停第1页，不遍历旧史。补 [release notes](https://docs.z.ai/release-notes/new-released) 最新2026-10-10。 | 已检查本窗当前目录和发布说明，0 当窗；未把 hasMore=true 说成读完全史。原件 [`china-zai-research.html`](../../../../2025/11/_sources/daily-20251103/repair-zai1.raw)、[`china-zai.js`](../../../../2025/10/_sources/daily-20251008/zai_page_bundle.js)、`china-zai-release.raw`。 |
| SRC-BYTEDANCE-SEED | 首查 [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers)。本日 bundle `main.e95b5962.js` 明确 Publication=1、Blog=2，接口 `/api/get_article_list_v2`，locale header `x-tt-locale: US`。论文：`article_type=1&count=20&order_desc=true&page_token=0&publish_year=2026`；博客：`article_type=2&count=20&order_desc=true&page_token=0`。首降序页实际论文18条（total87,next20,has_more=true），Oct25→May26；博客15条（total96,next20,has_more=true），Oct14招聘→Feb12。日期既有置顶也有普通项，页内实际日期降序且已整体窗前，停 token20 前，不追旧页。 | 已检查两目录及其实际API当前首降序页，0 Nov05。`china-seed-paper-en.json`、`china-seed-blog-type2.json`。误试 article_type=0 的空响应、未带locale的无条目响应也保留，**不拿这些响应证明零**。已排除科学应用标题，不把宽目录变全题摘队列。 |
| SRC-BAIDU-ERNIE | 首查清单旧地址 `/blog/zh/`，HTTP重定向至现官网主页；页面 Latest Updates 给出 Nov05 ERNIE5.5FlashBase，随后May09。进入 [Research](https://ernie.baidu.com/research/) 与 [精确技术发布正文](https://ernie.baidu.com/release/ernie-5-5-flash-base/)，正文同标 Product updates / November5。 | 1 K，标准完成（限定命题）。原件 [`china-ernie-blog.html`](../../../07/_sources/daily-20260705/SUP_ERNIE_20261106.raw)、`china-ernie-research.raw`、`china-ernie-release.raw`。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) 当前HTML完整展示8篇paper，最新 MOPD Jun29；Blog静态首页组件当前15条（本日home chunk：`8557.024cf795.js`），more只隐藏显示，不是服务端分页；本日router `4752.452e255d.js`提供路线/部分frontmatter日期。第一条 [Tool-Call Repetition](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition) 正文和frontmatter均Sep27，明确描述 MiMoV2.6 发布后的复读问题，故其所指V2.6模型发布不晚于该文。模型release路线 `/mimo-v2-6` HTTP仅shell，未用shell判无正文；不需要为已被Sep27上界排除的同一模型发布日期遍历历史。 | 当前首页Paper/Blog相关切片未发现Nov05。原件 [`china-mimo.html`](../../../../2025/08/02/_sources/mimo.html)、[`china-mimo-router.js`](../../../08/_sources/daily-20260801/mimo-4752.js)、`china-mimo-home.js`、`china-mimo-home-components.js`、[`china-mimo-newest.html`](../../../10/_sources/daily-20261030/MIMO_TOOL_REPEAT.raw)、[`china-mimo-v26.html`](../daily-20261110/mimo-v26.html)。不声称未标日期的全站所有产品事件均已逐篇定日，也不作全机构无遗漏保证；New Materials R&D按暂缓范围排除。 |
| SRC-MINIMAX | [英文Blog](https://www.minimax.io/blog)14条、[中文Blog](https://www.minimaxi.com/blog)15条均由HTTP SSR实际提取；列表非完全日期排序，已读两列表全部标题/日期，最大日期Oct22（不是仅用第一卡Oct19判停）。[Agent TechBlog](https://agent.minimax.io/docs/techblog)当前完整日期分组，Nov05两篇，其后Oct29；两篇均进入官方MD核心。 | Nov05 1 K / 1 N。`china-minimax-blog.html`、`china-minimaxi-blog.html`、`china-minimax-agent.html`、`china-byob.raw`、`china-why-ai.raw`。无旧页/全PR扫描。 |

以上“0 当窗”只适用于列明实际目录和范围，不是全网无相关研究声明。辅助 GitHub 不是全 PR 队列；本次只为 BYOB 具名候选取 SPEC/元数据，不扩扫组织所有库。

## K1 — ERNIE 5.5 Flash Base

事件日期：官方发布正文明确 **2026-11-05**。准入链：长上下文必须在 token 细粒度访问、KV驻留与 Attention 计算中分配预算 → 原文给出大量128×压缩 HCA 与少数 MLA-DSA 保留token级候选的混合方案，并直接比较同近似KV预算的 HCA+CSA；同时以多router和复用末层ECHO给出路由/辅助目标的替代设计 → 可改变“每层做中等压缩稀疏化”或“未来token预测必须独立辅助模块”的选择。只采用这一具体替代关系，不把mHC/Tokenizer等现成组件重新当原创贡献。

精确材料：官方博客本次抓取版；[HF card](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/028544b2ffceea189b2d8768ed2b9d09b06f2343/README.md) 与 [config](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/028544b2ffceea189b2d8768ed2b9d09b06f2343/config.json) 均pin到 **028544b2ffceea189b2d8768ed2b9d09b06f2343**。API lastModified=Nov05，不能以lastModified代公开时间；公开时间仍来自正文。pin副本与初取main字节相等。原件 `china-ernie-hf-meta.json`、`china-ernie-hf-card-pinned.md`、`china-ernie-hf-config-pinned.json`。

- §2.1：43 backbone层中37 HCA/6 MLA；HCA每128 token压一条并保近期未压窗口，MLA仍保存token级访问但用DSA indexer top-k控制core attention。config前43项及index_topk=2048/sliding_window=128可核公开配置，**不把config末尾额外draft项计成第44个backbone层**。HCA头512维、MLA qk/v 256维是按层成本分配宽度，不是“所有历史精确信息都保留”。HCA+MLA优于近似KV预算HCA+CSA是作者的预训练对照陈述；未给表格/消融数值、训练预算和误差，故只保作者发现与可检验替代假设，不写普遍优越。
- §2.2：多个独立初始化sigmoid router共同选择专家，意在缓解单router打分与专家真实效用相关性弱、top-k屏蔽梯度造成的自强化错误。作者称专家数/FLOPs/通信量不变；512 routed top10+1 shared、4096→2048 latent dispatch/combine有公开配置支持。未给多router数量、直接效用测量定义或量化消融，不能从最终模型榜单归因出收益大小。
- §2.5：ECHO复用backbone末层，使未来token目标直接训练相同参数；单额外token训练后可多步draft是作者陈述。公开config `mtp_shared_last_layer:true,num_nextn_predict_layers:1`支持已披露形状，不证明自研实现运行或acceptance率。无逐步draft长度、接受率表、端到端TTFT/TPOT成本，**不写推理加速倍数**。
- §3.2：分布式Muon把dense同步并入同rank节点间MoE collective、优化器状态做跨节点均衡分片；其目的分别是大消息带宽与避免热点内存/恢复成本。保留设计说明，不把“数千GPU”变成公开吞吐benchmark。FlashMask4的SM90/SM100、2-CTA与tensor-memory rotation已有核心说明；“175%/74%”只为作者选定大head kernel上界、完整shape/precision/run协议未披露，本切片不采用该数字作通用收益。
- §4：作者将四个公开base checkpoints置于相同harness/prompts/few-shot与free-form judge，对比 DeepSeekV4FlashBase、Hy3previewBase、MiMoV2.5Base。各家预训练数据/预算仍不同；最终表不能隔离HCA、多router或ECHO。长上下文非全胜：HELMET-Rerank 56.2低于DeepSeek60.0，InfiniteBench46.5低于48.0，因此不写“压缩无损”或全面优越。训练33.5T、context128K，1M是微调/推理支持，不能冒称1M预训练或本轮实测。

采用边界：标准审阅完成，适合报告保留上述具体替代机制及归因限制；没有必要外部缺失阻止这一级结论。不因消融未公开就取消准入，也不为未拟采用的性能强主张造gap。可能owner为 MODEL-LONG-CONTEXT、MODEL-MOE、INFER-SPECULATIVE-DECODING、TRAIN-DISTRIBUTED-TRAINING；这只是路由，不等于Books已有覆盖或必须改书。

## K2 — BYOB Table Protocol v0.1

事件日期：官方TechBlog完整目录将 [From Personal Agent to Agent Team](https://agent.minimax.io/docs/techblog/byob-agent-table) 归 **2026-11-05**。这是本窗技术博客事件，不声称协议全球首次公开：repo created_at=Nov03、最新commit=Nov04仅证明对象时间/提交时间，不能证明当时已公开，也不能据此迁移Nov05博客事件。若作者已有同家族有效审阅，则按确切事件/新增说明去重，不能重复计家族。

准入链：单平台host所有bot时，跨owner私有记忆和凭据容易混成一个执行权限域 → BYOB把table收窄为ledger/席位/拓扑/floor，实际effects交资源owner批准并由owner-side执行，receipt后还要独立verify → 改变多owner协作中的状态、批准和完成判断。**2+2+2=6，标准**，不是新安全保证。

证据：已读官方MD全部核心、failure modes、真实演示与roadmap，及 [SPEC v0.1](https://github.com/MiniMax-AI/mcode-agent-table/blob/f230386ba0e405f2470d4f42863df3a5c0399297/SPEC.md) 的相关§1–10/12。pin **f230386ba0e405f2470d4f42863df3a5c0399297**；`china-byob-spec-pinned.md` 与先取main字节一致。只读spec，不声称61 tests已跑。

- 单一TableCore writer为append-only JSONL分配seq；replay恢复table状态。SSE只wake-up，漏事件后以projection cursor追读；不是exactly-once效果执行协议。
- floor只约束say/pass/proposal/decision；termination closes discussion，但approval/status/receipt/verify仍可接入。**table_closed不等task_verified**，这是本次最具体的状态边界。任务 `awaiting_approval→approved→running→reported→verified`；executor不得自verify，watchdog可stalled，不把“bot说做完了”算验证。
- owner Ed25519签join/approval，签入的capability card规定资源/动作。SPEC§4/9明确auto_approve来自**owner签名card**；博客示例表配置也有auto_approve，不能把这解释为table creator可为别人授权。采用spec的明确权责边界，未核代码是否全部执行。
- v0.1一proposal内effects仅一个owner（E_MIXED_OWNERS），不是多owner事务/共识提交；ordinary messages用seat token而非全部签名。A2A bridge、federation、多owner approvals仍在roadmap。披露规则为seat-side规则，不能保证恶意bot不泄漏；“table被prompt injection也只能propose”属于作者设计意图，不是经过攻击评估的安全结论，host及owner-side执行的信任假设仍需保留。
- projection stable prefix +按seq tail+refs设计用于cache友好，但prefix hit-rate尚未测优。演示3个MCode0.6.5/MiniMaxM3 seats、6模型调用、48,381 tokens、25ledger entries、deterministic checker；签approval由runner持owner key代点，非真正多真人独立批准。每turn仅128 cached tokens。无对照、多seed或跨厂商独立bot实证，不能写效率提升/跨厂商互通已证。

采用边界：标准完成，可留报告说明权责和任务完成机制；不采用性能/安全强保证。不把下一步未实现的功能写成产品能力。可能owner AGENT-MULTI-AGENT/AGENT-WORKFLOW/AGENT-CONTEXT，协议边界在AGENT-MCP，仅供作者比较既有论点；不构造Books gap。

## 明确排除项

[Why You Should Be in AI, and How to Do It](https://agent.minimax.io/docs/techblog/why-be-in-ai)，同目录Nov05；完整核心见 `china-why-ai.raw`。内容是好奇心、交付证据、假设/对照/A-B和职业动机的观点文章，自己也明确科学方法并不新；未给新执行机制、可比研究或修正模型/系统设计判断的证据。故贡献前 N，不评分，不因有Agent/Evaluation词汇或机构权威入选。root抽核全文同意。

## 交接与缺口

普通来源工作已完成。本切片没有仍待执行的必要正文/日期恢复；外部服务IAB不可用未妨碍已取得的官方HTTP/API目录。MiMo未标日期的全站产品事件、各站未列出的全机构论文不在本切片正面覆盖保证内。两K的强性能归因/生产安全/跨厂商兼容结论未获支持，而不是将这些非必要强主张列成阻塞。

报告作者接续：按两项6分标准证据保最小范围；Books如无独特长期差异可仅报告或具体已有覆盖，不应为进入Books默认加深。未stage/commit/push，其他dirty/index保留。
