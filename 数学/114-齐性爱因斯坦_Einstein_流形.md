# 齐性爱因斯坦 (Einstein) 流形

Homogeneous Einstein Manifolds

《10000 个科学难题·数学卷》第 114 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

有一类特别均匀的弯曲空间：每一点看上去都一样（齐性），而且某种平均曲率（Ricci 曲率）处处是同一个常数（Einstein）。原文问能不能把它们全部列出来。按常数为零、为正、为负分三种情况，为零的早已清楚。成书后最大的进展在负的一侧：1975 年的 Alekseevskii 猜想（这类空间都能由一种叫可解李群的代数对象给出）由 Böhm 和 Lafuente 证明，2023 年发表。正的一侧（紧致情形）仍然只在 7 维以下有完整分类；可解李群上这类度量的具体清单也没有列完；更一般的 Finsler 情形只有零散例子。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Alekseevskii 猜想 | 已解决 | 肯定解决。Böhm 与 Lafuente，2021 年 7 月预印本，J. Amer. Math. Soc. 36 (2023) 发表。正文最后一步证明的就是「它是 Einstein 可解流形」，与原文的表述一致。 |
| 紧致齐性 Einstein 流形的分类 | 未解决 | 完整分类只到 7 维（成书前已有）；更高维只有按空间类型的特殊结果和存在性定理。 |
| 可解李群上左不变 Einstein 度量的分类 | 未解决 | Lauret 2010 年证明这类空间都是「标准」的，问题归结为分类 nilsoliton；7 维幂零李群的 nilsoliton 已分类（Fernández-Culma）。一般维数没有清单，也没有判定的代数不变量。 |
| 齐性 Finsler–Einstein 流形 | 开放方向（无明确判据） | 成书后有一批齐性 Einstein–Randers 度量的例子（球面、Stiefel 流形、E6 的商空间等），没有一般分类。 |

**目前进展到哪一步**：（1）Alekseevskii 猜想已成定理；2026 年 11 月 Martinez Wagner 的预印本又给出一个新证明。（2）紧致情形：7 维以下已分类，11 维以下的单连通齐性空间都有不变 Einstein 度量；给定 G/H 上不变 Einstein 度量是不是只有有限多个（Böhm–Wang–Ziller 有限性猜想）仍未解决，2025 年 Bettiol 与 Friedman 在广义 Wallach 空间等特殊情形证明。（3）可解李群情形：问题归结为分类幂零李代数上的 nilsoliton，已做到 7 维；还没有一组代数不变量能判定一个可解李代数是否带 Einstein 度量。（4）齐性 Finsler–Einstein 空间：主要是 Randers 型度量在若干具体齐性空间上的例子，分类仍被称作基本问题。

**来源**

- [Böhm, Lafuente: Non-compact Einstein manifolds with symmetry (arXiv:2107.04210v2；J. Amer. Math. Soc. 36 (2023), no. 3)](https://arxiv.org/abs/2107.04210)（2023）：一手来源：猜想的证明；页面注明将刊于 JAMS。
  > As an application, we prove the Alekseevskii conjecture: Any homogeneous Einstein manifold with negative scalar curvature is diffeomorphic to a Euclidean space.
- [Böhm, Lafuente（同上，正文）](https://arxiv.org/pdf/2107.04210)（2023）：最后一步得到的是「Einstein 可解流形」，即原文的强表述。
  > is an Einstein solvmanifold. Clearly, the same applies for its universal cover
- [Bettiol, Friedman: Counting homogeneous Einstein metrics (arXiv:2509.09830)](https://arxiv.org/pdf/2509.09830)（2025）：作者以外的学者把它当作定理，表述与原文相同。
  > is isometric to an Einstein solvmanifold and diffeomorphic to Euclidean space, by the recent proof of the Alekseevskii conjecture
- [Precompactness for homogeneous Einstein metrics on torus bundles (arXiv:2606.27329v2)](https://arxiv.org/pdf/2606.27329)（2026）：负常数情形视为已了结，剩下正常数情形。
  > to consider the case of positive Einstein constant, which is expected to be the most difficult case.
- [Conti, Rossi: Indefinite nilsolitons and Einstein solvmanifolds（J. Geom. Anal. 2022；arXiv:2105.09209v2）](https://arxiv.org/pdf/2105.09209)（2022）：经评审的论文转述猜想（可解李群表述）已有证明。
  > a proof of this conjecture appeared recently in [4]
- [Martinez Wagner: A splitting theorem for Einstein manifolds with symmetries (arXiv:2611.09257)](https://arxiv.org/abs/2611.09257)（2026）：另一条证明路线（预印本）。
  > As a consequence, we obtain a new proof of the 1975 Alekseevskii conjecture.
- [Alekseevsky, Lavrov: Einstein manifolds and extended Poincaré algebras (arXiv:2609.40042)](https://arxiv.org/pdf/2609.40042)（2026）：2026 年的现状：紧致情形只分类到 7 维。
  > the full classification of Einstein homogeneous spaces with the positive scalar curvature is obtained only for dimension less or equal to 7
- [Alekseevsky, Lavrov（同上）](https://arxiv.org/pdf/2609.40042)（2026）：可解情形归结为幂零根的分类。
  > can be reduced to the classification of Einstein nilradicals
- [Jablonski: Survey: Homogeneous Einstein manifolds（Rev. Un. Mat. Argentina 64 (2023)；arXiv:2111.09782）](https://arxiv.org/pdf/2111.09782)（2021）：综述对紧致情形的判断。
  > In the compact setting, the classification of homogeneous Einstein metrics seems out of reach beyond low dimensions
- [Jablonski（同上，定理 2.8）](https://arxiv.org/pdf/2111.09782)（2021）：Lauret 2010 年的标准性定理：可解情形归结为 nilsoliton。
  > All Einstein solvmanifolds are standard and arise via the construction above.
- [Jablonski（同上）](https://arxiv.org/pdf/2111.09782)（2021）：综述列出的未决问题 2.11。
  > Is there a list of algebraic invariants which completely determines when a solvable algebra admits an Einstein metric?
- [Bettiol, Friedman（同上，摘要）](https://arxiv.org/abs/2509.09830)（2025）：有限性猜想只在特殊情形成立。
  > we confirm the Finiteness Conjecture of Böhm--Wang--Ziller in special cases
- [Fernández-Culma: Classification of Nilsoliton metrics in dimension seven (arXiv:1311.4214)](https://arxiv.org/abs/1311.4214)（2013）：成书后的分类进展。
  > The aim of this paper is to classify Ricci soliton metrics on $7$-dimensional nilpotent Lie groups.
- [Li, Chen, Chen, Hu: Non-Riemannian Einstein-Randers metrics on E6/A4 and E6/A1 (arXiv:1711.03211)](https://arxiv.org/pdf/1711.03211)（2017）：Finsler 一侧仍以找例子为主。
  > it is a fundamental problem to classify homogeneous Einstein- Randers spaces

备注：整篇的部分解决只靠 Alekseevskii 猜想一条：它是原文自己点名、并写明「尚未解决」的猜想，不是背景或里程碑。
原文没有写 Einstein 常数为负，只写「非紧的齐性 Einstein 流形」；常数为零的非紧情形是平坦的，成书前已知，由交换（因而可解）群给出，合起来与定理一致。论文定理 A 写的是「微分同胚于欧氏空间」，证明里得到的是可解流形，本记录按后者对照原文。成书时的基线：猜想只在低维和特殊情形已知。Jablonski 的综述写于 2021 年 11 月，当时只说是「近期工作的断言」，之后论文经 JAMS 评审发表。
有一篇 2026 年的论文（2606.27329）说这个定理「可以看作」负常数情形的分类；综述则指出还要分类哪些可解李群带这种度量，所以可解情形的分类仍记未解决。
Lauret 证明「标准性」的论文预印本早于成书（发表在 2010 年，年份据综述文献表），它不闭合任何一条子问题。「研究齐性 Einstein 流形的重要目标是给出其分类……到现在只得到部分的结果」是总问，由紧致与可解两条承接，不单列。
Wang–Deng 等人关于 Einstein–Randers 度量的几篇期刊论文只在检索结果里见到，出版社页面打不开，没有引用；progress 里球面、Stiefel 流形的例子依据的是这些论文的题名。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/114.json`](../data/status/math/114.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
