# Lichtenbaum 猜想

Lichtenbaum Conjecture

《10000 个科学难题·数学卷》第 46 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

这篇讲数域 ζ 函数在负整数处的取值与代数 K 群的阶之间的等式，原文说有两件事没做到。一是 Birch–Tate 猜想（全实数域 F 上 ζ_F(−1) 与 K₂(O_F) 的阶的等式）在非阿贝尔全实域上的 2 部分没有证明：2026 年 12 月有一份预印本声称由新近发表的含 p=2 的岩泽主猜想把它对所有全实域推了出来，还没有经过同行评审，记为「有解决声称」。二是 Lichtenbaum 猜想对非阿贝尔数域没有证明：全实域、n 为偶数的情形在「差一个 2 的幂」的意义下已经是定理（Wiles 的主猜想加上 2011 年正式发表的范剩余同构定理），带 regulator 的一般情形仍然只对阿贝尔域证明，非阿贝尔的一般数域上还是猜想。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Birch–Tate 猜想的偶数（2-准素）部分：非阿贝尔全实数域 | 有解决声称，待确认 | 已知这一部分可由 2-adic 的岩泽主猜想推出（Kolster；Weibel 的 K-book 2013 年仍写「2-准素部分尚未解决」）。2023 年 Dasgupta、Kakde、Silliman、Wang 的预印本证明了 Z 上的 Brumer–Stark 猜想（含 p=2），并说由此「应当也能得到」全实域上 p=2 的经典主猜想；Kurihara 2025 年发表的文章用这两项结果给出了含 p=2 的等变岩泽主猜想的证明。2026 年 12 月 Xuyang Chen 的预印本（arXiv:2612.06070）把这些拼起来，定理 2.1 写明 Birch–Tate 公式对每个全实域成立。这个结论目前只见于这一份预印本，它依赖的 Dasgupta–Kakde–Silliman–Wang 一文在该预印本的文献表里也仍列为 arXiv 稿；没有查到别的学者复述或沿用，所以记「有解决声称」，不记「已解决」。 |
| Lichtenbaum 猜想：非阿贝尔的代数数域 | 部分解决 | 成了定理的一块：F 是全实域、n 为偶数时（此时两个 K 群都有限、regulator 不出现，也就是 Lichtenbaum 1973 年最初提出猜想的情形），等式在差一个 2 的幂的意义下对所有全实域成立，不要求阿贝尔。奇素数部分的上同调形式来自 Wiles 1990 年的主猜想，换成 K 群要用 Quillen–Lichtenbaum 比较，后者是范剩余同构定理（Rost–Voevodsky）的推论；该定理的证明 2008–2009 年完成，2011 年正式发表在 Annals of Mathematics。2 的确切幂次只对全实阿贝尔域已知；Chen 2026 年的预印本声称对所有全实域定出了它（同上一条，未经评审）。没有闭合的一块：F 有复位或 n 为奇数时 ζ_F 在 1−n 处为零，要比较首项系数与 regulator，这只对阿贝尔数域证明（Huber–Kings；Flach–Morin 与 Beshenov 的 Weil-étale 形式也只做到阿贝尔域），对一般的非阿贝尔数域仍是猜想。 |

**目前进展到哪一步**：（1）Birch–Tate：奇数部分（Wiles 1990）之外，2 部分归结为 p=2 的岩泽主猜想。Dasgupta–Kakde（Annals 2023）与 Dasgupta–Kakde–Silliman–Wang（预印本 2023）证明 Brumer–Stark 猜想之后，Kurihara（EMS Press 2025）给出含 p=2 的等变主猜想，Chen（arXiv 2026 年 12 月）据此声称 Birch–Tate 对所有全实域成立，并给出 ζ_F(1−2a) = (−1)^{ad}·2^d·|K_{4a−2}(O_F)|/|K_{4a−1}(O_F)|。这还只是一份预印本；它要升为「已解决」，需要正式发表，或有别的学者在经评审的论文里把它当作已成立的结果引用，并且它所依赖的 Z 上 Brumer–Stark 一文也正式发表。（2）Lichtenbaum 猜想：全实域、偶数 n 的情形在差 2 的幂的意义下是定理（Wiles 加 Rost–Voevodsky，后者 2011 年发表）；2024 年 Elmanto–Zhang 的综述性定理把现状列成三条：阿贝尔域上带 regulator 的等式成立（差 2 的幂），全实阿贝尔域上有精确等式，全实非阿贝尔域上只差可能的 2 的幂。（3）带 regulator 的一般情形在非阿贝尔域上没有进展可报：Beshenov（2024 年发表）把负整数处的特殊值公式证到「函数域是 Q 的阿贝尔扩张」为止，其余写作猜想。

**来源**

- [Weibel: The K-book, Chapter VI: The higher K-theory of fields（作者主页稿，无日期；成书为 AMS Graduate Studies in Mathematics 145，2013 年）](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf)（2013）：2013 年的专著：Birch–Tate 猜想的 2-准素部分仍未解决，已知它是 2-adic 岩泽主猜想的推论；阿贝尔域上完整成立。
  > The two-primary part of the Birch-Tate conjecture is still open, but it is known to be a consequence of the 2-adic Main Conjecture of Iwasawa Theory (see Kolster’s appendix to [RW]). This was proven by Wiles for abelian extensions of Q in loc. cit., so the full Birch-Tate Conjecture holds for all abelian extensions of Q.
- [Dasgupta, Kakde, Silliman, Wang: The Brumer–Stark Conjecture over Z（作者主页稿，署 2023 年 9 月 28 日；arXiv:2310.16399）](https://math.iisc.ac.in/~maheshkakde/bsapet.pdf)（2023）：2023 年：证明 Z 上 Brumer–Stark 猜想的作者说，全实域上 p=2 的经典主猜想应当也能由此得到，但他们没有写出来。
  > One should also obtain the classical Main Conjecture of Iwasawa Theory over totally real fields at the prime p = 2, though there does not appear to be a precise statement of the Main Conjecture at p = 2 in the literature.
- [Kurihara: On class groups and Iwasawa modules of CM-fields (Arithmetic of L-Functions, EMS Series of Congress Reports, EMS Press 2025, pp. 149–183)，摘要页](https://doi.org/10.4171/ECR/20/6)（2025）：2025 年发表：用 Dasgupta–Kakde 与 Dasgupta–Kakde–Silliman–Wang 的定理证明了含 p=2 的等变岩泽主猜想。
  > In particular, we give a simple proof of the equivariant Iwasawa main conjecture including the case p=2, using their keystone theorems due to Dasgupta and Kakde in [Ann. of Math. (2) 197 (2023), 289–388] and due to Dasgupta, Kakde, Silliman and Wang in
- [Xuyang Chen: Special values of zeta functions, higher Fitting ideals and the Birch–Tate formula for tori (arXiv:2612.06070v2，预印本)](https://arxiv.org/pdf/2612.06070)（2026）：预印本的论证路线：Brumer–Stark 的结果进入 Kurihara 的等变主定理，后者对每个全实基域给出 p=2 处所需的经典等式。
  > The Brumer–Stark results of Dasgupta and Kakde [9] and of Dasgupta, Kakde, Silliman and Wang [10] enter Kurihara’s equivariant main theorem [25, Theorem 4.1], which gives the required classical equality at 2 for every totally real base.
- [Xuyang Chen: Special values of zeta functions, higher Fitting ideals and the Birch–Tate formula for tori (arXiv:2612.06070v2，预印本)](https://arxiv.org/pdf/2612.06070)（2026）：预印本定理 2.1 的结论：Birch–Tate 公式对每个全实域成立（声称，未经评审）。
  > In particular, the Birch–Tate formula holds for every totally real F
- [Xuyang Chen: Special values of zeta functions, higher Fitting ideals and the Birch–Tate formula for tori (arXiv:2612.06070v2，预印本)](https://arxiv.org/pdf/2612.06070)（2026）：全实域、奇素数部分的来历：Wiles 的主定理给出上同调形式，Quillen–Lichtenbaum 比较（范剩余定理的推论）把它换成代数 K 群的形式。
  > Wiles [42, Theorem 1.6] obtained the main theorem over general totally real fields at odd primes. This gives the odd-primary cohomological value formula. The Quillen–Lichtenbaum comparison, a consequence of the norm residue theorem, gives the corresponding formula in algebraic K-theory [41, VI, §8].
- [Xuyang Chen: Special values of zeta functions, higher Fitting ideals and the Birch–Tate formula for tori (arXiv:2612.06070v2，预印本)](https://arxiv.org/pdf/2612.06070)（2026）：带 regulator 的首项系数公式（Flach–Morin 的形式）只对 Q 上的阿贝尔域成立。
  > Their Proposition 5.35 gives this leading-term formula for fields abelian over Q.
- [Elmanto, Zhang: Equivariant algebraic K-theory and Artin L-functions (arXiv:2405.03578v1)](https://arxiv.org/pdf/2405.03578)（2024）：2024 年对现状的陈述（该文定理 3.3）：全实但非阿贝尔的域上，ζ 值与 K 群阶的等式只在差可能的 2 的幂的意义下成立。
  > (3) If F is only totally real but not abelian, then (3.5) only holds up to possible powers of 2.
- [Elmanto, Zhang: Equivariant algebraic K-theory and Artin L-functions (arXiv:2405.03578v1)](https://arxiv.org/pdf/2405.03578)（2024）：各情形是谁证明的：阿贝尔域（带 regulator）是 Huber–Kings；全实域的奇素数部分是 Wiles；p=2 只对全实阿贝尔域（Kolster）。
  > It was proved by Huber-Kings in [26, Theorem 1.4.1] for Case (1), by Wiles in [58, Theorem 1.6] at odd primes for Cases (2) and (3), and by Kolster in [46, Theorem A.1] at the prime 2 for Case (2), respectively.
- [Beshenov: Zeta-values of one-dimensional arithmetic schemes at strictly negative integers (arXiv:2111.13398；Kyushu J. Math. 78 (2024), 291–317)，摘要](https://arxiv.org/abs/2111.13398)（2021）：负整数处带 regulator 的特殊值公式只证到阿贝尔情形，一般情形作者写作猜想。
  > We prove it in the case when for each generic point $η\in X$ with $\operatorname{char} κ(η) = 0$, the extension $κ(η)/\mathbb{Q}$ is abelian. We conjecture that the formula holds for any one-dimensional arithmetic scheme.
- [Wikipedia: Norm residue isomorphism theorem](https://en.wikipedia.org/wiki/Norm_residue_isomorphism_theorem)（2026）：范剩余同构定理推出 Quillen–Lichtenbaum 猜想（K 群与 étale 上同调的比较）。
  > The norm residue isomorphism theorem implies the Quillen–Lichtenbaum conjecture.
- [Wikipedia: Norm residue isomorphism theorem](https://en.wikipedia.org/wiki/Norm_residue_isomorphism_theorem)（2026）：范剩余同构定理证明的最后一块 2008 年才完成（文献表列 Voevodsky 的论文 2011 年刊于 Annals of Mathematics 174），时间上与成书重叠、正式发表在成书之后。
  > Other methods had to be developed, and this work was completed by Voevodsky only in 2008.

备注：判法说明。（1）第一个子问题记 claimed 而不是 solved：把 Birch–Tate 对所有全实域写成定理的只有 Chen 2026 年 12 月这一份预印本（单一作者，文中没有致谢，也没有关于核对方式的说明），它依赖的含 p=2 的主猜想在 Kurihara 2025 年的文章里，而 Kurihara 又依赖 Dasgupta–Kakde–Silliman–Wang 的稿件；后者在 Chen 的文献表里列为 arXiv v1（2023）、v2（2026），据此推断它尚未正式发表，这一点我没有另外核实。Kurihara 的正文没读到（要订阅），「定理 4.1 给出 p=2 的经典等式」是 Chen 的转述。2026 年 9 月另一份预印本（arXiv:2609.28677）仍写非阿贝尔情形的 Birch–Tate 公式「is still a conjecture」，但它的表述本身就是差 2 的幂的形式，与 K-book 说奇数部分已由 Wiles 证明不一致，没有用作证据。（2）第二个子问题记 partially_solved 的依据是「全实域、n 为偶数」这一情形：它是 Lichtenbaum 1973 年原始猜想的情形，在文献里单独成条（Elmanto–Zhang 定理 3.3 的第 3 条）。这一步有两处拿不准，如实写下：一是时间，范剩余同构定理的证明 2008–2009 年已完成、2011 年才正式发表，与成书（2009 年）重叠，原文作者只说「对阿贝尔数域成立」，我按正式发表时间算作成书后的进展；二是原文把猜想写成对「任意代数数域」、带 Borel regulator 的形式，这个一般形式在非阿贝尔域上没有任何情形闭合，如果只认这个形式，这条应记 unsolved。（3）同名陷阱：Quillen–Lichtenbaum 猜想（K 群与 étale 上同调的比较，已由 Rost–Voevodsky 证明）不是这篇的 ζ 值猜想，Elmanto–Zhang 把后者也叫作 QLC，读的时候按内容区分了。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/046.json`](../data/status/math/046.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
