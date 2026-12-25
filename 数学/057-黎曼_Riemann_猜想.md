# 黎曼 (Riemann) 猜想

Riemann Conjecture

《10000 个科学难题·数学卷》第 57 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

原文的问题是黎曼猜想：ζ(s) 的全部非显然零点都在直线 Re(s) = 1/2 上。成书后很长时间里它一直开放，直到 2026 年 11 月 20 日，Anthropic 的数论学者 Levent Alpöge 公布了借助 Claude 完成的证明，全部用 Lean 写成，没有给出自然语言的论文。Lean 的两个维护机构次日发表联合声明，确认命题和证明都通过检查；MIT 的 Sutherland 等人也独立重建成功。12 月 12 日 OpenAI 又公布了一份思路不同、结论更强的证明稿和形式化。这两份证明都还没有在同行评审刊物发表，克雷数学研究所 12 月 23 日仍说通向「严格的人类理解」的路会很艰难，所以按规程记为「有解决声称，待确认」，是最靠近「已解决」的一种。

**声称的解法**：Alpöge 的证明模仿 Stepanov 处理有限域上曲线的方法。先把问题归结为估计一个加权的素数幂和。再考虑酉群上自守形式的一长串 theta 提升，每提升一次，相应的周期就多被素数整除一些，提升链的长度取到与 x 同阶。把这些整除性累加起来，与周期大小的上界比较，就得到素数计数误差的单侧界，由 Landau 的判别法推出临界线外没有零点。OpenAI 的证明也受 Stepanov 方法启发，但用「算术张量几何」代替 theta 提升链。

- 结果：声称：黎曼 ζ 函数除 −2, −4, −6, … 之外的零点实部都等于 1/2（黎曼猜想）；同一证明还给出全部 Dirichlet L 函数的广义黎曼猜想。OpenAI 的另一份证明把结论推广到所有数域的 Dedekind ζ 函数。
- 作者与年份：Levent Alpöge（Anthropic，借助 Claude；2026 年 11 月）；OpenAI（署名为机构，稿件由其内部模型生成；2026 年 12 月，另一种方法），2026

**目前进展到哪一步**：已有的确认：（1）形式化与机器检查。Alpöge 的证明初版约 1740 万行，五天后由 Sernau 等人改写成约 30 万行和 7.6 万行两个版本；Lean FRO 与 Mathlib Initiative 声明命题用的就是 Mathlib 里经专家审过的黎曼猜想定义，证明通过多个互相独立的检查器；Sutherland 对初版和改写版都做了独立重建。OpenAI 的形式化也由 Sutherland 检查通过。（2）人写的讲解。解析数论学者 Banks 12 月 5 日的讲解稿逐层说明证明的结构，但声明三条核心定理仍依赖 Lean 源码和模型的解读；他提到 Liu 等人写出了几百页、不依赖形式化的完整证明。（3）沿用。已有论文把广义黎曼猜想当作「Alpöge 的定理」使用（如 Padhi 关于 Carmichael 数的稿子，投稿中）。还缺什么：同行评审刊物上的发表；专家综述或权威问题列表写明已解决；克雷研究所要求的「严格的人类理解」。也有人仍称它为「候选证明」（Lin 与 Belkin，他们检验后没有发现作弊迹象）。什么时候改成「已解决」：任何一份证明正式发表，或同行评审论文把它当定理引用，或专家综述写明已证。声称之前的进展都没有触及猜想本身：Platt 与 Trudgian 严格验证了高度 3×10¹² 以内的零点全在临界线上；Guth 与 Maynard 2024 年改进了零点密度估计；OpenAI 2026 年 10 月的稿件声称 Re(s) > 7/8 内没有零点，已被后来的结果覆盖。

**来源**

- [Levent Alpöge: 公布证明时的说明（2026-11-20）](https://alpo.ge/remark.pdf)（2026）：作者本人的声称（引文中 proof 后的 1 是脚注号）。
  > I believe I have, working with Claude, discovered a proof1 of the Riemann Hypothesis.
- [Levent Alpöge: 公布证明时的说明（2026-11-20）](https://alpo.ge/remark.pdf)（2026）：作者自述公布时还没有完全掌握所涉及的数学。
  > I am presenting the world with a complete argument before having mastered a massive neighbourhood around its mathematics.
- [Lean FRO 与 Mathlib Initiative 联合声明: Lean verification of the Riemann Hypothesis（2026-11-21）](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)（2026）：Lean 维护机构确认命题和证明都正确。
  > We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct.
- [Lean FRO 与 Mathlib Initiative 联合声明: Lean verification of the Riemann Hypothesis（2026-11-21）](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)（2026）：形式化的命题就是 Mathlib 里经专家审过的黎曼猜想。
  > This statement is part of Mathlib: RiemannHypothesis and has been carefully vetted by experts in Lean and number theory.
- [Andrew Sutherland (MIT): Verification files for the Lean proof of the Riemann Hypothesis（2026-11-27 更新）](https://math.mit.edu/~drew/grh/)（2026）：形式化命题全文：ζ 除 −2, −4, … 之外的零点实部为 1/2，与原文一致。
  > def RiemannHypothesis : Prop := ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2 theorem riemannHypothesis : RiemannHypothesis
- [Andrew Sutherland (MIT): Verification files for the Lean proof of the Riemann Hypothesis（2026-11-27 更新）](https://math.mit.edu/~drew/grh/)（2026）：MIT 的独立重建结果。
  > The published Lean source compiles without errors, the five headline theorems depend only on the three standard axioms, every module has been replayed through the Lean kernel
- [William D. Banks: The Alpöge–Claude proof of the Riemann hypothesis (arXiv:2612.09198v1)](https://arxiv.org/pdf/2612.09198)（2026）：解析数论学者的讲解稿：接受机器检查，但指出思想仍埋在细节里。
  > The Lean kernel certifies that the argument is correct. However, it does not reveal the ideas, which lie buried under a mass of detail.
- [William D. Banks: The Alpöge–Claude proof of the Riemann hypothesis (arXiv:2612.09198v1)](https://arxiv.org/pdf/2612.09198)（2026）：讲解稿提到 Liu 对 ζ 函数情形写出了不依赖形式化的完整证明。
  > gives a complete written proof that follows the rewriting and is independent of the formalization
- [William D. Banks: The Alpöge–Claude proof of the Riemann hypothesis (arXiv:2612.09198v1)](https://arxiv.org/pdf/2612.09198)（2026）：讲解稿作者声明：三条核心定理他没有独立核过。
  > For the three theorems of Section 7 and the outlines of their proofs, he relies on the Lean source and on the model’s reading of that source.
- [Jaideep Padhi: The least Carmichael multiple of an integer (hexagon:2612.03197v1)](https://hexagonmath.org/abs/2612.03197)（2026）：作者以外的人在自己的论文里把广义黎曼猜想当作定理使用；平台标注作者理解全文。
  > now a theorem of Alpöge
- [Clay Mathematics Institute: Millennium Prize Problems Update（2026-12-23）](https://claymath.org/news/millennium-prize-problems-update-2)（2026）：克雷研究所：公布到「严格的人类理解」之间还有艰难的路。
  > The journey from these announcements to the required state of rigorous human understanding will undoubtedly be arduous.
- [Wikipedia: Alpöge's proof of the Riemann hypothesis](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis)（2026）：到 2026 年 12 月还没有正式发表的可读证明。
  > As of December 2026, a complete human-readable account of the proof has not been published in an academic journal.
- [Wikipedia: Alpöge's proof of the Riemann hypothesis](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis)（2026）：改写后的可读版约 30 万行，其中新论证约 12 万行。
  > The remaining 122,410 lines of code constitute the new argument in the proof.
- [OpenAI: The extended Riemann hypothesis for Dedekind zeta functions（手稿，2026-12-11）](https://raw.githubusercontent.com/openai/math/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf)（2026）：第二份证明声称，覆盖所有数域。
  > For K = Q, the Dedekind zeta function is the Riemann zeta function ζ(s). In particular, our argument gives a new proof of the Riemann Hypothesis (RH) [Rie].
- [Andrew Sutherland (MIT): The extended Riemann hypothesis: verification status（2026-12-24 更新）](https://math.mit.edu/~drew/erh/)（2026）：OpenAI 的形式化也通过独立检查；检查的边界。
  > The statements checked are those in OpenAI’s challenge files; whether they say what the papers claim is a separate question, not settled by these checks. Current state: all pass.
- [Lin, Belkin: Proof or Hack? Hacks are Contagious, Intelligence is Less So (arXiv:2612.15466)](https://arxiv.org/pdf/2612.15466)（2026）：仍有学者称它为「候选证明」；他们检验是否存在骗过检查器的漏洞，没有发现迹象。
  > and find no evidence of a similar pattern of transfer across unrelated problems
- [Platt, Trudgian: The Riemann hypothesis is true up to 3·10¹² (arXiv:2004.09765)](https://arxiv.org/abs/2004.09765)（2020）：声称之前的数值验证。
  > We verify numerically, in a rigorous way using interval arithmetic, that the Riemann hypothesis is true up to height $3\cdot10^{12}$.
- [Guth, Maynard: New large value estimates for Dirichlet polynomials (arXiv:2405.20552)](https://arxiv.org/abs/2405.20552)（2024）：声称之前的理论进展：零点密度估计。
  > As a consequence, we deduce a zero density estimate
- [openai/math: CONTENTS.md，第 003 组 The quasi-Riemann hypothesis](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md)（2026）：2026 年 10 月的稿件：Re(s) > 7/8 内无零点。
  > is zero-free in $`\Re s\gt 7/8`$, resolving the quasi-Riemann hypothesis.

备注：利益关系：这份证明由 Anthropic 员工借助 Claude 做出，本条的核查者也是 Claude 系列模型。判档只用作者本人和第三方来源，没有用 Anthropic 的宣传材料；请二审时特别留意这一条。判法：这是规程的边界情形。形式化的命题就是原问题这一点已由 Lean 和数论专家确认，比同卷其他几条「有解决声称」的确认程度高；但规程对 solved 只认评审发表、评审论文引用或专家综述、问题列表写明已解决，讲座、讲解稿、预印本里的复述都只算 claimed，这几样我都没有找到，所以记 claimed，靠的是门槛 (b) 和 (c)。(a) 不满足：作者自己说还没有完全掌握，也没有给出自然语言证明。若认为 Lean 两机构的联合声明就算「同行公认」，应改记 solved。没有查到指出证明有错的来源；检索里见到一份「辅助几何谓词审计」（Wu，ResearchGate）和若干第三方审计稿，没有读原文。Sutherland 12 月有一场题为「The Riemann hypothesis is true」的报告，属于讲座，不计入确认。Masullo 11 月 20 日公开的 940 页手稿也曾声称证明更一般的结论，维基条目写它随后被查出缺口，没有列为证据。原文所列「目前最好」的无零点区域在 2026 年之前形状没有变过，这一点是我的背景知识，未引来源。建议几个月后复查。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/057.json`](../data/status/math/057.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
