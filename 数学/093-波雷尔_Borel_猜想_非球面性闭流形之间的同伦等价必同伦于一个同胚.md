# 波雷尔 (Borel) 猜想: 非球面性闭流形之间的同伦等价必同伦于一个同胚

Borel Conjecture: Any Homotopy Equivalence Between Two Closed Aspherical Manifolds is Homotopic to A Homeomorphism

《10000 个科学难题·数学卷》第 93 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

有一类封闭空间（非球面性闭流形，例如环面），它的“洞”的信息全部包含在基本群里。原文问：两个这样的空间如果只在较粗的意义上相同（同伦等价），是否一定在较细的意义上也相同（同胚），而且那个粗的对应能连续变形成细的对应。一、二、三维（三维限可定向）的情形是定理；五维以上，对基本群满足 Farrell–Jones 猜想的一大类流形也已证明，成书后这一类扩大了很多，但一般情形没有证明。2026 年 10 月 OpenAI 公开了一份 AI 生成的稿件，声称造出四维反例；它没有具名的人声明核对过，没有形式化验证，专家对它依赖的同批结果仍写“有待核实”，所以按现行规程仍记未解决。

**目前进展到哪一步**：（1）五维以上：Bartels 与 Lück 证明基本群属于一个很大的群类（含双曲群和 CAT(0) 群）时猜想成立，预印本 2009 年 1 月，正式发表于 2012 年。此后做法固定下来：维数不小于 5 且基本群满足 Farrell–Jones 猜想，就有 Borel 猜想；这类群又加进了虚连通李群的任意格（Kammeyer–Lück–Rüping，2016 年发表）和曲面的映射类群（Bartels–Bestvina，2016 年预印本）等。一般的群仍不知道。（2）四维：正面结果要求基本群是 Freedman 意义下的“好群”；Davis–Hillman 2026 年 6 月的修订版写，对任何不是好群的群都还不知道，连环面乘亏格 2 曲面都不知道。2024 年 Davis、Hayden、Huang、Ruberman、Sunukjian 造出同胚而不微分同胚的四维例子，只否定光滑版本，不影响原文的同胚版本。（3）未获确认的反例：OpenAI 2026 年 10 月 4 日的稿件声称有两个闭的非球面四维拓扑流形，同伦等价而不同胚，公共基本群是双曲群；另有一个流形的自同伦等价不同伦于任何同胚。若成立，原文的一般命题被否定（只在四维）。稿件把决定性的障碍引自同批另外两份稿件，都没有 Lean 形式化；OpenAI 自己说未形式化的结果可能有问题。Krushkal 12 月 15 日称同批关于自由群的证明“有待核实”。还缺：具名专家核对全文、形式化或评审发表；有了其中之一，本条应改记有解决声称，评审刊物当作定理引用后改记已解决（否定）。（4）稳定 Borel 猜想（乘上欧氏空间后同胚）：原文提到的 Guentner–Tessera–郁国樑的结果 2010 年贴出，对任意域上一般线性群的可数子群成立。

**来源**

- [OpenAI: Nonhomeomorphic closed aspherical four-manifolds with the same homotopy type（公司稿件库，2026-10-04）](https://raw.githubusercontent.com/openai/math/main/preprints/Nonhomeomorphic-closed-aspherical-four-manifolds-with-the-same-homotopy-type-October-4-2026/paper.pdf)（2026）：声称的四维反例（未经确认）。
  > Theorem 1.1. There exist closed connected aspherical topological four-manifolds M and N
that are homotopy equivalent but not homeomorphic.
- [OpenAI（同上）](https://raw.githubusercontent.com/openai/math/main/preprints/Nonhomeomorphic-closed-aspherical-four-manifolds-with-the-same-homotopy-type-October-4-2026/paper.pdf)（2026）：证明依赖同批的另外两份稿件。
  > The proof uses two companion constructions.
- [openai/math 稿件库说明](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：稿件库自己说未形式化的结果可能有问题；这一份没有附 Lean。
  > Some of the unformalized results could have issues.
- [Krushkal: 4-manifold topology: amenable groups (arXiv:2612.25285v1)](https://arxiv.org/pdf/2612.25285)（2026）：四维拓扑专家 2026 年 12 月对同批障碍结果的说法：有待核实。
  > A proposed proof, pending verification, that nonabelian free groups are not good has recently been announced by OpenAI [O26].
- [Exotic diffeomorphisms on closed aspherical 4-manifolds (arXiv:2610.21083)](https://arxiv.org/pdf/2610.21083)（2026）：稿件公开十天后的预印本仍把它当作猜想叙述。
  > this is the Borel Conjecture. In contrast, examples are known of exotic pairs
- [Davis, Hillman: Aspherical manifolds with boundary (arXiv:2501.12509v2，2026-06-29)](https://arxiv.org/pdf/2501.12509)（2026）：2026 年 6 月的现状：一般情形没有证明。
  > The Borel Conjecture has been proven for a wide class of manifolds M ; it is possible, even likely, that it holds in general.
- [Davis, Hillman（同上）](https://arxiv.org/pdf/2501.12509)（2026）：四维的现状。
  > The Borel Conjecture is not known in dimension 4 for any group that is not good.
- [Davis, Hillman（同上）](https://arxiv.org/pdf/2501.12509)（2026）：三维可定向情形由几何化定理得到。
  > If dim M = 3 and M is orientable, the Borel Conjecture is a consequence of Perleman’s Geometrization Theorem
- [Davis, Hillman（同上）](https://arxiv.org/pdf/2501.12509)（2026）：五维以上归结为 Farrell–Jones 猜想。
  > If n ≥ 5 and the Farrell-Jones Conjecture (FJC) holds in K- and L-theory for π, then the Borel Conjecture holds for M .
- [Bartels, Lück: The Borel Conjecture for hyperbolic and CAT(0)-groups (arXiv:0901.0442；Ann. of Math. 175 (2012), 631–689)](https://arxiv.org/abs/0901.0442)（2009）：最大的一步正面进展；预印本早于成书四个月。
  > We prove the Borel Conjecture for a class of groups containing word-hyperbolic groups and groups acting properly, isometrically and cocompactly on a finite dimensional CAT(0)-space.
- [Kammeyer, Lück, Rüping: The Farrell-Jones conjecture for arbitrary lattices in virtually connected Lie groups (Geom. Topol. 20 (2016))](https://arxiv.org/abs/1401.0876)（2014）：成书后群类的扩大：任意格。
  > for arbitrary lattices in virtually connected Lie groups.
- [Bartels, Bestvina: The Farrell-Jones Conjecture for mapping class groups (arXiv:1606.02844)](https://arxiv.org/abs/1606.02844)（2016）：成书后群类的扩大：映射类群。
  > We prove the Farrell-Jones Conjecture for mapping class groups.
- [Davis, Hayden, Huang, Ruberman, Sunukjian: Exotic aspherical 4-manifolds (arXiv:2411.19400)](https://arxiv.org/abs/2411.19400)（2024）：只否定光滑版本。
  > These provide counterexamples to a smooth analog of the Borel conjecture in dimension four.
- [Guentner, Tessera, Yu: A notion of geometric complexity and its application to topological rigidity (arXiv:1008.0884)](https://arxiv.org/abs/1008.0884)（2010）：原文提到的稳定 Borel 猜想结果。
  > This statement is known as the stable Borel conjecture. On the other hand, we show that the class of FDC groups includes all countable subgroups of GL(n,K), for any field K

备注：只立一个命题，不拆子问题。整数 Novikov 猜想、稳定 Borel 猜想在原文里只作为 Borel 猜想的推论和已有进展提到，原文没有说它们尚未证明，不单列。原文没有逐字写“尚未证明”，posed 取的是“完全解决将……”那一句，它表明作者认为还没有完全解决。
OpenAI 反例不记 claimed 的理由，逐条对照三条门槛：(a) 稿件只署公司名，没有具名的人声明核对过全文；(b) CONTENTS 的第 320 族没有 Lean 链接，lean/docs/320.md 不存在；(c) 没有查到作者以外的论文复述或沿用这一条定理。Goel 2026-12-14 的稿件（hexagonmath.org 2612.02018）沿用的是同批另外的稿件，讲的是四维手术猜想，自述主要由 AI 完成，而且只有十来天，不算。若认为公司署名就算“有人负责”，本条会变成 claimed（否定）；这是最可能被反对的一点。稿件我读了引言、定理和证明策略，没有逐步核对。来源是公司公开的论文形式稿件，不是公告。Goel 的稿件写明用过 Claude，核查者自己也是 Claude，特此说明。
成书时的基线：Bartels–Lück 的预印本 2009 年 1 月已贴出，比原书早四个月，原文没有提到，不算成书后的首次进展。
postcutoff.com、aiproofwatch.com、whataifound.org 只当线索，没有引用；其中 postcutoff 写到 2026-12-24 为止没有公开的专家核对。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/093.json`](../data/status/math/093.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
