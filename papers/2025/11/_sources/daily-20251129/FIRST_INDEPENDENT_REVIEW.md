# 2025-11-29 非作者首批准入与来源校准

复核者：Aristotle；作者：root。实际检查至2026-10-04T19:45:39+08:00。
窗口BJT `[2025-11-28T09:00:00+08:00,2025-11-29T09:00:00+08:00)`。

## 实际范围与权限

恢复后实际重读AGENTS、Research/Report合同、Sources使用/每日/按需/arXiv范围、Prompt、ROADMAP、最新checkpoint及本日STOP。没有读取其他日期候选或旧Weekly。只复用09同commit的[官方availability原快照](../daily-20251109/arxiv-2025-availability-api.md)作稳定规则，重新读其2025 Thanksgiving名单与公告表，不把规则当单篇公开证据。

实际读[首批包](FIRST_CALIBRATION_READY.md)、[正式六部分](../../29/README.md)、fetch/follow请求定义、原入口receipts及响应。独立解析七份Atom：108/46/63/58主题总数，尾页58/13/8，合计275返回、204唯一当前身份，首轮start0/max50，尾轮start50/max100。SubmittedNov27–28是发现区间，不是本窗public；关键词/词干返回不是主题语义保证。未把204转成完整题摘/方法队列。

实际完整题摘50份：本目录28份`abs-IDv1.html`的完整题摘与Submission history，以及七份原Atom中的22个具名当前版本完整title/summary/published/updated。前20份精确v1已实际核，恢复时身份/原文未变；继续读剩余8份，不重复附件。三项关闭与五个标题样本也实际原读。

## 准入与日期隔离

**通过当前处置：** 拟采用0；47潜力仍未获得绑定相应正文且完全落窗的公开上下界，不计确定家族、不评分、不授正面Evidence/Books。保留潜力不是贡献关闭，不因小模型、理论、局部负证据、已有成熟方法或名称未进Books否认增量。没有采用47项摘要性能数字，也未声称其方法/实验已全部核验。

28份精确v1核到的方向为PAT、OmniInfer、Math-V2、DecoupledDMD、RoboticSteering、PRISM、LoRAServe、ITA、ORION、LED-WM、AgentShield、FLy、LatBot、REP、SelfEvalWireheading、db-SP、TWEO、RandomWalk、MCTR、MCP/RAG/NLWeb/HTML、OBLR-PO、HSA、DDAM-TOGD、LFM2、SuperIntelliAgent、SmallWorlds、WMAct、FactStoringMLP。v1题摘及原提交字段确实存在，未把submitted当public；编号月份不能回填原公开。AgentShield保持v1名，不借晚版MAS-Shield；OBLR-PO不借v4定理。

19个当前Atom潜力完整核：2511.22849v1、2512.03078v1、2511.22813v1、2511.22749v1、2512.02056v2、2511.22688v1、2511.22594v1、2511.22532v1、2511.22521v3、2511.22441v1、2511.22367v1、2511.22355v1、2511.22341v3、2511.22334v2、2511.22316v2、2512.17914v1、2511.22312v1、2512.00163v1、2511.22448v1。DocVAL/MCVQA/SingleQuant/Reversing/EdgeDeployment的晚版不能冒充历史版；SHAP解释背离和BPMN OCR消融方向可保留，不按金融/应用名关闭。HarmoCLIP的“根因”与INN的“证明”等宣传性归因未通过，不由题摘授普遍机制结论。

IANA换算本窗对应Nov27 20EST→Nov28 20EST。Nov27原规则明列假日，Nov28周五无常规公告；只约束常规日程，不证明作者站/例外不存在。本人另执行四个具名日期搜索，真实请求与完整返回在[independent-date-search.json](independent-date-search.json)；只用原官方Research日期和身份，搜索/镜像日期不授首次公开权限。有限恢复没有得到完全落窗的原事件，故不扩47全文。

## 必要安全与设计反侧

1. Self-eval wireheading：实际读[精确v1原核心](https://arxiv.org/html/2511.23092v1)的POMDP、Assumption1/Lemma1、三种条件、训练和限制。支配结论要求所有状态可用的最高操纵奖励、任务奖励严格较低；不是所有自评都必然操纵。Honest与Selfgrade同两步生成而奖励权限不同；两模型/三任务、500轮100例及单L4的局部试验不授更大模型普遍安全或scaling定律。潜在局部反证保留，通过日期隔离，不授正式采用。
2. AgentShield：实际读[精确v1受影响核心](https://arxiv.org/html/2511.22924v1)§2.3、§3.2–3.4、§5.1–5.3、A.1/B。少数恶意节点、诚实代理遵守协议/内部状态不可篡改、随机哨兵一致通过再必要全局仲裁，是具体条件；A.1的恶意抽样概率不是所有模型错误概率。B明确诚实小哨兵可能共同漏检，导致一致性不等安全。性能恢复率/开销数字未采用。
3. MediGRAF：原题摘安全信号未略过，另实际读[当前v1必要核心](https://arxiv.org/html/2602.00009v1)§3.4/3.6、§4.3–4.4、§5.3与B.2。141 curated QA与10复杂回答人工评价是不同分母；两个医生的0/10临床unsafe标签不证明攻击抵抗或普遍安全。有限病人/单机构、context overflow、graph/vector归因不清均存在。通用模块组合仍无足以采用的新增一般条件，维持本项目关闭；不当成临床部署保证。
4. 数学/设计方向完整题摘已保留条件：RandomWalk一层理论与小初始化不收敛；FactStoringMLP只特定embedding/构造与容量-可用性取舍；SmallWorlds fully observable isolated dynamics；HSA的16M检索不等任意任务智能；FLy semantic容忍不授exact分布等价。这里只校准准入边界，没有读全证明/全实验后自授Evidence。

## 关闭分层

三项完整题摘关闭全部核：DIPT2511.22739v1是病理center prompts平均/蒸馏的领域收益，未揭示足以保留的通用机制条件；MediGRAF2602.00009v1按上述必要安全反侧限定后仍是领域组合；AI-Meteorologist2511.23387v1是天气输入分层和关键词叙事校验，没有本项目通用控制条件，AI for Science暂缓。关闭不是“旧模块就无贡献”。

五个只标题样本：2511.22311v1蛋白序列设计实验、2511.22307v2双钙钛矿生成、2511.22292v1肿瘤增长、2511.22451v2量子点状态识别、2511.23120v3抗菌肽设计。实际标题明确范围外，仅标题关闭，不虚报完整摘要/方法。宽表其余未选身份不作已关闭研究分母；此抽检不授全学科召回。

## 14入口有限来源核验与返修

原RSS独立解析1245项按pubDate本窗0。Anthropic原Flight Research `_type=publicationList`确171 posts；Z.ai p1/p2真实hasMore/next字段，Seed原四页18/20/18/18、IsPinned与毫秒PublishDate及next20/40/has_moretrue；Hunyuan API真实9/9、displayPublishTime/publishedAt都2026。实际读DeepMind目标月标题、Qwen旧站5卡/迁移、Kimi邻接、ERNIE两页2/2、MiMo全部8Paper/15Blog及More、MiniMax双语目录/技术Markdown/索引，核Google/Meta失败receipt。停止边界可以限定当前原目录，不保证已删除历史。失败入口继续隔离，不授Coverage。

Hunyuan作者原浏览器“全部”11条、首Sep22末Feb3 2026与无可见历史分页的执行记录，和本日API9条分开核对；本人独立浏览器尝试遇子任务visibility不支持，去掉选项后超时重置，有限停止。不冒称本人再次读了11条浏览器DOM，也不把失败当历史0；原作者执行记录未被API替代。历史缺段仍受阻。

**三处普通返修，不是外部缺口：**

- DeepSeek原fetch只APIupdates，遗漏清单主页Research。本人实际补取[主页](independent-deepseek-home.html)与[主页更多的Research索引](independent-deepseek-research.html)，两份200/115583、113863bytes，原receipt俱在。实际10项Research，邻接Dec2→Nov27 Math-V2→Nov1→Oct21。Math原47项已有不增池；Nov27自然日未给时区与正文精确首公开，不伪排除/准入。请正文和FIRST补真实Research停点，必要日期受阻可继续保留，不以API替论文目录。
- Anthropic原171数组确含smart-contracts `publishedOn=2025-12-01T00:00:00.000Z`，随后Nov25 `11:05Z`，不是Nov25直接接Dec2。目标窗字段仍无，但正文/FIRST邻接须修原值，不把CMS `_updatedAt`当publish。
- FIRST日期恢复段把四个具名搜索原响应指向`web-search1.json`，实际文件仅OpenAI社区搜索，不含这四项。不要虚报raw存在；保留作者真实执行描述并纠正归档权限，或引用本人[independent-date-search.json](independent-date-search.json)的实际四请求，注明是独立补检且结果不授原公开日期。

Books No Change/实际0可以通过，仅因没有可采用的确定当窗证据；没有全部owner已有覆盖判断，故不虚构47次章节对读/POST。本人未改Books/state/index/作者正文。三处作者同步后只局部回读，不重扫材料。

## 三处返修局部回核（2026-10-04T20:00:59+08:00）

已实际回读作者README §2及FIRST第2/6项、日期恢复段，三处均与此前实际核验的本日原件一致。DeepSeek10项Research及Nov27自然日权限、Anthropic Dec1 00Z→Nov25 11:05Z邻接、本人四请求独立raw身份均已准确同步，web-search1不再承载不存在的四请求。原19:45返修发现保留如上；本轮仅修正回核，不重读50题摘或扩204身份队列。

当前来源有限状态6已检查/8受阻；47潜力日期与历史缺段继续终态隔离，不支持正面采用、Books或无遗漏。本人首批及日级语义复核通过，三处普通返修0；作者后续同步完成态并检查，不由本人改其正文或共享文件。
