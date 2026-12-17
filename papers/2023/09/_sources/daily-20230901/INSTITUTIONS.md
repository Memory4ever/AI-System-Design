# 2023-08-31 BJT：机构来源核查

按每日来源顺序。日期级按发布方所标日期记录，不推造跨时区时分。机构目录页只支持已核范围，不等于恢复同日的所有稿件；未查到某项与入口历史不适用分开。

| 来源 | 证据与停点 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 当前入口不是 2023 日档；以 08-28～09-02 官方域主线查漏，打开 [Teaching with AI](https://openai.com/index/teaching-with-ai/)（08-31）核心使用指南、案例和检测局限，以及 [ChatGPT Enterprise](https://openai.com/index/introducing-chatgpt-enterprise/)（08-28）。前者没有新模型/评估协议/对照证据，作产品使用指南排除；后者窗外。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [System Cards](https://www.anthropic.com/system-cards)，按 08-29～09-02 [同期 /index CDX](raw/wayback-anthropic.com-index-cdx.json) 恢复所列事件。抓取日期不是发文日：[Claude 2 同期回放](raw/anthropic-claude2-20230831104012.html) 抓于当窗，正文仍标 07-11；[Instant 1.2](https://www.anthropic.com/news/releasing-claude-instant-1-2) 08-09、[Frontier threats red teaming](https://www.anthropic.com/news/frontier-threats-red-teaming-for-ai-safety) 07-26、[Claude Pro](https://www.anthropic.com/news/claude-pro) 09-07 均窗外。安全条目只核日期与高层议题，不提操作细节。同期 [/research CDX](raw/wayback-anthropic.com-research-cdx.json) 无可用 200 索引；不将索引无新记录作同日全量结论。 |
| SRC-GOOGLE-AI | [Google Research 2023-08 归档第 1 页](https://research.google/blog/2023/08/) 含 08-31 顶部到 08-15，实际当日命中 [WeatherBench 2](https://research.google/blog/weatherbench-2-a-benchmark-for-the-next-generation-of-data-driven-weather-models/)，领域天气预测评测，按 ROADMAP 暂缓。另核 [DeepMind 博客临近日页](https://deepmind.google/blog/page/10/) 和[论文目录第 9 页](https://deepmind.google/research/publications/page/9/)，其中当日两条是量子科学生成/计算（范围外）与 [RoboTAP](https://deepmind.google/research/publications/38759/)。后者和 2308.15975 v1 是同一材料，非两个独立候选。 |
| SRC-META-AI | [官方发布](https://ai.meta.com/blog/dinov2-facet-computer-vision-fairness-evaluation/) 与 [FAIR 论文页](https://ai.meta.com/research/publications/facet-fairness-in-computer-vision-evaluation-benchmark/) 皆标 08-31。DINOv2 [确版许可提交](https://github.com/facebookresearch/dinov2/commit/81b2b6419385a321287de91e00282ef7cbd26f94)（[官方补丁](raw/dinov2-license-81b2b64.patch) 的 Date 为 08-31 14:41:52 +0200）修改 LICENSE、MODEL_CARD、README 和代码头，明确覆盖代码和模型，从 CC-BY-NC 转 Apache-2.0；[同日公开提交组](https://github.com/facebookresearch/dinov2/commits/) 另有语义分割和单目深度头，不是新 backbone 或新训练效果。这不把许可推及 FACET 数据：发布页单列研究评估用途限制。FACET 把冻结 DINOv2/SEERv2/OpenCLIP 的视觉评测拆至类别及相交标注组，拟核 Ch66。技术博客是当窗证据；[2309.00035 v1](https://arxiv.org/abs/2309.00035v1) 的 08-31 17:59:48Z 提交时已是 BJT 09-01，[DOI 登记](raw/datacite-2309.00035.json) 09-04 01:05:33Z，不能当 08-31 arXiv 论文。 |
| SRC-QWEN | [Qwen 博客](https://qwenlm.github.io/) 与 [Qwen 纯文本发布记录](https://github.com/QwenLM/Qwen#news-and-updates) 的 08-21～09-12 夹段没有同日发布，但 [Qwen-VL 作者记录](https://github.com/QwenLM/Qwen-VL#news-and-updates) 明列 08-31 Qwen-VL-Chat-Int4。精确 artifact 与同日代码变更另见下节。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 与 [DeepSeek-Coder 作者仓库](https://github.com/deepseek-ai/DeepSeek-Coder) 是可达现页，无 2023-08 有界档；[首代 Coder 的官方协议](https://platform.deepseek.com/downloads/DeepSeek%20Coder%20Model%20Service%20Agreement_1019.pdf) 标更新 10-08，[作者模型仓库](raw/model-deepseek-ai-deepseek-coder-6.7b-base-commits.json) 初始提交 10-23、上传权重 10-28（UTC）。这些证据限定已识别 artifact 到后窗，不证明机构 8 月没有活动；不把协议或 commit 当发布时分。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog) 读到导航前最旧 2024-05-29，核 [MoonshotAI](https://github.com/MoonshotAI) 项目入口。[Exposure Bias v2](https://arxiv.org/abs/2308.15321v2) 的当窗实际新版首页出现 Moonshot AI Ltd.，证实同期作者材料，不能记不适用；[父子比较](SCREENING.md#重要修订与排除的确版停点)只见单位/联络修改，原科学机制在 BJT 08-30 已公开。独立 08-31 机构目录未恢复，不用单篇得出无其他发布。 |
| SRC-TENCENT-HUNYUAN | 用户指令维持暂停，不访问。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 当前访问未拿到原件；[国际发布说明](https://docs.z.ai/release-notes/new-released) 非 2023 档。[ChatGLM2 官方仓库](https://github.com/zai-org/ChatGLM2-6B) 和 [同期团队讲稿](https://keg.cs.tsinghua.edu.cn/yuxiao/papers/slides-2023-chatglm-agent.pdf) 指向既有 ChatGLM2；开放线索的[平台上传元数据](raw/zai-launch-20230831-platform.json)署名 LLMLearner，不当官方原件。08-31 智谱清言开放仅作产品访问类型线索，不从中推新模型论文；接受历史作者公告或带相关日组的官方 Research 回放。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers) 与 [2023 年目录响应](raw/seed-2023-US-type1.json)；`get_article_list_v2`、`publish_year=2023`、`count=20`、`page_token=0`、`order_desc=true`。US 论文 `total=12` 实体 11、`has_more=false`，按 `ArticleMeta.PublishDate` 读到末项，夹窗为 08-28 MagicEdit 与 09-09 AudioLDM 2；11 条未见 08-31。[CN 论文](raw/seed-2023-CN-type1.json) 同为 12 但无明细，[US](raw/seed-2023-US-type2.json)/[CN](raw/seed-2023-CN-type2.json)博客返回空，无同日无命中断言。可接受实际第 12 条或同期官方论文/技术博客目录；不重扫其他年份。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 不是 2023 日档；[Baidu 官方公告](https://www.youtube.com/watch?v=RinbIh5NU4E) 正文明示 08-31 向公众开放，[3 月首发声明](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-bot-the-latest-generative-ai-mastering-chinese-language-and-multi-modal-generation-301774240.html) 明示先邀测。将开放范围变化记录，不从开放事件推断换基座、训练机制或反馈成效；当前命中不准入。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[作者初代 7B 项目](https://github.com/XiaomiMiMo/MiMo) 与 [公司官方历史](https://ir.mi.com/static-files/05b9d646-f806-40b8-968c-b6b76b2c6de2#page=3) 将该模型系列与技术报告定位至 2025，不把其他小米项目或机构成立时间代替本入口；本窗 MiMo 入口不适用。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)技术博客、[GitHub](https://github.com/MiniMax-AI) 和 [Agent 技术博客](https://agent.minimax.io/docs/techblog) 难以直读 2023 日期段；[公司港交所招股书 History / Key Milestones](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=213) 明确 2023 年已运营，9 月星野为后窗月份、2024-01 abab6 后窗；里程表不是全量技术发布列表。待点查 08-31 官方材料，不记零命中或不适用。 |

按需：SC23 与 ICCV2023 的正式发表仅用于具名工作日期/身份，不扫描会议信息全集；未从本窗发现触发其他按需入口的已知大版本、规则或会议论文批次。若资料继续出现，可定点补触发。

## 本窗续核停点

2026-12-16（+08:00），只补本窗现有缺口。以下搜索均为线索，读到返回的首批结果即停，不宣称机构目录零命中；不恢复混元或扩扫其他日。

| 来源 | 本次增量及恢复条件 |
| --- | --- |
| SRC-ANTHROPIC | 复取[官方 Research](https://www.anthropic.com/research) 的可提取目录，未见 2023 档；官方域以 `August 31 2023`、研究/Claude 为词并限定目标日查漏，返回的临近措辞不属于当年当日，不代替已有同期 `/index` 原件。仍缺可读的同期 Research/News 日期段，或带发布时日与技术内容的具名官方原件。 |
| SRC-ZAI | [Research 当前入口](https://www.zhipuai.cn/zh/research) 已能读到页面内容，但提取范围没有 2023 日段；官方域 `2023年8月31日 智谱清言 ChatGLM 技术公告` 首批结果未定位到当天作者技术说明。不把当前入口可达误作历史档已恢复，也不把产品开放计为模型迭代。 |
| SRC-MINIMAX | 中英官方域限定日期与模型／研究主题的补检只得现行条款、错年同月日和后来的产品内容；不是本窗原件。依旧接受可定位 08-31 的厂商技术公告、旧版本记录或同期回放。 |
| SRC-DEEPSEEK / SRC-MOONSHOT | 用两家现有官方域限定日期补检，未取得历史技术入口的新原件；DeepSeek 后窗首次具名 Coder 资产和 Moonshot 已知当窗仅元数据变更的作者材料都不足以排除其余发布。只在有可定位 08-31 的官方档或具名原始技术发布时重查这两条。 |
| 表外：Jais 首稿 | 对 [公告原链](https://www.inceptioniai.org/jais/docs/Whitepaper.pdf) 与 [异拼域名同路径](https://www.inceptionai.org/jais/docs/Whitepaper.pdf) 复取，均是 HTTP 200 `text/html`，未取得所需 PDF。保留已有同期机构公告和精确 arXiv v1 作为不同事件证据；若恢复带来源的 white paper，才比较训练数据混合与对照是否已公开。 |

Jais 原件旁证：[MBZUAI 08-30 公告](https://mbzuai.ac.ae/news-events/news/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-g42s) 本文已经披露 ALiBi、SwiGLU、μP 及 116B 阿语 token，不能把这些点记作 08-31 首次披露。公告把另一项 279B 表述为英文 token；[确版 arXiv v1 Introduction 与 §2](https://arxiv.org/pdf/2308.16149v1) 区分 232B 英文与其余代码，116B 是重复采样后的有效阿语量，不能把新闻口径和论文训练账直接相加。Inception CEO 在合作方 Cerebras 刊载的[同名白皮书正文](https://www.cerebras.ai/blog/jais-a-new-pinnacle-in-open-arabic-nlp)标 09-05，不能证明是 08-30 原链的字节或内容；模型卡历史 API 复取返回 HTTP 401。仍只隔离首稿与差额归属，不用后出的替代稿签发当窗新训练结论。定点重开需要带来源的 08-30 正文或当时含这些对照的固定公开资产。

## Qwen-VL 08-31 发布与版本边界

- **Int4 独立 artifact，不是基座论文重新首发。** [官方发布行](raw/qwen-vl-author-release-readme.md)和当窗 [Int4 固定模型卡](https://huggingface.co/Qwen/Qwen-VL-Chat-Int4/blob/9585e2a7bb123967a0a773cbed0cf803e6713532/README.md)指向 AutoGPTQ 的低位宽部署分支。[版本历史](raw/model-Qwen-Qwen-VL-Chat-Int4-commits.json)显示权重和模型卡在 08-31 16:00Z 前；[固定配置](raw/qwen-vl-int4-9585e2a7bb123967a0a773cbed0cf803e6713532-quantize_config.json)为 4 bit、group size 128。论文 [2308.12966 v1](https://arxiv.org/abs/2308.12966v1) 是另一事件。
- **当日快照依赖缺件。** [末个窗内快照树](raw/qwen-vl-int4-tree-9585e2a7bb123967a0a773cbed0cf803e6713532.json)有五个分片，缺 `visual.py`，但[同版模型模块](raw/qwen-vl-int4-9585e2a7bb123967a0a773cbed0cf803e6713532-modeling_qwen.py)直接引用同包视觉组件。提交 `3e5e249dcd6d3bda33d6400d6a51f4e81a3da0e3` 是 UTC 08-31 17:27:04 / BJT 09-01 01:27:04，[该树](raw/qwen-vl-int4-tree-3e5e249dcd6d3bda33d6400d6a51f4e81a3da0e3.json)才见该文件。只能称有权重发布，不能证明末个窗内快照从干净环境完整可加载；未执行权重加载或复测作者的效果/速度，未证明其他渠道同样缺件。
- **基础/Chat 代码改动同类去重。** 两仓 [Base](raw/model-Qwen-Qwen-VL-commits.json)/[Chat](raw/model-Qwen-Qwen-VL-Chat-commits.json) 的日内各三笔。以 Chat `a3d284e → 0288b7e` 亲子代码为代表：位置旋转预处理从每 Attention 层分散拥有转到主模型侧再传入各层；不由此推生产内存或速度收益。两份 tokenizer diff 都能看到序列化时排除原生 tokenizer、恢复时重建，以及去掉模块导入时的字体下载路径。08-31 Chat 模型卡还有默认防护范围提醒，仅记录兼容及安全信号，不复述触发、规避或输入构造，也不由模型卡变动断言代码当天改变同一默认值。Int4 发布与模型代码的重要性/Books 决定待非作者校准。
## 二次来源恢复

- [Anthropic Research 2023-09-04 14:54:05Z 回放](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research)实取 68,673 bytes，正文最新有日期的研究卡是 08-08；[后补 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)解压 202,505 bytes，提取 `publishedOn` 以 +08:00 比较，两侧 Claude 2 Bedrock 为 08-23 22:00、Claude Pro 为 09-07 21:00。现有两段已切到本窗，结论只限所查栏目。
- Seed [中文](https://seed.bytedance.com/zh/public_papers?order_desc=true&publish_year=2023&offset=0)／[英文](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)页的 router data 均 `total=11, has_more=false`，同一 11 个 ID；08-28 MagicEdit 与 09-09 AudioLDM 2 间无条目。旧 JSON 的 12/11 仍是不同快照的计数差，无下一页，不凭差额创造未命中项。[研究博客升序](https://seed.bytedance.com/en/blog_list/research?order_desc=false&offset=0)及[模型博客升序](https://seed.bytedance.com/en/blog_list/models?order_desc=false&offset=0)的下界为 2025 年；不是同期站。OpenAlex ByteDance `I4405256866` 的 2023-08-31 单日 `1/1` 仅命中 [MobiCom 设备农场测试制品](https://doi.org/10.5281/zenodo.8260603)，题摘的规模测试目标是移动应用测试，不是 LLM 推理或训练系统；排除这条，不以机构索引做覆盖证明。
- Wayback Availability 对 08-31 12:00Z 的官方旧域定点，DeepSeek 最近 11-07、Kimi 最近 12-09、MiniMax 中文技术博客最近 2026-06-03；均不能回答本窗。Moonshot 的原同日元数据修订仍单列，不据之否定同日技术活动。缺失材料须是当时官网技术目录或可定日本窗的原始项目制品，不再重复查询近邻。
- Jais [公告原链的 2023-10-04 PDF 回放](https://web.archive.org/web/20231004100355id_/https://www.inceptioniai.org/jais/docs/Whitepaper.pdf)实际 HTTP 200、`application/pdf`，体仅 1,048,576 bytes、无结尾索引；归档头 `x-archive-orig-x-crawler-content-length=5924629`，非完整稿。08-29～09-06 原链 CDX 返回空数组，仅限所查 URL；合作方 08-30 所链 Medium 请求 403。[精确 arXiv v1 PDF](https://arxiv.org/pdf/2308.16149v1)另可读；仍只凭可定日的窗前完整白皮书或同期可核同一命题的作者正文重开，不比较截断稿，不重计已公开模型。

## 同窗仓库分支切片

仅核 2023-08-31 北京时间这一天，查询参数 `since=2023-08-30T16:00:00Z`、`until=2023-08-31T16:00:00Z`。四条历史页均 HTTP 200，读取页内结构化数据而不是页面提示：请求 `initial-path` 与预期 repo/branch 和两个 UTC 边界相符；`currentOid` 均为实值，`commitGroups=[]` 且 `hasNextPage=false`。这只说明相应分支的 GitHub 切片没有返回记录，不能覆盖历史官网、分支之外的制品或其他团队。

| 来源／固定查询 | 有效分支 currentOid | 局部停止条件 |
| --- | --- | --- |
| [DeepSeek-Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main?since=2023-08-30T16%3A00%3A00Z&until=2023-08-31T16%3A00%3A00Z) | `2f9fd85927c669dae3c0fbb2d607274023af243e` | 后窗 Coder 资产仍不可前移；要本窗旧域目录或有日戳的技术制品才重开。 |
| [Moonshot 旧站 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master?since=2023-08-30T16%3A00%3A00Z&until=2023-08-31T16%3A00%3A00Z) | `4501715f7ca55f891990701e91a8bc58b37a7656` | 不把错误分支当空；窗内已知 arXiv 修订只改元数据，待具体旧站日段／同窗制品重开。 |
| [ChatGLM2-6B main](https://github.com/zai-org/ChatGLM2-6B/commits/main?since=2023-08-30T16%3A00%3A00Z&until=2023-08-31T16%3A00%3A00Z) | `cb8e8b43c0951b32614f25c03e1ab593a0603a1c` | 产品开放仍无训练或执行机制的新原件，待 Research 日段／作者说明。 |
| [ERNIE release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5?since=2023-08-30T16%3A00%3A00Z&until=2023-08-31T16%3A00%3A00Z) | `c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe` | 实查有效默认分支，与当日面向公众的开放公告一起使用；公告不是新训练方案，不以现站目录签历史全覆盖。 |

MiniMax 与 Seed 沿用上段的实际历史止点，分别只待同窗技术制品及同期 AI Lab／技术博客目录；不把旧域越窗回放或当前分页计数当寻找原件的替代。混元仍不访问。
