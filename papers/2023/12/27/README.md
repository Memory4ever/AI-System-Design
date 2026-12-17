# Daily Research — 2023-12-27

**规范：** V3
**窗口：** 2023-12-26 ～ 2023-12-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:25:58+08:00

## 1. 结论

三份日内 arXiv CS 榜同为上一期常规公告。本窗审三件机构事件：Qwen 参考 API 的可选认证门合入、Qwen-VL-Chat 确版流式序列化改动、CogVLM 已描述的视觉 SFT 语料切片实际发布。三项只作版本或制品事实，不改 Books，不能据此断言当窗机构覆盖无缺口。

## 2. 来源覆盖

查询区间、原始链接和代表排除详见 [来源记录](../_sources/daily-20231227/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 1,450 项无本窗条目；12-27 Research 实档在窗外，12-24～26 exact CDX 空 | 受阻 | 缺同期 Research 日证 |
| SRC-ANTHROPIC | 现站 Research、原 12-07 文章及近窗 exact CDX 空 | 受阻 | 缺相关主题当窗原件 |
| SRC-GOOGLE-AI | Google 十二月 Blog 12 条；DeepMind Blog 第 10 页和出版第 7 页夹窗 12-25／01-04 | 受阻 | Google Research Publications 当日 exact CDX 空，缺论文日证 |
| SRC-META-AI | 官方研究搜索第 9／10 页、同期 Audiobox 官文、旧 blog exact CDX 空 | 受阻 | 非同期连续日目录，缺具名同日原件 |
| SRC-QWEN | Qwen、Qwen-VL、Qwen-Audio 原仓切片，四个作者分发履历；保留 #606 与 VL 确版两个事件 | 已检查 | 只限所列分支和作者工件 |
| SRC-DEEPSEEK | LLM/Coder 主支均无本窗提交；67B 与 Coder 33B 作者分发也无同日事件 | 受阻 | 指定制品不等 Research 日目录 |
| SRC-MOONSHOT | 12-25～26 官方域 exact CDX 空；平台博客及公测原回顾均晚于本窗 | 受阻 | 缺 2023 消费端同期技术原文 |
| SRC-TENCENT-HUNYUAN | 按授权继续暂停，未请求 | 受阻 | 仅明确授权才恢复 |
| SRC-ZAI | ChatGLM3 4 条原仓记录；CogVLM 官方 HTML 7 条及 Hugging Face 两确版文件树 | 受阻 | 具名项目可判；现 Research 缺 2023 日索引 |
| SRC-BYTEDANCE-SEED | 官方年切片 US 11/12，实际对象最新 12-12；CN 无文章列表 | 受阻 | 差额、CN 或博客的具名同窗原件 |
| SRC-BAIDU-ERNIE | ERNIE 当下入口、原仓窗口 0 条；千帆原表 12-26 有 function 示例增补 | 受阻 | 文档层可判，缺 ERNIE 旧 Research 日档 |
| SRC-XIAOMI-MIMO | 小米披露及官方技术目录证 MiMo 2025-04 首发 | 不适用 | 仅指 MiMo |
| SRC-MINIMAX | 现行中英文 Blog／IR 发布归档及日期主题补检 | 受阻 | 缺 2023-12-26 技术原件 |
| SRC-ARXIV | 官方同期假日调度和 3 份 12-26 UTC 快照（05:19、05:32、15:48）；前后相同 510 条上一期公告；同窗 DOI 登记查询 0 | 已检查 | 限定常规 CS 公告；快照不排除非榜单事件或外部早稿 |
| SRC-TENSORRT-LLM | 由 ChatGLM3 新 deployment guide 定点回查 v0.7.0 上游 ChatGLM3 示例 | 已检查 | 不把文档增补当新的上游发布 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen #606 主支合入](https://github.com/QwenLM/Qwen/commit/54bca4fcd6c6ae00fd7fe03fc4d33a147087afe4) | 2023-12-26 | 参考 API 服务器可在启动时显式安装局部认证门；1 + 1 + 1 = 3 | 深入完成 | 仅报告：`PLATFORM-GATEWAY` 已有认证与授权边界 |
| [Qwen-VL-Chat 分发确版](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/6665c780ade5ff3f08853b4262dcb9c8f9598d42) | 2023-12-26 | 流式解码额外保留视觉定位所需的一组特殊标签，使消费者可分开文本展示和结构消费；1 + 2 + 1 = 4 | 深入完成 | 仅报告：`PLATFORM-GATEWAY` 已有协议消费契约；本例仅限确版 |
| [CogVLM-SFT-311K 分发](https://huggingface.co/datasets/zai-org/CogVLM-SFT-311K/tree/c32a09b2135248c82adb5adb5345e5550b2d6594) | 2023-12-26 | 从初始化空仓到可定位的双语 SFT 数据制品、来源与使用限制；1 + 2 + 1 = 4 | 深入完成 | 仅报告：`TRAIN-DATA` 已有数据谱系/许可分工，无新训练结论 |

## 4. 证据与知识整合

### [Qwen #606 主支合入](https://github.com/QwenLM/Qwen/commit/54bca4fcd6c6ae00fd7fe03fc4d33a147087afe4)

[独立证据](../_sources/daily-20231227/EVIDENCE_REVIEW.md)核定 11-09 是 PR 公开，12-26 是合入，不是正式发行或实际下游部署。父提交与合入差分只在参考服务 `openai_api.py` 加一个由显式启动配置启用的共享凭据认证门；不是默认开启，不支持租户级授权、协议合规或传输安全保证。未运行服务，仅审防御边界。[Ch62 认证、授权与模型身份](../../../../books/part-06-ai-infrastructure/62-gateway.md#认证授权与模型身份)已明确认证、授权版本及后端身份的区别，不写入历史 demo 配置。

### [Qwen-VL-Chat 分发确版](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/6665c780ade5ff3f08853b4262dcb9c8f9598d42)

这是局部串流契约变化，故按发布例外深入。12-05 父版已有 `chat_stream`；同日三条作者分发净变化是生成器用累计 token 解码时启用新的保留分支，末版 tokenizer 只在同时过滤普通特殊标记时保留 ref/box/quad 三对边界，未保留全部图像标签。生成工具字节相同；同日 Web demo 临时展示会过滤 ref/box，最终文本另给绘制消费者。读点见[同版对照](../_sources/daily-20231227/DISCOVERY.md#第二批准入后精确证据)。不证明跨版本兼容、任意中间片段有效或新采样引擎；未请求实跑。[Ch62 协议兼容](../../../../books/part-06-ai-infrastructure/62-gateway.md#入口状态的归属与协议兼容)已有累计片段、增量和标记不能互换的原则，不固化模型私有标记。

### [CogVLM-SFT-311K 分发](https://huggingface.co/datasets/zai-org/CogVLM-SFT-311K/tree/c32a09b2135248c82adb5adb5345e5550b2d6594)

12-08 初始化树只有仓库元文件与短卡；12-26 18:03:17 BJT 的作者发布树新增 LFS ZIP 与双语卡。卡和原项目说明同报 MiniGPT-4 与 LLaVA-Instruct 来源、中文修订和回译，分三类合计 155,771 个文档计数，非 311,000 个独立图像。按制品发布/使用约束深入，记录 CC BY-NC 4.0 的发布者声明，并保留作者声明未用于后续商业用途模型；不核样本内容、权利链或消融，不主张回译的质量增益。[Ch27 采集授权与拆分边界](../../../../books/part-04-training-system/27-data.md#采集授权与拆分边界)已把授权、来源和发布用途与训练配比分开；此次未给出新作用机制，故仅报告。

## 5. 缺口与下一步

- 外部终态保留项见 [当日来源停止点](../_sources/daily-20231227/DISCOVERY.md#校准后续与第二批候审)，不支持正面证据、Books 或无遗漏断言。OpenAI、Anthropic、Meta、Google Research Publications、DeepSeek、Kimi、智谱、ERNIE 与 MiniMax 只在取得可定日期的 BJT 12-26 同期目录、具名正文或作者制品时，定点重开各 §2 对应行；常规榜、窄仓与当前 Blog 不代研究史。Seed 等待差额项真实标题/日期或 CN／博客的同期有日期原件；混元只按新授权恢复。

## 6. 复核

复核者：主对话复核（非本日报作者）
结论：通过

汇总首批已经独立核过的 #606 与本次实际回读取证的两项分发，覆盖全部三项候选及各自 Books 不改判断。另对榜单、指定来源与代表排除定点核验；未把历史档案缺口当作零或全覆盖。见[独立验收](../_sources/daily-20231227/REVIEW.md)。
