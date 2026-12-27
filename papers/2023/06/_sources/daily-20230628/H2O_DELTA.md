# H2O #180：先公开制品与论文增量

作者对照，响应[首批独立准入](FIRST_BATCH_REVIEW.md)；不是新的独立回执。06-27 的 arXiv New 榜位不变。06-21 的制品不是本窗事件，本日不改写该日期文件。

## 06-21 已公开的内容

- 重新流式读取 [GH Archive 06-21 09 UTC](https://data.gharchive.org/2023-06-21-9.json.gz)，解压并精确匹配项目、分支和 head：`id=29902542629`、`type=PushEvent`、`public=true`、`repo=FMInference/H2O`、`created_at=2023-06-21T09:44:52Z`、`ref=refs/heads/main`、`head=1182ffdc0224b5d9a872f9af2ce9606c521b4b00`。这是已证公开上界（北京时间 06-21 17:44:52），不是 Git commit 的作者时间，也不声称更早不可能。
- 实取[确版 README](https://raw.githubusercontent.com/FMInference/H2O/1182ffdc0224b5d9a872f9af2ce9606c521b4b00/README.md)及同 head 的 [codeload 树](https://codeload.github.com/FMInference/H2O/tar.gz/1182ffdc0224b5d9a872f9af2ce9606c521b4b00)。README 已披露 recent + heavy budget、动态次模理论方向、OPT/LLaMA/GPT-NeoX 与 29×/29×/3×、同 batch 的 1.9× headline。[OPT 评测实现](https://github.com/FMInference/H2O/blob/1182ffdc0224b5d9a872f9af2ce9606c521b4b00/h2o_hf/utils_lm_eval/modify_opt.py#L23-L55)有累计注意力、top-k 和记忆 mask 更新；[同版评测 README](https://github.com/FMInference/H2O/blob/1182ffdc0224b5d9a872f9af2ce9606c521b4b00/h2o_hf/README.md)已有 lm-eval 5-shot、全 cache、20% Local、10%+10% 的配方及 HELM 入口。不能把已有实现或实验方法本身当 06-27 增量。
- 核两份已公开日志对论文表格：[A100 80GB、OPT-6.7B、batch 24、2048+2048](https://github.com/FMInference/H2O/blob/1182ffdc0224b5d9a872f9af2ce9606c521b4b00/h2o_flexgen/benchmark/h2o/a100_80/fo-6.7b-gbs24-ngbs1-prompt2048-gen2048-percent-100-0-100-0-100-0-gpu-cache.log)的两组 total throughput 是 494.103 与 918.893 token/s、latency 99.477 与 53.490 s，四值按表精度对应 [v1 Table 3](https://arxiv.org/html/2306.14048v1#S5.T3)，日志为 `projected: False`。[T4、OPT-30B、512+512、batch 52×8、CPU offload](https://github.com/FMInference/H2O/blob/1182ffdc0224b5d9a872f9af2ce9606c521b4b00/h2o_flexgen/benchmark/h2o/t4/fo-30b-gbs52-ngbs8-prompt512-gen512-percent-0-100-0-100-0-100-cpu-cache.log)给 18.825 token/s、`projected: True`，对应 [Table 2](https://arxiv.org/html/2306.14048v1#S5.T2) 的 18.83。这里核的是日志重合及口径，不复跑。T4 表跨方案有效 batch 及 offload 不同、输入为合成长短控制，不能把最大倍率归于缓存算法或当 SLA。

## 仅论文的可能贡献

- **固定预算质量对照。** 按[分项独核](TAIL_GENERATION_INDEPENDENT.md)，本日窄切片锚定 [v1 §5.3 p.9 Table 4](https://arxiv.org/pdf/2306.14048v1#page=9)：OPT-30B、5-shot COPA，20% KV 位置预算的 Local/H2O 分别是 48/84，85 是不删减的 Full，只作不同预算参照。这组数在 §5.1 Table 1 也重复出现，不当作第二份独立实验；fixed 和 Winogrande 是 Table 1 的其他行，不混入 Table 4 切片。只判断同预算「选谁」的数值可否作为论文新增，不推真实物理内存缩至 20%、无损、普遍等价或新吞吐；该表未单列重复运行、置信区间或精度。所查 06-21 树已有同任务配方和吞吐日志，未在该树找到这组质量结果；不声称此前任何渠道都未公开。
- **理论的条件而非口号。** [v1 §4.2 和附录 D.14](https://arxiv.org/html/2306.14048v1#A4.SS14)给出有限 cache 的 Theorem D.32，而非仅说「有理论」；其基准是 D.27 中受预算与每步加入限制的目标最优，假设包括代理误差、目标随步骤变化的条件和单调性，目标量是集合分数，不是 logits、生成质量或端到端时延。D.28 的相邻最优值下界方向与 D.29/D.30 写的归纳条件方向不同，不能把标作 “mild” 当作对真实生成已证，也不在日报自行修证明。保留论文明确条件和不采用边界；所查 06-21 树没有相应详细正文或证明。
- **作者建议，待补充准入。** H2O 不按机制或 headline 首发收录。若独立确认论文的同预算质量对照为本窗新披露，建议仅按该结果作为新增论文证据：它能改变「同样缓存位置数只要保近期即可」这一设计判断；理论只作为边界，不作证明采用。未获该窄增量准入前不入候选表、不写 Books。
