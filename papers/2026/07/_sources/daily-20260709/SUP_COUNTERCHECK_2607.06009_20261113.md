# 06009 v1 具名正确性反例：仅本地无害语义/概率检查

2026-11-13，本日作者 actual `python3 -c` 只运行下列普通 Python 值与数学算式，没有取得/运行论文实现，没有水印攻击、provider 查询或外部副作用。此检查不等于复现全文；仅检验 v1 §3 G3/§4 表2通用语义保证及 §5.2 所印随机矩阵公式。

`a=[1]; b=a; a=a+[2]` 后 `b` 为 `[1]`；`a=[1]; b=a; a += [2]` 后 `b` 为 `[1, 2]`。同样 `"a"+"b"` 为 `ab`，交换为 `ba`。两侧均可 AST parse，行为却不同；未附类型/alias/作用域/重载 eligibility 的通用 Python 重写，不能由 parse 成功签“所有输入上相同”。v1 全文本定点查 `eligible` 仅容量/足够变量，未给上述行为 guard；未读代码，不能断言实现实际没有 guard，也不能替作者补 guard。

v1 Theorem5.2 所印 q=4t 行、e 列随机二进制矩阵 full-column-rank 概率是 `product(i=1..q-e+1, 1-2**(-i))`。取 t=1、q=4、e=1，actual 输出 `0.3076171875`。一列只有全零才不满秩，因此实际概率 `1-2**(-4)=0.9375`。这个反例不依赖外部库、未知 key 或作者代码。一般 full-rank 条件本身与其所印概率要分开；不能把错误式与 Table14 的经验数字拼成正确保证。

actual stdout：

```text
rank_formula_printed_e1_q4 0.3076171875
actual_e1_q4 0.9375
x=x+y_alias [1]
x+=y_alias [1, 2]
str_order ab ba
```

为与 Table2 的字面 `x=x+1` / `x+=1` 完全一致，另 actual 运行普通类 N：构造保存 `v`，`__add__` 返回新的 `N(self.v+r)`，`__iadd__` 原位令 `self.v+=r` 并返回 self。`x=N(1);alias=x;x=x+1` 输出 `exact_plus1_alias 1`，`x=N(1);alias=x;x+=1` 输出 `exact_iadd1_alias 2`。这是合法 Python 的重载/alias 语义反例，未生成或改动任何论文 artifact。

同一 v1 的独立未闭桥还包括 rename 被当已定位 erasure（未知错误不能直接套 erasure bound）、bit-majority 与 GF16 symbol 的预算混用、期望正确票数不等每位高概率多数和 AST import 顺序非恒定。这里不修算法/不制造普遍攻击成功率；必要正面采用与处置交同 sole reader。恢复需要作者的精确版本 eligibility/功能回归及自洽 compact-code 保证，不靠访问更多无关附表排除这些反例。
