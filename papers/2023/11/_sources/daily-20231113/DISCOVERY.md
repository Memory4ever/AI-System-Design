# 2023-11-13 Daily：当窗发现

北京时间 2023-11-12，UTC `[2023-11-11T16:00:00Z, 2023-11-12T16:00:00Z)`。2026-12-11T10:46:48+08:00 检查。

## arXiv 及窗外线索

- [同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 给出美东周五、周六无常规 New/Cross/Replace，前一批 11-09 20:00 EST 对应 11-10 09:00 BJT，下一批 11-12 20:00 EST 对应 11-13 09:00 BJT。本窗未夹入常规公告；同期 11 月假日列 11-23。
- [Availability 定点请求](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20231112120000) 返回 [本窗 12:02:48Z 原榜](https://web.archive.org/web/20231112120248id_/https://arxiv.org/list/cs/new)，回放 HTTP 200、1,003,958 字节，SHA256 `cdc23ab15f1456297050002139fef280e31ca64cd3e6bf535b99d4fc29dc55ee`；读到页首、New/Cross/Replace 三栏均 Fri, 10 Nov 23、末尾 1–512 及闭合 HTML。覆盖结论限于 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 共同例行公告入口。主题：基础模型/注意力、训练/SFT/量化/运行时、工具和检索、多模态与扩散。不存在目标日常规批次，因此不逐项初筛旧的 512 条。
- 以 `November 12 2023` 联合 `large language model / GPU inference / diffusion / transformer` 补检，发现 [LCM-LoRA](https://arxiv.org/abs/2311.05556) 线索；回到本窗快照的旧榜 #251、[作者仓](https://github.com/luosiallen/latent-consistency-model) 的 11-10 和[联合公告原件](https://huggingface.co/blog/lcm_lora) 的 11-09，均不支持在 11-12 首发。不使用视频报道或当前制品更新日挪归属，不据此排除独立制品事件。

## 每日机构入口

- 官方域日期/主题补检：OpenAI、Anthropic、DeepMind、Google Research、FAIR 联查 `"November 12, 2023" LLM transformer training inference agent research launch`；另对 Qwen/DeepSeek/ChatGLM/Kimi/MiniMax/Seed 以两种日期拼法和 model/release 定位。搜索结果主要窗外，不能替代同期目录。
- [Google Research 11 月 Blog](https://research.google/blog/2023/11/) 的有日期卡片在 11-10 域外健康研究与 11-14 [长视频多模态](https://research.google/blog/scaling-multimodal-understanding-to-long-videos/) 之间没有本窗条目。这一层检查完成；不替代 Google Research Publications 与 DeepMind 论文的同期发布切片。
- [Qwen](https://github.com/QwenLM/Qwen)、[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)、[ChatGLM3](https://github.com/zai-org/ChatGLM3)、[ERNIE](https://github.com/PaddlePaddle/ERNIE) 的默认支 API 各查 `commits?since=2023-11-11T16:00:00Z&until=2023-11-12T15:59:59Z&per_page=100`，均返回公开 API 限流提示，不能记为零。需同窗可访问提交/发版索引；不了解的普通提交不自动入选。
- [Seed 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 再查，本次 `total=12`、`has_more=false`、11 个返回项携时间字段，邻界 10-20 和 11-18 BJT。只验证现行特定目录结果，计数差额、历史完整性不能补成零。
- [Kimi Blog](https://platform.kimi.com/blog) 和 [MiniMax Blog](https://www.minimax.io/blog) 只有现行入口及主题检索，未恢复早期发布目录。[小米官方里程碑](https://www.mi.com/global/about/) 把 MiMo 的发布列在 2025 年，故此源历史不适用。腾讯混元保持暂停，未请求。
- 独立复核补回 [OpenAI Research 同窗 12:10:20Z 目录](https://web.archive.org/web/20231112121020id_/https://openai.com/research)（作者重取 HTTP 200、325,621 字节）：HTML 可见 21 个不同的 `/research/` slug（包括 overview），证明同期目录可见。复核者实取 [08:45:32Z payload](https://web.archive.org/web/20231112084532id_/https://openai.com/research/_payload.js)，199,791 字节、SHA256 `b1336f9689e5684afc8ae6236d335a75e3e97598ac881973603ddfea7d6afc04`，只静态读取 20 个 `publicationDateFormatted`，最新 2023-10-03，未见本窗日期。不把 20 条模板返回扩为完整发布频道或逐篇首次公开证明；只在取得另一个具体频道的同期切片、带日期原文或可界定公开的对比快照时重开受影响条目。

## 实际触发：SC23

- [SC23 官方日程](https://sc23.conference-program.com/) 的当地 11-12 周日上午，检查前 09:00 MST 的题目、在第一批 09:00 workshop 停止。用 America/Denver 复算：08:30 MST 是 BJT 23:30，09:00 MST 是次日 00:00；只有前半小时落本窗。原日程中 08:00 学生 HPC 基础课程和 08:30 各类通用编程/性能教程不是新发布信号。
- [高性能 ML/DL 训练推理教程](https://sc23.conference-program.com/presentation/?id=tut132&sess=sess219) 和 [科学计算加速器教程](https://sc23.conference-program.com/presentation/?id=tut139&sess=sess212) 的完整介绍分别交代已知训练并行/通信技术及已有加速器软硬件栈，未指明首 30 分钟有新机制 / 重要修订或首次发布原稿。仅保排期、教程范围和代表性排除，不把日程当实际演讲内容或论文日期。同日日程的 GPU/CPU Roofline 教程也是已有方法训练，没有具名的新模型系统发布。
- 若取得教程的分段讲义、发布公告或存档原件，且能绑定 BJT 11-12 23:30 至午夜前首次公开的训练/推理机制，才定点重开；不扫描 09:00 以后或该会议全届。

**恢复点：** 独立核时钟、原榜是否完整、LCM-LoRA 窗外排除、SC23 窗末排期及机构范围/限制；新取到同窗官方发布目录、精确版本或有历史公开时序的制品只恢复对应行。不签 §6。
