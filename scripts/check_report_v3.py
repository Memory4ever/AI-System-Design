"""Read-only structural checks for the single human-readable V3 report.

This module does not fetch sources, rate contributions, or establish independent
semantic acceptance. Registry is a mapping of Source ID to its registry row.
"""
from datetime import date, datetime, time, timedelta, timezone
import json
from pathlib import Path
import re


SECTIONS = ("1. 结论", "2. 来源覆盖", "3. 候选与判断", "4. 证据与知识整合", "5. 缺口与下一步", "6. 复核")
SOURCE_COLUMNS = ("来源", "检查范围与依据", "结果", "缺口")
CANDIDATE_COLUMNS = ("材料", "公开时间", "项目贡献与评分", "审阅结果", "Books决定")
LINK = re.compile(r"\[([^\]\n]+)\]\(([^\s)]+)\)")
BEIJING = timezone(timedelta(hours=8))
ABSENT = {"", "无", "—", "-"}
FIRST_PUBLICATION_YEAR = 2027


def _weekly_sunday(year, week):
    """Return the scheduled Sunday for a Weekly identifier (Report contract §2)."""
    if year < FIRST_PUBLICATION_YEAR:
        sunday = date.fromisocalendar(year, week, 7)
        if sunday.year >= FIRST_PUBLICATION_YEAR:
            raise ValueError("汇总周日已按发布年编号")
        return sunday

    january_first = date(year, 1, 1)
    first_sunday = january_first + timedelta(days=6 - january_first.weekday())
    sunday = first_sunday + timedelta(weeks=week - 1)
    if sunday.year != year:
        raise ValueError("该发布年没有对应的汇总周日")
    return sunday


def _timestamp(value, label, errors):
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:\d{2})", value):
            raise ValueError
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"{label}必须是带时区的 ISO 时间：{value!r}")
        return None


def _table(section, columns, errors):
    lines = [line.strip() for line in section.splitlines() if line.strip().startswith("|")]
    cells = [re.split(r"(?<!\\)\|", line.strip("|")) for line in lines]
    cells = [[cell.strip() for cell in row] for row in cells]
    if len(cells) < 2 or tuple(cells[0]) != columns:
        errors.append(f"表格列必须为 {' | '.join(columns)}")
        return []
    if len(cells[1]) != len(columns) or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells[1]):
        errors.append(f"{columns[0]}表缺少合法分隔行")
    rows = []
    for row in cells[2:]:
        if len(row) != len(columns):
            errors.append(f"{columns[0]}表行的列数应为 {len(columns)}")
        else:
            rows.append(row)
    return rows


def _supplement_archive(fields, title, root, path, reference):
    link = LINK.fullmatch(reference)
    if (not title or title[1] != "Daily" or not fields.get("补充窗口")
            or fields.get("窗口说明", "") in ABSENT or not root or not path or not link):
        raise ValueError("需要授权的 Daily 补充窗口、原档案链接及报告路径")
    root, path = Path(root).resolve(), Path(path).resolve()
    report_date = date.fromisoformat(title[2])
    archive = (path.parent / link[2]).resolve()
    archive.relative_to(root)
    expected_directory = path.parent.parent / "_sources" / f"daily-{report_date:%Y%m%d}"
    if path != root / f"papers/{report_date:%Y/%m/%d}/README.md" or archive.parent != expected_directory.resolve():
        raise ValueError("只能引用本日报同日 _sources 下的原档案")
    return archive, report_date


def _frozen_dates(fields, title, start, end, root, path, errors):
    """Read only the explicitly linked, same-day pre-supplement candidate table."""
    reference = fields.get("冻结候选日期")
    if reference is None:
        return {}
    try:
        archive, _ = _supplement_archive(fields, title, root, path, reference)
        legacy_wrapper = re.fullmatch(r"SUP_ORIGINAL_README_\d{8}\.md", archive.name)
        if not legacy_wrapper and not re.fullmatch(
                r"(?:baseline-before-supplement|supplement-baseline)-\d{8}\.md", archive.name):
            raise ValueError("补查前原档案名称无效")
        original = archive.read_text(encoding="utf-8")
        if legacy_wrapper:
            original = original.partition("\n---\n")[2].lstrip("\n")
        if original.splitlines()[0] != title[0]:
            raise ValueError("原档案标题与本日报不一致")
        if re.search(r"^\*\*规范：\*\* V3$", original, re.MULTILINE):
            headings = list(re.finditer(r"^## (.+)$", original, re.MULTILINE))
            if tuple(match[1] for match in headings) != SECTIONS:
                raise ValueError("原V3档案必须包含六个固定章节")
            window_values = re.findall(r"^\*\*窗口：\*\* (.+)$", original[:headings[0].start()], re.MULTILINE)
            if len(window_values) != 1:
                raise ValueError("原窗口字段缺失或重复")
            bounds = [value.strip() for value in window_values[0].split("～")]
            if len(bounds) != 2:
                raise ValueError("原窗口结构无效")
            parse_errors = []
            if all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) for value in bounds):
                old_bounds = (datetime.combine(date.fromisoformat(bounds[0]), time(), BEIJING),
                              datetime.combine(date.fromisoformat(bounds[1]) + timedelta(days=1), time(), BEIJING))
            else:
                old_bounds = tuple(_timestamp(value, "原窗口", parse_errors) for value in bounds)
            if parse_errors or old_bounds != (start, end):
                raise ValueError("原窗口必须与原档案完全一致")
            ledger = original[headings[2].end():headings[3].start()]
            table_errors = []
            rows = _table(ledger, CANDIDATE_COLUMNS, table_errors)
            if table_errors:
                raise ValueError("原V3候选表结构无效")
            frozen = {}
            for material, published, _, _, _ in rows:
                primary = LINK.fullmatch(material)
                if not primary or not re.match(r"https?://[^/\s]+", primary[2]):
                    raise ValueError("原V3候选缺少精确材料链接")
                key = f"material:{material}"
                url_key = f"url:{primary[2]}"
                if key in frozen or url_key in frozen:
                    raise ValueError("原候选精确身份重复")
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}", published):
                    lower = datetime.combine(date.fromisoformat(published), time(), BEIJING)
                    valid_date = lower < end and lower + timedelta(days=1) > start
                elif "～" in published:
                    values = [value.strip() for value in published.split("～")]
                    parsed = [_timestamp(value, "原公开范围", parse_errors) for value in values]
                    valid_date = len(parsed) == 2 and all(parsed) and start <= parsed[0] < parsed[1] <= end
                else:
                    publication = _timestamp(published, "原公开时间", parse_errors)
                    valid_date = publication is not None and start <= publication < end
                if parse_errors or not valid_date:
                    raise ValueError("原候选公开日期与原窗口不一致")
                frozen[key] = published
                frozen[url_key] = published
            return frozen
        window = re.search(r"^\*\*Strict Window:\*\* (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) ～ (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})（北京时间，左闭右开）$", original, re.MULTILINE)
        if not window or tuple(datetime.strptime(value, "%Y-%m-%d %H:%M:%S").replace(tzinfo=BEIJING) for value in window.groups()) != (start, end):
            raise ValueError("原窗口必须与原档案完全一致")
        ledger = re.search(r"^## 2\. Candidate Ledger\n(.*?)(?=^## |\Z)", original, re.MULTILINE | re.DOTALL)
        if not ledger:
            raise ValueError("原档案缺少旧 Candidate Ledger")
        lines = [line.strip() for line in ledger[1].splitlines() if line.strip().startswith("|")]
        if not lines:
            raise ValueError("原候选表为空")
        columns = tuple(cell.strip() for cell in re.split(r"(?<!\\)\|", lines[0].strip("|")))
        if len(columns) != len(set(columns)):
            raise ValueError("原候选表列名不得重复")
        if not {"Primary Identifier", "First-public Date"}.issubset(columns):
            raise ValueError("原候选表缺少精确身份或公开日期")
        table_errors = []
        rows = _table(ledger[1], columns, table_errors)
        if table_errors or not rows:
            raise ValueError("原候选表结构无效")
        frozen = {}
        for row in rows:
            values = dict(zip(columns, row))
            identity = values["Primary Identifier"]
            # Compatibility covers exact-version arXiv rows, not arbitrary new URLs.
            if not re.fullmatch(r"arXiv:\d{4}\.\d{4,5}v\d+", identity):
                continue
            published = values["First-public Date"]
            publication = datetime.combine(date.fromisoformat(published), time(), BEIJING)
            if not (start <= publication < end or start < publication + timedelta(days=1) <= end):
                raise ValueError("原候选公开日与原窗口没有交集")
            if identity in frozen:
                raise ValueError("原候选精确身份重复")
            frozen[identity] = published
        return frozen
    except (OSError, UnicodeError, ValueError, IndexError, OverflowError) as exc:
        errors.append(f"冻结候选日期档案无效：{exc}")
        return {}


def _recovered_dates(fields, title, root, path, errors):
    """Accept only explicitly named v1 rows from a same-day historical transfer queue."""
    reference = fields.get("恢复候选日期")
    if reference is None:
        return {}
    try:
        link, _, ids = reference.partition("；")
        selected = ids.split()
        if (not selected or len(set(selected)) != len(selected)
                or any(not re.fullmatch(r"\d{4}\.\d{4,5}v1", item) for item in selected)):
            raise ValueError("须逐项指定不重复的 arXiv v1 ID")
        archive, report_date = _supplement_archive(fields, title, root, path, link.strip())
        if archive.name != "canonical-owner-candidate-queue-v1.json":
            raise ValueError("须引用补查前的候选迁移队列")
        queue = json.loads(archive.read_text(encoding="utf-8"))
        if (not isinstance(queue, dict) or queue.get("schema") != "canonical-owner-candidate-queue-v1"
                or queue.get("target_report_date") != report_date.isoformat()
                or not isinstance(queue.get("items"), list)):
            raise ValueError("候选队列类型或归属日不匹配")
        expected = {f"arXiv:{item}" for item in selected}
        restored = {}
        for item in queue["items"]:
            if not isinstance(item, dict) or not isinstance(item.get("primary_identifier"), str):
                raise ValueError("候选队列条目无效")
            identity = item["primary_identifier"]
            if identity not in expected:
                continue
            cells = item.get("candidate_cells")
            if (identity in restored or item.get("resolved_owner_report_date") != report_date.isoformat()
                    or item.get("transfer_ready") is not True or not isinstance(cells, list)
                    or len(cells) < 11 or cells[0] != item.get("source_family_id")
                    or cells[1] != identity or cells[10] != "retained" or not isinstance(cells[4], str)
                    or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[4])
                    or date.fromisoformat(cells[4]) >= report_date):
                raise ValueError(f"旧候选身份、归属或原日期无效：{identity}")
            restored[identity] = cells[4]
        if expected - restored.keys():
            raise ValueError("候选队列缺少具名原候选：" + "、".join(sorted(expected - restored.keys())))
        return restored
    except (OSError, UnicodeError, ValueError) as exc:
        errors.append(f"恢复候选日期档案无效：{exc}")
        return {}


def validate(text, registry, root=None, path=None, stable_node_ids=None):
    """Return format/consistency errors, never semantic approval.

    Only an explicit frozen-date reference causes a bounded local archive read.
    General local-link checks belong to the caller; no traversal is performed.
    """
    errors = []
    title = re.fullmatch(r"# (Daily|Weekly) Research — (\d{4}-\d{2}-\d{2}|\d{4}-W\d{2})", text.splitlines()[0] if text.splitlines() else "")
    expected = None
    weekly = bool(title and title[1] == "Weekly")
    try:
        if not title:
            raise ValueError
        if weekly:
            year, week = title[2].split("-W")
            end = datetime.combine(_weekly_sunday(int(year), int(week)), time(), BEIJING)
            expected = end - timedelta(days=7), end
            if path and Path(path).match("papers/*/weekly/*/README.md"):
                archive = f"papers/{year}/weekly/{title[2]}/README.md"
                if not Path(path).match(archive):
                    errors.append(f"Weekly 归档路径须与标题一致，应为 {archive}")
        else:
            end = datetime.combine(date.fromisoformat(title[2]), time(), BEIJING)
            expected = end - timedelta(days=1), end
    except (ValueError, OverflowError):
        errors.append("首行必须是有效日期的 Daily Research 或有效周编号的 Weekly Research 标题")

    headings = list(re.finditer(r"^## (.+)$", text, re.MULTILINE))
    if tuple(match[1] for match in headings) != SECTIONS:
        errors.append("报告必须按顺序包含六个固定二级章节")
    sections = {match[1]: text[match.end():headings[i + 1].start() if i + 1 < len(headings) else len(text)].strip()
                for i, match in enumerate(headings)}
    top = text[:headings[0].start()] if headings else text
    fields = {}
    for key, value in re.findall(r"^\*\*([^*：]+)：\*\*\s*([^\n]*)$", top, re.MULTILINE):
        if key in fields:
            errors.append(f"顶端字段重复：{key}")
        fields[key] = value.strip()
    for key in ("规范", "窗口", "状态", "Books", "检查时间"):
        if not fields.get(key):
            errors.append(f"顶端缺少字段：{key}")
    if fields.get("规范") != "V3":
        errors.append("规范必须是 V3")
    status = fields.get("状态")
    if status not in {"进行中", "完成"}:
        errors.append("状态必须是进行中或完成")
    books_mode = fields.get("Books")
    if books_mode not in {"纳入本次", "本次仅报告"}:
        errors.append("Books 必须声明纳入本次或本次仅报告")
    window = fields.get("窗口", "").split("～")
    start = end = None
    if len(window) != 2:
        errors.append("窗口必须用 ～ 分隔起止日期")
    else:
        bounds = [bound.strip() for bound in window]
        if all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", bound) for bound in bounds):
            try:
                start = datetime.combine(date.fromisoformat(bounds[0]), time(), BEIJING)
                # Displayed calendar dates are inclusive; comparisons use an exclusive end.
                end = datetime.combine(date.fromisoformat(bounds[1]) + timedelta(days=1), time(), BEIJING)
            except (ValueError, OverflowError):
                errors.append("窗口必须包含有效的自然日日期")
        else:
            start = _timestamp(bounds[0], "窗口起点", errors)
            end = _timestamp(bounds[1], "窗口终点", errors)
            if fields.get("窗口说明", "") in ABSENT:
                errors.append("默认窗口须写自然日日期范围，不使用时分秒")
        if start and end:
            if start >= end:
                errors.append("窗口终点必须晚于起点")
            if expected and (start, end) != expected and fields.get("窗口说明", "") in ABSENT:
                errors.append("非默认窗口必须提供用户授权的窗口说明")
    checked = _timestamp(fields.get("检查时间", ""), "检查时间", errors)
    if status == "完成" and checked and end and checked < end:
        errors.append("完成时检查时间不得早于窗口终点")

    intervals = [(start, end)] if start and end else []
    supplement = fields.get("补充窗口")
    if supplement is not None:
        if weekly or fields.get("窗口说明", "") in ABSENT:
            errors.append("Daily 补充窗口需要用户授权的窗口说明")
        try:
            bounds = [date.fromisoformat(value.strip()) for value in supplement.split("～")]
            if len(bounds) != 2:
                raise ValueError
            extra = (datetime.combine(bounds[0], time(), BEIJING),
                     datetime.combine(bounds[1] + timedelta(days=1), time(), BEIJING))
            if weekly or extra != expected:
                raise ValueError
            # New supplement candidates must use its calendar day, not the old window.
            intervals = [extra]
            if status == "完成" and checked and checked < extra[1]:
                errors.append("完成时检查时间不得早于补充窗口结束")
        except (ValueError, OverflowError):
            errors.append("补充窗口只能是报告日期的前一完整自然日")

    frozen_dates = _frozen_dates(fields, title, start, end, root, path, errors)
    restored_dates = _recovered_dates(fields, title, root, path, errors)
    unrestored_ids = set(restored_dates)

    required = {key for key, row in registry.items()
                if row.get("Cadence", "").replace(" ", "") in
                ({"RequiredDaily", "RequiredWeekly"} if weekly else {"RequiredDaily"})}
    seen_sources = set()
    pending = blocked = deferred = False
    for source, basis, result, gap in _table(sections.get(SECTIONS[1], ""), SOURCE_COLUMNS, errors):
        extra = re.fullmatch(r"(表外|补检)：(.+)", source)
        extra_link = LINK.fullmatch(extra[2]) if extra else None
        valid_extra = bool(extra_link and re.match(r"https://[^/\s]+", extra_link[2]))
        source_link = LINK.fullmatch(source)
        source_id = source_link[1] if source_link else source.split()[0].strip("` ") if source else ""
        if valid_extra:
            source_id = extra_link[2]
        if source_id not in registry and not valid_extra:
            errors.append(f"未知来源：{source_id}")
        if source_id in seen_sources:
            errors.append(f"来源重复：{source_id}")
        seen_sources.add(source_id)
        if basis in ABSENT:
            errors.append(f"{source_id} 检查范围与依据不得为空")
        if result not in {"已检查", "未完成", "受阻", "未触发", "不适用", "检索受限"}:
            errors.append(f"{source_id} 来源结果无效：{result}")
        if result == "不适用" and re.sub(r"https?://\S+", "", LINK.sub("", basis)).strip() in ABSENT:
            errors.append(f"{source_id} 不适用必须说明原因，不能只有链接")
        if result == "未触发" and source_id in required:
            errors.append(f"固定来源 {source_id} 不得写未触发")
        if result in {"受阻", "检索受限"} and gap in ABSENT:
            errors.append(f"受阻来源 {source_id} 必须说明缺口")
        pending |= result == "未完成"
        optional_discovery = (valid_extra and extra[1] == "补检") or "Backstop" in registry.get(source_id, {}).get("Cadence", "")
        search_limited = optional_discovery and result == "检索受限"
        if result == "检索受限" and not optional_discovery:
            errors.append(f"{source_id} 只有补检搜索可用检索受限，必查来源或必要材料须记录受阻")
        blocked |= result == "受阻" or (gap not in ABSENT and not search_limited)
    for missing in sorted(required - seen_sources):
        errors.append(f"缺少必查来源：{missing}")

    evidence = sections.get(SECTIONS[3], "")
    evidence_headers = list(re.finditer(r"^### (.+)$", evidence, re.MULTILINE))
    bodies = {}
    for i, heading in enumerate(evidence_headers):
        link = LINK.fullmatch(heading[1].strip())
        if link:
            body = evidence[heading.end():evidence_headers[i + 1].start() if i + 1 < len(evidence_headers) else len(evidence)].strip()
            bodies[(link[1], link[2])] = body
    seen_materials = set()
    for material, published, score, review, books in _table(sections.get(SECTIONS[2], ""), CANDIDATE_COLUMNS, errors):
        link = LINK.fullmatch(material)
        if not link or not re.match(r"https?://[^/\s]+", link[2]):
            errors.append(f"材料必须是 primary Markdown 链接：{material}")
        elif link[2] in seen_materials:
            errors.append(f"候选材料 URL 重复：{link[2]}")
        else:
            seen_materials.add(link[2])
        identity = re.fullmatch(r"https://arxiv\.org/(?:html|abs|pdf)/(\d{4}\.\d{4,5}v\d+)(?:\.pdf)?", link[2]) if link else None
        frozen_date = frozen_dates.get(f"material:{material}")
        if frozen_date is None and link:
            frozen_date = frozen_dates.get(f"url:{link[2]}")
        if frozen_date is None and identity:
            frozen_date = frozen_dates.get(f"arXiv:{identity[1]}")
        if identity:
            key = f"arXiv:{identity[1]}"
            if key in restored_dates:
                if key not in unrestored_ids:
                    errors.append(f"恢复候选精确版本重复：{material}")
                unrestored_ids.discard(key)
                if frozen_date is not None and frozen_date != restored_dates[key]:
                    errors.append(f"两份原档案对同一候选的日期不一致：{material}")
                frozen_date = restored_dates[key]
        if frozen_date is not None:
            if published != frozen_date:
                errors.append(f"冻结候选公开日期不得改变：{material}")
        elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", published):
            try:
                publication = datetime.combine(date.fromisoformat(published), time(), BEIJING)
                if intervals and not any(lower <= publication and publication + timedelta(days=1) <= upper for lower, upper in intervals):
                    errors.append(f"材料公开日期不在报告日期范围内：{material}")
            except (ValueError, OverflowError):
                errors.append(f"材料公开日期无效：{published}")
        elif "～" in published:
            bounds = published.split("～")
            if len(bounds) != 2:
                errors.append(f"材料公开时间范围必须包含两个窗口边界：{material}")
            else:
                lower = _timestamp(bounds[0].strip(), "材料公开范围起点", errors)
                upper = _timestamp(bounds[1].strip(), "材料公开范围终点", errors)
                if lower and upper and (lower >= upper or (intervals and not any(left <= lower < upper <= right for left, right in intervals))):
                    errors.append(f"材料公开时间范围必须完全落在窗口内：{material}")
        else:
            publication = _timestamp(published, "材料公开时间", errors)
            if publication and intervals and not any(left <= publication < right for left, right in intervals):
                errors.append(f"材料公开时间不在窗口内：{material}")
        repeated = "不重复评分" in score
        important_revision = bool(re.search(r"重要\s*(?:修订|revision)|important[_ ]revision", score, re.IGNORECASE))
        scoring = re.search(r"(?<!\d)(\d+)\s*\+\s*(\d+)\s*\+\s*(\d+)\s*=\s*(\d+)(?!\d)", score)
        if repeated and not important_revision:
            errors.append(f"候选仅重要修订可不重复评分；已处理的重复事件不重列：{material}")
        if important_revision and (not repeated or scoring):
            errors.append(f"重要修订须写不重复评分，不能同时列数字评分：{material}")
        total = None
        if scoring:
            d, r, l, total = map(int, scoring.groups())
            if any(value not in range(4) for value in (d, r, l)) or d + r + l != total:
                errors.append(f"候选评分必须三项 0..3 且合计正确：{material}")
        elif not repeated:
            errors.append(f"新候选缺少 d+r+l=total 评分：{material}")
        if review not in {"深入完成", "标准完成", "已关闭", "待审阅", "受阻", "争议"}:
            errors.append(f"候选审阅结果无效：{review}")
        if total is not None and total >= 7 and review in {"标准完成", "已关闭"}:
            errors.append(f"7 分及以上候选不得低于深入完成：{material}")
        if total in {5, 6} and review == "已关闭":
            errors.append(f"5～6 分候选不得低于标准完成：{material}")
        if important_revision and review in {"标准完成", "已关闭"}:
            errors.append(f"重要修订不得低于深入完成：{material}")
        decision = re.split(r"[：:\s]", books, maxsplit=1)[0]
        if decision not in {"整合", "已有覆盖", "仅报告", "结构候选", "暂缓", "未纳入本次"}:
            errors.append(f"Books 决定缺失或无效：{material}")
        if decision == "未纳入本次" and books_mode != "本次仅报告":
            errors.append(f"Books 未纳入本次需要顶端声明本次仅报告：{material}")
        if books_mode == "本次仅报告" and decision in {"整合", "已有覆盖", "结构候选"}:
            errors.append(f"Books 本次仅报告不能声明{decision}：{material}")
        if decision in {"整合", "已有覆盖"}:
            nodes = set(re.findall(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+\b", LINK.sub("", books)))
            if not nodes or (stable_node_ids is not None and not nodes.intersection(stable_node_ids)):
                errors.append(f"Books {decision}需要有效 Stable Node：{material}")
            if not any(re.search(r"\.md(?:#.*)?$", target) for _, target in LINK.findall(books)):
                errors.append(f"Books {decision}需要章节 Markdown 链接：{material}")
        if decision == "整合" and review != "深入完成":
            errors.append(f"Books 整合需要深入完成：{material}")
        if decision == "已有覆盖" and review in {"受阻", "争议", "待审阅"}:
            errors.append(f"Books 已有覆盖不能由未完成审阅支持：{material}")
        needs_evidence = review in {"深入完成", "标准完成", "已关闭"} or (
            important_revision and review in {"受阻", "争议"}
        )
        if needs_evidence and link:
            if bodies.get((link[1], link[2]), "") in ABSENT:
                errors.append(f"候选缺少 §4 同标题同 URL 的具体正文或受阻争议说明：{material}")
        pending |= review == "待审阅"
        blocked |= review in {"受阻", "争议"}
        deferred |= decision == "暂缓"

    if unrestored_ids:
        errors.append("报告缺少已声明恢复的精确候选：" + "、".join(sorted(unrestored_ids)))

    gap_text = sections.get(SECTIONS[4], "").strip()
    if not gap_text:
        errors.append("缺口与下一步不得为空；无缺口写无")
    no_open_gap = bool(gap_text and gap_text.splitlines()[0].strip() == "无")
    if (blocked or deferred) and no_open_gap:
        errors.append("受阻、争议或暂缓事项必须在 §5 说明，不能声明本窗缺口为无")
    has_gap = blocked or deferred or not no_open_gap
    terminal_reservation = bool(
        re.search(r"终态保留(?:项)?", gap_text)
        and re.search(r"(?:定点)?重开(?:条件)?", gap_text)
        and re.search(r"不(?:用于|支持).*(?:正面证据|Books|无遗漏断言)", gap_text)
    )
    if status == "完成":
        if pending:
            errors.append("完成报告不得存在未完成或待审阅的可执行工作")
        if has_gap and not terminal_reservation:
            errors.append(
                "完成报告的外部缺口必须在 §5 标为终态保留项，明确不支持正面证据、"
                "Books 或无遗漏断言，并给出定点重开条件"
            )
        review_text = sections.get(SECTIONS[5], "")
        reviewer = re.search(r"^复核者：[ \t]*(.*)$", review_text, re.MULTILINE)
        if not reviewer or reviewer[1].strip() in ABSENT:
            errors.append("完成报告需要非空复核者身份")
        conclusion = re.search(r"^结论：[ \t]*(通过|未通过)[ \t]*$", review_text, re.MULTILINE)
        if not conclusion or conclusion[1] != "通过":
            errors.append("完成报告需要已结束且通过的复核结论")
        explanation = re.sub(r"^(?:复核者|结论)：.*$", "", review_text, flags=re.MULTILINE).strip()
        if explanation in ABSENT:
            errors.append("完成报告须说明实际复核范围与结果，不能只有复核者和通过结论")
    return errors
