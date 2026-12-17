# 2023-11-25 Daily｜假日来源窗恢复点

- 来源窗：北京时间 2023-11-24，UTC [11-23 16:00, 11-24 16:00)。已重读日级入口；用户随后指定优先完成另一未启动日期，留此精确停点。
- [2023 年官方日历存档](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 实际列 11-23 Thu 为节日延迟，美东该晚名义 20:00 对应本窗 09:00。原榜 [01:22:53Z](https://web.archive.org/web/20231124012253id_/https://arxiv.org/list/cs/new) 读到页头及首项；[15:49:02Z](https://web.archive.org/web/20231124154902id_/https://arxiv.org/list/cs/new) HTTP 200，全长 1,166,806 字节、SHA-256 `cfb75e2c669432e0d9e8147661f11fa1b222647cb67ed5f60dd7edb9a18b52fe`、末项 #567 2311.12764 和文档闭合。两处均标 Thu Nov 23 公告、Tue Nov 21–Wed Nov 22 来稿，即前一个北京时间日的旧批次。没有因节日另扫这 567 份；不把档案状态推为机构或异常事件零。
- 定点机构：百度 [千帆官方 2023 年 11 月记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 的 11-24 各行已读：Prompt / 数据工程 SDK 文档、XuanYuan 上架、既有预置模型新增支持及评估任务 API。暂不将平台暴露的三方模型当百度底座机制，评估生命周期接口的项目增量需按实现说明定点判定。Google Research [11 月博客月档](https://research.google/blog/2023/11/) 没有 24 日条目，不能覆盖论文目录。OpenAI 限定日期的检索有社区发帖，非官方研究；Anthropic 最近已确认的 Claude 2.1 定点链接不在窗内。
- Seed 论文目录、Kimi、智谱 Research、小米 MiMo、MiniMax 已访问其当前入口（智谱 Research 工具取回失败），仍未关闭各历史切片。混元依指令持续暂停。继续按来源清单找各官方档案限定本窗，而非重复抓旧 arXiv 批次；未设任何正文候选、未签 §6。

## 暂切 11-26 校正前的续跑点

- 精确当窗变更待比较：[阿里 PAI PR #78](https://github.com/alibaba/Pai-Megatron-Patch/pull/78) 默认分支 `cc076a0d8ec414a36c70939bbf3a61e3a573570f` 11-24T09:22:40Z，原项目更新同列 11-24。下一步定点核 DeepSeek / CodeLlama RoPE 和下游训练梯度累积分别新增的是练法、兼容边界还是普通移植，不把它登记为 DeepSeek 的底座发布。[ChatGLM3 当窗提交](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2023-11-23T16:00:00Z&until=2023-11-24T15:59:59Z) 实回 8 条，合并对应 #432、#437、#438、#441；下一步读 PR/精确父差分，核示例和基础微调参数是否有真实设计增量。以上尚待初筛校准。
- [Yi 官方模型卡](https://huggingface.co/01-ai/Yi-34B) 标基础模型 11-02、Chat 权重 11-23；[11-24 的仓库变更](https://api.github.com/repos/01-ai/Yi/commits?since=2023-11-23T16:00:00Z&until=2023-11-24T15:59:59Z) 含取消要求的 `trust_remote_code=True`、prompt 文档、合并和勘误；下一步以 #178 的精确前后核是否仅加载兼容性/文档，不把二手 11-24 日期当新底座首发。
- DeepMind Debate `2311.14125v1` 的 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2311.14125) 实测 `arxiv.content`、`findable`、`registered 11-27T02:51:48Z`，v1 11-23T17:46:30Z 提交。按当年美东公告时钟下界 11-27T01:00Z；联合界都在北京时间 11-27，不是本窗 arXiv 公告。机构当前页 11-23 日期仍不能证明本窗有另一项独立公开。
- 百度原始更新表的评估 API 链接目前重定向到千帆首页；已找回 [创建](https://web.archive.org/web/20240326113504id_/https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Hlpbyhl9o) 和 [报告](https://web.archive.org/web/20240326113801id_/https://cloud.baidu.com/doc/WENXINWORKSHOP/s/7lpbyk8fj) HTTP 200，页面标更新时间 2024-03-20。它们证明后续可按评估 ID 关联任务和聚合报告，不反推 2023 首版字段。最终处置见下面的百度段。

## 首批准入与代表排除

- **已准入 1 项，阿里 PAI PR #78：** [原 PR](https://github.com/alibaba/Pai-Megatron-Patch/pull/78) 独立核到 `createdTime=2023-11-24T03:49:27Z` 与 `mergedTime=2023-11-24T09:22:40Z`，与 README 同日记录对应。[父版本](https://github.com/alibaba/Pai-Megatron-Patch/blob/0dc91d4466b68fe92da1371001d372debf99756a/megatron_patch/model/llama2/rotary_pos_embedding.py) 的调用使用默认 10000 为基数；[合并版本](https://github.com/alibaba/Pai-Megatron-Patch/blob/cc076a0d8ec414a36c70939bbf3a61e3a573570f/megatron_patch/model/llama2/rotary_pos_embedding.py#L22-L63) 尝试将模型所需 RoPE 基数带入 Megatron 训练路径，新增模型入口与转换配置。本地仅对下载的精确源做 `ast.parse`：父版本通过，合并版第 26 行报告 `SyntaxError`（形参缺逗号）。从静态差分另外确认：DeepSeek 预训练脚本传 100000 与 scale 4，CodeLlama 常规微调脚本传 1000000，调用构造器只传基数；合并版初始 cache 计算有缩放，而超过缓存长度的重建分支没有。后两项是条件式代码边界，不是运行结果。独立校准同意 2+2+1=5、按正确性反证深入和仅报告；不纳入已有 Megatron 梯度累积、长上下文或训练成功主张。
- **ChatGLM3 #432：** [当窗精确合并](https://github.com/zai-org/ChatGLM3/pull/432) 实改 OpenAI API 的调用示例、解析失败提示和日志；父、子版本中服务端 `UsageInfo` 校验及返回均在，不把 PR 显示的移动行判为删除变量。没有新的工具执行策略、提交语义或权限合同；排除。
- **ChatGLM3 #437：** [Notebook](https://github.com/zai-org/ChatGLM3/blob/1f0d2169c786816b95be0db1375328f1116ea252/cookbook/finetune_muti_classfication.ipynb) 实读：从新闻标题/关键词做 15 类小样本演示，复用 ChatGLM3-6B-base 的官方 LoRA 训练脚本和 JSONL 格式。前后示例是任务用法，没有可归因的新目标、适配机制或一般性证据；排除。
- **ChatGLM3 #438：** [PR 元数据](https://github.com/zai-org/ChatGLM3/pull/438) 标移除调试路径、更新依赖；files 元数据限定于该示例训练、推理和 requirements 三路。精确[子版训练脚本](https://github.com/zai-org/ChatGLM3/blob/7ce416f4a443d917faf417b9e69c4386892843cd/finetune_basemodel_demo/finetune.py) 仍是配置模型和 tokenizer、按现有 input/output data 包装、接已有 PEFT `query_key_value` LoRA 和 Trainer；没有证据称本次改写主线训练机制。父文件的直链未取回，不宣称全差分逐行等价，也不宣称运行正确；按可证贡献为示例整理关闭，独立终核可定点反查原 PR diff。
- **ChatGLM3 #441：** [精确合并](https://github.com/zai-org/ChatGLM3/pull/441) 将原固定的 LoRA alpha=32、dropout=0.1 变成同默认值的参数，rank 设默认 8、目标仍 `query_key_value`。改变可配置性和默认值，不是新低秩机制或新对照证据；排除，不将四个 PR 合成模型新版本。
- **代表排除，Yi PR #178：** 官方模型卡标基础家族 11-02、Chat 开源 11-23；[11-24 合并](https://github.com/01-ai/Yi/pull/178) 只改 README 的两处加载样例去掉对远程代码的显式信任要求，文件差分没有模型代码、权重、许可或服务器能力变化。本窗不以这项 README 安全用法修订替代底座初发；只作防御性核查。

作者未签 §6。以上交叉项不阻塞继续其余来源和恢复工作。

## 百度与 Vertex 的具名排除

- [百度千帆 11 月原表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)：SDK 文档/Prompt 和数据处理说明；新支持 XuanYuan 推理，将已存在的 Qianfan-Chinese-Llama-2、SQLCoder 和 CodeLlama 接到预置服务；四个服务端 API 将评估任务分成创建启动、详情、汇总报告、停止。保留这项真实的应用可编排性变化，但原文不披露不同评价算法、异步交付保证、重试/幂等和实验可复现身份；前者是可用入口，后者才可能改变长期系统选择。2023-11-08 的 [官方 SDK 公告](https://cloud.baidu.com/news/news_bca89db4-26f6-4288-b71f-05ba41f331e8) 已在较宽口径宣称可调用评估；[SDK 发布帖](https://qianfan.cloud.baidu.com/qianfandev/topic/268314) 则明确四项 Resources 封装进 12-07 v0.2.2（与 [PyPI 发布数据](https://pypi.org/pypi/qianfan/json) 一致），不能将其当 11-24 的 SDK 实现。v0.2.0 wheel 上传是 11-23T14:54:07Z，亦不在本窗。档案恢复的是 2024-03-20 更新版，不是 11-24 首版。现有增量作为来源事实记录、不入选；只有带早期版本锚的官方接口或实现能证实关键调度/一致性/评价契约时才重开。
- [Vertex 官方变更日志](https://docs.cloud.google.com/vertex-ai/docs/core-release-notes#November_24_2023) 11-24 记 ComputeToken Preview 可取 prompt 的 token 列表。此前日志中 CountToken 预览记录是 token 数与计费字符数量；新接口确实改变观察粒度，但该当窗公告没有新分词机制、模型版本绑定保证或推理行为证据。原说明直链已不可达，不将现代 Gemini 文档移作当时合同；仅为代表性排除，不入选。

## 当窗来源恢复条件

- arXiv 当窗 [CDX](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20231123160000&to=20231124155959&output=json&filter=statuscode%3A200&fl=timestamp%2Cdigest) 返回 98 条存档索引、六种摘要，不是 98 批公告。[窗前段 11-23 17:04:57Z](https://web.archive.org/web/20231123170457id_/https://arxiv.org/list/cs/new) 实取 1,084,736 字节至 #506，页头同 11-23 旧公告。其它变体抽取超时/TLS 失败，窗末全页仍与窗前段日期一致。以官方感恩节延期加原榜联合证实常规批次处置，而非宣称所有回放全部一致。
- Google：以 [实际索引 JSON](https://web.archive.org/web/20231128054533id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json) 对本日做补查，2023 年 522 条、标题主题过滤（Debate、Attention、Memory、Diffusion、Language Model、Video、Transformer、Inference）有 72 条，大表只有年份等字段，无法取当窗日粒度。恢复需该窗的期刊/研究官方逐日条目或可给具名论文的首公开时间；对于 Debate，仅缺该机构当前标签之外的带日期历史原件。上述联合时间只约束 arXiv 公开。
- Seed：[论文类型 1 请求](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 加 `x-tt-locale: US`，HTTP 200、`total=12`、11 条、无后页；按 epoch 毫秒本日 `[1700755200000,1700841600000)` 实筛无行。类型 2 的当前返回 0 不能充当历史博客全量判定。只在差额条目的身份/日期及当时首公开材料出现、或者官方计数解释和可核清单恢复时重开。未把差额放入候选。
- OpenAI / Anthropic / Meta：域名及日/年限定主题补检未定位当窗官方正文；旧 Research 入口 CDX TLS 失败，目前缺当窗目录数据、论文/模型发布的日期原件。各机构独立恢复，不能用 11-21 产品公告、2018 同月日结果或其它当代入口证明历史覆盖。
- DeepSeek / 智谱：两者回查本窗公开提交；DeepSeek Coder 无命中、DeepSeek-LLM 仓创建在本窗之后，智谱定点四份合并如上；需真实历史研究/发布索引或具名的模型与技术原件。两者不以仓库切片替代机构整体。
- Kimi / MiniMax：日期限定长上下文、语音/语言和 API 发布主题没有找到能当窗定时的正文；Kimi 平台 changelog 晚于本窗，MiniMax speech-01 官方回顾仅给月份。需要同期原帖、发布说明、技术文档或发布索引能验证时间及对应机制；现代站点索引代替不了 2023 年内容。混元不作请求。
