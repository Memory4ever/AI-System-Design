# Ch24 独立语义复核 B（2026-11-17）

- Owner：`MULTIMODAL-GENERATIVE-PARADIGMS`。连续实读原行499–742（现499–748）：从「Diffusion 与 Flow Matching：用迭代更新组织生成状态」经 DDPM、CFM，到「从基线路径出发，分别改变退化、表示和计算主干」完整结束。不是全 Diffusion、全章或全书通过。
- 接口实读：本章直接前文482–498；Ch23实际正文收尾5021–5066及Ch25开篇1–90。章末 Review notes 未在本批通读，未把局部 notes 当终点。
- 逐段核对：DDPM 的加噪抽样→噪声MSE→反向核与有限步误差；CFM 的条件路径→均值velocity→数值积分；随后各退化、codec/像素、条件/重mask、主干、分层及联合输出分支的消费接口、限制、反侧与总成本。没有继承旧收据的通过结论。
- 最小修改仅新增三段：建立高斯噪声回归与 score 的符号/尺度关系；补 CFG 两读口、外推公式及权重约定；解释 NFE 与更新轮数、batch调用及墙钟的计量区别。保留全部原机制、公式、反侧、成本与来源条目，不改前缀 owner 或后续未读正文。
- 必要原件窄核：[DDPM v2 §3.2–3.4/Algorithms1–2](https://arxiv.org/html/2006.11239v2#S3.SS2)；[CFG v1 §2、§3.2/Algorithms1–2/Eq6](https://arxiv.org/html/2207.12598v1#S3.SS2)。只核新桥梁所需的高斯score、条件/空条件组合及采样接口，未全量重审已有研究论文，未做模型复现。
- 写前章快照：`/private/tmp/books-semantic-review-20261117-rNcFM5/ch24-before-b.md`；SHA256 `f187a2501f46e84c60ebd38e0b70db999b15bdebd5fa56301ca2fbaa9d485f2b`。共享本轮基线及durable归档仍保留；首轮完整原稿缺失，不能据本轮保全声称首轮无损。
- QA：全部新增段及前后内容已实际读回；移除这三段可逐字节还原写前整章；1291个source-family标记逐项相同，下一标题起整个后缀逐字节不变；限定章 `git diff --check` 通过。两高斯混合数值差分核 score 负号/尺度，最大误差 `1.481303968375869e-11`（只作公式自检，不当生成质量证据）。临时检查脚本初次因一元负号/幂语法失败，修正括号后实际通过。
- 完成时章SHA256：`ea97cb6759abfaf55a2e7ea8f7af9206d79269d7dc9a04408e59896f18ff9df0`（同章后续协作改动会改变整章SHA）。未动共享State、todo、plan或研究队列，未stage/commit/push。
- 下个未完成自然单元：现749行「### 反向核、训练权重与采样支持的局部改写」。仅预读其开头作边界检查，后续未授通过。
