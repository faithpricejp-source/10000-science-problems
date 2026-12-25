# 岩泽 (Iwasawa) 理论的主猜想

The Main Conjecture of Iwasawa Theory

《10000 个科学难题·数学卷》第 62 篇。原文不在本仓库，下面是核查记录。

> **现状**：开放方向（无明确判据）（核查日期 2026-12-25，把握 medium）

题名里的岩泽主猜想（分圆域的理想类群和分圆单位给出同一个特征多项式）在成书前已经解决：Mazur 与 Wiles 1983 年证明，Rubin 又给了新证明，并证了虚二次域的版本。原文只说「其他形式的主猜想依旧是研究热点」，没有指明哪一条还没证明，所以这篇按研究方向记。成书后进展很大：全实域的非交换版本在一个附加假设下成立，有理数域上椭圆曲线和模形式的主猜想在很宽的条件下得到证明；但更一般的对象多数只证了「一个方向的整除」，2026 年底的论文仍停在这一步。

**目前进展到哪一步**：（1）全实域：Kakde 2010 年的预印本对奇素数 p 证明了非交换岩泽理论的主猜想，前提是某个 μ 不变量为零；Johnston 与 Nickel 2020 年对伽罗瓦群的 Sylow p 子群为交换群的一维扩张去掉了这个前提。（2）椭圆曲线与模形式：Skinner 与 Urban 2014 年发表的工作对一大类模形式证明了若干情形；Burungale、Castella、Skinner（2025 年发表于 IMRN）对有理数域上的椭圆曲线，在 p 为好的寻常素数且 E[p] 不可约时，证明分圆和反分圆两种主猜想，去掉了以往对分歧的假设；Burungale、Skinner、Tian、Wan 2024 年的预印本对半稳定椭圆曲线证明了超奇异素数处的主猜想，即 Kobayashi 2002 年的猜想；Fouquet 与 Wan 2021 年的预印本对一般权的模形式、p 处任意约化类型证明了加藤和也的分圆主猜想，条件是剩余伽罗瓦表示满足温和假设。（3）更高维的对象：Loeffler 与 Zerbes 对亏格 2 的 Siegel 模形式（GSp(4)）只得到主猜想的一个包含关系，论文 2026 年正式发表。（4）最新情况：2026 年 11 月和 12 月的两份预印本研究反分圆主猜想的潜在寻常、非寻常情形，都只证了一个方向的整除；同年 11 月另一份预印本对复三次域的分圆扩张证明了联系 Stark 单位与理想类群的主猜想。对照成书时：当时原文列出已证的只有分圆域和虚二次域；现在有理数域上的椭圆曲线，在好的寻常素数处（E[p] 不可约）和半稳定曲线的超奇异素数处都有了证明，后者还只是预印本；一般 motive 的主猜想没有查到证明。

**来源**

- [Wikipedia: Main conjecture of Iwasawa theory](https://en.wikipedia.org/wiki/Main_conjecture_of_Iwasawa_theory)（2026）：题名所说的经典主猜想（分圆域）在成书前已由 Mazur 与 Wiles 证明。
  > the main conjecture of Iwasawa theory is a deep relationship between p-adic L-functions and ideal class groups of cyclotomic fields, proved by Kenkichi Iwasawa for primes satisfying the Kummer–Vandiver conjecture and proved for all primes by Barry Mazur and Andrew Wiles.
- [Wikipedia: Main conjecture of Iwasawa theory](https://en.wikipedia.org/wiki/Main_conjecture_of_Iwasawa_theory)（2026）：Skinner–Urban 对一大类模形式证明了若干情形。
  > In 2014, Christopher Skinner and Eric Urban proved several cases of the main conjectures for a large class of modular forms.
- [Kakde: The main conjecture of Iwasawa theory for totally real fields (arXiv:1008.0142)](https://arxiv.org/abs/1008.0142)（2010）：全实域的非交换主猜想，在 μ=0 的假设下成立。
  > The purpose of this paper is to prove the main conjecture of non-commutative Iwasawa theory for p-adic Lie extensions, for an odd prime p, of totally real number fields assuming that the Iwasawa mu invariant of a certain totally real number field vanishes.
- [Johnston, Nickel: An unconditional proof of the abelian equivariant Iwasawa main conjecture and applications (arXiv:2010.03186)](https://arxiv.org/abs/2010.03186)（2020）：Sylow p 子群交换时去掉了 μ=0 的假设。
  > We give an unconditional proof of the equivariant Iwasawa main conjecture for totally real fields for every admissible one-dimensional $p$-adic Lie extension whose Galois group has an abelian Sylow $p$-subgroup. Crucially, this result does not depend on the vanishing of any $μ$-invariant.
- [Burungale, Castella, Skinner: Base Change and Iwasawa Main Conjectures for GL2 (International Mathematics Research Notices)](https://doi.org/10.1093/imrn/rnaf082)（2025）：有理数域上椭圆曲线、好的寻常素数、E[p] 不可约：分圆与反分圆主猜想，去掉以往的分歧假设。
  > dispensing with any of the ramification hypotheses on $E[p]$ in previous works.
- [Burungale, Skinner, Tian, Wan: Zeta elements for elliptic curves and applications (arXiv:2409.01350)](https://arxiv.org/abs/2409.01350)（2024）：半稳定椭圆曲线在超奇异素数处的主猜想（预印本）。
  > This includes a proof of main conjecture for semistable elliptic curves $E$ over $\mathbb{Q}$ at supersingular primes $p$, as conjectured by Kobayashi in 2002.
- [Fouquet, Wan: The Iwasawa Main Conjecture for universal families of modular motives (arXiv:2107.13726)](https://arxiv.org/abs/2107.13726)（2021）：模形式的加藤分圆主猜想，p 处约化类型任意，但仍要求剩余表示满足条件（预印本）。
  > with arbitrary reduction type at $p$ under mild assumptions on the residual Galois representation
- [Loeffler, Zerbes: On the Bloch-Kato conjecture for GSp(4) (Cambridge J. Math. 14 (2026), no. 3, 603–784; arXiv:2003.05960)](https://arxiv.org/abs/2003.05960)（2020）：GSp(4) 情形只得到主猜想的一个包含关系。
  > As consequences, we obtain one inclusion of the Iwasawa Main Conjecture for such motives, and the Bloch--Kato conjecture in analytic rank 0 for their critical twists.
- [Lei, Neamti: Anticyclotomic Iwasawa theory at potentially ordinary primes (arXiv:2611.03195)](https://arxiv.org/abs/2611.03195)（2026）：2026 年 11 月：潜在寻常情形的反分圆主猜想仍只证了一个方向的整除。
  > Under a generalized Heegner hypothesis and suitable residual hypotheses, we prove one divisibility in the anticyclotomic main conjecture in both the definite and indefinite settings.
- [Marannino, Zerman: The Heegner point ultra-Kolyvagin system (arXiv:2612.20947)](https://arxiv.org/abs/2612.20947)（2026）：2026 年 12 月：非寻常情形的反分圆主猜想仍只证了一个方向的整除。
  > Under mild hypotheses, we prove one divisibility in an analytic anticyclotomic Iwasawa main conjecture for weight-two newforms $f$ of level $N$ that are non-ordinary at $p$.
- [Zhang: Stark units and cyclotomic Iwasawa theory over complex cubic fields (arXiv:2611.33349)](https://arxiv.org/abs/2611.33349)（2026）：复三次域的分圆扩张上，一条联系 Stark 单位与理想类群的主猜想（预印本）。
  > Finally, we prove an Iwasawa main conjecture relating norm-compatible systems of Stark units to ideal class groups in cyclotomic

备注：判法：原文把经典主猜想和虚二次域的版本都写成已证明，关于没做完的事只有一句「其他形式的主猜想依旧是数论和算术代数几何研究的热点内容」。这句话说的是活跃，没有说哪一条尚未证明，按规程找不到「还没做到」的原话就记 direction / open_direction。另一种读法是把这句当成「其他形式尚未证明」，那就会立出椭圆曲线、motive 等子问题，整篇可能是 partially_solved；我没有采用，因为要替原文补上具体命题，所以 confidence 记 medium。没有找到近年综述直接写明一般 motive 的主猜想仍然开放，这里只写没有查到证明。各篇论文只读了摘要。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/062.json`](../data/status/math/062.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
