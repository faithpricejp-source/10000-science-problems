# 4 维光滑庞加莱 (Poincaré) 猜想

Smooth Poincaré Conjecture in Dimension 4

《10000 个科学难题·数学卷》第 92 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

四维光滑庞加莱猜想说：一个封闭的四维光滑空间，只要在连续变形的意义下和四维球面一样，那么在光滑的意义下也和它一样。这是庞加莱猜想各种版本里最后剩下的一个，成书时未解决。2026 年 12 月 4 日，OpenAI 公布手稿和 Lean 形式化证明，声称猜想不成立（存在「怪异」的四维球面）；三天后，一组拓扑学家贴出 Alpöge 在 Anthropic 用 Claude 做的另一份形式化反证。两份都通过了第三方的机器检查，但到核查时只有三周，没有同行评审；有拓扑学家在报道里已把猜想当作被推翻来谈，但还没有查到谁说已读懂并逐步核对了论证。因为有完整的形式化证明并通过了第三方机器检查，记「有解决声称」（否定）；离「已解决」还差专家读懂论证和正式发表。

**声称的解法**：两份 Lean 形式化都用非阿贝尔单极子方程给出的不变量区分光滑结构，构造不同、没有共用代码；OpenAI 的文字手稿另走一条路，用 skein lasagna 模（霍瓦诺夫同调的四维推广）检测怪异球面，这一条没有形式化。Sutherland 用多个独立检查程序重放两份形式化，都通过。数学论证本身还没有专家写明已读懂。

- 结果：声称（否定解决）：存在同胚于而不微分同胚于标准四维球面的光滑四维流形（怪异四维球面），所以四维光滑庞加莱猜想不成立。
- 作者与年份：OpenAI（内部模型生成的手稿和 Lean 形式化）；另一份形式化由 Levent Alpöge 在 Anthropic 用 Claude 写出，由 Manolescu 等拓扑学家贴出，2026

**目前进展到哪一步**：（1）否定方向的声称，2026 年 12 月：OpenAI 的主手稿（177 页）声称用 skein lasagna 模（霍瓦诺夫同调的四维推广）检测出怪异四维球面；它的 Lean 形式化走的是另一条论证（用非阿贝尔单极子方程），命题是存在同胚于而不微分同胚于四维球面的光滑流形。另一份由 Alpöge 在 Anthropic 用 Claude 内部版本写出，由 Manolescu 等一组拓扑学家在 12 月 7 日前后贴出，也用单极子，但构造不同，两份没有共用代码。Sutherland（麻省理工学院）用多个独立检查程序重放，都通过，并核对了两份命题之间的蕴含关系。《科学美国人》12 月 10 日的报道据此写猜想已被独立确认不成立，伯克利的拓扑学家 Agol 在其中称「一个时代结束了」，同时写明「有无穷多个怪异球面」一说尚未全面核查。（2）还缺什么：贴出第二份代码的拓扑学家写明「还不能说已读懂这些文件」；霍瓦诺夫同调那份手稿没有形式化；后续预印本多以「假设该结果成立」为前提；没有同行评审。什么情况下应改判：发表，或被评审刊物的论文、领域综述当定理引用，应记已解决；形式化的命题或检查被发现有问题，应退回未解决。（3）更早的情况：成书时的基线是 Freedman、Gompf、Morrison、Walker 2009 年 6 月的预印本，提出用 Rasmussen 的 s 不变量找反例；成书后 Akbulut 证明一族 Cappell–Shaneson 同伦球面其实是标准的（2009 年 7 月预印本，2010 年发表于 Ann. of Math.）；2023 年 Gukov 等用机器学习排除了许多候选反例。（4）方向相反的声称：Akbulut 2022 年贴出、2024 年 7 月最后修订的 8 页预印本，正文写成定理并给出证明，说猜想成立，arXiv 摘要则称是证明纲要；它与上面两份反证直接矛盾，没有查到发表，也没有查到别人确认。

**来源**

- [OpenAI: Exotic four-spheres detected by Khovanov homology（预印本，2026-12-04）](https://raw.githubusercontent.com/openai/math/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf)（2026）：一手来源：声称猜想不成立。只贴出三周。
  > We disprove the smooth four-dimensional Poincaré conjecture.
- [ExoticFourSphere 仓库说明（Manolescu 等贴出，Alpöge / Anthropic 的 Lean 代码，2026 年 12 月）](https://raw.githubusercontent.com/manolesc/ExoticFourSphere/main/README.md)（2026）：贴出者自己写明尚未读懂论证。
  > We do not claim to understand these documents yet; both were produced using Claude.
- [Sutherland: 两份 Lean 证明的核查文件（2026-12-08 更新）](https://math.mit.edu/~drew/exotic4sphere/)（2026）：第三方：两份独立的形式化，命题就是原猜想的否定。
  > each claim a smooth 4-manifold that is homotopy equivalent to the 4-sphere but not diffeomorphic to it, a counterexample to the smooth 4-dimensional Poincaré conjecture. They share no code.
- [Sutherland（同上）](https://math.mit.edu/~drew/exotic4sphere/)（2026）：形式化证明通过机器检查，只依赖标准公理。
  > an axiom check: every theorem depends only on propext, Classical.choice and Quot.sound;
- [Scientific American（2026-12-10）](https://scientificamerican.com/article/last-big-question-in-topology-solved-by-ai-through-infinite-hordes-of-exotic-spheres)（2026）：新闻报道的说法：单个怪异球面经机器检查确认，无穷族未全面核查。
  > So Poincaré’s conjecture has been independently confirmed to fail there. But as of this writing, the infinite family has not been fully checked.
- [Verjovsky: Conditional consequences of the proposed exotic four-spheres (arXiv:2612.09805)](https://arxiv.org/pdf/2612.09805)（2026）：后续论文以该结果成立为假设。
  > As of December 6, 2026, I am unaware of a published independent verification of that theorem.
- [Sadykov: Exotic diffeomorphisms of arbitrary finite order on homotopy 4-spheres (arXiv:2612.20233)](https://arxiv.org/abs/2612.20233)（2026）：同样写成条件结果。
  > Assuming the skein-theoretic calculation in the recent OpenAI preprint on exotic 4-spheres
- [Wikipedia: Generalized Poincaré conjecture（2026-12-16 版）](https://en.wikipedia.org/wiki/Generalized_Poincar%C3%A9_conjecture)（2026）：通行条目的说法：有反例声称，等待独立核实。
  > claimed a counterexample for the case n=4, pending independent verification.
- [Akbulut: On 4-dimensional smooth Poincare conjecture (arXiv:2209.09968v8)](https://arxiv.org/abs/2209.09968)（2024）：方向相反的声称；arXiv 摘要自称是证明纲要。
  > Here we outline a proof for the 4-dimensional smooth Poincare Conjecture.
- [Akbulut（同上，正文定理 1）](https://arxiv.org/pdf/2209.09968)（2024）：正文把「每个光滑同伦四维球面都微分同胚于标准球面」写成定理并接着给出证明。
  > is diffeomorphic to S 4 . Proof. We know that every such
- [Freedman, Gompf, Morrison, Walker: Man and machine thinking about the smooth 4-dimensional Poincaré conjecture（Quantum Topology 2010）](https://arxiv.org/abs/0906.5177)（2026）：成书前后的基线：候选反例被证明是标准球面，猜想仍开放。读到的是 2026 年 12 月 17 日的 v3，文字与旧版相同，只改了许可和作者名。
  > proved that the family of ``Cappell--Shaneson'' homotopy spheres that we had geared up to study were in fact all standard.
- [Akbulut: Cappell-Shaneson homotopy spheres are standard（2009-07 预印本）](https://arxiv.org/abs/0907.0136)（2009）：成书后不久的进展。
  > We show that an infinite sequence of homotopy 4-spheres constructed by Cappell-Shaneson are all diffeomorphic to S^4.
- [Gukov, Halverson, Manolescu, Ruehle: Searching for ribbons with machine learning (arXiv:2304.09304)](https://arxiv.org/abs/2304.09304)（2023）：2023 年时仍在找反例。
  > using our programs, we rule out many potential counterexamples to the conjecture.

备注：主会话回收时的改动（2026-12-25，看二审之前）：由未解决改为有解决声称，补 `solution`。子代理按「最近几周的预印本不记 claimed」记了未解决，并写明单看证据已到门槛 (b)。那条时间规则只管只有文字稿的声称；有完整形式化并通过机器检查的按门槛 (b) 记有解决声称，同卷 023、048、056、080 都是这样记的，GPT、Gemini 对 048、056 也同判（规程已写明）。这一篇有两份互相独立的形式化，命题就是原猜想的否定，又有第三方重放，比那几篇的证据更强。Akbulut 方向相反的稿件按子代理的判断不够门槛，没有启用「两份相反声称」那条。两份反证之一出自 Claude，与核查者同源，这一篇以别家二审为准。下面是子代理原来的备注，其中「所以记 unsolved」「判档完全取决于时间规则」说的是改动前的判定。
判档完全取决于时间规则。两份反证都是 2026 年 12 月 4 日至 7 日贴出的，离核查日约三周；规程写明「最近几周才贴出的预印本自称解决著名难题的，写进 frontier 和 notes，不记 claimed」，确认方的预印本也只贴出几天到两周，所以记 unsolved，声称留在 frontier。单看证据，它已达到 claimed 的门槛 (b)：两份互相独立的完整形式化通过了第三方机器检查，形式化命题用的是通行定义，就是原猜想的否定。若不受时间规则限制，这一篇应记 claimed（否定解决），整篇只有这一个问题，状态随之变成 claimed。请回收时优先复核这一条，过几周再查一次。利益关系：两份反证之一由 Anthropic 的 Alpöge 用 Claude 写出，核查者也是 Claude；Sutherland 的检查也写明是用 Claude Code 跑的。另一份来自 OpenAI，来源是 OpenAI 自己公开仓库里的手稿和代码，不是期刊论文。我没有自己编译代码，也没有核对任何一份的数学论证；霍瓦诺夫同调手稿只读了摘要和目录。有新闻转述斯坦福的 Qiuyu Ren 对 OpenAI 的 Lean 证明有所评论，只见到检索摘录，没有引用。Freedman 等的预印本 2009 年 6 月 28 日贴出，按「2009 年上半年」算成书时的基线；Akbulut 关于 Cappell–Shaneson 球面的预印本 7 月 1 日贴出，算成书后的进展，但不闭合猜想。原文文献 [3] 是 1997 年的 Kirby 问题表，猜想当时开放。两份方向相反的声称：规程说同一问题有两份方向相反、都未经评审的声称时记 claimed、可信度 low。这里没有启用，理由是 Akbulut 2022/2024 年的稿件我认为不够 claimed 的门槛 (a)：我读了它的定理陈述和一般情形的结尾，一般情形只有一段，以「同样的论证」收尾，特殊情形里还有一步留给读者当练习，决定性的一步近于只写断言（核查者自己的判断，未经人核对）；作者本人 2026 年 12 月参与的两篇论文（arXiv:2612.24357、2612.37055）按关键词没有查到引用它，反而在假设怪异球面存在的前提下推结论。而 12 月的两份反证受时间规则限制。若认为 Akbulut 的稿件够门槛，这一篇按那条规则应记 claimed、可信度 low。这一条我拿不准，请二审定。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/092.json`](../data/status/math/092.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
