# 傅里叶 (Fourier) 变换的限制性问题

Restriction Problem of The Fourier Transform

《10000 个科学难题·数学卷》第 122 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

一个函数的傅里叶变换通常只在「几乎处处」的意义下有定义，在球面这样薄薄的一层上取值本来没有意义。限制性问题问：当函数属于哪些可积性类时，它的傅里叶变换仍可以有意义地限制到球面或锥面上，并受原函数控制。原文列出两个猜想，分别给出球面和锥面的准确范围。成书后锥面在五维空间的情形已经证明并发表。2026 年 10 月 OpenAI 公布了一份由模型写出的证明，声称解决更强的「局部光滑化猜想」，由它推出一切维数球面和锥面猜想的主要范围，球面部分附有计算机检查过的证明；次月 Chung 的预印本补上球面的临界边界线，再用一条 2009 年发表的定理，就能传到高一维的锥面。这些新结果都未经期刊评审，所以球面和六维以上的锥面都算「有人声称解决」，整篇也是。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 球面的限制性猜想（n ≥ 3） | 有解决声称，待确认 | 此前的已确认结果都只扩大了范围：三维从 Tao 的 p' > 10/3 推进到 Wang–Wu 的 3+3/14 等。2026 年 10 月 26 日 OpenAI 公布的手稿声称证明一切维数的局部光滑化猜想，推出球面猜想在两个不等式都严格时成立，这一部分有 Lean 形式化。2026 年 11 月 8 日 Chung 的预印本在此基础上补上等号那条边界线（q = p'(n−1)/(n+1)），得到与原文完全一致的范围，作者称全文有 Lean 形式化，并经内核重放。必要性方向成书前已知。 |
| 锥面的限制性猜想（n ≥ 6） | 有解决声称，待确认 | 已评审发表的结果仍只是改进范围（Ou–Wang；Wang 2026 年发表于 J. Fourier Anal. Appl.）。声称：OpenAI 2026 年 10 月 26 日公布的同一份手稿在推论 9.3（式 9.4）写明，截断锥面在两个不等式都严格时成立，用的是 Nicola 2009 年发表的切片论证：球面上某一对 (p, q) 的估计成立，高一维锥面上同一对 (p, q) 的估计就成立。所依赖的球面结果有 Lean 形式化，切片这一步没有。等号那条边界线手稿没有声称；把 Chung 2026 年 11 月含等号的球面结果代入 Nicola 的定理可以推得，但没有哪篇论文写出这个锥面结论。 |
| 锥面的五维情形（n = 5，原文未单独点名） | 已解决 | Yumeng Ou 与 Hong Wang 用多项式划分方法证明，2017 年贴出，2022 年发表于 J. Eur. Math. Soc. 24 卷 3557–3595 页。后来的论文把 n = 3、4、5 列为已知情形。 |

**声称的解法**：从波动方程的解造出守恒的正矩阵场，再解一个四元数 Monge–Ampère 方程来控制波，得到一切维数的局部光滑化估计；把球面上的函数看作聚焦的球面波，就得到球面在严格范围内的估计，Chung 在此基础上补上等号情形。锥面可以切成一层层大小不同的球面，对每层用球面估计再合起来（Nicola 的切片论证），就得到高一维锥面的估计。五维锥面用的是多项式划分方法。

- 结果：肯定解决（声称）：球面（n ≥ 3）的限制性猜想在与原文一致的完整范围内成立；六维以上的截断锥面在两个不等式都严格时成立，等号边界线可由球面结果推得。五维锥面已由 Ou–Wang 证明并发表
- 作者与年份：OpenAI（机构署名，内部模型写出）；Chung（球面的等号边界线）；Nicola（球面推出锥面的定理，2009 年）；Yumeng Ou、Hong Wang（五维锥面，2022 年发表），2026

**目前进展到哪一步**：（1）已确认：锥面五维（Ou–Wang，2022 年发表）。球面三维以上在 2026 年 10 月之前一直只有部分范围，如 Wang–Wu 的三维 p > 3+3/14，Moreira 的四维 p > 2+356/447。（2）声称：思路是从波动方程的解造出守恒的正矩阵场，再解一个四元数 Monge–Ampère 方程来控制波，得到局部光滑化；把球面上的函数看作聚焦的球面波，就得到球面的结论。OpenAI 局部光滑化手稿（落款 2026 年 10 月 25 日，10 月 26 日公告；此前 9 月 24 日的稿件只处理三维）声称一切维数的局部光滑化、Bochner–Riesz、球面与锥面的严格范围；Chung 补上球面的等号情形。锥面由球面切片得到（手稿推论 9.3，依据 Nicola 2009 年的定理），手稿只写到严格范围。（3）已有的确认：Lean 命题里写有球面延拓估计；Xiangyu Wang 2026 年 11 月的说明性预印本重写了核心证明；同一作者的另一篇论文摘要直接称它为「证明」；Korobenko–Rios–Sawyer 则只说「宣布」。（4）还缺：期刊评审发表，或评审论文、领域学者的综述把它当既成定理；Lean 命题的独立复核；锥面切片这一步的形式化或独立复核。球面结果经评审发表并被别人当定理引用后，球面一条应改记已解决；锥面六维以上另外还要有人写出并核对含等号的完整范围，两条都做到，整篇才改记已解决。

**来源**

- [OpenAI: Local smoothing for the Euclidean wave equation（2026-10-25 手稿）](https://raw.githubusercontent.com/openai/math/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)（2026）：一手来源：球面与锥面严格范围的声称。
  > We obtain Fourier restriction estimates for the sphere, the compact paraboloid, and the truncated cone throughout the interior of the conjectured range
- [OpenAI（同上，引言）](https://raw.githubusercontent.com/openai/math/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)（2026）：锥面由球面切片得到。
  > Slicing gives the same bounds for the truncated cone in Rn+1 (Corollary 9.3).
- [OpenAI 公告：Working with academic communities to build scientific understanding（2026-10-26）](https://openai.com/index/building-scientific-understanding-with-academic-communities/)（2026）：公司公告里的声称。
  > Our models produced a proof of the local smoothing conjecture in every dimension and therefore also resolve the Kakeya conjecture and Stein’s restriction conjecture in all dimensions.
- [OpenAI math 仓库：第 079 组结果的 Lean 形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/079.md)（2026）：形式化覆盖球面的严格范围，未提锥面。
  > The formalization also gives uniform Bochner–Riesz multiplier bounds, spherical extension estimates, and Stein square-function bounds in their strict ranges.
- [Chung: The sharp Fourier extension estimate for the sphere (arXiv:2611.11060v1)](https://arxiv.org/abs/2611.11060)（2026）：球面全部范围（含边界线）的声称，具名作者。
  > The full strong Fourier extension estimate for the unit sphere is established in every ambient dimension at least three.
- [Chung（同上，致谢）](https://arxiv.org/pdf/2611.11060)（2026）：作者称有形式化；同段说明用了 ChatGPT。
  > The proofs throughout this paper have corresponding Lean formalizations, covering all 17 numbered theorem, lemma and proposition statements.
- [Xiangyu Wang: OpenAI's proof of the local smoothing conjecture: A harmonic analytic perspective (arXiv:2611.30274v2)](https://arxiv.org/pdf/2611.30274)（2026）：作者以外的学者复述核心证明并说明蕴含关系。
  > Tao [27] proved that the Bochner–Riesz conjecture implies the Fourier restriction conjecture, which in turn implies the Kakeya conjecture
- [Xiangyu Wang: Restriction estimates using multilinear Kakeya (arXiv:2610.17752)](https://arxiv.org/abs/2610.17752)（2026）：把 OpenAI 的结果称为证明；说明此前高维只有部分范围。
  > the resulting exponents were the best known before the recent proof of the local smoothing conjecture by OpenAI.
- [Korobenko, Rios, Sawyer: Martingale averages, Fourier extension and the Schrödinger equation (arXiv:2611.33608)](https://arxiv.org/pdf/2611.33608)（2026）：同行用「宣布」的保留措辞。
  > OpenAI has recently announced proofs of the deterministic analogue on the diagonal p = q [Ope] and of the local smoothing conjecture [OpeLS], in all dimensions.
- [Ou, Wang: A cone restriction estimate using polynomial partitioning (arXiv:1704.05485；J. Eur. Math. Soc. 24 (2022), 3557–3595)](https://arxiv.org/abs/1704.05485)（2017）：锥面五维情形的一手来源。
  > which in particular solves the cone restriction conjecture for $n=5$, and recovers the sharp range for $3\leq n\leq 4$.
- [Xiangyu Wang: On cone restriction estimates in higher dimensions (arXiv:2411.02961v9；J. Fourier Anal. Appl. 32 (2026), no. 6, 111)](https://arxiv.org/pdf/2411.02961)（2026）：后来的论文把五维当作已知定理（下文点名 Barceló、Wolff、Ou–Wang）。
  > is known in dimensions n = 3, 4, 5 through the work of
- [Nicola: Slicing surfaces and Fourier restriction conjecture (arXiv:0804.3696；2009 年发表)](https://arxiv.org/abs/0804.3696)（2008）：球面推出高一维锥面的已知定理。
  > We prove that each of the restriction conjectures for the sphere, the paraboloid, the elliptic hyperboloid in $\mathbb{R}^n$ implies that for the cone in $\mathbb{R}^{n+1}$.
- [Nicola（同上，定理 1.1(a)；Proc. Edinb. Math. Soc. 52 (2009), 515–527）](https://arxiv.org/pdf/0804.3696)（2008）：定理对满足猜想条件（含等号）的某一对 (p, q) 逐对成立：球面上成立，高一维锥面的紧部分上就成立。
  > Then RS ( p → q) holds for every compact subset S of the cone in Rn+1 .
- [Wang, Wu: An improved restriction estimate in R³ (arXiv:2210.03878)](https://arxiv.org/abs/2210.03878)（2022）：此前三维的部分进展。
  > We improve the $L^{p}\rightarrow L^p$ restriction estimate in $\mathbb{R}^3$ to the range $p>3+3/14$
- [Moreira: Refinements on the Restriction and Kakeya problems range in R⁴ (arXiv:2610.06181)](https://arxiv.org/abs/2610.06181)（2026）：四维的部分进展。
  > we extend the restriction range to $p>2+ \frac{356}{447}$

备注：判法。球面：OpenAI 手稿只署机构名，不靠门槛 (a)；占 (b)，Lean 命题用 Mathlib 的球面测度写出延拓估计，但只到严格范围，且我只读到命题文件的定义部分（缓存在小于号处截断），没有编译，也没有查到第三方重放。原文的范围含等号，等号情形靠 Chung：具名作者、完整论证，占 (a)，稿件贴出约七周，用 ChatGPT 协助推导和写作。Chung 致谢里写明 ChatGPT 协助了论证的推导与审查，没有单写「对全文负责」的声明；形式化的审计和内核重放是作者自述，我没有查到公开代码。若不算 Chung，球面和锥面都只在严格范围内有声称，等号线没有着落，严格读两条都应记未解决，整篇会变成部分解决（靠五维锥面）。锥面 n ≥ 6：原文印的是严格的 q' > (p'(n−2)/n)'；但原文引的 Strichartz、Wolff 结果都含等号，文献（Wang 的猜想 1.1）也写 ⩾。照字面读，「仅当」一半与已证结果矛盾，「当」一半正好是手稿推论 9.3 声称的范围；照文献读，等号线没有人明说已证。锥面 n ≥ 6 起初取严记未解决，二审后主会话回一手来源取证，裁定改记有解决声称：手稿推论 9.3（式 9.4）明写截断锥面在猜想范围内部的估计；Nicola 的定理 1.1(a)（arXiv:0804.3696，成书前的 2009 年发表）把球面的 (p, q) 估计逐对传到高一维的锥面；球面一条已记有解决声称。GPT、Gemini 二审都把锥面判为有解决声称。弱点：切片这一步不在形式化范围内；含等号的锥面结论没有哪篇论文写出，只是由 Chung（arXiv:2611.11060）含等号的球面结果加 Nicola 的定理推得，未经别人核对。手稿引的是 Nicola 论文的「Theorem 1.2(a)(i)」，arXiv 版里这条定理的编号是 1.1。球面不记 solved：没有期刊发表，引用和复述都是预印本。整篇三条里五维锥面已解决、另两条有解决声称，所以整篇记有解决声称。五维锥面单列的理由：猜想对 n ≥ 3 提出，原文逐维写明 3、4 维已证、n ≥ 5 只有部分范围，论文摘要称「解决了 n = 5 的锥面限制性猜想」。原文没有直接写「尚未证明」，posed 抄的是写明只有部分范围的两句。若不接受单列，它并进锥面一条，整篇仍是有解决声称。末段「即使 Kakeya 问题彻底解决也不能完整解决限制性问题」是对方法的评论，不列。来源性质：公告和手稿来自 OpenAI 公司；Xiangyu Wang 的说明声明用过 ChatGPT 和 Claude 协助写作（核查者是 Claude，照此说明）。Rios–Sawyer 的 arXiv:2512.24990 检索摘录看似自称证明抛物面猜想，读摘要页后确认最新版（第 9 版，2026 年 7 月）只给出一个等价刻画，不是证明。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/122.json`](../data/status/math/122.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
