# 2024-09-12 Daily 来源与原件

北京时间 2024-09-11 单日调查。原始来源分组、主题筛选和版本去重按当前合同执行。原件日期字段与实际呈现范围分别使用。见 [日报正本](../../12/README.md) 与 [论文处置](PAPER_NOTES.md)。

## 可见来源和停点

- OpenAI Research 动态精选与官方 API 08-29→09-12 片段能定位版本。o1 官方页 09-12，不能当 09-11 先发结果。Research 09-11 日档缺失。
- Anthropic Research 和 News 当前入口 200。目标日前后 News 历史馆藏索引仅返回 `20240912123001` 的一条成功捕获，不能当 09-11 当日档。Enterprise 原文日期 09-04。新闻舆论与已知工作空间不重复记。
- Google DeepMind 选编与 Google Research 年筛页面 200，精选/年筛没有可重建目标日的完整发表字段。NotebookLM [作者文](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)端 `datePublished` 和 `article:published_time` 为 `2024-09-11T16:00:00+00:00`，北京时间 09-12 00:00；只有这一具体可验角色被路由下一窗。Gemini API 及 Vertex 仅定点查紧挨目标窗的更新。已明确停止的 Google OpenReview 项没有再次访问。
- Meta 的 Research/Blog p10 当前可读，技术日档不连续。[制冷作者页](https://engineering.fb.com/2024/09/10/data-center-engineering/simulator-based-reinforcement-learning-for-data-center-cooling-optimization/) `datePublished=2024-09-10T16:00:31+00:00`，虽 HTML 行标签 Sep 10，换算北京时间属本窗。作者干预目标是数据中心 HVAC 冷却设备，闭环不是 AI 训练/推理或资源调度机制，不因其用了 RL 升为候选。
- Qwen Blog p6 直接跨 08-29 和 09-19。DeepSeek 官网/更新与 HF exact 版史可定点分开 09-05 模型、09-06 tokenizer 对象和不同接口；未找到支持本日独立重发或版本变更的公开角色。
- Kimi 历史日志直接标 2024-09 月，Kimi Blog 08/09 月至 2025 春目录分隔，GitHub 当前组织不能确认当时接口日期。前次一方文章遇验证已停止；本日没有访问同身份或认定 09-11 已公开。
- 腾讯混元所有入口及同身份保持用户停止，未请求。
- 智谱 News p3 把 09-10 的合作/称号与 09-12 的视频通话/GLM-4-Plus KDD 新闻夹住。后者会涉及一期 08 月公开日期及平台产品角色，只留次日线索，当前 Research 与 API 日志缺 2024 当日技术对象日期字段。
- Seed 英文 UI API 使用 `article_type=1/2&publish_year=2024&count=20&order_desc=true`，页标 0/20/40。论文三个响应均无 `sub_article_list`、`total=52`；Blog 实回 2/0/0 与 `total=43`，且首批有本地语种页未发布标题。未将 0/52 或总计拟作日期覆盖，候选每项核明作者原公告。
- 百度 ERNIE 现代技术博客、sitemap、原组织 Releases 正常可读但不组成目标日档。MiMo 原始项目起自 2025，本窗不适用。MiniMax 当前中英文博客与 Agent 技术索引，新闻 p9 中英文各 5 条、p10 均返回无条，08-31 `Video-01` 与更晚 API 可按身份回读，但组成不了 09-11 的当期产品/模型原始记录。
- 未触发 OpenReview 补查，以往的站点环境验证停点及用户已停身份继续停查。正式会议具名事件从官方发布者/DAC 或作者机构件定点核，未扫会议档案全年度。

## arXiv 原榜

[官方 `cs/new` 位于 20240911015727id_ 的捕获](https://web.archive.org/web/20240911015727id_/https://arxiv.org/list/cs/new)，HTTP `memento-datetime Wed, 11 Sep 2024 01:57:27 GMT`。实际 HTML `1,927,706` 字节，SHA-256 `83919cac937b8b546c78d66a1f1636da174157ec0e7e95f04382c475f25dee1f`。检验了 355 New、62 Cross、243 Replacement 三个实际列表与闭标签。此 01:57 版本的馆藏 digest 系当日 01:57–07:29 较长的连续布点之一；早间另一个 digest 未用来覆盖此份，日期角色以可读原页为准。[馆藏索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240911&to=20240911&output=json&filter=statuscode%3A200)

[发行方 `arxiv.content` 区间登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-10T16%3A00%3A00Z+TO+2024-09-11T16%3A00%3A00Z%7D&page%5Bsize%5D=500)按 UTC 半开边界实际读两页 500＋337，共 837 个去重 DOI。含 CS 以外，辅助验证发号而不换算候选数量和 Replacement 的版本相等。候选以来源频率的选题范围从标题定位、再读必要摘要和 exact 方法；没有对非主题的原榜目录作逐项要求。

## Pixtral 发布和安装工件

1. [PyPI 1.4.0 元数据](https://pypi.org/pypi/mistral-common/1.4.0/json)列 wheel `mistral_common-1.4.0-py3-none-any.whl` 于 `2024-09-10T22:20:09.300776Z`，原文件 `6,013,815` B SHA `5e2a13a039e2f4b25c3cef66a7b1ca3deabb2af04250ecf2a9ae9c18215eaec3`。源站时区转换后是 09-11 06:20:09。读取 zip 中消息、multimodal tokenizer、base 和 tekken 具体字节。GitHub release 元字段 `2024-09-10T22:44:19Z`，文档描述加入图像支持，但可见同名 raw tag `protocol/instruct/messages.py` 字节与旧 1.3.1 对照相同（MD5 `0f29100df1ab30735d85cc7e564ff174`）。因此把实际 wheel 而非源码路径的当前表象用于发行代码判断。
2. [Mistral 作者帖](https://x.com/MistralAI/status/1833758285167722836) HTML 元字段 `2024-09-11T06:43:39.000Z`，含文件集公开入口与 infohash `7278e625de2b1da598b23954c13933047126238a`。它给权重及配置发布身份。同期社区镜像的初始上传提交 `8cf47743` 为 2024-09-11T07:52:57Z，精确 `params.json` 与同期 README 校验列、后到官方 Hugging Face 对象 `a9da202d8e` 的配置等字节。没有下载或运行权重，没有作整模型字节等价或性能结论。`params.json` 给 `vision_encoder` 的 `patch_size=16`、`image_size=1024` 等固定配置，图像运行时边界以同日 wheel 为准。
3. [09-17 作者 API 公告](https://docs.mistral.ai/resources/release-notes/2024-09-17-pixtral-12b-and-mistral-small-2409-release)与[后到技术博客](https://mistral.ai/news/pixtral-12b/)作为另一个技术/服务渠道角色，不倒填本窗。提交日期和验收结果不跨角色使用。

## 直接请求索引

| 入口 | 实际响应 | HTTP 正文 SHA-256 |
| --- | --- | --- |
| [arxiv_cdx](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240911&to=20240911&output=json&filter=statuscode%3A200) | 200，16340 B | 4f260bb55014485b582af97b90690bbaa4dab943dd80795840803317dbc88ddf |
| [arxiv_available](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20240911073000) | 200，249 B | f71cf03374f2bdbde5295f9d68833a61cfc8047aea511229d16616291cc57056 |
| [arxiv_dc](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-10T16%3A00%3A00Z+TO+2024-09-11T16%3A00%3A00Z%7D&page%5Bsize%5D=500) | 200，2085796 B | d34cbc10061c7ae8d3a86d56647d0b8be78a13e84d7e1cd4eeac8cbf3aaa4935 |
| [oai](https://openai.com/research/) | 200，399880 B | 112c39e8217968cf029d9938c90068f0acd8ed1a3f4ca28e5cfceaa77e11dc7a |
| [oai_api](https://developers.openai.com/api/docs/changelog) | 200，589096 B | 162f081b34becbb11a479cf1d04ed04a29a97553dae74806da37f48c47fb5ebb |
| [oai_release](https://openai.com/index/introducing-openai-o1-preview/) | 200，397446 B | 9a8493efaa11a437f1af27e5f235ee2347bff2264804344f1ebb79994bd16fc6 |
| [ant](https://www.anthropic.com/research) | 200，365129 B | 6425cc97d7b7c92688fc222eda803d5ff5c2d6bf913ca5422bc676203e7ff7d6 |
| [ant_news](https://www.anthropic.com/news) | 200，344010 B | b384e72509e0ebbf8c225562b9388ecdb89e3990d191419a273561d106140af8 |
| [ant_workspace](https://www.anthropic.com/news/claude-for-enterprise) | 200，544184 B | 94f0f417463609e57f49c14492891a1f8a805ccff55e7634ca6a19cea98fbc1e |
| [dm](https://deepmind.google/research/) | 200，211172 B | c045840003293647d133acfde4316bb0b780d41ba2bbcc6d0d84c5556ffcffe2 |
| [dm_index](https://deepmind.google/research/publications/page/4/) | 200，143554 B | 4bb445721371f818fd76444fdcea7233f587557d48fe403a40ccebe9d91186af |
| [google24](https://research.google/pubs/?category=2024) | 200，339231 B | 686caa748a70b64c09049013dd5db454654cc7ce37efbe07438669c53cbf3c64 |
| [google_notebook](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/) | 200，355037 B | 521725bfc7ccc054fc6e65000a2bbe6788a807c8db7bc3f0c1367979755408b8 |
| [google_gemini_api](https://ai.google.dev/gemini-api/docs/changelog) | 200，113157 B | 956d5c5a9cf92cc9c79014b878f6ba731cb0be9756edcf598973b91412b6318a |
| [google_vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 200，312664 B | ca4cbef2c2fbfc7a2c8b31923f0723fa1dd3f375dae7c17a4f7d55f25d1233f0 |
| [meta](https://ai.meta.com/research/) | 200，1153720 B | b1a3acd151f4ef6fb33fca2a34d5cfd98ab565b98c07ddee06b361ebc1f99fba |
| [meta_blog10](https://ai.meta.com/blog/?page=10) | 200，212370 B | ac605bf46f1dd68f6196ef255684664d553a2dd332a3d08571743693309b72cd |
| [meta_engineer_2024](https://engineering.fb.com/2024/09/) | 200，64317 B | 09e0e5c5c8d0eb035145d862ba2c2ee1de2851eef2446b44de80777f44777f86 |
| [qwen_p6](https://qwenlm.github.io/page/6/) | 200，17017 B | ffc02f54396af3aa98aec622a118f5adeeb64d4e11da78f003b0c28d14ab4e3f |
| [deep_api](https://api-docs.deepseek.com/updates/) | 200，57661 B | f77ac5b7416db948e1d7ec5eebfa8460528d1d8b0794eef8bc59c7aa6bd0a466 |
| [deep_home](https://www.deepseek.com/) | 200，115941 B | 3b248d5babf52e4ab2606b8e6fae8208dc9f5a65a0e0a39735fb83333586e8b9 |
| [deep_v25_timeline](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main) | 200，2148 B | d925ade3a4b207756340adad35c3df710d6439ae91f2c98716207ce3d0b6ac1a |
| [moon](https://platform.kimi.com/blog) | 200，13388 B | 77654f9e56dd34ab8213fb9092fc1d82cc4719375bf910a16182c59ff53654c5 |
| [moon_gh](https://github.com/MoonshotAI) | 200，266974 B | dd7d30e3c13156e4c82a67167ae0f617a63c4f99deb3d8ea403f6eb955a4bb0b |
| [moon_changelog](https://platform.moonshot.cn/docs/changelog) | 200，168284 B | 5a97a7cc813208b6d399463c4cdb9cf60cf47aed249a5a2e489b696a28dfb22c |
| [zai](https://www.zhipuai.cn/zh/research) | 200，1164560 B | 4302b5cb4f1951ec0dee9872153926820fdd8b7d5c09b34d3d0a7114579db019 |
| [zai_news3](https://www.zhipuai.cn/zh/news?page=3) | 200，1761232 B | b81492d3aa3bfb8532912862bd5d04774560a1fcb5f2f938458bfd893d793c73 |
| [zai_log](https://docs.z.ai/release-notes/new-released) | 200，110828 B | aeae7bf01edf94e1244dff20b6932f4df34fdcf0e2849786e142731e1dbbfa45 |
| [zai_gh](https://github.com/zai-org) | 200，231518 B | 06ae05c8d84d987b1e97b2c13c08cc1fa4b2db45bb06549a1811c7b2d3c01336 |
| [seed_pubs](https://seed.bytedance.com/en/public_papers) | 200，369853 B | 3b0a2e5e4459f4c670d4a93a324e7d559c41d1d9c566d7675047eb9a307b2869 |
| [seed](https://seed.bytedance.com/en/research) | 200，303083 B | cbcdfe7c7694bbb2f8ca271df185299a0692ded5b4ef8fe680cabe3af064ada0 |
| [seed_gh](https://github.com/ByteDance-Seed) | 200，254115 B | e67da56fa1507eca71b83b838435a2cb4fe209acfb54cc3458de83f7053da299 |
| [baidu](https://ernie.baidu.com/blog/zh/) | 200，20400 B | cb2ca8428b19f5ec422c10256910f5b5b62ae967e7134d005302ff87204ebab8 |
| [baidu_release](https://github.com/PaddlePaddle/ERNIE/releases) | 200，183313 B | a6afce4ef2385a1c96ef2ead7321d8c54e7e57cda3388e5eedffdba62a3ae8f7 |
| [baidu_sitemap](https://ernie.baidu.com/sitemap-0.xml) | 200，3950 B | 5cdbeb2894418a5b589b8aa4d943561140dac2db1660271af9e09ce9fa699e3d |
| [mimo](https://mimo.xiaomi.com/) | 200，58220 B | 893631c02d4a66962114a8149ba61643834113c0de8ccd9be10fe548aa83b1c9 |
| [mimo_gh](https://github.com/XiaomiMiMo/MiMo) | 200，304209 B | 34c741aea5e2b39ae1e70c8b2901ecfee6e085f41b7437d20b4071ef180830c3 |
| [mini](https://www.minimax.io/blog) | 200，133530 B | 7f8f8e36935a230eca61120ce68b35d05d9f797e3e8c0037c04224a23df5556f |
| [mini_zh](https://www.minimaxi.com/blog) | 200，145137 B | 3061614b0baeb62fca9d31f39cebf6da555dea8ea9f7fd14f17ac3a2aa7f8f0e |
| [mini_org](https://github.com/MiniMax-AI) | 200，253261 B | 7495cfa213912c21ea47003488e3d1e33a5b5d1f6644b7b75d7af6c83d9331a4 |
| [mini_agent](https://agent.minimax.io/docs/techblog) | 200，129504 B | 20f323b9a3661180ba52bbfd8e0e46783cb39bdf260026b34d32c7719d3d1945 |
| [mini_legacy](https://www.minimax.io/news/video-01) | 200，87488 B | b369fc5f6405c102a5ce733db0025c8607a7a37df0f9a506b978a15194248e13 |
| [mini_api](https://www.minimax.io/news/video-generation-api) | 200，86688 B | a025934bacbd27c6d54540a7749d0a0b6123b91dafc62fcebe6356aecf61303d |
| [pix_card](https://huggingface.co/mistralai/Pixtral-12B-2409) | 200，174378 B | 449181cc0689f243c0a421ce3dcbd17017e679b2ab4d00a031a84a2c6c46a71f |
| [pix_repo_hist](https://huggingface.co/api/models/mistralai/Pixtral-12B-2409/commits/main) | 200，6603 B | 74d00f22df5c614105829783917062ffeb4453553dffb3376e00d733d904c4fe |
| [pix_vendor](https://mistral.ai/news/pixtral-12b/) | 200，246721 B | 2197473bb1d40fd20f16387e8067b10d2c581830f215998095f911d00b5aa269 |
| [pix_api](https://docs.mistral.ai/resources/release-notes/2024-09-17-pixtral-12b-and-mistral-small-2409-release) | 200，360597 B | 0dbe1c750e8d1ec2c6428d3b6b8eb40b72ab052ba7dc97e1939324cc914ba8e8 |
| [seed1_0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) | 200，105 B | ad341a2ff6d5846a4441e674f106610b951446cb837b579adca6c5999852f13a |
| [seed1_20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) | 200，105 B | 0270d46edd5ed81bcfcf5ee84630aa227c82f9a5d2c423e47458fa904e6b9274 |
| [seed1_40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true) | 200，104 B | 01148ca74a94f84ad1a17d8ec432f86e459abaffaaa53a743c3fd7859afd7ebb |
| [seed2_0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) | 200，2925 B | e1513dd582c8fc4c3d08c2a23293ec8b0a5c9c2337d36439351db43c5cf90d34 |
| [seed2_20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true) | 200，105 B | 61dbd13abd6f01cfdd3cff100970a8c478a62c005e42dc5682ce1ce304d1112d |
| [seed2_40](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=40&count=20&order_desc=true) | 200，104 B | 1d446c577c35b984cb7f89c61e887ff4992b8bd5084dce2b4ff2ece9c6c147bf |
| [pix_tweet](https://x.com/MistralAI/status/1833758285167722836) | 200，142210 B | a27cdb9b10d10742c040a6b5519d22409fef334ae0711c46007c0cf2feae2f0f |
| [pix_pypi](https://pypi.org/pypi/mistral-common/1.4.0/json) | 200，6747 B | 168b6c6a52761c6e7fe9b0aa6919232b2b1e9d22772a0ca2b2e147ad7caa73a8 |
| [pix_common](https://github.com/mistralai/mistral-common/releases/tag/v1.4.0) | 200，194217 B | 1df699accdaf98c469487a9759c0b5a82c4f678d7fa93e5454da4b21446790f7 |
| [pix_comm_ans](https://huggingface.co/api/models/mistral-community/pixtral-12b-240910/commits/main) | 200，2783 B | 0c3daa99b0716bee9e44855553fda92fe3fcd940356722f6fd05fe627fdbc8f6 |
| [anthrop_hist](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fnews&from=20240911&to=20240912&output=json&filter=statuscode%3A200) | 200，214 B | 8f06628e1b67dbb79b756859fe805c45eff910a221619234e560edf61e08a3bc |
| [pix_initial_params](https://huggingface.co/mistral-community/pixtral-12b-240910/raw/8cf47743bcd7478da2c620806663344567268930/params.json) | 200，453 B | 596d74a584871531806558c2c9b53836f81bb4565366adf5adb14903f3b07ac6 |
| [pix_initial_readme](https://huggingface.co/mistral-community/pixtral-12b-240910/raw/95758896/README.md) | 200，28526 B | d453b534ef17dd0a4a735f795c50ad5f42a3c5b72674a4e5976892d0196ca845 |
| [pix_common_code](https://raw.githubusercontent.com/mistralai/mistral-common/v1.4.0/src/mistral_common/protocol/instruct/messages.py) | 200，2198 B | 2c68b17fef752f7a854f13a836a2f04ecceb05e4c3e972ee28564b9bb9373997 |
| [pix_common_image](https://raw.githubusercontent.com/mistralai/mistral-common/v1.4.0/src/mistral_common/tokens/tokenizers/image.py) | HTTP Error 404: Not Found | — |
| [pix_common_prev](https://raw.githubusercontent.com/mistralai/mistral-common/v1.3.1/src/mistral_common/protocol/instruct/messages.py) | 200，2198 B | 2c68b17fef752f7a854f13a836a2f04ecceb05e4c3e972ee28564b9bb9373997 |
| [pix_author_params](https://huggingface.co/mistralai/Pixtral-12B-2409/raw/a9da202d8e3192195835f077c43435c8b22545ab/params.json) | 200，453 B | 596d74a584871531806558c2c9b53836f81bb4565366adf5adb14903f3b07ac6 |
| [mini_en9](https://www.minimax.io/api/news?page=9&locale=en) | 200，2211 B | 4dd78f6d841f42581e2377c0f91139a1ef1ca7ddee43f77c9568997324fe38ec |
| [mini_en10](https://www.minimax.io/api/news?page=10&locale=en) | 200，47 B | 98ced9c4565f53e8781a260b234b0f10e4be4eb5cdce86b04b871133a3c98f9c |
| [mini_zh9](https://www.minimax.cn/api/news?page=9&locale=zh) | 200，3909 B | 73b4f65232ae565e4c4f1f70ade3793d475c538467f78383dae46c04c97d2df6 |
| [mini_zh10](https://www.minimax.cn/api/news?page=10&locale=zh) | 200，47 B | 98ced9c4565f53e8781a260b234b0f10e4be4eb5cdce86b04b871133a3c98f9c |
| [arxiv_dc_page2](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-10T16%3A00%3A00Z+TO+2024-09-11T16%3A00%3A00Z%7D&page%5Bsize%5D=500&page%5Bnumber%5D=2) | 200，1353303 B | c0249e2a7f99283613806a60f60c79ba3522f1aa1ddda4ebf6e8d216897806d8 |
| [pix_wheel](https://files.pythonhosted.org/packages/2b/84/fceccc71342fb23ae4572c9c85670110e398d6dc3bcd7167ed3d681251d5/mistral_common-1.4.0-py3-none-any.whl) | 200，6013815 B | 5e2a13a039e2f4b25c3cef66a7b1ca3deabb2af04250ecf2a9ae9c18215eaec3 |
| [pymistral_prev](https://pypi.org/pypi/mistral-common/1.3.1/json) | 200，6494 B | 4a112855a1f47bcd8c0de67ac02c672aa1621266276e6b1164d60bf4194e6ee8 |
| [metacooling](https://engineering.fb.com/2024/09/10/data-center-engineering/simulator-based-reinforcement-learning-for-data-center-cooling-optimization/) | 200，108080 B | 695207d74e32f3c426bb8873f76684c1991f9a8863d7752eb39acce7bd3ab62d |
