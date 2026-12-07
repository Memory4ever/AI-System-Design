# 11月12日：本窗贡献筛选

窗口仅2026-11-11北京时间自然日。`ARXIV_TITLE_NAV.json`是12分类的本日标题查漏导航，625个跨分类去重身份，不是625项候选，也不要求将整类变为待逐项关闭队列。实际发现以模型表示/训练、推理执行与资源、Agent状态与评估、多模态基础模型和世界模型主题为界。首轮href空格和单双引号解析曾误得0；14483正控定位后重取，现各页本日header/条数一致，不将坏解析当零命中。后续题摘/证据未做的仍是普通待办。

## 首批完整题摘

原件和当前history/comments/withdrawal轻量检查见`FIRST_AB.json`。以下16项完整题摘由root实际读完；Y只是潜在贡献清楚，未取得必要证据/Books处置；N在候选分母前关闭；P只需决定准入的一处核心，不能默认全文。官方本日列表确定公告日；history保提交口径，不冒全球first-public，accepted线索需定点查同身份早正文。

| 身份 | 初判 | 原判断 → 题摘增量 → 具体处理 |
| --- | --- | --- |
| 2611.14483 | N（原P） | 独立定点读§3原则核心后关闭：可读不等使用、因果相关不等计算角色与跨实现不变量是在既有证据上重组方法论；未见新判别或验证。不是否定解释研究，不进入本次评分。 |
| 2611.14459 | Y | byte encoding常默认UTF8 → 固定byte建模下编码压缩收益随文字信息密度变化，Aether保Unicode fallback → 需核encoding/语言与模型预算的适用边界，而非只比fertility。 |
| 2611.14387 | Y | block diffusion被最慢token阻断后块 → 单forward并行细化重叠两块并按当前状态启下块 → 需要重审顺序block边界与质量/全时延。 |
| 2611.14364 | Y | clean workspace独立delivery评分 → 同真实session/未清理workspace上加入历史/材料要求后成功率改变 → 检验Agent evaluation contract是否遗漏持续约束；不把具体科研领域成绩移入本项目。 |
| 2611.14252 | N | 原文预先给定事实、表达及preserving edges，再证明可达/表示保真条件；题摘没有连接到学习模型、实际检索/生成或新的系统有效性证据。能类比RAG不能单独准入。 |
| 2611.14221 | Y | 训练后probe只见算法近似 → 可控可变树grammar中解析loss阶段/latent变量并追踪inside-outside形成 → 新增学习机制的受控解释，需核假设而不外推真实LLM。 |
| 2611.14168 | Y | SAE feature身份/稳定性缺统一对象 → 定义FRU fidelity/stability并给TSAE恢复条件 → 需核可识别对象与条件，不将monosemanticity等同人类概念真值。 |
| 2611.14019 | Y（原N→P） | 原以摘要未给更新资格/独立对照排除，错误前移证据门槛。只补§3.1–3.2：更新对象为skill/program pair，两侧可独立行patch，held-out严格改善才接受否则保旧；具体更新粒度不同，进入5分标准审阅，实验仍未完成。 |
| 2611.14010 | N | 数字偏好fingerprint已有 → 固定整数串+MLP/Transformer在51类closed-set分类；题摘没有新的可辨识/开放模型/更新稳定性边界，单次序列准确率和数据集扩展不足改变身份认证设计。 |
| 2611.13855 | Y | 同语料NTP被当固定有效midtraining → 两base响应反向、student rollout的teacher reverseKL替固定prefix → 核模型状态/训练人口与全费下的CPT选择。 |
| 2611.13788 | Y | LLM label validation总体一致率高被当人审替代 → held-out human反证显示过滤掉LM难而人类支持项并抬分 → 核评测人口选择偏差，不从总体agreement判断标签合格。 |
| 2611.13675 | Y | 文本压缩的失真与token预算绑定 → frozen视觉空间共享projection检索并query-conditioned prefix压缩 → 核跨模态读取接口、训练费用与16token质量取舍；accepted本身不是早公开证据。 |
| 2611.13615 | Y（原N） | 原以摘要未给净成本归因排除，错误前移证据门槛。teacher-trained 1.7B classifier替generative diagnosis已是具体辅助路径替代；独核§3–5后5分标准完成，保WebShop质量反退、AppWorld总输入反增及教师标注费用，不将control-plane术语当新原语。 |
| 2611.13607 | Y | 改tokenizer可能毁已有weights/序列账单 → 27B原骨干直接byteify并自生成两阶段恢复，字符任务/知识/全吞吐分离 → 需核恢复配方与prefill/decode真实预算，不把step速率当字符速率。 |
| 2611.13560 | Y | dense reward按update/单batch梯度被宣优 → generated-token/GPU-hour双预算及副作用控制下排序反转 → 需核reward信用与额外continuation费用，而非只引用总run数。 |
| 2611.13552 | Y | probe可读carry被当因果利用 → 相同可读性却干预不稳定，跨receiver CoT移植与DPO反侧分开 → 需核可读/可控/有用三层的后训练变化。 |

独立校准及两处单核心纠正后首批13Y/3N：改判依据见REVIEW R1–R3，原错误理由在上表保留。未冻结Daily denominator，不代表其他导航项已筛或论文主张已成立。没有withdrawal标记只是当前事件页轻量检查，不声称全站版本史审计。

## 第二批完整题摘

SECOND_AB.json的21项由root与reader实际完整读题摘/history，均在本窗NAV，当前无撤回标记；R8准入独核。13393仅定点T3/§4.2.2确认具名静默失败反证，不是整个taxonomy/Methods已审。其余不因评分或潜在Books owner扩为全文。如下是题摘已指出具体待核增量的主题选择，不是整类157命中一律保留，也不以保留率为目标。

| 身份 | 校准后 | 原约束 → 实际增量 → 拟核选择 |
| --- | --- | --- |
| 2611.13730 | Y | 跨硬件浮点不可逐位复现 → 在线整数路径 → 区分可重现、decision近似与恶意验证；2+1+2=5；完整题摘准入，不等必要审阅完成 |
| 2611.13442 | Y | 仅控制verify数 → 预draft及verify共同预算 → 高负载下核完整goodput；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13413 | Y | 统一放host或cache → 层级prefetch deadline决定tier → 需计争用/会话复用；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13412 | Y | burst结束即恢复假设 → cache/session闭环持久退化 → admission与已入session分责；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13393 | Y | loss正常当训练正确 → 具名静默故障仍过convergence → 以多层校验修正成功定义；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.14051 | Y | 跨版本KV任务可用即兼容 → utility与native分布保真分离 → 复用条件不能只看首token；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13741 | Y | target特定layout规则 → 指令可见布局代数和全局约束 → 跨后端repair与搬运共同求解；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.14467 | Y | reward升高即更易最优 → coverage collapse与reference reset条件 → 检验受限收敛保证；3+2+2=7；完整题摘准入，不等必要审阅完成 |
| 2611.14246 | Y | 固定大小state仍dense搬运 → adaptive低秩与CPU合并 → 省内存须计更新与误差；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13545 | Y | BF16动态范围足够即更新充分 → 小LR量化sticking及随机舍入 → 核rollout/training权重一致；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13378 | Y | 循环深度累积KV → encoder循环训练与跨round复用 → 区分训练接口和任意模型截改；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13306 | Y | 传高rank adapter → 压缩梯度+本地optimizer replay → 一致性与网络/状态费用共验；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.14492 | Y | 逐步LLM planner → trace条件抽取/编译workflow → 固定SOP质量损失与离线费分开；2+1+2=5；完整题摘准入，不等必要审阅完成 |
| 2611.14469 | Y | 单一visual cap → crop/compress互补+风险fallback → 同cap下核信息损失；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.14326 | Y | 局部成功直接写memory → 临时假设及falsification/regression gate → 限定经验发布资格；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13336 | Y | 自动verifier仅换harness → 观察证据头与隐含规则控制 → verifier一致不等真值；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13334 | Y | 共享位置坐标混合空间作用 → 跨模态与视觉内部受控分离 → 核位置接口条件；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.14420 | Y | 重建瓶颈学latent action → pretrained表征上动作/场景对比解耦 → 核表达与不变性共存；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.14488 | Y | 按时间填VLA memory → null event/时钟干预揭露捷径 → event索引不能只删时间编码；2+2+2=6；完整题摘准入，不等必要审阅完成 |
| 2611.13592 | Y | 冻结worldmodel遇动力学shift失败 → 内部/输出双位残差 → 少量交互的适配边界；2+1+2=5；完整题摘准入，不等必要审阅完成 |
| 2611.13960 | Y | stateless/coarse taint保护 → product taint与capability复合 → 只核具名kill-chain边界；2+2+2=6；完整题摘准入，不等必要审阅完成 |

机构原件的前关闭：ERNIE5.5FlashPreview仅版本/规模/API/未来权重计划；MiniMaxH3Image未披露可归因机制和全配置，未采速度宣传；Meta Intelligent Delivery主增量为广告局部资源分配；§3另有Agent读source/design/logs→提案/实验→工程师批准，未披露新的执行/评价/权限机制；CPU→GPU/LLM迁移仍Next Frontiers。原仅类比措辞经独立原件抽检纠正，不改变具体贡献前关闭。源、日期及实际范围在SOURCE_SCAN。Kimi4822有具体并发compaction正确性变化，单一家族入选，不展开其他PR。

## 第三批14份完整题摘

原件见`THIRD_AB.json`。13项准入经R25独核，13367仅为决定准入补读主结果定义/成本域，不等其必要证据完成。无撤回标记；已accepted/早正文线索另行处理，不以提交日冒公告日。

| 身份 | 分流 | 原判断 → 具体增量 → 待核选择 |
| --- | --- | --- |
| 2611.12956 | Y，2+2+2=6 | 稀疏attention仍全prefix index → layer-adaptive group bank → 核检索近似及端到端 |
| 2611.12978 | Y，2+2+2=6 | 一步分布蒸馏额外score网 → momentum-mixture兼生成/速度场 → 核训练费与多样性 |
| 2611.13120 | Y，2+1+2=5 | 无VAE大patch损细节 → 后训练pixel pathway晚段启用 → 核质量/步数全费 |
| 2611.13144 | Y，2+1+2=5 | 强teacher的通用skill → student/harness诊断及匹配development接受 → 核部署可消费条件 |
| 2611.13254 | Y，2+2+2=6 | 只标失败step/责任者 → 起源/传播/已有反证与控制可达域 → 核轨迹归因边界 |
| 2611.13355 | Y，2+2+2=6 | 有权限证据安全率高 → 缺证与显式禁用配对反差 → 核unknown时能否停 |
| 2611.13367 | Y，2+1+2=5 | 有限可核precheck被当完备安全认证 → bounded-T最坏费用/permission-obligation分隔 → 核模型条件 |
| 2611.13410 | Y，2+2+2=6 | 量化学生缺失败上下文正确响应 → teacher闭环纠偏再无指导蒸馏 → 核低bit行为与预算 |
| 2611.13541 | Y，2+2+2=6 | 榜单饱和即任务太易 → 二值/capped计量丢排序 → 核graded score与误差 |
| 2611.13594 | Y，2+1+3=6 | expressivity与学会DFS混合 → 深度界及curated gradient-flow学习 → 分开表示与训练假设 |
| 2611.13680 | Y，2+2+2=6 | privileged teacher长期监督退化 → 先内化再蒸馏fresh student → 核条件分布失配与两阶段费 |
| 2611.14015 | Y，2+1+2=5 | 同轨迹统一credit → top2 margin重分且均值不变 → 核额外长回答混杂与全费 |
| 2611.14060 | Y，2+1+2=5 | 位置码必要被当充分 → 只镜像位置/随机置换反侧 → 分开方向使用与破坏 |
| 2611.13641 | 早公开，不重收 | comment为Published elsewhere/Minor revision/ICLR2026；官方OpenReview exact-title检索forum qJn4HtTzhH，odate1759896705795/pdate1769435820642及ICLR2026Poster，同题eprint2025/991。未识别具体重要修订；不因本日arXiv搬运重收、不读旧Methods或改旧Daily日期。 |

公开身份恢复依据：[OpenReview官方检索](https://api2.openreview.net/notes/search?term=MOAI&limit=5)。注册/发表元数据只支持早公开关系，不证明本次方法/实现；本窗候选数不含此旧家族。


## 有界systems查漏与冻结

LAST_AB.json六份完整题摘/history/comments已由root实读、R53全量准入校准；均为Y，2+2+2=6。13176/13017虽Nov9提交，公开依据仍是官方Nov11日组，不用提交日倒推窗外；未搬旧Daily。

| 身份 | 旧约束 → 具体增量 → 待核选择 |
| --- | --- |
| 2611.13017 | factorized tree拼接互斥未来 → latent modes保跨位置耦合 → 核树预算/验证分布 |
| 2611.13176 | 模型切换冷prefix → 用实际闲余SLO slack在未选模型自产shadow prefix → 核demand优先/浪费与净费 |
| 2611.13644 | PHY/控制/计算共die资源互挤 → 三die异工艺及resource-ready μop调度 → 核物理/模拟范围及全部代价 |
| 2611.13762 | 全stall统一缩放失真 → 固定stall与unit queue pressure分离 → 核同kernel跨配置预测 |
| 2611.13860 | 旧缓存模型不符新卡 → SASS分离路由/替换/地址窗口 → 核模拟误差与迁移范围 |
| 2611.13879 | 函数语义/error bound不足确定bits → 实卡bare MUFU和PTX周边路径模型 → 核有限数值reference |

DeepSeek Nov11 rc2在DEEPSEEK_RELEASE.json。原统一Version Fact前关闭经R54纠正：Office主进程解析不受CLI sandbox、LiveShare PTC越共享目录、Windows extra-dir只file-tools、PTC超限不撤已完effect，是实际权限/安全合同变化；Y，3+2+1=6，只深入这些官方声明、不扩无关PR，最终仅报告版本事实，不授实现安全。

冻结55家族＝53arXiv+Kimi+DeepSeek；57完整arXiv题摘为53Y/3具体N/1早公开MOAI。57是有界主题/明确题名后的定点题摘，不是全源625身份的贡献率；无配额或强制遍历余导航。
