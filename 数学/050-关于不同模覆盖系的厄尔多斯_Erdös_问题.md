# 关于不同模覆盖系的厄尔多斯 (Erdös) 问题

Erdös' Problem on Covering Systems with Distinct Moduli

《10000 个科学难题·数学卷》第 50 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

题名里的问题已有答案，而且是否定的：模两两不同的覆盖系，最小模不能任意大。Hough 2015 年证明最小模至多 10^16，Balister 等五人随后给出更简单的证明并把上界降到 616000；已构造出的最大纪录是 42（成书时为 40）。原文同时提到的 Erdős–Selfridge 猜想（模都大于 1 的不同模覆盖系必有偶数模）仍未解决，只证明了模无平方因子的情形等部分结果。原文说「远未解决」的孙智伟不相交陪集猜想，2026 年 12 月有人公布了一般群上的有限反例（预印本，附机器检查），孙智伟本人随后在预印本里承认反例并修改了猜想，但都还没有正式发表；整数情形仍开放。原文提到的 Herzog–Schönheim 猜想（陪集分割里必有两个指标相同）也仍开放，可解群的情形有预印本声称已证。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 不同模覆盖系的最小模能否任意大（Erdős 最小模问题） | 已解决 | 答案是否定的。Bob Hough 在 Filaseta、Ford、Konyagin、Pomerance、Yu 2007 年筛法工作的基础上，用 Lovász 局部引理证明：模两两不同的覆盖系，最小模至多 10^16（Annals of Mathematics 181 卷，2015 年；arXiv 摘要里写的是 10^18）。Balister、Bollobás、Morris、Sahasrabudhe、Tiba 用一种不依赖局部引理的「扭曲」筛法给出更简单的证明，把上界降到 616000。下界方面，Owens 2014 年构造了最小模为 42 的不同模覆盖系。所以最小模的最大可能值落在 42 与 616000 之间，确切值未知。2026 年 11 月戴祥军等四人的预印本声称把上界进一步降到 14000，尚未经评审。 |
| Erdős–Selfridge 猜想：模都大于 1 的不同模覆盖系必有偶数模 | 未解决 | 仍然开放，2026 年的文献仍明确这样说。成书后的部分结果：Hough 与 Nielsen（Duke Math. J.，2019）证明任何不同模覆盖系都有一个模被 2 或 3 整除；Balister 等五人证明，若再要求模无平方因子，则必有偶数模（Algebra & Number Theory，2021），并证明奇模覆盖系如果存在，其模的最小公倍数必被 9 或 15 整除。他们自己说这套方法还不足以解决一般情形。2026 年的预印本把必要条件加强为最小公倍数被 45 整除、奇模不同模覆盖系的最小模至多为 9（未经评审）；另有一份 Lean 形式化稿件核验了「奇模覆盖系的最小公倍数大于 10000」这一已知结论。 |
| 孙智伟的不相交陪集猜想 | 有解决声称，待确认 | 成书前后已知：k = 2 或 G 为 p-群时成立（孙智伟），G = Z 时 k ≤ 20 成立（O'Bryant，2007），一般群 k = 3, 4 成立（朱婉婕，2008），k = 5 成立（2010）。孙智伟 2018 年在 MathOverflow 上重提此猜想并悬赏 200 美元，说 2010 年以后没有进展。2026 年 12 月 4 日，Ke Xiang 在 Zenodo 公布预印本，声称给出一般群情形的有限反例：在一个 12960 阶群里构造出 2161 个两两不相交的左陪集，任意两个子群指标的最大公因子都是 2160，小于陪集个数 2161。稿件附 5 个 Lean 模块和构建日志（其中 7 处依赖 native_decide 计算）、独立的 Python 与 JavaScript 核验程序；作者写明生成式 AI 工具对推理和代码有实质贡献，这是作者自行提交的稿件，未经同行评审。12 月 22 日 Pozzi 又在一个 864 阶的可解群里给出 145 个陪集的反例。12 月 24 日，孙智伟本人在预印本里写明 Xiang 的例子与猜想矛盾，并把猜想改为只对次正规子群提出（在可解群上证明了一个较弱的结论）。还缺：正式发表，或评审论文、综述把反例当作已成立的结果。若反例成立，原文表述的（一般群上的）猜想即被否证，但整数情形（两两不相交的 k 个剩余类必有两个模的最大公因子 ≥ k）不受影响、仍然开放：2026 年 7 月 Fornal 与 Yu-Chen Sun 的预印本对整数情形证明了最大公因子 ≫ k·exp(−(2+o(1))·√(log k / log log k))，离 k 还差一个次多项式因子。反例或孙智伟的论文正式发表后，这一条应改为「已解决（否证）」。 |
| Herzog–Schönheim 猜想 | 未解决 | 一般情形仍开放。成书时已知幂零群、超可解群和次正规子群的情形。之后 Margolis 与 Schnabel 证明阶小于 1440 的群都成立。2026 年有两份预印本：Menon 声称对全部可解群（含无限群）成立，附 Lean 形式化；Owens 与 Hart 声称对有限几乎单群成立，其中一部分用到 Menon 的稿件，他们写明那份稿件未经评审。对任意群没有证明，也没有反例。孙智伟猜想的两个反例都漏掉了一个群元素，不是完整的分割，所以不影响本猜想。 |

**目前进展到哪一步**：（1）最小模问题已闭合：Hough 2015 年证明最小模至多 10^16，Balister–Bollobás–Morris–Sahasrabudhe–Tiba 的新证明把上界降到 616000，构造纪录是 Owens 2014 年的 42（原文成书时是 Nielsen 的 40）；2026 年 11 月的预印本声称上界可降到 14000。最小模的最大可能值仍未确定。（2）Erdős–Selfridge 奇模覆盖问题仍开放：已知不同模覆盖系必有模被 2 或 3 整除（Hough–Nielsen 2019），模无平方因子时必有偶数模（Balister 等 2021），奇模覆盖系若存在其最小公倍数必被 9 或 15 整除。（3）同一批工作还证明了 Schinzel 1967 年的猜想：任何覆盖系里必有一个模整除另一个模（原文没有提到这个猜想）。（4）孙智伟不相交陪集猜想：2026 年 12 月有两个反例（一般群 12960 阶、可解群 864 阶），提出者本人已承认并改为次正规子群的版本，待正式发表；整数情形 2026 年有了接近线性的下界，仍未证到 k。（5）Herzog–Schönheim 猜想：一般情形开放，可解群和几乎单群各有 2026 年的预印本声称已证。

**来源**

- [Hough: Solution of the minimum modulus problem for covering systems (arXiv:1307.0874; Annals of Mathematics 181 (2015) 361–382)](https://arxiv.org/abs/1307.0874)（2013）：一手来源：Hough 回答了 Erdős 的问题，不同模覆盖系的最小模有上界（arXiv 摘要写 10^18，正式发表的界是 10^16，见下一条）。
  > We answer a question of Erdős by showing that the least modulus of a distinct covering system of congruences is no larger than $10^{18}$.
- [T. F. Bloom: Erdős Problem #2（页面最后编辑于 2026-04-05）](https://www.erdosproblems.com/2)（2026）：领域学者维护的问题列表写明最小模问题已解决，答案是否定的，上界 10^16。
  > Hough [Ho15], building on work of Filaseta, Ford, Konyagin, Pomerance, and Yu [FFKPY07], has shown (contrary to Erdős' expectations) that the answer is no: the smallest modulus must be at most $10^{16}$.
- [T. F. Bloom: Erdős Problem #2（页面最后编辑于 2026-04-05）](https://www.erdosproblems.com/2)（2026）：上界 616000（Balister 等），构造纪录 42（Owens 2014）。
  > An alternative, simpler, proof was given by Balister, Bollobás, Morris, Sahasrabudhe, and Tiba [BBMST22], who improved the upper bound on the smallest modulus to $616000$.
The best known lower bound is a covering system whose minimum modulus is $42$, due to Owens [Ow14].
- [Balister, Bollobás, Morris, Sahasrabudhe, Tiba: On the Erdős Covering Problem: the density of the uncovered set (arXiv:1811.03547v1)](https://arxiv.org/abs/1811.03547)（2018）：作者以外的学者把 Hough 的结果当作已成立的结果沿用并给出新证明；同文证明了 Schinzel 猜想，对 Erdős–Selfridge 问题只是「进一步进展」。
  > Most importantly, we prove the conjecture of Schinzel stated above, which was made in 1967. We moreover give an alternative (somewhat simpler) proof of a breakthrough result of Hough, who resolved Erdős' minimum modulus problem, with an improved bound on the smallest difference. Finally, we make further progress on the problem of Erdős and Selfridge.
- [Balister, Bollobás, Morris, Sahasrabudhe, Tiba: On the Erdős Covering Problem: the density of the uncovered set (arXiv:1811.03547v1，ar5iv 全文)](https://ar5iv.labs.arxiv.org/html/1811.03547)（2018）：作者自己说方法不足以解决 Erdős–Selfridge 问题，只能做到模无平方因子的情形。
  > Unfortunately, our method does not seem to be strong enough to resolve the Erdős–Selfridge problem (see the discussion in Section 6). However, it does allow us to make some further progress towards a solution; in particular, we can prove that no such covering system exists under the additional constraint that the moduli are square-free.
- [Balister, Bollobás, Morris, Sahasrabudhe, Tiba: On the Erdős Covering Problem: the density of the uncovered set (arXiv:1811.03547v1，ar5iv 全文)](https://ar5iv.labs.arxiv.org/html/1811.03547)（2018）：方法：Hough 的证明用了 Lovász 局部引理；Balister 等的证明不需要它，并得到更好的界。
  > Our proof of Theorem 1.1 was inspired by that of Hough [8], but is simpler in various important ways (for example, we do not need to appeal to the Lovász Local Lemma, and do not need his notion of quasi-randomness), and as a result we obtain a somewhat simpler proof of his theorem, with a better bound on the minimum difference
- [Wikipedia: Covering system](https://en.wikipedia.org/wiki/Covering_system)（2026）：最小模问题被 Hough 否定地解决，方法是 Lovász 局部引理（引文截在公式之前）。
  > Erdős's question was resolved in the negative by Bob Hough. Hough used the Lovász local lemma to show that there is some maximum
- [Dai, Li, Li, Yi: On the moduli of distinct covering systems (arXiv:2611.15110，预印本)](https://arxiv.org/abs/2611.15110)（2026）：2026 年 11 月的预印本：最小模上界 616000→14000；奇模覆盖系的最小公倍数必被 45 整除、最小模至多 9（均未经评审）。
  > We strengthen this necessary condition to divisibility by $45$ and prove that the minimum modulus of an odd distinct covering system is at most $9$. For arbitrary distinct moduli, we lower the upper bound of Balister et al.\ on the minimum modulus from $616000$ to $14000$.
- [Mian, Siddique: Kernel-Checked Exclusions for the Erdős-Selfridge Odd Covering Problem (arXiv:2607.25628，预印本)](https://arxiv.org/abs/2607.25628)（2026）：2026 年 7 月：Erdős–Selfridge 奇模覆盖问题仍然开放。
  > The Erdős-Selfridge odd covering problem (Erdős problem #7) asks whether a covering system of $\mathbb{Z}$ exists whose moduli are all odd, distinct, and greater than 1. The problem is open.
- [T. F. Bloom: Erdős Problem #7（页面最后编辑于 2026-01-22）](https://www.erdosproblems.com/7)（2026）：奇模且无平方因子的覆盖系不存在（Balister 等）；Hough–Nielsen：必有模被 2 或 3 整除。
  > They also asked whether there can be a covering system such that all the moduli are odd and squarefree. The answer to this stronger question is no, proved by Balister, Bollobás, Morris, Sahasrabudhe, and Tiba [BBMST22].
Hough and Nielsen [HoNi19] proved that at least one modulus must be divisible by either $2$ or $3$.
- [T. F. Bloom: Erdős Problem #7（页面最后编辑于 2026-01-22）](https://www.erdosproblems.com/7)（2026）：奇模覆盖系若存在，其模的最小公倍数必被 9 或 15 整除。
  > who also prove that if an odd covering system exists then the least common multiple of its moduli must be divisible by $9$ or $15$.
- [Balister, Bollobás, Morris, Sahasrabudhe, Tiba: The Erdős–Selfridge problem with square-free moduli (arXiv:1901.11465; Algebra & Number Theory 15 (2021) 609–626)](https://arxiv.org/abs/1901.11465)（2019）：一手来源：模无平方因子时必有偶数模。
  > One particularly notorious question, due to Erdős, asks whether there exist covering systems whose moduli are distinct and all odd. We show that if in addition one assumes the moduli are square-free, then there must be an even modulus.
- [Hough, Nielsen: Covering systems with restricted divisibility (arXiv:1703.02133; Duke Math. J. 168 (2019) 3261–3295)](https://arxiv.org/abs/1703.02133)（2017）：一手来源：任何不同模覆盖系都有一个模被 2 或 3 整除。
  > We prove that every distinct covering system has a modulus divisible by either 2 or 3.
- [Ke Xiang: A finite counterexample to Zhi-Wei Sun's disjoint left cosets conjecture for general groups (Zenodo 预印本记录，2026-12-04，doi:10.5281/zenodo.24818450)](https://zenodo.org/api/records/24818450)（2026）：一手来源：声称给出孙智伟不相交陪集猜想（一般群）的有限反例，不涉及整数情形。
  > The manuscript constructs 2,161 pairwise disjoint left cosets in a group of order 12,960, with the greatest common divisor of the subgroup indices equal to 2,160 for every distinct pair. This concerns the general-group assertion in MathOverflow question 316709, not the integer-group case.
- [Ke Xiang: A finite counterexample to Zhi-Wei Sun's disjoint left cosets conjecture for general groups (Zenodo 预印本记录，2026-12-04，doi:10.5281/zenodo.24818450)](https://zenodo.org/api/records/24818450)（2026）：反例稿件的核验状况：有 Lean 模块（依赖 native_decide）和独立核验程序；AI 工具有实质贡献；未经同行评审。
  > five Lean modules with pinned dependencies and their original build log, and independent Python and JavaScript checkers. The logged axiom report includes seven native_decide computation dependencies. Ke Xiang organized the work and verification and prepared the materials for release. Generative AI tools, including Codex, made substantial contributions to the reasoning and code. This is an author-submitted research manuscript, not an independent adjudication of priority or a peer-reviewed publication.
- [GitHub 1337isnot1337/solved-conjectures: Sun's disjoint cosets（第三方追踪仓库，只作线索）](https://github.com/1337isnot1337/solved-conjectures/blob/2ccff4fd2a7b8aeca4e9d524db6ff4a97a650b68/research/bounty-continuation-2026-11-21/sun-cosets/README.md)（2026）：第三方复述该反例的构成（指标 2160 出现 2159 次，另两个指标为 4320 和 6480），并指出整数剩余类情形是另一回事。
  > Ke Xiang (4 December, manuscript and certificate) disproved the general group assertion. In a group of order 12,960 the construction gives 2,161 disjoint left cosets. The index 2,160 occurs 2,159 times and the other two indices are 4,320 and 6,480. Every pair has gcd 2,160. This leaves the question for integer residue classes separate.
- [Zhi-Wei Sun: A challenging problem on disjoint cosets（MathOverflow，2018-12-02 提问）](https://mathoverflow.net/questions/316709)（2018）：猜想提出者 2018 年的说法：一般群只证到 k ≤ 5，2010 年后无进展。
  > In 2008 Wan-Jie Zhu proved the conjecture for $k=3,4$ with $G$ a general group, see arXiv:0807.2207. In 2010, Zhu Gong (another student of Nanjing University whose bachelor thesis was supervised by me) confirmed the conjecture for $k=5$ (again with $G$ a general group). Since 2010, there is no further progress on the conjecture.
- [Fornal, Yu-Chen Sun: On the problem of large gcd for disjoint residue classes (arXiv:2607.24655，预印本)](https://arxiv.org/abs/2607.24655)（2026）：2026 年 7 月：整数情形（两两不相交的 k 个剩余类）最大公因子的下界被推到接近 k（摘要里的不等式见 progress），仍不是猜想本身。
  > The proof uses a complete graph whose edges are colored by the gcds of the corresponding moduli, together with a structural lemma, a sieve-theoretic partition, Möbius inversion, and the discrete Fourier transform.
- [Wikipedia: Sierpiński number](https://en.wikipedia.org/wiki/Sierpi%C5%84ski_number)（2026）：原文顺带提到的「78557 是最小的 k 使 k·2^n+1 总为合数」的猜想仍未解决（见 notes，未单列）。
  > It is unknown whether 78557 is actually the smallest Sierpiński number. This is known as the Sierpiński problem.
- [Zhi-Wei Sun: On combinatorial properties of covers of groups by cosets（Hexagon 预印本 2612.07308，2026-12-24）](https://hexagonmath.org/pdf/2612.07308v1)（2026）：猜想提出者本人写明 Xiang 的例子与他的猜想（式 3.5）矛盾。
  > For every pair the gcd is 2160 < 2161, contradicting (3.5).
- [Zhi-Wei Sun: On combinatorial properties of covers of groups by cosets（Hexagon 预印本 2612.07308，2026-12-24）](https://hexagonmath.org/pdf/2612.07308v1)（2026）：第二个独立的反例，在 864 阶的可解群里。
  > On 22 December 2026, M. Pozzi [10] gave a counterexample even in a solvable group
- [Zhi-Wei Sun: On combinatorial properties of covers of groups by cosets（Hexagon 预印本 2612.07308，2026-12-24）](https://hexagonmath.org/pdf/2612.07308v1)（2026）：提出者据此把猜想改为只对次正规子群提出。
  > In view of these counterexamples, we propose the following version of
- [Margolis, Schnabel: The Herzog-Schönheim Conjecture for small groups and harmonic subgroups (arXiv:1803.03569)](https://arxiv.org/abs/1803.03569)（2018）：Herzog–Schönheim 猜想对阶小于 1440 的群成立。
  > holds for any group $G$ of order smaller than $1440$
- [Menon: The Herzog–Schönheim Conjecture for Solvable Groups (arXiv:2611.11002，预印本)](https://arxiv.org/abs/2611.11002)（2026）：声称可解群情形成立；预印本，附 Lean 形式化。
  > We prove the conjecture for all solvable groups, finite or infinite.
- [Owens, Hart: The Herzog-Schönheim conjecture for almost simple groups (arXiv:2612.23369，预印本)](https://arxiv.org/abs/2612.23369)（2026）：声称有限几乎单群情形成立；一般情形仍没有。
  > We prove the conjecture for every finite almost simple group

备注：整篇状态由子问题按规程取：题名问题已解决、Erdős–Selfridge 猜想未解决、孙智伟猜想只有声称，合起来是「部分解决」；即使孙智伟猜想那一条改判，整篇也不变。几处判断：（1）Erdős–Selfridge 的「模无平方因子情形」成书后成了定理，文献里也单独成题（论文题名就叫 The Erdős–Selfridge problem with square-free moduli），按规程可以单列为已解决的子问题；这里拿不准它算「有自己名字的情形」还是「对某一类对象成立」，保守地没有单列，只写进该子问题的进展。（2）孙智伟猜想记「有解决声称」依据的是门槛 (b)（附 Lean 形式化并通过构建）和 (c)（提出者本人在预印本里承认）。二审（GPT）据后者判「已解决」；规程写明只在预印本里被复述的记 claimed，维持 claimed；我没有下载和运行反例的核验文件，GitHub 仓库只是线索。作者写明 AI 工具有实质贡献、Lean 依赖 native_decide，可信度应相应打折。（3）Herzog–Schönheim 猜想初稿没有单列，二审（GPT）列出后补上，整篇状态不变；二审据 1440 阶以内等结果判它「部分解决」，规程把「又对几类对象验证成立」记 unsolved，故记 unsolved。另两件没有单列：「78557 是最小的 Sierpiński 数」的猜想（属于应用举例，维基百科称仍未知）；Fibonacci 数列是否含无穷多素数（让步从句里的背景）。（4）Hough 的 arXiv 摘要写上界 10^18，正式发表版与后续文献都写 10^16，以后者为准。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/050.json`](../data/status/math/050.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
