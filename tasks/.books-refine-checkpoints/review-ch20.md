# Ch20 独立语义复核

本轮日期：2026-11-17。Owner：`MODEL-SAMPLING`。本次仅修改 `books/part-02-model/20-sampling.md` 与本记录；进入时章节已有 `MM`，未动 index、其他章节或共享状态文件。

## 实读范围与判断

已完整逐段实读本轮基线的机制正文、章节定位、自检与小结（原 1–919 行，`Review notes` 之前），不是按标题或关键词抽检。已读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 与 LEARNING_STATE 顶部本轮 Books 授权；未用历史审批状态替代本轮判断。定点读取 Ch19 收尾和 Ch21 开篇，确认 KV 复用不决定 token，采样提交后下一 Decode 才写该 token 的 KV，而 MoE 是回到层内容量组织，并非采样后的新阶段。

正文形成了可顺读的推理链：从 logits 与局部选择，经过温度/截断、处理顺序、随机数消费及停止闭环，走向轨迹控制、条件分布组合、多候选覆盖与选择，再到格式/合法性/条件分布/正确性的分责和执行边界。研究材料并非仅罗列增益：长度 value 区分条件均值与逆变换，steering 区分干预与验收，条件 logits 保留各自 KV，连续 embedding 区分单状态与多轨迹，候选树保留 multiplicity，临时评价分支隔离派生状态，selector 按题划分并检查题内排序，约束输出区分可达、预算完成与未来接受质量。相关原理、代价和反侧已在相应机制附近，不需要因段落密集而整段重写或删去旧分支。

本轮不是所有旧论文、版本、实现与 benchmark 的重新审计，亦不重启 Research。未新增论文事实或实验结论；新增内容仅展开章内现有概率操作的数学与边界。

## 必要窄修

1. 在首个固定 logits 例子后先定义词表概率与 token 熵的对象，说明同义措辞的分散和自信错误都使其不能直接充当答案正确率，为后文各类 confidence sensor 提供共同前置。
2. 修正 Top-k 的潜在实现误读：概率置 0 与 softmax 前 logits 屏蔽为负无穷不能混同；补上保留集合内的条件化公式及正质量条件，删空硬约束候选时须明确停止/回溯/拒绝。
3. 在 Power-SMC 邻接处展开局部温度与完整路径 power 的两个分母，解释 prefix-dependent normalizer 为什么需要路径权重修正，而不只留下“不等价”的结论；EOS、最大长度和支持须共用。

保存后已逐字读回上述完整改动段落及两侧，复读本章末尾交接。未改已有示例代码、研究段落、来源或 Review notes。

## 保全与限定检查

基线：`/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/20-sampling.md`，SHA-256 `7268d1a4af9c1006984208d766fb25e8b1b03abf549c4b33e91411309efb3ee9`；编辑前本章磁盘与其字节一致。

与此轮基线逐行定序检查：除上述 Top-k 单句准确化外，所有旧行仍按原序保留；全部 fenced code blocks、URL 序列与 `Review notes` 完整后缀字节一致。当前 1161 行，42 条围栏边界成对，12 个 Markdown 本地文件链接均可解析到存在文件。章节与本记录的限定 `git diff --check` 通过；未据此宣称全仓校验通过。

本轮终存章节 SHA-256：`86b216dff681ccbf2340782a160cc30b4b9a0fa011425dc10d848d13dd5fd508`。

保全边界：以上只证明相对于本轮可用快照的保留；首轮完整原稿已经缺失，不能以 index、当前字数/行数或本轮逐行检查宣称首轮全程无损。章节正文实读已完成，无未读机制正文停点；没有 stage、commit 或 push。
