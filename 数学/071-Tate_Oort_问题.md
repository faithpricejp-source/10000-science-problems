# Tate-Oort 问题

The Tate-Oort Problem on Group Schemes

《10000 个科学难题·数学卷》第 71 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

n 个元素的群里，任何元素自乘 n 次都等于单位元。原文问：把群换成代数几何里的「有限平坦群概形」（可以看成随参数变化的一族群），这个事实还成立吗？交换的情形、底空间没有幂零元的情形早已知道成立，一般情形从 1960 年代起没有答案。2026 年 7 月有人给出了否定的答案：芝加哥大学的 Akhil Mathew 用 AI 工具找到一个 4 阶的非交换反例，自乘 4 次不是单位元，自乘 8 次才是。反例完全显式，证明经 Lean 机器检查，数论学者 Kevin Buzzard 核对了命题，并经审阅收入数学库 Mathlib，一个形式化问题库也已标为解决。它还没有期刊论文，也没有查到评审过的论文引用它，所以按本仓库的门槛记「有解决声称」，还不记已解决。

**声称的解法**：在特征 2 的群概形 α₂×α₂ 向非约化的 2 进小环上的形变里搜索（Mathew 对 AI 做法的描述）。令 λ=(1+aU)(1+bV)，余乘法取 Δ(U)=U⊗1+λ⊗U、Δ(V)=V⊗λ+1⊗V；λ 是类群元，于是 n 次幂态射把 U 送到 (1+λ+…+λⁿ⁻¹)U，n=4 时算出 2bUV，不为零。全部验证是有限环上的显式代数运算，已在 Lean 里形式化。

- 结果：否定的解决：取 R = ℤ[a,b]/(a³, b³, a²b+2)（512 个元素的有限环，其中 4=0 而 2≠0），A = R[U,V]/(U²−abU+b²V, V²−a²V)。A 是秩 4 的自由 R 模，带有交换而非余交换的 Hopf 代数结构；对应的 4 阶群概形的 4 次幂态射把 U 送到 2bUV ≠ 0，所以不等于零态射；8 次幂态射才是零态射。
- 作者与年份：Akhil Mathew（构造和形式化由 AI 工具 Codex 与 Claude 完成，由他指导并负责），2026

**目前进展到哪一步**：（1）成书后到反例之前只有特殊情形的肯定结果：Torti 对一类特殊纤维非交换的群概形证明成立（2024 年预印本，2025 年发表于 Documenta Mathematica）。（2）反例的确认：Buzzard 自己编译了证明并核对命题；Mathlib 审阅后收录；Formal Conjectures 问题库把原问题标为已解决、答案为否。（3）仍然开放的后续问题：底环是纯特征 p 时原问题是否成立；对每个 n，能消灭所有 n 阶群概形的最小指数是多少（n=4 时为 8，已有形式化证明，一般情形公开）。（4）什么情况下改记已解决：反例写成论文在评审刊物发表，或评审过的论文、领域学者的综述把它当作既成结果引用。

**来源**

- [Akhil Mathew: A finite free group scheme of rank four that is not killed by four（Mathlib，Counterexamples/GrothendieckPower.lean）](https://raw.githubusercontent.com/leanprover-community/mathlib4/master/Counterexamples/GrothendieckPower.lean)（2026）：一手来源：反例的陈述，已形式化。
  > This file formalizes a counterexample in the non-commutative case: an affine group scheme, finite free of rank four over the base ring `R = ℤ[a, b] / (a³, b³, a²b + 2)`, whose fourth power map is not trivial.
- [Mathew（同上）](https://raw.githubusercontent.com/leanprover-community/mathlib4/master/Counterexamples/GrothendieckPower.lean)（2026）：形式化的结论与原文「问题′」的 Hopf 代数表述对应，答案为否。
  > there is a nontrivial commutative ring and a commutative Hopf algebra, free of finite rank over it, whose convolution power map at the exponent equal to its rank is not the convolution unit.
- [Mathew（同上）](https://raw.githubusercontent.com/leanprover-community/mathlib4/master/Counterexamples/GrothendieckPower.lean)（2026）：构造和形式化由 AI 完成。
  > The construction of this group scheme as well as its formalization were carried out by the AI assistants Codex (OpenAI) and Claude (Anthropic).
- [Mathlib 合并请求 #41748](https://github.com/leanprover-community/mathlib4/pull/41748)（2026）：具名作者对内容负责；页面显示已合并。
  > under the direction of the author, who takes responsibility for the contribution.
- [Kevin Buzzard: Human mathematicians are being outcounterexampled（Xena 博客，2026-07-20）](https://xenaproject.wordpress.com/2026/07/20/human-mathematicians-are-being-outcounterexampled/)（2026）：领域学者自己核对命题、编译证明之后的确认（上一句列出他核对的三点）。
  > At this point I knew that we had a counterexample — a group scheme of order 4 which was not killed by 4.
- [Formal Conjectures 问题库：Is a finite locally free group scheme killed by its order?](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/Paper/FiniteLocallyFreeGroupSchemeExponent.lean)（2026）：作者以外的人维护的问题库写明原问题已解决，答案为否（该条标签为 research solved）。
  > The answer is no. There is a commutative Hopf algebra of rank $4$ over a finite non-reduced ring whose fourth power map is not trivial; its eighth power map is trivial.
- [Formal Conjectures（同上）](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/Paper/FiniteLocallyFreeGroupSchemeExponent.lean)（2026）：现状概述与剩下的后续问题。
  > The answer is affirmative over a reduced base and for commutative group schemes, and negative in general. Which exponents kill every group scheme of a given rank is open.
- [Antieau: Akhil Mathew on AI and mathematical research（访谈，2026-08-10）](https://antieau.github.io/2026/08/10/akhil-mathew-ai.html)（2026）：另一位代数几何学者的转述：已形式化、审阅、收入 Mathlib。
  > The construction was subsequently formalized, reviewed, and merged into Mathlib
- [Antieau（同上）](https://antieau.github.io/2026/08/10/akhil-mathew-ai.html)（2026）：特征 p 的情形仍开放（Mathew 回答 Yes）。
  > One more mathematical point: the question of what happens in pure characteristic p remains open, as I understand it.
- [Torti: Order vs exponent for finite flat group schemes（Poly. J. Math. 4 (2026), no. 6；2026-07-05 修改稿，09-28 刊出）](https://polyjmath.org/volumes/polyjmath-4-6.pdf)（2026）：反例出现前几天定稿的综述仍称公开；稿件没有提到反例。
  > this question remains mysterious and is still open in full generality.
- [Schoof: Is a finite locally free group scheme killed by its order?（作者预稿，2017）](https://reneschoof.github.io/schoof_oortAAG.pdf)（2017）：成书后到 2017 年仍未解决。
  > The question remains unanswered in general.
- [Torti: Lagrange's theorem for a family of finite flat group schemes over local Artin rings (arXiv:2411.12129)](https://arxiv.org/abs/2411.12129)（2024）：成书后的特殊情形结果。
  > The main result answers positively in a new case a question of Grothendieck in SGA 3 on whether all finite flat group schemes are killed by their order.
- [Mathew: Frobenius orbit maps and rank-four group schemes (Hexagon 2609.00110v1)](https://hexagonmath.org/2609.00110v1)（2026）：对反例来源的进一步说明（平台标注正文由 AI 写成、作者理解一部分）。
  > We construct finite free group schemes of rank four and exponent eight as stabilizers in a smooth two-dimensional affine group.

备注：主会话回收后的改动（2026-12-25，看二审之前）：由已解决改为有解决声称。规程对没有正式发表的结果只认两条：作者以外的人在评审刊物的论文里当既成结果引用，或领域学者写的综述、问题列表写明已解决；只在讲解稿、预印本里被复述的记有解决声称。这里有的是 Lean 形式化、Mathlib 收录、Buzzard 的博客、Antieau 的访谈和 Formal Conjectures 条目：前四样属形式化验证和讲解稿，Formal Conjectures 是谷歌 DeepMind 维护的形式化题库，不是这一领域学者写的综述或问题列表。同晚的 067（Griffiths 猜想，三份独立反例）、070（长田猜想，Lean 加别人重写核对）也都记有解决声称，口径要一致。另外反例的构造和形式化有 Claude 参与，与核查者同源，不宜由本方单独定成已解决。反例是有限环上的显式构造并经机器检查，数学上出错的可能很小；降档只因为确认的形式还没到门槛。下面是子代理原来的备注，其中「我取 solved 的依据」一段说的是改动前的判定。
利益关系：反例的构造和形式化用到 Anthropic 的 Claude（也用到 OpenAI 的 Codex），核查者也是 Claude，这条应由别家模型二审。Buzzard 说反例由 OpenAI 的模型找到，由 Claude 形式化。原文写明没有解决的只有一句（一般情形无实质进展），就是这里的 posed，问题与问题′是同一件事的两种表述，没有别的未决句子被并掉。最容易被反对的一点：没有期刊论文，按「没有正式发表」的门槛要靠同行公认。我取 solved 的依据是：领域学者（Buzzard，自述曾花一周研究过这个问题）确认形式化的命题就是反例；Mathlib 经人审阅后收录；作者以外维护的问题库写明已解决。没有查到评审期刊论文把它当既成结果引用；若二审认为必须有，应改记 claimed。Torti 的综述 2026 年 9 月刊出时仍写公开，但它 7 月 5 日修改、7 月 7 日接收，反例是 7 月 11 日传出的，不算意见不一。Mathew 本人在访谈里说没有逐条手算，是让另一个 AI 核对，之后才形式化。我另写了一个 Python 程序独立验算：在 R 的 512 元正规形式下，余乘法与两条关系相容，余结合律、余单位、逆元都成立，运算不交换，4 次幂把 U 送到 2bUV（在自由基 1、U、V、UV 之下不为零），8 次幂平凡；这是我自己的核算，不算同行确认。反例满足原文条件：A ≅ R⁴，底环非约化、不含有理数，与原文列出的 (A)(B) 两种肯定情形不冲突。基线：成书前只有特殊情形（Schoof 2001 年等），没有查到 2009 年前的反例。whataifound.org、aiproofwatch.com、cairn-commons.com 等追踪站只当线索。Torti 的特例论文发表于 Documenta Mathematica（2025，DOI 10.4171/DM/1055），已在出版社页面的 PDF 上核对。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/071.json`](../data/status/math/071.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
