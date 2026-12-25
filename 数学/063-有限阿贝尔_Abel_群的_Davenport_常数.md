# 有限阿贝尔 (Abel) 群的 Davenport 常数

Davenport's Constants for Finite Abelian Groups

《10000 个科学难题·数学卷》第 63 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

达文波特常数 D(G) 是保证一列群元素里必有若干项之和为零所需的最短长度。原文提了两件没解决的事。一是怎样由有限交换群 G 的结构算出 D(G)：仍然开放，2026 年才证明了比 1969 年老结果好的一般上界。二是 Olson 的猜测，n 阶循环群的 r 重直和满足 D(G)=1+r(n−1)：2026 年 11 月，高维东、Geroldinger、Guoqing Wang、Xiangneng Zeng的预印本声称把它推翻了，只要 n 不是素数幂，r 足够大时等式就不成立；同时证明固定 r 而 n 足够大时等式成立。稿件还没有经过同行评审，所以这一条记「有解决声称」；第一件事仍开放，整篇记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 由群的结构决定达文波特常数 D(G) | 未解决 | 仍然开放，进展在上界。原文引用的 1969 年上界是 D(G) ≤ exp(G)(1+ln(\|G\|/exp(G)))。Guoqing Wang 2026 年 9 月的预印本证明 D(G) ≤ (16/5)·r·exp(G)（r 是秩），去掉了对幂指数的对数依赖，并称这是该上界自 1969 年以来的第一次改进；同文否定了「D(G) ≤ Σni」的猜想（高维东与 Geroldinger，2006 年）。Han 与 Zhang 2026 年 10 月的预印本证明 D(G) < 4.86·exp(G)·log\|G\|/log exp(G)，并证明对几乎所有有限交换群，D(G) 渐近等于下界；他们写明，D(G) 与下界之比是否有绝对常数的界，仍不知道。秩为 3 的群里有没有超过下界的，也还不知道；2026 年 11 月的预印本新算出一批秩 3 的群，例如 D(C_15³)=43。 |
| Olson 的猜测：r 个 n 阶循环群直和的 D(G) = 1+r(n−1) | 有解决声称，待确认 | 有否定的证明，尚未经同行评审。声称的内容：高维东、Geroldinger、Guoqing Wang、Xiangneng Zeng 2026 年 11 月 18 日的预印本（读的是 12 月 20 日第 6 版）证明，n 至少有两个不同素因子时，D(C_n^r) ≥ r(n−1)+1+⌊(r−1)/(4n−2)⌋，所以 r ≥ 4n−1 时等式不成立；同时证明对每个固定的 r ≥ 3，n 足够大时等式成立（没有给出多大才够）。方法：明写出一列元素，秩为 4n−1，长度比猜想允许的多 1，再逐个坐标推出它没有和为零的非空子列。已有的确认：Bo Ning 2026 年 12 月的预印本用该稿第 3 版的构造（取 n=6，秩 15、76 项）推翻了 Alon–Friedland–Kalai 关于图的猜想，并声明自己核对过全部证明。还缺什么：没有查到同行评审发表；稿件一个多月里改到第 6 版，定理 1.1 的常数和适用范围变过（Bo Ning引用的旧版排除了 8 整除 n 的情形，界也弱得多）；作者声明用过大语言模型协助探索和核对，由作者对证明负责。若在同行评审刊物发表，或被作者以外的人在评审论文、综述里当作已成立的结果引用，应改记「已解决」（否定），整篇随之改记「部分解决」。 |
| Olson 的另一个猜测：EGZ 定理在一般 n 阶群里可要求下标递增 | 未解决 | 没有查到证明或否证。Open Problem Garden 的条目（2007 年登记，早于成书）把它列为开放问题，并说除 Olson 自己的定理外所知甚少；这次和三家审稿人的检索都没有找到之后的解决。查到的三篇相关论文（arXiv 2603.21052、2107.06198、2610.26122）研究的都是不要求次序的版本：其中 Qu 2026 年 10 月的预印本证明了非循环群的 Gao 常数的猜想上界，它的定义是所取的项「可以重排后」乘积为单位元，不涉及下标递增；非交换群里换乘法次序会改变乘积，所以推不出保序的版本。 |

**目前进展到哪一步**：（1）Olson 的猜测（即 van Emde Boas–Kruyswijk 猜想）：2017 年 Girard 证明对固定的 r，D(C_n^r)/n 趋于 r；2026 年 11 月的预印本声称在 n 不是素数幂、r 足够大时猜想不成立，固定 r 而 n 充分大时成立。中间地带没有定论，例如秩 3 时是否对所有 n 成立：2026 年 11 月另一份预印本证明了 n = m·p^a（m 为 2、3、4，素数 p 不整除 m）的情形，并称全部结果有 Lean 形式化。（2）一般的 D(G)：上界从 1969 年的 exp(G)(1+ln(|G|/exp(G))) 改进到 (16/5)·r·exp(G) 和 4.86·exp(G)·log|G|/log exp(G)，都是 2026 年的预印本；精确值只对 p 群、秩不超过 2 的群和若干特殊族知道。（3）下界能差多远：Guoqing Wang 2026 年证明，对每个固定的秩 r ≥ 5，D(G) 可以比 Σni 大任意多。这些 2026 年的结果都还没有查到同行评审发表。

**来源**

- [Gao, Geroldinger, Wang, Zeng: A disproof of the van Emde Boas–Kruyswijk conjecture on the Davenport constant (arXiv:2611.24775v6)](https://arxiv.org/abs/2611.24775v6)（2026）：一手来源：对所有非素数幂的 n 否定猜想，并证明固定秩、n 充分大时等式成立。
  > We disprove this conjecture for all exponents $n>1$ that are not prime powers. On the other hand, for every fixed rank $r\ge3$, we prove that $D(C_n^r)=r(n-1)+1$ for all sufficiently large integers $n$.
- [Gao, Geroldinger, Wang, Zeng: A disproof of the van Emde Boas–Kruyswijk conjecture on the Davenport constant（arXiv 全文，v6，2026-12-20）](https://arxiv.org/pdf/2611.24775)（2026）：固定秩情形没有给出 n 要多大的具体数值。
  > Our proof does not give an explicit value for N (r).
- [Gao, Geroldinger, Wang, Zeng: A disproof of the van Emde Boas–Kruyswijk conjecture on the Davenport constant（arXiv 全文，v6，2026-12-20）](https://arxiv.org/pdf/2611.24775)（2026）：作者声明：用过大语言模型协助，数学陈述与证明由作者负责（具名作者、经人核对）。
  > The authors are responsible for the mathematical statements, proofs, references and final text.
- [Gao, Geroldinger, Wang, Zeng: A disproof of the van Emde Boas–Kruyswijk conjecture on the Davenport constant（arXiv 全文，v6，2026-12-20）](https://arxiv.org/pdf/2611.24775)（2026）：作者声明：用大语言模型协助数学探索、核对论证和整理。
  > The authors used a large language model during the preparation of this manuscript for assistance with mathematical exploration, checking arguments, organization and
- [Ning: Counterexamples to the Alon–Friedland–Kalai conjecture（arXiv 全文，v1，2026-12-03）](https://arxiv.org/pdf/2612.06621)（2026）：Bo Ning 引用的旧版定理 1.1 还排除 8 整除 k 的情形，说明主定理的陈述在版本之间变过。
  > If k has at least two distinct prime divisors and 8 ∤ k, then for every r ≥ 1,
- [Ning: Counterexamples to the Alon–Friedland–Kalai conjecture (arXiv:2612.06621)](https://arxiv.org/abs/2612.06621)（2026）：作者以外的学者复述并沿用了这个反例构造。
  > Recently, Gao, Geroldinger, Wang and Zeng disproved the van Emde Boas--Kruyswijk conjecture on the Davenport constant. Our examples use zero-sumfree sequence in $(\Z/6\Z)^{15}$ obtained by specializing their construction.
- [Ning: Counterexamples to the Alon–Friedland–Kalai conjecture（arXiv 全文，v1，2026-12-03）](https://arxiv.org/pdf/2612.06621)（2026）：沿用者声明自己核对过证明，稿件经人核对。
  > The author has verified the proofs and takes full responsibility for the entire manuscript.
- [Han, Zhang: Davenport Constants of Finite Abelian Groups (arXiv:2610.15102)](https://arxiv.org/abs/2610.15102)（2026）：一般 D(G) 仍未决定：与下界之比是否有绝对常数界都还开放；同时给出新的一般上界。
  > Equality holds for several important classes of groups but fails in general, and even the question whether $\mathsf D(G)/\mathsf D^*(G)$ is bounded by an absolute constant remains open. In this paper, we prove the upper bound \[ \mathsf D(G)<4.86\,\exp(G)\frac{\log|G|}{\log\exp(G)} \] for every finite abelian group.
- [Han, Zhang: Davenport Constants of Finite Abelian Groups (arXiv:2610.15102)](https://arxiv.org/abs/2610.15102)（2026）：决定 D(G) 到 2026 年仍是零和理论的中心问题。
  > A central problem in zero-sum theory is to determine the Davenport constant of a finite abelian group.
- [Wang: Disproving Conjectures on the Davenport and Narkiewicz Constants (arXiv:2609.29878)](https://arxiv.org/abs/2609.29878)（2026）：上界 (16/5)·r·exp(G)，是 1969 年上界的首次改进（作者的说法）。
  > by removing the logarithmic dependence on the exponent from this classical estimate, replacing it with the absolute constant $16/5$. Their bound stood unimproved since its establishment in 1969.
- [Wang: Disproving Conjectures on the Davenport and Narkiewicz Constants (arXiv:2609.29878)](https://arxiv.org/abs/2609.29878)（2026）：固定秩 r ≥ 5 时，D(G) 可以比 Σni 大任意多。
  > Moreover, we show that, for every fixed $r\geq5$, both $\DD(G)-\sum_{i=1}^r n_i$ and $\Nark_1(G)-\sum_{i=1}^r n_i$ are unbounded over finite abelian groups of rank $r$.
- [Wikipedia: Davenport constant](https://en.wikipedia.org/wiki/Davenport_constant)（2026）：秩 3 的群里有没有超过下界的，还不知道。
  > There are infinitely many examples with r at least 4 where D does not equal M; it is not known whether there are any with r=3.
- [Pop, Rad, Ţurcaş: Integral zero-sum incidence identities and Davenport constants in rank three (arXiv:2611.20197)](https://arxiv.org/abs/2611.20197)（2026）：秩 3 情形的新结果（预印本，有 Lean 形式化）。
  > In particular $D(C_{15}^3)=43$ and $D(C_{20}^3)=58$, which are the two smallest cases of the conjecture $D(C_n^3)=3n-2$ left open in the literature. The proofs of the base cases for $m \in \{3,4\}$ are computer-assisted. All of the results in this paper have been formalised in Lean 4.
- [Girard: An asymptotically tight bound for the Davenport constant (J. Éc. polytech. Math. 5 (2018) 605–611; arXiv:1709.08033)](https://arxiv.org/abs/1709.08033)（2017）：固定 r 时猜想在渐近意义下成立（已正式发表）。
  > We prove that for every integer $r \ge 1$ the Davenport constant $\mathsf{D}(C^r_n)$ is asymptotic to $rn$ when $n$ tends to infinity.
- [Qu: The Erdős–Ginzburg–Ziv theorem for finite groups（arXiv 预印本）](https://arxiv.org/abs/2610.26122)（2026）：近年对一般有限群的 EGZ 型结果研究的是可重排的版本，不是 Olson 要求下标递增的那条猜测。
  > contains a subsequence of length $|G|$ whose terms can be ordered to have product equal to the identity
- [Open Problem Garden: Olson's Conjecture（2007 年登记）](https://www.openproblemgarden.org/op/olsons_conjecture)（2007）：保序的 Olson 猜想被列为开放问题；条目是 2007 年的，只说明它是有名字的未决问题，之后有没有解决靠另外的检索。
  > Apart from Olson's result, there appears to be very little known about this problem.

备注：二审后改动（2026-12-25）：第三条（Olson 的保序猜测）由未能判定改未解决，整篇仍是未解决。GPT 给出 Open Problem Garden 的条目并说明 Qu 2026 的结果是允许重排的版本，Gemini 此前也判未解决；条目已抓回核过，是 2007 年登记的，所以「至今未解决」仍只是检索范围内的否定。判法：Olson 的猜测按规程第 3 步记 claimed，占 (a)（具名作者、对证明负责）和 (c)（Bo Ning的预印本沿用）两条；全文翻过定理 1.1 的证明，决定性的一步是写全的论证，不是数值或软件提示（文中一条关于 25/12 的加强版注明用了计算机，这里没有采用）。沿用者也只是预印本，所以不够 solved。我另外写程序独立验算了定理 1.1 的构造：对 n = 6、10、12、14、15，按坐标做精确计数，和为零的选法只有空集一种，序列长度分别为 116、352、518、716、827，都比 r(n−1) 多 1（r = 4n−1）；把构造故意改错两处，程序都能查出非空的零和选法。这是我自己的核算，不算同行确认，也没有覆盖一般的 n 和定理 1.2；验算的是第 6 版的构造（n=6 时秩 23、116 项），不是 Bo Ning 用的第 3 版那列 76 项。原文还提到 Olson 猜测 EGZ 定理对一般 n 阶群可以进一步要求下标递增（i1<…<in）：原文没有说它现在证没证明，两篇相关论文（arXiv 2603.21052、2107.06198）只引了不要求次序的版本，没有查到这条猜测的现状；起初没有立子问题，二审后按「原文写明是猜测的都要列」补上，记未能判定，整篇状态不变。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/063.json`](../data/status/math/063.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
