# 2611.17605v1 — standard necessary / NC proposal

Choosing Quantized Code LLMs by File Size and Energy per Solved Task，exact https://arxiv.org/html/2611.17605v1 / RAW_html_17605.gz，Mon16本日公开。2+1+2=5标准，新增贡献是质量分母/列出文件容量与有效能耗的具体交叉反例及anchor交替repeat，非“Mac跑量化”业务示范。

实际§III与§VI完整、IV主table/IV-A–C必要，TIII部分anchor行首次截断但正文IVC完整恢复同数，不冒全guideRules或原ref31已读。Qwen2.5CoderInstruct .5/1.5/3/7B的24实际registrydigest files、7B无fp16，只q8最高；每file单session/benchmark，Ollama.32.6/llamacppMetal/M2Air16GB/macOS26.5/AC、T0fixedseed repeatpenalty1.1/64/context2048/maxnew768。542Python EvalPlus HE164+MBPP378、一sample经sanitize/base+plus，串行复核全fails与3%passes，未复核全pass不叫真实程序正确率。

mainfileorder固定与时间/热状态绑定，其他apps开；macmon IOReport非外部表，CPU/GPU/memrail仅system28–53%，idle.509W减去/1s采样与system gapweight三idle口径分开。energy/solve=全部pool marginalJ/总solves，不是只成功请求平均J，不把per-token前沿代有效结果成本。within-session taskbootstrap100k不是between-sessionCI；系统display main开repeat关不跨拼。冷却gate≤45°C不证明全run无热压，全部10validblocks均Heavy90–97%且preflag；没有unflaggedsubset，不签无热影响。

anchor3Bq4KM366vs7Bq2K363，48/45互有独赢、McNemar.836只是未检测差异；后看数据选3point非劣margin/40%energyheadline且未adjustCI，不称预先等价证明。anchor90CI[-2.40,+3.51]只本posthoc非劣，equivalence未成。mainrailratio2.03 withinCI[1.91,2.17]，5交替pair HE-only/geomean1.925[1.718,2.157]，不是全542多日repeat；pair1后台作业保primary，去除posthoc2.005不替。speed/wall约2倍只同anchorsessions，不普遍7B比3B慢。

q4KM1.5与7B NI多重scorep=.051/bootstraptail.041依方法，非全simultaneousclear；更多BPW未必省每solve费用。3Bq3KM只7solve为实际file保统计、importancequant部分恢复是ref31既有支持本稿未独核机制，不授tag普遍坏。预算listedGB非memoryheadroom、24/60recipes未含14B等，frontier点估计/多数差额unreplicated，不能套新runtime/hardware采购。Ref31共享correctness原运行不取消这篇新energy分析，但不将旧正确性关系冒本日新机制。

Books拟NC：`PLATFORM-COST` Ch70作者完整读26–38能量-v资源时间/价格，143–154全部attempt/cache/最终有效结果与同target成本分母，447–462区间/TCO及质量SLO有效结果论证；本篇可采用选择是质量/分母/口径/同会话核而非较低token单价，现有具体链已承载。不把M2固定filepicks、3point或40%阈值写永久规则，未写Books，待same sole实际核。未核代码/硬件复现。
