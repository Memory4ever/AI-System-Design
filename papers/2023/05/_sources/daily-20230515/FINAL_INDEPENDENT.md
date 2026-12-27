# 2023-05-15：整日独立复核

复核者：主协调，非本日报作者。结论：通过限定来源覆盖、INT4-QE 文档同步排除及无 Books 写入处置。

- 实读[原始 arXiv 档 01:21:56Z](https://web.archive.org/web/20230514012156id_/https://arxiv.org/list/cs/new)：三栏日期 Fri 12 May，504 个有序主 ID 与前窗可见旧榜一致，SHA-256 `345a2de53a9f539d295c7b67f8d2528ef3b61066b39863f99e718d8b61f33e2f`。结合有效历史日程与日注册零记录，不重复筛选周五榜或同时宣称没有特别发布。
- 实解压 [Meta 实体 00:47:06Z](https://web.archive.org/web/20230514004706id_/https://ai.facebook.com/research/)，可见 Curated publications（含 LLaMA 与 NLLB），不是按发表日排序的完整 FAIR 研究档，不能据此断言全日无其他条目。独立复算 Atom 与官方 RSS 本窗为零、Seed 现行四组 11/0/0/0 无落窗，以及通义模型 04-11 产品公告仅用于判断来源年代。没有从非官方论坛用户帖子推出研究首次公开。
- 核 [智谱 PR #1015](https://github.com/zai-org/ChatGLM-6B/pull/1015)确在 05-14 07:54:22Z 合入，确版只对旧 README 条目增“已停止维护”。[HF 更早作者卡](https://huggingface.co/zai-org/chatglm-6b-int4-qe/blob/3946e1ba23fd9663e6bc7415b2f07f8122823a46/README.md)已逐字标定同一个 QE 制品并指向非 QE INT4；原 [HF commit 历史](https://huggingface.co/api/models/zai-org/chatglm-6b-int4-qe/commits/main)和 [catalog 状态](https://huggingface.co/api/models/zai-org/chatglm-6b-int4-qe)最晚修改 04-14。不可从提交时间断言确切首公开时刻；但本窗原 PR 未提供新维护期限、兼容性变更、停用接口或撤回权重。不把文档同步当成新技术事件，不泛化至其他量化制品。
- 复核 §5 剩余原件外部保留、暂停隔离及已证排除；没有未处理候选或 Books 写入。
