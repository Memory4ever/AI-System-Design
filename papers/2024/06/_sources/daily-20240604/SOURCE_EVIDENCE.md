# 2024-06-04 Daily 原始记录

## 窗口及原榜

- 北京时间 2024-06-03 自然日，UTC 半开 [2024-06-02T16:00:00Z, 2024-06-03T16:00:00Z)。于 2026-12-03 UTC+08 实地检查。先以 [availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20240603030254) 定位，后到 CDX 查询 TLS 失败，未用错误作为停止依据。
- [窗前原榜 20240602155816](https://web.archive.org/web/20240602155816id_/https://arxiv.org/list/cs/new) 显示 Friday May 31，2,492,865 bytes，460 New、63 Cross、285 Replacement；[当日 03:02:43Z](https://web.archive.org/web/20240603030243id_/https://arxiv.org/list/cs/new) 与 [晚间 15:21:22Z](https://web.archive.org/web/20240603152122id_/https://arxiv.org/list/cs/new) 均明确 Monday June 3，解析 367 New、26 Cross、261 Replacement，共654个唯一 arXiv 基础 ID，均完整显示，2,001,778 解码 bytes，SHA256 4ad5911d65c4f6d53e6cd1482b85a553758c5f6ae94de5ec8e61eaed8a4f39db。窗前日期不复用为本日筛选结论。
- 频道限 CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA 及有明确机器学习与模型系统身份的 stat.ML 附近条目。类别交集为298 New、22 Cross、217 Replacement；它们是主题取样母表，不是537篇需逐篇审的队列。实际逐批浏览原榜全栏标题，判潜在相关项完整题摘；重点主题为状态空间与结构坐标、连续与离散生成、偏好采样和校准、稀疏与低比特、视频与图像表示、端侧/分布式/检索及良性工具接口。具名标题异义再对照摘要/方法。生物医疗、气候等应用，及攻击运行型内容不进正文。
- [DataCite 的注册时间与 prefix 组合查询](https://api.datacite.org/dois?query=registered%3A%5B2024-06-02T16%3A00%3A00Z+TO+2024-06-03T15%3A59%3A59.999Z%5D+AND+prefix%3A10.48550&page%5Bsize%5D=1000) 一页733条，均 arxiv.content / findable。与 [OAI cs UTC 日段](https://oaipmh.arxiv.org/oai?verb=ListRecords&set=cs&metadataPrefix=arXiv&from=2024-06-03&until=2024-06-03) 358条无续 token 角色分开；登记数及 OAI 活动数不能替代公告批数。首版本以原榜/首次复制的正式实例及有明确意义的同族早件比对。若需给 Cross 的主分类最早日期证据，#386 的唯一提交 Fri 05-31T14:00:44Z，常规最早 Jun03 00:00Z，arxiv.content DOI findable 登记 Jun03 01:37:11Z，整个区间属同一北京时间日。R角色用 contemporaneous replacement 序号与实际 HTML href；当原榜 PDF 未带版本则与版本史提交界、原题摘和正文配合对。后到更新不替已公告的精确版。

## 机构和按需来源

- OpenAI RSS 限 05-28 至06-07 可见段，05-30 UTC 的旧研究到 06-06 00:00Z GPT-4 SAE 之间没有条目；用现行 API、产品 release notes 作独立核。SDK [v1.31.0](https://api.github.com/repos/openai/openai-python/releases/tags/v1.31.0) 公开 Jun03 23:08:58Z，[PyPI](https://pypi.org/pypi/openai/1.31.0/json) 第一 wheel 23:09:44.057461Z，第二工件 23:09:47.571164Z，均 BJT Jun04。此窗没有拿当前型别反写历史。
- Anthropic 两次 News 当前可查真实正文分别约197.9k、208.9k，作者 publishedOn 对应已处理的 Tools GA 05-30T16:30:49.335Z 与次近 06-05T15:00:00Z 后继续 June6。开放 Research 与 API 历史段无候选证据；Python PyPI 在06-02～04 UTC 无分发。晚近历史站点覆盖与完整日级菜单区分。
- Google Research [六月博客](https://research.google/blog/2024/06/) 停在 06-04 近邻航运启发式、06-05 医学影像、06-06 软件工程，前两项范围不入。DeepMind [论文 p4](https://deepmind.google/research/publications/page/4/) 可看到 05-28 AI 教材到06-05 Comedians。后者同原榜 New #302 独立课题，16位访谈/有限任务的主张只支持创作工具的体验，不能直接得到新的模型、人机协议或 evaluator 泛化。API 的最近当前正式可读段为 Gemini 05-23→06-12、Vertex 05-31→06-10。团队论文位置、网站冠名日期与 API 服务不是同一时钟。先前明确停止的 OpenReview 身份保持 Stop。
- Meta 历史博客两侧分别恢复 154,023 / 153,309 bytes。六月工程月档可见06-10起。Llama3 日期参数 06-02～04 的 main 返回无提交；Cookbook 由 GitHub 原始日期查询读取：#549 开 05-30T18:00:23Z，后到合并 06-04T19:18:20Z；#551 开 06-04T18:42:30Z，两六月事件属BJT06-05。当前搜索到的其他 Llama 周期名称不直接加入。
- Qwen 官方页7近邻标题的日期至少 05-11、06-06 与 06-07；页8复查较早。旧 Qwen 主线筛至空；旧 Qwen1.5 重命名后日期型 API 返回422，材料身份不靠推断为当天版本。DeepSeek V2 Github Main 和旧 LLM 主线相同06-02～04断面空，V2 日期搜索两端均 total_count 0，HF Base/Chat 可读对象与 API 时点分开，现更新日志可见06-14、06-28而非06-03。Moonshot 更新目录从05-29产品 blog 到06-28公开平台下一事件；repo 只作具名历史边界。
- 智谱现行 Research/News p4/发布日志不能替 2024 项目研究档；GLM-4、CogVideo、CogVLM、CogVLM2 固定06-02～04 main 可见无提交，创建/合并日型附查在旧 repo 的 422 以及组织 PR 查询的 403 rate-limit 处止，原 zhipuai.cn 的 06-06 近邻 replay 是 1,336 bytes 壳。保留实际限制，未访问同一停止材料的替代镜像。
- 字节 Seed 官方英文文章 API type1 仅可见47/52，分页19、18、10后 has_more 为 false；type2 可见2/31，offset20空后 has_more false。type1 的 offset20 里 [Seed-TTS](https://bytedancespeech.github.io/seedtts_tech_report/) ArticleMeta.ID 71 PublishDate 1717430400000 = Jun03 16:00Z = BJT Jun04 00:00，只是目录字段，交次一日确认公开工件角色。被截缺条目不猜标题。
- 千帆 [2024 原厂日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 06-03 只列 Java SDK 文档支持 Stable-Diffusion-XL Images 与 Fuyu-8B 示例；06-04 是部分模型 FullFineTuning、LoRA、loggingSteps 字段说明。没有同日新模型服务的原生证据，示例不等当时上线事件。ERNIE 文心技术站、Paddle develop、SDK release 被限定到此技术判断。MiMo 现官网+ [首代 v1](https://arxiv.org/abs/2505.07608v1) 排除历史频率适用，混元本日和已知身份不访问。
- MiniMax 双语 Research、Agent Tech、官方组织及当前 News p8/9/10。双语分页接近相同大小壳且没有 2024-06-03 可核日字段，不能把返回响应当作日期完整停止，只列待获当期官方切片。
- [AMD IR 原文](https://ir.amd.com/news-events/press-releases/detail/1200/amd-extends-ai-and-high-performance-leadership-in-data-center-and-pcs-with-new-amd-instinct-ryzen-and-epyc-processors-at-computex-2024) 显示 June02 10:59pm EDT = Jun03 10:59 BJT。[Computex 议程](https://cloudcdn.taiwantradeshows.com.tw/2024/computex/download/media-itinerary.pdf#page=5) 为台北 Jun03 09:30，媒体稿与现场不替两不同时刻。XDNA 2 NPU 支持 Block FP16 的明示为架构发布身份，演示第25页给位置性对比，未给相同计算图下编码、硬件/模型、端到端开销和质量验证闭环。MI325X 可用性在作者稿写 Q4 计划。ROCm 扩大 Radeon 多卡和 WSL 的可证工件是 [06-18 6.1.3 版驱动附注](https://www.amd.com/en/resources/support-articles/release-notes/RN-AMDGPU-UNIFIED-LINUX-24-10-3-ROCM-6-1-3.html)，本窗不能按已发布实现纳入；整组发布预告关闭。
- [Mamba GH v2.0.0](https://api.github.com/repos/state-spaces/mamba/releases/tags/v2.0.0) 06:27:27Z commit 60dadf2e0ee730ac337035d5533de10bc26e4847，v2.0.1 10:51:57Z；[PyPI](https://pypi.org/pypi/mamba-ssm/json) 2.0.0/1/2/3 第一工件 UTC 07:46:08.275010 / 12:23:01.414772 / 14:02:09.003266 / 14:41:13.320007，下一2.0.4 为 Jun12。主 [1.2.0.post1→2.0.0](https://github.com/state-spaces/mamba/compare/v1.2.0.post1...v2.0.0.patch) 以及 [0→1](https://github.com/state-spaces/mamba/compare/v2.0.0...v2.0.1.patch)、[1→2](https://github.com/state-spaces/mamba/compare/v2.0.1...v2.0.2.patch)、[2→3](https://github.com/state-spaces/mamba/compare/v2.0.2...v2.0.3.patch) 分开。0→1 改包内 import；1→2 添加单数 k_activation.py，复查有现存复数导入；2→3 rename 到 k_activations.py 并提升版本，形成静态包一致性修正，未实际编译和 GPU 执行。模型公开论文体与完整主实现同族。作者第一篇 Blog 的最早成功回放 Jun03 19:20:26Z 已跨日，不能拿捕获证同日同小时。mamba2-130m HF 对象创建时钟 05-28T06:13:39Z 不证模型权重当时已可公开下载。
- Position Coupling [早期固定 README](https://raw.githubusercontent.com/HanseulJo/position-coupling/0cc57daf05bb658445d2d3ea8d4f732e38dee590/README.md) 含配置和代码，论文/citation TBD。[GH Archive 2024-06-01-11](https://data.gharchive.org/2024-06-01-11.json.gz) event 38907306627 public true 11:19:40Z main a1a5059；38907334329 public true 11:22:57Z main 0cc57daf. [Jun03 patch](https://github.com/HanseulJo/position-coupling/commit/4c503423aedd624bbb652433a6f27996f1d0648d.patch) 只把 TBD 改 arXiv 引用；不作为新机制。早于此家族的 [Abacus exact-v1](https://arxiv.org/html/2405.17399v1#S3) §3 已有按数位共享 learned position ID 与训练随机 offset。[同一 DOI](https://api.datacite.org/dois/10.48550/arXiv.2405.17399) submitted 05-27T17:49:18Z 到 registered 05-28T03:20:45Z 的常规公告下界05-28T00Z，BJT05-28，已有[05-29 Daily](../../../05/29/README.md)。本窗仅核新技术正文中的明确结构路由、同格式受限实证和 §5 正/反构造。
- [Video-MME GitHub](https://github.com/MME-Benchmarks/Video-MME) 作者 README 稳定保 Jun03 发版自述，当前 repo created Jun02 14:28:51Z 只证对象早；HF dataset 建于 Jun07 12:06:37Z，不倒填 Jun03。[原始论文](https://arxiv.org/html/2405.21075v1) 对官方统计的身份依据是实际原榜和其初版原始表；当前榜与后版数值不回填当时。Ovis current official repo 06-13 created、README 06-14 release 线索后到，N237 用当日 arXiv 技术原件。

## 排除样本和版本对照范围

- N6 医疗推荐、N19 心脏病预测、N57 开放概念套到真实演化条件的领域方法、N194/N221 环境预测/调度及 N255 方程应用，主线范围未成立。N10/N18/N37/N59/N90/N157/N222/N223/N312/N337 等有潜在攻击、规避、泄露实施或复现指向，只留原榜位置作为排除，不转录流程或启用关联项目。
- N8 通用地区定位数据和调参榜，在作者有限图像集上未引出地理证据可追溯性/隐私期望之外的新模型系统选择，故排除。N40 POKT 的摘要与原作者统计未支持提高 QoS 的因果，缺统一模型、计费、时序和去中心化失败控制。N107 语言扩展在所测韩语榜主要揭示采样不足，缺固定模型/分母的新评价机制。N151/263 涉肖像重定向与高风险滥用场景，未使用具体流程；与常规受控重照明 N366 的非身份修改机制分开。N208 原 OpenTensor 小目标获得8次乘法重现，原方法更优已知，有限低秩可行性不能当高质量kernel。N236 多 VLM 聚合的榜单缺组件资源对照；N302 喜剧创作中的小人群评价无新的可通用模型命题；保题摘范围、不因醒目组织自动纳入。
- Replacement 先定位原批且识别当期 vN。R431 v2/v3 除局部字句相同、原剪枝机制与结论还在；R466 已有类型化编辑 Agent 核心和测试，v3 重排与小图例差不新增结论；R474 Mamba-1 精确 v2 只补带名称等说明而早版机制已公开；本日新增 SSD 属 N359 另一材料家族，不能以 Mamba-1 版本突增计入。R478 v5 与前版均为小规模说服诊断；R492 实质方案/证据不变，新增权益和用法段；R523 跨模态 VAE 主结论未变；R529 coreset v3 无实质改动；R548 优化在本家族的受限删除/训练计算阶段相同；R552 原良性机器人体直前见同协议/主结果；R558 SpeechVerse 两个 exact HTML 的主文本一致，大小差异不作证据。R569、R570、R571、R576、R578、R583、R587、R592、R593、R597、R599、R600、R601、R602、R606、R610、R615–617 多为题记/附录、会议模板或同评测不变，分别以版本锚点筛，不作为新模型事件。
- 存在相关性但未入选的具名修订不能由字面相似关闭：R411 短时空 mask 策略与早版表间同协议未新增主要成本证据；R427 原有 IMA 与消融，重画经验曲线不使 Non-IID 结论普适；R450 TRAM v3 新公开附录源题与标签来源，仍没有变动核心任务及比较所用结论；R502 比较 v2/3 已有多语言 1M 数据和跨语言评测图，修订保版本引用，未证新的训练/调用契约；R506 扩写题目推理仍原实验群，再检旧相同分母；R514 测试污染讨论沿已存2024版本，未把 metadata 变更录作新证；R525 QDAC 补附录世界模型配置/热图，保小任务局部图例而未发现主线额外限制；R562 已有 URDFormer 主机制，当前更新不证明真实场景控制；R566 旧 DDDM 对照不与当前 N358 所明确的 VE/VP 受限扩展重复；R577 只收原 v2 新 HumanEvalFix 的良性封闭比较，ACI hardware/CLI 类型沿旧资料，禁止替输入输出环境授权。
- R446 [精确 v2](https://arxiv.org/abs/2309.05660v2) 在实际 Replacement，HTML 404，v1 可读；[原 v2 PDF](https://arxiv.org/pdf/2309.05660v2) 已取并实际阅。Appendix C/Tables A.2–A.4 明记 v1 早 GPT-4-0314 的原始结果。v2 §3/主表把 ARC 等换为 GPT-4-0613，ARC 抽样由40至100且有不同反馈次数。保跨配置异向结果，不把分数作固定模型/计算量改善。

## 入选身份和原榜位置

| 位置 | 版本原件 | 时间与 owner |
| --- | --- | --- |
| New #3 | [2405.20351v1](https://arxiv.org/html/2405.20351v1) | 原登记 2024-06-03T01:26:35Z；标准完成，Ch26 |
| New #14 | [2405.20404v1](https://arxiv.org/html/2405.20404v1) | 原登记 2024-06-03T01:27:51Z；标准完成，Ch29 |
| New #16 | [2405.20410v1](https://arxiv.org/html/2405.20410v1) | 原登记 2024-06-03T01:27:59Z；标准完成，Ch25 |
| New #31 | [2405.20434v1](https://arxiv.org/html/2405.20434v1) | 原登记 2024-06-03T01:28:32Z；标准完成，Ch66 |
| New #33 | [2405.20439v1](https://arxiv.org/html/2405.20439v1) | 原登记 2024-06-03T01:28:39Z；标准完成，Ch28 |
| New #36 | [2405.20445v1](https://arxiv.org/html/2405.20445v1) | 原登记 2024-06-03T01:28:48Z；标准完成，Ch21 |
| New #38 | [2405.20448v1](https://arxiv.org/html/2405.20448v1) | 原登记 2024-06-03T01:28:52Z；标准完成，Ch27 |
| New #43 | [2405.20456v1](https://arxiv.org/html/2405.20456v1) | 原登记 2024-06-03T01:29:03Z；标准完成，Ch27 |
| New #46 | [2405.20459v1](https://arxiv.org/html/2405.20459v1) | 原登记 2024-06-03T01:29:07Z；标准完成，Ch66 |
| New #64 | [2405.20494v1](https://arxiv.org/html/2405.20494v1) | 原登记 2024-06-03T01:29:56Z；标准完成，Ch24 |
| New #65 | [2405.20495v1](https://arxiv.org/html/2405.20495v1) | 原登记 2024-06-03T01:29:57Z；标准完成，Ch44 |
| New #78 | [2405.20519v1](https://arxiv.org/html/2405.20519v1) | 原登记 2024-06-03T01:30:30Z；标准完成，Ch79 |
| New #88 | [2405.20535v1](https://arxiv.org/html/2405.20535v1) | 原登记 2024-06-03T01:30:52Z；标准完成，Ch29 |
| New #92 | [2405.20541v1](https://arxiv.org/html/2405.20541v1) | 原登记 2024-06-03T01:31:00Z；标准完成，Ch27 |
| New #97 | [2405.20551v1](https://arxiv.org/html/2405.20551v1) | 原登记 2024-06-03T01:31:14Z；标准完成，Ch79 |
| New #98 | [2405.20555v1](https://arxiv.org/html/2405.20555v1) | 原登记 2024-06-03T01:31:19Z；标准完成，Ch26 |
| New #116 | [2405.20588v1](https://arxiv.org/html/2405.20588v1) | 原登记 2024-06-03T01:32:06Z；标准完成，Ch29 |
| New #140 | [2405.20623v1](https://arxiv.org/html/2405.20623v1) | 原登记 2024-06-03T01:32:54Z；标准完成，Ch36 |
| New #142 | [2405.20625v1](https://arxiv.org/html/2405.20625v1) | 原登记 2024-06-03T01:32:57Z；标准完成，Ch79 |
| New #153 | [2405.20648v1](https://arxiv.org/html/2405.20648v1) | 原登记 2024-06-03T01:33:32Z；标准完成，Ch23 |
| New #166 | [2405.20671v1](https://arxiv.org/html/2405.20671v1) | 原登记 2024-06-03T01:34:04Z；深入完成，Ch13 |
| New #168 | [2405.20674v1](https://arxiv.org/html/2405.20674v1) | 原登记 2024-06-03T01:34:08Z；标准完成，Ch25 |
| New #172 | [2405.20680v1](https://arxiv.org/html/2405.20680v1) | 原登记 2024-06-03T01:34:21Z；标准完成，Ch76 |
| New #179 | [2405.20692v1](https://arxiv.org/html/2405.20692v1) | 原登记 2024-06-03T01:34:38Z；标准完成，Ch26 |
| New #209 | [2405.20750v1](https://arxiv.org/html/2405.20750v1) | 原登记 2024-06-03T01:36:02Z；深入完成，Ch24 |
| New #212 | [2405.20759v1](https://arxiv.org/html/2405.20759v1) | 原登记 2024-06-03T01:36:15Z；标准完成，Ch24 |
| New #215 | [2405.20763v1](https://arxiv.org/html/2405.20763v1) | 原登记 2024-06-03T01:36:20Z；标准完成，Ch28 |
| New #217 | [2405.20768v1](https://arxiv.org/html/2405.20768v1) | 原登记 2024-06-03T01:36:27Z；标准完成，Ch17 |
| New #237 | [2405.20797v1](https://arxiv.org/html/2405.20797v1) | 原登记 2024-06-03T01:37:07Z；标准完成，Ch23 |
| New #251 | [2405.20830v1](https://arxiv.org/html/2405.20830v1) | 原登记 2024-06-03T01:37:53Z；标准完成，Ch31 |
| New #253 | [2405.20834v1](https://arxiv.org/html/2405.20834v1) | 原登记 2024-06-03T01:37:59Z；标准完成，Ch76 |
| New #254 | [2405.20835v1](https://arxiv.org/html/2405.20835v1) | 原登记 2024-06-03T01:38:00Z；标准完成，Ch49 |
| New #256 | [2405.20838v1](https://arxiv.org/html/2405.20838v1) | 原登记 2024-06-03T01:38:04Z；标准完成，Ch17 |
| New #262 | [2405.20850v1](https://arxiv.org/html/2405.20850v1) | 原登记 2024-06-03T01:38:21Z；标准完成，Ch31 |
| New #265 | [2405.20853v1](https://arxiv.org/html/2405.20853v1) | 原登记 2024-06-03T01:38:25Z；标准完成，Ch25 |
| New #267 | [2405.20859v1](https://arxiv.org/html/2405.20859v1) | 原登记 2024-06-03T01:38:34Z；标准完成，Ch66 |
| New #271 | [2405.20867v1](https://arxiv.org/html/2405.20867v1) | 原登记 2024-06-03T01:38:45Z；标准完成，Ch14 |
| New #277 | [2405.20879v1](https://arxiv.org/html/2405.20879v1) | 原登记 2024-06-03T01:39:02Z；标准完成，Ch24 |
| New #292 | [2405.20915v1](https://arxiv.org/html/2405.20915v1) | 原登记 2024-06-03T01:39:53Z；深入完成，Ch44 |
| New #298 | [2405.20935v1](https://arxiv.org/html/2405.20935v1) | 原登记 2024-06-03T01:40:21Z；标准完成，Ch49 |
| New #299 | [2405.20947v1](https://arxiv.org/html/2405.20947v1) | 原登记 2024-06-03T01:40:38Z；标准完成，Ch66 |
| New #308 | [2405.20971v1](https://arxiv.org/html/2405.20971v1) | 原登记 2024-06-03T01:41:12Z；标准完成，Ch24 |
| New #310 | [2405.20973v1](https://arxiv.org/html/2405.20973v1) | 原登记 2024-06-03T01:41:15Z；标准完成，Ch49 |
| New #311 | [2405.20974v1](https://arxiv.org/html/2405.20974v1) | 原登记 2024-06-03T01:41:16Z；标准完成，Ch66 |
| New #314 | [2405.20978v1](https://arxiv.org/html/2405.20978v1) | 原登记 2024-06-03T01:41:22Z；标准完成，Ch76 |
| New #319 | [2405.20984v1](https://arxiv.org/html/2405.20984v1) | 原登记 2024-06-03T01:41:30Z；标准完成，Ch26 |
| New #320 | [2405.20985v1](https://arxiv.org/html/2405.20985v1) | 原登记 2024-06-03T01:41:32Z；标准完成，Ch23 |
| New #334 | [2405.21013v1](https://arxiv.org/html/2405.21013v1) | 原登记 2024-06-03T01:42:11Z；标准完成，Ch23 |
| New #339 | [2405.21022v1](https://arxiv.org/html/2405.21022v1) | 原登记 2024-06-03T01:42:23Z；深入完成，Ch22 |
| New #342 | [2405.21028v1](https://arxiv.org/html/2405.21028v1) | 原登记 2024-06-03T01:42:32Z；标准完成，Ch66 |
| New #346 | [2405.21040v1](https://arxiv.org/html/2405.21040v1) | 原登记 2024-06-03T01:42:48Z；标准完成，Ch31 |
| New #348 | [2405.21043v1](https://arxiv.org/html/2405.21043v1) | 原登记 2024-06-03T01:42:52Z；标准完成，Ch28 |
| New #351 | [2405.21046v1](https://arxiv.org/html/2405.21046v1) | 原登记 2024-06-03T01:42:56Z；标准完成，Ch31 |
| New #352 | [2405.21047v1](https://arxiv.org/html/2405.21047v1) | 原登记 2024-06-03T01:42:58Z；深入完成，Ch44 |
| New #353 | [2405.21048v1](https://arxiv.org/html/2405.21048v1) | 原登记 2024-06-03T01:42:59Z；标准完成，Ch24 |
| New #354 | [2405.21050v1](https://arxiv.org/html/2405.21050v1) | 原登记 2024-06-03T01:43:02Z；标准完成，Ch30 |
| New #358 | [2405.21059v1](https://arxiv.org/html/2405.21059v1) | 原登记 2024-06-03T01:43:15Z；标准完成，Ch24 |
| New #359 | [2405.21060v1](https://arxiv.org/html/2405.21060v1) | 原登记 2024-06-03T01:43:16Z；深入完成，Ch22 |
| New #362 | [2405.21064v1](https://arxiv.org/html/2405.21064v1) | 原登记 2024-06-03T01:43:22Z；标准完成，Ch22 |
| New #364 | [2405.21068v1](https://arxiv.org/html/2405.21068v1) | 原登记 2024-06-03T01:43:27Z；标准完成，Ch29 |
| New #365 | [2405.21070v1](https://arxiv.org/html/2405.21070v1) | 原登记 2024-06-03T01:43:30Z；标准完成，Ch23 |
| New #366 | [2405.21074v1](https://arxiv.org/html/2405.21074v1) | 原登记 2024-06-03T01:43:37Z；标准完成，Ch25 |
| New #367 | [2405.21075v1](https://arxiv.org/html/2405.21075v1) | 原登记 2024-06-03T01:43:38Z；标准完成，Ch66 |
| Cross #386 | [2405.20799v1](https://arxiv.org/html/2405.20799v1) | 原登记 2024-06-03T01:37:11Z；标准完成，Ch22 |
| Replacement #402 | [2111.14302v2](https://arxiv.org/html/2111.14302v2) | 当期原榜精确版本；深入完成，Ch17 |
| Replacement #406 | [2205.11518v3](https://arxiv.org/html/2205.11518v3) | 当期原榜精确版本；深入完成，Ch27 |
| Replacement #412 | [2211.10737v4](https://arxiv.org/html/2211.10737v4) | 当期原榜精确版本；深入完成，Ch41 |
| Replacement #442 | [2308.01399v2](https://arxiv.org/html/2308.01399v2) | 当期原榜精确版本；深入完成，Ch25 |
| Replacement #446 | [2309.05660v2](https://arxiv.org/pdf/2309.05660v2) | 当期原榜精确版本；深入完成，Ch79 |
| Replacement #453 | [2310.02905v2](https://arxiv.org/html/2310.02905v2) | 当期原榜精确版本；深入完成，Ch79 |
| Replacement #457 | [2310.13397v3](https://arxiv.org/html/2310.13397v3) | 当期原榜精确版本；深入完成，Ch28 |
| Replacement #462 | [2311.01906v2](https://arxiv.org/html/2311.01906v2) | 当期原榜精确版本；深入完成，Ch17 |
| Replacement #467 | [2311.11745v2](https://arxiv.org/html/2311.11745v2) | 当期原榜精确版本；深入完成，Ch25 |
| Replacement #470 | [2311.17138v2](https://arxiv.org/html/2311.17138v2) | 当期原榜精确版本；深入完成，Ch25 |
| Replacement #481 | [2401.00368v3](https://arxiv.org/html/2401.00368v3) | 当期原榜精确版本；深入完成，Ch12 |
| Replacement #496 | [2402.04513v2](https://arxiv.org/html/2402.04513v2) | 当期原榜精确版本；深入完成，Ch44 |
| Replacement #497 | [2402.05861v2](https://arxiv.org/html/2402.05861v2) | 当期原榜精确版本；深入完成，Ch25 |
| Replacement #501 | [2402.09050v2](https://arxiv.org/html/2402.09050v2) | 当期原榜精确版本；深入完成，Ch05 |
| Replacement #505 | [2402.10705v2](https://arxiv.org/html/2402.10705v2) | 当期原榜精确版本；深入完成，Ch79 |
| Replacement #510 | [2402.12550v2](https://arxiv.org/html/2402.12550v2) | 当期原榜精确版本；深入完成，Ch21 |
| Replacement #511 | [2402.13901v2](https://arxiv.org/html/2402.13901v2) | 当期原榜精确版本；深入完成，Ch24 |
| Replacement #520 | [2403.01289v2](https://arxiv.org/html/2403.01289v2) | 当期原榜精确版本；深入完成，Ch11 |
| Replacement #539 | [2404.08846v2](https://arxiv.org/html/2404.08846v2) | 当期原榜精确版本；深入完成，Ch79 |
| Replacement #541 | [2404.10445v2](https://arxiv.org/html/2404.10445v2) | 当期原榜精确版本；深入完成，Ch24 |
| Replacement #544 | [2404.13895v2](https://arxiv.org/html/2404.13895v2) | 当期原榜精确版本；深入完成，Ch66 |
| Replacement #577 | [2405.15793v2](https://arxiv.org/html/2405.15793v2) | 当期原榜精确版本；深入完成，Ch79 |
| Replacement #636 | [2402.09723v3](https://arxiv.org/html/2402.09723v3) | 当期原榜精确版本；深入完成，Ch79 |

## 独立抽查后的定点恢复

- [New #145](https://web.archive.org/web/20240603030243id_/https://arxiv.org/list/cs/new#item145) → [精确 2405.20630v1](https://arxiv.org/html/2405.20630v1)，深入完成，Ch24，保留在报告。
- [New #158](https://web.archive.org/web/20240603030243id_/https://arxiv.org/list/cs/new#item158) → [精确 2405.20654v1](https://arxiv.org/html/2405.20654v1)，标准完成，Ch69，保留在报告。
- [New #170](https://web.archive.org/web/20240603030243id_/https://arxiv.org/list/cs/new#item170) → [精确 2405.20677v1](https://arxiv.org/html/2405.20677v1)，深入完成，Ch35，保留在报告。
- [New #294](https://web.archive.org/web/20240603030243id_/https://arxiv.org/list/cs/new#item294) → [精确 2405.20917v1](https://arxiv.org/html/2405.20917v1)，标准完成，Ch44，保留在报告。
- [New #323](https://web.archive.org/web/20240603030243id_/https://arxiv.org/list/cs/new#item323) → [精确 2405.20988v1](https://arxiv.org/html/2405.20988v1)，深入完成，Ch36，保留在报告。
- [New #363](https://web.archive.org/web/20240603030243id_/https://arxiv.org/list/cs/new#item363) → [精确 2405.21066v1](https://arxiv.org/html/2405.21066v1)，标准完成，Ch24，保留在报告。
- 对读精确前版确认 Replacement #402 的检测/分割、#511 的停止边界、#539 的不同基础模型、#544 的计算用时、#636 的多示例组合为本窗需要处理的差额，具体章节和边界见正文。

## 定点恢复的 Skywork-MoE 作者原件

- [PR #9](https://github.com/SkyworkAI/Skywork-MoE/pull/9) 开始 UTC 06-03T09:24:53Z、合并 09:26:04Z。[该合入树 PDF](https://raw.githubusercontent.com/SkyworkAI/Skywork-MoE/23fbe5a8366719deeea5ee80bb69d007da5b5aaa/skywork-moe-tech-report.pdf) SHA256 `93528e2e42b2bb9e377da9241842a8bb9e163fdea245cf4ecef032edc28f5b77`。后来的 [06-12 arXiv v1](https://arxiv.org/pdf/2406.06563v1)提取文本相似度 0.9996686，实际段落及图表同核；[后到 README PR #14](https://github.com/SkyworkAI/Skywork-MoE/pull/14.patch)只增加该论文索引路径。采用当窗原作者正文，保早期 checkpoint/object 的分发身份与后到索引，不重新审阅其他候选。
