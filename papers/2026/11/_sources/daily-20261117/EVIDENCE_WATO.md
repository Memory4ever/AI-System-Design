# 2611.17626v1 — standard necessary

WATO，exact https://arxiv.org/html/2611.17626v1 / RAW_html_17626.gz；本日Mon16公开身份沿用已核normalrecent。2+2+2=6标准：生成的未来状态原可只作预测输出，本文把它与action一起作动力学约束projection的reference，并通过优化解的局部敏感性更新jointgenerator；需区别直接rollout、带一致性与detach蒸馏，不由一般“规划前移训练”词汇认新增。

实际读§3.1–3.6、§5.1–5.8、§6必要核心，D.2–D.3数值solver/implicitdiff、E.4训练费用、H.1–H.3部署计量；§6结尾references输出仅为连带内容，不冒所有引用已读。先前一次大输出超上下文未计阅读，后定点重取上述D/E/H完整必要段。未遍全部C证明/代码/图像像素或复现。

预训练joint WAF以CFM生成action+futurelatent；inner仅优化action，state必须由冻结WM rollout产生，generatedZ是标准化reference而不是独立可自由移动的优化state。目标包括goalcost、距actionreference与statereference两项。Outer任务loss通过stationary solution更新generator，WM权重冻结但action输入Jacobian保留，区别detach优化轨迹作标签的distillation。局部C2/内点Hessian可逆；box固定active-set只freecoords，切换点不保证导数。实践用1e-3damping、CG16/tol1e-4、失败dense/pseudoinverse，故不是精确全局hypergradient或凸性保证。L-BFGS-B最多200+25polish/backtracking12、projectedgrad .02过滤，最多4attempts再abort，不把“每次优化成功”当机制保证。

7visual offline goalconditioned环境、同离线data/goal/LeWM模型与taskcost的modelbased对照，4trainseed×100testcases/seed，目标为25primitive步后真实观测、总执行50步；并非开放长程任务/真机。K8/NFE8、bestofK由WM rollout cost选，生成Z不直接作为已实测状态打分。JointWAF79.9→WATO91.7宏均值，directrollout85.7/consistency87.4/detachdistill88.0；Reacher GPC91高于WATO85。bold within2pp不是显著性。两reference单独85.7/85.0低于完整91.7，是局部目标组合证据，未控制全部额外训练成本。再做onlineprojection收益10.4→1.3pp非零，residual下降也不证明动力学真实或全局最优。

PushT单RTXPro6000Blackwell pretrain1.76h+WATO5.82h=7.58h；FM continuation .65h/direct .9–1.5h，不能称同总训练费。10005attempts拒5、10kupdate无abort是这一run，不授所有任务数值可靠。部署不跑trajectoryoptimizer，仍有8次flow积分/8候选及WMrollout/selection；同horizon worldmodel transition次数KH，CEM迭代×population×H；gradientMPC backward算入wall不算额外forward count。CEM→WATO平均latency speedup11.5×与WM次数600.5×不混同，逐环境.096–.222s是单planningstep非端到端实机SLO/全生命周期净省。K/NFE8→16边际小也非统一最优预算。

采用界限：generatedstate可以是可导优化器的referenceconsumer，而不是事实状态或独立优化变量；冻结WM参数不等切断输入梯度。有限horizon/learneddynamics误差与近似solver敏感性影响目标，不以局部隐式界批准真实控制安全、普遍零在线规划或净成本更低。same sole R48标准通过，未SAVE/未署处分。

Books实际差额：Ch25“Imagined rollout”完整105–119已读，已有在线MPC/用imaginedtrajectory训actor两消费路径，却没解释joint生成的未来状态如何不作为自由变量、而作为可导trajectoryprojection参照回训generator。§Goal/Cost751–779完整分清goal权威，Action接口628以后及587的teacher终点蒸馏不承载这一优化敏感性消费者；不借“训练前移”泛句假NC。拟唯一`MULTIMODAL-WORLD-MODELS` Ch25，在“在推杯子的例子中……另一种消费者……不能画等号”完整段后、Persistent world state前一窄段。两肩完整已读，Ch24/26开头交接已读；不迁移FM/lowcontroller所有权。

逐字PRE：

> 训练actor还可以让生成的未来状态先成为优化参照，而不把它当已经发生的状态或可任意调节的物理轨迹。联合生成器提出动作与未来latent，冻结的action-conditioned world model只按动作推进；优化器在目标cost之外惩罚动作和rollout偏离这两份参照，再将优化解的局部敏感性传回生成器。[WATO的受限分支](https://arxiv.org/html/2611.17626v1#S3)由此让未来状态经“参照影响所选动作”取得任务梯度，不等同于把优化轨迹detach后作蒸馏标签，也不需更新world-model权重；冻结权重仍可保留对动作输入的Jacobian。隐式导数依赖局部stationarity、可逆曲率与固定active set，阻尼、有限求解和边界切换会使实现近似；有较低目标cost也不证明真实环境可达。部署可去掉迭代trajectoryoptimizer，但仍须生成多个候选、按模型rollout评分并取动作，以真实观测重规划；额外训练求解/反传、候选生成与全部world-model评估都计费。模型支持、数值敏感性或净任务收益失配时，保直接policy、已验蒸馏/显式规划和较短horizon真实反馈，不由“amortized”批准无在线模型成本、全局最优或物理安全。<!-- source-family:SF-2026-ARXIV-2611-17626 -->

本人note拟：`SF-2026-ARXIV-2611-17626` — Daily2026-11-17窗Nov16；exactv1§3/5/6+D2–3/E4/H必要，2+2+2=6、same soleR48；仅joint generatedstate作为projectionreference与局部solutiongradient消费者差额深入，保固定active-set/近似CG、非独立state、额外训练/候选全费与Reacher反侧。未全证明/代码/图像或复现，PRE/授位/SAVE/fullselfread/actualPOST仅后到实际层。
