# Daily Research — 2023-07-02

**规范：** V3
**窗口：** 2023-07-01 ～ 2023-07-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T14:20:17+08:00

## 1. 结论

北京时间 07-01 是 arXiv 的周末无常规公告日。五份同日回放里的 475 条是 **06-30 旧版**，包括当版的修订，不是 07-01 新发或新修订；OAI 和 DOI 登记只作交叉核对。OpenAI、Anthropic、Google、Meta、Seed 及文心的可恢复索引未给出本日可确认的研究增量。

确定入选 0 个家族，因而没有已完成的窗内候选审阅或 Books 写入。有 1 个具名保留项：ChatGLM2-6B 的作者模型仓确有改变虚拟前缀与因果 mask 对齐的修订，源代码差额已核，但历史证据还不能把该精确版本的公开日限定在本窗。它不计为候选，也不用于 Books。其余来源限制及独立复核停点见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 项换算北京时间，06-29 15:00 的 [Insights](https://openai.com/index/insights-from-global-conversations/) 与 07-06 15:00 的 [Frontier AI Regulation](https://openai.com/index/frontier-ai-regulation/) 在窗口两端。另查 [07-14 旧 Research](https://web.archive.org/web/20230714043541id_/https://openai.com/research)，顶部 07-06 之后是 05-31 的研究条目。 | 已检查 | 仅覆盖上述带日期的索引与近窗主题补检。 |
| SRC-ANTHROPIC | [旧 News 数据](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news)与原文对读：[GlobalOpinionQA](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models) 为北京 06-29 15:00，下一项 [Claude 2](https://www.anthropic.com/news/claude-2) 为北京 07-11 15:00。 | 已检查 | 可见新闻/研究序列无本窗项。 |
| SRC-GOOGLE-AI | [官方 Blogger Atom 单窗查询](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-06-30T16:00:00Z&published-max=2023-07-01T16:00:00Z&max-results=50)实返 0 项。对读 [06 月](https://research.google/blog/2023/06/)、[07 月](https://research.google/blog/2023/07/)目录及 [DeepMind News 第 11 页](https://deepmind.google/blog/page/11/)；出版物用科研主题目录、同家族原稿与 arXiv 公告核去重。 | 已检查 | 年度出版卡片不是首公开索引；只报告日期窗及主题补检。 |
| SRC-META-AI | 恢复 [07-01 AI Blog](https://web.archive.org/web/20230701081945id_/https://ai.facebook.com/blog/)和 [07-06](https://web.archive.org/web/20230706190537id_/https://research.facebook.com/publications/)、[07-13](https://web.archive.org/web/20230713100311id_/https://research.facebook.com/publications/) FAIR 论文列表；两份列表同样在 08-06 条目后接 06-29 论文卡及更早条目，已核最近相关稿和推荐类排除。 | 已检查 | 只覆盖恢复的公开列表与相关原版；卡片日期不等首公开。 |
| SRC-QWEN | [Qwen 首代开源稿](https://qwenlm.github.io/blog/qwen/)为 08-03；[阿里云 04-11 宣布通义千问](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support)。对照 [07-04 通义快照](https://web.archive.org/web/20230704190429id_/https://tongyi.aliyun.com/)和近窗模型/训练定点查找。 | 受阻 | 同期回放有产品壳，无 07-01 技术目录。 |
| SRC-DEEPSEEK | [官方组织最早公开仓列表](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=10)现可见首仓 10-20 创建，[第一代 Coder 源仓](https://github.com/deepseek-ai/DeepSeek-Coder)记载 11 月发布；[深圳罗湖政府的说明](https://www.szlh.gov.cn/zmhd/wdzsk/content/post_12009943.html)仅给公司成立月份 2023-07。 | 受阻 | 缺 07-01 同期技术索引或确切的来源启用记录，不能由 7 月成立或晚出的仓库认定本日不适用。 |
| SRC-MOONSHOT | 查 [Kimi Blog](https://platform.kimi.com/blog)、[研究目录](https://www.kimi.com/blog/)和[最早官方仓](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=10)：截至窗口，站点仓无公开主分支提交，组织资料仓只有 03-28 README 变更。 | 受阻 | 公司当时已活动，现有目录不能还原 07-01 技术披露序列。 |
| SRC-TENCENT-HUNYUAN | 维持用户暂停，未访问入口或替代源。 | 受阻 | 仅用户解除暂停后补本日，不记零命中。 |
| SRC-ZAI | 从 [Research](https://www.zhipuai.cn/zh/research)回到 [ChatGLM2-6B 模型仓历史](https://huggingface.co/zai-org/chatglm2-6b/commits/main/modeling_chatglm.py)、[精确修订](https://huggingface.co/zai-org/chatglm2-6b/commit/c57e892806dfe383cd5caf09719628788fe96379)和 [GitHub 主仓](https://github.com/zai-org/ChatGLM2-6B)。GitHub 当窗为空；模型仓有一个带 07-01 Git 日期、机制相关的修订。 | 受阻 | 精确版本缺同日公开依据；现代 Research 目录不能覆盖其他同期条目。见 §5。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)的 2023 英文 API 从 token 0 到 10，共 11/11，第二页终止；2023 Blog API 为 0。近窗由 06-13 PolyVoice 和 08-28 MagicEdit 卡片夹住，核其精确作者稿。 | 已检查 | 当前可见目录已查尽；旧目录曾报 12、返回 11，不能据新 total 宣称历史空槽已复原。 |
| SRC-BAIDU-ERNIE | [百度千帆历史版本目录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)上 05-16 与 07-04 Lite 版本跨窗；[百度原始二季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)把 ERNIE 3.5 底座归 05 月。ERNIE 原仓两分支当窗 API 均为空。 | 已检查 | 公开底座、API 目录及列明分支未见 07-01 项，不外推未留档的插件或私测活动。 |
| SRC-XIAOMI-MIMO | [MiMo 官方原仓](https://github.com/XiaomiMiMo/MiMo)与[小米一季报第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)定位首代开放推理模型在 2025-04。 | 不适用 | 本窗早于 MiMo 研究来源。 |
| SRC-MINIMAX | 查 [英文](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)与 [公司发行文件第 202 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)。05 月 abab5.5 和 06 月 Talkie 均为窗前，后者是产品上线，不是当日机制披露。 | 受阻 | 现行目录无当期日级技术发布索引。 |
| SRC-ARXIV | [2023 年官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L41)、五份窗内 `cs/new` 原始回放和上一版 475 个序号/ID 全等；查 New/Cross/Replace，辅以 OAI 与 DOI 登记。入口、原时间及停止点见[来源底稿](../_sources/daily-20230702/DISCOVERY.md#arxiv-公告日与回放)。 | 已检查 | 只支持相关主题没有独立的常规新、交叉或修订公告批次，不涉及 arXiv 之外的发布。 |

## 3. 候选与判断

暂无已确认落窗的入选材料。ChatGLM2-6B artifact 有实质纠错信号，确版可读，但归属受阻，不先列为当窗候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

- **arXiv 旧公告不是本日研究。** 2023-06-29 20:00 EDT 换算北京 06-30 08:00，与原页 06-30 版一致。北京 07-01 最早、最晚实查回放为 00:00:19、23:47:57，中间另核三个时间点；全部仍为原版。没有用收稿日、UTC 抓取日期或 DOI 单日空页独立推断公告日。
- **两种目录日期均不能给论文改归属。** Meta 06-29 论文卡指向与 [2022 年原稿](https://arxiv.org/abs/2203.11027v1)同一材料家族；Google 2023 年 ICML 出版卡同样不刷新 [Transformers learn in-context by gradient descent](https://arxiv.org/abs/2212.07677v1) 的公开日期。具体 DOI 最晚界及排除依据见[底稿](../_sources/daily-20230702/DISCOVERY.md#机构检查与排除)。
- **ChatGLM2-6B 只保留证据，不采用。** [差额与日界](../_sources/daily-20230702/CHATGLM2.md)显示：旧路径先构造 mask，后注入虚拟 K/V；修订把 prefix state 提前，使构造 mask 时可用真实的 key 轴宽度。源码不证明 benchmark 数字改变。该局部纠错若证实落窗才进入审阅与 Books 比较，本轮不写书。

## 5. 缺口与下一步

**本窗终态保留项，均不支持正面证据、候选、Books 或无遗漏断言：**

- ChatGLM2-6B `c57e892`：在[日界证据](../_sources/daily-20230702/CHATGLM2.md#公开日界)处等待带该 SHA 的同日公开 main 快照、服务端部署/推送记录，或可核验同时发布该精确版本的作者公告；只在取得其中一项时定点重开。若归属成立，请由主会话协调 Ch19/Ch30 比较及写入责任。
- Qwen、DeepSeek、Moonshot、Z.ai 其余系列、MiniMax：只在取得 07-01 当期官方技术目录实体、索引底层数据或具名精确原件及日期时重开 §2 相应源。DeepSeek 也可用能界定研究来源何时启用的同期官方记录判定适用性。Seed 英文接口目前没有无法翻页的记录；如果旧 12 项目录的空槽能恢复为具名记录，再核身份与公开日，不把缺失的一项当作 07-01 命中。
- 腾讯混元按授权暂停，用户明确恢复后才补本窗。

## 6. 复核

复核者：主协调会话（非本日报及来源底稿作者）
结论：通过

按[来源底稿](../_sources/daily-20230702/DISCOVERY.md)独立解析五份回放全部 475 个有序序号与 ID，和前窗已存原榜全等；复算 EDT 20:00 到北京日界，核 OAI 无记录和登记查询零结果仅作辅助。以 OpenAI RSS 和 Google Atom 实际响应作范围抽核；复算 Anthropic 两端、核 Meta 卡片与早稿的身份和 Seed 10+1 两页终点。按机构来源检查有限覆盖及外部保留，确认 DeepSeek 的成立月份不支持“不适用”。对唯一具名纠错信号独立比较 ChatGLM2 父子确版和两个公开回放，改动性质成立，仓库公开日界仍跨窗，不列候选或写 Books。不重审旧 475 条题摘，也不将复核外推到未恢复的历史目录或受暂停来源。
