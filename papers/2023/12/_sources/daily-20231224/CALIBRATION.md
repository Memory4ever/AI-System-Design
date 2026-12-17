# 2023-12-24｜独立首批准入校准

复核者：12-16～12-20 日期作者，本日未参与写作。源窗 2023-12-23 BJT，UTC `[2023-12-22T16:00Z,2023-12-23T16:00Z)`。核 [SCREENING](SCREENING.md)，不签 §6。

## 覆盖与日期

- 三份实榜逐字节哈希一致，但首批写错了后半段：实际 SHA-256 是 `8a943bc101c69613da3530643eba30dce5642b4cb67c9dbed980124029dc7fed`。核 [04:48](raw/arxiv-cs-20231223044821.html)、[05:03](raw/arxiv-cs-20231223050342.html)、[15:47](raw/arxiv-cs-20231223154724.html) 都是 Fri 22、1–554 条。请修正手记哈希；实见旧榜与当期日程相符，不是 554 条本窗新稿。
- [DataCite 全窗原件](raw/datacite-window-p1.json) `total=0`，只适用于 arxiv.content、2312 DOI 的登记谓词。保留 [SOLAR](https://arxiv.org/abs/2312.15166v1) 12-23 提交与后日公告分离；[Upstage 12-14 公告](https://www.upstage.ai/news/solar-10-7b-emerges-as-worlds-top-pre-trained-llm)先有 DUS 等机制，不拿后日版本或仓创建时钟替代。百度通过标准的 [12-25 官方新闻](https://cloud.baidu.com/news/news_747c5551-1df7-40d8-be08-8d7910df2531)叙述更早会议，维持不采用本窗技术证据。
- [Seed US](raw/seed-2023-type1-US.json)实核 total 12、11 条、终端空 token、最晚 Vista-LLaMA 12-12，不等零遗漏。[百度千帆 12 月档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 12-21 与 12-26 之间无列项；限千帆。其余机构本次只核入口范围和恢复条件，未重跑每个负结果。

## 唯一拟入：兼容性变化，不是读写闭环

准入 [#643](https://github.com/zai-org/ChatGLM3/pull/643) 的局部兼容性变化。页面可见 12-23 08:23:33Z 合入事件（16:23:33 BJT），不是只依 feature commit 的作者时钟。[合入版 trainer](https://raw.githubusercontent.com/zai-org/ChatGLM3/174470a39343647e2780f8fd9d0edbf4786cdb23/finetune_basemodel_demo/trainer.py)只有 `isinstance(model_to_save, PreTrainedModel)` 时才取 CPU 上 requires_grad 的子集并 `save_pretrained(..., safe_serialization=False)`，else 调完整 `state_dict()`。需核定例中 `get_peft_model` 包装类型是否走后一支，不能不测就称“只保存 adapter”。

- 合入版 [finetune.py](https://raw.githubusercontent.com/zai-org/ChatGLM3/174470a39343647e2780f8fd9d0edbf4786cdb23/finetune_basemodel_demo/finetune.py) 在建 trainer 后、启动训练前仍有 `breakpoint()`；这是代码/版本合同，不宣称无人值守训练或产物实跑。
- [同版 client.py](https://raw.githubusercontent.com/zai-org/ChatGLM3/174470a39343647e2780f8fd9d0edbf4786cdb23/composite_demo/client.py) 把 `device_map="auto"` 和 `.eval()` 接到 prefix 分支，但仍读 `pytorch_model.bin` 并筛 `prefix_encoder`，未改成 LoRA loader。请修正“消费端路径和保存格式一起迁移”的推断，分开两个示例的 producer 与 consumer，不宣称往返加载成功。

核一拟入、SOLAR 和百度两个代表排除以及三份榜与有限机构原件；兼容性证据可推进，尚未对完整日报、Books 或运行测试签字。
