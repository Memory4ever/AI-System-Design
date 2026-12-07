# 2024-12-28 Daily｜来源与窗口证据

北京窗口 2024-12-27。逐机构入口与邻接范围见[日报 §2](../../28/README.md#2-来源覆盖)。只按当前每日主题与该模型的具体修复做按需复查，未运行每周源、历史放宽或全仓提交队列。

- **公告日界。** [arXiv 当年通知](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)写明美国东部 12-25/26 两天均不发；正常周四 20:00 EST 对应北京时间周五 09:00，所以本窗无常规榜。上一[原榜](https://web.archive.org/web/20241225023302id_/https://arxiv.org/list/cs/new)真正标题为北京时间 12-25，下一正常安排是 12-29 美国东部晚、12-30 北京上午。不中止发布方独立更新的检查。
- **真实修订与精确版本。** [GitHub 变更](https://github.com/deepseek-ai/DeepSeek-V3/commit/8f1c9488b53068992f9525fab03b1868e6f7c8c1)显示 `2024-12-27T09:34:38+08:00`；[作者权重仓脚本镜像提交](https://huggingface.co/deepseek-ai/DeepSeek-V3/commit/9672b384bf8a07c8968cf874cde35020f146fc64)为 `2024-12-27T02:33:38Z`，diff 只改脚本，提交说明链接 GitHub。两个原件共同定位日界。只比较 `inference/fp8_cast_bf16.py` 新的索引读取、异常处理和输出元数据。
- **实际部署触发。** [v0.6.6 原发布](https://github.com/vllm-project/vllm/releases/tag/v0.6.6)明确列新模型支持，release 时间 `2024-12-27T00:12:05Z`；[作者 README](https://huggingface.co/deepseek-ai/DeepSeek-V3/commit/9ffbf9ca8280abdeb218ff19fccee45178278bbb)在 `2024-12-27T02:10:01Z` 记录部署入口，不是另一实现。从同家族分别记录修复与兼容，不新增评分，不扫描其他 vLLM release。
- **排除与限制。** OpenAI [12-27 原文](https://openai.com/index/why-our-structure-must-evolve-to-advance-our-mission/)只述机构提议；日期字段不影响贡献排除。窄查智谱／MiniMax 的 2024 日期目录无可复查当日分段，单列缺口而不是零。混元、指定 OpenReview 及暂停主题没有绕行。
