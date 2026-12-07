# 本日已读证据：不是整日验收

## 2611.14459v1：编码

root实际读HTML §3–5。CuTF按Unicode block offset构造固定长位置特定inventory，Aether对目标脚本专用/其他UTF8 fallback且两inventory分离，不是任意byte统一256词表。GPT2-base规模Llama3架构从头训练，四种语言各最多约6B字符，一epoch数据匹配，512→4096序列、batch64/BF16、五seed。数据匹配不等compute匹配；字符macroNLL不等频率加权BPC。中韩压缩相关、Tamil/Georgian非显著且后者误差重叠；韩Jamo是压缩相关的例外。只支持这些单语言/设定下默认编码选择需核信息密度，不证明多语言生产模型或字符速度收益。未读无关附录/代码，未复现；独立标准必要/Books尚待。

## 2611.14387v1：B3

root §3–5/A/G实际读，reader R4机制/直接反侧独核，R5修正精确门控措辞后PRE、R6实际POST通过。细节及最终正文见BOOKS_PRE/REVIEW和Ch24实际SF标记。2+2+2=6，仅已确认跨块启动/正式commit差额加深。三个checkpoint的单样本TPS平均再跨benchmark平均，不是服务SLO；Gemma/MATH500反退3.4pp，LLaDA两对照共享作者MoE/KV基础修正。acceptance可能撤回，causal历史需重编码。只采用受限状态机制，没有实现/复现/通用质量保持断言。

## 2611.14364v1：ARE-bench

root读§3构建/协议、§4主要结果、同输出逐步扩大rubric条件的T8、judge方向性T12、§5；§4.2.2中一段表7被工具截断未采用，不宣全原文审计。cutpoint重放非干净工作区，背景只保仍有效历史，去未执行计划/未来信息；后来反馈仅可用来确认cutpoint可推知要求。75任务三rollout，CPU67/GPU8，模型+harness不同，host/GPU型号尚未核；GLM5.3 checklist judge，ISR全项合取、CSR逐task平均，不同评价人口可排序反转。T8固定delivery与judge，仅改变必需项集合；不是比较有/无context干预。9,874同item双judge agreement92.76%，715不一致中的648是DeepSeek fail/Qwen pass；高agreement不证明人类真值，作者明确人审仍下一步。只采用持续任务/隐含条件造成评价盲区，不授模型通用rank/成本前沿，也不把各item概率假定独立。标准必要独核/Books尚待。

## 2611.14019v1：PASE

root读§4–5、reader §3.1–3.2单核心准入。pair=(skill,program)独立行patch及held-out严格改善接受，未改善保旧。相同backbone/inferprompt；SpreadsheetBench400分80train/40val/280test，其他三类表格只evaluation；Qwen3.6-27B/Gemma4-31B/Qwen3.7Plus，度量随数据集不同。T2完整69.28对text66.64/program67.83；关program evolution64.54/关adaptive read65.36/关updates65.02。跨creator-user九组合可迁移，是此表格工作负载证据，不是任意skill或代码安全保证；只held-out改善不证明无限复用不退化，调试与执行/维护全费未给可比闭合，因此不采普遍省费。未复现或审全部case，标准必要独核/Books待。

## 2611.13615v1：Synapse-Control

root与reader必要§3–5及Ch77实际覆盖均完成，R2/R3通过。2+1+2=5，仅采用选择性读取/当前适用性和silent/remind controller不拥有事实、验证发布与全费回退，Ch77:301及398–415具体NC。teacher训练1.7B classifier替生成diagnosis的新局部路径保报告，不假称其算法已有。Qwen3.5-9B actor/H20，AppWorld1008+WebShop300attempts；知识匹配仍省辅助时间，WebShop30.7低于31.7，AppWorld总输入反增；教师制备/适配需摊销，自动microcontract抽取仍未来。未核代码/复现。

## Kimi PR4822：compaction并发追加

root实际官方PR metadata、八files patch和三组测试；reader R7独核。Nov11创建06:03:15Z/合并06:36:51Z，merge4ac656c5028a91210d3eff135f0f2063b005332f，当天后续canary包含，不把Nov10 stable2.5.3重计。保持snapshot前缀identity/length校验，仅tail准许realuser或injection；新shape保snapshot后injection、计tokensAfter，旧injection仍可丢；持久事件appendedInjectionCount让transcript foldedLength同步，旧字段默认0。core并发追加/真实toolregistry变更/context token/transcript parity测试均静态已读。PR作者218tests/typecheck不是本次运行，DesktopE2E未验证。1+2+2=5，具体正确性差额只审此域，不扩整release；Books待具体owner比较。


## 后到三项：root标准必要与独核

### [2611.12956v1](https://arxiv.org/html/2611.12956v1)

root实际v1 §4–5，受信息集疑点仅补§8.1/9.4，独核R57标准完成。100序列校准/1000训练disjoint，层最大union只校准人口；group bank一次全prefix再原index按query refine/newvisible，short/incomplete回原DSA。B300/SGLang/16MTP、部分质量反退/短16K反慢，scoring-count单位不等kernel与全服务成本；未闭完整dtype/batch/SLO不采用精确服务倍率。Pooling联合读取整组queries/hidden，bank位置限制到anchor前不让selection只依赖当前/过去Q；8.1质量分数不能签proposal-invariant target/sampler或原DSA lossless。拟Ch22:533已承载future-Q selector/mask分责的窄NC，新layer-group训练/质量留报告，Books独核待。

### [2611.13680v1](https://arxiv.org/html/2611.13680v1)

root实际v1 §3–6，独核R56标准完成。先privileged reference-conditioned OPSD100steps建teacher，再冻结它，fresh M0/fresh optimizer100steps按相同可观察prefix蒸馏；teacher/student mismatch诊断是相关证据，非唯一因果。主表OPSD100与总200分开，另有200step续OPSD控制但不配平全部teacher计算。4/8B LoRA64 BF16/ZeRO2、训练1024而数学评价38912生成上限，Avg与Pass K12/K6分开；HMMT/原MMLU等反退、再蒸馏循环失败，不授无限自提升。两阶段/teacher/rollout费保留，硬件未闭不采速度。拟Only新受限teacher构造与privilege剥离证据，不造全新蒸馏owner，Books独核待。

### [2611.14015v1](https://arxiv.org/html/2611.14015v1)

root实际v1 §2–3，独核R55标准完成。Top2 margin经固定阈值改sign-aware token权重，保持completion平均A而非其梯度；clip、token分母和各token梯度仍变。现有old-policy pass复用不等零费。LoRA32/alpha64、16×8rollout、2minibatch、200steps/1e-5，五/三数据seed不是optimization seed，80GB单GPU未给型号不补。avg@32非pass32；只有plainGRPO，无entropy/randomscore、无与plain路径zero-strength控制，答案更长混杂，equalsteps非tokens/墙钟。支持所测短LoRA配方，不证margin优于entropy/正确推理分叉；拟Only，最终Books独核待。
