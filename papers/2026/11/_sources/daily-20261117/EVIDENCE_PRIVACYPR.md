# 2611.18293v1 — sensitivity versus forward-fix false alarms

PrivacyPR: A Dataset of Real-World Privacy Fixes for Benchmarking Privacy-Aware Code Review；exact https://arxiv.org/html/2611.18293v1 / RAW_html_18293.gz，Mon16身份既有。2+1+2=5：privacyreview检测率提升不明是否真实reasoning→同fix反转/正向、nonfix与generic/privacyinstruction配对显示高sensitivity伴正向误报→不能仅高缺陷命中授review可靠。实际II–IV完整安全数据/评测，不取任何exploitation/payload/实际repo操作；未核artifact/复现。

17keyword mergednondraft/titlebody、pilot每term约10LLMlabel剔7弱term、年查询每keywordcap2000，4到cap且3停早年份；≥100stars(Mar2026)filter 11964→4133、2unresolved→4131，非全隐私修复或全OSSrandomsample。metadata每类100/thread50限，diff每file3000char截影响21.3%，commit字段无逐commitdiff不能真bugintroducingidentity。Full1169confidence5fix+1643nonfix+7unlabeled=2819，另1312confidence2–4fix单列，confidence实际privacyrelevance不是correctprob。

双人工见LLMlabels非blind，650screenedtestcandidate按coarseprivacy验证/finer300；finefix_type A92.3/B51、κ.10，principlesκ.02/wherefixκ0，不能统称高质量alllabel；52duringreview上界，不当真实review发现率。GDPRprincipleArt5/32示例可能诱导，99%buggycommit前PR仅LLM推断，不去替真实cause。

Scrubremovesname/email但mention/branch/URLs还在，releasepatchdigest可rehydrateverify不等彻底匿名或合法使用独立证据。作者legitimateinterest法律主张不授项目合规结论，不保存个人信息/复原代码。

Small100+100/Verified250+250互嵌，≤5PR/repo/1–10files至少code；先LLMdescription/check再双人工accept，偏小clean/easynegative，673/1169eligible。GPT6.1同screening/defectdescription/judge来源形成共享构造偏差；双judgeκ.70–.97不独立真值，未手验所有task。

Headcheckout+reversediff使已知修复再引入，forwardfix看是否仍报同defect，nonfix另测privacycomplaint；文档/changelog剔但agentfullrepo或历史线索未完全证明无leak。publicfix可能进Geminitrain，无withheldrepo/timedisjoint保证。GenPrivacyprompt提高allreviewer pairedMcNemar<.001、repo-bootstrap约±10points，不是allLLM通用检测率。

Same3.7Flash单call59% vs2agents88–91%，但agentrepoaccess+manycalls/tools/time一起变，不能唯一归“repositoryaccess是增量”或同预算比较。nonfixflag1%→11–15%不必全falsepositive（keywordcontrol可能真问题），forwardknownfixclaims13–21%比single4–10%是更直接specificity反侧但judge/正向patchartifact仍有限。highseverity77–82不真实风险严重性自动裁定。Agent3.6–5.2min/$.14–.18 vs14s/$.013，6CLIturnlimits/单run，不全部确定终态correctness或生产cost/SLO。

Cheapprivacy64%>bestgeneric23/agents42–51支持特定harness里prompt影响大，不能因自然语言问得更具体就签全部validreview。reversediff更易cue、privacyfield触达可能驱动complaint只是解释未controlledattribution，不声称已证明模型不会reason。

拟Only：保同artifact前后方向与nonfix反侧、敏感性/具体性及预算差额的有限评价证据，不将共享judge/合成reversal/选定smallpublicPR下比率变长期privacyreview阈值或部署releasecontract。不冒现书已含该audit，也不因benchmark标签/负结果排贡献；普通5标准够，不全文找新Books机制。
