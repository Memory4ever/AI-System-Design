# 05-30 第三批七项独立确版复核

主协调，非作者。北京 05-29 窗，接受当前 §3/4 的下列七个 v1 和只报告边界，不代版本补核与整日覆盖。

- [#147 修正 kNN-MT](https://arxiv.org/pdf/2305.16599v1#page=6) Table 1 News→IT BLEU 45.99/46.57、COMET .524/.526；另训练域模型并做配对、重建存储键，在线查询没另跑修正器不等全程无需新模型或成本。
- [#305 Manifold Adam](https://arxiv.org/pdf/2305.16901v1#page=12) §§3–5 在共同坐标积累 Adam 统计、映回受约束矩阵并回缩，不等无约束优化结束再投影。Figs.1–4 给定不同位置/批与各自控制，epoch/loss 不是花费时间相同。
- [#340 Shortcut Sampling](https://arxiv.org/pdf/2305.16965v1#page=7) Table 1 的普通 CelebA ×4，30 NFE DDRM/SSD 的 FID 46.72/36.77 对 100 NFE DDNM 35.13；反演也计 NFE，投影/缓存和其它开销不免，不拿它证明无损或整链提速。
- [#362 LAMOC](https://arxiv.org/pdf/2305.17006v1#page=8) Table 2 FLAN-T5-XXL OK-VQA 38.48/39.72 与 base 20.42/19.72，不是所有模型均赢。先训练/选择描述再评反馈，词被消费到答对不证像素或描述无误。
- [#377 Decoder-only 构造](https://arxiv.org/pdf/2305.17026v1#page=8) 只采明示模型维度、位置/编码和增长序列条件下的形式构造，不推容量下界、上限、可训练性或有限精度部署；不延伸到任何密码学问题。
- [#19 Prompt Evolution](https://arxiv.org/pdf/2305.16347v1#page=3) Fig.2 对出图预算相同的搜索路径，分类器既作为选择反馈又确定 hypervolume。独立人评与相等总资源未证，保仅报告的代理选择差额。
- [#145 PET 搜索](https://arxiv.org/pdf/2305.16597v1#page=3) Table 1 同 25k S-/U-BitFit 的 GLUE dev 74.3/84.6，Table 2 另扫预算。结构选择、搜索、保存索引和真实运行代价不能由同可训参数消去，暂无跨配置设计保证。
