# 黎曼 (Riemann)zeta 函数在奇正整数点处值的超越性

Transcendence of Values of Riemann Zeta Function at Odd Positive Integers

《10000 个科学难题·数学卷》第 56 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

原文的猜想是：对每个 n≥1，ζ(2n+1) 都是超越数；成书时连一个超越的例子都不知道。这个状态一直持续到 2026 年 12 月初（12 月 2 日的预印本还写「没有一个奇 zeta 值已知是超越的」）。2026 年 12 月 12 日 OpenAI 在公开的 GitHub 库里放出一份由其内部模型生成的手稿，声称证明 π, ζ(3), ζ(5), … 在代数数域上代数无关（这推出每个 ζ(2n+1) 超越），并附 Lean 形式化；库的说明写明 Lean 证明了这一命题。它没有经过同行评审，也没有查到数论专家对数学内容的确认，所以记为「有解决声称，待确认」。另外，弱得多的「ζ(5) 是无理数」在 2026 年 9 月由 Fauzan 的预印本声称证明，有 Lean 和 Isabelle 形式化，Fischler、Lai、Sprang、Zudilin 已在自己的预印本里沿用其方法，同样尚未正式发表。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 对任意 n≥1，ζ(2n+1) 是超越数 | 有解决声称，待确认 | 声称：OpenAI 公开库（github.com/openai/math，family 382，2026 年 12 月 12 日加入）里的手稿《Algebraic independence of odd zeta values》（落款 12 月 9 日，署名 OpenAI，库的说明称由未具名的内部模型生成）断言 π, ζ(3), ζ(5), ζ(7), … 在代数数域 Q̄ 上代数无关，这比原文猜想强，直接推出每个 ζ(2n+1) 超越。已有的确认：库内 Lean 形式化的范围说明写明 Lean 证明了这一命题，并列出对应的 Comparator 命题（「π 与全部奇 zeta 值联合代数无关」「每个奇 zeta 值无理、ζ(3) 超越」）；Fradin 与 Bendahi 12 月 13 日的 arXiv 预印本把它称作「OpenAI's theorem」并由它推出别的结果；另有人在 OpenAI 之外重新编译了库里相关的一部分。还缺的：没有同行评审；没有查到数论专家对证明内容或对「Lean 命题就是原问题」的确认；复核这批 Lean 证明的 Sutherland 明说他检查的是形式化命题，命题是否等于论文声称是另一回事；重新编译者自己写明这不算通常意义上已确立。在此之前的状态由 2026 年 12 月 2 日的预印本记录：没有一个奇 zeta 值已知是超越的。 |
| ζ(5) 是无理数（原文未点名的弱形式） | 有解决声称，待确认 | 声称：Aabir Fauzan（Aalto 大学）2026 年 9 月 17 日在 Zenodo 贴出预印本《ζ(5) is irrational》，用有理正规化的 Hankel 行列式构造次数 37n 的整系数多项式 Qₙ，使 0<Qₙ(ζ(5))<exp(−139n²/5)，由此推出无理性并给出无理性度量。已有的确认：有 Lean 4 形式化，并被移植进 Isabelle 的 Archive of Formal Proofs（主定理是 zeta 5 ∉ ℚ，用的是库里已有的 zeta 定义）；Fischler、Lai、Sprang、Zudilin 2026 年 11 月的预印本把它当作已贴出的证明来叙述，并用它的 Hankel 行列式方法把「ζ(3),…,ζ(s) 中无理数的个数」下界改进到 2.78·√(s·loglog s/log s)。还缺的：预印本没有经同行评审发表；沿用它的都还是预印本，其中一篇明写结果「以 Fauzan 的预印本为条件」；维基百科仍称之为 claimed proof。OpenAI 的 Lean 库也列有「每个奇 zeta 值无理」的命题，那是另一条独立的声称。 |

**声称的解法**：手稿的思路：Brown 的「motivic 多重 zeta 值」代数里，基定理和 ζ^m(2), ζ^m(3), ζ^m(5), … 的代数无关性是已知的（Brown 2012）；问题在于取数值的周期映射 per 会不会有非零的核。手稿声称证明 per 在系数扩到 Q̄ 之后是单射：把权不超过 N 的 motivic 值看成一个簇 T_N 上的正则函数，积分给出其上一个点 P_N，再用同批手稿《Monodromy and algebraic relations among periods》里的「轨道界」（来自它称为 arithmetic tensor geometry 的理论）证明 P_N 满足的代数方程在整条 Betti 张量自同构群轨道上都成立，从而没有多余的代数关系。附 Lean 4 形式化（库内 Comparator 命题 HoffmanBasis.lean、RiemannZetaValues.lean）。

- 结果：声称（未经同行确认）：π, ζ(3), ζ(5), ζ(7), … 在代数数域 Q̄ 上代数无关，因此每个 ζ(2n+1) 都是超越数，原文猜想成立；同时声称以 2、3 为字母的 Hoffman 多重 zeta 值构成多重 zeta 值代数在 Q 和 Q̄ 上的基（含 Zagier 维数公式）。
- 作者与年份：OpenAI（手稿署名 OpenAI；库的说明称手稿和证明材料由未具名的内部模型生成），2026

**目前进展到哪一步**：（1）声称出现之前的已确认结果都是关于无理性的：ζ(3) 无理（Apéry）；ζ(5), ζ(7), ζ(9), ζ(11) 中至少一个无理（Zudilin）；成书后「ζ(3),…,ζ(s) 中无理数的个数」的下界几经改进，2026 年 11 月 Fischler、Lai、Sprang、Zudilin 的预印本给出对充分大的奇数 s 至少有 2.78·√(s·loglog s/log s) 个，比此前最好的估计多出一个常数乘 √(loglog s) 的因子。超越性方面直到 2026 年 12 月 2 日仍是「一个都不知道」。（2）ζ(5) 无理：Fauzan 2026 年 9 月的预印本声称证明，有 Lean、Isabelle 形式化，被本领域几位主要作者沿用，尚未正式发表。（3）全部奇 zeta 值超越：OpenAI 2026 年 12 月的手稿声称证明更强的代数无关性，有 Lean 形式化，已被别人的预印本引用。已有的确认限于机器检查和预印本里的沿用。还缺：同行评审的发表，或数论专家的综述、问题列表明确写「奇 zeta 值的超越性（代数无关性）已证」，以及专家确认 Lean 里的命题就是原问题。出现其中任何一项，这一篇应改为「已解决」；如果 OpenAI 的证明被发现有不可修补的缺口而 Fauzan 的结果被确认，则应改为「部分解决」（ζ(5) 无理）。

**来源**

- [OpenAI: Algebraic independence of odd zeta values（手稿，落款 2026-12-09，openai/math 库 preprints 目录）](https://raw.githubusercontent.com/openai/math/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf)（2026）：OpenAI 手稿的主定理：π 与全部奇 zeta 值代数无关（抽出的 PDF 文字丢了上划线，原文是在代数数域 Q̄ 上；摘要同句）。
  > Theorem 1.1. The numbers π, ζ(3), ζ(5), ζ(7), . . . are algebraically independent over Q.
- [OpenAI: Algebraic independence of odd zeta values（手稿，落款 2026-12-09，openai/math 库 preprints 目录）](https://raw.githubusercontent.com/openai/math/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf)（2026）：方法的核心声称：周期映射 per: Q̄⊗H→C 是单射（H 为 Brown 的 motivic 多重 zeta 值代数）。
  > We prove that this map is injective.
- [openai/math: lean/docs/382.md（family 382 的 Lean 形式化范围说明）](https://raw.githubusercontent.com/openai/math/main/lean/docs/382.md)（2026）：库的 Lean 范围说明把「π, ζ(3), ζ(5), … 在 Q̄ 上联合代数无关」列为 Lean 已证明的内容。
  > The numbers $\pi,\zeta(3),\zeta(5),\ldots$ are jointly algebraically independent over $\overline{\mathbb Q}$.
- [openai/math: lean/docs/382.md（family 382 的 Lean 形式化范围说明）](https://raw.githubusercontent.com/openai/math/main/lean/docs/382.md)（2026）：对应的 Comparator 命题之一：每个奇 zeta 值无理、ζ(3) 超越（另一行是 HoffmanBasis.lean 的联合代数无关）。
  > | Irrationality of every odd zeta value from $\zeta(3)$ onward and transcendence of $\zeta(3)$ | [RiemannZetaValues.lean](../ComparatorChallenges/RiemannZetaValues.lean#L37-L64) |
- [openai/math: README.md](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：手稿和证明材料由未具名的 OpenAI 内部模型生成。
  > This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model.
- [openai/math: README.md](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：OpenAI 自己把这些手稿定位为原始研究数据而非成稿论文：没有经过同行评审。
  > In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers. We defer to the math community completely on matters of credit, precedence, and concurrent work.
- [openai/math: history.md（2026-12-12 条）](https://raw.githubusercontent.com/openai/math/main/history.md)（2026）：2026 年 12 月 12 日的更新记录：超越性这一族（family 382，含奇 zeta 值手稿）在这一天加入，方法来自 arithmetic tensor geometry。
  > Perhaps surprisingly, the Euclidean geometry of tensors developed into a theory of [arithmetic tensor geometry](preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) that turned out to be useful for studying transcendence.
- [Fradin, Bendahi: On the algebraic independence of families of gamma derivatives (arXiv:2612.20550)](https://arxiv.org/abs/2612.20550)（2026）：作者以外的人在自己的预印本里把它当作定理沿用（仍是预印本，不是同行评审刊物）。
  > Both theorems follow from OpenAI's theorem on the algebraic independence of $π$ and the odd zeta values
- [Ferreira da Silva: The transcendence of Gieseking's constant in OpenAI's Lean library: a formal corollary and an extraction (Hexagon 预印本 2612.03971v1，平台标注人写与 AI 生成混合)](https://hexagonmath.org/abs/2612.03971)（2026）：在 OpenAI 之外重新编译库中相关部分的人的说法：机器检查通过，但没有 OpenAI 以外的数学家审过，不算通常意义上已确立。（这里的 Theorem A 是库里关于 Dirichlet L 值的更一般的定理，摘要说它对平凡特征的情形包含 ζ(3), ζ(5), … 的代数无关性。）
  > We do not claim that this is established in the usual mathematical sense: Theorem A rests on a formal proof that compiles and has been checked by machine, but of which no human-readable version has been published and which, to our knowledge, no mathematician outside OpenAI has reviewed.
- [Sutherland: Schanuel’s conjecture: verification status（openai/math family 382 的九个挑战命题的复核页）](https://math.mit.edu/~drew/schanuel/)（2026）：独立复核者对这类检查的限定：检查的是形式化命题，命题是否等于论文声称不在其内。该页列的九个挑战是 Schanuel 猜想等，不含奇 zeta 值的两个命题。
  > The statements checked are those in OpenAI’s challenge files; whether they say what the papers claim is a separate question, not settled by these checks.
- [J. D. Wei, G. Wei: Odd zeta values and the secant kernel, II (arXiv:2612.03572)](https://arxiv.org/pdf/2612.03572)（2026）：声称出现之前（2026 年 12 月 2 日）的状态：没有一个奇 zeta 值已知是超越的。
  > No odd zeta value is known to be transcendental, while the period conjecture [28] and its motivic forms [1, 11, 25] predict that π, ζ(3), ζ(5), . . . are algebraically independent.
- [J. D. Wei, G. Wei: Odd zeta values and the secant kernel, II (arXiv:2612.03572)](https://arxiv.org/pdf/2612.03572)（2026）：ζ(5) 无理：Fauzan 2026 年贴出证明，已有机器检查。
  > in 2026 Fauzan posted a proof, by Hankel determinants, that ζ(5) is irrational [16]; the proof has been machine-checked [26].
- [Fauzan: ζ(5) is irrational (Zenodo 预印本 v1, 2026-09-17)](https://zenodo.org/records/22826419)（2026）：Fauzan 预印本声称的结果和方法。
  > We prove that ζ(5) is irrational. The proof constructs integer polynomials Qₙ of degree 37n with 0 < Qₙ(ζ(5)) < exp(−139n²/5) for all sufficiently large n. These polynomials are rationally normalized Hankel determinants.
- [Fischler, Lai, Sprang, Zudilin: Many more odd zeta values are irrational (arXiv:2611.16156)](https://arxiv.org/pdf/2611.16156)（2026）：本领域主要作者的叙述：Rivoal 的九个数、Zudilin 的 ζ(5), ζ(7), ζ(9), ζ(11) 中至少一个无理之后，ζ(5) 本身的无理性一直完全开放；他们把 Fauzan 的稿件当作已贴出的证明并沿用其方法。
  > Rivoal showed [15] that, among the nine numbers ζ(5), ζ(7), . . . , ζ(21), at least one is irrational. This was refined by the fourth author [17]: at least one of ζ(5), ζ(7), ζ(9), ζ(11) is irrational. But the irrationality of ζ(5) itself was still very open. On September 17, 2026, a few weeks after powerful AI tools became available, Fauzan posted online a proof that ζ(5) is irrational [7]. The principal idea was a new use of Hankel determinants.
- [Fischler, Lai, Sprang, Zudilin: Many more odd zeta values are irrational (arXiv:2611.16156)](https://arxiv.org/abs/2611.16156)（2026）：无理奇 zeta 值个数下界的最新改进：至少 2.78·√(s·loglog s/log s) 个，比此前最好的估计多一个常数乘 √(loglog s) 的因子；证明用到 Fauzan 的 Hankel 行列式方法。
  > We prove that for any sufficiently large odd integer $s$, there exist at least \[ 2.78 \, \sqrt{\frac{s \log\log s}{\log s}} \] irrational values among $ζ(3), ζ(5), \dots, ζ(s)$, where $ζ$ is the Riemann zeta function. This improves on the best known estimate by a constant factor times $\sqrt{ \log\log s}$. The proof combines the elimination technique and an arithmetic lemma of Fischler--Sprang--Zudilin, the hypergeometric constructions of Lai--Yu, and the Hankel determinant method that appeared in the proof that $ζ(5)$ is irrational posted by Fauzan on September 17, 2026.
- [Hyman: The Irrationality of ζ(5) (Archive of Formal Proofs, 2026-10-26)](https://www.isa-afp.org/entries/Zeta_5_Irrational.html)（2026）：ζ(5) 无理的 Isabelle 形式化（由 Lean 4 形式化移植），主定理用库里已有的 zeta 定义陈述。
  > The main theorem is zeta 5 ∉ ℚ for the zeta of the AFP entry Zeta_Function
- [Giraudin: A new upper bound for the irrationality exponent of ζ(5) (arXiv:2611.01708)](https://arxiv.org/abs/2611.01708)（2026）：沿用 Fauzan 结果的后续预印本明写以该预印本为条件：结果尚未被当作已确立。
  > The result is conditional on Fauzan's preprint.
- [Wikipedia: Particular values of the Riemann zeta function](https://en.wikipedia.org/wiki/Particular_values_of_the_Riemann_zeta_function)（2026）：维基百科对 ζ(5) 无理性的措辞仍是 claimed proof。
  > A 2026 preprint by Aabir Fauzan contains a claimed proof of the irrationality of ζ(5), and a subsequent formalization was claimed in Lean.

备注：1) 档位：OpenAI 的声称只有手稿加 Lean 形式化，按规程 claimed 门槛 (b)（有完整形式化证明并通过机器检查）和 (c)（他人预印本沿用）记 claimed；形式化验证本身不算确认。若只认同行确认过的结果，这一篇仍是未解决。confidence 记 medium 指「此前开放、现有未确认的证明声称」这一点证据充分；证明本身对不对我无法判断。2) 我没有运行任何 Lean 代码。「Lean 证明了联合代数无关」取自 OpenAI 自己的范围说明；我没有查到专门针对 HoffmanBasis、RiemannZetaValues 这两个挑战命题的第三方复核页（Sutherland 的 family 382 页面列的九个挑战不含它们；Hexagon 稿重新编译的是库里另一条更一般的 Dirichlet L 值定理所依赖的部分）。检索里的新闻聚合页说 Sutherland 的检查覆盖了三个新问题族，没有读到他本人关于这两个命题的页面，所以没有写进记录。3) 第二个子问题（ζ(5) 无理）原文没有点名，是按规程「文献里有自己名字的弱形式可以单列」加的；它目前只到 claimed，所以不影响整篇档位。OpenAI 手稿提到「两份预印本报告了 ζ(5) 无理的证明」，第二份我没有查。MathOverflow 上有人对 Fauzan 稿表示怀疑并称其明显由 AI 生成（匿名评论，未引用）。4) 手稿落款 12 月 9 日，目录名写 December-11-2026，库的更新记录写 12 月 12 日加入。「Lindemman」同样是印刷如此。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/056.json`](../data/status/math/056.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
