# 埃农 (Hénon) 映射族中奇异吸引子的存在性问题

Existence of Strange Attractors in Hénon Family

《10000 个科学难题·数学卷》第 138 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

埃农映射是平面上一个很简单的迭代公式。1976 年埃农取参数 a = 1.4、b = 0.3，在计算机上看到迭代点落到一个形状复杂的「奇异吸引子」上。问题是：它真的永远混乱，还是其实在绕一个周期极长的循环，只是计算机看不出来？到 2026 年仍没有答案。2015 年 Galias 与 Tucker 在离经典参数极近的地方找到了稳定的周期循环，使问题更悬；2025 年发表的论文和 2026 年的几份稿件都写明它仍未解决。

**目前进展到哪一步**：（1）恰在 a = 1.4、b = 0.3 处：是奇异吸引子还是长周期的稳定循环，没有定论。Galias 与 Tucker（2015）在离经典参数极近处找到短周期的稳定循环，并认为即使经典参数处真是循环，靠计算轨道也几乎无法证实。Pilarczyk、Palczewski、Luzzatto（2025）写明问题仍开放，同时转述一个较弱的严格结果：在大于 10⁻⁵ 的分辨率下，该处的吸引子是拓扑混合的。Graham 2026 年 12 月的稿件（作者写明由 AI 生成、未经专家评审）称周期不超过 70 的周期点全是鞍点，所以若有稳定循环，周期至少是 71。（2）一份存疑的声称：Joshi、Blackmore、Rahman 的预印本（2016 年贴出，2020 年修订）称经典参数附近的映射都有「混沌奇异吸引子」，「看来」解决了这个公开问题。但他们自己定义的「混沌奇异吸引子」只要求紧、连通、不变、吸引和极小，没有要求其中不含稳定循环；后来的文献仍称问题开放。（3）别的参数处：Benedicks 与 Palmisano（2018）证明埃农族里有正测度的参数，使一个奇异吸引子与多个稳定循环共存，或两个奇异吸引子共存。（4）同类系统：Caby 2026 年 10 月的预印本对 Rössler 方程证明，在经典参数附近（相距不到 6×10⁻⁵）有正测度的参数带有埃农型奇异吸引子，但对经典参数本身没有结论。

**来源**

- [Pilarczyk, Palczewski, Luzzatto: Rigorous computation of expansion in one-dimensional dynamics (Chaos 35(12), 2025; arXiv:2505.20495)](https://arxiv.org/pdf/2505.20495)（2025）：上文说的正是埃农映射的吸引子是周期的还是随机的：2025 年仍开放。
  > but the question remains open for a = 1.4, b = 0.3
- [Pilarczyk, Palczewski, Luzzatto（同上）](https://arxiv.org/pdf/2505.20495)（2025）：有限分辨率（大于 10⁻⁵）下的较弱结果，引自 Luzzatto–Pilarczyk 2011。
  > contains an attractor which is topologically mixing at all resolutions
- [Galias, Tucker: Is the Hénon attractor chaotic?（Chaos 25 (2015) 033102；PubMed 摘要）](https://pubmed.ncbi.nlm.nih.gov/25833424)（2015）：经典参数极近处有稳定周期轨道；下一句说由此产生「奇异吸引子还是稳定周期轨道」的疑问。
  > we find low-period sinks for parameter values extremely close to the classical ones
- [Galias, Tucker（同上）](https://pubmed.ncbi.nlm.nih.gov/25833424)（2015）：即使是周期轨道，也几乎无法靠计算轨道证实。
  > it would be practically impossible to establish this by computing trajectories of the map
- [Caby: Existence of SRB measures for some Rössler systems (arXiv:2611.23279)](https://arxiv.org/pdf/2611.23279)（2026）：2026 年 10 月：经典参数处是否有 SRB 测度（混沌吸引子的一种精确说法）仍开放。
  > and the question remains open at the classical Hénon parameters
- [Caby（同上，摘要）](https://arxiv.org/abs/2611.23279)（2026）：Rössler 方程经典参数附近的结果（同类问题，不是埃农族）。
  > for which the flow has a Hénon-like strange attractor supporting a Sinai--Ruelle--Bowen (SRB) measure has positive Lebesgue measure
- [Graham: Every periodic orbit of period at most 70 for the classical Hénon map is a saddle（作者网站稿件，2026-12-15，AI 生成，未经评审）](https://clanklab.org/papers/henon-periodic-orbits/henon-periodic-orbits.pdf)（2026）：声称经典参数处没有周期不超过 70 的稳定循环。
  > we prove that every periodic point of period at most 70, anywhere in the plane, is a hyperbolic
- [Graham（同上）](https://clanklab.org/papers/henon-periodic-orbits/henon-periodic-orbits.pdf)（2026）：稿件自述的地位；下一句写明证明、计算、代码和文字由 AI 模型生成。
  > This work has not yet been reviewed by experts.
- [Joshi, Blackmore, Rahman: Generalized Attracting Horseshoes and Chaotic Strange Attractors (arXiv:1611.04133v2，定理 3 之后)](https://arxiv.org/pdf/1611.04133)（2020）：解决声称的原话，作者用了 appears to。
  > We note here that the above result appears to solve an open problem concerning the existence of a chaotic strange attractor for the specified parameter values.
- [Joshi, Blackmore, Rahman（同上，定义）](https://arxiv.org/pdf/1611.04133)（2020）：他们的定义三条是紧连通不变、吸引、极小，没有排除稳定周期轨道的条件。
  > it is the minimal set satisfying CAS1 and CAS2
- [Arai, Mischaikow: Rigorous computations of homoclinic tangencies（SIAM J. Appl. Dyn. Syst. 5 (2006) 280–292，作者网站版）](https://www.zinarai.org/papers/tangency.pdf)（2006）：成书前的基线：该文证明 b = 0.3、a ≈ 1.39242 处有一般展开的同宿相切，并说这类相切蕴含奇异吸引子的出现（引 Mora–Viana 1993）。
  > it implies the occurrence of the Newhouse phenomena [17] and strange attractors [12]
- [Benedicks, Palmisano: Coexistence phenomena in the Hénon family (arXiv:1811.00517)](https://arxiv.org/abs/1811.00517)（2018）：埃农族中奇异吸引子与多个稳定周期轨道共存的正测度参数集。
  > attractive periodic orbits and one strange attractor

备注：只有一个问题，没有拆子问题；「有关 Henon 映射族在原始参数附近奇异吸引子的存在性问题的进展却很少」和问题本身的问句说的是同一件事。
「附近」有两种读法，两种都记 unsolved。（甲）文献通行的读法：参数恰为 (1.4, 0.3) 时看到的吸引子是不是真的奇异，仍开放。原文把另一种可能写成「周期非常大的周期轨道」，就是这一读法。（乙）照字面，只要 (1.4, 0.3) 的某个小邻域里有某个参数带奇异吸引子就算：Arai–Mischaikow 2006 年已证 b 取 0.3 附近任一固定值时，a ≈ 1.39242 处有一般展开的同宿相切，并称这蕴含奇异吸引子的出现；Wilczak–Zgliczyński 用另一方法也做了埃农映射（arXiv:0905.3924，2009 年 5 月 24 日贴出，同年发表）。这都是成书时的基线，不是成书后的进展。「所以 b = 0.3 附近确有奇异吸引子」是核查者自己的推断，未经人核对，没有查到来源直接这样说，也没有查到有人对埃农映射逐条核过 Mora–Viana 定理的条件；而且那样得到的是相切点旁很小的吸引子，不是埃农看到的那一个。若按今天有没有公认答案判，且取（乙）读法、推断成立，这条可算已解决，整篇会变成 solved。
Joshi–Blackmore–Rahman 的预印本没有记 claimed。照「具名作者的旧预印本记 claimed、把握低」的先例（012、101）从字面套，可记 claimed/low；没有这样记，是因为它的命题不是原文问的那个：它的定义和定理 1–3 的证明只用到吸引、极小和局部马蹄，没有哪一步排除闭包里藏着一个稳定的长周期轨道，而原文问的正是这两者哪个成立。该文前面说要研究的是带混沌轨道（德瓦尼意义）的分形吸引子，但这一要求没有写进它对「混沌奇异吸引子」的三条定义。这个范围判断是核查者自己的推断，未经人核对。作者自己也写「apparently」「appears to」，部分细节留给读者。没有查到它的期刊版，也没有查到专门指出其错误的文献；Graham 的稿件只说这是「as they define it」的吸引子，仍称问题开放。
Galias–Tucker 只见到 PubMed 摘要，期刊全文页抓取返回 404/403；Graham 稿转述他们在距 (1.4, 0.3) 约 6.34×10⁻²² 处证明了周期 115 的稳定轨道，未核原文。检索摘录见 2026 年 Springer 论文 Transient Chaos in the Hénon Map 有「it is proven that the attractor is the closure of」一句，页面抓取返回 503，没有读到上下文，未作证据。
利益关系：Caby 与 Graham 的稿件都写明用了 Anthropic 的模型（Graham 还用了 OpenAI 和 Google 的），核查者也是 Claude；两份都只作进展引用，不影响判定。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/138.json`](../data/status/math/138.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
