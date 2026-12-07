# 2024-10-11 Daily 来源与原件

[日报正本](../../11/README.md)。目标北京时间 2024-10-10，UTC [2024-10-09T16:00, 2024-10-10T16:00)。Git 作者、推送、工件、官网文章及公告的公开角色分别记录。

## arXiv

[原站 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20241009&to=20241011&output=json&filter=statuscode%3A200)实返 72 记录：10-09 的 60 条与 10-10T03:03:00Z 前 5 条旧摘要相同，后一系列从 04:17:33Z 起 7 条为新榜摘要。 [10-10T07:22:07Z 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new)实读 4,981,909 B，SHA256 `a53bf6262aad5cd73f4348df3b225d830472007bc8664579da769f61d8fe655f`。12:55 和 15:55 选定时点重定向给同份 07:22 实体，不能算新抓取时钟；相邻 [10-09T23:55:15Z 原榜](https://web.archive.org/web/20241009235515id_/https://arxiv.org/list/cs/new)仍为 Tuesday。官网实体三栏 941/117/634，无重复身份和缺题摘。以 CL/LG/DC/AI、CV/RO、AR/PL/OS/PF、IR/MA 限项目机制，题名匹配初步线索 340/18/266，明确应用、同族旧正文、攻击、已停身份不需求证细节。宽榜与逐项证据审阅不同。

[DataCite 全类别当窗注册查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-09T16%3A00%3A00Z+TO+2024-10-10T16%3A00%3A00Z%7D&page%5Bsize%5D=1000)实读 1000／907／0，total 1907；前窗 0、后窗 1034。保留它的注册角色，不从月日、作者初次提交或研究索引推断公开。

## 机构窗口和具体恢复边界

- OpenAI 官方新闻的 MLE-bench 页面可直接阅读全文，日期标 October 10，RSS 写 10:00 GMT，此字段不承担确秒或精确发布顺序。N883 是 [2410.07095v1](https://arxiv.org/html/2410.07095v1)实际同日公告原件。机构缺完整独立 Research 切片。Anthropic News/API 有 10-08 和 10-22 的前后可读记录，Research 无同日完整切片。
- Google DeepMind Publications 10-09 的 D-MPC 摘要页只链接下一份技术正文；[N56](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item56)此时实际公开方法。Vertex 与 Gemini 按日附近日志查；未取得 Google Research 完整年内该日目录。已停 OpenReview 原身份保持停止。
- Meta 的 0.0.41 [对应 wheel](https://pypi.org/pypi/llama-models/0.0.41/json)时间 10-10T17:27:30.955616Z 属 BJT 10-11，仅主支作者提交时间在先不能充当当日 release。FAIR 的现研页与工程博文不替本日原刊。Qwen Blog p6、Qwen2.5 与 Qwen2-VL 原项目后继主支、DeepSeek V2 以及 ERNIE [日期过滤](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-10-09&until=2024-10-11)检查精确范围；Kimi 平台日志 09-30→11-04。
- Z.ai 新闻 p3 邻 09-12→10-28。CogVideo [精确 README 补丁](https://github.com/zai-org/CogVideo/commit/da5fc1c1cab3b1451c866b1f9111eeec9d0410e4.patch)只向三个语言 README 加新闻，研究贡献必须回到当前精确版本；先前的 [微调指南](../daily-20241010/SOURCE_EVIDENCE.md)已停登录边界，不再请求。
- [Seed US 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)页 0/20/40/60 论文 19/18/10/0，博客 2/0/0/0。默认口径缺失范围更大。KOR-Bench ID 222 后设目录字段标 10-09，真正原文是本日 N629；保托管页当前索引的角色。Reward-Augmented Data Enhances Direct Preference Alignment of LLMs ID 167 需区分目录、正文与代码的日期；选入或排除以正本为准。
- 百度 [千帆发布史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)明确 2024 年 10 月两行 10-10：SFT、KTO、DPO 新接受 ERNIE-Tiny-128K-0929、单条可 128K tokens，另更新 API 请求基础模型字段。研发日期名后缀不作为新基座发布日期，旧日研究博客仍缺。MiniMax 双语 p8/9/10 各 6/5/0，最早中文 2024-10-23、英文 2025-02；MiMo 初始项目为 2025，混元保持用户停止。


## 原榜筛选与版本裁定

在实际原榜的三个栏目按主题查看标题与相关题摘。全部候选逐一以作者精确正文核，标题高相关但用途窄或版本增量不成立的排除保代表样本。N10、N40、N44 属攻击或规避，保公开身份范围而无方法；N4、N51、N53、N73、N123 仅专业领域应用或本项目未开展的科学用途。N53 标题的呼吸健康诊断并非一般音频编码或训练机制的新证据，未进入应用评估。N36 汇编、N45 综述和 N173 技术概览不当本日独立机制。N751 为同模型视觉读出对照，独立复核确认技术增量，已入正本。N710 是敏感网络代理评价，只留公开主题和范围，不采操作或主动攻击细节。

重点新稿身份取原榜序号及 exact v1。N48 已见 Falcon Mamba 在 8 月的具名公开消息，不凭本期技术报告重新计权重或停止前代码；保能条件化原论文的早晚关系。N56 D-MPC 初遇的机构页面仅给摘要与下游正文。N629 的 Seed 页仅日期字段，视为线索。N617 的 09-12 [PyTorch 作者讨论](https://discuss.pytorch.org/t/distributed-w-torchtitan-introducing-async-tensor-parallelism-in-pytorch/209487)已经公开异步 TP 基础与 Llama 3 7B 对照，正本只收本日配方下 Llama 3.1 多形态报告；不以新稿日期假装此前 TorchTitan 不存在。

定点比对的 Replacement 包括 R1164、R1170、R1257、R1371、R1384、R1456、R1474、R1504、R1514、R1520、R1526、R1546、R1567、R1571、R1590、R1595、R1630。R1170、R1371、R1526、R1546、R1567、R1571、R1590、R1595、R1630 主要为重排和既有方法展示，核心参考如 LayerKV P99 属前版事实，避免新老数字叠加。R1257 的原 v1 已有 k-means、Triton 路由、固定 H100 实验，不能将当前重排说成新放置机制；R1384 的未见任务、扰动 Table 4/5 已存在 v1。R1474 v1 已有稀疏与稠密 E4T1 的比较；R1504 原已列在线／离线、100h监督语料与不同 Whisper 伪标签，当前标题章节变化不自动构成新结论。R1514 与 R1520 基准纠正互相关联，只接受明确恢复的测试指标。R1456 两份 PDF 提取的正文及附录均实读有效段，不能将 2025 v3 视为本窗。

非作者首先校准了 N1、N23、N25、N56、N96 等证据定位与受控数据边界，具体错误均已修。在当前可得题摘、原料中继续按研究合同复核；日期、Books 与实际工件静态核验不代运行或复现。

独立复核补本窗四项实证：R1434 对读 exact v1/v2 后纳入 Turbo/Lite 与新增视觉结果，N600 同模型容量网格与硬件限定，N751 视觉和生成复合诊断，N48 与较早完整作者博文对比之后仅保新训练实证。R1215 的核心 paired KL、奖励反证和主表已经在 v1，未重复收本日方法。

## 非作者定点复核

- [ERNIE 实际默认分支](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2024-10-09&until=2024-10-11) HTTP 200，HTML 156,008 B，原 payload 的 `defaultBranch=release/v1.5`、日期 2024-10-09→11 和 `commitGroups=[]` 同时可见。只补实际所选分支的切片，不能代完整日档。
- [RG-LCD v1](https://arxiv.org/html/2403.11027v1) 与 [v2](https://arxiv.org/html/2403.11027v2) 都已用配对偏好 KL、两侧不同温度与只给二选偏好的专家，Fig.3 和 reward scale/训练轮次主实验均已存在。v2 增伪码 B.3/Algorithm4、重列式子和视觉示例。未恢复独立可归因的新操作或反证，保持关闭。
- [Falcon Mamba 08-12 作者技术文](https://huggingface.co/blog/falconmamba)已公布常数/衰减训练阶段、两套榜和两种 prefill、A10 条件和 H100 生成长度曲线。与本日技术稿的 WSD、真实训练设置和分阶段混合角色区分，旧驱动公开不重计。本日的 T2V-Turbo-v2 arXiv 收论文消融，前期代码 release 的 Git 记录（80cb2ec9…，10-09 UTC 08:11:53）与作者 README 的 10-09 一致。
