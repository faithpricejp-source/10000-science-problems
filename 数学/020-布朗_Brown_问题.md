# 布朗 (Brown) 问题

Brown's Question

《10000 个科学难题·数学卷》第 20 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

Brown 问题问：是否每个诺特 Hopf 代数都是 Artin–Schelter Gorenstein 的（现在也叫 Brown–Goodearl 猜想）。一般情形仍未解决：提出者 Ken Brown 2026 年 5 月的综述原话是这个问题「30 年后仍然开放」，2025–2026 年原文两位撰稿人各自参与的论文也仍把它当作猜想。成书以后得到肯定回答的是若干新的 Hopf 代数类，Brown 的综述把它们与原文已列的几类一起列为「已得到肯定回答的类」：特征 0 代数闭域上 GK 维数有限的连通 Hopf 代数（Zhuang 2013）及连通分次的情形（Brown–Gilmartin–Zhang 2019）、以及把原文已知的量子函数代数 O_q(G) 推广到它的任意 Hopf 商（Yakimov 2014）等。这些是「对更多的 Hopf 代数类成立」，按规程算进展，不算部分解决；整篇记未解决。

**目前进展到哪一步**：得到肯定回答的类（Brown 2026 年综述的定理 3.4）：仿射诺特 PI Hopf 代数（Wu–Zhang 2003）、有限维 Lie 代数的包络代数、量子包络代数、多循环-有限群的群代数、量子函数代数 O_q(G) 本身、满足一个滤过条件 (F) 的 Hopf 代数（Lu–Wu–Zhang），这几类原文已经列出；成书后新增的有：特征 0 代数闭域上 GK 维数有限的连通 Hopf 代数（Zhuang 2013，它们是 AS 正则的诺特整环；「部分解决」主要依据这一类）、q 非单位根时 O_q(G) 的任意 Hopf 商且不限基域（Yakimov 2014，是对原文第 (3) 条的推广）、作为代数连通分次且 GK 维数有限的 Hopf 代数（Brown–Gilmartin–Zhang 2019）、「已知类型」的余交换诺特 Hopf 代数 U(g)#T（证明用到 Le Meur 2019 年的冲积结果），以及有限维 Lie 超代数包络代数的两种玻色化（所引论文尚在准备中）。2026 年 9 月的预印本又证明一类大量子群及其 Borel 部分是诺特仿射 AS-Gorenstein Hopf 代数。相邻的推广：弱 Hopf 代数在「是仿射中心上的有限模」时有对应结论（Rogalski–Won–Zhang 2021、2025），但那不是原文问的 Hopf 代数的一般情形。仍然开放：任意诺特 Hopf 代数的情形；连「诺特 Hopf 代数是否都是仿射的」也还不知道。没有查到反例，也没有查到声称解决一般情形的论文或预印本。

**来源**

- [K. A. Brown: Report on AS-Gorenstein Hopf algebras (arXiv:2605.00774v1，2026-05-01)](https://arxiv.org/pdf/2605.00774)（2026）：问题的提出者 2026 年 5 月的综述：原问题 30 年后仍然开放。
  > questions are listed, additional to the original question, which itself remains open after 30 years.
- [K. A. Brown: Report on AS-Gorenstein Hopf algebras (arXiv:2605.00774v1，2026-05-01)](https://arxiv.org/pdf/2605.00774)（2026）：综述里对这个问题的精确表述（比原文多要求 Auslander–Gorenstein）。
  > Question 1.1. Let K be a field H be a noetherian Hopf K-algebra. Is H Auslander- Gorenstein and AS-Gorenstein?
- [K. A. Brown: Report on AS-Gorenstein Hopf algebras (arXiv:2605.00774v1，2026-05-01)](https://arxiv.org/pdf/2605.00774)（2026）：综述把定理 3.4 所列各类明确称为对这个问题已得到肯定回答的类。
  > The heart of §3 is Theorem 3.4, providing a list of classes of Hopf algebras for which positive answers to Question 1.1 have been obtained
- [K. A. Brown: Report on AS-Gorenstein Hopf algebras (arXiv:2605.00774v1，2026-05-01)](https://arxiv.org/pdf/2605.00774)（2026）：定理 3.4(vii)：成书后新增的一类，GK 维数有限的连通 Hopf 代数是 AS 正则的。
  > (vii) Assume that K is algebraically closed of characteristic 0, and let H be a connected Hopf K-algebra with GKdim(H) = ℓ < ∞. Then: (a) ℓ ∈ Z≥0 and H is a noetherian domain with gldim(H) = ℓ and Kdim(H) ≤ ℓ; (b) H is Auslander regular and GK-Cohen Macaulay; (c) H is AS-regular.
- [K. A. Brown: Report on AS-Gorenstein Hopf algebras (arXiv:2605.00774v1，2026-05-01)](https://arxiv.org/pdf/2605.00774)（2026）：(vii) 的出处是 Zhuang（J. London Math. Soc. 2013）。
  > (vii) Parts (a) and (b) are results of Zhuang [81, Corollary 6.10]. Part (c) follows from (a), (b) and Lemma 2.5(iv).
- [K. A. Brown: Report on AS-Gorenstein Hopf algebras (arXiv:2605.00774v1，2026-05-01)](https://arxiv.org/pdf/2605.00774)（2026）：定理 3.4(vi)：量子函数代数的任意 Hopf 商都是 AS-Gorenstein 的；综述注明出处是 Yakimov 2014 年的专著。
  > let I be a Hopf ideal of Oq (G). Then Oq (G)/I is Auslander Gorenstein, GK-Cohen Macaulay and AS-Gorenstein.
- [Brown, Gilmartin, Zhang: Connected (graded) Hopf algebras (arXiv:1601.06687；Trans. Amer. Math. Soc. 372, 2019)](https://arxiv.org/abs/1601.06687)（2019）：一手来源：连通分次、GK 维数有限的 Hopf 代数是诺特整环且 AS 正则（成书后的新类）。
  > It is shown that if the Hopf algebra H is a connected graded algebra of finite Gel'fand-Kirillov dimension n, then H is a noetherian domain which is Cohen-Macaulay, Artin-Schelter regular and Auslander regular of global dimension n.
- [Rogalski, Won, Zhang: Homological Integrals for Weak Hopf Algebras (arXiv:2504.03057；J. Algebra 692, 2026)](https://arxiv.org/pdf/2504.03057)（2025）：2025 年（原文撰稿人之一张坚参与）：仍作为猜想表述，已知成立的例子举的是仿射诺特 PI 情形。
  > Brown and Goodearl conjectured that all noetherian Hopf algebras are AS Gorenstein. This is known to be true, for example, when H is an affine noetherian polynomial identity (PI) algebra, by work of Wu and third-named author [15].
- [Zhu: Artin-Schelter Gorenstein property of Hopf Galois extensions (arXiv:2501.02828；J. Pure Appl. Algebra 229, 2025)](https://arxiv.org/pdf/2501.02828)（2025）：2025 年发表的论文：把该猜想的确认当作尚未实现的事来谈。
  > A confirmation of the Brown-Goodearl conjecture (Conjecture 0.1) would significantly ad- vance the resolution of Question 0.6
- [Huang, Qi, Wu, Zhu: Homological properties of quantum groups governed by small quantum groups (arXiv:2609.08205)](https://arxiv.org/pdf/2609.08205)（2026）：2026 年 9 月（原文撰稿人之一吴泉水参与）：PI 情形已由 Wu–Zhang 解决，一般情形仍表述为猜想。
  > By [WZ03, Theorem 0.2 (1)], any noetherian affine PI Hopf algebra is AS-Gorenstein, which answers [Bro98, Question A] affirmatively. Now the Brown-Goodearl conjecture as- serts that every noetherian Hopf algebra is AS-Gorenstein.
- [Huang, Qi, Wu, Zhu: Homological properties of quantum groups governed by small quantum groups (arXiv:2609.08205)](https://arxiv.org/pdf/2609.08205)（2026）：2026 年 9 月预印本（原文撰稿人之一吴泉水参与）：在一个条件下，大量子群是诺特仿射 AS-Gorenstein Hopf 代数。
  > (a) The large quantum group Uq is a noetherian affine AS-Gorenstein Hopf algebra of injective dimension 2|O+q | + 2θ = |Oq | + 2θ. (b) The large quantized Borel algebra
- [K. A. Brown: Report on AS-Gorenstein Hopf algebras (arXiv:2605.00774v1，2026-05-01)](https://arxiv.org/pdf/2605.00774)（2026）：相关的更基本的问题（诺特 Hopf 代数是否都是仿射的）也还开放。
  > it is currently an open question whether every noetherian Hopf algebra is affine, even for PI Hopf algebras.

备注：0) 2026-12-25 改记：partially_solved → unsolved。跨家族盲审（Gemini，2026-12-25）判 unsolved，与本条备注第 1 点预留的另一种记法一致。采纳：规程的检验是：要指得出一个原文点名或文献里有自己名字的命题成了定理；「又对几类对象成立」是进展，不算部分解决。 1) 判定口径：一般问题仍开放，这一点证据充分（提出者本人 2026 年的综述）。记 partially_solved 而不是 unsolved，依据是 013 的先例：成书之后有新的 Hopf 代数类被证明满足结论，且综述把它们明确列为对该问题的肯定回答。原文成书时已列了六类已知情形并说一般情形未解决，所以如果主会话把「新增特例类」只算进展，本条应改记 unsolved；两种记法下面的事实不变。2) 重名问题：没有采用群上同调里另一个也叫 Brown 问题的结果；这里所有来源说的都是诺特 Hopf 代数。3) 原文的提法（引自 Brown 2007 年综述的 Question E）只问 AS-Gorenstein；Brown 2026 年综述的 Question 1.1 同时问 Auslander–Gorenstein，是更强的版本。4) 弱 Hopf 代数的结果（Rogalski–Won–Zhang 2021 的论文题目就叫「对模有限弱 Hopf 代数证明 Brown–Goodearl 猜想」）是推广到另一类对象，而且限于中心上有限的情形，没有算作原问题的部分解决。5) Zhuang 2013 和 Yakimov 2014 的原文没有抓到（OpenAlex 限流），这两条依据的是 Brown 综述里的定理陈述和出处说明；Yakimov 一条的出处在综述证明部分写作 [78, Theorem 9.4]，文献 [78] 是 Mem. Amer. Math. Soc. 229 (2014)。Brown 在脚注里说 O_q(G) 对任意 q 的某些细节（GK 维数的确切值、整体维数有限）在文献里是否写全，他本人不确定。6) Huang–Qi–Wu–Zhu 一条引的是推论 4.13，它的前提是编织矩阵满足文中的条件 (FCC)。7) 2024–2026 专项检索没有见到声称解决一般情形或给出反例的稿件。9) Rogalski–Won–Zhang 一条按 arXiv 贴出年份记 2025，Brown 综述的文献表显示它已发表于 J. Algebra 692 (2026)。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/020.json`](../data/status/math/020.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
