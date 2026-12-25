# Tate 猜想

Tate Conjecture

《10000 个科学难题·数学卷》第 72 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

多项式方程组定义的图形（代数簇）里有许多更小的图形，每个小图形都在一个叫上同调群的线性空间里留下一个「影子」。这些影子在方程系数域的对称群（伽罗瓦群）作用下不动。Tate 猜想说反过来也对：凡是不动的元素，都由小图形的影子组合而成。一般情形至今没有证明。成书后，K3 曲面的情形全部成了定理，四维阿贝尔簇、有限域上全部阿贝尔簇也有了证明或声称。2026 年 12 月 19 日 OpenAI 又贴出预印本，声称在正特征下证明了余维数 1（除子）的情形，才几天，还没有评审。余维数更高的情形、特征 0 的一般除子情形都还开放。

**目前进展到哪一步**：（1）K3 曲面：成书前已知特征 0，以及特征至少为 5 的有限域上「有限高度」的情形；成书后 Maulik 和 Charles 处理了特征至少为 5 的超奇异情形，Madapusi Pera 证明了全部奇特征，Kim 与 Madapusi Pera 处理特征 2（附录后来有勘误）。文献现在把它当定理引用。（2）阿贝尔簇的高余维情形：Markman 证明四维阿贝尔簇的 Hodge 猜想之后，Broe 和 Jiang 2026 年 11 月的预印本声称补完了有限生成域上四维阿贝尔簇的全部情形。（3）有限域上的全部阿贝尔簇：Milne 1999 年证明，只要复数域上带复乘的阿贝尔簇满足 Hodge 猜想，这一情形就成立；2026 年 10 月 6 日 OpenAI 的稿件声称证明了这个前提并附 Lean 形式化，Milne 在 12 月的文章里已把有限域上的结论写成定理。从前提到 Tate 猜想的那一步不在形式化范围内。（4）除子：2026 年 12 月 19 日 OpenAI 的预印本声称，对正特征有限生成域上的任意光滑真簇，余维数 1 的 Tate 猜想成立，并由此推出函数域上阿贝尔簇的完整 BSD 公式；形式化只覆盖有限域上维数不超过 2 的情形。它要等专家核对。（5）2026 年 11 月 20 日 Yunhao Sun 的预印本声称证明了正特征下的整个猜想，五天后作者撤回。（6）仍然没有的：一般簇上余维数大于 1 的情形，以及特征 0 时一般簇的除子情形。

**来源**

- [Payne: On the Hodge and Tate conjectures for moduli spaces of curves (arXiv:2605.20453v2，2026-11-03)](https://arxiv.org/pdf/2605.20453)（2026）：2026 年 11 月的综述：Hodge 猜想和 Tate 猜想一般情形都远未解决。
  > These conjectures are wide open in general, and known in only a few special cases.
- [Milne: On the Hodge, Tate, and standard conjectures for abelian varieties (arXiv:2612.32557v1，2026-12-19)](https://arxiv.org/pdf/2612.32557)（2026）：Milne 把有限域上阿贝尔簇的情形写成定理（前提是 OpenAI 的 CM 阿贝尔簇 Hodge 猜想稿件）。
  > The full Tate conjecture holds for all abelian varieties over finite fields.
- [Milne（同上）](https://arxiv.org/pdf/2612.32557)（2026）：有限域上的曲面也只有很少几类已知（此文没有提到同日贴出的除子稿件）。
  > By contrast, the Tate conjecture is known for very few surfaces over finite fields
- [OpenAI: The Tate conjecture for divisors in positive characteristic（预印本，2026-12-19）](https://raw.githubusercontent.com/openai/math/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf)（2026）：一手来源：声称证明正特征下除子的情形。只有余维数 1，不是整个猜想。
  > We prove the Tate conjecture for divisors on smooth proper varieties over finitely
- [OpenAI 仓库：386 族的形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/386.md)（2026）：形式化只覆盖有限域上维数不超过 2 的除子情形。
  > For smooth projective schemes of dimension at most two over a finite field, the divisor cycle map has image equal to the geometric Frobenius invariants in degree-two étale cohomology with Tate twist one.
- [OpenAI 仓库：032 族的形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/032.md)（2026）：有限域上阿贝尔簇的 Tate 猜想不在形式化范围内。
  > The paper's consequences for the Tate conjecture over finite fields and the Hodge standard conjecture in arbitrary characteristic are outside this selected statement.
- [Broe, Jiang: The Tate conjecture for abelian fourfolds (arXiv:2611.30237)](https://arxiv.org/abs/2611.30237)（2026）：四维阿贝尔簇情形的预印本。
  > this establishes the Tate conjecture for abelian fourfolds over finitely generated fields.
- [Madapusi Pera: The Tate conjecture for K3 surfaces in odd characteristic（Invent. Math. 2014，DOI 10.1007/s00222-014-0557-5；引文取自 arXiv 版）](https://arxiv.org/pdf/1301.6326)（2013）：特征不为 2 的有限生成域上，K3 曲面的 Tate 猜想成立。
  > Let X be a K3 surface over a finitely generated field k of characteristic not equal to 2. Then the Tate conjecture holds for X.
- [Charles: The Tate conjecture for K3 surfaces over finite fields（Invent. Math.，DOI 10.1007/s00222-012-0443-y；引文取自 arXiv 摘要）](https://arxiv.org/abs/1206.4002)（2012）：成书后特征大于 3 的有限域情形。
  > This implies Tate's conjecture for K3 surfaces over finite fields of characteristic p>3.
- [Kim, Madapusi Pera: 2-adic integral canonical models and the Tate conjecture in characteristic 2（Forum Math. Sigma 2016，DOI 10.1017/fms.2016.23；引文取自 arXiv 摘要）](https://arxiv.org/abs/1512.02540)（2015）：特征 2 的情形。
  > We apply this to prove the Tate conjecture for K3 surfaces in characteristic 2.
- [Fu, Moonen: The Tate Conjecture for even dimensional Gushel–Mukai varieties in characteristic p ≥ 5（J. Algebraic Geom. 2024，DOI 10.1090/jag/836；引文取自 arXiv 版）](https://arxiv.org/pdf/2207.01122)（2022）：别的作者把 K3 曲面的情形当作既成定理引用。
  > Recall that the Tate Conjecture for K3 surfaces over finite fields is now known in all cases
- [Sun: The Tate Conjecture in Positive Characteristic (arXiv:2611.28178v2，已撤回)](https://arxiv.org/abs/2611.28178v2)（2026）：对正特征整个猜想的证明声称已由作者撤回。
  > This paper has been withdrawn by Yunhao Sun

备注：主会话回收时补记（2026-12-25）：原文没有点名 K3 曲面，全文只讲了猜想本身和阿贝尔簇同态的推论（成书前已证），所以 K3 情形不单列，与 068 对二次流形情形的处理一致。
原文没有「尚未证明」这样的明说句子，posed 抄的是陈述猜想的那一句。原文的阿贝尔簇同态推论在成书前就由 Faltings 和 Zarhin 证明，原文自己也这样写，不立子问题。判档的取舍：K3 曲面的情形在成书后成了定理，而且文献里有自己的名字，按「有自己名字的情形可以单列」可记一条 solved，整篇就成了部分解决；但规程同时写明「对某一类对象成立」的结果不单列，文献也仍说一般情形 wide open，所以放进 frontier，整篇记 unsolved。二审若认为 K3 应单列，整篇改为 partially_solved。来源性质：032 和 386 两族都是 OpenAI 自己公布的预印本，AI 完成，没有期刊评审。除子稿件到核查时只有 6 天，按「最近几周的预印本不记 claimed」只写进 frontier；它即使成立也只是余维数 1、正特征，不会闭合整个猜想。有限域上阿贝尔簇的结论由 Milne（条件定理的作者）在 12 月 19 日的预印本里写成定理，他提到 van Hoften 和 Sempliner 2026 年另有文稿讲那个前提，那份文稿没有读。Milne 1999 年的原论文没有读，转述自他 2026 年的文章。Markman 的四维 Hodge 猜想结果转述自 Broe–Jiang。K3 特征 2 情形的勘误（Forum Math. Sigma 2020）只核到有这篇，正文没有读；OpenAI 除子稿件说 Ito、Ito、Koshikawa 的论文（Forum Math. Sigma 2021）修补了其中一个命题。Totaro 2017 年的综述没有取到。Sun 的 arXiv:2611.28178（2026-11-20）声称证明整个正特征情形，11 月 25 日作者自己撤回，注明引理 3.10 有问题，所以不算声称；Hexagon 上有稿件（2611.01107）的文献表列着它的 v1，用到那类稿件时要当心。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/072.json`](../data/status/math/072.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
