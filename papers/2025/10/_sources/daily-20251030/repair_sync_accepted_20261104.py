"""Sync only explicitly accepted outcomes, preserving identity/date/score fields."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
report = root.parent.parent / "30" / "README.md"
old = report.read_text()
decisions = {
    "24168": ("标准完成", "已有覆盖：AGENT-CONTEXT / [Ch75](../../../../books/part-07-agent/75-context.md)，观察/压缩工作集/决策分责及摘要非Markov已有具体论点，R78通过；写0"),
    "23761": ("深入完成", "已有覆盖：AGENT-WORKFLOW / [Ch81](../../../../books/part-07-agent/81-workflow.md)，测试权限/失败修复/独立终验已有具体论点，R78通过；写0"),
    "24012": ("深入完成", "整合：MULTIMODAL-GENERATIVE-PARADIGMS / [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，连续prompt后两段，去噪条件反馈与安全代理权限；R79实际POST通过"),
    "24546": ("深入完成", "整合：MULTIMODAL-WORLD-MODELS / [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，operator dynamics开头后两段，辅助softlogic/概率资格分责；R79实际POST通过"),
    "24626": ("深入完成", "整合：WORLDVIEW-SCALING-LAW / [Ch7](../../../../books/part-01-worldview/07-scaling-law.md)，固定验证分布后两段，ratio与绝对差距/风险行为分责；R79实际POST通过"),
}
new = old
for identity, (review, books) in decisions.items():
    rows = [line for line in new.splitlines() if line.startswith("| [") and "arxiv.org/abs/2510." + identity + "v1" in line]
    if len(rows) != 1:
        raise ValueError((identity, "Expected one formal candidate"))
    fields = rows[0].split(" | ")
    if len(fields) != 5:
        raise ValueError((identity, "Unexpected row shape"))
    fields[3], fields[4] = review, books + " |"
    new = new.replace(rows[0], " | ".join(fields))
new = new.replace("已完成30家族＝整合13（旧Anthropic与新增12项实际POST）、具体已有覆盖14、仅报告3（含PerFine4分关闭），其余106项", "已完成35家族＝整合16（旧Anthropic与新增15项实际POST）、具体已有覆盖16、仅报告3（含PerFine4分关闭），其余101项")
new = new.replace("仍有106个正式候选", "仍有101个正式候选").replace("已完成12个本轮新整合", "已完成15个本轮新整合").replace("本轮新整合12项", "本轮新整合15项").replace("R15/29/38/61/67）", "R15/29/38/61/67/79）")
evidence = """### [Memory-Driven GUI Agent](https://arxiv.org/abs/2510.24168v1)

精确v1 §3–4/主表/消融，R39必要。Observer/Memory/Planner/Grounding把当前观察、结构描述与压缩历史分开，不证明SSOS统计充分或独立；w/o screenshot的OS切片可更好，表与正文T1/2成功率口径冲突保留，不采普遍互补或净预算保证。ACM页首模板日期/DOI已定点核，未取得相应早稿正文，不能据模板把本篇全体排到三月；currentv3新增机制不倒填，未核代码/复现。

已有覆盖AGENT-CONTEXT/Ch75：PageDigest完整两段已有按功能组织元素、policy选择renderer视图、raw DOM/AX权威及遗漏后重观察；semantic-policy/bookkeeping又将状态维护与语义决策分责，后续compression/Markovian Thinker明确摘要对未来充分只是目标。本文未证实更强的充分性或净预算选择，不声称现文已有全部具体模块。R78实际owner/完整上下链通过，写0。

### [TDFlow: Agentic Workflows for Test Driven Software Engineering](https://arxiv.org/abs/2510.23761v1)

精确v1必要R45。给定人类测试的修复与先产生正确repro测试是不同权限；test-generation主表68.0不混abstract69.8，TDFlow278与OpenHands201可运行分母不拼真实全人口。gold patch事后选群的0 BTR不是零hacking，800 logs/三人审查的例子也不认证全轨迹安全；命令/目录限制及调试器不自证无effect。全部测试生成、失败/修复与人审/独立终验计费，未核代码/复现。

已有覆盖AGENT-WORKFLOW/Ch81：失败修复池、环境级debug约束、branch-local诊断及artifact/base/environment/evaluator身份已有具体论点；生成/搜索测试不能自授真实目标，visible development在环内、hidden/mutation/spec回归在环外，recording/attempt不证明effect。Ch66另已固定测试可见/可写权限和完整attempt分母。本篇有限reports/workflow不增加被采用的新可靠性接口，不声称覆盖其全部子agent/命令；R78实际完整比较通过，写0。

### [Training-Free Safe Text Embedding Guidance for Text-to-Image Diffusion Models](https://arxiv.org/abs/2510.24012v1)

精确v1 §3–5/AppA/B/必要C3/D，R44安全深入。用预测clean图像的可微安全代理更新text embedding可保；函数值近似界不授log/梯度/最终safe conditional保证，固定condition求score与复合c(x)求导分开。时窗实例/伪码及归一化未闭，不采用完整recipe；同源NudeNet、质量反退/精度不同计时与全部前后向/选参/独立回归计费，未核实现/复现。

整合MULTIMODAL-GENERATIVE-PARADIGMS/Ch24连续prompt完整段后、视觉历史前两段与本人注；R74完整PRE、实际SAVE/完整自读和R79实际POST通过，窄位释放。正式准入评分仍2+1+2=5，安全触发深入不靠升分；已存注的6分属本轮拟注笔误，canonical明示更正，不为行政同步重存已验正文/注，不影响有效必要或POST。

### [Dual-Mind World Models: A General Framework for Learning in Dynamic Wireless Networks](https://arxiv.org/abs/2510.24546v1)

精确v1 IV–VI/AppA，R56必要。可学习AND/OR/NOT及递归implication作为原latent dynamics的辅助训练信号，不等精确布尔/真实因果或全局一致。向量如何成为正标量势/normalizer及Eq19方向仍未闭，不静默改式后采用LE-ELBO/完整配方；更深/更长horizon可退，离线逻辑不等实测零延迟，0.4 GPUday亦不含全ray-tracing制备。真实轨迹/仿真、两模块与全部rollout/回归均计费，未核代码/复现。

整合MULTIMODAL-WORLD-MODELS/Ch25 operator-structured dynamics首完整段后、对象关系变化前两段与本人注，限辅助接口/概率资格、原RSSM/真实反馈退路。R74完整PRE、实际SAVE/完整自读和R79实际POST通过，窄位释放；不授原ELBO与动作安全保证。

### [Relative Scaling Laws for LLMs](https://arxiv.org/abs/2510.24626v1)

精确v1 §2–4/6/AppA–E，R58必要。非零分母下G=Etarget/Ereference用于同compute比较；下降不等更接近1、绝对差额缩小或任一端真实质量改善。IsoFLOP点不等独立重复，预算选参/稳定性补救改变曲线，人口proxy不唯一识别训练因果。预设答案概率也不是真实风险行为/无scheming，图注与正文预算冲突不补成统一实验；全部训练sweep/评价/人口审校与独立回归计费，未核图像素/代码/复现。

整合WORLDVIEW-SCALING-LAW/Ch7固定验证分布段后、条件分位能力前两段及本人注，保任务/单位/支持范围与两原始误差退路。R74完整PRE、实际SAVE/完整自读和R79实际POST通过，窄位释放；不授规模自然平权或无限外推。

"""
if any("### [" + name in new for name in ["Memory-Driven GUI Agent", "TDFlow: Agentic", "Relative Scaling Laws"]):
    raise ValueError("Evidence already inserted; do not duplicate")
new = new.replace("## 5. 缺口与下一步", evidence + "## 5. 缺口与下一步")
before = old.splitlines()
after = new.splitlines()
import difflib
diff = list(difflib.unified_diff(before, after, n=3, lineterm=""))[2:]
diff = ["@@" if line.startswith("@@ ") else line for line in diff]
subprocess.run(["apply_patch", "*** Begin Patch\n*** Update File: " + str(report) + "\n" + "\n".join(diff) + "\n*** End Patch\n"], check=True)
print("Synced five accepted outcomes; no Books writes.")
