# 2023-03-28 Daily：ChatGLM-6B #241 独立准入

复核者：非本日报及书稿作者。只核北京时间 2023-03-27 的普通推理配置。结论：**准入，同家族实质公开修订、不重复评分**；不代后续作者证据、Books 或 §6。

- [GH Archive 13Z](https://data.gharchive.org/2023-03-27-13.json.gz) `28002314687` 实为公开 `THUDM/ChatGLM-6B`、PR `241`、`reopened`、`13:30:15Z`、head `6a5267a`；用 reopened 绑定当时可见代码，不把 reopen 自身当技术增量。[14Z](https://data.gharchive.org/2023-03-27-14.json.gz) 两个公开 `PushEvent` `28003876556` / `28004154033` 属 `Cherrysaber/ChatGLM-6B` 的 `dev-multi-gpus`，分别在 `14:13:02Z` / `14:20:50Z`，实际 `before → head` 是 `6a5267a → c31d9c0 → c313af0`。三件均在北京 03-27。凡旧版、PR 分支和默认分支应分开；不拿 Git 作者时钟作公开时刻，也不说已正式合并或发布。
- 相对[前一窗已验收的 `8101d75`](../../27/README.md#4-证据与知识整合)，[实际补丁](https://github.com/zai-org/ChatGLM-6B/pull/241.patch) 6/8 将自动映射的 embedding、最终 norm、输出 head 共同放设备 0，首卡分配计数从 1 改 2；旧稿后两项在末卡，层映射和再物化机制并非本窗新增。7/8 只局部延后依赖导入，不单列贡献。8/8 的[`c313af0` 代码](https://github.com/zai-org/ChatGLM-6B/blob/c313af0639b9d1c27a8d5e65f73b6ed683e63ee3/utils.py)让 `load_model_on_gpus` 只在 `device_map is None` 时构造默认图；自定义图没有被该函数强制满足默认共置，调用者需验自己的配置。不能据注释保证 Linux/Windows 的设备解析或兼容，也不能推性能、显存或张量并行收益。
- 6/8 中 `ValueError` 分支原有的制品重切分之后，只有第二次 dispatch 成功且传入 tokenizer 才把 tokenizer 另存；直接成功路径不触发这步，保存也可能自行失败。不把 `ValueError` 一律归为缺索引，不宣称自动恢复任何 checkpoint。只采静态可证的放置、配置覆盖及回退制品增量；不运行远端代码或做复现，不强制新增 Books。
