# 2611.18514v1 — web-agent MI的有限评价

Can Mechanistic Interpretability Help Explain LLM Agent Failures? A Case Study on Web Element Hallucination；exact https://arxiv.org/html/2611.18514v1 / RAW_html_18514.gz，Mon16资格既有。2+1+2=5：高probe/局部activation改变不等解释跨步agent失败→同模型webcase的失效类型、counterfactual轨迹漂移与format转移反侧→分离prediction/causalchange/机制解释，不只综述。actual§4.1/4.2/4.3主要评价与§6/L身份compute；未AppendB/J模板、E/F/G/I白盒配置/操作或全SAE库/复现。§4正文连带干预系数不作采用，不记录操作recipe。采用只良性web可靠性测量，无实际网页操作/规避防御。

Qwen2.5-7B-Instruct/OnlineMind2Web/最多10interaction每task，行动列表来自当页，hallucination定义**输出action不在给定list**，不是所有语法无效/网页不存在/现实任务失败。300episodes2071actions32.6%不独立总体率，site/task/agentharness影响；只一模型/单A10080GB，precision/latency全费未披露不补通用运行保证。

组件扰动可能制造不同于自然hallucination的乱码而非策略型无效selector，所以能翻label不等原失败机制因果归属。主Table1 best配置经extensive搜索8.9%fix/2.4%break，另5.9/27.6反退，原valid-vinvalid分母不同，不能把两率直接净减或认证稀疏因果circuit；没找到局部修复也不证明所有计算绝对不可定位。正文所报主统计保，不采用各层/系数干预规则。

fixedprompt配对缺少干净同一维counterfactual：移去chosenaction只有38%生成hallucination且一步后trajectory联动漂移，是受限测试，不普遍证明无法构造合法counterfactual或所有state干预无效。主prefix/list attribution没读全G/H，不授具体token因果定位。自然两actioninstance可换page/task/URL/history，不能朴素patch后宣唯一原因。

Probeepisode70/15/15分割300episode→1433/282/356actions避免同episode随机散，但共享site/task/model/harness未充分域外；promptend layer18AUC.80仅未来该harness标签可预测，不等模型“知道真错”或因果commitment已确定，selectedlayer多重选择/CI与promptonly字面control未在必要域闭。后位置较高可有自身生成prefix标签信息，不把“更早信号”当认识证据。格式JSON→numberedmarkdown OOD降反侧是同设计耦合线索，未独核模板/操作，不授跨harnessmonitorrecipe。正文steering效果只有限作者统计，不采用白盒方向/使用流程，不升安全门。

SAE L27 topfeaturetoken看不清对应behaviour，是预训textSAE在当前lens的负面发现，不代表所有SAE无表示/不能解释agent；tokenmostpromoted非humanvalidated概念真值，未全库检索。Figure图像素/AppendK全分析未核不补定量。研究提出agentMI roadmap属proposal，不签新监控/解释实现或行为保证。

拟Only：保samecase里prediction-vfailureexplanation的控制反侧/formatshift和statefulcounterfactual难点，不将一个模型与actionlist协议的MI成败升为所有Agent方法失效/新安全机制。当前证据支持这一局部审计而非可直接消费的通用circuit/稳定probe/新诊断算法，不能因安全或解释标签自动深扫全部干预；不冒已有所有core覆盖，不因负结果拒学术价值。具名跨harness受控counterfactual/独立label与consumer可重开安全测量域，不要求补白盒recipe。所有轨迹采集、缓存probe/多配置搜索、SAE与独立新域验证费用保。标准5/Only待sole有限域核，不预闭。
