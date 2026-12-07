# 07-06 日报遗漏补查 — 2026-11-13

仅补2026-07-05北京时间自然日；旧小时窗、原候选日期/评分和整个旧§4保留。旧0候选不代替本轮覆盖，旧13机构“不适用”理由不继承。root为本日唯一作者，独立复核只在同目录REVIEW_20261113.md维护。07-05的受限浏览器会话不恢复、不绕行；本日是下一独立任务，不接前日普通工作。

## 已取得的来源原件与停止

- OpenAI：[官方RSS](https://openai.com/news/rss.xml)本轮HTTP200、1,385 items；只按pubDate换算北京所属日期，Jul03～Jul07邻界元数据实际仅Jul07两项（MUFG、Australian Payments Plus，原字段均Jul07T00:00GMT）。Jul05没有RSS事件，不由搜索首页证明零。整体feed不是1,385篇本日待审论文，不逐项读正文。
- Qwen：[旧站迁移](https://qwenlm.github.io/)后公开[retrieval接口](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)成功返回40条，完整检查标题、extra.date及datePublished，无Jul05。最近两侧为AgentWorld（extra Jun23、正文Jun22）与Image3.0（extra Jul21、正文Jul16）；两种旧日口径不迁入本窗。数组不按日期排序，没有在首条旧数据停止；data仅articles，无next cursor/total，范围限实际暴露集合。
- Z.ai：[Research](https://www.zhipuai.cn/zh/research)倒序首15条覆盖Aug26、Aug14、Jun16及更早，已越过Jul05；Load more只接2025-12之后的更早条目。当前目录无本窗条目，不把机构后来入注册表称作历史来源不存在。
- Seed：[Publications](https://seed.bytedance.com/en/public_papers)页1共1–20/247，按Newest→oldest；Jul06 EdgeBench、Jul01 MSQA之间无Jul05，首屏已到May26，故不翻更早12页。Blog日期与实际入口的恢复仍在核，不据论文表替代Blog。
- ERNIE：[技术博客](https://ernie.baidu.com/blog/zh/)完整当前Latest Updates，Nov11/Nov09/Nov05后为May09、Apr30、Apr15，没有Jul05。范围仅当前公开索引，不作全渠道历史无遗漏断言。
- MiniMax：[英文Blog](https://www.minimax.io/blog)当前整页在Jul31 H3与Jun09 MaxProof之间没有Jul05；中文与Agent技术博客的历史切片另行核，不由英文目录替代。
- Anthropic Research、Google Research Blog、DeepMind News与Meta Research均已实际打开。尚未取得Anthropic/Google的目标历史分页；Meta原入口仅壳，无可读正文。它们仍是待恢复的具体来源层，不把当前首页当历史零命中，不展开全年正文队列。
- 定点补检：官方域名加Jul05/2026-07-05的OpenAI/Anthropic/DeepMind/Meta、DeepSeek/Moonshot/Seed/MiniMax、Z.ai/ERNIE/MiMo/Qwen查询，未找到精确落窗研究；部分返回窗外或日期无关结果。搜索只作线索，不能取代原始来源或支持无遗漏。

## arXiv日期边界

[官方availability](https://info.arxiv.org/help/availability.html)的常规公告为美东Sunday～Thursday晚间；北京时间Jul05是周日，常规Saturday美东不公告，Sunday晚间须到北京Jul06才可能公开。因此本窗没有按常规日程安排的批次，不是拿Jul03假日或旧canonical空表代替实际证据。

本轮合法[DataCite登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-07-04T16%3A00%3A00Z%20TO%202026-07-05T15%3A59%3A59Z%5D&page%5Bsize%5D=100)原件：`client-id=arxiv.content`；`registered:[2026-07-04T16:00:00Z TO 2026-07-05T15:59:59Z]`；`meta={total:0,totalPages:0,page:1}`、`data=[]`。这是对应北京Jul05登记切片，不证明所有公开正文为零，不使用created替代公告。

正确[CL七月列表](https://arxiv.org/list/cs.CL/2026-07?show=2000)已实际打开，显示1,833身份、单页全量；仅作有界原始导航，不把整月1,833条转为本日逐项队列，也不以只有月份的ID代替公告日。本窗暂未发现须逐篇核v1/registered组合的精确新家族。

同次补检实际限定`site:arxiv.org "2026" "July 5"`，三组主题为①language model/Transformer/MoE/optimization，②inference/serving/GPU/kernel/compiler，③multimodal/world model/vision language action/Agent/retrieval；三查询均无搜索结果，仅授此次有限线索补检，不用搜索零替代官方日程与登记原件，不据此宣称全学科或全部早正文召回。无搜索分页可继续；没有把整类/整月列表转为逐项队列。

## 其余入口恢复与停止（同次运行，补充前述中间状态）

- **Google：** DeepMind News真实分页为[page2](https://deepmind.google/blog/page/2/)与[page3](https://deepmind.google/blog/page/3/)，不是被忽略的`?page=N`。page2八条July新闻分别为Jul30两项、Jul29、Jul22、Jul21两项、Jul16、Jul14，逐项只核JSON-LD/datePublished；page3已到June/May，无Jul05。Google Research Blog官网JS实际以URLSearchParams设置page；[page3](https://research.google/blog/?page=3)为Aug31→Jul22，[page4](https://research.google/blog/?page=4)为Jul15/Jul09/Jul07→Jun30及更早，无Jul05。固定头条Nov11不当作分页结果。DeepMind [selected publications](https://deepmind.google/research/publications/)实际日期在Jul06与Jul02间无Jul05；这是精选目录，不代表全部Google论文。[Google Pubs](https://research.google/pubs/)虽可读，却只有年份/venue，无法恢复Jul05公开日切片；隔离此具体目录缺口，不展开11,673篇。
- **Anthropic：** Research实际可读但当前列表主要Nov→Sep；RSC显示`hasNextPage:true`，不能由首屏没有Jul05授零。初次实际HTML的33个公开Next.js资源均HTTP403；独立reader随后发现当前资源恢复HTTP200，故只重开分页层，不保留已可解除的外部缺口。实际`2i81wvylzg-te.js`中模块792145的V返回`/listing/${kind}/${segment}`，eQ追加页号后GET JSON；合法[page2](https://www.anthropic.com/listing/research/default/2)24posts，Sep09→May27，Jul09/08/06 Global Workspace→Jun26间无Jul05；[page3](https://www.anthropic.com/listing/research/default/3)24posts May25→Mar13，已越窗停止。页内`publishedOn`保留原日期口径，`_updatedAt`不是新公开日。没有获取可选graphs或窗外正文；初次误加`/api`前缀404已纠正，不作为剩余缺口。
- **Meta：** Research实际仅壳；独立可读[Blog页1](https://ai.meta.com/blog/)具有Jul27/Jul21/Jul09/Jul07→Jun29及更早条目，[页2](https://ai.meta.com/blog/?page=2)内容已到Mar27/Mar11及2025，全部实际条目未见Jul05。列表存在置顶/非严格全局排序，结论仅限这两页暴露集合；Research历史全文目录仍隔离，不以Blog取代整个FAIR。
- **DeepSeek：** [Updates](https://api-docs.deepseek.com/updates/)完整日期索引为Oct17、Sep10、Aug21、Aug13、Jul31后直至Apr24及2025，无Jul05。正文中的将来弃用日期不是发布事件。
- **Moonshot：** Platform Blog当前26条均为2025-11及更早；[官方kimi-cli release页](https://api.github.com/repos/MoonshotAI/kimi-cli/releases?per_page=100)实际100条覆盖2026-09-22→2025-10-24，published_at在Jul04～Jul06无条目，已越窗不翻更旧页。这只授此Blog与公开release集合，不扩扫全部org普通PR。
- **Seed Blog：** Research实际Blog日期Aug05、Jul31、Jul20、Jul07后越过本窗；首条未在目录标日期的[Seedream5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)实际正文明确Date=2026-11-09，故不留虚假未决。本窗无新条目，不用Jul06论文/Jul07Blog合并假造Jul05事件。
- **MiniMax：** [中文Blog](https://www.minimaxi.com/blog)与英文实际目录均Jul31→Jun09夹过Jul05；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)当前公开最早Sep19、最新Nov05，没有恢复Jul05的旧目录。旧Agent片段保留为外部缺口，不把当前列表最早日期冒充站点成立日期。
- **MiMo：** 当前Paper八条最新MOPD Jun29，均早于Jul05。主页实际脚本路由`4752.452e255d.js`共16英文Blog入口，先查metadata/核心日期，不读无关Methods：code-long-horizon Jun10、tilert Jun08（Jun23是促销期限）、inference May30、tool-call-repetition Sep27；material-research明确是暂缓AIforScience应用，非候选。其他wrapper须沿实际iframe恢复显示日期，后续结果见下；无日期的导航壳不伪造公开日期。
- **Hunyuan：** 不重试07-05记录的受限浏览器会话，不改浏览器/API绕行。限制原话与最后确认URL见原停点；不能据此断言Hunyuan材料本身违规，也不能授本日零发布。解除精确平台限制/合法继续条件明确，或提供合法取得的有日期官方列表后，只重开该来源片段。

MiMo实际官方正文日期已核：[ASR](https://mimo.xiaomi.com/mimo-v2-5-asr/)与[2.5 TTS](https://mimo.xiaomi.com/mimo-v2-5-tts/)仅标April2026，整月均在窗外；[2.5](https://mimo.xiaomi.com/mimo-v2-5/)Apr22、[2.5 Pro](https://mimo.xiaomi.com/mimo-v2-5-pro/)Apr27、[2 Pro](https://mimo.xiaomi.com/mimo-v2-pro/)/[Omni](https://mimo.xiaomi.com/mimo-v2-omni/)/[2 TTS](https://mimo.xiaomi.com/mimo-v2-tts/)均Mar18、[2 Flash](https://mimo.xiaomi.com/mimo-v2-flash/)Dec16,2025。[HSS](https://mimo.xiaomi.com/blog/mimo-v2-flash-hss)/[Safety](https://mimo.xiaomi.com/blog/mimo-v2-flash-safety)正文首日期均Dec22,2025；路由metadata另有Dec19/18，均窗外，不将差异伪装为确定的首公开日。`blog1`只有无日期壳、无可辨识新研究身份，不能由此授零；该入口保留为MiMo未恢复历史部分，需有身份与日期的官方正文后定点重开。wrapper内演示视频不是论文日期依据，未将其加入审阅队列。

## Moonshot具名覆盖修正

完成后发现CLI release集合不能替代来源清单的模型研究org入口，仅补这一具体层。实际[MoonshotAI org](https://api.github.com/orgs/MoonshotAI/repos?per_page=100&page=1)返回43repo、不足100无后页；定点[Kimi-K2.5 master](https://raw.githubusercontent.com/MoonshotAI/Kimi-K2.5/master/README.md)与[Attention-Residuals master](https://raw.githubusercontent.com/MoonshotAI/Attention-Residuals/master/README.md)均无完整日期News，[FlashKDA master](https://raw.githubusercontent.com/MoonshotAI/FlashKDA/master/README.md)只标2026-04-22。reader发现org的moonshotai.github.io官方主页跳向[moonshot.cn](https://www.moonshot.cn/)，其“最新研究→查看更多”实际链接到[kimi.com/blog](https://www.kimi.com/blog/)。作者随后实际读回20张有日期研究卡：Oct24、Jul16 K3/PerceptionBench→Apr20 K2.6及更旧到2024-Jun26，Jul05无项，页面未见分页/Load more。因这是尚可执行且已成功的原始目录恢复，不再把模型研究整体列外部缺失；只授实际入口范围，不追43repo全部提交史或窗外Methods，不授全渠道无遗漏。0候选/评分/Books与原窗/旧§4不变。

## 来源停止与候选冻结

2026-11-13本轮已结束可执行的有界扫描；当前暴露集合中没有已确认Jul05落窗并通过贡献准入的新增家族，新增候选冻结为0、评分0、Books改动0，原有候选也是0。没有候选级Methods/Books遗漏，也不为制造整合强造缺口。GooglePubs日级、Meta Research、Hunyuan平台限制、MiMo无日期壳、MiniMax旧Agent目录分别隔离，不授其Coverage/Evidence通过、全渠道零发布或无遗漏。独立R3 DAY/R4实际FINAL有效；Moonshot具名覆盖修正实际保存为2026-11-13T10:39:10+08:00，同一reader只补受影响层与保存态R5，不重其他有效来源。
