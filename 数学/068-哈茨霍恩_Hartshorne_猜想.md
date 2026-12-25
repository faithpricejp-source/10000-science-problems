# 哈茨霍恩 (Hartshorne) 猜想

Hartshorne's Conjecture

《10000 个科学难题·数学卷》第 68 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

向量丛可以想成在空间每一点上放一个向量空间、再连成一体；最简单的做法是把几个一维的（线丛）拼在一起，叫分裂。Hartshorne 1974 年猜想：在 7 维及以上的复射影空间上，秩 2 的向量丛全是这样拼成的；几何上等于说，其中光滑的余 2 维子流形都恰好由两个方程切出。到 2026 年仍然开放：既没有证明，也没有找到 5 维以上不分裂的例子，原文提到的几个相关猜测（更一般的完全交猜想、不稳定秩 2 丛必分裂、维数远大于秩时必分裂）也都没有解决。成书后证出的只是带附加条件的情形，例如由二次方程定义的流形。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Hartshorne 猜想（秩 2 丛，n≥7） | 未解决 | 仍然开放。Tipler（2025 年预印本，2026 年 9 月第三版）把半稳定情形化为一个形变问题：是否有可以光滑化的秩 2 半稳定环面层；他说明这些问题一般仍开放。Malaspina 与 Rao（2022 年预印本）在中间上同调大部分为零的条件下证明分裂。环面等变的秩 2 丛分裂是 Klyachko 的旧结果，Stapleton 2020 年给了新证明。Benoist 与 Voisin 证明，本猜想与「有理系数的代数闭链都能由光滑子簇表示」不能同时成立。 |
| 一般的完全交猜想（d>2n/3） | 未解决 | 仍然「widely open」（Watanabe 2025 年）。成书后证出的情形：Ionescu 与 Russo 证明由二次方程定义的光滑簇满足猜想（2009 年 9 月上网，2013 年发表于 American Journal of Mathematics），并分类了临界维数的例外；Watanabe 2025 年又把分类往外推了一步。 |
| 5 维以上复射影空间上不分裂秩 2 丛的存在性 | 未解决 | 仍不知道。复数域上本质已知的只有 P⁴ 上的 Horrocks–Mumford 丛；P⁵ 上只在特征 2 有例子（成书前已有）。 |
| Grauert–Schneider 猜测（不稳定秩 2 丛） | 未解决 | 仍然开放。萧荫堂（Yum-Tong Siu）2015 年的预印本称证明了 n≥6 时不稳定的秩 2 丛都分裂；Benoist 与 Voisin 2024 年的论文点名说 Grauert–Schneider 和这份预印本里的证明都有严重漏洞，猜测仍未解决。他们还说它若成立，就能推出射影空间上有些秩 2 拓扑向量丛没有代数结构。他们用的「不稳定」指非斜率稳定，比原文的「非半稳定」略宽。 |
| 任意秩的情形（n 远大于 r） | 未解决 | 仍是一个问题。Benoist 与 Voisin 把它作为问题列出（期刊版 Question 2.10），并指出 Hartshorne 当年因证据不足没有把它写成猜想。r=2 就是第一条的弱形式。 |

**目前进展到哪一步**：（1）主猜想 1974 年提出，至今没有证明或反例；连 5、6 维有没有不分裂的秩 2 丛也不知道。（2）已证的都带附加条件：对称性（环面作用）、中间上同调几乎全为零、由二次方程定义。（3）近年的新角度：用环面层的形变把半稳定情形化成较具体的光滑化问题（Tipler）；Benoist 与 Voisin 发现它与代数闭链光滑化问题不相容，两者至少有一个答案是否定的，并把相关的辛几何结果看成对 Hartshorne 猜想不利的迹象。（4）不稳定丛的情形有过一份证明声称（Siu 2015 年），后来被专家指出有严重漏洞。（5）没有查到 2024–2026 年的解决声称，OpenAI 公开稿件目录里也没有相关条目。

**来源**

- [Tipler: Stable toric sheaves. I: Chern classes (arXiv:2510.14651v3)](https://arxiv.org/pdf/2510.14651)（2026）：2026 年 9 月的版本仍称开放；上一句列的是 n≥7 时分裂、CP⁵ 上有无例子、CP⁴ 上有无新例子。
  > While these questions remain open in general, substantial progress has been made in the equivariant setting.
- [Tipler: Stable toric sheaves. I: Chern classes (arXiv:2510.14651)](https://arxiv.org/abs/2510.14651)（2026）：半稳定情形的归约。
  > We reduce Hartshorne's conjecture on indecomposable rank 2 vector bundles in the semistable case to the non-existence of smoothable rank 2 semistable toric sheaves on the projective space.
- [Liu, Liu: Algebraic Vector Bundles on Cluster Varieties (arXiv:2610.12748)](https://arxiv.org/pdf/2610.12748)（2026）：2026 年 10 月的论文仍把它当作猜想引用。
  > splits as a sum of line bundles [22, Conjecture 6.3]. It provides one motivation for studying indecomposable vector bundles of small rank on smooth affine varieties of large dimension.
- [Benoist, Voisin: On the smoothability problem with rational coefficients (Rend. Lincei Mat. Appl. 36 (2025); arXiv:2405.12620)](https://arxiv.org/pdf/2405.12620)（2024）：不稳定秩 2 丛必分裂的猜测仍开放；[GS77] 是 Grauert–Schneider 1977，[Siu15] 是 arXiv:1505.02103。
  > This conjecture is studied in [GS77] and [Siu15] but the proofs there have serious gaps, hence it is still open.
- [Siu: Splitting of unstable 2-bundles over the complex projective 6-space (arXiv:1505.02103)](https://arxiv.org/abs/1505.02103)（2015）：成书后的一份证明声称，后被指出有漏洞。
  > We prove that any unstable holomorphic 2-bundle over the complex projective space of complex dimension n at least 6 must split into a direct sum of two holomorphic line bundles.
- [Benoist, Voisin（arXiv 全文）](https://arxiv.org/pdf/2405.12620)（2024）：任意秩 r、n 充分大时是否分裂，仍作为问题列出。
  > was not stated as a conjecture by Hartshorne for lack of sufficient evidence
- [Benoist, Voisin: On the smoothability problem with rational coefficients (arXiv:2405.12620)](https://arxiv.org/abs/2405.12620)（2024）：与有理系数光滑化问题不相容。
  > We show that a solution to this problem would be incompatible with the validity of the Hartshorne conjecture on complete intersections in projective space.
- [Watanabe: Quadratic Varieties of Small Codimension (SIGMA 21 (2025), 045)](https://arxiv.org/pdf/2405.04002)（2025）：完全交猜想仍开放；二次方程定义的情形已证。
  > The Hartshorne conjecture is still widely open. On the other hand, P. Ionescu and F. Russo [16] proved that the Hartshorne conjecture holds for quadratic varieties
- [Ionescu, Russo: Manifolds covered by lines and the Hartshorne Conjecture for quadratic manifolds (Amer. J. Math. 135 (2013), 349–360)](https://arxiv.org/abs/1209.2047)（2012）：一手来源：二次流形的情形。
  > This allows us to prove the Hartshorne Conjecture for manifolds defined by quadratic equations and to obtain the list of such Hartshorne manifolds.
- [A family of indecomposable rank-n vector bundles on P^n×P^n in positive characteristics (arXiv:2503.24339)](https://arxiv.org/pdf/2503.24339)（2025）：正特征下已知的不分裂秩 2 丛只到 P⁵、特征 2。
  > the Tango bundle on P5 in characteristic 2 [20], and several families on P4 in positive characteristic and on P5 in characteristic 2 constructed by Kumar, Peterson and Rao
- [Malaspina, Rao: Rank two bundles on P^n with isolated cohomology (arXiv:2202.00304)](https://arxiv.org/abs/2202.00304)（2022）：带上同调条件的分裂结果（P⁸ 上 H³ 与 H⁴ 为零的情形）。
  > We show that on $\mathbb P^8,$ if $H^3_*(\mathcal E)=H^4_*(\mathcal E)=0$, then $\mathcal E$ must be decomposable.
- [Stapleton: A noncombinatorial proof that toric rank 2 bundles on projective space split (arXiv:2001.11075)](https://arxiv.org/abs/2001.11075)（2020）：环面等变情形是定理。
  > Klyachko has shown that Hartshorne's conjecture is true when the vector bundles are torus equivariant.

备注：Siu 2015 年的预印本没有按 claimed 记：专家已在经评审的论文里点名说证明有严重漏洞，arXiv 上也没有查到更正或期刊发表信息。二次流形情形（Ionescu–Russo）在成书后才成为定理，文献里也叫「the Hartshorne conjecture for quadratic varieties」，但它是「对某一类对象成立」，原文没有点名，同一篇文献仍说猜想「widely open」，所以没有单列，整篇记 unsolved；若把它当作有名字的情形单列，整篇会变成部分解决。它的第一份预印本是 2009 年 9 月（arXiv:0909.2763），晚于成书。
原文与题目有关的未决句子的去处：「还没有有效的方法构造不分裂秩 2 向量丛」并入存在性一条，说的是同一困难；初等形式「仍然很困难」并入主猜想，是等价表述；第一条的 posed 用的是「仍然不知道如何利用这些判别法去证明」那一句，因为猜想陈述本身没有写「未证」。原文说 Mohan Kumar 等人在特征 2 的 5 维射影空间上造出例子，是成书前的结果。原文把等价形式写成「不分裂秩 2 丛 n≥7」，有的近年文献写成 n≥6（arXiv:2503.24339），Hartshorne 的原文是 7。
Springer 上一篇 2025 年的综述《A quick journey on stable sheaves and vector bundles》在检索摘录里也说猜想仍开放，页面返回 503，没有引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/068.json`](../data/status/math/068.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
