# Virtual Haken 猜想

Virtual Haken Conjecture

《10000 个科学难题·数学卷》第 97 篇。原文不在本仓库，下面是核查记录。

> **现状**：已解决（核查日期 2026-12-25，把握 high）

三维空间形状（3-流形）里有一类叫 Haken 流形，内部含有一张「压不扁」的曲面，沿它切开就能把流形逐步拆简单，所以研究得很透。原文问：是不是每个基本群无限、不可约的紧致可定向 3-流形，即使自己不是 Haken 流形，展开若干层（取有限覆盖）之后就变成 Haken 流形？答案是肯定的。Ian Agol 2012 年 3 月宣布、4 月贴出证明，2013 年发表于 Documenta Mathematica；此后的综述和研究论文都把它当作定理使用。

**解决方法**：由几何化定理，问题只剩闭双曲 3-流形。Kahn–Markovic 在其中找到大量浸入的曲面子群，Bergeron–Wise 据此让基本群自由且余紧地作用在一个 CAT(0) 方体复形上；Agol 证明这样的双曲群都「虚拟特殊」（Wise 的猜想），即取有限指数子群后可以把浸入的曲面提升成嵌入的，于是有限覆盖里出现不可压缩曲面。

- 结果：肯定解决：每个闭的非球面（即不可约、基本群无限）3-流形都有一个有限覆盖是 Haken 流形。双曲情形还得到更强的结论：有有限覆盖是圆周上的曲面丛。
- 作者与年份：Ian Agol（附录与 Daniel Groves、Jason Manning 合写）；关键步骤依赖 Perelman、Kahn–Markovic、Bergeron–Wise、Haglund–Wise 与 Wise 的工作，2013

**目前进展到哪一步**：猜想本身已闭合。后续进展：Agol 的定理（余紧作用在方体复形上的双曲群虚拟特殊）被 Groves 与 Manning 2020 年推广到一类相对双曲群；Charitos 2025 年 10 月的预印本声称给出不经过方体复形的直接证明，未见评审发表，不影响本题的结论。

**来源**

- [Agol: The virtual Haken conjecture (with an appendix by Agol, Groves and Manning), Doc. Math. 18 (2013), 1045–1087](https://ems.press/journals/dm/articles/8965353)（2013）：一手来源，已正式发表：闭双曲 3-流形有有限层的 Haken 覆盖。
  > A consequence is that closed hyperbolic 3-manifolds have finite-sheeted Haken covers, which resolves the virtual Haken question of Waldhausen and Thurston's virtual fibering question.
- [Agol（同上，arXiv:1204.2810v1，2012-04-12）](https://arxiv.org/pdf/1204.2810)（2012）：非双曲的闭流形由几何化定理归约掉，所以双曲情形的证明给出整个猜想（文中定理 9.1）。
  > From the geometrization theorem [39, 38, 35], it is well- known that the virtual Haken conjecture reduces to the case that M is a closed hyperbolic 3-manifold.
- [Bestvina: Geometric group theory and 3-manifolds hand in hand: the fulfillment of Thurston's vision, Bull. Amer. Math. Soc. 51 (2014), 53–70](https://www.ams.org/bull/2014-51-01/S0273-0979-2013-01434-4/)（2014）：作者以外的领域学者在评审刊物的综述里把它当作已解决。
  > Ian Agol completed Wise’s program and, as a result, essentially all problems on Thurston’s list are now solved. In these notes I will outline a proof that closed hyperbolic 3-manifolds are virtually Haken.
- [Groves, Manning: Specializing cubulated relatively hyperbolic groups (arXiv:2008.13677)](https://arxiv.org/abs/2008.13677)（2020）：后续工作把它当作既成定理并加以推广（两位作者也是 Agol 论文附录的合作者）。
  > Agol proved the Virtual Haken and Virtual Fibering Conjectures by confirming a conjecture of Wise: Every cubulated hyperbolic group is virtually special.
- [Einstein: Hierarchies for Relatively Hyperbolic Virtually Special Groups (Algebr. Geom. Topol. 25 (2025), 4437–4497; arXiv:1903.12284v3)](https://arxiv.org/abs/1903.12284)（2024）：与 Agol 论文无关的作者在评审刊物的论文里把它当作已证明。
  > played an essential role in Agol's proof of the Virtual Haken Conjecture.
- [Aschenbrenner, Friedl, Wilton: 3-manifold groups (arXiv:1205.0202v3)](https://arxiv.org/pdf/1205.0202)（2013）：带边界的情形不需要新定理：有非平凡边界的不可约流形第一 Betti 数为正，早已知道成立。
  > we showed that every irreducible, compact 3-manifold N satisfying vb1 (N; Z) ≥ 1 is virtually Haken.
- [Charitos: A new proof of the virtual Haken conjecture (arXiv:2510.00617v2)](https://arxiv.org/pdf/2510.00617)（2025）：2025 年的文献仍以 Agol 的证明为定论，并声称另一条直接证明。
  > Following Perelman’s proof of Thurston’s geometrization conjecture, the virtually Haken conjecture remained unresolved only for hyperbolic 3-manifolds. Agol subsequently established the conjecture, building on methods developed by Wise.

备注：全文只有一个未决命题，「只取得少数零星的结果」与「如果 Virtual Haken 猜想成立」两句说的都是它，没有并掉别的问题；「对于非 Haken 流形, 人们了解的则相对少得多」是背景，不单列。最容易被反对的一点：Agol 的定理 9.1 写的是闭流形，原文写的是紧致流形。带边界的情形是成书前就有的初等事实（边界不全是球面时第一 Betti 数为正，流形本身就是 Haken 流形；不可约且有球面边界的只有实心球，基本群平凡，不在猜想范围内），这一步的推理是核查者补的，综述 1205.0202 的 (G.16) 给出其中「第一 Betti 数为正则虚拟 Haken」一半。成书时的基线：Agol 引言列出的先前结果都只覆盖特定类别（Snappea 目录里的流形、若干手术填充、某些算术流形），没有查到 2009 年 5 月之前的完整证明。维基百科条目写明 2012 年 3 月 12 日宣布。Charitos 的新证明没有核对。SIAM 2026 年综述（Kielak）的页面直连返回 403，没有引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/097.json`](../data/status/math/097.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
