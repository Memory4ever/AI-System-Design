# 04-07 Daily：本窗实际来源与停点

仅北京 2025-04-06。各条重新取原始切片或明确注明定点复用，不将相邻卡作当窗候选。发布事件及代表排除见 [准入校准](DISCOVERY.md)。

| 来源 | 实读范围及停止依据 |
| --- | --- |
| OpenAI | [04-13 Research 原始索引](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)重取 241,270 bytes，解析 9 张，04-10 BrowseComp/04-02 PaperBench 夹窗，余为 03 月或更早；[News RSS](https://openai.com/news/rss.xml)重解析 1,434 项，当窗无条目，最近前 04-02 咨询委员会、后 04-07 EU Economic Blueprint。仅这两个切片，非全站或所有商业日志。 |
| Anthropic | [04-08 22:28Z Research 原始实页](https://web.archive.org/web/20250408222840id_/https://www.anthropic.com/research)重取 370,013 bytes，实际 `publishedOn` 为 04-08 15:00Z 与 04-03 14:32Z 夹窗；亦读 [本日 11:01Z 近邻](https://web.archive.org/web/20250406110159id_/https://www.anthropic.com/research)，不把只覆盖到北京 19:01 的快照单独当全天；[现 News](https://www.anthropic.com/news)有 04-02、04-18 边界。限已见卡。 |
| Google | [4 月官方 Research Blog](https://research.google/blog/2025/04/)实际 04-03/04-08 夹窗；[DeepMind 04-11 Blog](https://web.archive.org/web/20250411221903id_/https://deepmind.google/discover/blog/)最新可见 04-02，[04-17 Blog](https://web.archive.org/web/20250417122847id_/https://deepmind.google/discover/blog/)可见 04-14/15 与 04-02；仅编辑目录，不是全论文。另核 [ICASSP 活动页](https://research.google/conferences-and-events/google-at-icassp-2025/) 04-06 开幕不等论文首公开，止于活动线索。 |
| Meta | 重取 [Blog 第 5 页](https://ai.meta.com/blog/?page=5) 及 [历史正文](https://web.archive.org/web/20250405185132id_/https://ai.meta.com/blog/llama-4-multimodal-intelligence/)确有 Llama 4；只认 [拟入选行](DISCOVERY.md#拟入选三条发布三个家族)已经定时的同轮官发。门禁权重不下载，技术细读待校准。 |
| Qwen | 重取 [官方 Blog p2](https://qwenlm.github.io/blog/page/2/) 与 [p3](https://qwenlm.github.io/blog/page/3/)，04-29 Qwen3 与 03-28 QVQ-Max 是分页两侧。Transformers 当窗有 Qwen3 配置兼容并非 Qwen 官发。 |
| DeepSeek | [API Change Log](https://api-docs.deepseek.com/updates/#date-2025-03-24)实取 03-24、05-28 相邻项。Transformers 的 FP8 dtype 及 vLLM MLA 分归各自发布，不当新的 DeepSeek 模型；限日志与两处定点。 |
| Moonshot | [Kimi Blog](https://platform.kimi.com/blog)重新取到 04-07 价格通知与 03-03 Muon 夹窗。具名 Kimi-VL 官仓 API 本次返回 403；仅复用 [相邻窗已查元数据](../daily-20250406/SOURCES.md#已抽取的入口)的 04-09 建档边界，非发布时钟，不绕过 API 限制。 |
| 混元 | 用户暂停，未发送请求，不作零命中判断。 |
| 智谱 | [Research 现页](https://www.zhipuai.cn/zh/research)读取；[候选历史入口](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)重放实为 2026-06-28；[官方发布说明](https://docs.z.ai/release-notes/new-released)仅后续记录，没有 2025-04-06 可用技术目录。缺夹窗原页或带日的同窗官发，不放宽停点。 |
| Seed | [04-27 Research 历史实页](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)重取 160,890 bytes；04-10 Seed-Thinking-v1.5 / 04-03 Multi-SWE-bench 夹窗，无当窗卡。仅限所取 Research 目录。 |
| 百度 | [06-30 中文 ERNIE Blog 历史实页](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)不夹窗；[百度季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)只给 4 月模型增强版月份，本次直取返回 403，官方搜索索引可辨归属但不证明当日。缺 04-06 技术目录或具名可读官发。 |
| MiMo | [官方 README](https://github.com/XiaomiMiMo/MiMo)重读第一代 7B 家族原件；仓 API 本次 403，仅复用 [定点已核的 04-26 建档](../daily-20250406/SOURCES.md#已抽取的入口)，不把建档当发布或普查所有小米产品。 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)研究现页和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)实取；后者重定向到 `code.minimax.io`。[05-14 News 的历史切片](https://web.archive.org/web/20250514214446id_/https://www.minimax.io/news)确有 Speech-02 具名卡，不代当期 Research/Agent。缺夹窗的研究、Agent 旧页或带日原文。 |
| arXiv | [当期日程换算](DISCOVERY.md#周末公告)确认当窗无常规公告，不查周一榜。 |

## 按需与表外具名停点

- `SRC-TENSORRT-LLM`：实际触发为本窗 [NVIDIA 配套官文](https://developer.nvidia.com/blog/nvidia-accelerates-inference-on-meta-llama-4-scout-and-maverick/)。不读 AI 生成摘要替代正文；原图之外未见支持同比归因的设置。[对应 #3302](https://github.com/NVIDIA/TensorRT-LLM/pull/3302)当窗新开，后合入，[官方 0.19.0rc0](https://github.com/NVIDIA/TensorRT-LLM/discussions/3588)为后续版本，不反推本窗正式 tag。
- `SRC-LLAMA-CPP`：只定点 [#12767 合入](https://github.com/ggml-org/llama.cpp/pull/12767)、[精确 patch](https://github.com/ggml-org/llama.cpp/commit/6bf28f0111ff9f21b3c1b1eace20c590281e7ba6.patch)和 [#12791 Llama 4 文本支持](https://github.com/ggml-org/llama.cpp/pull/12791)（04-07Z 开立与合入均在本窗外）。不把主分支合入当已定位的包发行，不重复前窗提案。
- vLLM、Transformers 是本窗可定位的正式版本，先按 [三家族校准](DISCOVERY.md#拟入选三条发布三个家族)；[Red Hat 同轮 vLLM 配套页](https://developers.redhat.com/articles/2025/04/05/llama-4-herd-here-day-zero-inference-support-vllm) 的发布 `2025-04-05T19:30:00+0000`（北京 04-06 03:30），只作同轮支持证据，不立第三套 Llama 实现结论。
- [SGLang v0.4.5 正式 tag](https://github.com/sgl-project/sglang/releases/tag/v0.4.5)实际 release 为 `2025-04-07T08:33:25Z`，[PyPI 首个包](https://pypi.org/pypi/sglang/0.4.5/json) `07:35:19.964435Z`，均北京 04-07，下一窗。仅定点兼容线索，不从版本号或 PR 草稿把 DeepEP/FA3/EAGLE3 放进本日，不另触发 `SRC-DEEPEP` 广查。
