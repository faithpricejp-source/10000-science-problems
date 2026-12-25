# Sierpiński 双曲分支的有界性问题

The Boundedness of Hyperbolic Components of Sierpiński Rational maps

《10000 个科学难题·数学卷》第 128 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

把一个有理函数反复作用在球面上，运动混乱的那些点组成 Julia 集。有些“双曲”（行为稳定）的有理函数，Julia 集长得像 Sierpiński 地毯。稍微改动系数而动力行为不变的函数连成一片，叫双曲分支。McMullen 在 1990 年代问：对地毯型的函数，这一片是不是有界的，也就是边界不会跑到无穷远、闭包是紧的？一般情形仍没有证明。Dudko 与 Luo 2025 年的预印本称证明了“不相交型”这一大类（每个临界点各自被不同的吸引周期吸引），还没有评审发表。原文另说“还不知道一个例子”；而二次函数的不相交型情形，Epstein 在成书前已经证明有界。据核查者推断，原文引的那个二次函数就在其中，这一点未经人核对。

| 子问题 | 状态 | 进展 |
|---|---|---|
| McMullen 的有界性问题（猜想） | 未解决 | 一般情形没有证明，也没有反例。二次、有两个吸引周期的情形成书前已知；2025 年的预印本声称证明了任意次数的不相交型情形，尚未经同行评审；Kahn 对所有类型的途径只在讲座里介绍过。 |
| 找出一个闭包为紧的例子 | 未解决 | 成书前已有答案，不算成书后的进展：Epstein（2000 年发表）证明了二次、不相交型双曲分支的有界性。Milnor 与 Tan Lei 1992 年的地毯型例子（正是原文引的那个函数）两个临界点的周期是 4 和 3，都不是不动点；据核查者推断，它满足 Epstein 定理的条件，所以就是一个例子，这一步未经人核对。按现行规程，成书前已有答案的记未解决。成书后，三次以上的例子有 Dudko 与 Luo 的预印本声称给出无穷多个。 |

**目前进展到哪一步**：（1）成书前的二次情形：Epstein（1997 年预印本，2000 年发表）证明，有两个不同吸引周期的二次有理函数，其双曲分支有紧闭包当且仅当两个周期都不是不动点。（2）成书后的部分结果：Nie 与 Pilgrim 2019 年把它推广到只有两个临界点的有理函数，紧性是在这类函数自己的模空间里说的；同两人还处理了四次牛顿映射的一些情形。Luo 2021 年证明，地毯型双曲分支里一类特殊的退化序列（拟后临界有限的）总有收敛子列，自称是向该猜想迈出的一步。（3）目前最强的声称：Dudko 与 Luo 的预印本（2025 年 9 月第 1 版，2026 年 12 月 15 日第 2 版）称，对任意次数，地毯型的不相交型双曲分支都有界；作者称这是三次以上第一个对整个双曲分支成立的有界性定理。它没有评审发表，也没有查到作者以外的人在论文里把它当定理使用。（4）一般情形：Jeremy Kahn 2022 年在讲座里介绍过一条处理所有类型的独立途径，只有讲座和摘要，没有查到论文或预印本。还缺：不相交型证明的评审发表，以及临界点共用吸引周期或落入同一吸引域的其余类型。

**来源**

- [Dudko, Luo: Sierpinski carpet hyperbolic components of disjoint type are bounded (arXiv:2509.25658v2，2026-12-15)](https://arxiv.org/pdf/2509.25658)（2026）：McMullen 猜想的通行表述，就是原文的问题。
  > Hyperbolic components with a
Sierpinski carpet Julia set (see Figure 1.1) are bounded in the moduli space
of rational maps.
- [Dudko, Luo（同上，引言）](https://arxiv.org/pdf/2509.25658)（2026）：这份预印本之前，三次以上完全开放。
  > wide open beyond degree 2 and was one of the bottlenecks in understanding
parameter spaces of rational maps.
- [Dudko, Luo（同上，引言）](https://arxiv.org/pdf/2509.25658)（2026）：最强的声称：只覆盖不相交型。
  > In this paper, we prove Conjecture 1.1 in the disjoint type case, in which
distinct critical points lie in the basins of distinct attracting cycles
- [Dudko, Luo（同上，第 1.2.2 节，注 1.2）](https://arxiv.org/pdf/2509.25658)（2026）：一般情形的另一条途径，来源是讲座。
  > In Spring 2022, J. Kahn simultaneously presented an inde-
pendent approach to the boundedness of Sierpinski hyperbolic components
of all types (not necessarily disjoint)
- [Kahn: Modular laminations and hyperbolic components（弗里堡大学讨论班摘要，2022-11-30）](http://commonweb.unifr.ch/_Science/Math/Pub/Math/seminars/OSgeom-top/Kahn-2022.pdf)（2022）：Kahn 的途径只见于讲座摘要。
  > providing an outline of how modular laminations
can be used to prove compactness for hyperbolic components of rational
maps with Sierpinski carpet Julia sets
- [Luo: Boundedness Conjecture for Sierpinski Carpet Hyperbolic Component（MSRI 讨论班，2022-04-22）](https://legacy.slmath.org/workshops/26528)（2022）：2022 年的现状：仍是猜想，只有部分结果。
  > we will describe a strategy to attack this problem, and discuss some partial results towards the conjecture
- [Epstein: Bounded hyperbolic components of quadratic rational maps（1997 年预印本；Ergodic Theory Dynam. Systems 20 (2000) 727–748）](https://arxiv.org/pdf/math/9709225)（1997）：成书前的基线：二次、有两个不同吸引周期的情形。
  > has compact closure in moduli space if and only if neither attractor is a fixed point
- [Epstein（同上，引言）](https://arxiv.org/pdf/math/9709225)（1997）：Epstein 明说该结果与 McMullen 猜想相关。
  > McMullen conjectured that
hyperbolic rational maps with Sierpinski carpet Julia set lie in bounded hyperbolic compo-
nents
- [Dudko, Luo（同上，第 1.2.2 节）](https://arxiv.org/pdf/2509.25658)（2026）：后来的文献也把 Epstein 2000 年的论文当作二次、不相交型情形的第一个一般有界性定理（后半句在下一页：of hyperbolic component of disjoint type in the quadratic case）。
  > algebraic and analytic methods to give the first general boundedness result
- [Milnor: Remarks on quadratic rational maps，附录 F（与 Tan Lei 合写）](https://arxiv.org/pdf/math/9209221)（1992）：原文引的例子有周期 3 和 4 的两个超吸引周期，符合 Epstein 定理的条件。
  > the two critical orbits have periods three and four
- [Nie, Pilgrim: Bounded hyperbolic components of bicritical rational maps (arXiv:1903.08873)](https://arxiv.org/abs/1903.08873)（2019）：成书后的进展：推广到双临界点的有理函数。
  > are bounded in the moduli space of bicritical rational maps
- [Nie, Pilgrim: Boundedness of Hyperbolic Components of Newton Maps（Israel J. Math. 238 (2020)）](https://arxiv.org/abs/1809.02722)（2018）：成书后的进展：四次牛顿映射（前文限定 For quartic maps）。
  > we prove hyperbolic components possessing two distinct attracting cycles each of period at least two are bounded
- [Luo: On geometrically finite degenerations II (arXiv:2102.00357)](https://arxiv.org/pdf/2102.00357)（2021）：前面说明定理 1.2 对拟后临界有限的退化验证了 McMullen 的猜想。
  > and is one step towards the conjecture

备注：主问题不记 partially_solved 的理由：不相交型在文献里有名字，也被明确称作该猜想的一个情形，但目前只有作者自己的预印本，没有评审发表，也没有查到作者以外的人在评审论文里当定理引用；规程规定只有声称、没有已确认结果的不算部分解决。引用它的 Dudko–Lyubich 预印本（arXiv:2210.09280）有共同作者 Dudko，不算独立确认。专门搜过一次引用者，只得到 Dudko–Lim 的预印本和 Dudko 自己的 2026 年国际数学家大会报告，都有共同作者；检索工具显示该文被引 9 次，没有拿到全部引用文献的清单，所以不能断定没有独立引用。原文未点名这一情形，所以只写进 frontier，没有单列成 claimed 子问题；单列了整篇仍是 unsolved。该文评审发表并被别人引用之后，主问题一条和整篇应改为 partially_solved。
Kahn 的讲座只有摘要和录像，没有稿件，不够 claimed 的门槛；录像没有看。
第二条（“还不知道一个例子”）属于成书前已有答案：Epstein 的定理 1997 年贴出、2000 年发表，Milnor–Tan 的函数满足其条件。若按今天有没有公认答案判，这条是 solved，整篇会变成 partially_solved。把两篇文献合起来得出“原文引的函数本身就是例子”，是核查者自己的推断，未经人核对；Epstein 的稿子没有点名这个函数。若原文的意思是三次以上的例子，则目前只有 2025 年的预印本声称给出。
双曲分支的定义：原文按“在 Julia 集上拟共形共轭”定义 H(f)，文献通行的是取双曲函数集合的连通分支，两者可能差若干个分支，这里按文献通行的意思判。
2509.25658 第 2 版写“据我们所知这是三次以上第一个对整个双曲分支的有界性定理”，这是作者自己的说法。没有查到 AI 系统对这个问题的声称；OpenAI 稿件库的目录里没有以 McMullen 或 Sierpinski 为名的相关条目。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/128.json`](../data/status/math/128.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
