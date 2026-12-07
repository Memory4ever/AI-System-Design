# 2024-09-07 Daily 原始入口和停点

北京时间筛选 2024-09-06。起止原则、来源频率与独立复核以当前三个合同为准。目录取当前可读形态，只有日期能定位到目标段时才据此作出当日判断。执行与格式校验见[正本](../../07/README.md)。

## 机构来源核查细目

- `SRC-OPENAI`。Research 和 Research News 是当前动态精选；API 实读 2024-08-29 Assistants 文件检索更新，下一可见为 09-12 o1。两种入口回答不同覆盖问题，现代精选不能补成历史 Research 当日正文。
- `SRC-ANTHROPIC`。原 Research、News 筛选入口均有正文；09-03 外部合作与 09-04 Enterprise 可识别，未算 09-06 发布。News 的对齐标签查询范围不等全新闻，依目录可见范围保留历史缺口。
- `SRC-GOOGLE-AI`。DeepMind Publications p4 可见 Vizier 08-21 与 09-07 Model Arrows；Google Research 2024 年筛返回 730/49 的展示字段，卡片不能判公开日。各 Gemini 渠道的具名 08-30、09-03 和其后更新仍在邻近日期，平台月段未指向 09-06 新机制。AlphaProteo 的作者日期 09-05，且具体生物应用在本项目范围之外，未用方法细节。不打开既 stop 页面或同身份替代入口。[Gemini API](https://ai.google.dev/gemini-api/docs/changelog) · [Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)
- `SRC-META-AI`。Blog p10 08-29 Llama 下载量→09-18 Together。AI Research 仅选编。Llama Evaluation Research Grant 是当期申请时限，页面的 09-06 11:59pm Pacific 截止对应次日北京，且非评测新实现。
- `SRC-QWEN`。Blog p6 的 Aug 29 `Qwen2-VL` 与 Sep 19 `Qwen2.5` 横跨本窗，实际该段没有 09-06 项；未用现代 repo 别名构成旧版本更新。
- `SRC-DEEPSEEK`。API 09-05 同一 V2.5 的 Chat/Coder aliases 是前日发布。官方 X 09-06T12:02:28Z 重述同模型和下载入口。HF 对象 `83646f4f` 09-05T09:30:06Z、权重 `a05fd5f7de` 12:13:09Z，后续 `cb6425f692` 的 tokenizer 修改 09-06T05:04:45Z。随后 `5941330609` 05:41:13Z、`594d86b17c` 10:31:18Z、`24b08cb750` 10:33:25Z 为 README 记录。比较 tokenizer 结构，BPE 词表、merges、normalizer、前后处理器、decoder、两个原始 token 都不变。新增 IDs 100002–100017 属明示的添加 token；新增 `<|EOT|>` 标记 special，其他新增项不等于服务端工具许可。两个 tokenizer_config 字节相同。官方博客发帖没有引用这一对象或状态快照，故不能给 tokenizer 修改下首次公开日的断语。精确重开条件见正本 §5。[09-05 发布](https://api-docs.deepseek.com/news/news0905) · [09-06 作者动态](https://x.com/deepseek_ai/status/1832026579180163260) · [HF 版史](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commits/main)
- `SRC-MOONSHOT`。当前 Kimi Blog 在 2024-09-02 Unreal5 后跳至 2025-02-17 的产品条，GitHub 是现代项目索引。联网搜索仅见 2024 年 9 月的日期化月条；旧作品页的站点验证已由前一批日报记录，本窗不重试。媒体约 09-12 的旁证没有首发日期及精确接口资格。[旧月度条](https://platform.moonshot.cn/docs/changelog)
- `SRC-TENCENT-HUNYUAN`。用户全源及已识别同身份停止，没有访问或补检。
- `SRC-ZAI`。新闻 p3 从 08-19 到 09-10 不含 09-06 项，研究页为晚到选择。GitHub 正常 PR 页面已保存一方 `relative-time=2024-09-06T09:38:36Z`，原 PR 文件页与 exact head 和 parent 代码对比给出 `freezeV: bool` 与 vision 参数 `requires_grad=False` 的真分支。次日 merge Python 和该 head 等字节；样例文件后来新增 `freezeV: True` 的渠道日期由下一份报告核验。REST GET 本次返回 `403 rate limit exceeded`，沿用已独立取到原生 GitHub PR 网页及 exact snapshots，没有之后的 REST 重试。[PR](https://github.com/zai-org/GLM-4/pull/550) · [Files](https://github.com/zai-org/GLM-4/pull/550/files)
- `SRC-BYTEDANCE-SEED`。英文 Paper API `article_type=1&publish_year=2024&order_desc=true` 读 `page_token=0/20/40`，实际 19/18/10，对 `total=52` 给 47 条，页尾停止。08 月过期与 09-03 天体测量、09-13 下一可见论文定位此段。Blog 使用 `article_type=2`，2024 返回 10-11/12-12 两条，后续同参数 token 20、40 无条；不把 `total=31` 字段解释成当年两条已完整。
- `SRC-BAIDU-ERNIE`。ERNIE 中文 Blog、sitemap 仅后到可读范围，官方 GitHub Releases 未返回版本。09-06 11:45:40 向量数据库讲座回顾已有 Puck、代理管理/数据节点、高可用和统计驱动的前中后过滤，未披露新实现或切换决策。作者 2024-03-20 VDB 1.0 已发布标量及向量混合；同类既有产品页及对照表不给该演讲一个新增发布版本。另一个 H5 智能家居接口同日修订给已有流程，不涉模型机制。[旧 VDB](https://cloud.baidu.com/doc/VDB/s/Wlr8wp591) · [当日资料](https://cloud.baidu.com/news/news_3f534172-2ae4-4feb-9a5d-f36db86e2c56)
- `SRC-XIAOMI-MIMO`。首代项目和 exact v1 在 2025，无 2024 该来源。
- `SRC-MINIMAX`。中英文 Blog、GitHub 组织、Agent Blog 读取现有项。第 9 页为后到历史内容、第 10 页中英文列表均 `data=[]`、`hasMore=false`；仅定点 08-31 Video-01 主公告与较晚 API，当前目录缺日期段。
- `SRC-OPENREVIEW`。论文作者精确稿或会议组织方稿够用，无触发；已有用户停止身份保持停止。

## arXiv 公告原件与核验范围

[选定 20240906015325 捕获](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new) 指向 `arxiv.org/list/cs/new`，回放 header `memento-datetime=Fri, 06 Sep 2024 01:53:25 GMT`。完整 HTML 1,655,167 bytes，SHA-256 `1282343e6683546a3fe16f0025e27a031de5a85efd1a3744bf7c1cc8ee3b69ad`，包含三栏完整原始条目与闭标签。以原页面表头及 318 / 42 / 205 三栏数量逐栏解析。通用不定点回放返回 429 后停止该入口；馆藏清单上的精确 memento 有直接成功原件，未请求账户或绕过站点验证。另一个晚捕获未成功，不能用于推断两者逐字相同；公告角色已证且内容已回读。

[DataCite 区间](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-05T16%3A00%3A00Z+TO+2024-09-06T16%3A00%3A00Z%7D&page%5Bsize%5D=500) 实读 484/484 独立 DOI，包含 CS 以外；仅给注册区间旁证，不把它当本窗全部文章数或代替 Replacement 的 exact 版本史。首发以官方公告条与具体正文组合，另有先发信号时核一方早稿或工件。arXiv 的 09-05 提交元字段不能单独用于北京公开日。

## 请求回执索引

以下字节与 SHA 对应 HTTP 内容（非 gzip 包装体）；候选原文位置另见 [PAPER_NOTES](PAPER_NOTES.md)。

| 入口 | 响应结果 | 原件 SHA-256 |
| --- | --- | --- |
| [oai](https://openai.com/research/) | 200，399880 B | 5f22343893d052f2a2f8ca9bc3afe7f7324adf33da1494638845caf284cc8bef |
| [oai_api](https://developers.openai.com/api/docs/changelog) | 200，589096 B | 162f081b34becbb11a479cf1d04ed04a29a97553dae74806da37f48c47fb5ebb |
| [ant](https://www.anthropic.com/research) | 200，365129 B | 6425cc97d7b7c92688fc222eda803d5ff5c2d6bf913ca5422bc676203e7ff7d6 |
| [ant_salesforce](https://www.anthropic.com/news/salesforce-partnership) | 200，150974 B | 3801e4548a26098ba77d48e172a1c89e22b485a91db5c1343e2f8a3a7df42de5 |
| [dm](https://deepmind.google/research/) | 200，211172 B | 0f72f1ad4d398bee7170677677d066df14b3fb82c999d4ce5ffe58a04cb20bbd |
| [dm_index](https://deepmind.google/research/publications/page/4/) | 200，143554 B | 4bb445721371f818fd76444fdcea7233f587557d48fe403a40ccebe9d91186af |
| [dm_news](https://deepmind.google/blog/page/9/) | 200，179906 B | c7ba681764e2db7234db9f243bf2d85ab09231219c8c7b16f8fd759cdbe1cf84 |
| [goog](https://research.google/pubs/?category=2024) | 200，337715 B | 4ce89b1f4ac1e8b925fedd35e38fe4cbe152a1ee1f7726eef22b683a5ebe8442 |
| [meta](https://ai.meta.com/research/) | 200，1153363 B | 0acaa42c6175d23a531b02bafe705dac77e4c2ce76a127f6230ae60b7f51f32b |
| [meta_blog](https://ai.meta.com/blog/?page=10) | 200，212517 B | 8b8def196b39b4309cb7fd3d26585d35e43d0eb8c8dc29bc148c92bd4eaf9dc9 |
| [qwen](https://qwenlm.github.io/page/6/) | 200，17017 B | ffc02f54396af3aa98aec622a118f5adeeb64d4e11da78f003b0c28d14ab4e3f |
| [deepseek](https://www.deepseek.com/) | 200，115941 B | 3b248d5babf52e4ab2606b8e6fae8208dc9f5a65a0e0a39735fb83333586e8b9 |
| [deepseek_api](https://api-docs.deepseek.com/updates/) | 200，57661 B | f77ac5b7416db948e1d7ec5eebfa8460528d1d8b0794eef8bc59c7aa6bd0a466 |
| [deepseek_v25](https://api-docs.deepseek.com/news/news0905) | 200，28940 B | c2558822fd040a756e3ea618d1696c5be9be01999264ce2af689f302a4c8641b |
| [moon](https://platform.kimi.com/blog) | 200，13388 B | 77654f9e56dd34ab8213fb9092fc1d82cc4719375bf910a16182c59ff53654c5 |
| [moon_gh](https://github.com/MoonshotAI) | 200，266974 B | afef106263f84c64198c3ad439705b7ceaaeea19f861300490c6f800c85e2da0 |
| [zai](https://www.zhipuai.cn/zh/research) | 200，1164516 B | cf8a0649e999a06467ed1c356db90c7db7e2110a404bc0756eff4bffa5f439fa |
| [zai_gh](https://github.com/zai-org) | 200，231523 B | 48e15b8816791c663159dd59c2adba66c31587fd13a8858e02bb445a5e403f31 |
| [zai_notes](https://docs.z.ai/release-notes/new-released) | 200，110828 B | aeae7bf01edf94e1244dff20b6932f4df34fdcf0e2849786e142731e1dbbfa45 |
| [seed](https://seed.bytedance.com/en/research) | 200，303083 B | d778822d56a81e738956d4340aa30fed79bc27e9fc0e8e5ff011d45f64f635e8 |
| [seed_pubs](https://seed.bytedance.com/en/public_papers) | 200，369853 B | 8d8436902ca92a3b7504f9b84ac9d8483e0f8401ecfea62328222148a07dba06 |
| [seed_gh](https://github.com/ByteDance-Seed) | 200，254120 B | 3736fdd59d1112d0db95b4cafa707f0754731cdafe3b08fa149a53cc02640ccf |
| [baidu](https://ernie.baidu.com/blog/zh/) | 200，20400 B | cb2ca8428b19f5ec422c10256910f5b5b62ae967e7134d005302ff87204ebab8 |
| [baidu_release](https://github.com/PaddlePaddle/ERNIE/releases) | 200，183317 B | 4d28bef08c3cf63cd1a2d6d741c9893df4d0f2eb77eace2e2c393438995decc1 |
| [mimo](https://mimo.xiaomi.com/) | 200，58220 B | 893631c02d4a66962114a8149ba61643834113c0de8ccd9be10fe548aa83b1c9 |
| [mimo_gh](https://github.com/XiaomiMiMo) | 200，252345 B | d18288a1de5cfdcf31d5fc62ae09e98223c222f62429f9be13ec2e9fedbac67d |
| [mini](https://www.minimax.io/blog) | 200，133530 B | 9b29cfc9dd6bb51a2b0e11a2ee08fb04dc222bebd5585e7ffe94a7ee277bc8a3 |
| [mini_zh](https://www.minimaxi.com/blog) | 200，145137 B | 1c640e9cb1f7c3aae8a438b3c14528d5eed28f0b72ace6cdaea50bbc6804e0be |
| [mini_gh](https://github.com/MiniMax-AI) | 200，253266 B | 2a0479f962dda00bae7f023e7e704c410208ff1c4ccfdd58a97bf59b4a4b97c9 |
| [mini_agent](https://agent.minimax.io/docs/techblog) | 200，129504 B | 20f323b9a3661180ba52bbfd8e0e46783cb39bdf260026b34d32c7719d3d1945 |
| [official_2025_sched](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) | 200，2428 B | 096fa398367e8b1c27600f805309fb7b70145d4b3115bac0f91c5f730fa1efb1 |
| [seed24_1_0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) | 200，51518 B | ed81bd18e4e54f55eb59d20464677e22e29b58a0fe92c031c0c29e0986d8f73e |
| [seed24_2_0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) | 200，2977 B | 328cbcd70eac4cb530aa6971119ad49501ed7caf9d78729b8422fa7753e10339 |
| [seed24_1_20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) | 200，51611 B | 787fe7e8c1f756d062e40a1a87ac07b6510633ca6c78e23fbd0df04c90ba08c9 |
| [seed24_2_20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true) | 200，104 B | 536110fd579160920e18732a4b23fb826cff29a4e91877cc16cb636ae5411502 |
| [seed24_1_40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true) | 200，27589 B | 83aef1396bca2f79f7ac53bdec1138fabfeafbe99f45deb414a2f23b1d8d3b52 |
| [seed24_2_40](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=40&count=20&order_desc=true) | 200，104 B | 536110fd579160920e18732a4b23fb826cff29a4e91877cc16cb636ae5411502 |
| [oai_news](https://openai.com/news/research/) | 200，388871 B | 70bad39f91ac1156a67e0282778918794b5213f137db85fe331291307c95f569 |
| [ant_news](https://www.anthropic.com/news?subjects=alignment) | 200，344010 B | b384e72509e0ebbf8c225562b9388ecdb89e3990d191419a273561d106140af8 |
| [ant_enterprise](https://www.anthropic.com/news/claude-for-enterprise) | 200，544184 B | 8b341fbb0b892e0ffd37aa44dd55477cba3841106b9537bd8ef238d337f4529b |
| [zai_news](https://www.zhipuai.cn/zh/news?page=3) | 200，1761190 B | 6daf1b402d800879143cbb3e9b49bb7d68dd03108d4214d19d71e07af025b88e |
| [mini_news_zh](https://www.minimax.cn/api/news?page=9&locale=zh) | 200，3909 B | 73b4f65232ae565e4c4f1f70ade3793d475c538467f78383dae46c04c97d2df6 |
| [mini_news_en](https://www.minimax.io/api/news?page=9&locale=en) | 200，2211 B | 4dd78f6d841f42581e2377c0f91139a1ef1ca7ddee43f77c9568997324fe38ec |
| [mini_news_zh10](https://www.minimax.cn/api/news?page=10&locale=zh) | 200，47 B | 98ced9c4565f53e8781a260b234b0f10e4be4eb5cdce86b04b871133a3c98f9c |
| [mini_news_en10](https://www.minimax.io/api/news?page=10&locale=en) | 200，47 B | 98ced9c4565f53e8781a260b234b0f10e4be4eb5cdce86b04b871133a3c98f9c |
| [moon_release](https://platform.moonshot.cn/docs/changelog) | 200，168284 B | 5a97a7cc813208b6d399463c4cdb9cf60cf47aed249a5a2e489b696a28dfb22c |
| [baidu_sitemap](https://ernie.baidu.com/sitemap-0.xml) | 200，3950 B | 5cdbeb2894418a5b589b8aa4d943561140dac2db1660271af9e09ce9fa699e3d |
| [arxiv_cdx](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240906&to=20240906&output=json&filter=statuscode%3A200) | 200，16619 B | b3cb5777334729bae8e412a614232253589a17511fbba0ac519ddb564aa7f09c |
| [arxiv_available](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20240906073000) | 200，249 B | a1024663a10fbc425b63ab75ac0e5dc7dafd5d8d236dddf89c0dcd5c08fbd51f |
| [arxiv_replay](https://web.archive.org/web/20240906073000id_/https://arxiv.org/list/cs/new) | HTTP Error 429: Too Many Requests | — |
| [arxiv_dc](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-05T16%3A00%3A00Z+TO+2024-09-06T16%3A00%3A00Z%7D&page%5Bsize%5D=20) | 200，78315 B | afe3c6789b9ef27a529a1289e2b23d1725d9d44f9cc95188b91e86a5a577ccc4 |
| [replay_after_boundary](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new) | The read operation timed out | — |
| [replay_late_changed](https://web.archive.org/web/20240906134003id_/https://arxiv.org/list/cs/new) | The read operation timed out | — |
| [deepseek_hf](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5) | 200，9022 B | dc3ca28e3b1b00dbd1f48bae71ad42ce8040df18d90de0b8116fdcfe7e77f2f2 |
| [deepseek_hf_commits](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main) | 200，2148 B | d925ade3a4b207756340adad35c3df710d6439ae91f2c98716207ce3d0b6ac1a |
| [baidu_vector](https://cloud.baidu.com/news/news_3f534172-2ae4-4feb-9a5d-f36db86e2c56) | 200，94658 B | df27ff89da7063567de3c3d4daf675f4e53ce838dfab570676f835587c063cb8 |
| [baidu_h5](https://cloud.baidu.com/doc/SHC/s/4lyqznzp2) | 200，49828 B | 8091cc9aadf4890e0b19315cea247d3aecd5d3224db7b6ef5caef248ed91fc28 |
| [mini_legacy](https://www.minimax.io/news/video-01) | 200，87488 B | b369fc5f6405c102a5ce733db0025c8607a7a37df0f9a506b978a15194248e13 |
| [mini_api](https://www.minimax.io/news/video-generation-api) | 200，86688 B | 3e6a1157fcf91aa7c0c9e0481a76b71bd9f7ed348102583e45eafc0200336eda |
| [meta_grant](https://dev.meta.ai/llm-evaluation-research-grant) | 200，447284 B | d80dfbdbc6b40afbd69771f750beace228b7884e302bba14b07edfe723a05e3d |
| [moon_exact_log](https://platform.kimi.com/blog/posts/changelog) | 200，14815 B | c1f926c42ed974e447946b4332166151adf20a991891aaac48dc63354c3a534b |
| [arxiv_dois_all](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-05T16%3A00%3A00Z+TO+2024-09-06T16%3A00%3A00Z%7D&page%5Bsize%5D=1000&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cdates%2Ccreators%2Ccreated%2Cregistered%2Cstate) | 200，964720 B | c0c3f254c14477b405972de143801eef28ecc44371714bd88273997543e5fb15 |
| [arxiv_dois_scope_probe](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-05T16%3A00%3A00Z+TO+2024-09-06T16%3A00%3A00Z%7D+AND+%28subjects.subject%3A%22Computation+and+Language%22+OR+subjects.subject%3A%22Machine+Learning%22%29&page%5Bsize%5D=1000&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cdates%2Ccreators%2Ccreated%2Cregistered%2Cstate) | 200，157830 B | ee6e3c75a8c00bc149e7a23b49fce1daa21bf4fede72fb93b8d26e3300f11cf1 |
| [token_pre](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/raw/a05fd5f7de7b873944d01cb0270caedd53e07570/tokenizer.json) | 200，4607451 B | 41f3bf64213da8c012d8bd0871a58a1fdf70463e8f08f110ddbb1082f529f669 |
| [token_after](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/raw/cb6425f69260afb743849293efaa2095e5749bc9/tokenizer.json) | 200，4610628 B | 091b9dadb9845f0e8386c38bdb87e98db8adc7b0aacf36cb9257c00d0a668714 |
| [card_base](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/raw/a05fd5f7de7b873944d01cb0270caedd53e07570/README.md) | HTTP Error 404: Not Found | — |
| [card1](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/raw/594133060912426e0f00183c2c776d279f765fed/README.md) | 200，12279 B | 242c33a834921b8e095cc746daa3ab2361ea471f138956116b955bc57ed25a25 |
| [card2](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/raw/594d86b17cb588aea08af2783b23d931f7c3775d/README.md) | 200，12979 B | af1dcbbef31c7f5bac8a23d766c064e55d2d232afa356e381b8dc728d3185a2f |
| [card3](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/raw/24b08cb750e0c2757de112d2e16327cb21ed4833/README.md) | 200，12980 B | a3e6d934a9d55fd582d839ed2f5bf06fa5795c41faaef43337c27ec512593462 |
| [tok_patch](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commit/cb6425f69260afb743849293efaa2095e5749bc9) | 200，230364 B | 19ee455000b995c8b9ab6ac101737c683d04588199f9030569882efdb61e9e88 |
| [glm550](https://api.github.com/repos/zai-org/GLM-4/pulls/550) | HTTP Error 403: rate limit exceeded | — |
| [glm550files](https://api.github.com/repos/zai-org/GLM-4/pulls/550/files) | HTTP Error 403: rate limit exceeded | — |
| [x7timeline](https://huggingface.co/api/models/Salesforce/xLAM-8x7b-r/commits/main) | 200，5138 B | e3ff6cffb0e67c1c5d55bcd754b15715e169a74b973b733b1b654815c4d0fe35 |
| [x22timeline](https://huggingface.co/api/models/Salesforce/xLAM-8x22b-r/commits/main) | 200，8737 B | f70115935e1417d03a4a53659a674ff9a4b64eefa95da2d6d6632c9ac32f3f64 |
| [xlam_ago](https://arxiv.org/html/2402.15506v1) | 200，147054 B | c024a7d2c7587b7d6fcd3775c46a8192b1db7dd7eb90461015a867389905c387 |
| [xlam_apigen](https://arxiv.org/html/2406.18518v1) | 200，479824 B | fa1bb0d27e30b34f0758703ecc70d3eb3994ccbd9e3280b52c15a2e808cbf1b3 |
| [kdd_03563](https://genai-evaluation-kdd2024.github.io/genai-evalution-kdd2024/assets/papers/GenAI_Evaluation_KDD2024_paper_18.pdf) | 200，6936712 B | 4c3d0230fbf7cbb7e85b4f0e359f43b2e0a1bda7262e8d2ae8f4d3a412360e5a |
| [config_pre](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/raw/a05fd5f7de7b873944d01cb0270caedd53e07570/tokenizer_config.json) | 200，3147 B | 7c27c2cfa64391161949fc0e60e35047b9e8ef7504d0d5f5696435a24a059911 |
| [config_after](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/raw/cb6425f69260afb743849293efaa2095e5749bc9/tokenizer_config.json) | 200，3147 B | 7c27c2cfa64391161949fc0e60e35047b9e8ef7504d0d5f5696435a24a059911 |
| [rovi_proj](https://rovi-aug.github.io/) | 200，25449 B | 6b909d616b5b304f2c44e783b0a01942e29d1e5013fb74a0d4c39ea4efe71e1e |
| [lex_repo](https://github.com/YunzeMan/Lexicon3D) | 200，244630 B | 9eb9f1410f457c2081cc6ace3a1661cbafde39131cf4facca6e98b635222902f |
| [dc_ecva](https://link.springer.com/chapter/10.1007/978-3-031-73247-8_26) | 200，334257 B | e4b3f340ab3dda95b7bbde79b8b5cfc879e40b9d1a1805f9f2cb3e0879f1d481 |
| [baidu_vdb_orig](https://cloud.baidu.com/doc/VDB/s/Wlr8wp591) | 200，159803 B | 52fac7928d830139137cea929fed54a353295d186afd36265dace4fcb8e8a740 |
| [baidu_benchmark](https://developer.baidu.com/article/detail.html?id=3307964) | 200，160450 B | 0d3379ec337d004834966615e9924ea22a89a0cf4b403fed3d9e7c248b577eba |
