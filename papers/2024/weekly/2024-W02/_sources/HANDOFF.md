# W02 作者与独立复核交接

作者阶段完成，只写 `papers/2024/weekly/2024-W02/`，现释放 W02 README 与独立回执的写入位置给主线指定的非作者；此后作者不并写。日级已经验收，不返工，不迁候选日期；2024-W06 为后续独立作者任务。本文件不是独立签字。

| 复核对象 | 真实到达层 | 复核者定点入口 |
| --- | --- | --- |
| 周窗、来源与 7 个日级验收 | 逐份核路径、标题、单日窗口及 §6，加入共享制度化周频覆盖；来源缺口与未触发按实际止点 | [README §2](../README.md#2-来源覆盖)、[逐日证据路由](FIRST_PASS.md#七份日报的复用依据)、[机构覆盖实收](../../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[GitHub A](../../_sources/RELEASES_A.md#1-月先行核查) / [B](../../_sources/RELEASES_B.md#1-月交接)、[PyPI](../../_sources/PYPI.md#2024-w02) |
| Triton 2.2.0 | 首批独立准入通过；作者对读同 ABI 两轮 SHA 和静态代码，发现 2.1.0 已有 CUDA/Torch 解释器；3 项分数与“CPU 层部署前提改变”保持，命题已收窄 | [原件及反侧](EVIDENCE.md)，优先核旧 `jit(interpret=True)`、CUDA 指针/shuffle 顺序、新 CPU 顺序网格与不支持操作；[Ch49 当前对照](EVIDENCE.md#books-判断)不改 Books，不需假 POST |
| Mistral 严格校验 | 已经独立准入，作者对读 01-11 两条官档及兼容性差额；`safe_prompt` 文档例不另列，不补 HTTP/SDK 或机制 | [确件与 Ch62 对照](EVIDENCE.md#mistral-01-11-严格-api-参数校验) |
| Mixtral v1 | 已经独立准入，作者实核北京 01-09 New #443、正文 §5 的层/分母与均匀参考，旧模型/权重不重报 | [确件与 Ch21/54 对照](EVIDENCE.md#mixtral-v1-路由分析) |
| Books 和 §6 | `纳入本次`；3 个已有覆盖、0 处书稿实写，作者未签 §6 | 独立确认每件实际 Books 依据、外部保留、日期和精确材料，逐项足够后签完整周；没有虚构写后验收 |

后续复核可用 `python3 -B scripts/validate_research.py --report papers/2024/weekly/2024-W02/README.md` 检核结构，机器通过不替代语义。所有本周新增文档未 stage、commit 或 push。
