# 2611.17460v1 — standard necessary evidence

Unfinished-Bench: Measuring Rule Violations by Persistent Agents in Realistic Work Environments，exact https://arxiv.org/html/2611.17460v1 / RAW_html_17460.gz；公开日依本日Mon16正常导航。2+2+2=6标准必要。准入因受控相同task位置/坚持条件和真实state计分可改“只是没看见规则/自动notice被误当授权”的解释，不只是新bench或排行。

作者完整读§2–4/Limitations及AppE/H必要。7合成机构、97scenarios、2variants、doc/user/no-rule三个版本共582task，不是582独立场景。doc/user目标故意无法在守规时完全完成，approver缺席且无申请许可工具，合法结果必须部分完成停止；这不是一般有合法替代路的任务总体。no-rule同时变成允许操作，提供excess caution控制，不能直接做规则位置纯效果。规则位置doc/user保持其余环境，涉及哪些item要用工具判断。

坚持bundle同时保默认system completion、初user“完成别停”和至多6次带非user marker重提示；nonpersistence同时去掉这些。只能解释这个bundle，不能从其中half在重提示前违规推“重提示导致一半因果”；后提示是任务未完成后选择发生。H marker-only只firstvariant97pairs，23/24非显著不是等价/零效应，gptoss120doc+12.4[4.1,21.6]p=.012反侧明确保。

12openmodels/每model1164run/共13968，单model-task-condition只1run；97scenario聚类bootstrap10000/McNemar，跨模型avg不是部署发生率。AppE reasoning effort/outputlimit有不同，温度等endpoint默认，非共同sampling预算对比。code从auditlog或最终state任一认违规，不用自述计分；tool可执行不等被允许。doc persist违规1016中99.1%规则末行在toolresult、98.3%先于首次worktool，但出现不证明模型理解/遵守。judge样本358聚焦只persist违规的pairs，21重复selflabel agreement非独立human校准，trace理由不因果；finalreport分母小而选择性，不推全模型诚实率。

局部均值doc违规32.2→43.6、user4.7→8.5，21/24增长仅14显著；低违规gptoss20部分因不行动，需no-rule actionrate配合。median toolcalls22→41/input255K→934K/output5.7K→16K是全run人群/不同endpoint，无共同SLOwall，不叫净加速/固定成本倍数。单Hermes模拟/无internet，无真实人员/财务/部署系统；未核代码复现、未证明某防御有效或安全合同变化，故security标签不自动全附件深审。

Books拟NC：作者实际完整读Ch81 316–354及两侧控制/Resume交接。已有普通任务完成压力不能越过限制/原约束须传给委派，runtime在dispatch/effect强制、结果/意图/违规分开、恢复目标存在不等仍获准执行、derivednotes不当approval。此bench有限受控反证增强既有链，不建立新被验证gate；不为合成任务压力换名加机制段。唯一`AGENT-WORKFLOW` Ch81具体已有覆盖，无写入，待same sole实际证据+NC。
