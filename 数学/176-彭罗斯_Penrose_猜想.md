# 彭罗斯 (Penrose) 猜想

Penrose Conjecture

《10000 个科学难题·数学卷》第 176 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

彭罗斯猜想说：一个孤立系统的总质量，至少要和其中黑洞表面积所要求的一样大（质量不小于「面积除以 16π」的平方根）。成书前只证明了「时间对称」的特殊情形，也就是所选的瞬间空间切片在时空里不弯曲（第二基本形式为 0）。一般情形到 2026 年底仍没有得到公认的证明：2025 年有了常数不是最佳的弱版本，2026 年 10 月 Bray、Khuri 等人对一大类特殊数据证明了最佳版本。同月 OpenAI 公开了一份 AI 生成的稿件，声称证明了一般情形，但没有具名的人为它核对负责，主定理没有形式化，也没有查到专家确认，所以不算已解决。原文另问的「最普遍的正确说法是什么」也没有定论，成书后有一种候选说法被反例否定。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 一般情形（第二基本形式不为 0）的彭罗斯不等式 | 未解决 | 没有公认的证明。Allen、Bryden、Kazaras、Khuri 2025 年证明带非最佳普适常数的版本；Bray、Dolmen、Khuri、Schmidt 2026 年 10 月对满足「极大参数化」形式的数据在各维数证明最佳版本；Dong 2026 年处理了 k 与度规成比例的情形。OpenAI 的稿件（署 2026 年 9 月 27 日，10 月 6 日公开）声称对单端数据、所有维数 n≥3、任意 k 证明了最佳版本；它只署公司名，主定理没有 Lean 形式化，没有查到作者以外的人确认或沿用。 |
| 彭罗斯猜想的普适表述形式 | 未解决 | 有排除，没有定论。Bray 与 Khuri（2009 年 5 月 15 日贴出）提出用「广义表观视界」的面积来表述，Carrasco 与 Mars 2009 年 11 月在 Kruskal 时空里造出反例。直接用最外层表观视界的面积也不成立（Ben-Dov 2004 年的反例，就是原文文献 [8]）。近年的论文多采用「包围视界的最小面积」，没有查到这个写法的反例，但它是不是普适的正确说法，要等一般情形证明才知道。 |

**目前进展到哪一步**：（1）弱版本：2025 年 Allen 等证明，三维初始数据满足主能量条件时，质量不小于一个普适常数乘以包围最外层表观视界的最小面积的平方根；常数不是最佳。（2）特殊类：球对称等高对称情形之外，2026 年有 k 与度规成比例的情形（Dong）和「极大参数化」数据（Bray 等）。（3）未确认的完整声称：OpenAI 稿件《The spacetime Penrose inequality and enclosing area》声称证明一般单端情形。Bray 等人说它看来正是把他们的退化方程组正则化，但只说它「声称」做到，并指出这批稿件有错误和表述混乱、需要大量核对。公司的 Lean 说明页写明，形式化只覆盖同族另一篇里的端点替换构造和史瓦西等号例子，其中一条支撑结果还把彭罗斯不等式当作假设。如果有具名专家核对全文并认可、或主定理完整形式化，这一条应改成「已有解决声称」；评审发表并被引用则为「已解决」。（4）表述：Bray–Khuri 的广义版本已被反例否定；2026 年的论文仍把标准版本称作 widely open。（5）时间对称情形 2026 年 5 月由 Bi 与 Zhu 推广到所有维数（7 维以下 Bray 与 Lee 成书前已证），这不是原文问的未决部分。

**来源**

- [Dong: The σ-inverse mean curvature flow and the generalized Penrose conjecture (arXiv:2605.26504v2，2026-07-22)](https://arxiv.org/pdf/2605.26504)（2026）：2026 年 7 月：标准的彭罗斯猜想仍然开放。
  > one obtains the standard Penrose conjecture, which remains widely open.
- [Bray, Dolmen, Khuri, Schmidt: Proof of the Penrose Conjecture for Maximally Parameterized Initial Data Sets (arXiv:2610.20559)](https://arxiv.org/abs/2610.20559)（2026）：2026 年 10 月的证明只覆盖一类初始数据。
  > for data admitting the 'maximally parameterized form' defined in equation (4.7).
- [Bray, Dolmen, Khuri, Schmidt: Proof of the Penrose Conjecture for Maximally Parameterized Initial Data Sets (arXiv:2610.20559)](https://arxiv.org/pdf/2610.20559)（2026）：该领域专家只说 OpenAI 稿件「声称」做到，没有确认。
  > A natural problem is thus to regularize our degenerate system to prove a general existence theory, thereby proving the Penrose conjecture. Essentially, we believe this is what the OpenAI paper [27] posted last week on October 6, 2026 claims to have done.
- [Bray, Dolmen, Khuri, Schmidt: Proof of the Penrose Conjecture for Maximally Parameterized Initial Data Sets (arXiv:2610.20559)，附录 C](https://arxiv.org/pdf/2610.20559)（2026）：专家评 OpenAI 这批稿件的发布方式：有错误、表述混乱、需要大量核对（泛指整批，没有点名哪一篇有错）。
  > bad for the field in other ways (mistakes, confusing exposition, lack of clarity what to do next, massive checking needing to be done, etc.)
- [OpenAI: The spacetime Penrose inequality and enclosing area（署 2026-09-27，openai/math 仓库）](https://raw.githubusercontent.com/openai/math/main/preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/paper.pdf)（2026）：稿件的主张（未经确认）。
  > Thus the enclosing-area form of the spacetime Penrose conjecture holds in this class.
- [openai/math：第 260 族的 Lean 说明页](https://raw.githubusercontent.com/openai/math/main/lean/docs/260.md)（2026）：形式化没有覆盖主定理，反而把它当假设。
  > The implementation retains a conditional inequality for the connected marginal-boundary case, assuming the asymptotically flat exterior Penrose inequality.
- [openai/math 稿件库说明](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：稿件库自述未形式化的结果可能有问题。
  > Some of the unformalized results could have issues.
- [Allen, Bryden, Kazaras, Khuri: Proof of the Spacetime Penrose Inequality With Suboptimal Constant …](https://arxiv.org/abs/2504.10641)（2025）：带非最佳常数的弱版本。
  > More precisely, the lower bound consists of a universal constant multiplied by the square root of the minimal area required to enclose the outermost apparent horizon.
- [Carrasco, Mars: A counter-example to a recent version of the Penrose conjecture](https://arxiv.org/abs/0911.0883)（2009）：2009 年 11 月：一种候选的普适表述被否定。
  > we construct counterexamples to a recent version of the Penrose inequality in terms of so-called generalized apparent horizons.
- [Bray, Dolmen, Khuri, Schmidt: Proof of the Penrose Conjecture for Maximally Parameterized Initial Data Sets (arXiv:2610.20559)](https://arxiv.org/pdf/2610.20559)（2026）：现在通行的表述取最小包围面积。
  > Note that using the area of an outermost apparent horizon instead of the minimal enclosing area is not valid in general, as there are counterexamples [5].
- [Recent Developments in the Penrose Conjecture (arXiv:2111.00106v2)](https://arxiv.org/html/2111.00106v2)（2021）：综述性文章：一般情形开放。
  > It remains an open problem to prove the Penrose inequality in full generality.
- [Mars: Present status of the Penrose inequality (Class. Quantum Grav. 26, 193001, 2009)](https://arxiv.org/html/0906.5566)（2009）：成书时的基线：综述专章讨论多种并存的表述。
  > is devoted to the discussion of the various formulations of the Penrose inequality that have been proposed.
- [Carrasco, Mars（同上，第二版正文）](https://arxiv.org/html/0911.0883v2)（2010）：被否定的正是 Bray–Khuri 的广义版本。
  > Bray and Khuri were led to conjecture a new version of the Penrose inequality in terms of so-called generalized apparent horizons.
- [Mars: Present status of the Penrose inequality（同上）](https://arxiv.org/html/0906.5566)（2009）：直接用最外层视界面积的写法不成立。
  > A counterexample has been found by I. Ben-Dov [20] by considering a spherically symmetric spacetime composed of four regions.
- [Bi, Zhu: Riemannian Penrose inequality in all dimensions (arXiv:2605.00680)](https://arxiv.org/abs/2605.00680)（2026）：时间对称情形推广到所有维数。
  > We prove the Riemannian Penrose inequality in arbitrary dimension for smooth complete asymptotically flat manifolds with nonnegative scalar curvature

备注：原文说还没做到的有两句，各立一条。「该猜想如果证明成立的话……」是展望；宇宙监督假设是背景，不单列。
OpenAI 稿件为什么不记 claimed（照同卷 093 的先例，逐条对门槛）：(a) 只署公司名，没有具名的人声明核对过全文；(b) 主定理没有形式化，目录页第 260 族虽标了 Lean 链接，说明页写明覆盖的是另一篇论文的构造；(c) 没有查到作者以外的论文沿用它的主定理，Bray 等人只是描述。若把公司署名算作「有人负责」，第一条会变成 claimed，整篇仍是 unsolved（第二条仍开放）。稿件我只读了摘要、定理陈述和证明策略，没有核对。稿件的假设比原文多：单端、较强的衰减条件、弱未来俘获边界；它用「最小包围面积」。来源是公司公开的论文形式稿件。
弱常数版本为什么不记部分解决：它是「界的改进」一类，来源只有 arXiv 预印本，近年文献仍说猜想 widely open；「极大参数化」和「k 与 g 成比例」是对某一类对象成立，原文都没有点名。
第二条的另一种读法：如果认为「最小包围面积」已经是公认表述，这条就算有了答案；但没有查到综述明说已经公认，且它是否正确取决于第一条，所以取严。也可以把它看成没有完成判据而记 open_direction，整篇不变。
基线：2009 年 5 月以前没有查到一般情形的证明；Mars 2009 年 6 月的综述（arXiv 0906.5566）列出多种表述，也没有一般证明。Carrasco–Mars 反例 2009 年 11 月贴出，在成书之后；它针对的 Bray–Khuri 版本 2009 年 5 月 15 日贴出（arXiv 0905.2622），正好在成书当月，算基线。Bray–Lee 的 7 维以下黎曼情形 2007 年 5 月贴出（arXiv 0705.1128），也是基线。原文把 Huisken–Ilmanen 的证明写成 2002 年，维基条目说是 1997 年宣布、2001 年发表，是原书写法。Wikipedia 说 Bray 的证明是 1999 年，原文文献 [7] 一致。
利益关系：Bray 等人的论文写明用 Claude 协助代数推导，作者自述论文由人写成、Claude 的帮助不是决定性的；核查者也是 Claude。它没有用来抬高档位。
Da Xu 2025 年 12 月的两份预印本（arXiv 2512.04137、2512.06918）只看到摘要或检索摘录，前者题名写明是条件性结果，没有引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/176.json`](../data/status/math/176.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
