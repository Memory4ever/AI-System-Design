# W44 新增来源、筛选与停止范围

本周窗口：Oct25～31 BJT；实际检查Nov05 BJT，未扩研究窗口。16个机构入口和13个GitHub releases API初次响应均HTTP200；原件在本目录。curl不代正文阅读，核心实际阅读范围及独立校准见ADMISSION/REVIEW。没有重扫每日组。

GitHub入口统一为`https://api.github.com/repos/<repo>/releases?per_page=30`第一页，按实际published_at转BJT日判窗，已见窗前事件停止；当前返回目录不是所有隐蔽/撤销发布的全网证明。不由tag名字推日期，不将普通PR全列表转逐项关闭队列。机构宽导航只看本周相关标题与日期，涉及具体贡献才读核心。

## 每周29个ID

| ID | 实际入口、停止点和原件 | 本周处置 |
| --- | --- | --- |
| SRC-MISTRAL | News首条Oct29 Le Chonk，随后Oct21/20已越下界；raw-mistral.html；具名原文raw-mistral-chonk.raw | N1公开weights/追加RL/benchmark无新机制或可归因资源边界；linked card仍Oct6 preview，linked报告已证窗外，不回填Oct29 |
| SRC-AI2 | Papers首10项只有year/venue，不是日级排序；转Latest首屏Nov3→Oct27→Oct23，raw-ai2.html/raw-ai2-latest.raw | Oct27 novelty说明指向2610.02022旧家族；题摘核心已在窗前v1出现，不称新论文或已审重复。Papers完整日期切片仍隔离；有限官方域目标周检索无额外具名线索，不当零证据 |
| SRC-BLACK-FOREST-LABS | Research整页3项，最新Mar3，raw-bfl.html，无分页 | 本目录无窗内研究项；模型菜单不作发布日期 |
| SRC-PHYSICAL-INTELLIGENCE | 主页研究日期序最新Oct13→Apr16，已跨下界，raw-pi.html | 无当前目录窗内项，不扩旧稿 |
| SRC-WORLD-LABS | Research+News两组整页，最新Sep28，raw-worldlabs.html | 无窗内项，不将收购新闻当模型机制 |
| SRC-SSI | Updates共3条，最新Jul26，raw-ssi.html | 无窗内研究项 |
| SRC-REFLECTION-AI | Blog两条最新Oct5；News实际redirect Newsroom首9条最新Jul14，不Load more，raw-reflection.html/raw-reflection-news.raw | 无窗内研究项 |
| SRC-AMI-LABS | Updates仅Mar10 launch，raw-ami.html | 无窗内研究项 |
| SRC-THINKING-MACHINES | Connectionism7条最新Jul31，raw-thinking.html | 无窗内研究项 |
| SRC-PRIME-INTELLECT | Blog Nov3→Oct29 MegaMoE→Oct19停止，raw-prime.html/raw-prime-mega.raw，三张benchmark图prime-*.png已实际看 | K1，训练反向重叠与full-layer/fullstep分母分别核，不扩Nov3评估新文 |
| SRC-SAKANA-AI | Blog Nov2→Oct30社媒分析/Oct28API/Oct27GTM→Oct23停止，raw-sakana.html；两个非明确商业条目完整核心raw-sakana-social.raw/raw-sakana-api.raw | N2–4，商业访谈/既有API管理产品/社媒应用均无新模型或执行机制；不展开旧Trinity/Conductor |
| SRC-RECURSIVE | 主页→Updates，自家研究最新Oct21 Flint、Jun11旧研究，媒体混序已逐日期浏览，raw-recursive.html/raw-recursive-updates.raw | 本周无该目录新自家原件，不将媒体推广视新机制，不重审旧Flint |
| SRC-MIND-LAB | 原macaron跳MindLab；Publications7条最新Oct16，Updates Nov2→Oct29 LoRA→Sep22停止；raw-mind*.raw | K4，decoder placement与实际KV writer冻结资格；Nov2应用不处理 |
| SRC-SAND-AI | 组织README四研究repo；MAGI1/MAGI2preview/Attention/Compiler releases返回0/0/14/2条，raw-sand*.raw；Attention最新Nov4，其后Sep18；Compiler最新Jul1 | 无窗内release；组织updated不等新研究，MAGI2链接本身不赋本周日期 |
| SRC-EVERMIND | 主页→可读/blogs；研究组最新Sep4，通用Blog Nov4/3/2→Oct30/29/27/26→Oct23停止，raw-evermind-blogs.raw；主页linked EverOS releases22条最新Oct22 | 四本周核心N5–8；已恢复带日期Blog，不保“只有无日期主页”伪受阻。主页之外仍不授全互联网绝无研究的保证 |
| SRC-METR | 主页Recent/Updates最新Oct22→Oct20，Research最新Aug26，raw-metr*.raw | Oct29重要修订已由DailyOct30实际必要/独核处理，直接复用；不再新计family或评分，不重旧全文 |
| SRC-PYTORCH | pytorch/pytorch，30条，首v2.15.0 Oct28 17:09:49Z→BJT Oct29，末v1.13.0；releases-pytorch.json | K2，BC/相关执行语义与Security实际读，不逐整版PR |
| SRC-MEGATRON-LM | NVIDIA/Megatron-LM，30条，首core_v0.20.0 Oct29 21:06:49Z→Oct30；末core0.13rc4；releases-megatron.json | K6，发布highlights/目录定位，7771/6388受影响正确性深入；其余普通commit不建队列 |
| SRC-DEEPSPEED | deepspeedai/DeepSpeed，30条，首v0.19.9 Oct29 23:42:23Z→Oct30，下一v0.19.8 Oct20已越界；releases-deepspeed.json | K3，完整27条核心变更，8891/8876/8782必要原件与patch |
| SRC-VERL | verl-project/verl，16条全返回，首v0.9.1 Sep20；releases-verl.json | 无窗内release，不全扫PR |
| SRC-VLLM | vllm-project/vllm，30条，首v0.33.0rc3 Nov2，目标段越至v0.32.0 Oct18，末v0.14.0；releases-vllm.json | 当前目录无窗内release，不由上周正确性条目重复候选 |
| SRC-SGLANG | sgl-project/sglang，30条，首v0.5.23 Nov3 BJT，下一0.5.22 Oct19，末gateway0.2.1；releases-sglang.json | 当前目录无窗内release |
| SRC-TRITON-LANGUAGE | triton-lang/triton，8条全返回，v3.9.0 Oct27 18:56:21Z→Oct28；其后v3.8.0 BJT Aug29；releases-triton.json | K5，语言/compiler/BC目录与相关正确性定位，10816/11624深入，不以速度数字准入 |
| SRC-FLASHINFER | flashinfer-ai/flashinfer，30条，当前v0.7.3 Nov4窗外，唯一窗内v0.7.3rc1 Oct30；末0.6.17rc5；releases-flashinfer.json | K7，发布列表作有界定位，6157/5663/6443具体正确性深入；未逐生成程序或全部benchmarks审阅 |
| SRC-NCCL | NVIDIA/nccl，17条全返回，首tag2.32.3-1 published Sep17 21:09:42Z（BJT Sep18），另nccl4py0.6 Sep24；releases-nccl.json | 无窗内release |
| SRC-HF-TRANSFORMERS | huggingface/transformers，30条，窗内5.21 Oct27、5.21.1/5.22.0 Oct29、5.22.1 Oct30，末5.6.1；releases-transformers.json | K8，一family四事件；核心功能/BC/Cache/Parallel/Quantization，49710/49840/50031深入；patch的rope setter/crop未初始化是局部兼容，无独立新机制分数 |
| SRC-KSERVE | kserve/kserve，30条，首0.21.0 BJT Sep26；releases-kserve.json | 无窗内release |
| SRC-RAY | ray-project/ray，30条，首2.60.0 Nov4，前一2.58.1/2.57.1 Oct21已越界，末2.44.1；releases-ray.json | 当前目录无窗内release |
| SRC-MCP | modelcontextprotocol/modelcontextprotocol，9条全返回，首tag2026-07-28，published Jul28 16:47:49Z（BJT Jul29）；releases-mcp.json | 无窗内release；教程引用MCP不触发协议全站扫描 |

## 具体贡献前排除（不评分，不放候选表）

- N1 Mistral openweights：见ADMISSION及REVIEW；公开部署/许可证是本次版本事实，未披露新RL机制，厂商安全集通过率不认证任意safe-agent。linked后补report不回填本周，不能从后补细节倒推出Oct29新贡献。
- N2 Sakana GTM：标题明确市场/商业负责人访谈，范围外直接关闭，不称读过旧技术附件。
- N3 Sakana API Early Access：完整核心是org/workspace、RBAC、audit CSV与budget等成熟平台能力集合；旧orchestration研究复用，没披露新的执行/安全机制或反证，不因可以路由Ch84而准入。
- N4 Sakana Midterms：完整正文是既有生成式分析工具的社媒/选举应用，未新增模型训练或Agent执行机制，不从应用报告反引通用能力。
- N5 EverMind AutoGPT Oct26：完整核心区分当前Platform与Classic，用durable goal/task record、显式完成与retry检查解释loop；明确例子非复现、LoCoMo不测goal retention。是既有设计说明，无新增失败测量/执行机制。
- N6 EverMind MCP Oct27：完整核心是reference JSONL server/stdio/docker与EverOS connector设置，接口协议不保证持久化/索引一致性，未新增协议或后端机制。现有功能/操作教程不当新研究。
- N7 EverMind Security Oct29：完整核心为MINJA/OWASP旧研究的write→retain→retrieve→instruction解释，scopes非auth、secret guard非完整检测；本事件无新attack或受控defense结果。安全决定点已独核，不沿tutorial再扫旧论文。
- N8 EverMind Cross-platform Oct30：完整核心把memory passport明说为比喻，connector/metadata/scope仍必需；只组合既有服务能力，无新互操作机制或受控质量—成本边界，未采用各站不一致benchmark数字。

以上8为确实处理过的具名条目，不是所有导航raw行或全部PR数量。Ai2旧稿另按事件归属关闭：并非因科学应用或Ch66已有主题就排。

## Ai2定点身份/旧事件停止理由

Oct27 blog linked [2610.02022](https://arxiv.org/abs/2610.02022)。v1/v2/v3完整题摘均已核，六judge、>50pt prompt变化、retrieval/预算局限在v1已出现；当前版本页未给纠错/实质新增说明，blog spotlight未指出新版本增量。版本号本身不触发整旧Methods比较，不声称已证明所有版本逐字相同。

DataCite原件`raw-ai2-novelty-datacite.json`给精确DOI、findable与registered=2026-10-02T03:20:41Z，结合arXiv最终ID在公告分配规则，至少证明v1正文窗前已公开；created不单独作证。未拿Oct1 Submitted当公开日，也未在旧Oct02记录找不到身份时假称已审重复。原始研究若尚未处理，是其真实归属窗口的恢复线索，不在本周重建旧Methods；只有具名实质修订/纠错线索才定点重开对应事件。

## 触发与复用

Daily中已触发的具名IETF AIPREF草案、OpenReview早稿身份恢复和具体代码原件沿原日复用，不扩会议/协议全站。新增只因现有发布所链的具体PR或原始report/card读取；这些primary证据读取不是额外来源整组扫描。辅助官方域搜索只服务Ai2日期切片/EverMind入口恢复；搜索零不证明来源零。Google/Meta等Daily目录限制及材料级保留不由本周扫描补成正面Coverage。

新增来源普通扫描/贡献筛选已完成；Books与整稿独立验收另见README/REVIEW，不能由本文件宣称Weekly完成。

## 辅助查询原参数

Nov05 BJT使用web搜索同一批两条查询，返回首批结果后即止，不分页、不将命中变新论文分母：

1. `site:allenai.org ("October 25, 2026" OR "October 26, 2026" OR "October 27, 2026" OR "October 28, 2026" OR "October 29, 2026" OR "October 30, 2026" OR "October 31, 2026") model research training`：未得到额外具名当窗原件；这不证明Papers零事件或完整覆盖。
2. `site:evermind.ai October 2026 memory research EverCore`：首批返回官方/blogs及本周MCP/cross-platform等身份，已回原站保存`raw-evermind-blogs.raw`和四篇完整核心。搜索记录仅定位，最终日期/贡献判断来自官方目录与原文，不采用搜索crawl date。

Prime链接DeepGEMM后定点读取官方README的Mega MoE段（`raw-deepgemm-readme.md`）：当前公开文档支持dispatch/两linear/SwiGLU/combine及symmetric buffer身份，不据此给Prime反向实现作开源或正确性认证；没有扫描该repo其他PR或旧benchmark。

## 唯一跨日具名gap：34436v2

因DailyOct28§5真实留有v2负结果修订归属线索，只恢复本版本身份/排期，不重扫每日源或旧Methods。精确abs、Atom、DataCite、HTML均HTTP200保存为raw-ripe-*；Atom updated等于提交时刻，DataCite版本Updated为Nov02，均不改名实际公开日。官方abs唯一v2 ThuOct29 18:36:41Z=14:36EDT；官方availability明确replacement按相同排期、Thu14→Fri14到Sun20发布，Fri/Sat不公告。最早BJT Nov02已在W44后，足够排本周arXiv事件，不必追实际upper或认定全球first。原R22/R24纠错必要/实际POST直接复用；这不是新增第9个周级family，也不重评分，后续仅给真实窗口恢复。官方规则原件[raw-arxiv-availability.html](../../../11/_sources/daily-20261108/arxiv-rule.raw)，唯一reader日期独核见REVIEW后到记录。
