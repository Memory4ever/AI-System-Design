# Jun27：六项候选选择、检索及多模态信息流的标准必要审阅

root（非Report作者），2026-11-06。27268/27280/27281/27306/27317/27325保持原5/6/5/5/6/6，准入/Jun26日门复用。四exact-v1 HTML实际200并保存 `ROOT_BODY_2606.<ID>v1_20261106.html`；27306/27317的HTML404，有限转同版PDF实际200，保存同命名`.pdf`。没有扩源、重读旧版、下载数据/模型或执行机器人/实现；下列仅必要层READY，Books实际采用另核。

## 2606.27268v1 E-TTS

[HTML](https://arxiv.org/html/2606.27268v1)。实际读§3.1–3.4核心、§4主要设置/消融/成本与真机、直接配置相关Appendix0.B.1及0.D限制。每reasoning采多action，按history-aware Qwen2.5VL7B reasoning评分与LLaVA7B action评分乘积选pair，再把拒绝批次的verifier反馈加入下一批context。Actionverifier的90k paired好/坏标签来自与GTaction的MSE，不是接触安全或实际成功oracle；乘积/normalization也不是独立事件成功概率。**ε-greedy随机分支绕过高分阈值**，因此η不能叫每次effect前必过的安全门；迭代是inference重采样，不是policyweight学会纠错。

E-CoT/EmbodiedR1/MolmoAct/π0.5的有限SimplerEnv/LIBERO等配置、24trials/task；基线采样数按平均迭代而非全部相同实际calls，参数搜索/历史长度/更多samples均有退步。Appendix默认history3、每10步验、20actions/20batch，而MolmoAct写“reduced”却给25，三次实验又固定seed42；不据文字补造独立seed或单一已闭吞吐合同。真机Franka3四task、各100demo、40trials/policy，不能由自纠个例外推模型预训练因果或实时安全。vLLM/prefix-sharing只是部分成本优化，全部生成pair/双verifier、feedback、memory和失败恢复都付费；秒级TTS限制动态控制，不授完整SLO。标准完成；若Ch26已有candidate/真实执行验证与控制时钟分责、Ch80已有可错反馈状态，具体NC有效。

## 2606.27280v1 hierarchical normalization retrieval

[HTML](https://arxiv.org/html/2606.27280v1)。实际读§3机制/短证明、§4、§6主要layout/benchmark与§7反侧。训练将descriptor拆major/minor并分别固定范数；minor内积≤α，先扫全部major、再只对上界尚可能击败best者算fullscore。**exact对象是新HN表示的full-innerproduct**，不是保住原HardNet/任意旧embedding邻居；fine-tune已改变表示，α0更把minor归零。非零norm/数值与fallback条件不能由公式名消去。

短证明支持不漏掉更高fullscore，但Algorithm先取major赢家、fulltie仅`>`更新，不能不经统一tie规则就保证与“取最小index”的穷举返回**同一索引**；确定性只限固定实现/顺序/算术，不授所有hardware bitwise相同，也不能宣所有固定ANN查询都随机。UBCnotredame训练、trevi/halfdomepatch测试，HardNet128维，K8/16，FPR@95/phase2比例与不同α有质量/速度取舍。SoA减少major扫描带宽，所有N仍须读major并保存score，不是sublinearindex。CPU IntelCoreUltra7 256V/Windows11/MSVC/O2、500k库/200query/10runs为特定速度条件；HN在大N比HNSW慢，不能从小库或α0峰值批准普遍检索优势。训练、全库reencode/majorstorage、全部扫描/边界检查/qualityregression计费，未验分布/量化/FPU边界则保原exactscan/保守bound。标准完成，明确rankscore/tie/表示版本与运行成本后再作owner判断。

## 2606.27281v1 VFR-LLM

[HTML](https://arxiv.org/html/2606.27281v1)。实际读§3角色/受限语义、§5pipeline、§6关键模型/协议/traceability/negativecontrols、§7主要正反与§8限制。SLM提typed finite-domain facts/rules/constraints及sourcespan，deterministiccheck/有限repair后交枚举solver；实际只测≤7entity ordering，不是已运行Datalog/SMT/ASP/CP-SAT。格式可执行与span存在不证明语义忠实，自动constraint对照不是独立blinded人审，negativeformalcontrols也不测LLM翻译准确。

MacBookPro M3Pro18GB、LMStudio MLX/Metal，Qwen3-4B-Instruct2507/Phi4mini/Gemma3nE4B的4bitartifact；SC五次128token、formalization一call1024–1280token，不可只数calls叫compute便宜。Qwen在120项BBH-derived扩展集强，Gemma同集只边际改善、Phi翻译失败，Qwentyped上direct更好且更便宜；此BBH子集限定可表达/唯一解，不是完整BBH。少calls未必少tokens，CPU-only另配置不能拼部署Pareto。schema/semanticcheck/全部repair/solver与独立原意核验均费，隐含知识/歧义/类型失配时回Unknown或direct/可信人工，不让solver正确自签原问题。标准完成，若现有Ch78 formalization-v-solver-v-render职责已覆盖可具体NC，局部工具资产留Report。

## 2606.27306v1 multilingual cascades

[PDF](https://arxiv.org/pdf/2606.27306v1)实际200，49页；实际读p1–5方法/主结果/限制，不扫语言附表。MT1原语→英语，英语reasoner→answer，MT2翻回；干预只在MT2加原query、译后query和reasoning，三个backbone各角色同checkpoint，greedy：Llama3.1-8BInstruct/Mistral7BInstructv0.3/GPT4omini。原文虽称nine，主表列十个benchmark；本次不沿AB漏算。285种language是跨数据集并，不是每task全285。

openended用chrF参考字串，MCQ parseraccuracy，math归一exact数字，不能叫同一grounding真值。原query单独通常与fullcontext竞争，reasoning可反伤；GPT与若干MCQ/math有负差额，tie从language-win分母去掉。未做人类grounding评价，case解歧/文化纠错不证明全部新增内容准确；MT2亦可重推而非纯翻译，不能把改变答案一概算更faithful。原query作为可回指源贯穿派生链的最小接口有长期意义，不要求保留所有中间长trace。额外MT2输入/全部翻译推理/失败及独立本地语言验收有费用，未披露硬件/精度/长度/并发/SLO不称免费/普遍更强。标准完成，具体已有覆盖或受限信息流增量由实际owner决定。

## 2606.27317v1 OctoSense

[PDF](https://arxiv.org/pdf/2606.27317v1)实际200，48页；实际读p1–2身份/贡献、p6–11方法/评价/限制，为cache成本命题定点补AppendixH p37–38，不遍历数据收集和全部补图。硬件平台多sensor不等实验全模态：**正文实验不用右RGB/event或thermal**。窗口1.4sec、IMU1.6sec，独立spatial→temporal tubelet→crossmodallatefusion；FSQtokenizer/4D时间空间sensor位置，各modality loss/statistics分开。流式复用的是旧帧独立spatial features，新窗temporal/crossmodal还需重算，不是任意历史self-attention状态直接拼接，也不保证未观测时刻真实同步。

293train/78test约10分钟序列，trainwindow重叠1秒/test不重叠，ViTB150epochs/batch512/四B200、约7000GPUh，probes60epochs。groundtruth depth/flow/ego由LiDAR/里程计推导，segmentation为EoMT伪标签、night无segGT，speed≥5mph人口；同输入LiDAR更利于这类目标，不能把相对RGB收益全归新fusion或零标签真值。M3ED是encoder迁移并另训probe，不是整下游完全zero-shot；5Hz评价使IMU/events优势有限，未证高频control。

AppendixH：B1/T8、20次CUDAevents/25warmup、torchcompile reduce-overhead/CUDAGraphs；RTX5090 early85M/11.35ms与late83.7M/7.61ms、+spatialcache6.68ms，OrinNX16GB MAXN pinnedclocks compiled136→112ms。**这些是encoder forward**，不含sensor预处理/读取、tokenizer/全部probes、planner/controller/端到端reaction；benchmarkcrossmodaldepth4而主要模型depth3，不能混成同一完整部署点。FIFO窗口/时间身份、编码缓存内存、融合/全部task回归和观测→effect时效均是费用/边界。标准完成，可核缓存仅作用于独立局部encoder与多模态可见人口，不授所有sensor鲁棒安全。

## 2606.27325v1 DexAC-WM

[HTML](https://arxiv.org/html/2606.27325v1)。实际读§4.2–4.5、§5.1/主要评价与5.3消融、AppendixF限制；未借热图作新因果证明。CosmosPredict2.5基础上，每维action按trainμ/σ标准化，scalar→dimtoken并沿时间融合，latent局部crossattention再以globalquery/AdaLN调制；另DINOv3/text条件。相对腕SE3/6Drotation、手指与camera的57DoF接口须保frame/unit，不从“physicallygrounded”授真实物理守恒或因果解耦。

EgoDex/EgoVerse-A人类第一视角，2Bbackbone、八H200、batch64、1conditioning+12futureframe、13clip/MSEfinetune；作者所列30帧窗/2起点和训练采样不等独立未来事件。局部/全局及MLP对照支持该结构的有限质量/动作相关改善；AdaLNchannel activation更均衡不证明每个小幅维度被生成消费者因果使用，DINO也带额外表示支持。PSNR/LPIPS/FVD/PCK与外推物理rollout/安全/真实控制不同，无法据预测图像替真实环境反馈。归一/动作与观测制备、额外tokens/双条件编码/训练生成/独立action干预和长horizon回归全费；固定短horizon、egoview和监督微调仍限迁移，未验humanoid/任意视角/在线SLO。标准完成，若owner已解释action接口、局部/全局条件与预测-v-现实状态，具体NC有效。

## 交接

六项首次必要完成，交sole writer处理实际owner和Report。只有缺口真实成立才对拟采用范围加深并改书；root对自己六项实际采用一次核回，其余reader不重Methods。本笔记不授全日Gate或年度增计。

## 实际 owner 比较（root，2026-11-06）

- **27268：已有覆盖，MULTIMODAL-EMBODIED-VLA / Ch26。** 实际完整读当前2686–2696行有状态action admission、uncertainty-triggered额外计算、critic资格/分歧与预算fallback。本文双VLM代理MSE与history提供额外相对比较，却不是安全概率，epsilon还允许绕阈值；因此只能作为该既存提案/验证/真实控制分责的有限对照，不增加安全放行规则。无需新段。
- **27280：仅报告。** 实际定位Ch12当前正文的embedding坐标职责（开篇至训练目标），本篇真正结果是新训major/minor范数约束metric上的精确最大score检索及CPU访问布局，不是原有大模型embedding上的无损替换。它没有证明同分返回身份、跨hardware bitwise或普遍胜HNSW；不把一个局部检索索引变成token embedding的第二owner，也不以主题相似称完整覆盖。保留具体精确范围与边界，不改原6分候选。
- **27281：已有覆盖，PLATFORM-EVALUATION-SYSTEM / Ch66。** 实际完整读352–362行的自然语言intent、typed AST/内部solver、导出/外部kernel与真实执行分开；原意翻译和有限开发人口仍要独立验。VFR在<=7实体的可枚举片段实现了这条分工，不是开放自然语言已形式证明，也没有使用所列SMT/Datalog等引擎。语义span检查是可错producer；本篇有限BBH过滤与模型反侧不改变已有接受准则。无需改书。
- **27306：仅报告。** 实际对照Ch66当前512–524行的多语配对人口、输出语言-v-相关性与绝对质量，本文剩余新增主要是同一backbone的MT1/reasoner/MT2流程及向最终消费者保留原query的有限配置。未证明一种稳定的新翻译/推理机制；trace可能损害最终质量，chrF也不认证事实，因此不为这份组合重新写跨语言能力主张。保留原query/中间trace各自消融、10实际主表基准与有限配置差异，不更改原5分。
- **27317：窄差额交writer，MULTIMODAL-REPRESENTATION / Ch23。** 实际完整读3132–3159行各模态时钟/窗口、逐unit前移编码与runtime身份，并定点检索当前机制正文的spatial cache/temporal重算。现有MMEdge分支已有采集与可前移计算，但没把“每帧独立空间feature可缓存，滑窗temporal与cross-modal融合仍随新输入重算”这份复用边界说明白。建议仅在Streaming段补这一执行依赖分解；不是声称编码器输出成为环境真值或所有fusion都可缓存。保留时间/标定/encoder版本、缺模态/窗口变化须失效、完整预处理/头/控制成本，以及论文main-depth3与latency-depth4不能混为一套测量。有限5Hz/重训probe迁移不授完整zero-shot或高频控制SLO。若writer确认真实差额，只深入该cache边界，不扩全benchmark/附录。
- **27325：已有覆盖，MULTIMODAL-WORLD-MODELS / Ch25。** 实际完整读383–402行：SCOPE分局部事件与连续ego-motion、源帧条件次序、UniAction动作元素/坐标身份与attention消费、跨本体schema，以及开篇预测-v-真实state。DexAC的57维per-dim/时序局部+全局调制是这些接口的有限实现；小维热图均衡未独证因果消费、13帧人手预测不授现实rollout。原书已有局部/全局消费、坐标/时钟、完整费用与真实执行分责，不需再加新名字的段落。

三NC/两仅报告待Report实际采用后root一次核回；OctoSense只是具体差额，不预称已整合。均保留旧日期、原分数和已读反证。

## 实际保存核回（root，2026-11-06）

root实际完整读Ch23新spatial cache-v-window temporal/fusion段、MMEdge完整前组、共享时间通道完整后两段及本人注；独立局部输出、失效身份、融合重算、depth3/4与全链费用均未越原证。实际再读六候选行/六独立§4，三NC/两Only/一I与原日期/分数、PDF精确版本链接一致，六采用及这一处Books POST通过。仅指出OctoSense贡献cell旧“arrival-driven token cache”应改成实际按源帧spatial复用/新窗融合重算，避免扩张异步可消费保证；这一状态片语窄纠保存后只核片语，不重六项或Book。非全日验收。

OctoSense贡献cell实际窄纠已核：明确按源帧复用spatial/new-window temporal-crossmodal重算，分数与旧日期不变。该采用层无剩余待办，不再重读。
