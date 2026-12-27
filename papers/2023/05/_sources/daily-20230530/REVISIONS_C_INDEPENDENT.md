# 05-30：另八对精确版本独立确认

主协调、非日报作者。以北京 05-29 实际公告替换栏和各精确版本识别；不另开全榜或不相关附件。以下与 [作者八对](REVISIONS_C_AUTHOR.md)和日报当前稿一致。

- #507 [MJP v2](https://arxiv.org/pdf/2205.12551v2)→[v3](https://arxiv.org/pdf/2205.12551v3)：仅普通 ImageNet-C 分类，Table 2 的 mCE 54.6/40.78 已相同，不重计，未展开其它梯度安全材料。
- #542 [Specificity v1](https://arxiv.org/pdf/2210.05159v1)→[v2](https://arxiv.org/pdf/2210.05159v2)：Freq 66.93、Human 97.05 对照在前表即有，改标签和讨论不是新的有限事实读出实验，不重计。
- #590 [NPPrompt v1](https://arxiv.org/pdf/2212.06950v1)→[v2](https://arxiv.org/pdf/2212.06950v2#page=9)：新 Table 7 中 NPPrompt-RoBERTa-large 34.2 与 GPT-J direct/CoT 20.9/36.6 条件不齐，不重计旧邻域提示、只收目标格式新的局部对照。
- #597 [量词 v1](https://arxiv.org/pdf/2212.08700v1)→[v2](https://arxiv.org/pdf/2212.08700v2#page=5)：增加句号 surprisal 与 Fig.2，原词位不重计；模型位置的非单调回升限当前 task/各家族，不因形状相似即宣称规律。只报告重要修订。
- #693 [CoScript v4](https://arxiv.org/pdf/2305.05252v4)→[v5](https://arxiv.org/pdf/2305.05252v5)：普通有限约束的同一 3B T5 56% 及表中增加检索已在前版，附录和贡献说明变化非新可比实验。只读普通部分，不纳入。
- #696 [X-InSTA v1](https://arxiv.org/pdf/2305.05940v1)→[v2](https://arxiv.org/pdf/2305.05940v2)：App.B Table 8 的随机提示底座选型确实新增，德/法 .711/.682 和 .382/.412 反侧，不能归于跨语言对齐；不是新提示机制的独立证据，不重计。
- #708 [X-IQE v1](https://arxiv.org/pdf/2305.10843v1)→[v2](https://arxiv.org/pdf/2305.10843v2)：同普通 COCO Caption/DrawBench、同打分模型和拆分方法，文字/作者改动不重计，不从其结果泛化语义安全。
- #738 [Captioning ICL v1](https://arxiv.org/pdf/2305.14800v1)→[v2](https://arxiv.org/pdf/2305.14800v2)：Table 2 与同组 prompt/样例选择的普通图像 caption 结果未加新对照，放回早稿证据，不重计。

结论：通过上述两项重要修订及六项有界处置。其他五对的独查另见 [TAIL](REVISIONS_TAIL_INDEPENDENT.md)。
