# 韦斯 (Weiss) 有限局部本原图猜想

Weiss's Finite Locally Primitive Graphs Conjecture

《10000 个科学难题·数学卷》第 191 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

一个图的「对称」是把顶点重新排列而不改变连线的方式。假设图的每个顶点在对称下地位都一样，并且固定一个顶点之后，剩下的对称在它的邻点上的作用不能再拆分（叫局部本原）。Weiss 1978 年猜想：这时固定一个顶点的对称的个数，只受每个顶点的邻点数 d 控制，不会随着图变大而无限增多。成书后，按局部作用的类型又证明了好几类：2015 年 Spiga 完成仿射型，2022 年 Trofimov 的论文称，除几乎单型和由它造出的乘积作用型之外，其余类型都可以确认。这两类剩余情形没有查到证明，猜想整体仍未解决。

**目前进展到哪一步**：按 O'Nan–Scott 定理，有限本原群分为仿射、几乎单、对角、乘积作用、扭圈积等类型，猜想可以按局部作用的类型逐类证明。（1）成书前：局部作用 2-传递的情形（原文所说的 2-弧传递图）由 Gardiner、Weiss、Trofimov 等人完成；Conder、李才恒、Praeger 2000 年把有限非二部图的情形归约到自同构群含几乎单的局部本原子群的情形。（2）成书后：Spiga 2015 年贴出、2016 年发表的论文补完仿射型；他 2011 年的论文处理了扭圈积型；Praeger、Spiga、Verret（2012 年发表）给出向非交换单群的归约；Praeger、Pyber、Spiga、Szabó（2012 年发表）的论文处理自同构群的合成因子秩有界的情形；Trofimov 2022 年的论文说，用统一的群论方法加上已有结果，可以对几乎单型和（由几乎单群造出的）乘积作用型以外的所有本原局部作用确认猜想。（3）还剩：局部作用为几乎单型和相应乘积作用型的一般情形。（4）推广：Potočnik、Spiga、Verret 2011 年提出更强的猜想，把「本原」放宽为「半本原」，并证明了半本原是必要的；2026 年发表的论文仍把它当作猜想引用。没有查到 2023–2026 年有人宣布解决或推翻 Weiss 猜想。

**来源**

- [Trofimov: On the Weiss conjecture. I（Trudy Inst. Mat. Mekh. UrO RAN 28(1), 2022, 247–256，期刊文章页）](https://journal.imm.uran.ru/node/1023)（2022）：现状：除几乎单型和相应的乘积作用型之外都可确认，说明这两类仍未解决。
  > it makes possible to use certain previous results to confirm the Weiss conjecture for all primitive groups $G_x^{\Gamma(x)}$ different from groups of AS type and from groups of PA type (constructed on the basis of groups of AS type).
- [Barbieri, Spiga: On the number of generators of groups acting arc-transitively on graphs (arXiv:2405.13603；Australas. J. Combin. 2024)](https://arxiv.org/pdf/2405.13603)（2024）：2024 年仍作为猜想引用。
  > the famous Weiss Conjecture (posed in [8]) states that primitive groups are graph-restrictive.
- [Barbieri, Lekše, Potočnik 等: Separating subsets from their images（Forum of Mathematics, Sigma 2026）](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B799E374B3F5C9EFC37CE139D7EF4BDB/S2050509426102588a.pdf/div-class-title-separating-subsets-from-their-images-div.pdf)（2026）：2026 年发表的论文：更强的半本原版本仍是猜想；同页只把 2-弧传递图的情形说成已解决。
  > it is conjectured that any semiprimitive permutation group is graph-restrictive.
- [Spiga: An application of the Local C(G,T) Theorem to a conjecture of Weiss (arXiv:1509.04862；Bull. London Math. Soc. 2016)](https://arxiv.org/abs/1509.04862)（2015）：仿射型（局部作用含交换正则子群）得证。
  > As an application of the Local $C(G,T)$ Theorem, we prove this conjecture when
- [Spiga (arXiv:1509.04862，正文)](https://arxiv.org/pdf/1509.04862)（2015）：2015 年时整体仍开放。
  > Weiss Conjecture is still open and only partial results are known
- [Praeger, Pyber, Spiga, Szabó: Graphs with automorphism groups admitting composition factors of bounded rank（Proc. Amer. Math. Soc. 2012，读的是 Crossref 摘要）](https://doi.org/10.1090/s0002-9939-2011-11100-6)（2011）：成书后的部分结果：没有大交错群截段的情形。
  > of Richard Weiss in the case of groups with composition factors of bounded rank.
- [Potočnik, Spiga, Verret: On graph-restrictive permutation groups (arXiv:1101.5186；J. Combin. Theory Ser. B 2012)](https://arxiv.org/abs/1101.5186)（2011）：成书后提出的推广。
  > We propose a very strong generalisation of this conjecture: a group is graph-restrictive if and only if it is semiprimitive.
- [Potočnik, Spiga, Verret (arXiv:1101.5186，正文)](https://arxiv.org/pdf/1101.5186)（2011）：成书后不久仍开放；同文说度数为 9 的一个本原群也还没有证出。
  > Despite considerable effort by many authors, the Weiss Conjecture is still open.
- [Praeger, Spiga, Verret: Bounding the size of a vertex-stabiliser in a finite vertex-transitive graph (arXiv:1102.1543)](https://arxiv.org/abs/1102.1543)（2011）：成书后的归约结果。
  > we obtain a genuine reduction to the case where $G$ is a nonabelian simple group.
- [Conder, Li, Praeger: On the Weiss conjecture for finite locally primitive graphs（Proc. Edinburgh Math. Soc. 2000）](https://doi.org/10.1017/s0013091500020745)（2000）：成书前的归约，即原文提到的 Conder 等人的结果。
  > provided that it is true in the case in which Aut Γ contains a locally primitive subgroup that is almost simple.

备注：没有拆子问题：原文只有一句未决（完全解决还很遥远），讲的是整个猜想。仿射型在文献里有自己的名字，也被称作 Weiss 猜想的一个重要情形，成书后才补完（Weiss 1979 年已做了大部分，剩下特征 2、3），但它只是「局部作用属于某一类群」的结果，原文未点名，按 068 的先例没有单列，取严的一档记 unsolved；若把它当作有名字的情形，整篇会变成 partially_solved。Trofimov 2022 年只读到期刊页的摘要，说的是「可以用以前的结果确认」，正文没有读；若这一表述成立，它同样是「若干类对象」的结果，不改档。没有查到标题为第二部分的后续论文。合成因子秩有界的一篇只读到摘要；扭圈积型的一篇没有读，依据是 Spiga 2015 年论文的引言和文献表。最近明说仍开放（still open）的原话是 2011 年和 2015 年的；2022 年以后的来源是把它当猜想陈述，或列出剩下的情形，所以 confidence 记 medium。原文说「度数是素数或不超过 20 时猜想成立」，Potočnik–Spiga–Verret 2011 年的论文则说不知道度数 9 的本原群 Sym(3) wr Sym(2) 是否满足；这个群是仿射型，后来由 Spiga 2015 年的定理覆盖。两种说法不一致，没有进一步核对 1995 年的原论文，不影响判档。原文写的是整个自同构群，文献中多对任意点传递、局部本原的子群 G 陈述，两种写法都开放。没有读到的来源：Vertex-quasiprimitive locally primitive graphs（https://link.springer.com/article/10.1007/s10801-021-01094-y）和 Vertex-transitive graphs with local action the symmetric group on ordered pairs（https://degruyterbrill.com/document/doi/10.1515/jgth-2022-0047/html），直连被拦、阅读接口额度用完，没读到；前者的检索摘录称猜想未解决（unsettled），没有当证据引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/191.json`](../data/status/math/191.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
