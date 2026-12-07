# Ch24 第二轮独立语义复核 K

- Owner：`MULTIMODAL-GENERATIVE-PARADIGMS`。
- 本轮只写 Ch24 与本 receipt；共享 todo/state/plan 归 root。未 stage、commit、push，未启动 Research 或子 agent。
- 已完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 与 LEARNING_STATE 顶部 Books 授权；未读取 todo、作者记录、其他 review 结论或本章尾部 Review notes。使用 using-agent-skills 的最小范围与实际验证原则；不把文章审阅伪装成代码运行验收。

## 实读范围与停点

以本轮修改前快照行号计，连续完整实读 **3970–4122**：`一个统一的成本模型` 整节及其四个子节，再读完整 `文本、图像和视频为何不能共享一套性能结论`（含关联记忆子节）。共两个自然大节，原区间 33,318 UTF-8 bytes（按不含末尾换行的行拼接计）；不是标题抽样或仅看 diff。

必要前接只读 3940–3969；邻章接缝为 Ch23 5044–5074 收尾正文、Ch25 1–90 开篇正文。另看 Ch24 原 4123–4128 的 mismatch 导言/下一子标题用于确认接缝，未据此验收该大节。

**下一完整复核从当前 4127 的 `## Training / Inference mismatch` 开始**（修改前 4123）。其 `生成目标怎样反过来塑造表示与解码器` 当前 4131；后续机制尚未在本轮连续审读。3970 以前只作上述局部接缝，不授本章或全书通过。

## 独立发现与最小修补

1. 原总时延公式直接写阶段时间之和，却未声明无重叠串行前提，紧接着又讨论跨 chunk 流水。这会混淆设备时间累计与请求墙钟延迟。限定加式为串行基线，并补出流水时的依赖关键路径、最慢阶段吞吐及费用仍分账的关系。原公式、所有指标和后续并行分支保留。
2. Pixel diffusion decoder 后连续出现原生 pixel generator 和跨空间读出分支，缺少接口边界桥梁，读者可能把整套 generator 当 decoder 直接替件，或把像素输出误当像素状态。只补一段区分 latent→pixel 解码、pixel-state 生成与后文 latent-path 像素读出，并对齐其完整成本终点。各原机制及其成立条件、反证、回退均保留。

其余已读部分没有发现需要改写的具体因果/前提错误：跨位置进展与单步活跃计算分轴，训练复用保留输入覆盖边界，decoder 质量与生成主干分别验收，模态性能不能互证，关联记忆的正反路径保持条件分支。未由这些局部判断推定未读部分正确。

两处补充是已有正文的执行语义与模块边界澄清，未修改来源特有机制、定理、实验数值或研究结论，未为其扩展新事实检索。

## 保存、实际读回与保全证据

- 修改前全章快照：`/private/tmp/books-ch24-k-yQv6jP/24-before.md`；2,320,845 bytes；SHA256 `5542721ae83ae7ce84dce3e2bd7ad045246cce0590dbedb8e79afb6ad445c961`。
- 保存后全章（含下述代词更正）：2,321,887 bytes；SHA256 `20d61ce7791a0900e53ce232938ca2b448dc0dfd7a49ceecfe700963a27daa38`。
- 实际读取修改后 3968–4001、4060–4104，再复读最终版 4062–4079；两次读取本轮快照→实盘的双侧 `diff -u`，最终仅一处引导句限定与两段新增。`diff` exit 1 为存在已显示差异，不是校验失败。
- 从实盘移除两段新增并还原唯一引导句，得到与本轮快照**逐字节一致**结果；不存在其他正文删除、改写或连带变动。
- 全章 HTML comment marker 1,407→1,407，完整序列一致；URL 1,796→1,796，完整序列一致。不是只用总字节或计数宣称语义无损。
- `git diff --check -- books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md` 已 exit 0；本 receipt 另作保存后读回/限定检查。既有 index 与其他工作树修改未触碰。

该证据只证明**本轮快照到本轮补丁**的范围保全，不替代更早轮次基线，也不授整章通过。

## root 指出后的单句更正

root 实际读 diff 后指出，新桥段中“前者/后者”的近邻先行词可能反指，令成本归属产生歧义。获 root 单句 ownership 授权后，仅将这对代词改为明确的“latent-plus-decoder 路径须计上游生成加解码；pixel-state 生成路径须计完整像素采样”。保存后实际读回当前 4067–4075，并更新上方最终字节数与 SHA。未改变其他正文、停点或共享文件；本轮快照的完整恢复、marker/URL 序列和限定 diffcheck 重新核验。
