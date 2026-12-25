# 沙努尔 (Schanuel) 猜想

Schanuel's Conjecture

《10000 个科学难题·数学卷》第 48 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

原文讲的是 Schanuel 猜想（n 个在有理数域上线性无关的复数连同它们的指数，2n 个数里至少有 n 个代数无关），以及它包含的三件事：代数数的对数之间的代数无关性、四指数猜想、e 与 π 的代数无关性，成书时全都没有证明。直到 2026 年 11 月，专家综述仍写 n ≥ 2 的一般情形开放。2026 年 12 月 12 日 OpenAI 公布了由其内部模型生成的 21 页手稿，声称证明了 Schanuel 猜想，上面三件事都随之成立；手稿附 Lean 形式化，MIT 的 Andrew Sutherland 独立重建后报告这几条命题全部通过机器检查。手稿没有经过同行评审，也没有查到数论专家读懂证明后的书面确认，所以记为「有解决声称，待确认」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Schanuel 猜想（一般情形） | 有解决声称，待确认 | 2026 年 12 月 OpenAI 的手稿声称对任意复数组证明了它，附 Lean 形式化。形式化的命题与 google-deepmind 的 Formal Conjectures 库里 Schanuel 猜想的文字相同，Sutherland 独立重建后全部检查通过。未经同行评审。此前 n = 1 是 Lindemann 的定理，Pila 2026 年 11 月的综述写 n ≥ 2 一般情形开放。 |
| 对数代数无关性猜想 | 有解决声称，待确认 | 是 Schanuel 猜想在所有指数都是代数数时的特例。OpenAI 手稿写明由其主定理得到；Lean 里另有单独的定理 algebraicIndependent_logarithms，命题是「指数为代数数的一族复数若在有理数域上线性无关，则在代数数域上代数无关」，与原文一致，Sutherland 检查通过。同样未经同行评审。 |
| 四指数猜想 | 有解决声称，待确认 | 由对数代数无关性推出。OpenAI 手稿声称证明了四指数猜想及其强形式；Lean 命题与 Formal Conjectures 库的文字相同，Sutherland 检查通过。同样未经同行评审。 |
| e 与 π 的代数无关性 | 有解决声称，待确认 | 取 x₁ = 1, x₂ = πi 就是 Schanuel 猜想的特例。OpenAI 手稿声称 e, π, log π, e^π, π^e 五个数联合代数无关；Lean 里「e 与 π 代数无关」的命题与 Formal Conjectures 库的文字相同，Sutherland 检查通过。同样未经同行评审。 |

**声称的解法**：把每个 z_j 写成 du/u 沿一条从 1 到 e^{z_j} 的路径的积分，于是问题变成这些积分（周期）之间有没有多项式关系。端点都是代数数时，伽罗瓦群在 2-adic 同调上对路径作缩放和平移，这些像撑满了所考虑的多项式空间的对偶，借助配套手稿里的算术估计就排除了任何非零关系。端点有超越数时，让端点在代数簇上变动，在邻近的代数点上做高度和指标估计，再比较多项式在单位元处的零点阶，得出矛盾。所用的核心估计来自同批发布的另一份手稿《Monodromy and algebraic relations among periods》。

- 结果：声称：对任意 m 个复数 z₁, …, z_m，由它们和它们的指数生成的域在有理数域上的超越次数，不小于这些数张成的有理线性空间的维数（即 Schanuel 猜想）。推论包括代数数的对数的代数无关性、四指数猜想及其强形式、e 与 π 的代数无关性。
- 作者与年份：OpenAI（署名为机构；手稿由一个未具名的内部模型生成），2026

**目前进展到哪一步**：已有的确认：（1）形式化。OpenAI 的 Lean 库证明了上面四条命题；Sutherland 在自己的环境里重建（近 6000 个模块、141 万行），2026 年 12 月 19 日的页面写所有命题通过全部检查，只有一项附加的整库重放因内存不足没跑完，换另一个检查器重放通过。Schanuel、四指数、e 与 π 三条命题的文字与 Formal Conjectures 库里的声明相同。（2）沿用。Adiprasito 与 Bucić 2026 年 12 月的论文（作者写明全文经自己消化重写）直接用它推广自己的上界；Li Xiang 的预印本用了同一个 Lean 库里的定理。（3）保留。Bryant 与 Tupper 称这批手稿是「声称证明」；Balani 12 月 23 日的版本引用了 OpenAI 的稿子，仍把 Schanuel 猜想当作假设写进定理；Pasten 对媒体说此前「完全不知道怎么下手」，而这份证明很短。还缺什么：同行评审的发表；数论专家读过证明（连同它依赖的几百页配套手稿）之后的书面确认；Sutherland 明说命题是否就是论文所称不在他的检查之内。什么时候改成「已解决」：手稿正式发表，或专家综述、问题列表写明已证，或同行评审的论文把它当定理引用。声称之前的确认结果只有带附加条件的情形，例如 Bays、Kirby、Wilkie 2010 年证明：对指数超越的实数（除可数个之外的所有实数）作幂运算时，类似 Schanuel 的不等式成立。

**来源**

- [OpenAI: Schanuel’s conjecture（手稿，落款 2026-12-09，仓库版本 2026-12-11）](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf)（2026）：手稿摘要：声称证明 Schanuel 猜想。
  > We prove Schanuel’s conjecture. If m complex numbers are linearly independent over the rationals, then among these numbers and their exponentials at least m are algebraically independent over Q.
- [OpenAI: Schanuel’s conjecture（手稿，落款 2026-12-09，仓库版本 2026-12-11）](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf)（2026）：手稿：对数代数无关性猜想和四指数猜想由主定理得到。
  > This gives the algebraic independence conjecture for logarithms [23, Conjecture 3.3]. It also settles the four exponentials conjecture
- [OpenAI: Schanuel’s conjecture（手稿，落款 2026-12-09，仓库版本 2026-12-11）](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf)（2026）：手稿自述证明所用的理论是借助 AI 发展出来的。
  > The theory of arithmetic tensor geometry, developed with AI, enters this proof through
- [openai/math: Lean 形式化范围说明 docs/382.md](https://raw.githubusercontent.com/openai/math/main/lean/docs/382.md)（2026）：形式化范围说明：复数情形的 Schanuel 猜想已形式化，并给出 e 与 π 的代数无关性。
  > In particular, the complex conjecture gives algebraic independence of $e$ and $\pi$.
- [Andrew Sutherland (MIT): Schanuel’s conjecture: verification status（2026-12-19 更新）](https://math.mit.edu/~drew/schanuel/)（2026）：独立重建：全部命题通过检查；一项附加的整库重放没跑完，换检查器后通过。
  > Current state: every challenge passes every check. One supplementary check of the whole build, a replay of everything by Lean’s kernel in a single process, ran out of memory and did not complete; the same replay with lean4lean passes
- [Andrew Sutherland (MIT): Schanuel’s conjecture: verification status（2026-12-19 更新）](https://math.mit.edu/~drew/schanuel/)（2026）：检查的边界：命题是否等于论文所称，不在检查之内。
  > The statements checked are those in OpenAI’s challenge files; whether they say what the papers claim is a separate question, not settled by these checks.
- [Andrew Sutherland (MIT): Schanuel’s conjecture: verification status（2026-12-19 更新）](https://math.mit.edu/~drew/schanuel/)（2026）：形式化的主命题：线性无关的 n 个复数，连同指数生成的域超越次数至少为 n，与原文一致。
  > theorem schanuel (n : ℕ) (z : Fin n → ℂ) (h : LinearIndependent ℚ z) : n ≤ Algebra.trdeg ℚ (adjoin ℚ (Set.range z ∪ Set.range (cexp ∘ z)))
- [Andrew Sutherland (MIT): Schanuel’s conjecture: verification status（2026-12-19 更新）](https://math.mit.edu/~drew/schanuel/)（2026）：形式化的对数代数无关性命题。
  > Rationally independent complex logarithms of algebraic numbers are algebraically independent. -/ theorem algebraicIndependent_logarithms
- [Andrew Sutherland (MIT): Schanuel’s conjecture: verification status（2026-12-19 更新）](https://math.mit.edu/~drew/schanuel/)（2026）：形式化的四指数命题，与原文 d = l = 2 的情形一致。
  > theorem four_exponentials_conjecture (x : Fin 2 → ℂ) (y : Fin 2 → ℂ) (h1 : LinearIndependent ℚ x) (h2 : LinearIndependent ℚ y) : ∃ i j : Fin 2, Transcendental ℚ (exp (x i * y j))
- [Andrew Sutherland (MIT): Schanuel’s conjecture: verification status（2026-12-19 更新）](https://math.mit.edu/~drew/schanuel/)（2026）：形式化的 e 与 π 代数无关命题。
  > theorem algebraicIndependent_e_pi : AlgebraicIndependent ℚ ![e, π]
- [Adiprasito, Bucić: The unit distance problem in typical ℓp norms (arXiv:2612.22898)](https://arxiv.org/pdf/2612.22898)（2026）：作者以外的学者在自己的论文里沿用这个结果。
  > The recent proof of Schanuel’s conjecture by OpenAI extends our upper bounds to every real transcendental p > 1 that is algebraic over Q(e, π)
- [Adiprasito, Bucić: The unit distance problem in typical ℓp norms (arXiv:2612.22898)](https://arxiv.org/pdf/2612.22898)（2026）：沿用它的这篇论文，全文经两位作者自己消化重写。
  > We decided to post the current writeup, as it has been digested and rewritten by the authors
- [Balani: Uniform mixing of continuous-time quantum walks on cycles and Schanuel’s conjecture (arXiv:2612.33602v2，2026-12-23)](https://arxiv.org/pdf/2612.33602)（2026）：声称发布之后，引用了 OpenAI 手稿的论文仍把 Schanuel 猜想当作假设。
  > Our second result concerns all cycles and is conditional on Schanuel’s conjecture.
- [Bryant, Tupper: Euclidean Tensor Geometry and Diversity Theory (arXiv:2612.34058)](https://arxiv.org/pdf/2612.34058)（2026）：研究同一套张量理论的学者把这批手稿称为「声称证明」。
  > The manuscript introduced concepts underpinning subsequent manuscripts claiming proofs for some of the most famous conjectures in theoretical computer science and number theory
- [Pila: On the work of Jacob Tsimerman (arXiv:2611.30644，2026-11-23)](https://arxiv.org/pdf/2611.30644)（2026）：声称出现前三周的专家综述：n ≥ 2 的一般情形开放（引文里的 Q 在原文中带上划线，指代数数域）。
  > It is open in general for n ≥ 2. The special case where all the zi ∈ Q recovers the Lindemann-Weierstrass Theorem
- [openai/math: README](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：OpenAI 自己对这批手稿的定位。
  > In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers.
- [Scientific American: Math war erupts as OpenAI undercuts Anthropic proof claims（2026-12-12）](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/)（2026）：数论学者 Hector Pasten 对媒体的评价。
  > “We had no idea how to approach it; the proof by OpenAI is very short, and Anthropic has not claimed it.”
- [Wikipedia: Schanuel's conjecture](https://en.wikipedia.org/wiki/Schanuel%27s_conjecture)（2026）：条目把现状写作「声称的证明」。
  > A claimed proof of the conjecture, obtained using artificial intelligence, was published by OpenAI in 2026.
- [Bays, Kirby, Wilkie: A Schanuel property for exponentially transcendental powers (Bull. Lond. Math. Soc. 42 (2010), 917–922；读到的是 2008 年预印本摘要)](https://arxiv.org/abs/0810.4457)（2008）：带附加条件的已证情形。
  > We prove the analogue of Schanuel's conjecture for raising to the power of an exponentially transcendental real number. All but countably many real numbers are exponentially transcendental.

备注：判法：claimed 靠门槛 (b)（完整形式化并通过机器检查，且我在 Sutherland 页面上读过四条命题的全文，用的都是 Mathlib 的标准对象，与原文一致）和 (c)（Adiprasito–Bucić 在自己消化重写过的论文里沿用）。不靠 (a)：署名是机构，手稿由模型生成。对数那一条命题没有「与 Formal Conjectures 文字相同」的标注，是我自己对照原文读的。不到 solved：没有评审发表，也没查到专家综述或问题列表写明已解决；《科学美国人》说「证明也已得到验证」指的是 Lean 检查。我没有自己运行 Lean。维基百科四指数猜想条目的导语已把它写成定理，但正文说的是「声称的、机器生成的证明」，以正文和一手来源为准。Li Xiang 的预印本（arXiv:2612.21001）自述没有核对所引手稿的全部论证，所以没拿它撑 (c)。四指数猜想在原文里只说「人们进一步猜想」，没有直接写「尚未证明」，单列它不影响整篇档位。「几百页配套手稿」取自二手博客对同批手稿页数的统计（三份基础手稿共 447 页），没有逐份核对。这篇的结论对时间敏感，核查时离声称发布只有 13 天，建议几个月后复查。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/048.json`](../data/status/math/048.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
