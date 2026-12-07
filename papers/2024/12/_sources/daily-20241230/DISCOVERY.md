# 2024-12-30 Daily｜日期及排除依据

唯一窗口为北京时间 2024-12-29，见[日报 §2](../../30/README.md#2-来源覆盖)。只查当日每日入口及实际显现的精确版本线索，不查 Weekly 和 Catchup。

- [当年假日公告](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)给出 12-24 14:00 至 12-27 14:00（ET，右端不含）的提交组安排至 **12-29 20:00 ET**。12 月为 EST，换算北京时间 12-30 09:00。周六 ET 没有普通公告，因此不能将该节后批次当本日报的北京时间 12-29；不据此推其他作者入口无发布。
- [DeepSeek-V3 精确日切片](https://github.com/deepseek-ai/DeepSeek-V3/commits/main/?since=2024-12-29T00%3A00%3A00%2B08%3A00&until=2024-12-29T23%3A59%3A59%2B08%3A00)嵌入 JSON 回显同一 +08:00 过滤条件、`commitGroups=[]`、`hasNextPage=false`，只针对主分支。[官方权重仓历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3/commits/main?limit=100)中目标日两侧为 12-27 02:33:38Z（转换器公告）与 12-30 03:05:56Z（README 更新），原技术正文先于次日 arXiv 收录；同家族不重算。
- Anthropic 原研究回放为 `20241229124040` 和 `20241230150334`，HTTP 200；后页仍指向早期 Alignment Faking 与 Building effective agents，核目标窗的模型/Agent/可靠性路径。OpenAI/Qwen RSS 分别以 GMT/+0800 带时区条目夹住本窗，未发现可立的新正文；Seed 2024 双目录第一页的最大日期早于目标日。百度 12-30 私有资源池付费 API 只作为后界，不写进本日。
- [CogAgent 具名原 patch](https://github.com/zai-org/CogAgent/commit/2c72ab6a0f4564d011e1d3c23b1084f5cd77f896.patch)只改中英文 README；主分支 [direct push](https://github.com/zai-org/CogAgent/activity?time_period=all&activity_type=direct_push)为 `2024-12-28T22:47:15Z`，归北京 12-29。上个版本的 CLI 已有两种可选模式，本次未增加实际可执行路径。额外文档约束是特定 demo 的适用说明，不能推出完整新兼容性或通用资源曲线，不纳新候选。
- Seed 论文与博客页用官网 `x-tt-locale: US` 重放，论文首项 `1734537600000`、博客首项为北京 12-12；没有列表的默认论文响应不能作零记录。官方现存研究与具名发布入口不能完整恢复智谱和 MiniMax 的目标日切片；也不访问用户暂停的源及单项，精确恢复条件在 §5。
