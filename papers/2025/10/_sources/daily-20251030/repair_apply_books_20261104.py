"""Copy only explicitly granted, reader-reviewed paragraphs through apply_patch."""
from collections import defaultdict
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
repo = root.parents[4]
canonical = (root / "REPAIR_20261104.md").read_text()
granted = {
    "24482": ("COMBRL24482 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/25-multimodal-world-models.md", "缩短想象还可以同时改变模型的时间单位与训练起点"),
    "24108": ("ZTRS24108 必要证据与完整拟稿", "books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md", "同一目标下，动作还可能需要让旁观者较早辨认"),
    "24461": ("AdaptiveSurrogate24461 完整拟稿与共享窄位", "books/part-04-training-system/28-pretraining.md", "### Gradient Horizon 可以从全局 BP 收缩为受控的 Block-local Objective"),
    "24213": ("ID2Face24213 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "固定噪声日程在数据尺度稳定时容易训练与复现"),
    "23985": ("ConstrainedLangevin23985 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "扩充采样状态也不一定要把多份向量直接送进一个重新训练的 denoiser"),
    "23929": ("TurboPortrait23929 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "注入量之外，对象特征要送到哪里"),
    "24251": ("GRAPHIA24251 完整拟稿与共享窄位", "books/part-07-agent/82-multi-agent.md", "评价讨论中的改答，还应给同一初始回答"),
    "23972": ("ThermodynamicHardware23972 完整拟稿与共享窄位", "books/part-05-inference-system/49-tensorrt-llm.md", "### 静态图还要容纳不规则 KV 重算"),
    "23854": ("NLRComboEval23854 完整拟稿与共享窄位", "books/part-06-ai-infrastructure/66-evaluation-system.md", "SQL含AI predicate后"),
    "24242": ("Grace24242 完整拟稿与共享窄位", "books/part-05-inference-system/52-dynamo.md", "若模型通过 recurrent reasoning units"),
    "24528": ("GLIP24528 完整拟稿与共享窄位", "books/part-07-agent/74-prompt.md", "示例还可能只监督单个skill"),
    "24509": ("QCR24509 完整拟稿与共享窄位", "books/part-07-agent/75-context.md", "把内容选入Context后，放置还可以按有关联的块组"),
    "24592": ("ReForm24592 完整拟稿与共享窄位", "books/part-04-training-system/33-grpo.md", "静态轨迹也可以提供有限的first-failure信用"),
    "23904": ("MultiColleagues23904 完整拟稿与共享窄位", "books/part-07-agent/82-multi-agent.md", "环境中的 Agent 各自只能看到局部状态时"),
    "24718": ("GVS24718 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "## Diffusion 与 Flow Matching：用迭代更新组织生成状态"),
    "24133": ("ReFocus24133 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "生成属性也可交给显式renderer"),
    "24038": ("COLA24038 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/23-multimodal-representation.md", "净化也可以先限定允许修改的补空间"),
    "24023": ("SuccessCost24023 完整拟稿与共享窄位", "books/part-07-agent/82-multi-agent.md", "协作成员的能力还须按所任角色测"),
    "23891": ("PRO23891 完整拟稿与共享窄位", "books/part-06-ai-infrastructure/72-security.md", "音频水印还要面对生成与检测的tokenizer不一致"),
    "23751": ("CARD23751 完整拟稿与共享窄位", "books/part-04-training-system/31-rlhf.md", "当真实judge的偏差和质量难分时"),
    "24088": ("InfoDiscreteDiff24088 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "当变分proposal只能采样而难以求密度时"),
    "24061": ("FALQON24061 完整拟稿与共享窄位", "books/part-04-training-system/30-lora.md", "在保持原 LoRA 函数"),
    "24194": ("Blindfolded24194 完整拟稿与共享窄位", "books/part-04-training-system/27-data.md", "采集目标还应按缺失的监督类型定义"),
    "24161": ("BLM124161 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md", "若高层在多步推理中反复引用对象"),
    "24139": ("LineFiltering24139 完整拟稿与共享窄位", "books/part-04-training-system/27-data.md", "可执行测试用于筛选合成监督时"),
    "24129": ("ETC24129 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "刷新信号还可决定复用状态推进多远"),
    "24120": ("G2ConS24120 完整拟稿与共享窄位", "books/part-07-agent/76-rag.md", "语料身份明确后，已有ontology"),
    "24103": ("MGAudio24103 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "属性监督也可留在训练阶段"),
    "24195": ("VanishSAM224195 完整拟稿与共享窄位", "books/part-06-ai-infrastructure/72-security.md", "局部梯度诊断也可以被用于训练防御分支"),
    "24200": ("SPEARpp24200 完整拟稿与共享窄位", "books/part-06-ai-infrastructure/72-security.md", "旧 threat model 常把训练和评测 sandbox"),
    "24273": ("SALS24273 完整拟稿与共享窄位", "books/part-05-inference-system/45-why-kv-cache-speeds-up.md", "选择还可以跨层分工"),
    "24214": ("SCOPE24214 完整拟稿与共享窄位", "books/part-05-inference-system/43-prefill.md", "#### Flat Token Index 之后"),
    "24331": ("MultimodalICL24331 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/23-multimodal-representation.md", "可读信息与消费失败之间"),
    "24605": ("NativeEOS24605 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "若生成中再插入槽位"),
    "24514": ("LatentSketchpad24514 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "在 UI 内部重绘一幅图通常安全"),
    "24474": ("DecoupledMeanFlow24474 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "少步蒸馏还要区分"),
    "24390": ("Orion24390 完整拟稿与共享窄位", "books/part-07-agent/81-workflow.md", "模型文本可以建议"),
    "24717": ("URSA24717 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "连续 embedding 生成还要把训练目标"),
    "24698": ("ParallelMuse24698 完整拟稿与共享窄位", "books/part-07-agent/82-multi-agent.md", "## 什么时候分解有意义"),
    "24208": ("SemAlign24208 完整拟稿与共享窄位", "books/part-04-training-system/29-sft.md", "Hidden-state 蒸馏不必要求学生复制教师的全部坐标"),
    "24636": ("OpenReward24636 完整拟稿与共享窄位", "books/part-04-training-system/31-rlhf.md", "没有参考解释时，也可在同一正确 verdict 内部继续构造监督"),
    "24645": ("FunReason-MT24645 完整拟稿与共享窄位", "books/part-04-training-system/27-data.md", "工具轨迹还受 observation 分布影响"),
    "23927": ("Chatterbox23927 完整拟稿与共享窄位", "books/part-07-agent/75-context.md", "当历史中相邻 turns 共同表达证据时"),
    "23853": ("TicToc23853 完整拟稿与共享窄位", "books/part-07-agent/75-context.md", "同一 Context 中的知识也不是同质对象"),
    "23907": ("DynaStride23907 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/23-multimodal-representation.md", "双时输入还可先各自生成文字描述"),
    "24303": ("QBAF24303 完整拟稿与共享窄位", "books/part-07-agent/82-multi-agent.md", "当每个分支产生的是长 tool trajectory"),
    "24428": ("CodeWiki24428 完整拟稿与共享窄位", "books/part-07-agent/81-workflow.md", "上下文组织还决定能用哪一种理想计算模型描述workflow"),
    "24012": ("STG24012 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "若生成器已经读取视觉历史"),
    "24546": ("Wireless24546 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/25-multimodal-world-models.md", "对象数量与关系变化时"),
    "24626": ("RelativeScaling24626 完整拟稿与共享窄位", "books/part-01-worldview/07-scaling-law.md", "若预算问题转为"),
    "24702": ("ADP24702 完整拟稿与共享窄位", "books/part-04-training-system/27-data.md", "### 元数据生成也必须是可治理的数据变换"),
    "24145": ("OpsAgent24145 完整拟稿与共享窄位", "books/part-07-agent/82-multi-agent.md", "角色参数分开以后，还可以把训练时钟分阶段冻结"),
    "24427": ("SynthWorlds24427 完整拟稿与共享窄位", "books/part-06-ai-infrastructure/66-evaluation-system.md", "判断题目是否依赖所附证据"),
    "24652": ("R3Retrieval24652 完整拟稿与共享窄位", "books/part-07-agent/76-rag.md", "单文档效用不够时"),
    "23880": ("TRELLISWorld23880 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/25-multimodal-world-models.md", "一份可渲染场景还可以只提供对象的空间 anchor"),
    "24711": ("ProMoE24711 完整拟稿与共享窄位", "books/part-02-model/21-moe.md", "共享 forward 并不阻止 routed experts"),
    "24694": ("EGRPO24694 完整拟稿与共享窄位", "books/part-04-training-system/33-grpo.md", "压缩过程也可用改变条件输入的第二次 rollout"),
    "24021": ("SpecKD24021 完整拟稿与共享窄位", "books/part-04-training-system/29-sft.md", "若不修 teacher 评分器，也可直接改 student 的训练 target"),
    "24657": ("GRAG24657 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md", "生成干预也可以用有目的的退化分支作差"),
    "23965": ("SignEstimator23965 完整拟稿与共享窄位", "books/part-04-training-system/31-rlhf.md", "反馈数量之前，还应区分标注者能判断什么"),
    "23763": ("RoboOmni23763 完整拟稿与共享窄位", "books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md", "高层也可以不输出 waypoint 或 action"),
}
patches = defaultdict(list)
notes = defaultdict(list)
for identity in sys.argv[1:]:
    title, relative, prefix = granted[identity]
    section = canonical.split("### " + title + "\n", 1)[1].split("\n### ", 1)[0]
    paragraphs = [line[2:] for line in section.splitlines() if line.startswith("> ")]
    if len(paragraphs) != 2:
        raise ValueError((identity, "Expected exactly two reviewed paragraphs"))
    if identity == "24208":
        old = "再读取其cosine系数得到的是"
        if paragraphs[1].count(old) != 1:
            raise ValueError("SemAlign nonzero qualification anchor changed")
        paragraphs[1] = paragraphs[1].replace(old, "当Sa非零时，再读取其cosine系数得到的是")
    sf = "SF-2025-ARXIV-2510-" + identity
    path = repo / relative
    current = path.read_text()
    if sf in current:
        raise ValueError((identity, "Already present; do not resave accepted Books"))
    anchors = [line for line in current.splitlines() if line.startswith(prefix)]
    if len(anchors) != 1 or current.count("\n## Review notes\n") != 1:
        raise ValueError((identity, "Exact slot or notes anchor changed"))
    note_lines = [line for line in section.splitlines() if line.startswith("拟本人注：")]
    if len(note_lines) != 1:
        raise ValueError((identity, "Reviewed note missing"))
    note = note_lines[0].removeprefix("拟本人注：")
    if not note.startswith(sf):
        raise ValueError((identity, "Source identity mismatch"))
    notes[path].append("- `" + sf + "`" + note[len(sf):])
    body = "\n\n".join(paragraphs) + "\n\n<!-- source-family:" + sf + " -->\n\n"
    patches[path].append("@@\n-" + anchors[0] + "\n+" + body.replace("\n", "\n+") + anchors[0] + "\n")

parts = ["*** Begin Patch\n"]
for path, hunks in patches.items():
    parts.append("*** Update File: " + str(path) + "\n")
    parts.extend(hunks)
    parts.append("@@\n ## Review notes\n+\n+" + "\n\n".join(notes[path]).replace("\n", "\n+") + "\n")
parts.append("*** End Patch\n")
subprocess.run(["apply_patch", "".join(parts)], check=True)
print("Saved granted reviewed families:", ", ".join(sys.argv[1:]))
