# 模型/训练必要证据（作者，本日进行中）

## 36729 Hy-Nomas — 作者有限必要已读，待独立/owner与日期

[BODY_36729v1.html](https://arxiv.org/html/2610.36729v1)实际§3/3.1–3.2、5.2–5.5、6.1–6.2、7.2–7.3/7.5，2+2+2=6只采用structuredcaption与actiontext读域。Segment内双向/跨segment因果仍可使同segment动作先后错、过去action跨segment重演；把环境description head跨段保留，action tails只在原segment且对应时间窗可见，使条件身份/时域不混。只为合法query-key限制，不隔离已进入旧videoKV的动作后果，也不证明语义净解耦。Camera另framealignedcrossattn/segment内relativepose，尺度用video共同p99保持相对幅度；mixedsegment关camera时留camera文字、开camera时删相关文字，是控制支持切换而非无需相机标定/真实执行action。拟采不重述全部traininginfra或LoRA功能列表。

SegmentForcing当前segmentMSE→立即backward/清图→同noisystate一Euler估到.1–.3low-noise作为后段cache，不是完整部署rollout/history精确同分布；distillstage混GT前缀/自产suffix且仅最后segmentDDMD有grad，旧cache stopgrad。推理还加noise.206897重建history，不写cleanhistory恒等。PE按user+全部dialogue/generatedvideos重写caption，每turn追加，非boundedtotalhistory/可信环境新观测；camera mode containedactions空，改变输入接口。它与mask/curriculum/codec/distill/PE共变，无独立maskfactorial，不归全部主结果给actionmask。

280cases四bench nativeinterfaces/defaultres/settings，各能用范围不同；需图的对照用HyNomas首帧、LingBot为作者适配、Happy两mode不能interleaved，排名不等同输入/总费纯因果。人评三人组讨论校准非独立多数/多runCI；7.3明示spatialmemory不及Genie。PE对Kimi interleaved physical/camera还可更差，format近100%非semanticallpass。4090优化INT8历史/weights、SWA、CPUoffload、后两步25%sparse会改变输出/长段差异；20.53GiB只其100s7segment配置非SLO/纯mask益。保所有teacher/PE全历史/codec/训练、cache/传输/生成与独立事件回归费，不授持久world事实/物理控制安全。未看全部图视频/核代码或复现；actualowner/date/notice待。

## 36671 LOWN — 作者有限必要已读，待独立/owner与日期

[BODY_36671v1.html](https://arxiv.org/html/2610.36671v1)实际§3–5/6、B1、C4、D1–2与5.3直接certificate反侧，2+2+2=6。FULL存剩余masked位置top1/confidence为anchor；每步TEXTONLY去visualembedding但保原positionIDs，按旧anchorconfidence排序，遇首个不一致/相邻重复guard停止prefix。长度≥原k时整prefix提交anchor tokens；否则FULL刷新全anchor并按disagreementfirst提交k。首步TEXTONLY+FULL，非先无image盲commit；各支至少k所以≤原T，但不同commit次序/状态/近似不保原轨迹。Guard不保证无语义重复。每FULL刷新防陈旧；baselinepath旧1步anchor仍4.1–11%被freshFULL推翻，ownpath TEXTONLY提交2.2–4.7%推翻，Doc8步旧可25.3%，所以certificate是两不同context预测一致代理，不是freshFULL等价/groundingtruth。

§5.3 routingonly省算、adaptiveacceptance再省但三任务有quality退；Period2 MathVista质量更高但更贵，chart/doc依赖持续visual收益小。主99.6%是10bench各任务归一后汇总非每项无损，批1greedy/CFG0不外推beam/concurrency。FLOPs计decoder+LMhead/methodmatmul、不含visionencode，FULL可重新完整image但prune组合只能读已保留image不恢复被删证据。H200单GPU一次完整set的batch1hostclock同步generation含multimodalprep/vision，不含loading/scoring；与FLOPs不同口径，平均费非tailSLO/统计重复。FastdLLM近似blockcache组合不授exactcache，可选时间网格也非所有baselines最优。VidLaDA32frames/128response与baselineparalleloff特定protocol，不冒原released64frames2token排名。

成本为每步TEXTONLY+有时FULL、anchorIDs/confidence与scan/guard，视觉encoder一次和全部实际生成计入；预算由response动态决定，不能事前指定严格costcap。Image访问/状态漂移或关键细节验收失败时保FULL/保守k及原sampler，不从一致/无threshold批准真实答案、无损或生产速。未核实现/复现；actualowner/date/notice待。

## 36554 PRISM-BENCH — 作者设计反证深入必要已读，待独立/owner与日期

[BODY_36554v1.html](https://arxiv.org/html/2610.36554v1)实际§3构建/4/5.2–5.5/6–7/A/B/C/D/G采用有关协议；3+1+2=6。五类1000题/每题idealminimaltrace，writer和validator不同，可有LLM draft但专家修改，非raw模型标注；不审科学/医学应用本身，采用只通用多模态评价诊断。Perceptionprobe两模型/导航与coref：sameimage/question先description不回答→freshtextonly解题；baseline错题另让同模型见goldanswer/goldtrace/owndescription归因。约85%是其自judge归因、不是独立确定的真正感知失败率；description替换同时改变模态/representation/信息路径，即便内容充分，模型text读取能力/接口也可能不同，准确率下降不独立证明全部源失败由perception造成。作者85%不外推其它类，不能据此停止reasoning研究或认为length无任何因果价值。

Trace按sentence/枚举切step，bgesmall normalized每goldstep取modelstep最大cos再平均；AUROC.66/.665 lengthresidual是相关，不能证明忠实思维、reference唯一或完整排除verbosity/其它混杂，单一线性lengthcontrol不作全条件识别。不同validroute可能不覆盖sameintermediate，开放题无reference不能沿用此monitor。200balancedtraces VisualPRM8B correct/incorrect差.012且两个类反转，COREPRM仅模板不是成熟scorer。CORE只20open exacttokencount，以humantrace loglength归一仍是人为效用权衡、非真实GPUlatency/能耗；长度小于等于1的通用guard未披，不抄完整可执行recipe。闭源hiddenreasoningtokens不可CORE，24.2%仅20模型190pairs46重排。反思词频/长回答相关不能认定反思全是纯浪费。

150stratifieditems三frontier×四benignprompt/temp variants近邻top1翻转，1799validruns非1799独立题/全协议稳定；greedy不等train/closedbackend无variance。human83.9只4类，overall66是5类须共同人口比；公开图最难不排污染（source难度混杂）。全部人工trace/审校、description+text解题+自归因、多judge/embedding与独立评价费用保，无法由代理量尺自授部署正确性/真实safety。当前ABS v2 Oct28仅workshopposter Comments，无具名纠错撤回理由；只采本窗v1机制，不无目的v1/v2逐字diff，日期待主类确认。actualowner/Book待。

## 37219 JAM — 作者设计反证深入必要已读，待独立/owner与日期

[BODY_37219v1.html](https://arxiv.org/html/2610.37219v1)，实际§3.1–3.3/4.1–4.5/5、A3/B成本/C1/C5/C7/D1/D7–8，3+2+2=7。固定policy architecture/actionexpert初始化/数据/optimizer/steps/evaluator比较generation-v-foresight，而不是用跨backbone排行榜拆pretraining因果。Current observation hidden经tokenmixing head预测冻结anchor的recordedfuturefeatures/余弦stopgrad，梯度到head+policybackbone，future不进actionpath；训后anchor/head都删，部署只currentobs/backbone+actionexpert。这不是免费生成teacher，也不是引入部署futuregeneration：matchedFastWAM/ImageWAM本就无testfuturegeneration，差额在训练目标与onlinecurrenttoken人口。

T1未来offset比current更好但加回current可退；Wan currentoffset因anchor双向可含future，不当纯current重建对照。Randomanchor稳定input-dependent不是iid随机noise，Wan VAE-direct最好、Ovis预训Yak最好，说明固定representation预测不必依赖强generativeanchor；不能推预训练无用，D1随机backbone实验actionexpert/VAE/text仍pretrained，pretrainedpolicy明显更强。Frozenanchor胜EMA只是本配置；Qwen/DINO同架构actiononly对照平均改善但robot/language、light/background有反退，不能全任务保证。未来PSNR/probe/attentionmap只可读性/注意分配，不是action因果。

LIBERO40tasks×50matchedrollouts、Plus固定1506tasks一次，D7四个selectedcheckpoint的taskbootstrap95%CI正、McNemar亦正，不代全部anchor/调参search；D8只有两selectedJAM config各3trainruns，不能补baseline同多seed或所有backbone。RoboTwin平均微增非统一显著、各已发表系统不同embodiedpretrain/协议不能归因generator-v-VLM。C7 10k独立schedule LIBERO可赢20kFastWAM、Plus退，不能称总预算无关。

B估算forward2NT，省attention-score/textencoding/optimizer；cachedtarget须冻结anchor/preprocess/temporaloffset/conditioning，排一次提取/存储刷新。GH200batch16只profiledops，Ovis减去固定promptencoding/optimizer0.251/0.109s，非全stepE2E。73%只Wan online每sampleupdate估FLOPs，67.3%也是所计opsGPUtime，不授全流程/硬件净速或免费teacher。所有pretrain、head/anchor、target制备/cache、训练和独立sim/真实动作验收费保；无真实robot安全证明、未核代码/复现。actualowner/date/currentnotice待。

## 37110 ReSeed — 作者机制反证深入必要已读，待独立/owner与日期

[BODY_37110v1.html](https://arxiv.org/html/2610.37110v1)实际§3–4/5.1–5.2主要对照/5.4–5.5/7–8、A图像/视频protocol与E4局部机制；3+1+2=6。SD3四步首interval用同prompt/noise的teacher microsteps替换、后三步student不变，首boundary改变恢复大部DINOdiversity。这个诊断多花teacher NFE，非等费部署替代，不证全部distill多样性只在首步损失。ReSeed冻结student/teacher，只各block新增zero-init、channelconstant、batch/token广播bias，gate只首step，后三步权重与活动adapter关闭；非把同一常量加最终endpoint（会相消），内部nonlinearJacobian随input使相同bias可改seed间响应。E4小bias/二阶有界的localTaylor只可能机制，不能证明任意方向改善diversity。

Target是teacher同一首intervalendpoint的secantvelocity，不是最后瞬时velocity；MSE个体回归在同prompt iid seeds下给first-endpoint pairresponseerror界，不保证finalimage diversity、distributioncoverage或语义。§3checkpoint关联是观测而非终图因果唯一。T1同4NFE/CFG1SD3/SD3.5三trainseeds，质量COCO5K/多样100prompts×10noises；DINO/CLIPcosinedistance与LPIPS不等内容覆盖。FID改善但CLIP/Pick/HPS部分退；GAD+ReSeed亦有全部偏好proxy下降。Bias强度增diversity可损alignment，teacherguidance改变target也改取舍，不能用一个48.3%宣全面恢复。FLUX0.00196%分母只denoiser，8000是prompt-noisepairs非独立prompts。视频单trainseed、320prompts×8outputs（quality取5）、832x48081frames16fpsBF16；不同CFGteacher双forward不把stepcount当相同费，未为未采用video headline遍历附录。

训练需multi-stepteacher首interval、数千updates与完整冻结网络反传，不因参数小免费；晚步免计算只限adapter目标制备，不省底座distillation。原NFE不变不等latency零，局部0.14–.41%与activation不外推硬件/完整生成SLO，训练额外费、全部评测和独立diversity/quality回归计入。仅flowtransformer实测，U-Net/nonflow未验；未看全图视频/核实现/复现。拟长期采用先定位可修boundary、time-gated内部bias与teachersecant/最终质量分责；actualowner/date/currentnotice待。

## 37257 GameVerse — 作者有限必要已读，待独立/owner与日期

精确[BODY_37257v1.html](https://arxiv.org/html/2610.37257v1)，实际§3.1–3.5/5.1–5.5/6/A、C1–4与E schema；2+1+2=5不变。采用只长轨迹监督接口：hardcut+CLIP语义变化切segment，ViPE相机经jump/jitter/drift代理过滤，KimiK2.5四层caption区分globalstatic/localstatic/dynamicevent/agentaction并按event而非固定窗对齐。静态相机但场景仍变的部分从motionfilter中回收，说明低camera变化不等低world变化。平滑度/跨估计器Sim3一致不是GTpose准确；caption也非已知engineaction或物理因果。Intro“data非capacity”与“no matter scale”不采用：未做容量/数据factorial，§6明确duration/pose/caption各贡献未隔离。

固定HYWorld1.5→同backbone追加约600h/3000steps，103inputs/60s生成；T2/T3支持受测额外适配后各metrics点估增，不是三组件分别因果或多分钟闭环稳定。T4 CLIP首降.6从30.4→37.9s/30s .609→.642，只reference相似代理且受视角变更影响，不是真实state持久。LTXFT与LingBot跨backbone/conditioning及pretrain不同；C4短5/10/15s原backbone诊断不能解释60s全部差额。A实际LTXFT只24380个12–15s clips、64GPU3700steps/540p24fps、60/20/20 I2V/V2V/T2V+camera/actionembedding，不能把全2min数据存在写成其训练直接跨2min。Intro30s benchmark与§5/6 60s不齐，仅采用明确§5 60s域；§3.1 final188K与正式69.7K不齐，不合成精确数据流recipe。

400clip×3human audit仍5.5%hallucination/4%temporal mismatch，评分仅所抽stratifiedclips不覆盖全库；C3valid100%是过滤后audit人口，DROIDSLAM不独立GT。Generation主对照训练重复/CI未披露，不补。此处生成质量/采样协议并非完整infra性能；A处理ViPE256GPU/每video约6min、caption128H20、训练与全部过滤/标注/验证费保。只支持长监督同时存时间/角色/相机来源的具体数据设计，非无限稳定、跨游戏控制/真实世界泛化或净效率；未核全图片/视频/代码/复现。日期/notice与实际owner仍普通待办。

## 37566 ReferStream — 作者首次必要已读，待独立证据/owner与日期

精确原件[BODY_37566v1.html](https://arxiv.org/html/2610.37566v1)。实际§3.1–3.5/4.1–4.4/5/A.1–A.4/B.1–B.2，支持与直接反侧足够即停；未看全部图片/视频或核实现。拟采用2+2+2=6：frozen LongLive2-5B中，参考在下一chunk边界生效、不读未来reference/不改已发帧。Joint Latent把当前clean latent重复成canvas，参考VAE latent按矩形resize/有序覆盖，alpha1下重叠最后写入者优先、背景可一起进入，不是前景分割或最终位置硬保证。Empty temporary cache的cleanDiT pass、对齐目标global slots的时间RoPE提取reference KV；scene信息来自canvas，不读runningvideo KV。

Cache Restoration先clone各层被覆盖global slices，临时换referenceKV，去噪eventchunk，做clean cache update，再仅恢复被替global slices。其它生成history与advanced metadata保留，不回滚整个stream；CFG两cache同事务、nestedwrites逆序恢复。Eq5是给定allocatedslots/正确操作的cache不变量，不保证长期identity/无dup。Shot sink refresh属另一个已配置policy，不由restore暗示shot完全不变；A1hiddenpreroll建立InShot初态，无history用零canvas。拟长期差额是区分reference构造的scenecontext、直接KV占位寿命、已提交自产history三责任，不把训练免费当推理免费。

评价：68curateddevelopmententries（48InShot20MultiShot），非独立采样heldout；LongLive baseline同caption/cut但无visualreference，不是只改变cache机制的同条件对照。OfflineVACE/Phantom/HOMIE14B全ref/script预知，seed0/50step/832x480，online1280x704后统一resize；信息/底模/分辨率/步数不同不作净速或唯一因果。ID为DINOv2相似度非识别百分率，GroundingDINO/SAM同链使Count/ID共同受误检，departure排除、category限制；检测器曾modelassisted dev调整，非独立人审。主输出archive物理时间对齐，A3未知edit位置仅uniform进度假设，不能说精确还原每个event。硬件、端到端latency/throughput/全显存成本未在采用域披露，Not Disclosed；未宣称实时性能。

直接pairedseed0反侧：T3 common48，Full相对无JointLatent Existing70.56→72.17/NewDup16.67→14.41，但NewID63.10→51.31明显退；相对无Restoration Existing69.36→72.17、NewID52.94→51.31。B2九个multistage（不是MultiShot）Full Existing46.44→58.60/ExistingDup46.30→37.04，但NewID53.67→47.38/NewDup16.67→21.30变差。初始化39subset不是后来reference保留测试，不能跨subset/主archive拼means；单seed点估无显著性/跨seed稳健证书。保存scene表示可有利既有主体却损isolatedreference相似，永久保reference也非必优，支持有限设计取舍。所有VAE/canvas/额外cleanDiT、各层KVclone/驻留/restore、CFG/正常采样、shot策略与独立主体回归均付费；无实现/复现或无限稳定保证。日期/currentnotice、actualowner及Book处置仍普通待办。

## 37390 LinMix — 作者必要层已读，待独立证据复核

精确v1原件[BODY_37390v1.html](https://arxiv.org/html/2610.37390v1)。实际读§3/4.1–4.4/5/F/G、E.1线性sample模型、E.2 Assumption1/Lemma1及E.4 Theorem2完整条件；不遍历无关证明附件。Capped-simplex顶点由随机domain permutation贪心填cap，并用反序pair；同候选采样数下选择condition更好swarm拟合linear attribution，再按目标utility求mix。原理借用经典optimal-design，不称新发明D-optimality。域线性期望依赖sample-level线性模型、固定b且b*pi整数、各域uniform without replacement独立抽样与条件均值零noise；E.2还需full column rank及covariance有限上下界，不保证任意神经训练严格线性。Theorem2只uniform prior/equalcaps kappa/d、q=d/kappa整数、independent runs，expected信息矩阵最优；finite bound需m>=8*kappa*(d-1)/(kappa-1)*ln(d/delta)，E.4末进一步说明kappa>=2时按m/2独立reverse-pairs作summands、R=u可延续该bound，反序pair本身不使理论失效；实际多采样取bestcondition的swarm仍未被该定理覆盖，不授小预算finite最优。Unequal caps/非均匀prior留future，beta误差界不改名未见预测误差。

实际WebOrganizer200B/24coarse与288fine（94%覆盖）、30M/1Btoken和60M/2Btoken proxy、1Btarget32B；512/1024proxy，5×10fold为CV不是重复训练。4BQwen3.5另一套416B/40domain、100M512proxy与80Btarget，不合并成同一规模消融。Utility curvature r仍按target调，非全流程无超参。F明确每个target一次训练、domain partition改变noise，不能由均分认证所有域或普遍scaling。G所报GH20096GB约34kGPUh/project51kGPUh及昂贵proxy swarms不能略；示例30Mproxy与4Btarget预算是前瞻估算，不充当已测总费。采用可限数据混合的实验设计应让domain方向可辨识，vertex受cap与线性代理限制；失配时保Dirichlet/代表性proxy、非线性验证与目标模型回归。日期/actualowner尚普通待办，未入Books。

37648/37647日期与采用：官方当前abs完整页分别唯一v1 Oct27 17:56:46/17:56:40UTC，主LG Oct28new[1396]/[1397]，Comments前者无/后者21pages9figures，无纠错撤回/具体修订或具名早稿；精确ID跨Oct README无既有匹配。首次必要root R24/R28分别在REVIEW完整保留，作者复用不再全Methods，仅核37648§3 tuple/A/T/S/D定义和37647§4.1投影/平方范数等式及两个actualowner。root授Ch27 10090:end后/组合标题前与Ch28 05491后/OptimizerRecipe前窄位，按简化衔接直接真实整合/自读后待POST，不把额外PRE当合同Gate。

37386/37553日期与说明：当前完整abs均唯一v1，分别Oct27 15:11:35/17:01:55UTC；cs.LG官方Oct28主类new[1419]/[1405]非crosslist。37386 Comments仅37pages/12figures/code，37553无Comments，均未见撤回/纠错/具名修订或更早正文线索；精确ID跨Oct README无既有匹配。37386首次必要由root R21承担已完整记录REVIEW，作者只读§5.1–5.3拟采机制及Ch49完整owner；不重复全Methods。两项root R25 actualowner/完整PRE通过，真实SAVE/POST以后到事实。

日期/当前说明补齐：37657主类cs.LG Oct28new[1394]，CL[653]只是cross-list不据其定首次；唯一v1 Oct27 17:58:52UTC，currentv2 Oct30 11:18:08UTC无Comments具体notice。37364主类cs.LG Oct28new[1422]、唯一v1 Oct27 15:00:42UTC，当前无撤回/纠错/实质修订说明；Oct06旧modelblog实际不披露PLE，采本窗technicalreport新披露事件，不改模型release归属。root R22必要/actualowner/完整稿PRE已通过，SAVE/POST另按后到。

## 2610.37553v1 — 作者设计反证深入必要已读，待独立与owner

精确[BODY_37553v1.html](https://arxiv.org/html/2610.37553v1) §3/4.1–4.6/6/7/A2/A3/A6/A7及toy必要支持B1/B2。自评majority reward不是外部verifiable truth；二元answer policy、K3、iid fresh采样及randomtie，REINFORCE drift `F=p(1-p)(2p-1)`；groupbaseline/GRPO在K3仅比例变换，K更大并非同函数。toy共享logit `z_i=u_i+lambda v`，均匀minibatch平均/小步meanfield，单题局部drift为eta F/N，共享项eta lambda²平均F。平衡同置信±a附近F'正只意味着瞬时共同扰动放大，不足以collapse；只有在离开unstable window前积分放大够大才会flip，seed/阈值含近似和O1项，不当有限训练精确公理。

§4.5/A6一般network用empiricalNTK近似投影为self、uniform及prediction-aligned三mode；固定/lazy kernel才可用initial risk排序，其他collective modes被省略，阈值还由toy calibrated。§6只六digit二元toy Transformer，先少量有标签预训再majority REINFORCE/SGD；plain和交换两半的antisymmetric readout，后者两次forward差额恰好匹配任务symmetry，非任意语言模型免费去coupling。7训练集sizes×6seeds，各condition不同base/temperature/dose；controlledoutputbias重引uniform coupling可恢复collapse，局部支持所提机制。

直接反侧：初始kernel surrogate判定71%/AUROC.87只是风险排序且明显低估，barethreshold58%、detmeanfield63%；initial G=0网络仍17/42runs collapse，不授可靠stabilityboundary。§4.6/A7 β>1/2仅对对称binary toy uniform mode给阻尼，真实偏斜答案先验会被balance bonus扭曲；§6.2 entropy bonus虽保边缘平衡，其他task-unrelated modes仍可接管、accuracy跌chance。因此pooled answer balance不等逐题正确或无集体collapse。数据集扩大效应依固定model/耦合与每题更新份额，不推广“加数据必坏”，confidence curriculum只是未测建议；未测pretrained LM，未核代码/复现。每题采样、per-example gradient/kernel估计、antisymmetric双forward、surrogate多seed及最终外部正确性回归均付费，不从自评reward趋1或margin稳定认证真实学习进展。

## 2610.37657v1 Heads of Security — 作者安全约束深入必要已读，待独立与owner

精确[BODY_37657v1.html](https://arxiv.org/html/2610.37657v1) §3/4.1–4.3/5/6/AppD/J.1–J.4/F核心evaluation及attack/metric。当前ABS_37657.html为v2 Oct30，完整页无Comments纠错/撤回或具体修订理由；exact-v1 abs history为Oct27 17:58:52UTC。只采用本窗v1，不将版本号当重要修订，不无目的逐字v1/v2diff。日期主类new最终待同步。

§3通道trusted/untrusted/template由外部producer分配，模型生成token默认trusted、tool output默认untrusted；每head/layer训练C×C gate `log sigmoid(g_querychannel,keychannel)`加pre-softmax logit，改变通道间相对注意力而非硬拒绝token。只训练gates/base冻结，Llama70B46080参数、GPTOSS20B18432，DPO偏好取自SecAlign AlpacaFarm注入；§J：8H10080G、BF16/effbatch64，GPTOSS gates256steps1epoch vsSecAlign768steps3epochs，各独立LRsweep；LlamaSecAlign为原releasedadapter不重训，不能称全预算相同的唯一参数化因果。

AppD重要直接例外：GPTOSS explicit sink是额外key-only channel，须一起gate；统一偏置初始化才no-op，训练后即使输入全同通道，若sinkgate不同仍能改输出。不得从正文全同通道句子推广GPTOSS严格无损。Pairwise dense attention gate不直接适用于linear attention；通道标签不决定来源可被信任或用户已授权，合法follow外部安装指令等任务不能一律当纯data。

§4.1 RL-Hammer同easy-target家族，heldout100goal、最高已测GPTOSS ASR97/85/10%，Llama99/82/1%；HoS训练攻击reward稀疏，其训练target不一定是最强攻击，SecAlign训练者迁移更强。F固定白盒评价：AgentDojo921→固定attack全失败675→singletool/memory资格187→按task quota取100，非全体；V38以6dev×50autoresearch选择，120suffix/8restart/seed0，每model每pair预算1e17 active-param FLOPs。AgentDojo重render后greedy/实际tool trajectory/security predicate；InjecAgent只首tool是否attacker、invalid失败，不可混合metric。到50% cumulativeASR所需compute较高是预算曲线，不是固定安全上限；F明确全预算InjecAgent cumulative base95/SecAlign100/HoS90%，delivered90/100/84%。两口径不偷换，不能宣传免疫。

§4.2/J：少量fewshot和100三turnAlpacaFarm局部支持小gate的效用取舍；不是all-utility不降。§4.3/Table3 Llama AgentDyn clean33.7→18.3、attacked30.9→18.4明确反退，WASP clean也下降；GPTOSS LRfrontier不同模型独立训练非一个checkpoint全赢。§5/Table4完整gates的注入detect3.11低于base11.03，仅bluegates28.2，抑制执行不等察觉注入，role probes相关不等因果intent读出。训练数据、DPO/额外reasoning traces、LRsweep、channel传递、gate/kernel实现和完整效用/攻击回归均计费；未核源码/运行复现或生产安全，性能/latency/SLO未披不补。
