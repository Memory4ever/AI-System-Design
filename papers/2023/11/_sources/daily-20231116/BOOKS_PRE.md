# 2023-11-16：Ch66 IFEval 写前记录

- 主对话独立核过 IFEval v1 §2.2/§3 与 Table 3 后授权：只在 [Ch66 的合法完成/输出合规/授权段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签) 首段后插一小段。先通知再落实，不改 Ch23、Ch28 或 Ch66 其他位置；独立 POST 与日报 §6 由主对话负责。
- 唯一 owner：`PLATFORM-EVALUATION-SYSTEM`。对读既有 Ch66 段和相邻 Ch65、Ch67：原章已要求生产 strict 不能由 loose 代替、真实结果与授权分责，同一批原答要冻结；本段只把规则严格度与两个聚合分母在同一个自造例上交叉，不复述论文榜单，不把 evaluator 变成监控或 authorizer。
- [原始 IFEval v1](https://arxiv.org/html/2311.07911v1)：§2.2 的 loose 忽略部分首尾行/格式，Table 3 有 strict/loose × instruction/prompt 四格。拟用两个要求、一个原回答：严格逐项 1/2、逐题 0/1；去末行的宽松计算逐项 2/2、逐题 1/1。这个自造词数例只示范归一化可掩错误，不当原始实验样例，不赋实际接口放行或执行授权。
- 写前 Ch66 的 Git blob（HEAD / index / worktree）依次 `72d2f5fe12a0ad7cde36bea5144c8cd3480afb89`、`dd276b15617e5f321e21275b32a13734d635ed53`、`9f3ec2a5d6c25ed9202833acaa49969e2d111bf3`。已存在的暂存 hunk 在目标段前，未暂存 hunk 在原 index 293、484、2818、3298、4257 行附近；目标首段后无重叠差异。无需调整或复暂存任何已有改动。
