# 2023-12-31 Daily：独立首批准入校准

- 非作者：Codex 01a25b22-0d3a-7032-a3dc-dc7be61cbeec。只复核[首批发现](DISCOVERY.md)，不是 §6 签收。
- 窗口是 BJT 12-30，即 UTC `[12-29 16:00, 12-30 16:00)`。[同期官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)无周五 ET 常规公告；这不是全源「零」。重新取得窗内 [03:52:55](https://web.archive.org/web/20231230035255id_/https://arxiv.org/list/cs/new)、[07:31:32](https://web.archive.org/web/20231230073132id_/https://arxiv.org/list/cs/new)、[15:48:07](https://web.archive.org/web/20231230154807id_/https://arxiv.org/list/cs/new) 三份 HTTP 200 原页；三栏均为 Fri 29 Dec，三份同序 754（New 413、Cross 70、Replacement 271）。有真实依据不重筛旧常规 CS 批次；此判断不覆盖站外材料或例外。DataCite 同时间、2312 命名空间的独立重跑返回 `meta.total=0`，只是登记旁证。
- [ChatGLM3 精确提交](https://github.com/zai-org/ChatGLM3/commit/6d3a5c749804f8cf9ddd68858f2332f2ba00e81c)页面 author/committer 同为 12-30 13:24:37 +08:00。原 patch 仅三处文件：新 Compose 配置、示例依赖和根依赖；GPU 预留、本地权重和 embedding 挂载、启动依赖是现有示例的交付变化，并无推理、调度、授权或隔离机制证据。接受代表排除；不宣称容器成功运行。
- [Seed API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)加 `x-tt-locale: US` 后实得 11 条、`total=12`、`has_more=false`，最新实际对象是 BJT 12-12 的 Vista-LLaMA。缺失对象需可日期定位的原件，不由空博客/返回差额推出全站零。[千帆 changelog](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)十二月末最后一条为 12-29；明示的格式与移动端变更不得移入本窗。这个表不代 ERNIE 研究归档。

## 来源恢复勘误

原发现记录中的 7 个 exact CDX 503 在独立重试均改为 200（同样是 UTC 12-27 至 12-30、单路径、状态 200 过滤）。Anthropic index、DeepMind discover/blog、Meta blog、MiniMax 根路径、旧 ERNIE 博客路径无记录；限于这些路径与索引，不是活动零。其余两项已实际解压与读取：

- [OpenAI 20231227091543](https://web.archive.org/web/20231227091543id_/https://openai.com/research) 是真实 Research index，能读出 Weak-to-Strong Generalization 和显示的 12-14；快照在本窗之前，不能作本窗覆盖。后续需本窗或能界定本窗的同期官方目录，或有本窗日期的具名原发。
- [Moonshot 20231228091042](https://web.archive.org/web/20231228091042id_/https://www.moonshot.cn/) 是本窗前的 Moonshot AI 首页壳，只有元信息及 JS 引用，未提供可读同期事件目录。若有同期文章正文或日期索引再重开；首页 HTTP 200 不算事件覆盖。

首批无须强补拟入选。原捕获失败已具体收窄，不应再以统一「CDX 503」作两个来源的终态理由；其余作者侧可执行任务和最后独立覆盖复核未闭合，不签 §6。
