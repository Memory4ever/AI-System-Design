# 2024-04-28 Daily 来源和筛选记录

[返回日报](../../28/README.md) · 本次历史补跑只处理北京时间 2024-04-27。

## arXiv 公告日与主题边界

[官方 Availability](https://info.arxiv.org/help/availability.html) 的常规公开时表以美国东部时间标注：周四 20:00 一批在该周五清晨 BJT，之后周日 20:00 一批在下一周一清晨 BJT。本区间采用 EDT（UTC−04），4 月 27 日没有常规公开批次。已把 [04-26 原始 CS 页](https://web.archive.org/web/20240426024426id_/https://arxiv.org/list/cs/new) 与 [04-29 原始 CS 页](https://web.archive.org/web/20240429020235id_/https://arxiv.org/list/cs/new) 的页内公告标题、三组边界读到结尾；两侧分别为 387/44/194 和 323/43/237 行。只用作日期夹界及 Tele-FLM 精确身份检查，不重筛两份宽板，也不计为 04-27 命中。不把 UTC 提交日或当天搜索卡片收录当公告；本窗没有已知具名 arXiv 特例。

机构目录和具名原件补检主题为 foundation model 权重与量化执行、推理与工具接口、语音/视频基础生成、具身系统和 Agent 评价。去重依据为精确 arXiv ID、作者机构和版本化仓；题名线索只回原件，不全站重扫。未做周扫，未用 Catchup，不因检索结果含机构名而重新开启暂停来源。

## 当日公开事件、相邻事件及筛选停点

| 材料 / 入口 | 具体筛选理由与停止点 |
| --- | --- |
| [Qwen1.5-110B-Chat-AWQ 首份 payload](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ/commit/80d079d18270c7419216b4e42457bff4bcb76dc4) | 静态产物已确认，公开日期转日报 §5。作者接口的 04-27 06:25:13 UTC 为先建空仓，07:50:46 UTC 的 commit 才有 config、index 和 16 片 safetensors LFS 条目。[最早找到的公开讨论 #1](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ/discussions/1) 为 04-27T17:13:19Z，已是北京 04-28，且只是问显存；[讨论 #2](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ/discussions/2) 亦属北京 04-28。无 04-27 北京日期内的精确公开佐证；同名 13 分片的第三方产物是独立校准，不能为该作者产物定日。 |
| [Qwen1.5-110B 官方公告](https://qwenlm.github.io/blog/qwen1.5-110b/)、[GPTQ-Int4 payload](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-GPTQ-Int4/commit/4869efa3570cdefdd7c4554a6c2d04d3e2c9121e)、[GGUF 历史](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-GGUF/commits/main) | 04-25 家族公告与 04-26 已见 GPTQ-Int4 都不算 04-27 首发；GGUF 空仓 04-28 UTC、实际 payload 04-28 18:16 UTC（北京时间 04-29），未移入。按 Qwen 官方账号精确前缀得到 5 个 110B 同系仓，仅 AWQ 首个 payload 落本窗。 |
| [Vidu 开发者](https://ml.cs.tsinghua.edu.cn/~jun/index.shtml)、[4 月 27 日发布记录](https://english.www.gov.cn/information/202404/27/content_WS662cfb3fc6d0868f4e8e6822.html) | 真实的新产品亮相，仍然关闭：作者确认使用既有 [U-ViT](https://arxiv.org/abs/2209.12152)，开发者/发布记录说改进长视频表示处理却未说明可区分的新时序条件、采样接口或匹配对照。演示目标写为 16 秒、1080p 能力宣称，不是已验证 SLA、受控 Sora 对照或 action-conditioned world model。后发 [技术稿 2405.04233v1](https://arxiv.org/abs/2405.04233v1) 有另一可定位事件，未用它回填 4 月发布。 |
| [智源原目录 Tele-FLM](https://www.baai.ac.cn/zh-cn/news?formCategoryid=86&page=11&year=2024)、[论坛活动记录](https://fgw.beijing.gov.cn/gzdt/fgzs/mtbdx/bzwlxw/202404/t20240429_3647256.htm) | 04-27 联合发布会属实；同一 [技术报告 v1](https://arxiv.org/abs/2404.16645v1) 已在 04-26 原板，[作者权重仓](https://huggingface.co/CofeAI/Tele-FLM/commits/main) 04-26 13:08:45 UTC 已含最后可见权重片提交（BJT 04-26）；当天活动记录未见训练、精度或权重契约实质变更，不把 52B 技术稿重复记作 04-27 新作品。 |
| [BIGAI 通用人工智能论坛](https://www.bigai.ai/blog/news/%E8%B7%B5%E8%A1%8C%E4%BB%A5%E4%B8%AD%E5%9B%BD%E4%B9%8B%E6%80%9D%E6%83%B3%E3%80%81%E5%88%9B%E4%B8%96%E7%95%8C%E4%B9%8B%E7%A7%91%E6%8A%80%EF%BC%8C2024%E4%B8%AD%E5%85%B3%E6%9D%91/)、[Tong Test 作者院系](https://cis.pku.edu.cn/info/2310/10215.htm) | 同日展示 TongSIM 仿真、TongTong、TongTest、TongVerse；论文 [DOI](https://doi.org/10.1016/j.eng.2023.07.006) 已有此前同名方法。04-27 展示没有足以重开该家族的 task/seed/scoring 协议差额；虚拟任务与自报“等同儿童”不支持跨人口认知或安全资格，仿真平台描述也不足以采用开放世界控制算法。 |
| [天工研发方发布原件](https://www.x-humanoid.com/news-view-4.html) | 04-27 活动提供硬件母平台、传感器/执行器扩展和跑步展示，学习法只到“基于状态记忆的预测型强化模仿学习”名称与定性宣传，未披露状态输入、teacher/feedback 条件或对照；不把展台速度当通用控制性能，不把宣布开放当已核接口可复现。 |
| [清华太极芯片研究](https://www.tsinghua.edu.cn/info/1175/110690.htm) | 具名硬件线索回首个正式正文，清华记录为 04-12 BJT 正式发表；不把同月论坛的光电成果宣传变成太极 04-27 首发，也不将未对应模型执行测量的峰值当服务结论。 |

## 机构目录与停止范围

日期隔离项的版本材料：作者 [AWQ config](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ/raw/80d079d18270c7419216b4e42457bff4bcb76dc4/config.json)／[AWQ index](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ/raw/80d079d18270c7419216b4e42457bff4bcb76dc4/model.safetensors.index.json)，对比 [GPTQ config](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-GPTQ-Int4/raw/4869efa3570cdefdd7c4554a6c2d04d3e2c9121e/config.json) 与 [GPTQ index](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-GPTQ-Int4/raw/4869efa3570cdefdd7c4554a6c2d04d3e2c9121e/model.safetensors.index.json)。两个精确 config 均为 4 bit、组长 128、80 层、8 KV heads、32768 名义上下文；AWQ 为 GEMM 与带偏移编码，GPTQ 声明对称和 ExLlama v1 且索引列有 `g_idx`。只是格式与读口区别；不授全部 AWQ/GPTQ、等价质量、实际吞吐、显存或公开日期，亦不支持本窗 Books。

OpenAI 官方 RSS 04-24 至 04-29 邻段以 UTC+08 查窗，04-27 无条目；04-29 的新闻出版商合作不属本窗。DeepMind 的 Publications p5 按 04-25 与 05-06 夹界，Google Research 4 月归档补同日关键词。Anthropic Circuits 页面显示 04-26，原 HTML `article:published_time=2024-04-26T00:00:00.000Z` 也落 BJT 04-26，不将 2026 修改时间当原发布；当日历史 Research 切片仍未恢复。

Seed 官方论文和博客查询均查 offset 0/20/40；论文返回 19/18/10（目录声明 52），博客返回 2/0/0（目录声明 31），查询先到终页 `has_more=false`。49 个实得记录的 `PublishDate` 转北京时间，未见 04-27；缺失部分不能当完整零命中。其余机构覆盖和逐源的历史归档重开条件见日报 §2、§5。
