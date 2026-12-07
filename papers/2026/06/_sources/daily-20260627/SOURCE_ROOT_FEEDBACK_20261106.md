# Jun27：六项梯度、反馈与评价材料的标准必要审阅

root，非Report作者，2026-11-06。27171/27180/27187/27192/27205/27210保持原5/5/5/6/6/6与既成Jun26日门；六exact-v1 HTML实际HTTP200，保存 `ROOT_BODY_2606.<ID>v1_20261106.html`。本批只读核心机制、关键对照和直接限制，不默认深读5～6分或为Books强造缺口；未运行实现、攻击、训练或下载数据。下列完成的是必要证据层，实际采用另核。

## 2606.27171v1 model-assisted gradient estimator

[原文](https://arxiv.org/html/2606.27171v1)。实际读§3 Algorithm1及机制、§4设定/主要对照、§5讨论。先固定当前参数下有限梯度总体，随机第一组真实per-example梯度训练辅助q；第一组条件纳入概率1，其余正概率再抽样，以全总体预测和逆纳入概率残差构difference estimator。**条件固定的sampling design与q不消费第二阶段随机样本**才是该修正的依据，不能只用辅助预测替真实梯度或声称未知数据分布梯度无偏。输入到梯度映射随目标参数变化，历史模型的有效性还需另验。

KRR Gaussian kernel作辅助，七synthetic/tabular/image任务为小MLP/CNN（约数百至两万参数）；每run仅1000样本，800train/200test，400不同init/data runs，100epochs、LR0.005，batch10/50/100不同两组比例，SGD/SGD-M/Adam/AdamW比较。SGD没有普遍获益、L2更接近fullbatch也不必更好泛化，fullbatch有限训练集梯度不是自然总体真值。KRR拟合、per-example梯度、对全N预测/存储及新参数下刷新都有费用；少epoch或少真实backprop不能替end-to-end加速。高维COD/复杂梯度会使q不可靠，没LLM/集群吞吐或SLO实证。标准完成；可核“采样/预测/真实残差纠偏与优化质量分责”，不把KRR小模型结果直接写成大模型训练新baseline。

## 2606.27180v1 VLM-PBRS

[原文](https://arxiv.org/html/2606.27180v1)。实际读§3.2、§4、§5环境/基线/VLM、§6.1–6.3主要评价与§7限制。保留真实sparse goal reward，仅让VLM图像pair偏好训练有界potential，奖励加`γΦ(s')−Φ(s)`，terminalΦ0；重新训练potential后重算replay。**VLM学习的是辅助势，不是真实reward/goal**，基础目标的正确性不能来自偏好自签。理论policy-invariance是规定MDP/PBRS条件内的目标关系，不是有限SAC必达最优、任意动态更新都收敛或现实reward hacking免疫；作者也承认非平稳potential会干扰收敛，未在本次补造动态实现的完整保证。

SAC真实状态policy，MetaWorld与FrankaKitchen有限task，视觉只用于labeler；Ovis2-16B/Qwen3VL8B可单A10040GB。Sparse/Dense/加原sparse的RL-VLM-F/VLM-PBRS比较有不同信息支持：humanDense用privileged距离，不能叫可部署统一上界。主要图五次训练；门/抽屉labeler有chance附近/以下反侧，labelaccuracy排除no-preference是条件人口。oracle随机翻label的20-run消融不是自然VLM系统误差。没有原goal可验证条件时不继承该分责；全部环境互动、pair采集/VLM、potential重训/replay重算和独立goal验收均费，sampleefficiency不等净时间/费用。标准完成；可对照已有“可错反馈塑探索、独立目标验收”的论证，具体势函数局部实验留Report，无强I义务。

## 2606.27187v1 HarmVideoBench

[原文](https://arxiv.org/html/2606.27187v1)。实际读§2.1–2.3的构造/证据边界/主要BCR流程、§3.1设置及Limitations，未逐项重读所有模型附表或有害示例。约1900public视频候选→Qwen2.5VL72B提出问题→双人编辑/核查和senior仲裁，4137MCQ；Observable Evidence、Clip-Internal Meaning、Beyond-Clip是**证据所需范围**而非越界猜测许可。人类参考为熟悉policy的标注者，不是天真人群平均。

12 sampledframes+transcript；native视觉与textfirst caption/OCRserialization是不同输入。video-level70/10/20 split为965/138/276；taskadaptedQwen3VL8B与BCR都在benchmark合同内，BCR只对beyondclip从training-side memory检索并加中间边界链，不能把trainbank支持叫开放域事实恢复。主要MCQ错误可由选项/缺图/转录/文化标签引起，非统一“不会深度推理”。**全库预筛harmful，无benignfalsepositive人口**，不能据分数批准moderation安全或低过拒。英语/中文和规范标签、可能预训练污染、人审淘汰困难例及freeform judge都限定外推。构造/人审、frame/transcript、全部训练/检索与独立来源/benign回归付费，不引用不完整配置的吞吐或真实平台效果。标准完成；可采用clip内与外证据权限、能力与policy验收分责，若已有具体覆盖可NC，asset/局部方法留Report。

## 2606.27192v1 LISA

[原文](https://arxiv.org/html/2606.27192v1)。实际读§3完整主要机制、§4.1主要设置/评价、§4.2–4.3与§6，未追所有证明/图。固定pretrained主干，无condition注入forward近似unconditional score；单样本clean denoising target减该输出作为近似likelihood residual，侧网中间feature经训练用decoder对齐，再用正常最终条件预测loss共同训练。sampletarget在指定条件分布下的期望关系不保证每样本是真likelihood；主干误差也进入residual，auxdecoder可解码不证明侧网输出已成为唯一真实机制。推理丢decoder，不是训练额外forward免费。

主实验SD2.1/UNet、ControlNet等分支，pose/segmentation/lowresolution/depth各自taskmetric；额外SD3medium和SVD/ControlVideo为受限扩展，非任意DiT/FM/多条件保证。Alignmentlayer/λ消融有PCK、CLIP、FID取舍，不能把更强中间约束叫整体质量必升。成本表8H20、训练iteration2.1→2.3秒、内存21G为特定测量；推理无额外decoder只表示同主路径算子，不能直接授同完整服务SLO/实际kernel延迟。未采用原文“泛化至所有条件/最优分工”等概括；完整两forward/decoder训练、条件制备、选层与独立多条件回归均费。标准完成；若现有条件分支owner已解释辅助监督-v-最终消费、冻结主干误差与控制/质量取舍，NC有效；recipe差额确需入书才加深该点。

## 2606.27205v1 APR量化评价

[原文](https://arxiv.org/html/2606.27205v1)。实际读§III方法/指标/实现、§IV主要质量/成本反侧、§V讨论与§VI限制。六模型：Llama3 8/70B、DeepSeekCoder6.7/33B、Mistral7B/Mixtral8×7B；AQLM/AWQ/BNB/HQQ/Quanto的weight与KV配置须分开，有些使用公开校准制品，bits/recipe并非全相同。HumanEvalJava164题和Defects4J2.0选出的525single-functionbugs，pass@10是**测试套件plausibility**，不是patch语义正确。Jaccard/JCR另测solved-set变化，接近相同总数可有明显不同失败身份。

GH200/CUDA12.8/Transformers/Apptainer，batch1、temperature0.1、maxcontext16k、每题十patch、固定seeds；NVML10ms测GPU能耗，loadmemory与peakdelta分开。所测低比特config常更慢/耗能、更省weightmemory，但这是这一runtime/kernel/负载，不是“APR应该禁量化”；两三bit有失效，也有特定配置plausibility改善。约900GPUhour未做全实验多独立repeat；bootstrap不能凭空补decoder随机性/训练seed，缺失完整系统能耗/CPU费用也不能叫端到端Pareto最优。所读统计显著性措辞不当作新判据照录，保原逐题与配置结果和不确定性边界。校准、所有候选生成/测试/反量化、调参弃选与独立语义回归全费；未披露固定生成长度/服务并发/SLO不扩推线上延迟。标准完成；可对照现有量化表示-v-kernel、聚合-v-solvedset及benchmarkproxy论点，具体NC不需重写量化章。

## 2606.27210v1 intent-aware safety classification

[原文](https://arxiv.org/html/2606.27210v1)。实际读§3、§4核心含privilegeddistillation、§5设置、§6主要正反及§9限制；没泛读所有训练附录。WildGuardMix英语prompt经uncertaintyfilter选难例，最终1275unique人工intent+harm；四级不确定标签折binary、人际κ0.55，intent cosine不是“用户真实目的”证据。SFT显式intent-label；DPO区分错label与label对但intent不忠实；GRPO格式/label硬门加length/intentjudge；distillationteacher获goldlabel、某条件另获goldintent，**label-consistent理由不是teacher真实内部推理**。

五外部safetybench用harmful-classF1，OODvalidation选checkpoint/超参；多DPO候选pool/undersampling、teacherstudent和prompt搜索均改变预算。GRPO Llama3.1-8B原instruct、16rollouts/VERL-vLLM；最强均分不在所有dataset胜出。IF/LE与GRPO对照支持“intent是有用训练/错误轴”的有限事实，不证明模型准确感知真实意图，judge与humanreference仍可错。closedmodel没有相同prompt sweep、各regime计算不同，不用总榜排名授净算力或因果优越。**仅prompt分类，未验多turn/response/action门**；真实部署需要保存Unknown/过拒/最终effect，而非让intent文本放行。未采用本文latency数字或统一Pareto（完整服务配置非本次拟保命题）。造集/标注、所有pair/rollout/judge、teacher/选模与benign/多turn回归均费。标准完成，具体已有覆盖或仅报告均可，不能为“intent”新标签再造一般安全段。

## 后续

六项必要READY，交sole writer依据实际owner处置；root只核本人六项实际采用。存在局部理论/指标/身份限制不等整日受阻，未审普通项仍须继续。无Books或整日完成预声明。

## 实际 owner 比较（root，2026-11-06）

- **27171：窄差额交writer，WORLDVIEW-WHY-MODELS-LEARN / Ch4。** 实际完整读当前249–265行的真实梯度、随机方向估计、梯度代理与代理搜索。现有正文已警告代理方向非逐例导数，却未解释“对固定有限训练总体先用预测减少真实backprop，再以正纳入概率的真实残差校正平均”的另一接口。建议只补全预测-v-设计无偏纠偏的区别，q与第二阶段抽样的条件独立、正支持及有限总体范围必须保留；全N预测/KRR/刷新费用和小模型无净加速证据近文。不是用小模型成果批准LLM新训练baseline；若writer确认写入，只深入这一估计对象差额，不扩全论文证明。
- **27180：已有覆盖，TRAIN-RLHF / Ch31。** 实际完整读504–517行：进度potential与相邻折扣差、reward model/policy/replay分责，真实goal与原reward未闭时不能由potential形式授invariance，非平稳refinement与全部费用。VLM-PBRS在保留sparse goal、terminal势为零等条件下使用这条辅助反馈路径；有限SAC样本效率不能新增动态收敛或真实安全结论。不需要另写VLM品牌及局部任务表。
- **27187：已有覆盖，PLATFORM-EVALUATION-SYSTEM / Ch66。** 实际读2538–2549行source-only/Out-Dependent/Unknown证据权限，以及2237–2248行benign/borderline/dual-use、输入输出风险分轴与条件分母。HarmVideoBench的clip内/外范围及全harmful人口恰须服从这些已存在的测量合同；训练侧bank不补外部真值，无benign人口不授moderation误拒。资产与局部BCR保Report，不强加视频安全新段。
- **27192：窄差额交writer，MULTIMODAL-GENERATIVE-PARADIGMS / Ch24。** 实际完整读510–528行辅助几何、CoTIR条件监督、RouteREPA表示分责及冻结实例协调，现有正文已讲辅助目标与部署consumer，但未讲“以clean denoising target减冻结unconditional预测来构造条件侧的近似likelihood residual”的监督来源。建议相邻辅助条件分支只补这一有误差的残差teacher及训练/推理权限；单样本残差不是精确likelihood、原主干误差和层/λ质量取舍不可删。若不采用这一真实差额，不应以泛泛辅助监督同主题宣称已完整覆盖；实际落书由writer决定。
- **27205：已有覆盖，INFER-TENSORRT-LLM / Ch49。** 实际读Ch49量化表示/执行入口（1441–1456）、逐例一致性（1865–1882），以及解包/dispatch/采样分账的ReSET路径；相邻Ch66当前862–872行RAG-APR已明确test passing不是完整语义、patch池/生成与测试预算须固定。APR局部测量具体支持逐题成功交换及低比特不自动加速，但不改变这些接受准则。不写成“所有APR禁量化”，不借900GPUhour补独立重复或完整Pareto。
- **27210：已有覆盖，PLATFORM-SECURITY / Ch72。** 实际完整读1166–1175行，特别1170的当前belief/intent提案-v-原证/良性解释复核、历史规则不认证真意图，以及1172的意图分类/安全生成/良性utility三轴。AIMS的显式intent训练可留有限验证，不使人工推断或gold条件teacher成为内部真实目的；仅prompt分类不授多轮/response/effect门。无需新增泛化“意图可被知道”的段落。

上述NC待Report实际采用后由root一次核回；两份窄差额不是整合完成，不改原分数或旧日期。

## 实际保存核回（root，2026-11-06）

writer真实保存后，root实际完整读Ch4新有限总体纠偏段及14868代理/2509.05656搜索两侧、本人Review note；Ch24新残差teacher段及CoTIR/RouteREPA完整两侧、本人注。二者均保估计对象、额外监督与费用/关键反侧，没有升级为自然总体/任意likelihood或免费服务保证。再实际读六候选行与各自六§4，确认原日期/分数、4NC/2I和唯一owner一致。六Report采用及两处Books POST通过，不重Source/全附件，非全日DAY/FINAL。
