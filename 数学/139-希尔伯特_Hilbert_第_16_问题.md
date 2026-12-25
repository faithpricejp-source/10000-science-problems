# 希尔伯特 (Hilbert) 第 16 问题

Hilbert's 16th Problem

《10000 个科学难题·数学卷》第 139 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

平面上由两个 n 次多项式决定的运动，可以有若干条孤立的闭合轨道，叫极限环。希尔伯特 1900 年问：n 次系统最多能有几条（记作 H(n)），它们怎么排布。原文写作时，连 H(2) 是不是有限都不知道。2026 年下半年出现两项重要声称：OpenAI 10 月公开的手稿称每个 H(n) 都有限，Alex Gerko 12 月放出了这一结论的 Lean 机器验证；Gerko 另称 H(2) = 4，也附 Lean 验证。两项都没有经过同行评审，这两条只记为有人声称解决、待确认，整篇仍记未解决。n ≥ 3 时 H(n) 到底是多少、极限环怎样排布，仍然没有答案；阿诺德提出的弱化问题在 n > 2 时也没有完全解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| H(n) 的一致有限性（含 H(2) 是否有限） | 有解决声称，待确认 | 声称：肯定。OpenAI 的 160 页手稿《Uniform bounds for planar polynomial limit cycles》定理 1.1 断言，对每个 d ≥ 1 有有限的 B(d)，使次数不超过 d 的平面实多项式向量场至多有 B(d) 条极限环；方法是把轨道分成有限种局部通过、写成有限多个匹配方程组，再在嵌套复区域上分离渐近展开来数解；不给 B(d) 的数值。OpenAI 自己的 Lean 文件只覆盖同一组里的五次 Liénard 系统特例。已有的确认：Gerko 的公开仓库（2026 年 12 月中旬）用 Lean 证明了一般命题，命题文件只引用 Mathlib，自己写出周期轨道、孤立性和计数；仓库的验证说明称只依赖三条标准公理、没有 sorry。Gulkanov 2026 年 12 月 7 日的预印本写明研读过手稿、认为正确，并当作已知定理使用。另有一份独立的声称：Pedregal 的预印本（2026 年 11 月第 4 版）定理 1.2 给出 H(n) 的四次多项式上界；Gerko 的稿件（Hexagon 2612.01431）指出它所用计数定理的一个前提没有得到论证，连二次情形也缺，所以这里不靠它定档。还缺：期刊评审和独立专家确认。 |
| H(2) = 4 | 有解决声称，待确认 | 声称：成立。Gerko 2026 年 12 月 14 日在 Hexagon 贴出 381 页稿件，称围绕同一平衡点至多三条、整个平面至多四条，四条时只能是 3 + 1 排布，所以 H(2) = 4。附 Lean 证明：命题文件只引用 Mathlib，把 H2 定义为所有次数不超过 2 的多项式向量场极限环个数的上确界，定理为 H2 = 4；Palomar 登记处记录它通过了比对和独立内核检查，只用三条标准公理。还缺：稿件页面标明主要由 AI 生成、没有任何部分经人核对并理解；没有评审，没有查到专家对命题或证明的确认。另有一份独立的声称：Pedregal 的预印本（2021 年首发，2024 年撤下后重贴，2026 年 11 月修订）用变分方法称 H(2) = 4，并给出 H(n) 的四次多项式上界；没有查到确认，Gerko 的稿件指出其中一个前提未得到论证，连二次情形也缺。 |
| H(n) 的准确值与极限环的相对位置 | 未解决 | 仍开放。没有任何 n ≥ 3 的 H(n) 准确值，连有限性也只有上面那项未经评审的声称，而它不给数值、不涉及排布。成书后主要是下界：三次系统至少 13 条是 2009 年的论文（成书前后）；2026 年 11 月的预印本证明次数 D 充分大时至少有常数倍 D 的 2.221004 次方条。n = 2 的个数和排布见上一条的声称。 |
| 弱化的（无穷小）希尔伯特第 16 问题：n > 2，以及接近可积系统 | 未解决 | 成书前已有明确上界，准确值仍未知：没有查到任何 n > 2 的 Z(n) 准确值。明确上界见Binyamini、Novikov、Yakovenko 2008 年 8 月贴出、2010 年发表，双重指数。2026 年 12 月 14 日 Dong、Liu、Sun 的预印本把上界降到以 3n¹² 为首项的多项式，与已知下界（约 n² 的量级）仍差很远。接近可积系统：二次的情形按中心分四类，2026 年 11 月 Meng、Zhao 的预印本称解决了余维四一类（答案 3），其余两类非 Hamilton 的情形只有特例。 |

**目前进展到哪一步**：（1）H(n) 是否有限：OpenAI 手稿（落款 2026 年 9 月 24 日，10 月 6 日公开）给出证明，不给具体数值；Gulkanov 12 月的预印本说自己研读过、认为正确，并据此解决了 Hilbert–Arnold 问题；Gerko 12 月中旬公开了 Lean 证明，命题只用 Mathlib 的标准概念写成。还缺：期刊评审、动力系统专家对证明的独立确认。若有评审论文把它当既成定理引用，或专家综述写明已解决，应改成 solved。（2）H(2) = 4：Gerko 2026 年 12 月 14 日的稿件（主要由 AI 生成）附 Lean 证明，经 Palomar 登记处机器核对；登记的证明还给出四条极限环只能按 3 + 1 排布。还缺：稿件页面自己标明没有任何部分经人核对并理解，也没有评审。（3）H(n) 的大小和排布：只有下界在推进，2026 年 11 月的预印本称次数很大时至少按 n 的 2.221 次方增长；没有任何 n ≥ 3 的准确值。（4）弱化问题：成书前 Binyamini、Novikov、Yakovenko 已给出双重指数的明确上界；Dong、Liu、Sun 2026 年 12 月的预印本把它降到多项式，首项 3n¹²；Meng、Zhao 2026 年 11 月的预印本称定出了二次可积系统中一整类（余维四中心）的答案是 3。（5）另有变化：原文说 Ilyashenko 已补好「每个给定系统的极限环有限」的证明；据 Speissegger 的讲义，Ilyashenko 2022 年宣布自己的证明有漏洞。

**来源**

- [OpenAI: Uniform bounds for planar polynomial limit cycles（openai/math 公开库，手稿，2026-09-24）](https://raw.githubusercontent.com/openai/math/main/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf)（2026）：定理 1.1：一致有限性的声称。
  > every real planar polynomial vector field of degree at most d has at most B(d) limit cycles in the whole plane
- [OpenAI（同上）](https://raw.githubusercontent.com/openai/math/main/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf)（2026）：不给数值。
  > It does not furnish an effective formula for B(d).
- [openai/math: lean/docs/143.md（Lean 覆盖范围说明，无日期）](https://raw.githubusercontent.com/openai/math/main/lean/docs/143.md)（2026）：OpenAI 自己的形式化只覆盖五次 Liénard 特例，不覆盖一般定理。
  > every real polynomial $F$ of degree at most five yields at most two limit cycles
- [Gerko: hilbert-16-uniform，Challenge.lean（主定理的陈述，2026 年 12 月，页面无日期）](https://raw.githubusercontent.com/agerko1729/hilbert-16-uniform/main/Challenge.lean)（2026）：Lean 命题的量词次序：先定次数，再给界，再对所有系统成立；极限环的定义在同一文件里用 Mathlib 的导数和集合写出。
  > ∀ d : ℕ, 1 ≤ d → ∃ B : ℕ, ∀ P Q : MvPolynomial (Fin 2) ℝ,
- [Gerko: hilbert-16-uniform，docs/Verification.md（2026 年 12 月，页面无日期）](https://raw.githubusercontent.com/agerko1729/hilbert-16-uniform/main/docs/Verification.md)（2026）：仓库自己的验证记录：只依赖三条标准公理。
  > Lean reported exactly the three permitted axioms
- [Gerko: hilbert-16-uniform，README（2026 年 12 月，页面无日期）](https://raw.githubusercontent.com/agerko1729/hilbert-16-uniform/main/README.md)（2026）：结果的范围：不含数值和相对位置。
  > The proof gives no numerical estimate in general degree and does not classify the relative positions of the cycles.
- [Gerko: Uniform finiteness of limit cycles of planar polynomial vector fields (hexagon:2612.02523v1)](https://hexagonmath.org/pdf/2612.02523v1)（2026）：完整的希尔伯特问题（个数与排布）仍未回答。
  > It gives no formula for the best bound and no classification of the ways in which cycles can nest.
- [Gerko（同上）](https://hexagonmath.org/pdf/2612.02523v1)（2026）：确认情况。
  > The exposition and its adaptations have not had independent human peer review.
- [Gulkanov: The Hilbert–Arnold problem (arXiv:2612.11525)](https://arxiv.org/pdf/2612.11525)（2026）：作者以外的学者研读并沿用 OpenAI 手稿的有限性结论（预印本）。
  > The author has studied this manuscript, considers it correct, and in this paper relies on its results as on known theorems.
- [Gulkanov（同上）](https://arxiv.org/pdf/2612.11525)（2026）：此前对任何 n ≥ 2 都不知道 H(n) 是否有限。
  > Until recently the answer was not known for any n ≥ 2, see [Ily02].
- [Gerko: hilbert-16-quadratic，Challenge.lean（2026 年 12 月，页面无日期）](https://raw.githubusercontent.com/agerko1729/hilbert-16-quadratic/main/Challenge.lean)（2026）：Lean 命题：H2 定义为次数不超过 2 的多项式向量场极限环个数的上确界。
  > theorem hilbert_number_eq_four : H2 = 4
- [Palomar 登记处 PALOMAR-2026-12-14-000041 v1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000041&version=1)（2026）：H(2)=4 的 Lean 证明通过机器核对；登记处写明这不是人工评审。
  > This is not human peer review or a novelty certificate.
- [Gerko: Four Limit Cycles for Planar Quadratic Vector Fields (hexagon:2612.01431v1)](https://hexagonmath.org/abs/2612.01431)（2026）：稿件页面自己标明的人工核对情况。
  > None of this contribution has been checked and understood by any human
- [Pedregal: Hilbert's 16th problem through Morse theory (arXiv:2103.07193v4)](https://arxiv.org/abs/2103.07193)（2026）：另一份独立的声称（前一句为 H(2)=4）。
  > Our proof is entirely variational and utilizes in a fundamental way tools and facts from Morse theory
- [Pedregal: Hilbert's 16th problem through Morse theory (arXiv:2103.07193v4，2026-11-03)](https://arxiv.org/pdf/2103.07193)（2026）：定理 1.2：H(n) 的四次多项式上界（具名声称）。
  > An upper bound for the maximum number H(n) of limit cycles that a planar polynomial differential system of degree n
- [Gerko: H(2)=4 稿件（Hexagon 2612.01431v1）中对 Pedregal 第 4 版的评语](https://hexagonmath.org/pdf/2612.01431v1)（2026）：对 Pedregal 证明的具体质疑。
  > The stated Morse argument leaves this hypothesis unjustified even in degree two.
- [Liu, Qin, Sun: A power lower bound for the Hilbert numbers of planar polynomial vector fields (arXiv:2611.37789)](https://arxiv.org/abs/2611.37789)（2026）：H(n) 下界的最新进展。
  > the Hilbert numbers grow at least like a power of the degree with an exponent larger than $2$
- [Binyamini, Novikov, Yakovenko: On the Number of Zeros of Abelian Integrals (Invent. Math. 181 (2010) 227–289; arXiv:0808.2952)](https://arxiv.org/abs/0808.2952)（2008）：成书前的基线：弱化问题的明确上界。
  > is bounded by a double exponential of the degree of the fields
- [Dong, Liu, Sun: A polynomial bound for the zeros of Abelian integrals (arXiv:2612.22725)](https://arxiv.org/abs/2612.22725)（2026）：弱化问题上界的最新改进（预印本）。
  > In the present paper we show that a polynomial upper bound with leading term $3n^{12}$ suffices
- [Meng, Zhao: Cyclicity of period annuli of quadratic codimension four centers (arXiv:2611.33230)](https://arxiv.org/abs/2611.33230)（2026）：接近可积（非 Hamilton）的二次情形的现状；该文称解决 Q4 一类。
  > whereas only certain special cases had been resolved for $Q_3^R$, $Q_3^{LV}$ and $Q_4$
- [Speissegger: Hilbert's 16th problem and o-minimality (arXiv:2612.38233，正文写于 2025 年春)](https://arxiv.org/pdf/2612.38233)（2026）：前文主语是 Ilyashenko 2022 年的讲座；原文称已补好的单个系统有限性证明出了新疑问。
  > that his proof of Dulac’s Problem contained a gap

备注：整篇记 unsolved：四条里两条 claimed、两条 unsolved，没有 solved 或 partially_solved，按规则取 unsolved；声称留在子问题里。
两条 claimed 都走门槛 (b)（完整形式化并通过机器检查），所以「近几周的纯文字预印本不记 claimed」不适用。我打开仓库看过：两个命题文件都只引用 Mathlib，周期轨道写成满足微分方程的非常值周期解的像，极限环写成有一个开邻域排除其他周期轨道的轨道，次数用 totalDegree，和原问题一致。命题文件 Challenge.lean 里的 sorry 是待证占位，证明在 Solution.lean，仓库说明它不引用前者；一致有限性一份，证明用的定义在 Hilbert16/ODE.lean，我用脚本比对过，它与 Challenge.lean 里的三个定义逐字相同。我读了 Solution、Main 的顶层和 ODE.lean，没有逐个文件查，也没有自己编译。「没有 sorry、只用三条标准公理」依据的是仓库的验证说明（一致有限性）和 Palomar 登记页（H(2) = 4）。一致有限性的 Lean 证明没有查到 Palomar 登记条目；仓库的 GitHub Actions 页面显示 Palomar 预检 2026 年 12 月 14 日跑过一次并成功，由作者自己触发。
Lean 里「孤立」的写法两处略有不同：一致有限性那份要求邻域内不含别的整条周期轨道，H(2) 那份要求别的周期轨道不与邻域相交。两种写法对原问题应当等价，这是核查者自己的推断，未经人核对。
来历：Gerko 的 README 说形式化改编自「一份匿名的私人手稿」，他的 Hexagon 文章则说是讲解 OpenAI 的证明。OpenAI 一方的来源是公司公开库里的手稿，署名只有 OpenAI，没有具名的人负责，不是期刊论文；单凭手稿够不上 claimed，靠的是后来的形式化。Gulkanov 的预印本只贴出 18 天，只作佐证。
利益关系：H(2) = 4 和一致有限性的形式化主要由 OpenAI Codex 完成；Gerko 的 Hexagon 文章写明用 Claude Fable 5.2 审读过草稿，核查者也是 Claude。
H(2) = 4 的声称若成立，也推出 H(2) 有限；两条分列，因为原文分别写了「猜测 H(2)=4」和「是否有限没有结果」，而两份证明互相独立。
基线：没有查到 2009 年 5 月以前对任何 n ≥ 2 证明 H(n) 有限的结果；Gulkanov 写明近期以前对任何 n ≥ 2 都未知。弱化问题的明确上界（arXiv 2008 年 8 月）是基线，作者称它解决了「tangential Hilbert 16th problem」；若把弱化问题只理解成「给出明确上界」，成书前已经做到，原文却没有提。原文问的是上确界本身，所以仍记 unsolved。
为什么把「准确值与相对位置」单列：它虽是总问，却有自己的完成标准（求出数值、定出排布），有限性的证明不回答它，OpenAI 手稿和 Gerko 的仓库都写明不给数值，所以算独立的未决问题。
弱化问题一条即使按「已有明确上界」算作已解决，第三条仍开放、又有两条只是声称，整篇会变成 partially_solved；现按原文问的上确界本身记 unsolved。
Pedregal 的稿子我读了第 4 版的定理陈述和思路，没有核对证明；对它的质疑来自 Gerko 那份主要由 AI 生成、未经人核对的稿件，也没有独立核实。
被否定的旧声称：2024 年 Entropy 杂志一篇论文给出 H(n) 的二次公式，Buzzi 与 Novaes（arXiv:2411.09594）指出它与已知的增长速度矛盾，没有计入。
不单列的句子：「每个给定系统的极限环有限」原文写作已经证明，不是未决问题；它后来被发现的漏洞只写进 frontier。一致有限性若成立，会连带推出它。
三次系统至少 13 条的论文（Li、Liu、Yang，J. Differential Equations 246 (2009)）只见于 hexagon:2612.02523 的文献表，没有读原文。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/139.json`](../data/status/math/139.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
