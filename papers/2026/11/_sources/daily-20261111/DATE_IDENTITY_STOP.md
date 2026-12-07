# 日期、当前notice与去重恢复

## 直接公告优先

267条评分行只是当前已发现/校准切片，不是全日冻结数。OFFICIAL_NEW_SECTIONS.jsonl保存Nov10官方12分类new/cross/replacement分区；SPECIFIC_PRIMARY_NEW.jsonl仅为21个crosslisted候选恢复原primary new，五个额外分类不作为发现入口。所有这些具名ID最终在官方Nov10 newsubmissions出现，既不是近期crosslist改称首次，也不是submitted日期判断。另12120/12122实际cs.AI/new第138/139项直接支持本窗。当前v1记录仅限定arXiv新公告，已知更早正文/正式发表信号仍分别处理。

原始OFFICIAL_EVENT_METADATA.jsonl的12行导航selected=0为解析bug：官网anchor写href空白等号，旧regex不接受；已保原始、最小复现并以12538阳性控制、各section实际数非0检验修复。权威分区以OFFICIAL_NEW_SECTIONS为准，绝不将空提取解释成零发布/外部不可读。currentabs身份225份以及EXTRA65份保当前history/comments/jref/withdrawn，摘要不是重复Methods。未见withdrawn只在所取current事件页，不声称全站无标记。

## 已知更早/必要日期线索

- 12587：root R9已核当前作者footnote称2608.05987v1缩编，旧AB同核心机制/ALFWorld结果；撤本窗首次公开候选与分数，不恢复八月。
- 04408：DATE_PROBE_RAW字段registeredNov4为findable，当前v1后来metadata更新非具名重要修订，旧公开不重计。
- 11365：root R24实际Eurographics官方记录dc.date.available=2026-09-17T13:21:02Z，同title/authors/AB/PDF；旧公开，不因本日arXiv new重新评分。
- 11967：root R24正式IEEE DOI10.1109/ICASSP55912.2026.11461754、publisher-supplied published-print May3与官方会议条目，同身份早公开，不重五月。
- 10175：Array32(2026)101399作者稿。CrossrefcreatedOct30非public，printDec2026无online；Elsevier落地403/API401，缺精确正文公开日/当前差额，独立外部日期保留，不授Nov10新/不评分/不进Books。重开：正式online date或带可验证首次正文开放日的同身份原件；不恢复整个旧日。
- 11752：TMLR精确forum UGIcayxHMI网页challenge/公开API403，Nov月份不能限定Nov10；必要首次公开日期外部保留，不评分/不Methods/不进Books。重开：同forum公开可核的original submission/release日期与正文身份。
- 09949：当前v2注corrected-prompt retrain、Tables5–8更新、AppendixAitem5closed，是实际纠错信号；只审当前v2受影响命题，解决具体疑问才比较旧版，不以旧AB盖过notice。
- 10441/10552/12311：当前v2但无具名实质变化说明，本日同家族按当前精确稿核；v号本身不触发旧新版全读。
- 11688：root R40实际作者project Oct15原文已公开shared frozenfeature→lastlayer leastsquares+success-onlythreshold，Oct28同434runs/4VLA/lockedsettings；没有具名Nov新差额，明确旧公开，不重评分/不恢复Oct。
- 11402：当前公开repo的原PDF同核心Relief/三deployment/37.3pp abstract，但Nov6 commit/created不能严格证明当时public，Aug1明确匿名private submission。原件关系已核但早稿公开日未知，必要日期外部保留、不评分/Methods/Books。重开：可核公开开放日期/发布公告或具名Nov10新差额；不把commit改名public，不无限追archive。
- 11987：ZenodoNov5明确公开25页补充及artifact（437files内仅2figurePDF，无完整main），同utility/sensitivity/omissionreplacement主张，但不能冒已读完整旧main或确定Nov10新正文差额。必要首次正文/重要差额日期隔离，不评分/Methods/Books；重开同身份主文公开日期与具体新命题原件。
- 10022：earlier workshop版本的firstpublic未知；实际官方workshopgroup200但无论文列表、精确title公开API403。必要日期隔离，不评分/Methods/Books；重开具体同身份早版正文release或可核其首次公开日期，不能拿收录/接受/私人提交直接定日。R40四identity至此收束，其他普通工作继续。

CVRO52追加精确ID的Nov10 primary New/当前history/comments/withdrawn见CVRO_OFFICIAL_NEW.jsonl、CVRO_EVENT_METADATA；12806一处PDF核心与cs.RO New正控见ONE_CORE_GATE/R41。初次comments regex漏含mathjax的class，已10022已有comments作阳性控制修复后重取，不把空解析当无notice。

DataCite日期probe只为具名问题，并非第三方登记即实际public；12538已由官方new直接闭合，不再追精确时刻或跨日推断。日期正控与方法修复不要求重做已完原件/Books。
