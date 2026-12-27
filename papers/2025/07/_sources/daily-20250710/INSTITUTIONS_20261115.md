# 本日机构来源实际入口与停止范围

窗口仅2025-07-09 BJT。辅助检索没有命中不代表原站零事件；正文/日期必要原件缺失与未做工作分开。

## 2026-11-15恢复后实际检查

- 四式辅助搜索：`site:openai.com/research/ "July" "2025" "9"`、`site:ai.meta.com "Jul 9, 2025" research`、`site:qwenlm.github.io "July 2025" July 9`、`site:deepseek.com "2025/07/09" OR "2025-07-09"`。仅OpenAI返回大量非目标日期使用研究/模型旧文章，未发现本窗确定新机制；其他三式未返回结果。查询首页不作为全站覆盖断言，继续原始目录。
- Qwen实际打开[page2](https://qwenlm.github.io/page/2/)，完整五条标题/日期从2025-07-22 Qwen3-Coder、06-27 Qwen-TTS、06-26 VLo、06-05 Embedding到04-29 Qwen3；与首页07-24等相接，目标07-09被07-22/06-27界定，该博客列表无当日条目。只据实际博客slice，不声称所有HF更新已审。
- Anthropic实际完整读[Advancing Claude for Education](https://www.anthropic.com/news/advancing-claude-for-education)，官方Jul9：Canvas LTI、Wiley/Panopto预制MCP集成、教育机构和课程。核心未披露新执行机制、协议正确性或隐私评价，既有接口的场景接入不是长期技术增量，N不评分。不沿引用扩扫MCP历史。
- Google Research实际读[MedGemma July9官方核心](https://research.google/blog/medgemma-our-most-capable-open-models-for-health-ai-development/)：27B多模态医疗与MedSigLIP用医疗数据适配既有Gemma/SigLIP，指标为领域医疗检索/识别/报告，当前未指向本项目通用机制差额，范围先于声望/分数，N；不将单GPU/报价派生的1/10费作可比系统证据，也不深入临床Methods。
- DeepSeek当前首页实际可读，研究链接只有V4.1/V4/V3.2/V3.1/R1/V3/更多；首页非历史目录，不据此零命中。待历史slice有限恢复。

### 已补原始历史切片

- OpenAI web工具不能读XML后，实际取官方[news RSS](https://openai.com/news/rss.xml)，原件`openai-news-rss.xml`。结构解析1387个item，最早2015-12-11；只读取07-07～10日标题日期作为边界，只有07-08教师合作，07-09无item。该feed窗口已处理，不将1387说成逐篇研究或所有渠道绝无遗漏。
- DeepSeek实际读[官方change log](https://api-docs.deepseek.com/updates/)目标切片，2025-08-21 V3.1紧邻05-28 R1-0528，无07-09条目；只读目标前后，不审其他日期机制。
- Moonshot实际读[博客目录](https://platform.kimi.com/blog)目标切片，07-11 KimiK2紧邻05-06长思考API、03-03Muon/02-19MoBA，无07-09；不把07-11后发拿来本日补候选。
- ERNIE旧blog入口现在转新站，实际取[Research目录](https://ernie.baidu.com/research/)原件`ernie-research.html`，正文目标两侧08-14FastDeploy2.0/06-30ERNIE4.5，中间无07-09；GitHub Recent updates也从09月到06月。原件能恢复本目标slice，不因旧URL改版整体归不可用。
- Xiaomi实际读[首页Paper列表](https://mimo.xiaomi.com/)目标相邻09-19Audio/06-04VL/05-12MiMo与官方[MiMo仓库Updates](https://github.com/XiaomiMiMo/MiMo)仅05-30更新；未发现07-09具名发布。首页Blog有More，不能凭首屏保证其所有旧博客完整；保此具体历史blog限制，不重审旧模型Methods。
- MiniMax实际读[英文](https://www.minimax.io/blog)与[中文目录](https://www.minimax.cn/blog)，英文止2025-10-27，中文在10-27与01-15间无当日条目；又定点打开官方M1仓库确认是既有系列而不是新日期证据。此目录slice已处理，GitHub当前README本身不证明所有中间artifact无变化。
- Google Research实际读[2025-07月blog标题目录](https://research.google/blog/2025/07/)中07-10 Graphfoundation/07-09MedGemma/07-02声定位相接；唯一07-09已按领域core排除。DeepMind publications `?page=2`当前响应仍为最新目录（268条总数、首屏2026），不能当目标历史第二页已经翻到；辅助精确日查询无命中，不签全DeepMind历史出版零事件。
- Meta Research当前入口无可读行，独立research.facebook.com publications目标date请求也不可访问，两个精确日期辅助查询均无命中。只能隔离其历史目录恢复缺口，不作零论文或无遗漏断言；可接受替代为目标日官方可读目录/原发布。
- Anthropic当前Research有209条/SeeMore，只首屏2026不作为历史扫描完成。辅助exact日找到Education及LLNL采用公告，Education已完整读core，LLNL为采用/机构合作、未给模型机制，不因名为research operations进入候选。未将其他日期研究复扫为Methods。

### Seed目录目标切片已实际恢复

实际原件[`seed-public-papers.html`](../daily-20250709/seed-papers.html)含公开`window._ROUTER_DATA`但仅18条最新记录、has_more=true/total247；`?page=10`未改变返回，不声称翻页成功。按原站公开runtime（[`seed-directory-runtime.js`](../../../08/_sources/daily-20250804/SEED_MAIN.js)）确认GET接口`/api/get_article_list_v2`、article_type1论文/2博客、publish_year/page_token/count/order_desc及论文`x-tt-locale: US`头。首次无locale请求只返回total94/has_more、没有正文list，未作零命中。补用原站同一接口与locale，论文offset40实际返回May17至Mar22，offset20返回Jun20至May20，offset0返回Dec15至Jun26；只读目标两侧，07-10信息论CoT紧邻07-04遥操、06-27Hessian，07-09无条目。博客offset0返回Dec24至Jun25，07-14紧邻06-28无07-09。每页原JSON保next token/has_more/total94或45，不将跳到较早页的探路当全列表读完，也不扩旧论文Methods；目标被实际两侧界定，所约定目录slice已处理。

## 本次恢复前已观察的动态目录限制

- Hunyuan首查官方research，再实际浏览器选“全部”，页面同时出现“暂无已发布文章/敬请期待”与“网络连接失败”，因此不能把空列表算历史零论文。浏览器首次连接超时有限重试一次成功，但历史目录未恢复；需要独立官方发布的目标日条目或可读历史目录，未完成替代入口尚属待办。
- Zai首查research读取超时；浏览器网络访问获自动审查拒绝（连接egress timeout），不绕过该限制或代理同一受限原件。若无独立官方历史发布，隔离该具体目录缺口，不能签‘无遗漏’。其他机构尚未完成的实际入口继续处理，不批量改外部hold。

### 替代入口有限恢复后的具体停止（06:36后）

- Hunyuan另实际打开清单给出的[T1官方仓库](https://github.com/Tencent/llm.hunyuan.T1)及原README（`hunyuan-t1-readme-current.md`）。全文是T1/Preview与3月TurboS关系的既有技术说明，未有07-09 news切片。GitHub org当前首10/96与精确日辅助检索都未恢复历史目录，当前README不是全系列发布账。本日隔离的是research“全部”历史条目未取回，接受目标日官方可读目录/公告原件后只重开该子流；不是零论文，也不把已有T1技术再送本窗Methods。
- Zai另实际打开清单的独立[release notes](https://docs.z.ai/release-notes/new-released)，原件`zai-release-notes-current.html`，最早止2025-09-30，不能覆盖07-09。GitHub org当前首10/53及精确日检索不能补其research历史片。仅该历史子流隔离，接受可读官方当日目录/独立发布后重开；没有绕过受限zhipuai来源，也不凭当前release页宣布无遗漏。
- Anthropic LLNL具名条目经两次精确搜索（首式空，扩大机构全名式返回原件）恢复[官方全文](https://www.anthropic.com/news/lawrence-livermore-national-laboratory-expands-claude-for-enterprise-to-empower-scientists-and)，原件`anthropic-llnl-current.html`。实际全文是Enterprise部署约10k人员与SSO/log/RBAC等应用说明，未给模型/训练/执行新机制或可比系统评价；current文明确Jul11后补信息，不将后补细节回填为Jul9技术首发。N，无日期/Methods追加；当前Research首屏2026仍不证明完整历史目录覆盖。
