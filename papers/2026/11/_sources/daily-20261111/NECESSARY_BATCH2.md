# 后续必要证据与停止位置

仅Nov10窗口；不把摘要或下载文件记作Methods完成。本文件不替代README最终判断。root已完成域复用REVIEW，不重复重读。

## HiVe-Mem — 2611.12872v1：标准必要已完成，Books具体NC待root核

评分2+1+2=5。实际读精确HTML §3.1–3.3、§4.1–4.5及Tables1–2，因token口径这一具体问题定点补A.3与C，未遍历其他附件。主文文本备份剥除MathML，数值/公式以原HTML为准（特别是默认seed5+扩展2、degree4，不由丢失公式文本猜测）。

证据：episode名义256tokens但不强截interaction边界；summary/textual/visual anchors构图，以共享anchor的IDF加权再限degree；query语义seed之外只做有界关联扩展，selector逐episode对summary/caption/grounded crop/raw image/raw text作二元形态选择。MLP只用Qwen3-VL-4B训练，GPT-5-mini直接transfer；三个benchmark，WorldMemArena只Lifelong，6:2:2 split且排除adversarial，GPT-4o-mini judge与F1，不是真实长期部署/安全保证。

关键限定：等数量semantic retrieval对照支持关联扩展局部差额；去Vertical变成summary-only，同时改变可见证据空间，不能唯一归因学习selector胜过同信息/同token预算启发式。论文Tok为input+output，文本baselines明确不含建库图像处理，不能把不同模态人口混成统一成本；A.3仍未提供建库/selector训练全生命周期摊销，也未给TTFT硬件/并发SLO。主文90%token差额属于所测协议，不授生产端到端90%省费。可选artifact未核/未复现。

Books实际比较：AGENT-MEMORY Ch77实际430–455解释anchor recall→bounded expansion→预算内evidence assembly，graph不是事实owner、flat/fullcontext仍有合理边界；实际775–807保logical ID下raw/summary visibility、按query展开multimodal materialized views与raw回读/全维护费。HiVe所新增图召回和逐episode五形态selector是这条已有链的局部实现，实验没有独立识别selector优于匹配表示/预算策略，不新增长期算法优越命题。故具体已有覆盖，不拟创造gap或新写位；交root一次核NC。

停止：标准支持与直接反侧已够，不因5分默认追PPO附录/代码。若要采用新的自适应selector因果优越或全生命周期省费，现证据不支持，非当前强行补测任务。

## 其他可复用必要层

12464 Phrase-level Speculative与12240 PruneDon'tMerge标准必要由root R13实际完成，作者不重Methods；具体Books比较仍普通待办。12763 PORT由root继续标准必要，12832 FP4 Rare Facts与11739 Lazy-Pulling由作者继续；下载文件不是完成记录。

## FP4 Rare Facts — 2611.12832v1：具名反证域必要完成，拟窄Ch28差额待核

评分2+2+2=6，因“loss相近即知识获得等效”具体反证加深。实际读§2定义/假设与原HTML Eq1、§3–7全部关键对照、§9–10限制；不默认展开全部附录或证明。原主文备份剥MathML，不用于执行配方。实验为12–100M架构（最大96.6M）、≤1B tokens、RTX4090上软件emulated GEMM（FP32乘/TF32关），不验证Blackwell逐bit或原生吞吐；只AdamW。事实为固定合成biography六属性、1–256曝光，或占FineWebEdu 7.2%的插入，已见模板首value-token probe，不是真实长尾问答/改写泛化。

matched-token主要六seed：NVFP4曝光成本synthetic1.32、natural1.52；两者用BF16前向readout仍1.26/1.30，支持不只是评估时量化误差。matched-loss比的是BF16轨迹更早checkpoint，不是只变精度的同stage；natural BF16-readout区间含1，不能强签所有readout的lossmatched缺口。seed变初始化/训练随机，facts与dataorder固定，CI不包含不同语料顺序。

后向单独量化及等RMS/shape零均值噪声支持梯度噪声足以导致局部成本；不同形状同RMS不等成本。Adam双moment干预在2×NVFP4误差、8seed下分步幅缩小与update SNR损失；second-moment-only默认率近似降低LR但高LR失配，first-moment-only高噪声6/8发散。局部假设固定统计、零均值/无跨step相关，忽略曲率/遗忘/事实交互；fullFP4含biased gradient，不能把该机制或2/3份额推成全部FP4损失成因。提高LR恢复平均步幅未恢复成本，但仍不排未测率；checkpoint Eq1只排序、不校准绝对cost。BF16 cooldown和recipe改善loss多于exposure，但未证明重采样对其他能力无损或生产scale乘数不变。

实际Books比较：TRAIN-PRETRAINING Ch28 1542–1587已分GEMM路径、optimizer写回、operatorSNR与token-to-loss，并保仿真/真实硬件差别；尚未把到达平均loss与按事实曝光到达recall区分。因此候选窄差额是质量target不能只有token平均loss、应加独立稀有fact曝光切片（不新增完整Adam理论/数字配方，不授硬件收益）。尚未请求写位或写入，拟先供root必要证据/具体差额核验。

## Lazy-Pulling Cache — 2611.11739v1：必要可用性/界域完成，拟Ch61差额待核

2+2+2=6，因具名可用性与“impossibility/hardbound”保证加深受影响域。实际读精确v1 I–VI与VIII（III six invariants、IV fetch/commit/rootcause与V-A–G全部直接对照），没有把题名当定理。论文称“实验impossibility”：sentinel所取文件不覆盖其余tails、平台现有GC accounting不含snapshotter cache；这是具名配置的失败反例与架构论证，不是任何监控策略或任意Kubernetes未来接口均不可行的数学不可能性。

机制：stargz v0.18.2 fetch的io.MultiWriter让cache ENOSPC否决已获取的caller bytes；tolerant cachewriter保存失败、abort未完整staging，继续caller，coalesced waiter在miss后bounded retry/direct range；真正registry fetch错误仍失败，不授网络/源内容永远可读。另以有损非阻塞队列维持chunk/pin/advisory bboltindex，index只选which，drop估计+filesystem测usage触发howmuch，耗尽已知victim仍过预算则限速rescan；rename完成后才入index，open descriptor下unlink遵POSIX，crash后靠miss/rebuild修复。re-adopt与database handover失败报警区分恢复与实际unenforced。

评价：同AZ i4i.2xlarge registry/node、kindK8s1.36/containerd2.3.1、92GB专区/80GBbudget 0.95/0.85水位，280文件150.3GB全读，原arm在90%prefill273文件fail；修正两rep全读并5interleavedpairs中位+18.5%completion，不外推远registry/价格。index-onlynaive127kdrop死；修正301kdrop下du76GB，但3/95sample尚低估12.3–12.8%，依赖12GBheadroom；没有arrivalrate/收敛上限，故不签任意并发瞬时hardcap。2QvsLRU无>约5%可分优势，contended后续gatefail，不能签普遍等价；two-tenant p99 N2不足，3.4x inflation原因为未分离、初始已thrashing，fleet仅3nodes29%NIC未饱和/更快原因未instrument。SOCI/Nydus部分静态audit不是本轮runtime实测，也非托管云保证。未核完整code/复现/自运行故障。

实际Books比较：唯一PLATFORM-KSERVE Ch61 70–110已有eager/frontloaded/deferred不同支付时刻、Ready不能证明未物化文件、cache非imagefs owner与snapshotter恢复；尚缺把cachewrite的可选缓存失败从caller读取隔离、advisoryindex与filesystempressure分责，避免“只补监控/驱逐旁观pod”错修。拟在旧snapshotter约束段后增加窄两段，不改旧失败证据或把本日自测当已实现生产默认。不把registry/网络失败包进安全保证；具体PRE及owner/相邻交接待root必要层后送。
