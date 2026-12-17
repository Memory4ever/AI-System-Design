# 2023-12-15 CogVLM 与 SViT 独立末轮复核

非日报作者主对话。仅核本窗 2023-12-14 BJT [具名发现](TERMINAL_ADMISSION.md)，不签 §6，不复查已处置的四项 New 或其它日期。

- **CogVLM #185，代表排除。** 复取 [绑定 GH Archive 开启态 head 的补丁](https://github.com/zai-org/CogVLM/compare/4d53d99aa3bfdb8d6c4f7ee7138ecffe3b17de88...76b44c7a2e6c12a15d1a525a1e7cffe200447142.patch)，实为 `composite_demo` 六个新文件，组织交互、会话历史、图文客户端和流式回复；实现存在前台生成语句先行，不能宣称一次后台调用、非阻塞效果或生产吞吐。[当前 PR API](https://api.github.com/repos/zai-org/CogVLM/pulls/185)的 `created_at 12-14T15:11:52Z` 是建立，实际公共事件是原件 `15:11:54Z`；API 的 `merged_at 12-15T01:54:17Z` 已超 BJT 来源窗，且最终 head 为 `4b99e198…`，不把它盖回开启态。未执行代码，不存在独立模型接口、资源约束或生产评价的准入贡献。
- **R492 SViT v2→v3，重要修订，只报告 Ch23。** [v2 §3.3/T2,T5/附录 C](https://arxiv.org/html/2306.07050v2)已有逐层选择、保存暂时不算的状态和再次选中；v2 Fig.5(b) **已经**有重激活样例，不能称为 v3 新增；v2 Fig.7 是逐层注意图。[v3 §4.3/Fig.7](https://arxiv.org/html/2306.07050v3)新增 SViT-S/ViT-Adapter 的实际比例扫描，默认 0.7 改为 0.5/0.6/0.8/0.9；尽管正文叫 pruning rate，§3.3 的定义是保留率目标，低参数删得更多，0.6→末三层 0.216、0.5→0.125，均有明显 AP 回落。受测是 COCO 检测/实例分割，不能混进另有较大 batch 的 ImageNet 分类实验；v2/v3 T5 均为单 A100、batch 1，FPS 按 backbone/整网分列。选择、gather/scatter 与状态保留分开记账，无支持通用加速、LLM token 或无损，不增加 Ch23 段。不重复评分，不取后来 WACV 作为公开日。
