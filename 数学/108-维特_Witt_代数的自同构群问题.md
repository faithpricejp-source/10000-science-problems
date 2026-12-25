# 维特 (Witt) 代数的自同构群问题

Problem on Automorphism Groups of Witt Algebras

《10000 个科学难题·数学卷》第 108 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

n 个变量的多项式可以沿各个方向求导，所有这样的「多项式向量场」组成一个无限维的李代数，叫 Witt 代数 W_n。原文问它有哪些对称（自同构），并说 n ≥ 2 时没有解决、也没有进展。其实答案在成书前就有：Rudakov 1986 年已得出，W_n 的每个对称都来自多项式变量的一次可逆代换，只是证明写成详细的概要，原文没有提到。成书后 Bavula、Kraft 与 Regeta 等人又给出完整的短证明。按本库现行规则，成书前已有的答案不算成书后解决，所以这里记「未解决」，并不表示今天还不知道答案。原文另外提到一个更强的猜想：W_n 的任何非零自同态都是自同构。它与雅可比猜想紧密相连，n = 2 时仍开放；n ≥ 3 时，2026 年雅可比猜想的反例提供了否定它的证据，但还没有经评审的论文写明。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Aut W_n = ?（n ≥ 2；成书前已有答案） | 未解决 | 成书前已有答案：Aut W_n 与多项式代数的自同构群 Aut C[x_1,…,x_n] 典范同构，即每个李代数自同构都由一个多项式自同构诱导。Bavula 在 2016 年上线的论文里写明这个结果属于 Rudakov（1986），原文给的是详细的证明概要。所以这里的 unsolved 只表示按现行规则没有成书后的新解决可记。成书后发生的是：Bavula（2013 年贴出，2017 年发表）给出短的完整证明；Kraft 与 Regeta（2014 年贴出，2017 年发表于 JEMS）给出另一个短证明，并推广到散度为常数、散度为零的向量场；原文作者苏育才与 Jianzhi Han 2015 年的预印本也独立证明同一同构，并写出 Aut W_2 的一组生成元。仍不清楚的是另一个问题：n ≥ 3 时多项式自同构群本身由什么生成。 |
| W_n 的任一非零自同态都是自同构（文献 [5] 即赵开明 1998 年的猜想） | 未解决 | n = 2 仍开放：Han 与苏育才 2015 年的预印本证明这个猜想与雅可比猜想等价，而平面雅可比猜想没有解决。n = 1 时成立（文献归于 Du 2004，成书前）。n ≥ 3 时有否定的证据：2026 年 7 月三维雅可比猜想被 Alpöge 公布的显式反例否定（见 math-083）；Tang 2026 年 11 月下旬贴出的预印本据此写出 W_n（n ≥ 3）到自身的一个单同态，像是真子代数。这份稿件只有约四周，没有形式化，也没有点名这个猜想，所以现在不记解决声称。 |

**目前进展到哪一步**：（1）自同构群：答案是 Aut W_n ≅ Aut C[x_1,…,x_n]，Rudakov 1986 年已得出，成书后至少有三份完整证明，其中两份发表在评审期刊。n = 2 时 Aut W_2 的生成元已经写出；n ≥ 3 时多项式自同构群本身的结构仍未决。（2）自同态猜想：n = 2 与平面雅可比猜想等价，仍开放。n ≥ 3 时，Tang 2026 年 11 月下旬的预印本用三维雅可比反例造出 W_n 到自身的一个不满的单同态；还缺评审或独立核对，也缺明说「该猜想不成立」的文献。（3）一维的推广：Buzaglo 与 Ingalls 2026 年 6 月的预印本证明，光滑仿射曲线上的向量场李代数都有「非零自同态即自同构」的性质，只有去掉一点的直线（完整 Witt 代数）例外。

**来源**

- [Bavula: The group of automorphisms of the Lie algebra of derivations of a field of rational functions (Glasgow Math. J. 59, 2017；2016-06-10 上线)](https://cambridge.org/core/services/aop-cambridge-core/content/view/9418EFA52A36B77DD25383035BBAC85C/S0017089516000306a.pdf/group_of_automorphisms_of_the_lie_algebra_of_derivations_of_a_field_of_rational_functions.pdf)（2016）：基线：上一行的定理 1.1 正是 Aut_Lie(Der P_n) = Aut(P_n)；文献 [10] 是 Rudakov 1986 年的论文。
  > The above result is due to Rudakov [10] where a detailed sketch of a proof is given
- [Bavula: The group of automorphisms of the Lie algebra of derivations of a polynomial algebra (J. Algebra Appl. 16, 2017; arXiv:1304.3836)](https://arxiv.org/abs/1304.3836)（2013）：成书后的完整证明，覆盖一切 n。
  > over a field of characteristic zero is canonically isomorphic to the the group of automorphisms of the polynomial algebra
- [Kraft, Regeta: Automorphisms of the Lie algebra of vector fields on affine n-space (J. Eur. Math. Soc. 2017；引自 arXiv:1402.5012v1，2014-02-20)](https://arxiv.org/pdf/1402.5012)（2014）：另一组作者独立给出短证明；该句说的是 Ad: Aut(A^n) → Aut_Lie(Vec(A^n)) 是同构，并归于 Bavula。
  > is an isomorphism. We will give a short proof in section 3.
- [Han, Su: Automorphism groups of Witt algebras (arXiv:1502.01441v1，2015-02-05；作者之一是原文作者苏育才)](https://arxiv.org/pdf/1502.01441)（2015）：原文作者 2015 年仍说未决，没有提到 Rudakov；也写明 n≥3 的多项式自同构群本身未决。
  > It is well-known that Aut An for n ≥ 3 and Aut Wn for n ≥ 2 are open.
- [Han, Su: Automorphism groups of Witt algebras (arXiv:1502.01441v1，2015-02-05；作者之一是原文作者苏育才)](https://arxiv.org/pdf/1502.01441)（2015）：定理 1.1(1)：自同态猜想与雅可比猜想等价。
  > The Jacobi conjecture is equivalent to the Witt algebra’s conjecture.
- [Qiyue Tang: Counterexamples to Kac's conjecture on dense simple subalgebras (hexagon:2611.01184v1，2026-11，预印本)](https://hexagonmath.org/pdf/2611.01184v1)（2026）：把三维雅可比反例拉回到向量场上，得到 W_n（n≥3）的真子代数；附录 B 说明它与 W_n 同构。
  > give proper dense simple subalgebras of Wn , Sn for n ≥ 3
- [Qiyue Tang: Counterexamples to Kac's conjecture on dense simple subalgebras (hexagon:2611.01184v1，2026-11，预印本)](https://hexagonmath.org/pdf/2611.01184v1)（2026）：命题 B.1：W_n 同构于自己的真子代数，即有不满的非零自同态，自同态猜想在 n≥3 不成立。
  > Each subalgebra is isomorphic to its ambient algebra.
- [Adamus, Hajto: On the Jung-van der Kulk decomposition into Pascal finite factors, Rev. Mat. Complut.（2026-11-12 出版）](https://link.springer.com/article/10.1007/s13163-026-00611-6)（2026）：n=2 的情形仍开放；同段还写明 n≥3 每个维数都有反例。
  > The Jacobian Conjecture in dimension 2 remains open.
- [Buzaglo, Ingalls: Lie subalgebras of vector fields on curves (arXiv:2606.21748v1，2026-06-19)](https://arxiv.org/html/2606.21748)（2026）：该句主语是一元的 W_1：非零自同态都是自同构，n=1 时猜想成立。
  > satisfies the Dixmier property. This was shown in [Du04] and [BB25b, Corollary 4.4].

备注：主会话回收时的说明（2026-12-25）：math-107 已改记已解决，因为那里的答案是成书之后（2009 年 6 月）才贴出的；本篇第一条的答案（Rudakov 1986）在成书前，两篇不再同样处理，本篇仍按「成书前已有答案」记未解决，已列入拍板清单。
「成书前已有答案」：第一条若按今天有没有公认答案判是 solved，整篇会随之变成「部分解决」；若再认为第二条是背景、不必单列，整篇就是 solved。现行规则下记 unsolved。它与 math-107 形状相同，两篇按同一规则处理，要改应一起改。
基线的依据与限度：说答案属于 Rudakov 1986 的是 Bavula 的评审论文；Rudakov 原文（Funktsional. Anal. i Prilozhen. 20:1, 83–84）只见到题录，没有读到正文，Springer 返回 503。Bavula 说那里给的是「详细的证明概要」。若认为概要不算证明，完整证明就在成书后（2013–2017 年，两组作者，均已在评审期刊发表），这一条应改 solved，整篇为部分解决；这是最容易被反对的一点。原文作者 2015 年仍说未决，Bavula 2013 年首稿与 Kraft–Regeta 2014 年预印本也没有提 Rudakov，说明 1986 年的结果当时少有人知道。另外 Siebert 1996 年和 Grabowski 1978 年关于「向量场李代数决定代数簇」的定理很可能也蕴含这个答案，没有读到原文，未采用。
两种读法：若「Aut W_n = ?」要求写出生成元，n≥3 时归结为多项式自同构群的结构，仍未解决；这种读法也是 unsolved。
第二条为什么单列：它是原文明写的「猜想」，说的就是 W_n 的自同态，与题目直接有关；但原文把它放在括号里，用来说明与雅可比猜想的联系，若看作背景而不单列，整篇状态不变。
第二条为什么不记 claimed 或 solved：赵开明 1998 年的定理（猜想推出雅可比猜想，原文已引）加上 n≥3 的雅可比反例（math-083 记 solved），逻辑上就否定了照字面对一切 n 陈述的猜想。这一步是核查者自己的推断，未经人核对，不据此改档；明写构造的只有 Tang 的预印本（检索结果标的日期是 2026-11-27），属近几周的纯文字预印本，也不记 claimed。若两者都放宽，这一条是 solved（否定），整篇变成部分解决。
利益关系：三维雅可比反例由 Anthropic 员工 Alpöge 公布，归于 Anthropic 的模型 Claude Fable 5，核查者也是 Claude；第二条的判定请以别家模型的二审和一手来源为准。
原文说 W_n 的 ad 局部有限元集「无法确定」，这是对困难的解释，不单列；Bavula 与 Kraft–Regeta 的证明绕开了它。
Bavula 那篇 Glasgow Math. J. 论文的证据网址是出版商的 PDF 直链，因为文章页只有摘要，没有所引的那句话。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/108.json`](../data/status/math/108.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
