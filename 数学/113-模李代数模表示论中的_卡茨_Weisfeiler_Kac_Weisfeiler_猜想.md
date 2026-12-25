# 模李代数模表示论中的 卡茨-Weisfeiler(Kac-Weisfeiler) 猜想

Kac-Weisfeiler's Conjectures in The Representation Theory of Modular Lie Algebras

《10000 个科学难题·数学卷》第 113 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

在特征为素数 p 的域（p 个 1 相加等于 0 的数系）上，李代数（一种描述无穷小对称的代数结构）的不可再分的表示都是有限维的，而且维数和 p 的幂次紧密相关。Kac 和 Weisfeiler 1971 年起提出两个猜想：第一个预言这些表示的最大维数是多少，第二个预言每个维数都被 p 的某个幂整除。成书后，第一猜想对「特征相对于矩阵大小足够大」的一切情形得到证明（2019 年），但一般情形 2026 年底仍未证明，也没有反例；第二猜想在标准假设下成书前就是定理，坏特征下的一般形式没有查到证明。第二猜想的量子群版本有人写出了证明稿，但要求单位根的阶避开某些小素数，也没有经过评审发表。

| 子问题 | 状态 | 进展 |
|---|---|---|
| KW 猜想 1：单模的最大维数 | 未解决 | 成书前已知：完全可解、可解、简约等情形。成书后：对 gl_n 的一切限制子李代数当 p≫n 时成立（2019，评审发表）；任意特征、任意限制李代数仍未证明，也没有反例。 |
| KW 猜想 2 的彻底解决 | 未解决 | 标准假设下的定理是成书前的基线，幂零特征标在坏特征下也已由 Premet–Skryabin（1999）处理。成书后没有查到坏特征一般情形的证明；Premet 与 Stewart（2018 年刊出）把它系于仍开放的 Spaltenstein 猜想。 |
| KW 猜想对 Cartan 型李代数 | 未解决 | 第一猜想对 W(2) 成书前已知；W(3) 仍是待检验的情形。成书后只有个别代数的验证。特征很大时的定理不能覆盖它们，因为 Cartan 型代数的维数随 p 增长（此句是核查者的推断）。 |
| De Concini–Kac–Procesi 猜想（量子化版本） | 未解决 | Kremnizer 2006 年 11 月（成书前）的预印本声称证明，Sevostyanov 称它只勾勒了幂幺共轭类的情形。Sevostyanov 2021 年起的专著预印本统一处理所有共轭类，声称证明，但每条主要定理都假设 m 与整数 d 互素（d 随共轭类和根系而定），不是原猜想的全部情形；Song 与 Zhang 2026 年的预印本当作已证明引用。没有查到评审发表。限制之外的 m 没有查到证明，所以记未解决。 |
| 哪些限制李代数具有 KW 性质 | 开放方向（无明确判据） | 没有限定完成判据。成书后有：Premet–Topley 证明标准简约情形的小模存在；Chaffe–Topley 研究截断流代数；2026 年 12 月有两份新预印本（Shi、Tang）讨论整除性对代数群李代数失效的例子。 |

**目前进展到哪一步**：（1）第一猜想：Martin、Stewart、Topley 证明，对 gl_n 的一切限制子李代数，只要 p 远大于 n 就成立（Represent. Theory 2019），Tikaradze 给了另一个短证明；Topley 2017 年发表的反例只针对非限制李代数，不触及原猜想。Ma 与 Premet 2026 年 11 月写明一般情形仍未证明，也没有已知反例。Yu Shi 2026 年 12 月 4 日的预印本给出 p 大于李代数维数时的证明（只贴出三周，不是完整解决）。（2）第二猜想：标准假设下早已是定理；Premet 与 Topley 2020 年进一步证明这个整除下界总能取到（小模存在，即 Humphreys 猜想，原文没有写出这个名字）。任意特征下的类似命题，Premet 与 Stewart 说可由 Spaltenstein 关于层（sheet）的猜想推出，而后者对例外型坏特征仍开放；Westaway 2021 年的工作在例外型坏特征下只对某些特别的 p 特征标算出整除界。（3）Cartan 型：W(2) 的第一猜想成书前已知；2026 年 12 月 Ma 的预印本验证了特征 5 的限制 Melikian 代数；W(3) 仍被当作检验猜想的下一个目标。（4）量子版本：Sevostyanov 的专著预印本（2021 年初稿，2026 年 5 月第 3 版）声称证明 De Concini–Kac–Procesi 猜想，对所有共轭类统一处理，Song 与 Zhang 2026 年 1 月的预印本把它当作已证明引用；但定理要求单位根的阶 m 与一个随共轭类而定的整数互素，原猜想允许的无穷多个 m 没有覆盖，也还没有评审发表。去掉这一限制并发表后，这一条才可改记已解决。

**来源**

- [Ma, Premet: The Harish-Chandra centre and the Azumaya locus of the second Witt–Jacobson Lie algebra (arXiv:2611.41193v2，2026-12-02)](https://arxiv.org/pdf/2611.41193)（2026）：专家写明第一猜想一般情形未证明，下文说限制李代数没有已知反例。
  > For now, KW1 remains unproven in full generality
- [Ma, Premet（同上）](https://arxiv.org/pdf/2611.41193)（2026）：Cartan 型的 W(3) 仍是检验猜想的对象。
  > a solid ground for testing KW1 is provided by the Lie algebra
- [Martin, Stewart, Topley（附录 Tikaradze）: A proof of the first Kac–Weisfeiler conjecture in large characteristics（Represent. Theory 23 (2019)）](https://arxiv.org/abs/1810.12632)（2019）：成书后第一猜想的主要进展：大特征情形。
  > prove this conjecture for all restricted Lie subalgebras of
- [Premet, Topley: Modular representations of Lie algebras of reductive groups and Humphreys' conjecture (arXiv:2010.10800v2)](https://arxiv.org/abs/2010.10800)（2021）：标准假设下第二猜想是定理。
  > By the Kac-Weisfeiler conjecture (now a theorem), any irreducible
- [Premet, Topley（同上）](https://arxiv.org/abs/2010.10800)（2021）：小模存在问题得到肯定回答。
  > In this paper we give a positive answer to the natural question raised in the 1990s by Kac, Humphreys and the first-named author
- [Premet, Stewart: Rigid orbits and sheets in reductive Lie algebras over fields of prime characteristic（J. Inst. Math. Jussieu 2018；arXiv:1507.05303）](https://arxiv.org/pdf/1507.05303)（2015）：指 Spaltenstein 的层猜想；下一句说证实它就能证明任意特征下 KW 猜想的类似命题。
  > the general case remains open in bad characteristic
- [Westaway: A note on Humphreys' conjecture on blocks (arXiv:2111.10909；Algebr. Represent. Theory 2022)](https://arxiv.org/pdf/2111.10909)（2021）：坏特征下只有对个别 p 特征标的整除界。
  > they demonstrate divisibility bounds for irreducible modules for certain nice χ and small primes
- [Carnovale, Simion: On small modules for quantum groups at roots of unity（Boll. Unione Mat. Ital. 2017；arXiv:1512.04724v2）](https://arxiv.org/pdf/1512.04724)（2016）：评审发表的论文指出证明方案对单位根的阶有限制。
  > Sevostyanov proposes a strategy for the proof of the DCKP conjecture for simply-connected quantized enveloping algebras, with some restrictions on ℓ
- [Sevostyanov（arXiv:2102.03208v3，第 6 章）](https://arxiv.org/pdf/2102.03208)（2026）：证明对阶的限制（d 随共轭类而定）。
  > We shall always assume that d and m̄ are coprime.
- [Martin, Stewart, Topley（同上，正文）](https://arxiv.org/pdf/1810.12632)（2019）：反例只针对非限制李代数。
  > might hold for non-restricted Lie algebras; however, counterexamples to this hope were found by the third author
- [Ma, Premet（同上）](https://arxiv.org/pdf/2611.41193)（2026）：L 是第二个 Witt–Jacobson 代数 W(2)；正文说这是 Premet–Skryabin 1999 年的结果。
  > It is well known that L has index 2 and the KW1 conjecture
- [Premet: Modular representations and finite W-algebras（讲义，无日期，约 2010）](https://eprints.maths.manchester.ac.uk/1453/2/Premet2.pdf)（2010）：第二猜想在坏特征下已知到幂零特征标。
  > works in bad characteristic (for nilpotent p-characters)
- [Sevostyanov: Q-W-algebras, Zhelobenko operators and a proof of De Concini-Kac-Procesi conjecture (arXiv:2102.03208v3)](https://arxiv.org/abs/2102.03208)（2026）：量子版本的证明声称。
  > This description is applied to prove the De Concini-Kac-Procesi conjecture on the dimensions of irreducible modules over quantum groups at roots of unity.
- [Sevostyanov（同上，正文）](https://arxiv.org/pdf/2102.03208)（2026）：说的是 Kremnizer 2006 年的预印本。
  > was outlined in the case of unipotent conjugacy classes
- [Song, Zhang: Representations of quantum symmetric pairs at roots of unity (arXiv:2601.19670)](https://arxiv.org/pdf/2601.19670)（2026）：作者以外的学者当作已证明引用（预印本）。
  > conjecture was proved by Kremnizer [Kre06] and Sevostyanov
- [Ma: Reduced enveloping algebras and the index of the restricted Melikian algebra (arXiv:2612.02248)](https://arxiv.org/abs/2612.02248)（2026）：个别代数的验证（近几周的预印本）。
  > which proves the first Kac-Weisfeiler conjecture for M
- [Yu Shi: Simple modules of restricted Lie algebras (arXiv:2612.08351)](https://arxiv.org/abs/2612.08351)（2026）：全文前提是特征大于李代数维数，不是一般情形；近几周的预印本。
  > be a restrictable Lie algebra over an algebraically closed field of characteristic
- [Tang: Counterexamples to two further conjectures of Kac (Hexagon 2612.00074v1)](https://hexagonmath.org/2612.00074v1)（2026）：平台标注正文主要由 AI 写成、没有人理解的部分；只作线索。
  > We give counterexamples to generalized Kac--Weisfeiler divisibility in every positive characteristic
- [Chaffe, Topley: Modular Representations of Truncated current Lie algebras (arXiv:2311.08208v2)](https://arxiv.org/abs/2311.08208)（2024）：KW 性质推广到截断流代数方向的工作。
  > we prove various Morita equivalences for reduced enveloping algebras

备注：原文没有直接写 KW 猜想 1「尚未证明」，posed 抄的是 Mil'ner 的证明「未被大家理解」那句。Mil'ner 1975 年的文章被今天的专家只当作不等式 r ≤ ind g 的来源，不当作完整证明。
原书印刷与文献的出入：原文印 r=[Q(Z):Q(Z_0)]、最大维数 p^{d−r}；文献通行写法是 [Q(Z):Q(Z_0)]=p^r、最大维数 p^{(d−r)/2}。按文献写法判。正文引了 [10]、[11]，文献表只到 [9]，也是原书如此。
没有把「大特征情形」单列为已解决的子问题：它限定了一类对象，专家近文仍称一般情形未证明，按从严办法只写进进展。若二审认为「大特征」算有名字的弱形式，整篇会变成部分解决。Humphreys 猜想（小模存在）也没有单列：原文只说「见 Premet 第 114 页问题 1 和 2」，没有写出内容，原文未点名；它若单列则为已解决，整篇同样变成部分解决。
量子版本没有记有解决声称：Sevostyanov 的定理要求单位根的阶与一个整数互素，原猜想允许的无穷多个阶没有覆盖，算不上完整解决；若二审接受 Song 与 Zhang「已被证明」的说法，这条可改为有解决声称，整篇不变。Kremnizer 的稿件在成书前，但只勾勒幂幺情形，所以不按成书前已有答案处理。
KW 性质推广到一般限制李代数的整除性会失败，成书前就有例子：Shi 指出他的例子本质上是 Feldvoss 2000 年论文里的例子。Shi 与 Tang 的稿件都在三周内贴出，只作进展。利益关系：Shi 声明用 OpenAI 的 GPT 协助写证明草稿与核对、用 Anthropic 的 Claude 改写文字，核查者也是 Claude；这份稿件没有影响任何判定。
原文里「KW 猜想正在被推广到模李超代数情形」是趋势，「二者何以如此神似」是展望，都没有单列。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/113.json`](../data/status/math/113.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
