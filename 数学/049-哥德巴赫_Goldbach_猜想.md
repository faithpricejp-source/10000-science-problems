# 哥德巴赫 (Goldbach) 猜想

Goldbach Conjecture

《10000 个科学难题·数学卷》第 49 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

原文讲两个猜想。猜想 I（每个不小于 9 的奇数是三个奇素数之和，即「弱哥德巴赫猜想」）成书时只对充分大的奇数证明，离计算机能验证的范围差得很远；2013 年 Helfgott 把这段空档补上，给出对全部奇数成立的完整证明，现在同行评审的论文都把它当定理引用。猜想 II（每个不小于 6 的偶数是两个奇素数之和，通常说的「哥德巴赫猜想」）仍然没有证明，2026 年 12 月的论文还明确写它开放。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 猜想 I：弱（三元）哥德巴赫猜想 | 已解决 | Harald Helfgott 2013 年证明。方法是圆法：把表示个数写成单位圆上的积分，分成主弧和余弧，用大筛法和指数和估计把误差压到足够小，使结论对约 10²⁷ 以上的奇数都成立；其下的奇数由他与 Platt 用计算机验证到 8.875×10³⁰，两段重叠。证明不依赖广义黎曼猜想，也覆盖「三个奇素数」这一较强的写法。书稿 2015 年被 Annals of Mathematics Studies 接受，作者之后一直在修改，专著尚未出版；但同行评审的论文（如 Bordignon、Johnston、Starichkova，2025 年发表）已把它列为定理。2026 年 11 月 Reams 与 Helfgott 又完成了 Lean 形式化，其中两项已发表的数值验证作为前提引入。 |
| 猜想 II：哥德巴赫猜想（二元） | 未解决 | 仍然开放。已验证到 4×10¹⁸。(1+2) 的「充分大」先被 Bordignon、Johnston、Starichkova 做成显式下界 exp(exp(32.7))；2026 年 12 月 Li 与 Shen 等人的预印本声称在广义黎曼猜想（当时刚有 Lean 证明，未正式发表）之下对全部不小于 4 的偶数成立。他们自己写明「1+1」仍未解决。 |

**目前进展到哪一步**：猜想 II 的进展：（1）(1+2) 从「充分大」推进到显式范围。无条件结果是大于 exp(exp(32.7)) 的偶数；2026 年 12 月两组预印本（Li–Shen；Our Goldbach 社区）把它推到不小于 4 的全部偶数，但用到广义黎曼猜想，而这个猜想目前只有 Alpöge 2026 年 11 月的 Lean 证明，没有正式发表（见 math-057）。（2）例外集合：2026 年 12 月 Droll 的预印本（正文主要由 AI 写成，平台标注作者只理解一部分）声称不超过 X 的例外偶数至多约 X 的 0.129 次方个，同样用到广义黎曼猜想。（3）数值验证到 4×10¹⁸。（4）没有查到够格的「猜想 II 已证明」的声称；OpenAI 2026 年的稿件目录里只有 Ostmann 的「逆哥德巴赫」问题，那是另一个问题。原文顺带提到的孪生素数和 x²+1 素数两个问题也都没有解决；前者成书后的里程碑是张益唐 2013 年证明有无穷多对素数相差不超过 7000 万，后来压到 246。

**来源**

- [Helfgott: The ternary Goldbach conjecture is true (arXiv:1312.7748)](https://arxiv.org/abs/1312.7748)（2013）：一手来源：弱哥德巴赫猜想的证明。
  > The ternary Goldbach conjecture, or three-primes problem, asserts that every odd integer $n$ greater than $5$ is the sum of three primes. The present paper proves this conjecture.
- [Helfgott, Platt: Numerical Verification of the Ternary Goldbach Conjecture up to 8.875e30 (arXiv:1305.3062)](https://arxiv.org/abs/1305.3062)（2013）：有限范围由计算机验证。
  > We describe a computation that confirms the ternary Goldbach Conjecture up to 8,875,694,145,621,773,516,800,000,000,000 (>8.875e30).
- [Helfgott: The ternary Goldbach problem（书稿，arXiv:1501.05438v2）](https://arxiv.org/pdf/1501.05438)（2015）：书稿第 1 章：2013 年 5 月先证到 10²⁹ 以上，同年 12 月降到 10²⁷；其下由计算机验证，合起来对全部奇数成立（引文前半句是「此前已用计算机验证到 8.8×10³⁰」）。
  > this established the conjecture for all odd numbers n.
- [Bordignon, Johnston, Starichkova: An explicit version of Chen's theorem and the linear sieve (Int. J. Number Theory 21 (2025), 2497–2572；读到的是 arXiv v6，文内日期 2025-09-13)](https://arxiv.org/pdf/2207.09452)（2025）：同行评审刊物上的论文把猜想 I 当作定理。
  > Goldbach’s weak conjecture, also known as the ternary Goldbach problem, is a proved result.
- [Wikipedia: Goldbach's weak conjecture](https://en.wikipedia.org/wiki/Goldbach%27s_weak_conjecture)（2026）：证明已被数学界接受；专著 2015 年被接受后仍在修改。
  > The proof is accepted by the mathematical community. A manuscript containing the complete proof was accepted for publication in the Annals of Mathematics Studies series in 2015, although Helfgott subsequently undertook extensive revisions and further refereeing before publication.
- [Wikipedia: Goldbach's weak conjecture](https://en.wikipedia.org/wiki/Goldbach%27s_weak_conjecture)（2026）：也覆盖「三个奇素数」这一原文所用的写法。
  > Helfgott's proof covers both versions of the conjecture.
- [MathWorld: Weak Goldbach Conjecture](https://mathworld.wolfram.com/WeakGoldbachConjecture.html)（2026）：证明不依赖广义黎曼猜想。
  > This is an unconditional result and does not assume the generalized Riemann hypothesis.
- [MathWorld: Weak Goldbach Conjecture](https://mathworld.wolfram.com/WeakGoldbachConjecture.html)（2026）：2026 年的 Lean 形式化，以两项数值验证为前提。
  > Reams and Helfgott (2026) reported an AI-assisted formalization of Helfgott's proof in Lean 4. The main formal theorem takes two published numerical verifications as explicit hypotheses
- [Our Goldbach 社区: Massively Collaborative Mathematics in the AI Era (arXiv:2612.38135)](https://arxiv.org/html/2612.38135)（2026）：2026 年 12 月 23 日：猜想 II 仍然开放。
  > Our community opened around Goldbach’s conjecture, which remains open, and now works on 22 named open problems
- [Li, Shen: The global 1 + 2 Goldbach conjecture (arXiv:2612.02559v2)](https://arxiv.org/pdf/2612.02559)（2026）：声称把 (1+2) 推到全部偶数的作者自己写明：剩下的 1+1（即猜想 II）未解决。
  > Among the 1 + k problems with k a positive integer, only 1 + 1 remains.
- [Li, Shen: The global 1 + 2 Goldbach conjecture (arXiv:2612.02559v2)](https://arxiv.org/pdf/2612.02559)（2026）：(1+2) 对全部偶数的声称，用到广义黎曼猜想。
  > with the help of AI and the generalised Riemann hypothesis for Dirichlet L-functions, we count ourselves fortunate to bring the 1 + 2 problem to a close for all even integers N ≥ 4
- [Bordignon, Johnston, Starichkova: An explicit version of Chen's theorem and the linear sieve（摘要）](https://arxiv.org/abs/2207.09452)（2022）：(1+2) 的无条件显式版本。
  > we prove that every even integer larger than $\exp (\exp (32.7))$ can be written as the sum of a prime and the product of at most two primes.
- [Droll: Goldbach's conjecture holds for all but O(X^0.129) even numbers up to X (hexagon:2611.01394v1)](https://hexagonmath.org/2611.01394v1)（2026）：例外集合的新上界，用到广义黎曼猜想。
  > The proofs use the Riemann hypothesis for Dirichlet L-functions as a theorem (it has a formal proof) and are formalized in Lean 4.
- [Wikipedia: Landau's problems](https://en.wikipedia.org/wiki/Landau%27s_problems)（2026）：哥德巴赫猜想、孪生素数、n²+1 素数等四个问题到 2026 年都未解决。
  > As of 2026, all four problems are unresolved.
- [Wikipedia: Landau's problems](https://en.wikipedia.org/wiki/Landau%27s_problems)（2026）：孪生素数方向成书后的里程碑。
  > In 2013 Yitang Zhang showed that there are infinitely many prime pairs with gap bounded by 70 million, and this result has been improved to gaps of length 246
- [Wikipedia: Goldbach's conjecture](https://en.wikipedia.org/wiki/Goldbach%27s_conjecture)（2026）：猜想 II 仍未证明（原句前半说已验证到 4×10¹⁸）。
  > but remains unproven despite considerable effort.

备注：猜想 I 判 solved 的依据是「作者以外的人在同行评审刊物上的论文里把它当作已成立的结果引用」（Bordignon 等，Int. J. Number Theory 2025；刊名、卷页取自 arXiv:2612.02559 的文献表），不是 Helfgott 自己的专著，专著到 2026 年还没有出版。原文写的是「不小于 9 的奇数、三个奇素数」，Helfgott 摘要写的是「大于 5 的奇数、三个素数」，两者的差别由维基百科和 MathWorld 确认已被覆盖。原文没有说孪生素数猜想和 x²+1 问题「还没做到」，它们是作为受影响的旁例提到的，所以没有立子问题，只在进展里写现状。Lean 形式化的消息另见 Quanta 2026-11-11 的报道，与 MathWorld 一致；报道说形式化「已验证」，MathWorld 说明它以两项数值验证为前提，以后者为准。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/049.json`](../data/status/math/049.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
