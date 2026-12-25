# 福克斯 (Foulkes) 猜想

Foulkes Conjecture

《10000 个科学难题·数学卷》第 22 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

原文的两个猜想都还没有解决。Foulkes 猜想（a ≤ b 时 Sym^a(Sym^b V) 可嵌入 Sym^b(Sym^a V)，即 h_b[h_a] − h_a[h_b] 是 Schur 正的）在 2026 年的多篇论文里仍被写作开放问题；成书时已证到较小的参数等于 4，成书后正式发表的只多了等于 5 的情形（Cheung–Ikenmeyer–Mkrtchyan，2015 年贴出、2017 年发表）。2026 年出现了一批借助 AI 的手稿：OpenAI 9 月的手稿声称证明等于 6 的情形，12 月一份 AI 生成稿声称证明等于 7、8、9 的情形，都没有经过同行评审，也都不是整个猜想。Vessenes 的广义 Foulkes 猜想同样开放，连限制到 SL₂(C) 的版本也只在整除条件下有证明（2026 年预印本）。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Foulkes 猜想 | 未解决 | 一般情形开放。按较小的参数 a 计：成书时列到 a = 4（McKay 2008）；a = 5 由 Cheung、Ikenmeyer、Mkrtchyan 用计算机算出一处组合计算、再接 McKay 的传播定理证明（2015 年贴出，J. Symbolic Comput. 2017）；a = 6 有 OpenAI 2026 年 9 月的手稿声称证明，未见正式发表，第三方只独立复算了其中 6 ≤ b ≤ 25 的直接比较那一层；a = 7、8、9 有 2026 年 12 月 Hexagon 平台上的 AI 生成稿声称证明，平台标注没有任何部分经人核对理解。另一条线：Bowman 与 Paget 在稳定范围内证明了加强形式的 Foulkes 猜想（2018 年贴出，J. Algebra 2024）。 |
| 广义 Foulkes 猜想（Vessenes） | 未解决 | 2026 年的文献仍把它当作猜想。连只看 SL₂(C)（两行分拆）的版本也没有完全解决：Gangl–Gutiérrez–Szwej 的论文说该版本在 a = 2、a = 3（a 为最小的参数）时已知成立，Raicu、Sam、Weyman、Yang 2026 年的预印本在整除条件下（a 整除 c 或 d）证明了 SL₂(C) 的情形；不带整除条件的 SL₂(C) 情形和一般 GL_N 的情形都还开放。 |

**目前进展到哪一步**：Foulkes 猜想：正式发表的结果停在较小的参数 a ≤ 5（2017 年），以及 Brion 1993 年的「b 相对 a 足够大时成立」（成书前已知）。2026 年的新声称都未经同行评审：a = 6（OpenAI 手稿，已被 Sra 的手稿当作已知结果引用；第三方只复算了有限计算的第一层，并写明其余两层还需数学家检查），a = 7、8、9（AI 生成稿，读到的是第 2 版；这一版又加了十到十二阶的若干有限比较，并附 Lean 4 形式化与验证程序的仓库链接，平台标注仍是无人核对理解），以及一份把「a 充分大时对所有 b ≥ a 成立」约化到五个尚未确认的比较式的手稿（有条件的结果）。即使这些全部成立，也只覆盖有限多个 a 或依赖未证的输入，一般的 a 仍然开放。广义 Foulkes 猜想：SL₂(C) 版本在整除条件下有了证明（2026 年预印本），一般情形没有进展到闭合任何一个陈述。

**来源**

- [Gutiérrez, Martínez, Szwej, Wildon: Plethystic lifts of q-binomial identities (FPSAC 2026 extended abstract)](https://mat.univie.ac.at/~slc/wpapers/FPSAC2026/65.pdf)（2026）：2026 年的会议论文仍称 Foulkes 猜想是长期未解决的问题。
  > The Foulkes Conjecture [9] has been widely open for decades [23, 7, 5].
- [Gangl, Gutiérrez, Szwej: On the generalised Foulkes conjecture for SL2(C) under divisibility conditions (arXiv:2507.06220v3)](https://arxiv.org/pdf/2507.06220v3)（2026）：2026 年 7 月的版本写明 Foulkes 猜想（文中的 Conjecture 1）仍然开放。
  > even the following conjecture remains open [Fou50, McK08, EPW14, PW16, CIM17].
- [Sra: The q-Foulkes problem II: Schur positivity with high probability (Hexagon 2610.00723v1)](https://hexagonmath.org/pdf/2610.00723v1)（2026）：已知范围的清单：a ≤ 6（最后一项引的是 OpenAI 2026 年的手稿）以及 b 相对 a 很大的情形；一般情形开放。该稿是人机合写的手稿，作者说明正文尚未逐行核对。
  > This positivity is known for a ≤ 6 (Thrall, 1942; Dent and Siemons, 2000; McKay, 2008; Cheung et al., 2017; OpenAI, 2026) and for b large with respect to a (Brion, 1993), but it remains open in general.
- [Cheung, Ikenmeyer, Mkrtchyan: Symmetrizing Tableaux and the 5th case of the Foulkes Conjecture (arXiv abstract; J. Symbolic Comput. 2017)](https://arxiv.org/abs/1509.03944)（2015）：a = 5 的情形在成书后得到证明，方法是计算机上的组合计算加 McKay 2008 年的传播定理。
  > This conjecture has been known to be true for a <= 4. The main result of this paper is its verification for a = 5. This is achieved by performing a combinatorial calculation on a computer and using a propagation theorem of Tom McKay from 2008.
- [OpenAI: Foulkes' conjecture for the sixth symmetric power (manuscript, 25 September 2026)](https://alphaxiv.org/abs/2612.openai-foulkes-conjecture-for-the-sixth-symmetric-power.md)（2026）：a = 6 情形的证明声称，出处是未经同行评审的手稿。
  > We prove the sixth-symmetric-power case of Foulkes’ conjecture.
- [realopjt: Checking an AI's maths, part 2 (independent re-computation of the base interval)](https://realopjt.github.io/2026/10/07/checking-an-ais-maths-part-2.html)（2026）：第三方对 a = 6 手稿的复算只覆盖 6 ≤ b ≤ 25 的直接比较，其余部分尚待数学家检查。
  > What this doesn’t prove Only layer 1. Layers 2 and 3 still need mathematicians to check them.
- [Peng (contributor): Foulkes' conjecture at the quadratic boundary and for the seventh, eighth and ninth symmetric powers (Hexagon 2612.00293v2)](https://hexagonmath.org/2612.00293v2)（2026）：a = 7、8、9 情形的证明声称。
  > We prove Foulkes' conjecture for the seventh, eighth and ninth symmetric powers in every degree
- [Hexagon 2612.00293v2 的平台标注](https://hexagonmath.org/2612.00293v2)（2026）：该稿主要由 AI 生成，平台标注没有任何部分经人核对理解，所以不够「有解决声称」一档的门槛，只写进进展。
  > Primarily AI-generated textHuman understanding: no parts
- [Hexagon 2612.00293v2 的作者附注](https://hexagonmath.org/2612.00293v2)（2026）：第 2 版新增的内容，以及 Lean 4 形式化与验证程序的仓库链接。
  > Version 2 adds the all-order and asymptotic surjectivity bounds, nine finite comparisons in orders ten through twelve, and the comparison for all ab < 168. The ancillary files include the modular rank programs and pivot rows for the degree-50 decic proof. The Lean 4 formalization and verification programs are at https://github.com/Galuisss/foulkes-verification
- [Liu (contributor): A reduction of the uniform asymptotic Foulkes conjecture to five comparisons (Hexagon 2612.06971v1)](https://hexagonmath.org/2612.06971v1)（2026）：有条件的结果：摘要开头写明要假设五个来自近期研究草稿的比较式，在此之下只剩有限多个可能的例外。
  > Together with Brion's theorem this leaves only finitely many possible exceptions to Foulkes' conjecture, without an explicit bound.
- [Bowman, Paget: The partition algebra and the plethysm coefficients I: stability and Foulkes' conjecture (arXiv abstract; J. Algebra 2024)](https://arxiv.org/abs/1809.08128)（2018）：稳定范围内的加强形式已经证明；这是弱化形式，不是原猜想。
  > We prove the strengthened Foulkes' conjecture for stable plethysm coefficients in an elementary fashion.
- [Gangl, Gutiérrez, Szwej: On the generalised Foulkes conjecture for SL2(C) under divisibility conditions (arXiv:2507.06220v3)](https://arxiv.org/pdf/2507.06220v3)（2026）：广义 Foulkes 猜想（Vessenes 的四参数推广）在 SL₂(C) 情形的已知范围：a = 2、3，以及 2026 年预印本在整除条件下的证明。
  > It is known to hold for a = 2 [AC07] and a = 3 [Ves04, Zan18]. In a recent preprint, Raicu, Sam, Weyman, and Yang proved the generalised Foulkes conjecture for SL2 (C) under mild divisibility conditions.
- [Gutiérrez, Martínez, Szwej, Wildon: Plethystic lifts of q-binomial identities (FPSAC 2026 extended abstract)](https://mat.univie.ac.at/~slc/wpapers/FPSAC2026/65.pdf)（2026）：广义 Foulkes 猜想连 SL₂(C) 的版本都还开放（文中随后的 Conjecture 7.2 注明出自 Doran、Vessenes 等人的猜想）。
  > In contrast, several generalisations of the Foulkes Conjecture remain open for SL2 (C).

备注：1) 判定口径（拿不准）：成书后闭合的只是按较小参数排的下一个情形（a = 5，正式发表）和稳定范围的弱化形式，我把它们当作「界有改进」记未解决；若主会话认为 a = 5 算「重要特例」，Foulkes 子问题和整篇应改记部分解决。2) a = 6、7、8、9 的结果都只见于 2026 年的手稿：OpenAI 的稿子署名是机构；Hexagon 2612.00293（第 1、2 两版）平台标注都是「Human understanding: no parts」，它的 Lean 形式化我没有打开仓库核对覆盖范围，按规程不够「有解决声称」的门槛。aiproofwatch、vibemathed、closedform 等 AI 证明追踪站只当线索，没有采用。文献 [2] 的作者书上印作 Hower，应为 Howe。4) 推断，非来源原话：Gangl–Gutiérrez–Szwej 文中 Conjecture 2 写的是 Sym^b Sym^a C^N ⩽ Sym^d Sym^c C^N，内外层的次序与书上（及 FPSAC 论文的 Conjecture 7.2）相反；N = 2 时两种次序同构，N > 2 时不同。本记录的陈述按书上的写法，状态判断只用了两篇论文关于 SL₂(C) 的话。5) Raicu–Sam–Weyman–Yang 的预印本我没有读到原文，只经 Gangl–Gutiérrez–Szwej 的转述。6) 没有搜到广义 Foulkes 猜想的反例，也没有搜到声称证明整个 Foulkes 猜想的稿子（专门在 hexagonmath.org 和 arXiv 上搜过 2026-09 以后的）。Foulkes–Howe 猜想（更强的形式，要求典范映射单或满）不是本篇问的两条。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/022.json`](../data/status/math/022.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
