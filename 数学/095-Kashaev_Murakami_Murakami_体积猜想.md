# Kashaev-Murakami-Murakami 体积猜想

The Volume Conjecture of Kashave-Murakami-Murakami

《10000 个科学难题·数学卷》第 95 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

每个打了结的圈（纽结）有一列从量子理论来的多项式，叫染色 Jones 多项式；结外面的空间又有一个几何体积。体积猜想说：把第 N 个多项式在一个特定的单位根上取值，它随 N 增长的速度正好给出这个体积。成书后，七个交叉点以内的双曲纽结逐个得到验证，另有预印本声称证明了一个无穷族（双扭结）；对一般双曲纽结仍没有证明。2026 年 11 月有一篇五页的预印本声称，原文写的“对所有纽结成立”是错的，反例是由两个 8 字结拼合再做缆线得到的卫星结；它还没有评审、也没有查到别人的确认，而且不涉及双曲纽结，原文点名的两个推广也仍是猜想，所以整篇记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 对所有纽结的体积猜想（Murakami–Murakami 形式） | 未解决 | Hang 2026 年 11 月 6 日的预印本声称给出反例：把 d ≥ 2 个 8 字结作连通和，再取 (p,w) 缆线，N 与 2w 互素时增长率趋于 d·V，N 与 w 有公因子时上极限不超过 V（V 是 8 字结补空间的体积），所以极限不存在。例如 (1,2) 缆线的奇数 N 与偶数 N 分开。反例只针对“N 取遍所有整数”的写法；上极限仍等于猜想的体积。没有评审发表，也没有查到别的学者核对或沿用，按未确认处理。正面结果：8 字结的 (m,2) 缆线（m 为奇数）由 Lê–Tran 证明（2009 年 7 月贴出，2010 年发表）。 |
| 双曲纽结的体积猜想（Kashaev 原来的形式） | 未解决 | 严格证明覆盖到七个交叉点以内的双曲纽结（Ohtsuki、Ohtsuki–Yokota，2016–2018 年）。J. Murakami 的预印本（2024 年 12 月，2025 年 5 月第 3 版）声称证明所有双曲双扭结的情形，Abe 的预印本声称证明所有扭结（twist knot）的情形，都没有查到评审发表。一般双曲纽结没有证明，也没有反例。 |
| 复体积猜想 | 未解决 | 它的实部就是体积猜想，所以至少同样难。J. Murakami 的预印本声称对所有双曲双扭结成立。H. Murakami 2026 年 12 月修订的论文仍把它列为猜想。没有一般证明。 |
| 非完备双曲结构下的体积猜想（参数化的体积猜想） | 未解决 | 严格结果集中在 8 字结：H. Murakami 2026 年的预印本对 8 字结、虚部较小的复参数定出渐近行为，并带技术性条件。没有查到对一般双曲纽结的证明。 |

**目前进展到哪一步**：（1）双曲纽结：从成书时的 8 字结等几个例子，扩展到七个交叉点以内全部验证；双扭结的无穷族有预印本声称。（2）所有纽结的形式：Lê 与 Tran 2009 年已发现两分支的缆线链环在 N 奇偶不同时表现不同；Hang 2026 年把这一现象做到了纽结上，若成立，原文照字面的猜想被否定，需要改成上极限或限制 N 的取法。它没有形式化验证，也还缺评审发表或专家核对；一旦有别的学者在核对过的论文里沿用，第一条应改记有解决声称，评审发表并被引用后改记已解决（否定）。整篇仍会因双曲情形开放而不算全部解决。（3）相近的猜想进展更快：Chen–Yang 的 Turaev–Viro 不变量体积猜想，2026 年 12 月有预印本声称对所有扭结成立；Andersen–Kashaev 体积猜想对四万两千多个纽结得到计算机辅助证明（预印本）。它们与原文的命题不同，不能替代。（4）原文点名的两个推广（复体积猜想、非完备双曲结构下的体积猜想）仍是猜想，已有结果限于 8 字结、双扭结这类具体纽结，双扭结的结果还是预印本。

**来源**

- [Hang: Cable Knot Counterexamples to the All-Knot Volume Conjecture (arXiv:2611.09063v1)](https://arxiv.org/abs/2611.09063)（2026）：对“所有纽结”形式的反例声称。
  > Thus the $(1,2)$-cable of $E\#E$ violates the full-sequence volume limit for knots.
- [Hang（全文）](https://arxiv.org/pdf/2611.09063)（2026）：反例不涉及双曲纽结，上极限仍等于体积。
  > The failure of the full-sequence limit occurs here among satellite knots. For the family in
Theorem 1, the all-color upper limit still agrees with the JSJ volume.
- [Hang（全文）](https://arxiv.org/pdf/2611.09063)（2026）：证明由 AI 工具协助发展和检查。
  > OpenAI Codex assisted with developing and checking the argument and
preparing the manuscript.
- [Wikipedia: Volume conjecture](https://en.wikipedia.org/wiki/Volume_conjecture)（2026）：通行的现状说明（尚未反映 Hang 的预印本）。
  > The volume conjecture is open for general knots, and it is known to be false for arbitrary links.
- [Baykur, Kirby, Ruberman 编: K3: A new problem list in low-dimensional topology（2026，作者预印版），问题 1.27](https://websites.umass.edu/rbaykur/files/2026/04/K3-problem-list-watermarked.pdf)（2026）：领域问题列表 2026 年仍把它列为问题，只写对若干纽结验证。
  > The conjecture has been verified for some knots, including knots with up to seven crossings
- [J. Murakami: Complexified tetrahedrons, fundamental groups, and volume conjecture for double twist knots (arXiv:2501.00225v3)](https://arxiv.org/abs/2501.00225)（2025）：双扭结无穷族的证明声称。
  > In this paper, the volume conjecture for double twist knots are proved.
- [Abe: Proof of Volume Conjecture for twist knots (arXiv:2012.05441)](https://arxiv.org/abs/2012.05441)（2020）：扭结情形的证明声称。
  > We prove the volume conjecture for any twist knots
- [Lê, Tran: On the Volume Conjecture for Cables of Knots (arXiv:0907.0172；J. Knot Theory Ramifications 19 (2010))](https://arxiv.org/abs/0907.0172)（2009）：与成书大致同时的结果：奇偶现象出现在 m 为偶数的缆线（两分支链环）上。
  > For (m,2)-cables of general knots where m is even, we show that the limit in the volume conjecture depends on the parity of the color
- [Lê, Tran（全文 v3）](https://arxiv.org/pdf/0907.0172)（2009）：定理 4：8 字结的 (m,2) 缆线在 m 为奇数时成立。
  > Suppose E is the figure 8 knot. Then the volume conjecture holds true for the knot E
- [Fang: Gaussian Knot States, Cusp Shapes and the Turaev-Viro Volume Conjecture for Twist Knots (arXiv:2612.23789)](https://arxiv.org/abs/2612.23789)（2026）：相近的 Chen–Yang 猜想的进展。
  > prove the Chen-Yang volume conjecture for all twist knots and their finite connected sums
- [Ben Aribi, Guilloux, Wong: FAMED by computer (arXiv:2512.17437)](https://arxiv.org/abs/2512.17437)（2025）：相近的 Andersen–Kashaev 猜想的进展。
  > we find FAMED geometric triangulations for more than 42.000 complements of knots in $S^3$
- [H. Murakami: The generalized volume conjecture for the figure-eight knot parametrized by a complex number with small imaginary part (arXiv:2602.01049v2，2026-12-18)](https://arxiv.org/pdf/2602.01049)（2026）：猜想提出者之一 2026 年 12 月仍把体积猜想（猜想 1.1，对任意纽结）和复体积猜想列为猜想。
  > Conjecture 1.2 (Complexification of the volume conjecture [18]).
- [H. Murakami（同上）](https://arxiv.org/pdf/2602.01049)（2026）：随后列出的参数化情形的已知结果都是关于 8 字结的。
  > So far the following results are known.
- [H. Murakami: An Introduction to the Volume Conjecture (arXiv:1002.0126)](https://arxiv.org/abs/1002.0126)（2010）：参数化体积猜想的表述来源。
  > If we deform the parameter of the colored Jones polynomial we also conjecture

备注：为什么前两条分开：原文先陈述“任一纽结”的形式，又用“特别地”点名有完备双曲度量的情形。两条现在命运不同，所以分开判；两条的 posed 用的是同一句，原文没有逐字写“尚未证明”。
Hang 的反例拿不准怎么记，取了严的一档。理由：贴出只有七周，规程写“最近几周才贴出的预印本自称解决著名难题的，写进 frontier，不记 claimed”；稿件没有附形式化验证；只说 Codex 协助发展和检查论证（所用是 OpenAI 的工具，来源是个人署名的论文），没有写明作者本人核对过全文；没有查到别人沿用（MathWorld 条目只是“报告了反例”）。若认为七周不算近几周、署名就等于作者负责，第一条应改记 claimed（否定）；整篇因双曲情形仍开放，状态不变。
成书时的基线：原文写的 8 字结、环面结、部分卫星结之外，Lê–Tran 文中引 H. Murakami 的综述说 5₂、6₁、6₂ 也已由 Yokota 证明，早于成书；所以七个交叉点以内的结果有一部分不是成书后的首次进展。对链环，猜想在成书前就知道不成立（分离链环的不变量为零），原文只说纽结，不受影响。Lê–Tran 2009 年摘要里“对所有颜色为假”的情形是两分支链环，不是纽结，因此不算成书时就有的反例。
七个交叉点以内的结果只按 K3 问题列表的转述写，没有打开 Ohtsuki 各篇原文；它的年份取自该列表的文献代号。该列表是作者预印版，对“链环”陈述且右边写双曲体积，措辞比原文粗。hexagonmath.org 2612.04170（2026-12-19，扭结的完整渐近展开）自述没有专家核对，只当线索。“对某一类纽结成立”按规程不单列。复体积猜想和非完备双曲结构下的体积猜想是原文末句点名的推广，各列一条；非完备情形的表述照 H. Murakami 的介绍文写，没有打开 Gukov 2005 年的原文，与原文所指的确切形式可能有出入；它在 8 字结上的部分结果成书前就有，具体年月未查。
原文没有写 J_N 的归一化；若按表示论的原始定义不除以平凡结的值，它在 e^{2πi/N} 处恒为零，应按通行的归一化理解。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/095.json`](../data/status/math/095.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
