# 四篇标准审阅的独立必要复核

复核者：`nov06_org_west`（非报告/Books作者）。日期：2026-11-06。机构来源切片`ORG_WEST.md`已完成后才接此任务；已与`nov06_author`握手其实际读域及canonical `RESEARCH.md`的首7证据笔记。这里只核 2611.06876、06133、06057、06425 的标准必要，不复核root独占的06380/06545/06634，不扩全文附件或为5–6分寻找Books gap。

结论：四项标准审阅的限定结论均有原文支撑；一处术语窄纠已交作者。拟仅报告不需要人为升级deep或生成书稿增量。没有运行artifact、复现实验或验证生产性能。首公开日/准入已由root R1校准，本复核不重复该层，也不授全球first。

| 精确原文 | 本次实际读域 | 独立检查与结论 |
| --- | --- | --- |
| [2611.06876v1](https://arxiv.org/html/2611.06876v1) | §3.1～3.3；§4 setup及4.1～4.5、Table1～4；§6限制 | slot间独立、slot内accepted prefix顺序；repair改变prefix必须丢弃buffer，共享前缀cache收益不能与semantic acceptance保真混同。还存在标题/空slot marker直接接受、repair不再semantic verify的工程捷径，所以不写为所有内容均经过语义证明。Table1确有Gemma相对Hermes TGC -2.98/-4.07pp、τ3 -2.50pp；Table3 Qwenτ3 8.71s慢于OpenClaw7.68s。latency为20 matched inputs、目标单/双RTXPRO6000另加draft GPU，2048摘要预算；§4.4明确优化combined、完整task仍原实现。支持有条件降compaction stall，不支持同资源成本收益、语义/行为无损或统一task改进。标准通过。 |
| [2611.06133v1](https://arxiv.org/html/2611.06133v1) | §3.1～3.3及Table2/3；§4.1～4.6与Table4/5 | exact prefill、full KV保留；32-token page、prefix256/window/Quest，R32刷新，选pages的粒度是**每KV head**，而非query head。NSGA-II仅在2个search集各首100例上用accuracy+cost surrogate；held-out 21数据集分离，3pp为作者阈值而非noninferiority证据。搜索8.6 A100-hour等要保留；吞吐是128-token synthetic prompt、忽略EOS的固定生成长度，不能当真实长prompt端到端效果。短ctx overhead、GPT-OSS退化、4B部分best-speed质量下滑、dense大weights瓶颈均核。标准通过，canonical的`query-head top-pages`须窄改为`每KV head按query相关性选pages`。 |
| [2611.06057v1](https://arxiv.org/html/2611.06057v1) | §3全部联合模型；§4 allocator/manager；§5 setup/主结果/关键ablation；§6限制 | DRAM full expert pool与HBM动态slots把冗余容量从静态HBM解绑；group2预算、H2D与A2A争用惩罚和balance收益联算。η约.19、H2D约26GB/s是该topology校准，不是固定硬件定律。coordinator pin一次、CUDA IPC向worker buffer拷贝可支持具体metadata/共享内存开销处置。8node×8H100、DeepSeekV3.1、混合synthetic drift；B256相对最好B2约20%端到端，不等55%balance提升；B0的28.4%及B12812.4%对照不同。k10迭代、allocator<2%和小batch固定H2D占比、平台/模型重校准边界已核。标准通过，不扩大到任意互连/GB200效果或输入输出SLO保证。 |
| [2611.06425v1](https://arxiv.org/html/2611.06425v1) | §3.1～3.4；§4.1～4.3及Table1～3；§5后的Limitations | drafter无target hiddenstate依赖，diffusion+AR监督与36→31层prune/recovery支撑该实验；异步分支必须完整verified prefix含target新token匹配才cache hit，miss需同步重draft。C12/F2/384token预算与更大budget hit上升但speed下降均核。主表greedy/nonthinking；异步D3D/SSD/PARD2使用2H800，同步基线1H800；未比较同2GPU下target TP/每GPU吞吐。并发16的1.5–2.7x是另用1.7B drafter、Transformers/SDPA，不与8B主表混并。采用“作者描述target rejection sampling”的方法事实；没有从mean acceptance或greedy试验推出一般joint stochastic分布已证明。标准通过，不能写生产vLLM/SGLang或同资源服务SLO加速。 |

以上读域已足以检查作者本次有限命题及关键反侧，普通必要复核待办0。未读无关附录/代码不改称外部缺口，也不因此降分、删候选或添加第三技术Gate。作者对一处术语修订后，由root汇总到本日独立复核；未发生Books写入，因此这里不声称Books POST通过。
