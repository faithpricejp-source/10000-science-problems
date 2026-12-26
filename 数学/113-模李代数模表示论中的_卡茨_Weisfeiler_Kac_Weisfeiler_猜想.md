# 模李代数模表示论中的 卡茨-Weisfeiler(Kac-Weisfeiler) 猜想

Kac-Weisfeiler's Conjectures in The Representation Theory of Modular Lie Algebras

《10000 个科学难题·数学卷》第 113 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-26，把握 medium）

在特征为素数 p 的域（p 个 1 相加等于 0 的数系）上，李代数（一种描述无穷小对称的代数结构）的不可再分的表示都是有限维的，而且维数和 p 的幂次紧密相关。Kac 和 Weisfeiler 1971 年起提出两个猜想：第一个预言这些表示的最大维数是多少，第二个预言每个维数都被 p 的某个幂整除。成书后，第一猜想对「特征相对于矩阵大小足够大」的一切情形得到证明（2019 年），但一般情形 2026 年底仍未证明，也没有反例；第二猜想在标准假设下成书前就是定理，坏特征下的一般形式没有查到证明；与它配套的一问，即它给出的维数下界能不能真的取到（文献里叫 Humphreys 猜想），2021 年由 Premet 和 Topley 在同样的标准假设下证明，整篇因此记部分解决。第二猜想的量子群版本有人写出了证明稿，但要求单位根的阶避开某些小素数，也没有经过评审发表。

| 子问题 | 状态 | 进展 |
|---|---|---|
| KW 猜想 1：单模的最大维数 | 未解决 | 成书前已知：完全可解、可解、简约等情形。成书后：对 gl_n 的一切限制子李代数当 p≫n 时成立（2019，评审发表）；任意特征、任意限制李代数仍未证明，也没有反例。 |
| KW 猜想 2 的彻底解决 | 未解决 | 标准假设下的定理是成书前的基线，幂零特征标在坏特征下也已由 Premet–Skryabin（1999）处理。成书后没有查到坏特征一般情形的证明；Premet 与 Stewart（2018 年刊出）把它系于仍开放的 Spaltenstein 猜想。 |
| KW 猜想对 Cartan 型李代数 | 未解决 | 第一猜想对 W(2) 成书前已知；W(3) 仍是待检验的情形。成书后只有个别代数的验证。特征很大时的定理不能覆盖它们，因为 Cartan 型代数的维数随 p 增长（此句是核查者的推断）。 |
| De Concini–Kac–Procesi 猜想（量子化版本） | 未解决 | Kremnizer 2006 年 11 月（成书前）的预印本声称证明，Sevostyanov 称它只勾勒了幂幺共轭类的情形。Sevostyanov 2021 年起的专著预印本统一处理所有共轭类，声称证明，但每条主要定理都假设 m 与整数 d 互素（d 随共轭类和根系而定），不是原猜想的全部情形；Song 与 Zhang 2026 年的预印本当作已证明引用。没有查到评审发表。限制之外的 m 没有查到证明，所以记未解决。 |
| 小模的存在：整除下界能否取到（Humphreys 猜想；原文以引用指向，没有写出这个名字） | 已解决 | 肯定。Premet 与 Topley（Adv. Math. 392 (2021)，108024）证明，对标准简约代数群的李代数，每个 χ 都有这样的单模；办法是先约化到刚性幂零元，再用有限 W 代数的整数形式模 p 得到一维表示。此前的情形：gl_n 和少数刚性轨道早已知道；Premet 约 2010 年的讲义正文仍称它是未解决的难题，后加的脚注说 p 充分大时已全部证明。2021 年的定理把它推到标准假设下的全部好素数。作者以外的 Yang 与 Zeng（J. Algebra Appl. 2026）和 Westaway（2024 年预印本）都把它当作已成立的结果引用。 |
| 哪些限制李代数具有 KW 性质（一般刻画） | 开放方向（无明确判据） | 没有一般刻画。问题 1：标准简约代数群的李代数上，(i) 是 Premet 1995 年的定理，(ii) 见上一条；其余情形，Chaffe–Topley 研究截断流代数（2026 年 6 月被 Amer. J. Math. 接收），2026 年 12 月有两份新预印本（Shi、Tang）讨论整除性失效的例子，Shi 还称在 p 大于李代数维数时给出了判据。问题 2：W(2) 上等价成立（Premet–Skryabin 1999 年，成书前）；没有查到一般答案。 |

**目前进展到哪一步**：（1）第一猜想：Martin、Stewart、Topley 证明，对 gl_n 的一切限制子李代数，只要 p 远大于 n 就成立（Represent. Theory 2019），Tikaradze 给了另一个短证明；Topley 2017 年发表的反例只针对非限制李代数，不触及原猜想。Ma 与 Premet 2026 年 11 月写明一般情形仍未证明，也没有已知反例。Yu Shi 2026 年 12 月 4 日的预印本给出 p 大于李代数维数时的证明（只贴出三周，不是完整解决）。（2）第二猜想：标准假设下早已是定理；Premet 与 Topley 进一步证明，在同样的假设下这个整除下界总能取到（小模存在，即 Humphreys 猜想；Adv. Math. 392，2021 年），这是整篇里唯一闭合的一条。小模的分类在 A 型以外仍未完成，标准假设以外的小模存在不在该定理范围内。任意特征下的类似命题，Premet 与 Stewart 说可由 Spaltenstein 关于层（sheet）的猜想推出，而后者对例外型坏特征仍开放；Westaway 2021 年的工作在例外型坏特征下只对某些特别的 p 特征标算出整除界。（3）Cartan 型：W(2) 的第一猜想成书前已知；2026 年 12 月 Ma 的预印本验证了特征 5 的限制 Melikian 代数；W(3) 仍被当作检验猜想的下一个目标。（4）量子版本：Sevostyanov 的专著预印本（2021 年初稿，2026 年 5 月第 3 版）声称证明 De Concini–Kac–Procesi 猜想，对所有共轭类统一处理，Song 与 Zhang 2026 年 1 月的预印本把它当作已证明引用；但定理要求单位根的阶 m 与一个随共轭类而定的整数互素，原猜想允许的无穷多个 m 没有覆盖，也还没有评审发表。去掉这一限制并发表后，这一条才可改记已解决。

**来源**

- [Ma, Premet: The Harish-Chandra centre and the Azumaya locus of the second Witt–Jacobson Lie algebra (arXiv:2611.41193v2，2026-12-02)](https://arxiv.org/pdf/2611.41193)（2026）：专家写明第一猜想一般情形未证明，下文说限制李代数没有已知反例。
  > For now, KW1 remains unproven in full generality
- [Ma, Premet（同上）](https://arxiv.org/pdf/2611.41193)（2026）：Cartan 型的 W(3) 仍是检验猜想的对象。
  > a solid ground for testing KW1 is provided by the Lie algebra
- [Martin, Stewart, Topley（附录 Tikaradze）: A proof of the first Kac–Weisfeiler conjecture in large characteristics（Represent. Theory 23 (2019)）](https://arxiv.org/abs/1810.12632)（2019）：成书后第一猜想的主要进展：大特征情形。
  > prove this conjecture for all restricted Lie subalgebras of
- [Premet, Topley: Modular representations of Lie algebras of reductive groups and Humphreys' conjecture (arXiv:2010.10800v2)](https://arxiv.org/abs/2010.10800)（2021）：标准假设下第二猜想是定理。
  > By the Kac-Weisfeiler conjecture (now a theorem), any irreducible
- [Premet, Topley: Modular representations of Lie algebras of reductive groups and Humphreys' conjecture（同上，摘要；刊于 Adv. Math. 392 (2021)）](https://arxiv.org/abs/2010.10800)（2021）：小模存在问题得到肯定回答（标准假设下）。
  > In this paper we give a positive answer to the natural question raised in the 1990s by Kac, Humphreys and the first-named author
- [Premet, Topley（同上，引言；[34] 即 Premet 1995 年的 Invent. Math. 论文）](https://arxiv.org/pdf/2010.10800)（2021）：写明所回答的问题出自原文引用的那篇论文第 114 页，下一句说 Kac 和 Humphreys 也明确提过它，后来叫 Humphreys 猜想。
  > a question was raised in [34, p. 114] whether for any linear function
- [Yang, Zeng: On the one-dimensional representations of finite W-superalgebras for gl_{M|N}（J. Algebra Appl. 2026；读的是 arXiv:2409.16014）](https://arxiv.org/pdf/2409.16014)（2024）：作者以外的评审论文说，一维表示的存在直接给出维数下界可以取到，即 Humphreys 猜想，并引 Premet–Topley 2021，当作已成立的结果。
  > can directly lead to the accessibility of lower-bounds of dimensions
- [Westaway: Two problems in the representation theory of reduced enveloping algebras (arXiv:2409.17784v2)](https://arxiv.org/pdf/2409.17784)（2024）：作者以外的学者明说 Humphreys 猜想已在标准假设下证明（没有查到期刊发表）。
  > This is proved under the standard hypotheses by Premet and Topley in [PT]
- [Premet: Modular representations and finite W-algebras（讲义，无日期，约 2010）](https://eprints.maths.manchester.ac.uk/1453/2/Premet2.pdf)（2010）：成书前后的基线：正文仍称 Humphreys 猜想是未解决的难题，脚注说 p 充分大时已证。
  > conjecture is now proved in all cases for p sufficiently large
- [Yu Shi: Simple modules of restricted Lie algebras（arXiv:2612.08351，引言）](https://arxiv.org/pdf/2612.08351)（2026）：转述 Premet 1995 年的问题 1：哪些限制李代数对每个 χ 同时有整除性和小模存在。
  > In 1995 Premet asked for which restricted Lie algebras
- [Ma, Premet（同上）](https://arxiv.org/pdf/2611.41193)（2026）：Premet 问题 2 所问的等价性对 W(2) 成立，正文说出自 Premet–Skryabin。
  > and the smooth locus of the centre of U (L) coincide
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
- [Chaffe, Topley: Modular Representations of Truncated current Lie algebras (arXiv:2311.08208v2；已被 Amer. J. Math. 接收)](https://arxiv.org/abs/2311.08208)（2024）：KW 性质推广到截断流代数方向的工作。
  > we prove various Morita equivalences for reduced enveloping algebras
- [American Journal of Mathematics 期刊主页，已接收论文表](https://press.jhu.edu/journals/american-journal-mathematics)（2026）：Chaffe–Topley 一文列在已接收论文里，接收日期 2026 年 6 月 6 日。
  > Modular representations of truncated current Lie algebras | Topley, Lewis | Chaffe | 6/6/2026

备注：整篇的「部分解决」只靠「小模的存在」一条撑着。它算原文自己提出的未决问题，理由是原文用引用点了名：「对何种限制李代数具有 KW 性质（见 Premet [7] 第 114 页所提问题 1 和 2）」。Gemini 二审判整篇部分解决，主会话回一手来源取证后裁决照改。
核对过程：看了 Premet 1995 年论文第 114 页（哥廷根数字化中心的期刊页面，图像不在 lit.py 缓存里，所以没有列为证据）。抄录：Question 1. For which restricted Lie algebras L are the following true? (i) Any irreducible L-module with p-character χ ∈ L* has dimension divisible by p^{(dim L − dim L_χ)/2}；(ii) For any χ ∈ L*, there exists an irreducible g-module with p-character χ whose dimension equals p^{(dim L − dim L_χ)/2}. Question 2 问对哪些限制李代数，「ρ 达到最大维数」与「χ(ρ) 是中心的谱的光滑点」等价。Premet–Topley 引言说它回答的问题出自这一页，对上的是问题 1 第 (ii) 款。
最容易被反对的一点：问题 1 问的是「哪些限制李代数」，Premet–Topley 只在标准简约代数群的李代数上闭合了第 (ii) 款，没有回答整个问题 1（Shi 2026 年也把问题 1 读成一般刻画）。所以只把有自己名字的这一情形（Humphreys 猜想）单列为已解决，一般刻画仍记开放方向。若认为引用不等于点名、这只是某一类对象上的结果，整篇应退回未解决。
Chaffe–Topley 的接收状态取自期刊主页的已接收论文表（会更新的页面，没有固定网址），Shi 的文献表也写明已被该刊接收。
Premet 的另一问（问题 2）：W(2) 上成立，是成书前的结果；检索摘录说 Brown 与 Goodearl 2002 年的讲义对半单群的李代数证实了 Premet 的一个猜想，也在成书前；页面打不开，它对应问题 2 是核查者的推断；一般情形没有查到答案。
「已解决」的来源：Premet–Topley 本身已评审发表；作者以外的评审论文是 Yang–Zeng，读的是 arXiv 版，不是期刊版，那句话说得比较间接；说得最直接的 Westaway 只查到预印本。若不认 Yang–Zeng 这一句，这条应降为有解决声称，整篇退回未解决。基线：p 充分大的情形在 2021 年之前就已证明，依据是 Premet 的无日期讲义：正文仍称猜想未解决，脚注说 p 充分大时已证。讲义引了 2009 年 5 月才贴出的 arXiv:0905.3714 的第 3 版，所以不早于成书，确切年月没有核到；全部好素数是 2021 年的结果。
原文没有直接写 KW 猜想 1「尚未证明」，posed 抄的是 Mil'ner 的证明「未被大家理解」那句。Mil'ner 1975 年的文章被今天的专家只当作不等式 r ≤ ind g 的来源，不当作完整证明。
原书印刷与文献的出入：原文印 r=[Q(Z):Q(Z_0)]、最大维数 p^{d−r}；文献通行写法是 [Q(Z):Q(Z_0)]=p^r、最大维数 p^{(d−r)/2}。按文献写法判。正文引了 [10]、[11]，文献表只到 [9]，也是原书如此。
没有把「大特征情形」单列为已解决的子问题：它限定了一类对象，专家近文仍称一般情形未证明，按从严办法只写进进展。Gemini 二审把这条判为部分解决，这里维持未解决。
量子版本没有记有解决声称：Sevostyanov 的定理要求单位根的阶与一个整数互素，原猜想允许的无穷多个阶没有覆盖，算不上完整解决；Gemini 二审把这条判为有解决声称，裁决维持未解决；照它改整篇也不变。Kremnizer 的稿件在成书前，但只勾勒幂幺情形，所以不按成书前已有答案处理。
KW 性质推广到一般限制李代数的整除性会失败，成书前就有例子：Shi 指出他的例子本质上是 Feldvoss 2000 年论文里的例子。Shi 与 Tang 的稿件都在三周内贴出，只作进展。利益关系：Shi 声明用 OpenAI 的 GPT 协助写证明草稿与核对、用 Anthropic 的 Claude 改写文字，核查者也是 Claude；这份稿件没有影响任何判定。
原文里「KW 猜想正在被推广到模李超代数情形」是趋势，「二者何以如此神似」是展望，都没有单列。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/113.json`](../data/status/math/113.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
