# 项目工具

当前报告执行入口由根目录研究 Prompt 定义；脚本不能代替贡献判断、证据阅读或 Books 语义复核。

| 工具 | 用途 |
| --- | --- |
| [validate_research.py](validate_research.py) | 报告、来源表和 Markdown 的结构校验入口 |
| [check_report_v3.py](check_report_v3.py) | 当前简版报告的校验实现，由入口调用 |
| [research_records.py](research_records.py) | 已有报告格式的兼容依赖；新报告不需要额外 JSON 投影 |
| [extract_arxiv_evidence_inventory.py](extract_arxiv_evidence_inventory.py) | 为已有 v1 HTML/文本建立章节目录，不代替审阅 |
| [fetch_arxiv_datacite_created_month.py](fetch_arxiv_datacite_created_month.py) | 按需恢复月级身份元数据，不是日常必跑步骤或公开日期证明 |
| [arxiv_publication_date.py](arxiv_publication_date.py) | 只读本地 JSON 复算 arXiv v1 公告日包络；条件与边界见[研究合同 §2](../docs/RESEARCH_CONTRACT.md#2-收集与日期去重)，不替代原件核验或语义复核 |
| [refresh_research_manifests.py](refresh_research_manifests.py) | 检查已有材料校验清单；不要求新报告创建清单 |

日期工具用法：`python3 -B scripts/arxiv_publication_date.py <raw.json或-> --arxiv-id <精确ID>`（`-` 读取标准输入）。
退出码：0=可限定日，1=未解决，2=输入错误；只输出 JSON/诊断，不联网或写报告。
工具测试：`python3 -B -m unittest discover -s tests -p test_arxiv_publication_date.py`。

## 检查已有旧格式

当前报告使用 `python3 scripts/validate_research.py --report <报告路径>`，读取当前来源清单。
日期窗口回归测试：`python3 -m unittest scripts.test_report_windows`（包含日窗、七日周窗、跨年和闰日边界）。
对已获用户授权保留旧日期的增量补查，`**冻结候选日期：** [原报告](同日补查前档案路径)` 显式引用本日 `_sources/daily-YYYYMMDD/` 内确切原件。兼容 `baseline-before-supplement-YYYYMMDD.md`、`supplement-baseline-YYYYMMDD.md` 和带前言的 `SUP_ORIGINAL_README_YYYYMMDD.md`。均核对原标题、窗口和原候选表；旧 Candidate Ledger 按精确 arXiv 版本绑定，V3 按精确 URL 绑定。修整标题不继承到新 URL，也不允许改变冻结日期。

若具名旧候选曾从紧邻的日报快照漏列，但已由原迁移队列和原证核实，可写 `**恢复候选日期：** [原候选队列](../_sources/daily-YYYYMMDD/canonical-owner-candidate-queue-v1.json)；<空格分隔的精确 arXiv v1 ID>`。校验器只接受点名、归属本日报且可迁移的 `retained` 条目；匹配保留的日期，不证明该日期是公告日。两个字段都只兼容旧记录；新增材料仍须通过补查自然日检查，不能用档案链接代替授权或语义验收。
仅核对旧报告原有结构时，可显式运行 `python3 scripts/validate_research.py --report <旧报告路径> --registry <对应旧来源快照>`。
工具要求实际快照与报告声明匹配；没有快照就不能核验旧结构，不回填虚构字段或修改报告版本来凑通过。
旧结构通过不是当前标准验收，也不代表 Evidence、Books 或独立语义复核完成。

## 查询已清理的历史副本

[历史缓存索引](../papers/source-links.tsv) 仅用于查找已迁移的副本，新报告无需维护。优先按报告中的原始来源、版本和章节核验结论。旧笔记中的文件名、分页号和回执路径描述采集当时的材料，不要求保留整套采集环境。

需要核对某份原件时，用仓库相对旧路径（不含 `#锚点`）精确匹配第一列。第二列直接指向一手来源的固定版本、本仓库固定提交中的采集副本，或仍保留的相同文件。跨目录复用只表示字节相同，采集日期、时间和来源仍以原回执为准。

同一版本重新下载的字节可能不同。复核提取行号、请求 ID 或当时的网页内容时，使用采集副本，不用今天的网页倒推。若网页不能预览或需要离线复核，可在保留原历史的仓库中用 `git show 'c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3:<旧路径>'` 读取，按第三列 SHA-256 核对；二进制输出请保存到仓库外。归档副本用于复核记录，不替代一手来源。

查看同一批原件时，可在仓库外按需提取归档目录。当前工作树中的文件数不代表当时的采集范围。例如在仓库根目录执行：

```sh
packet_dir=$(mktemp -d) || exit 1
git archive c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3 -- papers/2025/11/_sources/daily-20251119 | tar -xf - -C "$packet_dir"
```
