# 关于有限域上代数曲线点数的 Drinfeld-Vladt 界

The Drinfeld-Vladt Bound on Numbers of Points of Algebraic Curves over Finite Fields

《10000 个科学难题·数学卷》第 53 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

原文问：有限域 F_q 上的曲线，亏格趋于无穷时「点数除以亏格」的上极限 A(q)（现称 Ihara 常数）等于多少。q 是平方数时早已知道 A(q)=√q−1；q 是素数的奇数次方幂时，原文说确切值未知。到 2026 年 10 月仍然没有任何一个非平方数 q 的 A(q) 被定出来，最好的上界也还是 1983 年的 Drinfeld–Vladut 界 √q−1，成书后的进展都是把下界往上推。

**目前进展到哪一步**：上界没有动过，仍是 √q−1。下界的推进：（1）q=p^(2m+1)、m≥1（素数的三次以上奇次幂）：Bassa、Beelen、Garcia、Stichtenoth 2012 年用与 Drinfeld 模簇有关的递归函数域塔，给出 A(q) ≥ 2(p^(m+1)−1)/(p+1+ζ)，其中 ζ=(p−1)/(p^m−1)；p^5 及更高的奇次幂上比此前所有下界都有大幅改进，p^3 上与 Zink 1985 年的界相同。最小的未知非素数情形是 q=8，只知 3/2 ≤ A(8) ≤ √8−1≈1.828。（2）q 是素数：最难，主要还是靠原文提到的 Serre 类域塔方法。Duursma 和 Mak 2013 年给出 A(2)≥0.316999、A(3)≥0.492876；2026 年 10 月 Ma、Xing（邢朝平）、Xing 的预印本推到 A(2)≥0.317779、A(3)≥0.496074，并指出 2013 年论文里 A(3) 那一步有缺口。Drinfeld–Vladut 界在 q=2 时约为 0.414，在 q=3 时约为 0.732，差距仍大。2020 年 Bassa 和 Ritzenthaler 在素数域上造出显式的好的递归塔（2022 年综述说这是唯一已知的一例），但数值不如类域塔。原文末尾还提到构造达到 Weil 上界的极大曲线，说它是「感兴趣的问题」，没有给出判据；这方面仍在逐类找显式方程，2026 年 12 月有预印本宣布证明了关于极大曲线亏格的 Korchmáros–Torres 猜想。

**来源**

- [Ma, Xing, Xing: Zassenhaus Filtrations and Golod-Shafarevich Methods for Ihara Constants (arXiv:2610.33649v2)](https://arxiv.org/pdf/2610.33649)（2026）：到 2026 年 10 月，任何非平方数 q 的 A(q) 确切值仍未知，即原文所问的情形全部开放。
  > For any non-square q, the exact value of A(q) is still unknown.
- [Ma, Xing, Xing: Zassenhaus Filtrations and Golod-Shafarevich Methods for Ihara Constants (arXiv:2610.33649v2)](https://arxiv.org/pdf/2610.33649)（2026）：确定 A(q) 的确切值仍是主要的公开问题。
  > The main open problem of determining its exact value and obtaining better bounds
- [Ma, Xing, Xing: Zassenhaus Filtrations and Golod-Shafarevich Methods for Ihara Constants (arXiv:2610.33649v2)](https://arxiv.org/pdf/2610.33649)（2026）：q=2、3 的最新下界（预印本）。
  > Theorem 1.2. The Ihara constants A(2) and A(3) are lower bounded by A(2) ≥ 0.317779 · · · and A(3) ≥ 0.496074 · · · .
- [Ma, Xing, Xing: Zassenhaus Filtrations and Golod-Shafarevich Methods for Ihara Constants (arXiv:2610.33649v2)](https://arxiv.org/pdf/2610.33649)（2026）：成书后、2026 年之前 q=2、3 的最好下界（Duursma–Mak 2013）。
  > In 2013, Duursma and Mak [10] summarized the Kuhnt’s idea and obtained the improved lower bounds A(2) ≥ 0.316999 · · · and A(3) ≥ 0.492876 · · · .
- [Ma, Xing, Xing: Zassenhaus Filtrations and Golod-Shafarevich Methods for Ihara Constants (arXiv:2610.33649v2)](https://arxiv.org/pdf/2610.33649)（2026）：2013 年 Duursma–Mak 的 A(3) 下界证明里被指出有缺口。
  > Moreover, we note a gap in [10, Proposition 5.6], which may lead to a smaller lower bound for A(3) than 0.492876 · · · .
- [Beelen: A survey on recursive towers and Ihara's constant (arXiv:2203.03310v1)](https://arxiv.org/pdf/2203.03310)（2022）：2022 年的专家综述：q 非平方数时确切值未知，Drinfeld–Vladut 界仍是最好的上界。
  > For all other values of q, the precise value of Ihara’s constant is not known to this date. The Drinfeld–Vladut bound is the best upper bound for A(q) currently known.
- [Beelen: A survey on recursive towers and Ihara's constant (arXiv:2203.03310v1)](https://arxiv.org/pdf/2203.03310)（2022）：最小的未知非素数情形 q=8 的最好下界。
  > Zink’s bound A(8) ≥ 3/2 is currently the best known lower bound for A(8)
- [Beelen: A survey on recursive towers and Ihara's constant (arXiv:2203.03310v1)](https://arxiv.org/pdf/2203.03310)（2022）：素数域上唯一已知的好的递归塔（Bassa–Ritzenthaler 2020）。
  > The tower is interesting on its own right, since it is the only known example of a recursive, good tower over a prime field.
- [Bassa, Beelen, Garcia, Stichtenoth: Towers of Function Fields over Non-prime Finite Fields (arXiv:1202.5922)](https://arxiv.org/abs/1202.5922)（2012）：成书后最大的一步：素数的五次以上奇次幂上，下界大幅改进。
  > Thus we obtain a substantial improvement on all known lower bounds for Ihara's quantity $A(\ell)$, for $\ell = p^n$ with $p$ prime and $n>3$ odd.
- [Tafazolian: A proof of the Korchmáros–Torres conjecture on the genus of maximal curves (arXiv:2612.02651)](https://arxiv.org/abs/2612.02651)（2026）：极大曲线方面 2026 年的进展（预印本，未经评审）。
  > We prove the Korchmáros--Torres conjecture on the genus of maximal curves over finite fields.

备注：按规程「界有改进但没有闭合任何一个陈述出来的问题」记 unsolved；没有哪个非平方数 q 的值成为定理，所以不算部分解决。没有查到声称定出某个非平方数 q 的 A(q) 的稿件。极大曲线那一段原文只说「也是信息应用领域中感兴趣的问题」，没有说哪件事还没做到，按规程不立子问题，进展写进 frontier。Drinfeld–Vladut 界在 q=2、3 的数值 0.414、0.732 是我用 √q−1 算的。A(p^3) 与 Zink 界相同是把公式代 m=1 算出的：2(p²−1)/(p+2)。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/053.json`](../data/status/math/053.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
