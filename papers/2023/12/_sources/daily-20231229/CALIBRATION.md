# 2023-12-29 Daily：独立首批准入校准

复核者：`01a25b22-0d3a-7032-a3dc-dc7be61cbeec`（非本日作者）。
检查时间：2026-12-09T22:40:08+08:00。
结论：千帆 12-28 可以按一个发布家族推进，**须区分新 API 与 SDK 侧历史文档重复，不以字段个数算候选**。无最终签收。

## 核查范围

- 本窗 12-28 BJT，即 UTC [12-27 16:00, 12-28 16:00)。[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 将 12-27 ET 标为假日，名义时槽本来在 12-28 BJT 09:00。独立取 [05:46:52Z](https://web.archive.org/web/20231228054652id_/https://arxiv.org/list/cs/new)、[15:11:34Z](https://web.archive.org/web/20231228151134id_/https://arxiv.org/list/cs/new)，两份仍标 Wed 27；序号/ID 一致（549 New、66 Cross、408 Replacements）。说明常规 CS 榜未换，未复筛旧 1023 条。
- 复跑 [全窗 DataCite](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-27T16%3A00%3A00Z%20TO%202023-12-28T16%3A00%3A00Z%7D&page%5Bsize%5D=1000) 得 HTTP 200、total 0。仅 2312 arXiv DOI 注册筛选，不证明任意发布/替换或机构零。作者已记录 Seed US 11/12 的实际范围；该缺口及 §2 的机构入口不能由本校准验收。

## 准入与更正

1. **本窗新增的是两个 API 面与平台接入。** [原日志 2023-12 段](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 将 ERNIE prompt Token 计算及服务列表列为 12-28 API 新增，能改变调用者获得服务身份与输入长度估计的方式，建议唯一 owner `PLATFORM-GATEWAY`（Ch62）。两项不是端到端路由发行，也不能推出 tokenizer 与真实计费完全一致、列表完备或可用性保证。
2. **`trainType`、评估输出存储标志不能写成 12-28 首次引入 API。** 月表把相关描述放在 12-28 SDK 段，且 12-21 API 段已列模型详情/版本详情的 `trainType`、评估任务的存储字段，以及已有模型新版本参数说明。12-28 仅能保留 SDK/文档侧的可见变更，若 12-21 已立平台事件则交叉指向，不以“SDK 露出”推断该日改变资产 schema、版本血缘、bucket 写权限。以新增 Token 计算/服务列表为本日主要设计命题，其他同家族变化只是上下文。
3. **tao-8k 只保留千帆接入。** [作者卡片 12-03 原提交](https://huggingface.co/Amu/tao-8k/commit/f3fe8d87b84b7f2da8f426a6e0caac60ad4d7470) 已说明长上下文变体与使用限制；12-28 原日志只是平台增加可调用项，不能采新模型、重新训练或宣传排名。独立验证旧 [服务列表](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/4lqoklvr1)、[模型版本详情](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Ulo5mqk5t)、[发布为模型](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Jlnlm0rdx) 均落到新版目录。公告足证接口类别存在；精确请求/返回、失败语义只在同期 API 原件恢复时重开，不用当前说明补造。
4. **Qwen 代表排除维持。** [精确两 Dockerfile diff](https://github.com/QwenLM/Qwen/commit/6c467b507b70e978b8e80f82477c4e7c86e50f05.patch) 只把 PEFT 固定 0.5.0，没有可支持的行为修复、训练正确性或跨硬件兼容证据。DeepSeek 主支无提交结果限其查询；ChatGLM3 具名例子按作者所列日界去重，不能用两个仓代表全部机构。

本次核一项平台拟入选及其接入子事件、Qwen 代表排除、真实榜/登记边界。仍需作者处理 §5 的可执行机构工作、具体版本受阻的隔离，以及非作者证据和 Books 复核；不能据本文签 §6。
