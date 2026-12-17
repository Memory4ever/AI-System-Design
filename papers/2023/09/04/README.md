# Daily Research — 2023-09-04

**规范：** V3
**窗口：** 2023-09-03 ～ 2023-09-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T10:54:21+08:00

## 1. 结论

1 个入选家族通过标准审阅和独立复核：百度千帆 09-03 功能发布新增第三方模型导入与托管交付路径，并规定服务删除前须下线、删除后保留部署任务记录。相关设计边界已由 Ch59 和 Ch57 覆盖，未改书。同期 arXiv 日历无本窗常规批次；Meta 09-03 的 RA-CM3 目录条目不是同题正文首发。缺失的历史原件保留定点恢复条件。

## 2. 来源覆盖

窗口为北京时间自然日，UTC `[2023-09-02T16:00Z, 2023-09-03T16:00Z)`。实际查询、停止位置及样本见[来源记录](../_sources/daily-20230904/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,459 条；筛 2023 年 8–9 月，近邻 [08-31](https://openai.com/index/teaching-with-ai/) 与 [09-06](https://openai.com/index/announcing-openai-devday/) 均回到正文，窗口内无条目。 | 已检查 | 结论限于作者发布档；同期 Research 首页无 exact CDX 对象。 |
| SRC-ANTHROPIC | [历史 Research 原件](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research)返回 200，文章日期最晚 08-08；[官方新闻档](https://www.anthropic.com/news?subjects=alignment)近邻为 08-23 和 09-07，本窗无条目。 | 已检查 | 结论限于同期 Research 页面及现存新闻档，不声称站外首发无遗漏。 |
| SRC-GOOGLE-AI | [Google Research 09 月博客](https://research.google/blog/2023/09/)已查至最早 09-06；[DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/)查至 08-31，09-04 近邻为科学领域稿；RLAIF v1 为北京 09-04 arXiv。 | 受阻 | Google Research Publications 未找到 09-03 可定位到日的研究主线切片；Blog 范围不替代 Publications。 |
| SRC-META-AI | [出版目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)跨过 09-03，唯一带该日的记录为 [RA-CM3](https://ai.meta.com/research/publications/retrieval-augmented-multimodal-language-modeling/)；题名、作者和核心摘要与早前正式稿一致。 | 已检查 | Meta PDF 下载未取得；不声称其二进制同版，不把目录日期当新稿。 |
| SRC-QWEN | [Qwen 变更史](https://github.com/QwenLM/Qwen#news)核 08-21 到 09-12 间；Qwen/Qwen-VL Git 默认分支及 7B/7B-Chat、VL/VL-Chat 四个分发主分支按 UTC 窗查，无本窗条目。 | 已检查 | 无已知具名缺件；分支切片不是全组织证明。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 现页没有同期档；[DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)主分支日切片空，具名 Coder 分发仓创建晚于窗。 | 受阻 | 早期站点技术发布档无本窗可读原件，不把已知仓晚建推为机构不适用。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)为后年条目；[官方 GitHub](https://github.com/MoonshotAI) 用 Kimi-K2 具名主分支日切片核对为空；旧 Kimi 根路径本窗附近无 exact CDX 条目。 | 受阻 | 缺 2023-09-03 早期官方可日期化的技术目录或作者正文。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；本次不访问，不换入口。 | 受阻 | 只有用户授权后才恢复；不属于外部缺件或待检索事项。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页和[发布说明](https://docs.z.ai/release-notes/new-released)没有可定位到本窗的刊目；ChatGLM、ChatGLM2 两 Git 主分支及作者工件日切片无当日提交，近邻 README 实为 09-04。 | 受阻 | 需 2023 年 9 月同期智谱 Research 稿件目录或具名的带日技术原件。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)和[论文目录](https://seed.bytedance.com/en/public_papers)的同期 exact CDX 未取得；独立复核用 [2023 目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 加 US 地区头取到 11/12，无下页，已见条目夹窗为 08-28 和 09-09。 | 受阻 | 缺第 12 条身份及覆盖本窗的机构历史原件；不按现团队或仓创建日期排除早期发布。 |
| SRC-BAIDU-ERNIE | [千帆变更史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)核到 2023 年 9 月段末，09-03 功能发布 1 个家族已审阅；ERNIE 主分支窗口为空，[文心一言临窗快照](https://web.archive.org/web/20230904105512id_/https://yiyan.baidu.com/)为产品壳。 | 受阻 | 仅文心独立研究目录未恢复；不阻塞千帆已具名发布的证据判断。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)与[小米官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)核 MiMo 首次推出在 2025-04。 | 不适用 | 仅指清单所列 MiMo 来源，不泛化到小米所有研究。 |
| SRC-MINIMAX | 现行[英](https://www.minimax.io/blog)/[中](https://www.minimax.cn/blog)技术目录、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与 MiniMax-01 仓日切片；[发行人历史里程碑](https://www1.hkexnews.hk/app/sehk/2025/107986/a128500/sehk25122100286_c.pdf#page=2)只到月份。 | 受阻 | 2023 年技术目录未恢复；仅知 09 月有星野产品条目，缺同日技术正文与新机制证据，不作为候选。 |
| SRC-ARXIV | [2023 同期公告规则和假日表](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)适用于清单 12 分类；邻近 CS 榜只核栏头，另复查 2308/2309 登记切片及主线具名 v1。 | 已检查 | 无本窗常规 New/Cross/Replace 批次。无本窗直接公告快照或完整状态日志；不将 DOI 或相邻榜解释为排除特例、跨发、替换的逐分类实证。 |
| 补检：[题名发现索引](https://blog.sahaj.si/papers/) | 09-03 列仅追具体的 YaRN、RLAIF、LCBM，逐件回 arXiv 与 DataCite，不使用索引日期，未扩扫榜。 | 已检查 | 没有用榜单证明覆盖；见 §5 窗外路由。 |

未发现本窗需要触发的会议、协议、工程版本或其他按需来源；不扫每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [百度千帆 09-03 功能发布：外部模型注册与服务生命周期](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88) | 2023-09-03 | 从 BOS 导入受支持的 HF 文本生成模型版本，再部署到私有资源池；同批为删除服务引入下线前置条件并保留部署任务记录。2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59：Registry 与 Artifact Store](../../../../books/part-06-ai-infrastructure/59-model-registry.md#registry-与-artifact-store-的边界)；[Ch57](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane)供交接对照。 |

## 4. 证据与知识整合

### [百度千帆 09-03 功能发布：外部模型注册与服务生命周期](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)

**归属和对照。** 主协调人已完成首批准入校准：一个千帆生命周期家族，5 分，不是最终独立复核。官方变更史 09-03「模型管理／模型服务」分别规定导入和删除；09-13 是新增相关 API 文档，09-19 是[作者教程](https://qianfan.cloud.baidu.com/qianfandev/topic/267319)发布日期，不替代 09-03 功能日期。[此前 V1.0](https://qianfan.cloud.baidu.com/qianfandev/topic/267104)已能统一纳管用户训练／压缩产物，也已有私有资源池；此次增加的是外部权重接入途径。

**注册、部署与运行。** 09-19 教程将范围限定为 Hugging Face Transformers 文本生成模型：用户预先把工件上传 BOS，登记来源 bucket／路径，平台生成模型版本号。导入成功的「就绪」是模型版本状态；创建服务、指定私有资源池和在线测试是后续步骤。兼容条件包括加载类、tokenizer 和单轮续写／多轮对话模式（含模板）。教程警告：开启默认自动批处理时，不兼容批推理的模型可能输出有误。收益是已有外部工件可进入平台部署；代价是对象存储准备、运行时适配和服务侧验证。文档是工作流说明，未给可比的质量、吞吐或资源实验，也不证明任意 HF 模型兼容、版本号绑定不可变字节、生产可复现或私有资源池提供安全隔离保证。

**下线、删除与留痕。** 09-03「模型服务」只证明下线是删除服务的前置条件，以及删除后在模型部署任务中有记录。下线和删除是不同动作；这里的删除对象是服务，不是模型版本、BOS 权重或部署历史。记录是有限的操作留痕，不等于流量已经排空、资源已释放、审计日志完整／不可篡改、已知保留期限或可恢复服务。此约束计入同一家族，不另评分；资源池、兼容参数和删除记录的证据边界见[来源记录](../_sources/daily-20230904/DISCOVERY.md#千帆标准审阅与作者核对)。

**Books：已有覆盖，无写入。** [Ch59 的对象存储边界和行为身份](../../../../books/part-06-ai-infrastructure/59-model-registry.md#identity-必须覆盖模型行为)已区分 URI 与内容身份，并把 tokenizer、模板及运行时合同纳入部署版本；[同章 Promotion](../../../../books/part-06-ai-infrastructure/59-model-registry.md#一次-promotion-的状态转换)已区分资产、环境内发布和实际流量状态，要求删除前核部署引用和保留条件。[Ch57 的平台对象与三平面](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane)已将服务执行、版本化工件、资源分配和观察/审计证据分开，也明确「可读取／获准／实际加载」不能互认。千帆补充的是这组原则的历史厂商实例，没有新的通用约束或反证；不把具体产品动作提升成书中规则，也不增加独立 owner。

其余[排除样本](../_sources/daily-20230904/DISCOVERY.md#代表性不入选样本)维持原判断：RA-CM3 是旧稿目录重收；三项 arXiv 误标归下一来源窗。

## 5. 缺口与下一步

**本窗终态保留项**：不用于正面证据、Books 或无遗漏断言；满足以下条件时定点重开。

- arXiv：同期常规日历及两侧证据均不支持本窗常规批。若出现美东 09-02 12:00～09-03 12:00 的例外公告线索，以带日的 arXiv 状态/邮件头、原始 New/Cross/Replace 列或具名版本公告重开；DOI 切片不替代 Cross/Replace 日期。没有把缺档当全面零命中。
- Google Research Publications、DeepSeek、Moonshot、Z.ai、Seed、百度文心独立研究和 MiniMax 的历史研究目录缺件各见 §2。以覆盖本窗的同期官方目录或具名作者确版正文及日期为恢复材料；现代目录、网站壳、空仓切片不补足档。缺件不进入候选、Books 或覆盖保证。

**窗外，不阻塞本窗**

- YaRN v1、RLAIF v1、LCBM v1 的 arXiv 公开日期从联合证据限定为北京时间 2023-09-04，只向主对话交接该日期线索，不写 09-05 日报。Qwen-VL（09-01）和 ChatGLM2 工件（09-04）也不搬入本窗。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

核唯一入选家族的 09-03 官方变更行、此前 V1.0 范围和 09-19 教程中的兼容参数、自动批处理警告及就绪状态；区分服务下线、删除及留存任务记录，不扩张为底层工件删除或已排空。对读 Ch59 的发布、删除前置条件和 Ch57 三平面，无书稿差额。核 Meta RA-CM3 目录与更早的同题正文，读同期日历与劳工节单独通知，按记录核 YaRN v1 的 DOI 登记上界；RLAIF 等仅作窗外归属线索，不挪入本日。来源覆盖抽核 Seed 的实际末页，补记 11/12 的可见边界；其余机构仅据 §2 原件和限定停止位置验收，不声称恢复所有同期目录。

机器检查：V3 格式和一致性校验通过，不替代独立语义复核。
