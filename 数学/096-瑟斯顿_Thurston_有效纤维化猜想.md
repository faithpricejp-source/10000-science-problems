# 瑟斯顿 (Thurston) 有效纤维化猜想

The Virtual Fibration Conjecture of Thurston

《10000 个科学难题·数学卷》第 96 篇。原文不在本仓库，下面是核查记录。

> **现状**：已解决（核查日期 2026-12-25，把握 high）

原文问：每个带负曲率几何（双曲几何）的封闭三维空间，是不是都能“展开”有限多层，变成由一张曲面沿圆周转一圈粘成的空间。这是 Thurston 1982 年提出的问题，成书时没有解决。2012 年 Agol 在 Wise 等人工作的基础上证明答案是肯定的，论文 2013 年正式发表，此后被三维拓扑和几何群论当作定理使用。

**解决方法**：Kahn 与 Markovic 证明闭双曲三维流形里有大量浸入的曲面；Bergeron 与 Wise 据此让基本群自由、余紧地作用在一个非正曲率的立方复形上；Agol 证明这样的双曲群有有限指数子群是“特殊”的（能放进直角 Artin 群）；这种群满足 Agol 2007 年给出的判据，于是流形有有限覆盖纤维化到圆周上。

- 结果：肯定解决：每个闭双曲三维流形都有有限层覆盖是圆周上的曲面丛；同时证明每个闭的非球面三维流形都有有限层 Haken 覆盖（虚 Haken 猜想）。
- 作者与年份：Ian Agol（附录与 Daniel Groves、Jason Manning 合作），依赖 Daniel Wise、Frédéric Haglund、Jeremy Kahn、Vladimir Markovic、Nicolas Bergeron 等人的结果，2013

**目前进展到哪一步**：原问题已闭合。范围更广的结果：有限体积而非紧的双曲三维流形由 Wise 证明，Groves 与 Manning 后来又给出新证明；不是图流形的不可约三维流形（边界为空或环面）也都虚纤维化（Agol、Przytycki–Wise、Wise）。接下来的自然问题在高维：奇数维的有限体积双曲流形是不是也都虚纤维化。

**来源**

- [Agol: The virtual Haken conjecture（附录 Agol, Groves, Manning），Documenta Math. 18 (2013), 1045–1087](https://ems.press/content/serial-article-files/26202)（2013）：一手来源，正式发表：定理 9.2 就是原文的猜想。
  > (Virtual fibering conjecture, Question 18 [48]). Let M be a closed hyperbolic 3-manifold. Then there is a finite-sheeted cover
- [Agol, Groves, Manning: The virtual Haken conjecture (arXiv:1204.2810)](https://arxiv.org/abs/1204.2810)（2012）：摘要写明解决了 Thurston 的问题。
  > which resolves the virtual Haken question of Waldhausen and Thurston's virtual fibering question.
- [Friedl, Kitayama: The virtual fibering theorem for 3-manifolds (arXiv:1210.4799v3，2013-11-25)](https://arxiv.org/pdf/1210.4799)（2013）：作者以外的学者把它当作定理。
  > resolves not only Thurston’s Virtual Fibering Conjecture but also has a long list of other consequences.
- [Einstein: Hierarchies for Relatively Hyperbolic Virtually Special Groups（Algebr. Geom. Topol. 25 (2025), 4437–4497）](https://arxiv.org/abs/1903.12284)（2019）：经评审的后续论文把 Agol 对虚 Haken 猜想的证明当作既成结果引用（说的是同一篇论文的另一条定理，不是直接说纤维化）。
  > played an essential role in Agol's proof of the Virtual Haken Conjecture.
- [Groves, Manning: Specializing cubulated relatively hyperbolic groups (arXiv:2008.13677)](https://arxiv.org/abs/2008.13677)（2020）：说明证明的关键一步。两位作者写过原论文的附录，不算完全独立。
  > Agol proved the Virtual Haken and Virtual Fibering Conjectures by confirming a conjecture of Wise: Every cubulated hyperbolic group is virtually special.
- [Koberda: Right-angled Artin groups of large girth and finite volume hyperbolic 3-manifold groups (arXiv:2607.01652)](https://arxiv.org/pdf/2607.01652)（2026）：2026 年的论文仍把它当作已解决并直接使用。
  > modulo the resolution of the Virtual Fibering Conjecture and a splitting theorem due to Belegradek.
- [Groves, Manning: Quasiconvexity and Dehn filling (arXiv:1708.07968)](https://arxiv.org/abs/1708.07968)（2017）：非紧情形。
  > we provide a new proof of the virtual fibering of non-compact finite-volume hyperbolic 3-manifolds, a result first proved by Wise.
- [Agol: Criteria for virtual fibering (arXiv:0707.4522；J. Topology 1 (2008))](https://arxiv.org/abs/0707.4522)（2007）：成书前的基线：只有条件性的判据和特殊类。
  > We prove that an irreducible 3-manifold whose fundamental group satisfies a certain group-theoretic property called RFRS is virtually fibered.
- [Kahn, Markovic: Immersing almost geodesic surfaces in a closed hyperbolic three manifold (arXiv:0910.5501；Ann. of Math. 175 (2012))](https://arxiv.org/abs/0910.5501)（2009）：成书后（2009 年 10 月）的关键一步。
  > Let M be a closed hyperbolic three manifold. We construct closed surfaces which map by immersions into M
- [Friedl, Kitayama（同上）](https://arxiv.org/pdf/1210.4799)（2013）：推广到不是图流形的不可约三维流形。
  > which is not a graph manifold,
then N is virtually fibered.
- [Improved algebraic fibrations of high-dimensional hyperbolic groups (arXiv:2606.05091)](https://arxiv.org/pdf/2606.05091)（2026）：现在的问题转向高维；同一段把 Agol 的三维结果当作已证明。
  > the next natural question is whether all odd dimensional, finite volume hyperbolic manifolds virtually fibre.

备注：原文只有一个命题，没有逐字写“尚未证明”；posed 抄的是猜想本身，题名和正文都称它为猜想，正文只给出计算机实验的证据。原文另一处提到的虚 Haken 猜想是引出证据用的，没有单列；它也由同一篇论文解决，因为圆周上的曲面丛（纤维不是球面）本身就是 Haken 流形，纤维化更强。译名“有效”对应英文 virtual（“虚”，指取有限覆盖之后）。
成书时的基线：Agol 2007 年的判据和一些特殊类（算术型、反射轨形等）在成书前；Wise 关于 Haken 情形的公告是 2009 年 8 月 25 日（据维基百科），Kahn–Markovic 是 2009 年 10 月，Agol 的证明 2012 年 4 月贴出，都在成书之后。
最容易被反对的一点：证明依赖 Wise 的长篇手稿（拟凸层级定理），那份手稿当时没有期刊评审；Agol 的论文本身经期刊评审发表，领域内一直当作定理使用，所以不降档。另有 Charitos 2025 年的预印本（arXiv:2510.00617）声称给出虚 Haken 猜想的新证明，没有核对，不影响判定。
Documenta 刊文从 ems.press 的文件地址读取。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/096.json`](../data/status/math/096.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
