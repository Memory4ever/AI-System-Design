# 2611.18516v1 — StreamEmbed

StreamEmbed: Real-Time Indexing from Pixels for Screenshot Retrieval（R245实际官方Atom恢复，HTML无h1）；exact https://arxiv.org/html/2611.18516v1 / RAW_html_18516.gz，Mon16资格既有。2+2+2=6：连续screenshots独立全编码付重复费→input邻域drop/相对缓存snapshot变化重算ViT+LM与周期refresh/adapter→重审局部像素稳定≠attention依赖闭合的近似语义与索引消费者。actual§4–6/T4–6、C/D/E/F必要，未全A题例/H个人屏幕例或图像素/代码复现。只modelencoding/retrieval计算，未操作真实私有屏幕数据/未授监控或隐私许可。

QwenVL16patch→2²视觉token，1280×704=22×40blocks。Spatial当前原image left/up像素L∞比较可parallel，不依前keep决策；drop前ViT所以skip两塔，gridkeep每3²uniformregion代表防空白面积完全被抹；pos保原coords不等全信息无损。Temporal比较**cache上次实际重算时的block**而不是前一frame，防慢改每帧小却累积越阈值；每层只更新changedQKV/输出，其他keep读旧cache。双向ViT未变patch也依变处，causalLM旧visualtoken也依变前缀，**均近似**；suffix每次重算读混状态，不使其成为exactfullencoding。重算比例阈/每10frame refresh限制age并未证明误差上界，“boundsdrift”只heuristic，50秒也非时延/SLO保证。

原问答encoder FT LoRA再另screenshotadapter初始化/冻结teacher/fullimage→prunedstudent的cos+rankingKL+hardnegativeMarginMSE，query仍第一encoder，merge无新增branch不等训练制备免费。Consistency只train **spatialpruned** images，非所有temporalstale支持已训练；与teacher接近只proxy、retrieval需独验，不授pixeltruth/语义完整。

ScreenMemEval三histories（2instructedhumanworker+1singlepersonaagent），非多年随机用户；H1test5111/H23507/Agent1808=10426，train1000/val315earliestH1无questionoverlap但同worker/apps/重复任务相关；H2新worker/AgentUbuntu新OS有有限transfer。QuestionsOpus看annotations非图/OCR只是避免两index偏爱，不是全标签独立；samegeneratorjudge判唯一，Agent另astrascreen-action支持检查。Multi人为合并taskannotations/模型remove-onefailfilter，可能偏难类；记录级relevance一整record约71screen即使许多frame无证据，mainR@10不是answeraccuracy或每retrievedscreen真支持；Agent有evidenceonly另报告未全A核不补rate。未humanprivacy审计不授真实屏幕采集权限。

M2Pro EC2mac2/32GB idle，GPU MPSfp16/CPUfp32 8threads，oneframeordered/recordresetcacheempty，latencyreadimage→embedding含OCR；30/30/20recordfirst50或少，全流tail/workload不同。ReleasedQwen Conv3d换linearmap本来GPU2.33→1.65s占总提速一部，cos≥.99986是finitefp16相近不是bitexact；prune1.00/temporal.66，全部3.5×不得全归reuse。CPUlinear没提速仍可压1.97s；H2GPU.84更慢than强text.65，仍非所有realcapture≤1秒（P991.47–1.77），meanfitcapture不代硬deadline。

SameFT fullR83.4/84.5/58.2→final82.1/83.3/57.6，非无损；gridkeep0.15s换Agent恢复，adapter只部分。OtherencodersVultronAgent60.4→56.8、SigLIPSo49.6→46.9更退，不以平均1.3掩cell。只ViTcache用于linearattentionVultron，不推GDNstate任意局部缓存。Sameτ迁model弱质量边界，FtestedR20/40与不rho在H2质量±.2不授全长期drift界；Ffp16reference83.6/57.4与main83.3/57.6口径不同保。

Fiveyears2.1M/year是复制真实embedding加Gaussiannoise模拟，不实际五年screenstream；64B每512signbits只RAMcodes，SSDfp16fullvectors+rawscreens/output全部存储未消，top1000重排费用在。Search56ms+query52≈.1s是simindex尺度，不producer.66s的全服务/隐私生命周期。HNSW/IVF丢recall、PQsmallloss不精确等价。LoRAr32两塔/InfoNCE1000Q2hardneg300steps，再adapter300step/teacher/candidate/全部选参；cache配置估.46GB常数不计原history/index增长，完整store/SSD/重排/refresh/质量回归全费。

## Ch23具体差额/窄PRE

actualCh23 1548–1555 targetagnosticcontext跨target复用及LLM层条件交接，4417–4436 EcoVGGTclosedgraph精确分批/streamreference完整链。已有“依赖不变才复用”但未承载screenembedding局部snapshot门/近似跨依赖reuse与alwaysrecomputed读出的差额。拟targetagnostic2602.21341完整段后/“逐层语言条件还可以…”前一段+note，不复制索引机制Ch76/记忆Ch77。

> 连续图像的局部内容未变，并不保证该位置的深层表示未变：双向ViT会读取别处，因果语言层也会读取已改变的前缀。一条[受限截图编码分支](https://arxiv.org/html/2611.18516v1#S4)仍以各块上次实际重算时的像素snapshot作变化门，只重算变化块，保留其他位置的旧KV，并每次重算最终汇总suffix来产生新的检索向量；这是一份有损计算协议，而非由相同像素认证exactcache。相对缓存snapshot比较可避免缓慢变化被逐帧门漏过，周期或大范围变化刷新则限制旧状态年龄，却不提供通用误差界。保留网格代表及向完整图teacher对齐可减少部分检索损失，不能把相近embedding或record级Recall当每帧事实完整。截图/网格与位置、最后重算snapshot、两塔cache和refresh、截图/问题encoder及索引版本须共同保存；全部变化检测、teacher适配、刷新、驻留与真实检索回归计费。细节、依赖漂移或费用失配时，保全图重新编码、较保守刷新与可信原图回读，不由较少token、固定活跃cache或平均capture间隔批准长期无损和硬实时。<!-- source-family:SF-2026-ARXIV-2611-18516 -->

本人note拟：`SF-2026-ARXIV-2611-18516` — Daily2026-11-17；exactv1§4–6/C–F必要，2+2+2=6，仅lastrecomputesnapshot门/跨依赖近似cache/每次汇总读出接口深入。保周期refresh无误差界、spatialtrain-vtemporalstale、Conv3dlinear分项/逐history与otherencoder反侧、record级标签/合成五年与SSD全费，不采隐私授权/实现复现/硬deadline。PRE/SAVE/POST依真实后到层，不预I。
