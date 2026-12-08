# Weekly Research — 2024-W06

**规范：** V3
**窗口：** 2024-02-04 ～ 2024-02-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:13:21+08:00

## 1. 结论

现有已核输入选出一个新增家族：Ray Data 2.9.2 把有分片读者的 EOF 从整体缓冲区排空改为本分片读尽，但仍要求执行结束并优先报告异常。它不是 Serve 或故障活性结论。作者深审完成；Ch27 的分片 EOF 条件已整合，独立 POST 通过。[共享 Release A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)原公开入口已恢复，七项目九页正式对象按本窗实际筛得零条；这不覆盖 NCCL 旧确版、裸 tag 或主线提交。作者稿已交非作者终验。

周日 02-11 汇编，逐份核验 02-05～02-11 的七份 Daily 正好覆盖本窗。日级已处理材料只作综合，不再进入本周 §3。

## 2. 来源覆盖

实际窗和七份 Daily §2～6、具名回执、原写后和独立复核见[逐日入口](_sources/FIRST_PASS.md#日报窗口与实际复用)与[共享复用表](../_sources/DAILY_REUSE.md#2024-w06)。周频用[机构实账](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[工程 Release A 恢复后清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 Release B](../_sources/RELEASES_B.md#2024-02)、[PyPI 实取](../_sources/PYPI.md#2024-w06)。从 A 的全年 85 个对象中按原 `published_at` 转北京时间，复核 02-04～02-10 无匹配；包分发另记，不补拉同一批。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 日级 RSS 和同期 Research，4 日检查、3 日受阻；如 [02-09 §2](../../02/09/README.md#2-来源覆盖) RSS 以 01-31 与 02-13 夹住 | 受阻 | 三日没有完整同期截面，不由现 RSS 推所有旧 Research |
| SRC-ANTHROPIC | 6 日有 Research/News 回放，1 日受阻 | 受阻 | 一日旧档覆盖不足；不补风险正文 |
| SRC-GOOGLE-AI | 七日具名及有界目录；[02-09](../../02/09/README.md#2-来源覆盖)分别核 Gemini Advanced 官宣和报告线索 | 受阻 | 技报确版公开时点和 Research Pubs 日级层，不能用产品日补技术报告 |
| SRC-META-AI | 1 日检查、6 日缺；[02-09 §2](../../02/09/README.md#2-来源覆盖)有 FAIR p19/p20 与 Engineering 二月夹界 | 受阻 | 仅见部分机构切片；通用时钟运维不计训练/推理项 |
| SRC-QWEN | 7/7 日级；Qwen1.5、具名仓和窗口内文档变化均见原日报 | 已检查 | 限博客/具名 repo 实查，不推整组织 |
| SRC-DEEPSEEK | 7 日历史线索；[02-09](../../02/09/README.md#2-来源覆盖)区分已有 DeepSeekMath 与 v2 替换 | 受阻 | 当窗历史 Research 目录，不把以后 API 档补旧首发 |
| SRC-MOONSHOT | 7 日旧站、平台目录和当时可定位具名仓 | 受阻 | 同期技术正文或可定日厂商出处；单仓空结果非机构空 |
| SRC-TENCENT-HUNYUAN | 7 日继承用户暂停，不读替代入口 | 受阻 | 只在用户授权后恢复 |
| SRC-ZAI | 7 日日级，含具名 ChatGLM3 项目 | 受阻 | 当时 Research 日期切片，不用现 release notes 倒推 |
| SRC-BYTEDANCE-SEED | 7 日具名与目录；02-09 有 47/标称 52 的 2024 实体差 | 受阻 | 需未返回实体的日期目录或具名同版本原件 |
| SRC-BAIDU-ERNIE | 7 日千帆历史档及具名 ERNIE | 受阻 | SDK/API 和 repo 切片不替文心当期研究档 |
| SRC-XIAOMI-MIMO | 7 日均不适用，指定 MiMo 公布线晚于当窗 | 不适用 | 不外推小米其他研究 |
| SRC-MINIMAX | 7 日当前中英文目录与具名旧层 | 受阻 | 更早旧域可定日技术原件，不从现站判零 |
| SRC-ARXIV | 7 日复用实际同期公告与主题；02-04、02-10 仍见旧榜，未挪候选日 | 已检查 | 有界榜单/题摘，不保证所有学科或非例行公开 |
| SRC-MISTRAL | 机构账 News 可见夹点，Release notes 实到 01-11，近窗公开接口条目是 01-16 与 02-26 | 已检查 | 限已索引 News 和接口账，不推其他制品零 |
| SRC-AI2 | 机构账 Research 82–117 及 2024 Papers 1–10/具名主题；OLMo 02-01 官卡窗外 | 已检查 | Papers 收录年不证公开日，OLMo 不移期也不从官卡回填制品 |
| SRC-BLACK-FOREST-LABS | 机构账 Research、Blog、sitemap 与 2024-08-01 启动 | 不适用 | 只限该公开发布线，不判断注册时间 |
| SRC-PHYSICAL-INTELLIGENCE | 机构账 Research 最旧可定 10-31 π₀ | 受阻 | 当期官方技术档或具名原件，不把末项当起点 |
| SRC-WORLD-LABS | 机构账 Research 最旧可定 12-02，News 外链另记 | 受阻 | 同期官方技术档；不拿个人演讲填机构档 |
| SRC-SSI | 机构账使命页和 Updates 09-04 与次年条目 | 受阻 | 只接当时可定日技术档或启动原件，不扩风险材料 |
| SRC-REFLECTION-AI | 机构账博客与 Newsroom 现有后期切片 | 受阻 | 未取得 2024 目录，投资方成立年不补技术发布 |
| SRC-AMI-LABS | Updates 报 2026-03-10 公开上线 | 不适用 | 仅该发布线 |
| SRC-THINKING-MACHINES | 机构账 Blog/News 最旧可见 2025 | 受阻 | 官方可定日起点或同期研究原件 |
| SRC-PRIME-INTELLECT | 机构账 2024 Blog 最早 04-23、共五条 | 受阻 | 一季度同源记录缺，不判没有 |
| SRC-SAKANA-AI | 机构账同一双语 Blog 长页夹窗，去掉日英重复 | 已检查 | 只限可见发布目录，不推官方其他渠道 |
| SRC-RECURSIVE | 机构账 2026 官方公开与早期技术原件 | 不适用 | 仅该公开发布线 |
| SRC-MIND-LAB | 机构账 Publications、Updates 和 2025-12-01 官方介绍 | 不适用 | 仅该公开研究线 |
| SRC-SAND-AI | 机构账 2025-04-21 技术卡及相关官仓 Releases | 受阻 | 缺 2024 本窗可定日目录或原件，不扫主线 |
| SRC-EVERMIND | 机构账 Blogs 最早 2025-11-18 技术卡 | 受阻 | 早期同源研究或具名原件，不拿同名项目补 |
| SRC-METR | 机构账 Research 的 2023-07-31 与 2024-02-29 夹界 | 已检查 | 限可见普通评价目录，不扩风险任务 |
| SRC-PYTORCH | Release A 恢复后 p1 为末页，本窗正式对象 0；v2.2.0 北京 01-31、v2.2.1 02-23；共享 PyPI 本窗无新 | 已检查 | 限公开 Release 对象与所查包，不推主线无变更 |
| SRC-MEGATRON-LM | Release A 恢复后 p1 为末页，本窗正式对象 0；core_v0.4.0/0.5.0 均窗外；共享 PyPI 本窗无新 | 已检查 | 结论来自逐事件表，不以版本间距替代 |
| SRC-DEEPSPEED | Release A 恢复后 p1/p2 至末页，本窗正式对象 0；0.13.1 北京 01-24、0.13.2 02-13；共享 PyPI 本窗无新 | 已检查 | 两版本均窗外，不移动发布时间或倒填机制 |
| SRC-VERL | Release A 恢复后 p1 至末页，本窗正式对象 0，最早 v0.1rc 北京 11-01；共享 PyPI 本窗无新 | 已检查 | 只限实际 Release 和包，不推早期开发 |
| SRC-VLLM | Release A 恢复后 p1/p2 至末页，本窗正式对象 0；0.3.0 北京 01-31、0.3.1 02-17；共享 PyPI 本窗无新 | 已检查 | 限公开 Release 对象与所查包，不推主线无变更 |
| SRC-SGLANG | Release A 恢复后 p1 至末页，本窗正式对象 0；v0.1.11/0.1.12 官发分别北京 02-03/02-11，所查 PyPI 同日夹窗 | 已检查 | Release 与包是不同的原始时钟，不迁候选 |
| SRC-TRITON-LANGUAGE | Release A 恢复后 p1 至末页，最早正式对象在 2025，本窗 0；共享 PyPI 本窗无新 | 已检查 | 仅正式 Release 与分发；裸 tag 的历史公开时钟未闭，不推裸 tag 零 |
| SRC-FLASHINFER | Release B 四页；v0.0.1 北京 02-01、v0.0.2 02-16；所查包本窗无新 | 已检查 | 只限 Release 与共享所列制品，旧官博重定向不造新事件 |
| SRC-NCCL | Release B 给出 2025 列表末点、旧档尝试与厂商版本页；共享 PyPI 本窗无新 | 受阻 | 旧 tag 受限，本周仍待可定日厂商原件；不拿 02-12 归档页眉代旧时间 |
| SRC-HF-TRANSFORMERS | Release B 三页，近邻 4.37.2 北京 01-30 与 4.38.0 02-21；共享 PyPI 同周无新 | 已检查 | 限 Release/包，不外推 PR |
| SRC-KSERVE | Release B `v0.12.0-rc1` 01-27 与稳定版 02-26；共享 PyPI 同周无新 | 已检查 | RC 与稳定日期分开，不推主线 |
| SRC-RAY | Release B 两页、[2.9.2 Release](https://github.com/ray-project/ray/releases/tag/ray-2.9.2)、PyPI 实录和[原件深入](_sources/EVIDENCE.md) | 已检查 | 同一版本一次计数；静态查阅非运行，Serve 只兼容子点 |
| SRC-MCP | Release B Spec 与两官方 SDK 分页，最早为 2024 秋；共享 PyPI 同周无新 | 已检查 | 限正式对象/包，不假设命名即发布时间 |
| SRC-LLAMA-CPP | [02-05](../../02/05/README.md#2-来源覆盖)、[02-09](../../02/09/README.md#2-来源覆盖)、[02-11](../../02/11/README.md#2-来源覆盖)的实际主线与具名 PR | 已检查 | 仅三次触发，沿用作者与独审所核合入和补丁 |
| SRC-OPENREVIEW | 复用 [02-06](../../02/06/README.md#5-缺口与下一步)、[02-07](../../02/07/README.md#5-缺口与下一步)、[02-08](../../02/08/README.md#5-缺口与下一步)、[02-09](../../02/09/README.md#5-缺口与下一步)、[02-10](../../02/10/README.md#2-来源覆盖) 的五次具名比对 | 受阻 | 一次旧稿边界已闭合，其余保持各自确版和公开日期停点；不重试验证，不扫会务目录 |
| 表外：[Zyphra](https://zyphra.webflow.io/blog) | [02-07 Daily §5](../../02/07/README.md#5-缺口与下一步)的新闻目录、厂商 PDF 和固定模型卡 | 受阻 | 新闻归第三方，待同期可定日的同版本技术全文 |

其余按需源没有本次具名触发，不做全站或全年兜底搜索。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ray Data 2.9.2：按分片判断 EOF](https://github.com/ray-project/ray/releases/tag/ray-2.9.2) | 2024-02-06 | 生产结束后，按请求 split 的缓冲是否读尽决定正常 EOF，不再等待其他 split；3+2+2=7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 Streaming](../../../../books/part-04-training-system/27-data.md#streaming-与随机性) TensorSocket 段后；已写入，[独立 POST 通过](_sources/EVIDENCE.md#书稿写入与-post-交接) |

## 4. 证据与知识整合

### [Ray Data 2.9.2：按分片判断 EOF](https://github.com/ray-project/ray/releases/tag/ray-2.9.2)

GitHub Release 与更早的 PyPI 首件均落北京时间 02-06，仍为一个版本事件。2.9.1 已按 split 取束，结束却要求整个输出队列为空。执行器已结束时，A 无剩余而 B 尚有束，旧谓词让 A 继续等；2.9.2 先转抛异常，再用 `_finished and not outqueue.has_next(output_split_idx)` 判断，A 可 EOF 而不动 B 的束。生产未结束、该分片暂时空仍继续等；无 split 的 `has_next` 仍看整体。新队列记录各 split 的束数，指定 split 的出队仍扫描同一 deque。上游具有具名回归，未运行，不推生产提前停、资源已释放、故障活性、训练 barrier 或净速度。Serve #42740 只确认 Starlette 配置形态和 FastAPI 依赖兼容，不另立家族或据此判断安全/生命周期。见[确版对读与 Ch27 差额](_sources/EVIDENCE.md)。

### 跨日复用

- [ZeroPP](../../02/08/README.md#4-证据与知识整合)已验收的 Ch38 对照关注 pipeline 运行中权重重用和通信代价；[Hydragen](../../02/09/README.md#4-证据与知识整合)已验收的 Ch45 对照则拆共享前缀与独立后缀的 attention 计算。两者的共享单位和减少工作的位置不同，不能由共享存储或共同分组推同样的运行收益。无第二次评分或写入。
- [Qwen1.5](../../02/05/README.md#4-证据与知识整合)和[llama.cpp Metal](../../02/11/README.md#4-证据与知识整合)复用原日版本、校准制品、对象池等实际边界：入库、表示分支和对象生命周期不是一个事件，也不从历史补丁推出独立运行结果。

## 5. 缺口与下一步

**本窗终态保留项：** [NCCL 旧确版](../_sources/RELEASES_B.md#nccl-旧档与受阻)八个具名正式 Release 对象在原公开 API 恢复后均返 404，仍待能绑定本窗确版的厂商原件与公开时钟；Triton 裸 tag 只在取得具名同版原件时重开。日级 OpenReview 各同核旧稿、Zyphra 版本及 Gemini 确版仍按对应 §5，不重开已验内容；机构缺口按[共享停点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)分别恢复。混元维持暂停，不用 Catchup。 对应同期原件、确版日期或授权齐备时才定点重开；不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者、非本周 Books 写入者）

结论：通过

02-05～02-11 的七份 Daily、各项通过回执、机构历史范围、A 组零正式对象及 Ray 两种实际时钟均已核。Ray 2.9.2 与旧版按四种可区分状态复核：异常优先，运行中暂空仍等，执行结束且本 split 无束才正常 EOF，无 split 仍看整体。已对 Ch27 实际新段、相邻的消费者条件和 Review notes 做独立 POST。Serve 兼容修补、Gemini 产品公告与技报时间边界、邻周 FlashInfer 只保原处置；未运行上游回归。
