# 2611.18459v1 — Callo

Callo: Serving Cache-Miss Requests with Speculative Decoding on Invalidated KV under Prefill-Decode Disaggregation；exact https://arxiv.org/html/2611.18459v1 / RAW_html_18459.gz，Mon16资格既有。2+2+2=6：edit后KV不可直接复用且PD重prefill等待→失效KV仅作draftproposal，与exactrefresh并行、exactcomplete后重验commit→重审“失效等于无价值”与状态发布/写入生命周期。actual§4–6完整/§7前三完整段、A1–3/C1–6完整/E1–3与E2全反侧；未B/D/F全supp/图像素/代码/复现。

用sessionID前请求tokens含reply按保序identicalruns映新prompt，suffix重定位+RoPE增量rotate只修position不修edit后语义dependency；newspan+appendtail用Dinstance stagingchunk≤112，缓存exactprefix由原engine复用。mappedstate及newspan仍一律provisional，bf16KV必需/weightsFP8不代表FP8KV。无sessionID/所需cache不在/窗口缺超32row则不speculate；Gemma只SWAttention+full混合，不推GDN/recurrentstate自动支持所有hybrid。

remap完才发Pregistration/释放source临时引用；Pexact每layer/chunkcompletedblocks由CUDAevent→writerpush，不先阻forward。D自己stagingpromptrows放scratch，P写originalregisteredblocks、draft写prompt后，期间D读P可正在覆写的sharedcontext无锁/同步，**race只在proposal读口不作exactstate**；P最后partlyfilledblock+所有layerpush完成才finalnotify。验证切originaltable/free scratch须所有Dusers完成。Impl **TP1/相同blocksize**是当前要求，TP多rank只讨论future，不报已实现。

exactcompletion且step无KVloaderror才进verification，promptlasttoken+k drafts一个chunk重算draftKV，fixedtiegreeedy逐prefixaccept/首reject纠正或allbonus。CommittedKV是verification重算，非provisional拷回；reject重写hash避免污染prefixcache，unverifiedstate从不publish。sampling标准min(1,p/q)+residual只记录draft分布/相同processing且T>0/topk≤64支持，非任意samplerexact。Anymax与fixedtie是不同接口，不能两者都逐字同originalargmax。

async每scheduledstep记录span/draft/verify role，decision下一尚可schedule步生效；abort/preempt也保registeredblocks至Pwrite完成，scratch待Dusers退出，specabandoned回remoteKVwait。10s未registration回退/30sP保留，非任意networkfailure/epoch自动恢复证明。No source/kerneldiff声称只作者提供，未本项目实现验收。

Dready优先/noqueueadmit/free slot、≥256reusableinvalidtokens、stagingtokens*s activeB≤4096、scratchcap10%KV，offline20issues logitgap→productagreement/θ.3只是survivalproxy非独立真接受证书；earlystop不改correctness/可损进度，停草稿保已算proposal等exact。Ordinarynon-spec延迟+2%low/+6%capacity是真机会成本，staging/verification共享D算力非空闲免费。

2H200NVL141GB NVLink P1D1/vLLM.29/NIXLpush；Llama3.3-70B FP8weights+bf16KV、Gemma4-31B/Mistral3.2-24Bbf16。SWEagentL5/L10同100issues/T0记录，20heldcalib/80eval，main77session2224req；ctxoverflow/reply4096cap/只首requestsession排除，非全部agent生态。Replay固定recordedprompt/原replytoken数和tooltime，真实新generatedreply不影响后续prompt，故不是live agent解决率/能力测量；draft不知道长度。400swarm/12–33session274–1095requestcell、sessionbootstrap1000，mainmoderate两runpooled，不冒充分随机系统重复。

主ratios只**bothsystemscompleted**且全三系统图又sharedcompletedsubset；capacity用vLLM alone窗口+unfinished/unissued/queue增长补查，不生产SLO目标。13类load12/52/100来自Azure周ratepercentile映相对自身capacity，不是真实Azureharness全流量。越capacity有未发/未完hollow点不稳态收益。MainL5 all1.10/1.14/1.27 vsnativepush，CalloStream分离本算法路径；spec比stream低8%low/10%full，Dlimit2只3%/主要transfer收益。Completion及时处理贡献多数传输省费，layerstream本身1:1差小，不将全倍率归KVdraft。

624moderate被admitmiss mean0.8s/47%folded只选择subset；baselineexactlanding未直接record，用Presponse+meanpush estimate，不能精确每request归因。Singleidleablation392miss/18session无admit/earlystop、unchunked/111draft cap，49%[42,54]/1.155[1.138,1.181]，非在线所有负载。SamplingT.8仍greedyreference/固定length时延对照不证明整个生成分布实测同law。

Correctnessinstrumented另1928verify/44792committed无fingerprint/argmax/rollback违规，argmax来自**同一次verify**，batch数值会变，不能与另batchrun逐字相同。No mismatch不等无race一切硬件证明。0.75GiBreserve减少KVpool1.5%、增配.29GiBheadroom，scratchmean.24%peak2.71%，occupancymean24.6vs27.2但peak75.4vs75.1更高，非内存全省。96GPU只F拟合simulation，main3:1高loadspec0.99–1反侧、不能系统规模实测。FreshKVrefresh未见L5/L10独立accept改善，避免frozen额外1.1GiB才有益，不采越刷新越好/adapter切换有效；extendedreasoning长output稀释收益，placementprefilllocal替代尚议。完整重prefill、失效cache驻留/remap/rotate、scratch/staging与被丢draft、verify/copy/onlinepolicy/校准全费保。Books具体owner待核，不预处分。
## Ch48具体差额/窄PRE

实际Ch48 291–321完整SEED深前缀/浅起草、候选latentprobe与前后交接。已有confirmedprefix复用不承载edit后失效KV在exactre-prefill并行中的provisional用途；真正差额是失效payload仍供提案但不能发布/exactpromotion，重用等待而不跳修复。拟SEED完整binding结束后/候选来源更轻前一段+note，PD连接流程不在Ch55复制。

> 不能再直接复用的cache，也未必只能等待丢弃：prompt编辑使旧suffix的KV失去精确前缀资格后，可将其重定位成provisional状态，先提出草稿，同时由另一实例重算新prompt的exact KV。[一条PD服务分支](https://arxiv.org/html/2611.18459v1#S4)只利用这段修复等待，不让重旋位置代替重算依赖；异步覆盖期间混合新旧数据的读口也仅供proposal。Exact全部传输完成且无load error之后，验证必须换回exact块，重新计算草稿自身KV，仅发布接受前缀和修正后的状态；未验证块不能进入prefixcache。重算者写入的registered块须保留到所有远端写完成，本地scratch亦待使用者退出才回收，abort或抢占不提前释放。可投机窗口还受decode空槽与staging干扰限制，ready请求优先；全部重算、旧cache驻留/搬移、草稿及拒绝、验证和被扰动请求都计费。两实例cache格式、block/并行支持或完整收益不合时，停止投机并回普通remote-KV等待，不由较高acceptance、无同步proposal读口或少数fingerprint测试批准exactcache复用、任意硬件race安全和净提速。<!-- source-family:SF-2026-ARXIV-2611-18459 -->

本人note拟：`SF-2026-ARXIV-2611-18459` — Daily2026-11-17；exactv1§4–6/A/C/E1–3与§7有限必要，2+2+2=6，只失效KV在exact修复并行时proposal-vpromotion接口深入。保exactcomplete/step-role/hash/registered与scratch生命周期、TP1同block/bf16KV、bothcomplete/固定replay及transfer-vspec/普通请求反侧和全费，不冒实现复现或96GPU实测。PRE/SAVE/POST依真实后到层，不预I。
