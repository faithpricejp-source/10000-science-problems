# 朱莉娅 (Julia) 集的分形维数

Fractal Dimensions of Julia Sets

《10000 个科学难题·数学卷》第 123 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

反复迭代一个复函数，平面上「轨道对起点极敏感」的那些点组成 Julia 集，通常是分形。分形维数衡量它有多粗糙：光滑曲线是 1，铺满平面的是 2。原文问两类函数的 Julia 集维数是否总大于 1、什么时候等于 2。对超越整函数（如指数函数一类），第一问在成书后有了否定答案：Bishop 2018 年造出维数恰好是 1 的例子。对有理函数，2026 年 12 月 3 日才有一份预印本声称证明「连通时除圆和线段外维数都大于 1」，贴出三周，还没有别人确认，仍按未解决计。「什么时候等于 2」没有完整的刻画，是研究方向。整篇记部分解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 有理函数：连通的 Julia 集维数是否大于 1 | 未解决 | 多项式情形由 Zdunik 1990 年解决。有吸性周期轨道的有理函数由成书前的定理覆盖。成书后 Przytycki 与 Zdunik（2021 年发表）把多项式情形推广到不完全不连通的 Julia 集，并把有理函数情形正式写成猜想；Park 与 Wu（2020 年预印本）处理了半双曲的有理函数。Gao 与 Xu 2026 年 12 月 3 日的预印本声称证明全部情形，才三周，没有别人确认，按规程不记「有解决声称」。 |
| 超越整函数：Julia 集维数是否大于 1 | 已解决 | 否。Bishop 构造了一个超越整函数，Julia 集的一维球面测度有限，因此 Hausdorff 维数恰好是 1（Invent. Math. 212 卷，2018 年，407–460 页）。后来 Burkart–Lazebnik、Zhang 等给出更多这样的例子，同行的评审论文称它解决了一个长期未决问题。 |
| 有理函数：何时维数等于 2 | 开放方向（无明确判据） | 没有完整刻画，只有各类例子和条件。Buff–Chéritat（2006 年贴出，2012 年发表）证明有二次多项式的 Julia 集面积为正；Avila–Lyubich 给出 Feigenbaum 型的正面积例子；Dudko–Sutherland（2020 年发表）证明 Feigenbaum 多项式的 Julia 集维数小于 2；Qiao–Qu 2026 年给出一类二次多项式面积为正的算术条件。 |
| 超越整函数：何时维数等于 2 | 开放方向（无明确判据） | 没有完整刻画。Bergweiler–Karpińska（2010 年发表）证明增长足够规则的超越整函数维数为 2；反方向，Albrecht–Bishop（2020 年发表）造出只有三个奇异值而维数任意接近 1 的例子。 |

**目前进展到哪一步**：（1）超越整函数「维数是否大于 1」：否定解决，Bishop 2018 年给出维数为 1 的例子。（2）有理函数：Gao–Xu 2026 年 12 月 3 日的预印本声称，J(f) 连通时要么维数大于 1，要么经莫比乌斯变换是圆或线段，即完全回答原文第一问前半；作者具名并声明对内容负责，用 ChatGPT 做过讨论、润色和查文献。还缺独立核对和评审发表，一旦具备，这一条应改为已解决。（3）「何时等于 2」：有理函数一侧已知有面积为正的二次 Julia 集，也已知 Feigenbaum 多项式的维数小于 2；超越一侧增长规则时等于 2。两侧都没有充要条件。

**来源**

- [Bishop: A transcendental Julia set of dimension 1（作者主页稿；Invent. Math. 212 (2018), 407–460）](https://math.stonybrook.edu/~bishop/papers/julia=1.pdf)（2017）：一手来源：在此之前没有人知道维数 1 能否取到；摘要首句给出维数为 1 的例子。
  > In 1975, Baker proved the dimension of such a Julia set must be at least 1, but whether this minimum could be attained has remained open until now.
- [Martí-Pete, Rempe, Waterman: Eremenko's conjecture, wandering Lakes of Wada, and maverick points（J. Amer. Math. Soc. 38 (2025)）](https://arxiv.org/pdf/2108.10256)（2025）：作者以外的评审论文称该问题已解决。
  > it plays an important role in Bishop’s construction of a transcendental entire function whose Julia set has Hausdorff dimension one [Bis18]; this solved a long-standing open question.
- [Burkart, Lazebnik: Transcendental Julia Sets of Minimal Hausdorff Dimension（Ergod. Th. Dynam. Sys. 45 (2025), 2341–2413）](https://arxiv.org/abs/2109.05001)（2021）：别的作者用另一种构造得到维数 1 的例子。
  > with Hausdorff-dimension $1$ Julia sets, such that every Fatou component of $f$ has infinite inner connectivity.
- [Gao, Xu: Dimension dichotomy of connected Julia sets (arXiv:2612.05621v1，2026-12-03)](https://arxiv.org/pdf/2612.05621)（2026）：三周前的预印本：声称完全解决有理函数一问。
  > This theorem resolves the dimension-dichotomy conjecture of Przytycki-Zdunik [33, Conjecture 12], and also answers a question of Bishop
- [Gao, Xu（同上，AI 使用声明）](https://arxiv.org/pdf/2612.05621)（2026）：作者对内容负责；同段说明用过 ChatGPT。
  > The final results and text were written by the authors, who take full responsibility for the content of the paper.
- [Przytycki, Zdunik: On Hausdorff dimension of polynomial not totally disconnected Julia sets（Bull. London Math. Soc., 2021）](https://arxiv.org/pdf/2003.12612)（2020）：2021 年发表的论文仍把有理函数情形列为猜想。
  > A positive answer to the following conjecture would generalize Theorem 2 to rational maps: Conjecture 12.
- [Przytycki, Zdunik（同上，摘要）](https://arxiv.org/abs/2003.12612)（2020）：连通多项式情形早已知道，成书后推广到不完全不连通的情形。
  > Till now this was known only in the connected Julia set case.
- [Park, Wu: Quasi-self-similar fractals containing "Y" have dimension larger than one (arXiv:2011.04150)](https://arxiv.org/abs/2011.04150)（2020）：半双曲有理函数情形的工具。
  > We show that if $X$ contains a homeomorphic copy of the letter "Y", then the Hausdorff dimension of $X$ is greater than one.
- [Buff, Chéritat: Quadratic Julia Sets with Positive Area (arXiv:math/0605514；Ann. of Math. 176 (2012), 673–746)](https://arxiv.org/abs/math/0605514)（2006）：面积为正（因而维数为 2）的二次 Julia 集。
  > We prove the existence of quadratic polynomials having a Julia set with positive Lebesgue measure in three cases
- [Avila, Lyubich: Lebesgue measure of Feigenbaum Julia sets (arXiv:1504.02986)](https://arxiv.org/abs/1504.02986)（2015）：Feigenbaum 型的正面积例子。
  > We construct Feigenbaum quadratic polynomials whose Julia sets have positive Lebesgue measure.
- [Dudko, Sutherland: On the Lebesgue measure of the Feigenbaum Julia set（Invent. Math., 2020）](https://arxiv.org/abs/1712.08638)（2017）：一个长期未决的具体情形。
  > We show that the Julia set of the Feigenbaum polynomial has Hausdorff dimension less than~2 (and consequently it has zero Lebesgue measure). This solves a long-standing open question.
- [Qiao, Qu: Arithmetic conditions for Julia sets to have positive area (arXiv:2608.24316)](https://arxiv.org/abs/2608.24316)（2026）：近年进展（第一作者即原文撰稿人）。
  > we give an arithmetic condition for their Julia sets to have positive area.
- [Bergweiler, Karpińska: On the Hausdorff dimension of the Julia set of a regularly growing entire function（2010 年发表）](https://arxiv.org/abs/0909.3988)（2009）：超越整函数维数为 2 的充分条件。
  > We show that if the growth of a transcendental entire function f is sufficiently regular, then the Julia set and the escaping set of f have Hausdorff dimension 2.
- [Albrecht, Bishop: Speiser class Julia sets with dimension near one（J. Anal. Math. 141 (2020), 49–98）](https://arxiv.org/abs/2007.07951)（2020）：奇异值集有界时维数大于 1；并给出维数接近 1 的例子。
  > Stallard proved that the dimension must be strictly larger than 1 whenever $f$ has a bounded singular set

备注：整篇「部分解决」只靠超越整函数「维数是否大于 1」一条撑着。它是原文编号 (2) 的第一个问句，原文末尾明说「上述两个问题目前仍未获得解决」，不是里程碑或背景；是非问，反例即完整回答。基线：成书前只知道维数不小于 1（Baker）和奇异值集有界时大于 1（Stallard），Bishop 的摘要写明能否取到 1 在他之前一直未决。有理函数一问：原文只排除圆周；Przytycki–Zdunik 和 Gao–Xu 的定理都把线段也列为例外。照字面读是「答案成书前就有」，现行也记未解决（若按今天有没有答案判，是否定解决）；照文献通行表述（圆和线段都排除）仍待 Gao–Xu 稿件确认。两种读法都不改变整篇档位。Gao–Xu 稿件具名、完整，若不受「近几周」限制，会记有解决声称，整篇仍是部分解决；我没有逐步核对证明。两个「何时等于 2」没有限定什么样的刻画算回答，记研究方向。Buff–Chéritat 2006 年贴出、2012 年发表，属成书时的基线，原文没有提到。发表信息中 Buff–Chéritat、Albrecht–Bishop 的卷页取自 Burkart–Lazebnik 的文献表。Springer 的 DOI 页连不上（503），Bishop 的论文取自作者主页。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/123.json`](../data/status/math/123.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
