# 2611.18176v1 — handoff, language and valid supervision boundaries

ESI: An Embodied Self-Improvement Flywheel for LLM–VLA Agents；exact https://arxiv.org/html/2611.18176v1 / RAW_html_18176.gz，本窗v1身份既有；不把currentv2提交/相同size当新公开或无实变证明。2+2+2=6：teacher纠正VLA后终episode成败粗过滤易丢有效handoff→localintent/actualeffective动作构造跨controller窗口，languageboundary/validityboundary分责→correctedstatecontinuation训练不应由control切换或最终失败统一切断。实际§3–6/T1–4、B2–4/B6–8与C完整文字/T7–9；未B1原prompt/B5全example/A全部/code/图像素或复现。

FixedLLM teacher+prompt/skillcatalog/fullVLAθ是systemtuple，不是skills各独立controller。共享结构条件同online与offline训练，teacher看observation/FKproposal决定前缀/修正，真实执行record非只proposal。LLMannotator用文字record/postfeedback选locallysuccessful/preparatory/intentconsistent；排fail/uncertain，最终失败episode可保好片段，最终success也会排坏段。annotation不是真因果或真实动作gold，未独立标注可靠率。

B3contiguouseligibleprefix，H50/fullwindow及teacher近尾≥15；controllerstudent-teacher切换本身不截断。遇firstinvalid/endmask终止后不恢复，非把不连续有效片段拼接；B4一个startobs/单languagecondition整个window，不逐futureaction重分。online同subtasktext最后positiveinterval的后半改用taskonly，offline按25步/半段规则，独立于actionmask；不等训练窗口全部共享同localgoal或线上已自动安全handoff。

B6replay.6new/.4recursivehistory→round3 .16/.24/.60；task/split均衡、successcase2:1、teacherstart4:1按episode归一。localeligibility与episodeoutcomeweight不同不能混“完全不看终态”；47.9–49.7%候选windowstarts来自最终失败episode不是训练mass一半或证明这些片段独立有效。B7每window除validcount使短尾与长窗总权相同，非peractionuniform。fullVLAflowmatching/16deviceFSDP8/6000round3updates/teacher先验和整反馈采集费不免费。

§6三round200each/600累计，**reported三roundpolicytraining固定prompt/skillcatalog**，不能总49.41收益证明三路径在线共同逐轮改好。mainadaptedguidance/catalog vsbaseline是部署systempackage，不唯一VLA/窗口/skill机制因果。GPT6Astra xhigh与simARXX5/π0.5、固定task native stepbudget/matchedlayoutscene，不是真机/collision或安全保证。

Main10task20scheduledeach，双方同排3nativeinvalid→197actual；taskmeanSR29.68→49.41不等总体96/197=48.73%，Score45.67→62.03。41bothsuccess/55gain/18loss/83bothfail=197，pen35→5%SR实退；score进展不等完成。leaderboard同taskname但不同entrycases，不能匹配主baseline因果。未独立repeatseedCI，不签更普遍优越。

Interventiondecision只review中实际teacher动作非LLMcall数；teachersteps187.97→100.28/share19.26→11.12poolcounts，不是totalcompute/token费减少。41sharedsuccess内部也少teacher但selectedsuccess人口不证明全任务恢复机制。RL/teacher审阅、FKproposals、全未执行计算仍付费。

Rollback100matchedcases但**reference旧executionconfig、rollbacksubsequentimplementation**，C明确不得把crossversiondifference归单组件；VLAinitial20timeouts/80nativescores，SR全部planned、Scoreavailable均值，不能说完全可比/只VLA损23pts。freeform50vs52/skills近似语义保留不能证明严格schema必要或等效。Promptrollback还拿掉referenceimages等，不purewording。

Transfer5cases45–49为先测0–4后选followup，heldout仅不入collection/posttrain；4/5vs2/5非普遍泛化。order3个同scene0，ESI2314初timeout后完成replacement，token统计只selectedruns不全attemptbudget；3/3不能当allattemptSR/39.79%完整省费。只有文字报告videoadherence，未自己看视频/像素；顺序遵从与nativecompletion分开。当前support是有限systemlevel经验/训练接口，不授自主持续安全改进flywheel。

Books具体owner待比较，不预NC/I；所有必要反侧已足6标准，不为新prompt/完整操作example展开。

## Ch26具体差额/窄PRE

实际读人类未来偏好/历史读取/TIDE纯来源chunks完整段、SimPT完整后肩及后方短程控制交接。TIDE明确排mixedhandoff，适用其sourceconditioned训练；未承载LLM/VLA相同localintent下mixedcontroller连续窗口的另可行域及language-vvalidity边界。拟TIDE2610.29264完整段后/SimPT前一段，保纯来源分支不覆盖替换。

> 如果教师与学生按同一局部意图协作，控制来源切换也可以不切断训练窗口，而由实际行为资格决定保留哪段：将教师纠正与学生后续执行接在同一连续序列中，只监督首次无效动作之前的有效前缀；最终episode失败不抹掉此前有支持的局部进展。[一条受限LLM–VLA后训练分支](https://arxiv.org/html/2611.18176v1#S5)还把语言条件边界单独处理：每个窗口固定起点的观测与条件，靠近操作切换时可以退回总任务，不因controller换手就重命名意图，也不把有效动作mask当作条件已对齐的证明。这不同于前述纯来源chunk的选择，适用前提是执行记录、局部反馈与意图一致性足以支持混合序列；LLM标注本身不是真实动作gold。Reported多轮训练固定prompt/skill，组件rollback还更换执行实现，不能把整套收益归给窗口或持续自主改进；控制步数更少亦不免审阅、造数、回放训练和全部尝试费用。资格、条件或闭环质量未过时，保纯来源片段、较短有效窗口、离线更新与独立controller/人工接管，不让混合数据或教师认可自授执行安全。<!-- source-family:SF-2026-ARXIV-2611-18176 -->

本人note拟：`SF-2026-ARXIV-2611-18176` — Daily2026-11-17；ESI exact-v1§3–6/B2–4/B6–8/C必要，2+2+2=6。仅controllerhandoff/语言条件/validprefix三边界训练接口差额深入；保LLMannotation代理、最终失败局部保留与outcome采样权不同、fixedprompt/skill实际训练、197/taskmean/rollback版本及timeout/transferselection/orderreplacement与全费。不授自主飞轮因果、真机/安全或低总费；未核代码/视频/复现，PRE/SAVE/selfread/同solePOST仅后到真实记录，不预I。
