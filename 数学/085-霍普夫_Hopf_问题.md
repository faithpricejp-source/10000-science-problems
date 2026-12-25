# 霍普夫 (Hopf) 问题

Hopf Problem

《10000 个科学难题·数学卷》第 85 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文问：把两个球面乘在一起得到的四维空间 S²×S²，能不能赋予一种处处「向内弯」（截面曲率处处为正）的几何。霍普夫猜想不能。2026 年 8 月 Brendle 和 Hung 贴出证明，造出了这样的度量，答案是「能」；此后几个小组用不同方法重新构造，其中一组附了 Lean 形式化验证。原文结尾的推广猜想（任意两个球面的乘积都没有这样的度量）也随之被推翻。这些都还是预印本，所以两条都记「有解决声称」。原文另外提出的大问题——把所有带正截面曲率度量的单连通紧致四维流形分类——仍远未完成，所以整篇按规则记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 霍普夫问题：S²×S² 上的正截面曲率度量 | 有解决声称，待确认 | Brendle 与 Hung（2026-08-19 贴出，8 月 24 日第 2 版只改笔误）构造出这样的度量，答案为肯定，即否定了霍普夫的猜想。同年 11–12 月 Cavenaghi–Georgiev–Sperança、Burago–Qiu、Li–Petersen、Fang–Wu 等各自给出另外的构造或推广；Li–Petersen 称自己的第二种构造可以手工核对，Burago–Qiu 称自己的第二部分可作为对 Brendle–Hung 论证的独立验证，Cavenaghi 等把更强的命题（到第一个因子的投影还是黎曼淹没）做了完整的 Lean 4 形式化。都未见同行评审发表。 |
| 推广的猜想：球面乘积上没有正截面曲率度量 | 有解决声称，待确认 | 作为全称命题，它被 S²×S² 的例子推翻；2026 年 9–12 月的预印本还给出 S²×S³、S³×S³、S⁶×S⁶、S⁶×S⁷、S⁷×S⁷、S¹⁵×S¹⁵ 以及 2≤n≤7 的 Sⁿ×Sⁿ 上的正截面曲率度量。含圆周因子的乘积没有这种度量，这由 Bonnet–Myers 定理早就知道。究竟哪些 (m,n) 可以，仍未定：有人猜只有少数几对，有人猜 m、n 都不小于 2 就行；前一种猜想已被 S⁴×S⁴、S⁵×S⁵ 的例子推翻，S²×S⁴ 等情形没有查到结果。都是预印本。 |
| 正截面曲率单连通紧致四维流形的分类 | 未解决 | 成书时已知的例子只有四维球面和复投影平面；2026 年的预印本加上了 S²×S²。带连续对称（非平凡 Killing 场）的情形，1989 年 Hsiang–Kleiner 已证明只有四维球面和复投影平面（同胚意义下）。没有对称假设时，连非平凡的 S² 丛 CP²#(−CP²) 上有没有这样的度量都没有查到答案：2026 年 12 月的预印本只证明投影到标准圆球面为黎曼淹没时不可能，底球面不是标准圆球面的情形作者列为待定。 |

**目前进展到哪一步**：（1）霍普夫问题：Brendle–Hung 从 S²×S² 的乘积度量出发，先做 Cheeger 形变，得到非负曲率度量，再做三阶扰动，使曲率处处为正；部分计算借助 Mathematica。已有的确认：至少四个别的小组给出另外的构造，丘成桐等人的论文说它解决了微分几何中长期悬而未决的问题，更强命题有不依赖额外公理的 Lean 形式化。还缺：同行评审发表，或评审论文、综述把它当作定理引用；出现其中之一就应把前两条改记已解决。（2）球面乘积：正例已扩展到多对维数，哪些维数对可以仍是开放问题。S³×S³ 等例子还否定了霍普夫另一个猜想（正曲率偶数维闭流形的欧拉数为正），但那不是本文问的。（3）分类：单连通正曲率四维流形已知的例子由两个变成三个，完整分类没有做成。

**来源**

- [Brendle, Hung: A metric on S²×S² with positive sectional curvature (arXiv:2608.19068v2)](https://arxiv.org/abs/2608.19068)（2026）：一手来源：构造出 S²×S² 上的正截面曲率度量，以及所用方法。
  > We then consider a suitable third order perturbation of this Cheeger-Müter metric and show that the perturbed metrics have positive sectional curvature.
- [Brendle, Hung（同上，正文）](https://arxiv.org/pdf/2608.19068)（2026）：主定理 1.1 的原文。
  > There exists a metric on S 2 × S 2 with positive sectional curvature.
- [Brendle, Hung（同上，引言）](https://arxiv.org/pdf/2608.19068)（2026）：分类问题的基线：带连续对称的情形由 Hsiang–Kleiner 1989 年解决。
  > They showed that an orientable four- manifold with positive sectional curvature that admits a non-trivial Killing vector field must be homeomorphic to S 4 or CP2 .
- [Fang, Wu: Positively curved metrics on S²×S² via 2nd variation (arXiv:2612.15031)](https://arxiv.org/abs/2612.15031)（2026）：另一小组用二阶变分给出不同的证明。
  > We give a second-variational proof that $S^2\times S^2$ admits a metric of positive sectional curvature, a result first announced by Brendle and Hung in answer to the well-known Hopf problem.
- [Li, Petersen: Positive sectional curvature on S²×S² with a prescribed submersion (arXiv:2612.08424)](https://arxiv.org/abs/2612.08424)（2026）：第三方的独立构造，结论更强。
  > We construct positively curved metrics on $S^{2}\times S^{2}$ for which the first projection is a Riemannian submersion.
- [Burago, Qiu: Rigidity and positive curvature near product metrics on S²×S² (arXiv:2612.00394)](https://arxiv.org/pdf/2612.00394)（2026）：第三方称其第二部分可作为独立验证；该部分还证明标准圆球面乘积度量的任意 C∞ 邻域里都有正曲率度量。
  > this part can serve as an independent verification of the Brendle—Hung argument.
- [Cavenaghi, Georgiev, Sperança: Positively curved submersion metrics on S²×S² through Cheeger deformations (arXiv:2612.00352)](https://arxiv.org/pdf/2612.00352)（2026）：更强命题的完整 Lean 4 形式化。
  > The formalization makes no use of axioms beyond the standard foundations of Lean (propositional extensionality, the axiom of choice and quotient soundness).
- [Wang, Yau, Zheng: On compact Hermitian surfaces with positive Strominger–Bismut sectional curvature (arXiv:2609.14363)](https://arxiv.org/pdf/2609.14363)（2026）：原文文献 [1] 问题集的作者丘成桐参与的论文，把它当作已解决（预印本，校样附记）。
  > established the existence of a Riemannian metric with positive sectional curvature on S 2 × S 2 , settling a long-lasting open problem in differential geometry.
- [Li, Petersen: Positive sectional curvature on products of spheres with Riemannian submersions onto both factors (arXiv:2612.08416)](https://arxiv.org/abs/2612.08416)（2026）：推广猜想的更多反例。
  > For $2\le n\le7$ we construct metrics of positive sectional curvature on $S^n\times S^n$ for which factor interchange is an isometry and both projections are Riemannian submersions onto the same nearly round sphere.
- [Liu, Xu: Positive sectional curvature on S⁶×S⁷ (arXiv:2612.20058)](https://arxiv.org/pdf/2612.20058)（2026）：哪些球面乘积可以仍是开放问题；文中列出已有例子和两个互相对立的猜想。
  > For which positive integers a ≤ b does the standard smooth product S a × S b admit a metric of strictly positive sectional curvature?
- [Cavenaghi, Georgiev, Li, Petersen, Sperança (arXiv:2612.27702)](https://arxiv.org/pdf/2612.27702)（2026）：四维情形连下一个最简单的流形（非平凡 S² 丛）也没有定论，说明分类没有完成。
  > It remains to decide whether the nontrivial bundle admits a positively curved submersion metric over a nonround sphere.

备注：前两条记 claimed：(a) 具名作者的完整证明，(b) 更强命题有完整的形式化，(c) 别的学者在自己的论文里重证或沿用，三条门槛都占；不记 solved，是因为到核查日没有查到期刊发表或接收，复述和沿用的也全是预印本。其中 Wang–Yau–Zheng 一文的那句话写在「校样附记」（Added in proof）里，提示它可能已被期刊接收，但 arXiv 页面没有期刊信息，Crossref 也没有检索到发表记录；丘成桐 2026 年 9 月的《Commentary on Problem Section》只见到别人引用，没有找到可读的文本。两者若有一个证实写明此题已解决，前两条就应改记已解决，整篇变部分解决。Brendle–Hung 贴出已四个月，不属于「最近几周的预印本」；11 月 30 日以后的几份是几周内的新稿，只作旁证，单独不足以当确认。若按「领域内已普遍接受」判，前两条应为已解决，整篇变成部分解决。分类一条记 unsolved 而不是 open_direction，因为它有明确对象和完成判据（列全清单）；若改记 open_direction，整篇按规则仍是 unsolved。「分类未完成」由各稿现状推出，没有找到一篇专门写明「分类仍开放」的近年综述。
原文说「Bourguignon 等证明，在乘积度量的一个邻域内没有正截面曲率的度量」：对标准圆球面的乘积度量，Burago–Qiu 的预印本得到相反结论（任意 C∞ 邻域里都有正曲率度量），并说 Bourguignon 等排除的是解析形变，对没有 Killing 场的因子才有邻域刚性。这是背景陈述，没有单列。
原文只问 S²×S²，「霍普夫猜想」另有一个关于欧拉数符号的，不要混淆。利益关系：Brendle–Hung 没有声明使用 AI；Cavenaghi 等声明用 Gemini 和 Claude Code 协助计算、形式化和校对，Burago–Qiu 声明用 Claude 和 Astra 协助计算，核查者也是 Claude。形式化代码没有自己编译。Pansu 主页的问题集 PDF 直连超时，经 web.archive.org 读到，其中没有本题。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/085.json`](../data/status/math/085.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
