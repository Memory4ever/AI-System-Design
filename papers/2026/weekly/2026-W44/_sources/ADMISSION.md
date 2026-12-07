# W44 新增准入与证据停点

窗口Oct25～31 BJT；只记录新增周级事件，不重复计七Daily的有效必要审阅。

最新：下列A1是首批历史停点，现新增8family均已必要/独核，5实际I/3具体NC及真实POST已闭，详见README/REVIEW R8–R12。EverMind带日期/blogs已恢复并读四核心，不再保主页伪受阻；Ai2按旧家族spotlight/无具名实质事件处理，不再以科学词作范围N。普通逐篇/Books待办0，整周DAY/完成态FINAL待执行。

## 首批准入校准请求 A1

- K1 Prime Mega MoE（官方Oct29），[原文](https://www.primeintellect.ai/blog/prime-mega-moe)，原件`raw-prime-mega.raw`。已读完整核心：既有DeepSeek前向融合通信/计算→新增重叠反向使同一融合路径可训练→需要分别检查layer和full-step费用，不能把3.11×与1.34×等同；2+2+2=6，标准最低投入，拟owner `TRAIN-DISTRIBUTED-TRAINING`。原文给8×H200/node、Qwen30B四节点/235B十六节点、16k、EP8+全局FSDP、FP8、full checkpoint与compile条件；尚需检查图表具体分母及实现链接是否支持拟采用的训练路径，不采用普遍性能或复现主张。DeepGEMM只因正文引用触发必要原件，不扩整repo扫描。
- K2 PyTorch v2.15.0（published_at=2026-10-28T17:09:49Z，BJT Oct29），[release](https://github.com/pytorch/pytorch/releases/tag/v2.15.0)，原件`releases-pytorch.json`首项。已读Highlights、Breaking至Pipeline：SAC effect策略、FSDP2 reduce_dtype=None改变真实累积/通信dtype、NCCL PG/device与P2P执行模型、DCP strides兼容，均具体改变正确性/状态边界，不凭版本号准入。2+2+2=6；涉及正确性故深入受影响必要层。拟采用命题随后按owner定点比较，不把所有108k release条目展开逐PR队列；安全/纠错相关条款仍继续看。
- K3 DeepSpeed v0.19.9（published_at=2026-10-29T23:42:23Z，BJT Oct30），[release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.9)，原件`releases-deepspeed.json`首项完整4505字变更已读。具体潜力是skip optimizer resume时ZeRO1/2 fp32 master不能由低精度model重建、AutoEP+ZeRO3 collective group顺序和masked softmax数值；1+2+2=5，正确性变更深入必要层。先核8891/8876/8782核心实际变化，再定最小采用，不声称整release已审/已进Books。

## 代表性贡献前排除

- N1 Mistral Large4 open weights（官方Oct29）[原文](https://mistral.ai/news/mistral-large-4-oss/)，`raw-mistral-chonk.raw`核心、数字与安全说明已读。正文是三周追加RL、公开weights、三档reasoning与多个benchmark/客户评价；没有披露新RL机制或可归因的质量—资源条件，拒答/攻击集局部97%也不支持“所有人可运行safe agent”。开放部署和MaaS条款是版本/可用性事实，不把已有MoE机制或改名重算新机制，不评分、不进Books；安全宣传及具体排除交独核。必要时只读本事件官方card/License，不为核验全互联网安全而扩池。
- N2 Sakana Oct27 GTM访谈标题明确商业角色/市场，不是模型或执行机制研究，范围关闭；Oct28 API平台与Oct30社媒分析将先读核心再判断，不沿旧周N直接关闭。
- N3 Recursive Updates最新自家原件Oct21 Flint、此前Jun11研究，本周目录无新条目；媒体列表并非可靠统一日期序，已浏览实际日期不以首行推全站零发布，未扩读旧Flint。

## 来源扫描边界（首批）

16个官方周级入口实际HTTP200原件已保存`raw-*.html`；13个releases API `per_page=30`第一页亦HTTP200。机构目录按主线日期浏览，BFL/PI/WorldLabs/SSI/Reflection/AMI/Thinking均已跨Oct25下界；没有遍历其旧Methods。Ai2 Papers仅year/venue，不可充当本周日级覆盖，转Latest首屏Nov3→Oct27→Oct23，具名Oct27 novel-judge说明待核心；Papers历史完整日期切片仍不支持全量覆盖。MindLab publications最新Oct16，Updates有Oct29 LoRA条目，待核心。EverMind主页无完整日期列表，实际链接EverOS releases22条最新Oct22；主页研究历史日期覆盖仍有限。Sand组织4个研究repo releases分别0/0/14/2，无本窗release；不把updated或当前MAGI2导航当本周首公开。

普通待办：余发布核心/必要反侧、具名机构原文、准入校准、owner/实际Books、跨日family归并及最终Weekly，均未称外部受阻。
