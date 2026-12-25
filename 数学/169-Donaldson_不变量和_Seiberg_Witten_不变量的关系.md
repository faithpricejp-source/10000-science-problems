# Donaldson 不变量和 Seiberg-Witten 不变量的关系

The Relation Between The Donaldson Invariant and Seiberg-Witten Invariant

《10000 个科学难题·数学卷》第 169 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

同一个四维空间上，数学家先后造出两套用来分辨光滑结构的数：先有的 Donaldson 不变量很难算，后来的 Seiberg-Witten 不变量容易算得多。物理学家认为两套数其实等价，Witten 1994 年还写出了用后者算前者的明确公式（Witten 猜想），问题是数学上能不能证明。成书后不久，Göttsche、Nakajima、Yoshioka（2010 年预印、2011 年发表）对复射影曲面（由多项式方程定义的那一类四维流形）严格证明了这个公式。对一般的光滑四维流形，Feehan 与 Leness 的论文已经在评审刊物发表，但证明依赖一条至今没有证出的技术假设，所以一般情形仍未解决，整篇记「部分解决」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Donaldson 不变量与 Seiberg-Witten 不变量的等价（Witten 猜想） | 部分解决 | 有自己名字的情形「代数曲面的 Witten 猜想」（X 为 b₁=0、p_g>0 的复射影曲面；原文未点名）已由 Göttsche、Nakajima、Yoshioka 证明（2010 年预印，Publ. RIMS 2011）。一般光滑四维流形的情形只有条件证明：Feehan–Leness 的证明假设 SO(3) 单极子局部粘合映射的一条性质，2025 年作者仍称之为技术假设。 |

**目前进展到哪一步**：（1）射影曲面：Göttsche、Nakajima、Yoshioka 2010 年 1 月贴出、2011 年发表的论文把 Mochizuki 的公式与 Nekrasov 的瞬子计数配分函数接起来，对满足 b₁=0、p_g>0 的复射影曲面无条件地证明 Witten 猜想，后来的文献称之为「代数曲面的 Witten 猜想」并当定理使用。同一论文指出，只要他们的公式对一般的单型四维流形也成立，Witten 猜想就随之成立，但这一步是猜想。（2）一般光滑四维流形：Feehan 与 Leness 用 SO(3) 单极子的模空间把两套不变量连起来，主要论文分别发表于 2015 年（JEMS）、2018 年（Mem. AMS）、2019 年（Adv. Math.），结论覆盖 b₁=0、b⁺≥3 为奇数、Seiberg-Witten 单型的全部流形，但都要假设局部粘合映射的一条性质（专著中的 Hypothesis 7.8.1）；作者 2025 年 12 月修订的稿子仍说它是技术假设。补上这条假设，或另给一个不靠它的证明并经评审，即可改成 solved。（3）相关：He、Li、Wang 2026 年 12 月 11 日的预印本称证明了「单型猜想」（b⁺>1 的流形都是 Seiberg-Witten 单型），它没有证明两套不变量相等，而且只贴出两周。

**来源**

- [Göttsche, Nakajima, Yoshioka: Donaldson = Seiberg-Witten from Mochizuki's formula and instanton counting（arXiv:1001.5024v1；Publ. RIMS 47 (2011) 307–359）](https://arxiv.org/pdf/1001.5024)（2010）：一手来源：射影曲面情形无条件证明，一般情形依赖他们自己的猜想 4.5。
  > hence we prove Witten’s conjecture for a 4-manifold X of simple type under Conjecture 4.5, and under no assumption for a complex projective surface X.
- [同上，引言](https://arxiv.org/pdf/1001.5024)（2010）：成书时的基线：Witten 的物理论证没有数学证明。
  > However, no mathematician succeeded to make Witten’s argument rigorous.
- [同上，引言](https://arxiv.org/pdf/1001.5024)（2010）：成书时的基线：Feehan–Leness 的结果当时已有，但带技术假设。
  > under a certain technical assumption on a prop- erty of SO(3)-monopole moduli spaces, Feehan-Leness [8]
- [van Bree, Gholampour, Jiang, Kool: A virtual PGLr–SLr correspondence for projective surfaces（arXiv:2308.02288v2）](https://arxiv.org/pdf/2308.02288)（2025）：作者以外的学者把射影曲面情形当定理使用（文中列为 Theorem 5.8，条件为 H₁=0、h^{2,0}>0）。
  > conjecture, proved by Göttsche-Nakajima-Yoshioka [28] in the algebro-geometric setup, expresses Donaldson invariants in terms of Seiberg-Witten invariants
- [Göttsche: Blowup formulas for Segre and Verlinde numbers of surfaces and higher rank Donaldson invariants（arXiv:2109.13144，预印本）](https://arxiv.org/pdf/2109.13144)（2021）：这一情形在文献里有自己的名字，并被称作 Witten 猜想的一个情形（作者是证明者之一）。
  > it is the Witten conjecture for algebraic surfaces with pg > 0 and b1 = 0, which was proven in [GNY2].
- [同上，引言](https://arxiv.org/pdf/2109.13144)（2021）：一般情形的证明带技术假设。
  > (modulo a technical assumption) for all differentiable 4-manifolds M
- [Feehan, Leness: Superconformal simple type and Witten's conjecture（arXiv:1408.5085v4；Adv. Math. 356 (2019) 106821）](https://arxiv.org/pdf/1408.5085)（2019）：一般情形的条件定理。
  > Let X be a standard four-manifold of Seiberg–Witten simple type and as- sume Hypothesis 3.1. Then X satisfies Witten’s Conjecture 1.1.
- [Feehan, Leness: Almost Hermitian structures on moduli spaces of non-Abelian monopoles（arXiv:2410.13809v5，2025 年 12 月 18 日）](https://arxiv.org/pdf/2410.13809)（2025）：作者自己 2025 年底仍说所需的粘合定理是未证的假设。
  > the latter gluing theorem remains a technical assumption [106, Hypothesis 7.8.1, p. 126] in our articles and monograph [106, 105, 108, 107] giving our proof of that conjecture
- [He, Li, Wang: The Seiberg–Witten Simple Type Conjecture（arXiv:2612.19395，2026 年 12 月 11 日，预印本）](https://arxiv.org/abs/2612.19395)（2026）：2026 年的相关进展（另一个猜想）。
  > As an application, we prove the Seiberg--Witten simple type conjecture.

备注：原文没有写出公式，也没有用「Witten 猜想」这个名字，只说物理上「应该是等价的」、数学上「距离问题的解决还很远」。核查者把它读作文献里通行的 Witten 猜想；若认为原文只是泛说「弄清两者关系」，没有完成判据，整篇应是 open_direction。
整篇的部分解决只靠射影曲面这一情形撑着。它算数的理由：这是原文唯一一个未决问题的一个情形，文献里有自己的名字（the Witten conjecture for algebraic surfaces），被明确称作原猜想的情形，而且正是原文点到的 Nakajima 那条路线做成的；原文未点名这个情形。另一种读法：把它看作「只对一类对象成立」（数学 068 的先例），则整篇记 unsolved。与 068 不同的是，那里同一篇文献仍称整个猜想 widely open、部分结果只是特殊簇类；这里的情形被后续论文单列成定理使用。
一般情形不记 solved 也不记 claimed：论文虽已在 Mem. AMS、Adv. Math. 发表，但定理写明以粘合映射的性质为假设，属条件结果，作者 2025 年 12 月仍这样说。
成书时的基线：Feehan–Leness 的 math/0203047（2002 年）和 math/0609530（2006 年 9 月）早已贴出，都带同一条假设；Mochizuki 用模空间表示射影曲面 Donaldson 不变量的公式也早于 GNY，但其中的系数写成希尔伯特概形上等变积分的留数，由 GNY 才算成封闭形式并推出 Witten 猜想。GNY 2010 年 1 月 27 日贴出，晚于成书（2009 年 5 月）八个月，算成书后的进展。
statement 里的公式是核查者按文献的通行写法整理的，符号约定以 Feehan–Leness 和 GNY 为准。
He–Li–Wang 的预印本只贴出两周，证明的是单型猜想，不影响判档；核查者自己的推断（未经人核对）：若它成立，Witten 猜想里的单型条件就自动满足。检索中另见 Wuebben 2026 年 9 月自行公布的预印本，自称处理了最低一层的粘合邻域，只读了摘要，没有列为依据；Manolescu 贴出的 hexagon:2612.02547 给出两种不变量各自的算法，不涉及两者相等。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/169.json`](../data/status/math/169.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
