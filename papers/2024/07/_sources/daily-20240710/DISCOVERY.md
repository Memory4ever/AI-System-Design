# 2024-07-10 Daily：来源停点与初筛

窗口：北京时间 2024-07-09（UTC 07-08 16:00 至 07-09 16:00，右端不含）。本次只检查当窗 Daily 的 14 个来源和具名日期线索。可见日期不等于首次公开；目标报告为 [2024-07-10](../../10/README.md)。

## arXiv 原始目录与搜索边界

- [2024-07-09 官方 CS new 归档原页](https://web.archive.org/web/20240709040904id_/https://arxiv.org/list/cs/new)（[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240709&to=20240709&filter=statuscode%3A200&output=json)，2024-07-09 04:09:04Z，CDX digest `BTR4EOIJOIHJVJYIYQHJKBMGSH2MINQP`；本次实际读取的 HTML SHA-256 `7791b3b606e29ff769215296f13b70e49bf071ab1ffdc310c8f2780bfdf3aae6`）。New 709、Cross 92、Replacement 442 均为原页大类宽表的全部档位；三个计数不是项目候选数。单页显示全部三段，其 `<dt>/<dd>` 含日期批次、arXiv ID、分类、题名、题摘、注明的作者 Comments；无下一页。[2024 年公开规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)的美东周一 20:00 EDT 对应北京时间周二 08:00。本报告以该历史公开档为归日依据，不用抓取时刻、搜索结果时间、arXiv 提交时间或 Catchup。
- 分类 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`。首轮用语言/视觉基础模型、Attention／recurrent/SSM、生成／扩散／VLA、评估／偏好／后训练、RAG／工具／规划、模型状态／并行／低精度／accelerator 的同义线索，扫三段相关标题。再按附近题名补看词汇扩展、长上下文、状态记忆、宽样本选择和失误回退等不以 LLM 命名的材料。机器只定位题名，不给候选资格；疑似相关读完整题摘，对实质修订信号核精确版本的发布 comments 和受影响内容。跨分类按同一 ID 合一；曾公开版本的替换单独审判断差异，不算新家族。范围、筛选与证据复核不以 1243 条为逐项关闭队列。
- 排除用户暂停的腾讯混元及不可分材料、指定 OpenReview `FDruZlKWUb`，不走镜像；AI for Science 暂不纳入。没有将攻击流程转成正面候选证据。

## 机构入口实际停止位置

| 清单来源 | 原始边界、查阅结果和入口限制 |
| --- | --- |
| OpenAI | 核 [Research](https://openai.com/research/) 的主线切片和 [官方 RSS](https://openai.com/news/rss.xml) 2024 年 6 月末至 7 月中相邻段；前有 06-27 CriticGPT，后有 07-10 文章，本窗未定位研究事件；API 日志的 July 切片自 07-17 开始。 |
| Anthropic | [Research](https://www.anthropic.com/research) 和官方域日期邻窗检索（2024-07-08 至 07-11，模型、Agent、训练、系统评估），补核 [Console 07-09 公告](https://claude.com/resources/articles/evaluate-prompts)与 [版本日志 July 9](https://platform.claude.com/docs/en/release-notes/overview#july-9-2024)。有合格日期的产品事件；可生成／导入测试用例、同用例重跑 prompt 版本、并排人工判分，未披露改变评价方法的对照或可靠性结果。研究归档未恢复为可复核的 07-09 切片。 |
| Google AI | [Google Research 7 月博客](https://research.google/blog/2024/07/)共七条，尾项 07-09 [ASR meaning preservation](https://research.google/blog/assessing-asr-performance-with-meaning-preservation/)是转述已有 [ICASSP 2024 原论文](https://doi.org/10.1109/ICASSP48485.2024.10447177)的同一自动语义评估，不是本窗首次公开；边缘输入仍只适用语音数据和人类评分口径。定点核 [DeepMind 出版物列表 p4](https://deepmind.google/research/publications/page/4/)与 Research 两个官方域 07-08～07-11 的语言／多模态／训练／推理查询。Video-STaR 为 Stanford/Google Research 作者在当日 arXiv v1，入选一次；机构论文历史档无法断言完整。 |
| Meta / FAIR | [FAIR Research](https://ai.meta.com/research/) 与 [Blog p9](https://ai.meta.com/blog/?page=9)对齐 06-20 至 07-23 近邻；官方域 07-08～07-11 日期主题检索未定位新模型机制。[六月 FAIR 工件公告](https://ai.meta.com/blog/meta-fair-research-new-releases/)的多 token 预测、Chameleon 不迁入；当日 arXiv 的 Chameleon 派生材料不是 FAIR 新发布。Research 历史日期档仍不足。 |
| Qwen | [官方 RSS](https://qwenlm.github.io/blog/index.xml)相邻 Qwen2 `06-07` → Qwen2-Math `08-08`，均有 `+08:00`；官方域日期检索未定位 07-09 官方技术发布。mllm-NPU 使用 Qwen1.5，不是 Qwen 同日发布。 |
| DeepSeek | [官网](https://www.deepseek.com/)、[变更日志](https://api-docs.deepseek.com/updates/)和 [作者仓库](https://github.com/deepseek-ai)定点，日志 06-28 后 07-24，DeepSeek-V2 系列无本日可核具名官方事件；停止于日期边界，不遍历所有后续仓库。 |
| Moonshot / Kimi | [官方日志](https://platform.kimi.com/blog/posts/changelog) 07-01 → 07-10 两端及 [作者仓库](https://github.com/MoonshotAI)具名模型／长上下文主题核查；没有把后一天功能或已发系列归当天。 |
| 腾讯混元 | 用户暂停，未查 Research、镜像、代码和与该来源不可分的材料；此行不是空源结论。 |
| Z.ai / 智谱 | [Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)定点；官方域限定 CodeGeeX4／GLM／WAIC 时间邻窗，[7 月 10 日官方回顾](https://www.zhipuai.cn/en/news/108)将 CodeGeeX4 工件发布日期定为 07-05，非报告窗。未恢复 07-09 Research 历史档。 |
| Seed | [Paper 2024](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)与 [Blog 2024](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)恢复 `x-tt-locale` US/CN；Paper US 页标 `0/20/40` 回 `19/18/10`、CN `0/0/0`，end=true 声称 52；Blog US `0/20` 为 `2/0` 对 31，CN `0/20/40` 为 `2/0/0` 对 43。按返回毫秒日期转 BJT，07-10 目录中 Seed-ASR 等为近邻（目录标签不证明论文首发）；看 [火山模型日志](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)与官方域邻窗技术主题，未确认此日 Seed 额外首发。不用空页消除目录缺口。 |
| ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[千帆历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)及 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)定点核 07-08～07-10。官方 [WAIC 回顾](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)署 07-08，实际会日 07-05；不进入本窗。在线产品日志不证明历史研究档已恢复。 |
| MiMo | [XiaomiMiMo/MiMo](https://github.com/XiaomiMiMo/MiMo)官方项目首代发布记录为 2025 年；本窗无 MiMo 来源，不扩大至小米所有历史研究。 |
| MiniMax | [英文技术入口](https://www.minimax.io/blog)、[中文技术入口](https://www.minimaxi.com/blog)、[中文新闻末页](https://www.minimax.cn/api/news?page=9&locale=zh)与相关关键词日期查询。末页 `hasMore=false` 的 WAIC 活动预告已迁入后世时间，不能代替 07-09 技术文章年档；无本窗可定日的具名机制。 |

## 具名筛选和日期控制

| 原始材料 | 当窗处理理由 |
| --- | --- |
| [JRT](https://arxiv.org/abs/2407.05483v1) | 出现在本窗 New，作者 [Hazy blog 原页](https://hazyresearch.stanford.edu/blog/2024-07-01-jrt)实际日期字段 `Jul 7, 2024`（路径不是日期），此前已有顺序下界、重复输入、非因果 prefix-RNN、相同数量级 H100 结果与代码链接。同核心首公开按该作者日期归 [07-08 日报](../../08/README.md)，不补造时间或时区，本窗不重复。 |
| [Segmentation-Free Guidance](https://arxiv.org/abs/2407.04800v1) | 以原机制无重训、空间 guidance 分布调整值得核日期；[CVPR Workshop 正文](https://openaccess.thecvf.com/content/CVPR2024W/EDGE/html/Azarian_Segmentation-Free_Guidance_for_Text-to-Image_Diffusion_Models_CVPRW_2024_paper.html)在 6 月同核心已公开，本窗 arXiv 是迟录。 |
| [OmChat](https://arxiv.org/abs/2407.04923v1) | 07-09 v1 读 §2/§5：动态 patch、已知长文本和图像继续预训练／指令数据，再统一输入格式；表中分别对比数据筛选和输入格式，未分离 progressive schedule 对长视频收益，Temporal Visual NIAH 是搜索线索，不从漂亮的窗口长度推出额外的长序列训练机制。没有以继后的 [Beta artifact](https://github.com/om-ai-lab/OmChat)认定论文首次公开。 |
| [FlowLearn](https://arxiv.org/abs/2407.05183v1) / [MFE-ETP](https://arxiv.org/abs/2407.05047v1) | 分别是流程图理解和具身规划的新评价套件，题摘分项表现与人类差距没有给出要求改变评价协议或已有解释的受控分歧。不是只因“benchmark”排除。 |
| [Prompt tool calling](https://arxiv.org/abs/2407.04997v1) / [GenArtist](https://arxiv.org/abs/2407.05600v1) | 前者提示与外部胶水实现，未展现可独立改变执行契约或约束 100% 的病理；后者以 MLLM 组合既有图像编辑工具和逐步验证，摘要效果未区分工具能力、树式步骤与验证器的关键差额。 |
| [Contextual InfoNCE](https://arxiv.org/abs/2407.05898v1) / [AgriLLM](https://arxiv.org/abs/2407.04721v1) | 前者卡牌选择内改变训练目标，未建立该 choice-set 格式到本项目基础模型偏好管线的关系；后者农业问答的应用增量。未额外核首次正文日期。 |
| [Grammar masking](https://arxiv.org/abs/2407.06146v1) | 将已知 CFG 约束解码用于 MontiCore DSL，以同一 grammar/parser 测语法合法率，对任务本身的语义接受不提供足够的新增论据；不把 grammar 保证再当一项新机制。 |

## Replacement 定点核验

- 原页 comments 有明确 `v2 updates` 的 [SimPO](https://arxiv.org/abs/2405.14734v2)，以及版本对照查到主要观察变动的吸收态生成目标、tokenizer BPE、扩散少步 PTQ、Darwin、Re-ReST、LIMP，按重要修订纳入；报内逐一指向前版与本窗新增的原证据，不把之前已存在的核心当本窗新增。
- [On the Anatomy of Attention v2](https://arxiv.org/abs/2407.02423v2)原榜 comments 标明仅改 typo，未提出修改长期结论；[SwiftBrush v3→v4](https://arxiv.org/html/2312.05239v4)版本章内文本对照未见节级变化；[Small LLM quantization for RAG v2](https://arxiv.org/html/2406.10251v2)章级对照变化位于 conclusion，核心比较表与方法未改变。保留其初版时间，不重计。
- [In-browser nnJIT v2](https://arxiv.org/abs/2309.08978v2)的核心优化和所涉版本是 [MobiSys 2024 六月会议稿作者记录](https://www.microsoft.com/en-us/research/publication/empowering-in-browser-deep-learning-inference-on-edge-devices-with-just-in-time-kernel-optimizations/)家族，公开记录不因 7 月补录会议稿重归；[DSLR v2](https://arxiv.org/html/2407.03627v2)版本差异局部在已有句级重排结果的表述，不构成本次新决策。修订号或录用标签没有自动升格。

首批独立准入校准覆盖 9 项拟入（其后 JRT 纠正为窗外）及 Anthropic、FlowLearn、卡牌偏好、grammar 代表性排除；补批核 MJ-Bench、KITA、BEVWorld、TransAct、词汇扩展、设备尾波、fallback、Video-STaR 与 SimPO 修订的准入。后续原文核验和新增重要修订在日报 §4，不以预审当最终验收。
