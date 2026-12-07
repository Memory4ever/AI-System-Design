"""Emit the explicit, POST-backed day report synchronization as an apply_patch."""
import difflib
import json
import re
import sys
from pathlib import Path

spec = json.loads(sys.argv[1])
report = Path("papers/2025/12/18/README.md")
old = report.read_text()
baseline = Path("papers/2025/12/_sources/daily-20251218/baseline-before-supplement-20261114.md").read_text()
protected = baseline.split("## 4. ", 1)[1].split("## 5. ", 1)[0].rstrip()
ids = set().union(*(set(spec[k]) for k in ("I", "NC", "H", "Only")))
assert len(ids) == 78
rows = {}
new_lines = []
for line in old.splitlines():
    match = re.search(r"https://arxiv.org/abs/2512\.(\d{5})v1", line)
    if line.startswith("| [") and match:
        identity = match[1]
        assert identity in ids
        cells = [v.strip() for v in line.strip().strip("|").split("|")]
        assert len(cells) == 5
        original = cells[:3]
        for kind in ("I", "NC"):
            if identity in spec[kind]:
                node, path, detail = spec[kind][identity]
                book = Path("books") / path
                assert ("`" + node + "`") in book.read_text().split("## 本章要回答的问题", 1)[0]
                if kind == "I":
                    assert "SF-2025-ARXIV-2512-" + identity in book.read_text()
                    assert "https://arxiv.org/html/2512." + identity + "v1" in book.read_text()
                    cells[3] = "深入完成"
                cells[4] = ("整合" if kind == "I" else "已有覆盖") + "：`" + node + "` [Books](../../../../books/" + path + ")，" + detail + ("；same sole实际POST通过" if kind == "I" else "；具体NC")
        if identity in spec["H"]:
            cells[3] = "争议"
            cells[4] = "暂缓：" + spec["H"][identity] + "未闭；精确重开见§5，不用于正面Books"
        if identity in spec["Only"]:
            cells[4] = "仅报告：" + spec["Only"][identity]
        assert cells[:3] == original
        line = "| " + " | ".join(cells) + " |"
        rows[identity] = cells[4]
    new_lines.append(line)
assert set(rows) == ids
new = "\n".join(new_lines) + "\n"

new = re.sub(r"^新增78个候选均保.*$", "新增78个候选均保具体贡献与事前评分，必要标准/真实触发域均逐项实际审阅或有效复用。42项新增整合已完成完整PRE、真实SAVE/全新增磁盘自读与same sole实际POST；17项具体已有覆盖、1项仅报告，18项中心争议保原P/分数并隔离。连同旧2项，总80家族为44整合/17已有覆盖/18暂缓/1仅报告。重要差额集中在训练目标与标签权限、视觉/几何消费者、执行预算和评价人口；不把共享表示、当前修式或局部均值批准成无损/净速/安全。逐项原件与实际层见[本日canonical](../_sources/daily-20251218/REPAIR_20261114.md)和[same sole记录](../_sources/daily-20251218/REPAIR_REVIEW_20261114.md)。", new, flags=re.M)
new = new.replace("仍有普通可执行审阅、Books与全日六部分DAY/真实完成SAVE/全稿磁盘QA/actualFINAL未完成", "普通来源/证据/Books工作已闭合，当前只余全日六部分DAY、真实完成SAVE/全稿磁盘QA与actualFINAL")
new = new.replace("新增78项当前按明确arXiv v1公告界/具体贡献提案列入；具名先稿、metadata差别和必要采用条件仍按本日canonical逐项收束，当前表不预授全球first、证据可信或Books通过。", "新增78项按明确arXiv v1公告界和具体贡献列入；具名先稿/版本差别已逐项限定。整合只采用下述已核窄命题，不授全球first、完整recipe或全部主张可信。")
new = new.replace("“普通待办”表示本轮仍须实际执行，绝非本窗终态保留；未经实际POST的整合不计已闭。", "本表42项新增整合均有same sole实际POST；已有覆盖不造SAVE/POST，中心争议不以删P/降分或易NC关闭。")

start = new.index("## 4. ")
end = new.index("## 5. ")
evidence = new[start:end]
assert evidence.count(protected) == 1
evidence = evidence.replace(protected, "PROTECTED_STARTUP_BLOCK")
replacements = {
    "Books待办不由证据同步自动关闭": "最终采用边界见本项末；标准审阅不批准全部主张",
    "Ch78三失败人口版本化编辑接口差额及具名早稿关系仍普通待办，未写Books/核代码或复现": "Ch78三失败人口/版本化编辑接口已R48 actualPOST；具名事件分责见§5，未核代码或复现",
    "当前Ch21具体反馈状态差额仍普通Books待办": "Ch21反馈状态具体差额已R41 actualPOST",
    "当前Ch21 cache粒度与TR/TC接口差额普通拟稿待办": "Ch21 cache粒度与TR/TC接口差额已R41 actualPOST",
    "但中心sampler依赖/当前owner Books处置仍普通待办，非以通用NC关闭": "评价接口已R69 actualPOST，而精确ASCS sampler仍隔离，不以评价实现批准采样recipe",
    "若拟采用可执行S-GRPO recipe须定点核原PDF该式/精确原artifact，不读全实现/附件": "原PDF式3及作者当前固定SHA artifact已R48实核，目标不一致与历史映射未闭，精确S-GRPO recipe按中心争议隔离，不读全实现/附件",
    "尚无本节Books/PRE/POST": "本项中心H，不存在正面Books写入/POST对象",
    "具体Books差额/PRE尚待；不因本节标准通过自动授I": "具体Books决定见本项末，不因标准审阅本身自动授I",
    "不授Books/PRE": "不授原精确概率recipe的Books采用，本次仅采明确控制接口与失效边界",
    "GTdepth/camera lift+DBSCAN统一instance，再confidence-weighted同点stopgrad聚合": "GTdepth/camera建立同点对应后作confidence-weighted停梯度语义聚合；实例head另以SAM masks/GT几何/DBSCAN分组监督",
}
for a, b in replacements.items():
    evidence = evidence.replace(a, b)
evidence = re.sub(r"Books[^。；\n]{0,38}(?:仍待|尚待|待writer提出|待当前owner|待办)[^。；\n]{0,35}", "最终Books采用范围见本项末及§3", evidence)
evidence = evidence.replace("PRE/POST仍待", "具体NC不造PRE/POST")
evidence = evidence.replace("Books/PRE仍待", "最终Books处置见本项末")
evidence = evidence.replace("Books差额/PRE仍待", "最终Books处置见本项末")

heading = re.compile(r"^### \[[^\n]+\]\(https://arxiv.org/abs/2512\.(\d{5})v1\)\n", re.M)
matches = list(heading.finditer(evidence))
assert len(matches) == 78 and {m[1] for m in matches} == ids
for i in range(len(matches) - 1, -1, -1):
    match = matches[i]
    stop = matches[i + 1].start() if i + 1 < len(matches) else len(evidence)
    block = evidence[match.start():stop].rstrip()
    disposition = "\n\n**本轮采用边界：** " + rows[match[1]] + "。上述未获证强命题、原反侧与全部费用限制不因处置取消；完整必要证据/当前owner比较与实际核验见[本日独核](../_sources/daily-20251218/REPAIR_REVIEW_20261114.md)。\n\n"
    evidence = evidence[:match.start()] + block + disposition + evidence[stop:]
evidence = evidence.replace("PROTECTED_STARTUP_BLOCK", protected)
new = new[:start] + evidence + new[end:]
new = re.sub(r"^\*\*普通可执行待办：\*\*.*$", "无普通可执行来源/证据/Books待办。以下均为本窗隔离的外部或中心争议保留项，不支持正面Evidence/Books、无遗漏及性能/安全保证；当前只余整日独核和最终保存/自读流程。没有真实root权限请求或同gap共享碰撞，不自行下日。", new, flags=re.M)
new = new.replace("Dual等未决Books仍为普通工作，不由此批终态。", "Dual仅目标/可见性与预算接口已实际整合，裸倒数期望/严格平衡和NELBO理论仍不采用；RADAR、KFS、UniSparse等局部整合亦不批准各自未闭精确recipe。")
new = re.sub(r"^全部78新增必要域经.*$", "全部78新增必要域经R7/9/13/20–57逐项实际检查/有效复用，Olmo只补真实缺层；R10–89逐项累计42新actualPOST，17具体NC/18中心H/1仅报告均已独立确认。最后Focus/UNITE的确定修句已实际落盘并经R87/89完整POST，不以程序匹配替语义。两旧候选/POST未变层复用，完整候选/原反侧/来源触发均保。当前没有普通研究/Books待办；整日最终同步版仍待实际DAY，未预签actualFINAL。", new, flags=re.M)
new = new.replace("这里的“未通过”表示本轮整日普通工作仍未完成", "这里的“未通过”表示最终同步版整日DAY/actualFINAL尚未完成")
new = new.replace("完整六部分DAY、writer真实完成SAVE/全稿磁盘自读QA与same sole actualFINAL尚未发生", "最终同步版的完整六部分DAY、writer真实完成SAVE/全稿磁盘自读QA与same sole actualFINAL尚未发生")
assert new.count(protected) == 1
for line in baseline.splitlines():
    if line.startswith("| [Gemini 3 Flash") or line.startswith("| [WorldPlay 官方发布") or line.startswith("**窗口：**"):
        assert new.count(line) == 1
assert "普通必要证据/Books判断待办" not in new
diff = list(difflib.unified_diff(old.splitlines(), new.splitlines(), n=2))
print("*** Begin Patch\n*** Update File: " + str(report.resolve()))
for line in diff[2:]:
    print("@@" if line.startswith("@@") else line)
print("*** End Patch")
