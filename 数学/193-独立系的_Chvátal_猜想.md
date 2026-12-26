# 独立系的 Chvátal 猜想

Chvátal's Conjecture for Independence Systems

《10000 个科学难题·数学卷》第 193 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 high）

取一批有限集合，要求其中每个集合的子集也都在这批里（叫独立系）。从中挑出尽可能多的集合，使任意两个都有公共元素，最多能挑多少个？Chvátal 1972 年猜想：最省事的挑法就已最好，即固定某一个元素，把含它的集合全挑出来。原文说当时只对一些特殊的独立系知道成立。2026 年 9 月，Fan Chang、刘鸿（Hong Liu）、Miao Liu 贴出对所有有限独立系的完整证明，几天内 Keevash 证明了更强的命题，Ellis、Filmus、Friedgut 又给出很短的另一个证明。几份都还是预印本，没有查到经评审发表的论文，所以记“已有解决声称”。

**声称的解法**：用 Friedgut、Kahn、Kalai、Keller 2018 年给出的等价形式：把问题改写成两个单调布尔函数的协方差下界，再用离散立方体上的傅里叶分析和 Bessel 不等式证明一个精确的相关不等式。Ellis 等人的短证直接构造一个以独立系成员为行列的对称矩阵，从上下两侧估计它各元素的平方和。

- 结果：肯定解决（声称）：对有限集的任一独立系 D 和其中任一交簇 F，都存在元素 k，使 |F| 不超过 D 中含 k 的集合个数，即总有一个最大交簇是星。同时得到更强的 Kleitman 猜想（带单调权重的版本）。
- 作者与年份：Fan Chang、Hong Liu、Miao Liu；另证与加强：Peter Keevash；David Ellis、Yuval Filmus、Ehud Friedgut，2026

**目前进展到哪一步**：（1）已有的确认：原证明的三位作者声明全部论证由自己写成并核对；Keevash 四天后的预印本把它当已证结果叙述，并证明更强的 Kahn 流猜想；Ellis、Filmus、Friedgut 给出独立成文的短证（2026 年 10 月第 3 版）；Leader 与 Tan 的预印本已把它当定理用；MathWorld 记载 Ho 已把证明写成 Lean 形式化并在 Palomar 登记。（2）还缺什么：没有查到经同行评审发表的论文，也没有查到评审刊物上的论文或领域综述把它当既成结果引用；Bloom 的 Erdős 问题网站第 701 题只写“有形式化声称给出肯定证明”，并声明收录不等于认可。一旦有其中之一，就应改成“已解决”。（3）更早的进展：2018 年有两个旧情形的短证（发表于 2019 年），计算机辅助证明做到基础集不超过 8 个元素。（4）后续：Ellis 等人提出的更强的“谱”版本之一（猜想 H）已有预印本声称给出 21 个元素上的反例，这不影响原猜想。

**来源**

- [Chang, Liu, Liu: A proof of Chvátal’s conjecture via a sharp correlation inequality (arXiv:2609.19123v1)](https://arxiv.org/pdf/2609.19123)（2026）：一手来源：声称证明的正是原文的猜想，对有限集的所有独立系成立。
  > We prove Chvátal’s conjecture, posed in 1972: every hereditary family of subsets of a finite set
 has a largest intersecting subfamily that is a star.
- [Chang, Liu, Liu（同上，致谢）](https://arxiv.org/pdf/2609.19123)（2026）：具名作者对全文负责；前文说明用 ChatGPT 试验过候选不等式。
  > All mathematical arguments and proofs in the manuscript were written and checked by the authors.
- [Chang, Liu, Liu（同上，引言）](https://arxiv.org/pdf/2609.19123)（2026）：此前的计算机辅助结果只到 8 个元素（Looney 等人）。
  > computer-assisted proof of the conjecture for n ≤ 8
- [Ellis, Filmus, Friedgut: Chvátal’s conjecture: a proof from The Book (arXiv:2609.28404v3)](https://arxiv.org/pdf/2609.28404)（2026）：另一组专家的另一个证明，并承认 Chang、Liu、Liu 先证。
  > We give a short, direct (spectral) proof of Chvátal’s conjecture, and a proof of Kleitman’s conjecture
- [Ellis, Filmus, Friedgut（同上，引言）](https://arxiv.org/pdf/2609.28404)（2026）：2026 年之前猜想只在很特殊的情形下已知，与原文说法一致。
  > it was known only in (very) special cases
- [Keevash: On Kahn’s flow conjecture (arXiv:2609.23595v1)](https://arxiv.org/pdf/2609.23595)（2026）：作者以外的专家在自己的论文里当作已证结果叙述，上一句就是 Chvátal 猜想的陈述。
  > After many decades of research, this was recently proved by Chang, Liu and Liu [2].
- [Leader, Tan: Some results on intersecting families of triangulations (arXiv:2610.39116v1)](https://arxiv.org/pdf/2610.39116)（2026）：作者以外的人沿用这个定理（预印本）。
  > Chang, Liu and Liu prove Chvátal’s conjecture, and indeed even Kleitman’s conjecture.
- [Bloom: Erdős Problem #701（2026-12-20 编辑）](https://www.erdosproblems.com/701)（2026）：问题列表的维护者尚未表态认可，这是不记“已解决”的理由之一。
  > Inclusion here is not an endorsement of the correctness of any claims.
- [MathWorld: Chvátal's Intersecting-Family Conjecture](https://mathworld.wolfram.com/ChvatalsIntersecting-FamilyConjecture.html)（2026）：形式化的存在（百科条目转述，没有读到登记页）。
  > Ho (2026) formalized the proof of Chang et al. in Lean,
- [LaPierre: Counterexamples to the spectral Chvátal conjecture H (hexagon:2612.00756v2)](https://hexagonmath.org/pdf/2612.00756v2)（2026）：更强的谱版本被声称否定，与原猜想无关。
  > We give two
 counterexamples on 21 ground elements.
- [Olarte, Santos, Spreer: Short proof of two cases of Chvátal's conjecture（Discrete Math. 342 (2019)）](https://arxiv.org/abs/1804.03646)（2018）：2026 年之前成书后的进展：两个旧情形的短证。
  > We give short self-contained proofs of these two statements.

备注：原文只有一个命题，不拆子问题。原文提到的全体子集情形和 EKR 情形是成书前已知的特例。
为什么不记 solved：没有评审期刊论文，也没有查到规程认可的两条路（评审论文当既成结果引用；领域学者的综述或问题列表写明已解决）。erdosproblems.ai 的同题页写肯定解决，但它是第三方整理站，只当线索。为什么够 claimed：门槛 (a) 具名作者写明自己核对过全文，(c) 有 Keevash、Leader 等作者以外的人在自己的论文里复述或沿用。稿子的主定理、它到原猜想的推导，以及 Ellis 等人短证的主要步骤都翻看过，没有逐行验证。
形式化：MathWorld 说 Ho 的 Lean 证明在 Palomar 登记处有核验记录，登记页（https://palomar-registry.org/entry.html?id=PALOMAR-2026-09-17-000004&version=1）要靠脚本渲染，阅读接口额度用完，没读到，因此没有核对形式化的主定理，判档也不依赖它。
AI 参与：Chang 等人用 ChatGPT 试验候选不等式，证明由作者写成；Ellis 等人写明短证由 ChatGPT-6 Astra（OpenAI）给出、论文由作者自己写成；他们也试过 Claude（Anthropic），没有得到证明。核查者是 Claude，判定不依赖 Anthropic 一方的工作。
成书时的基线：没有查到 2009 年 5 月以前的一般证明或反例；2018–2026 年读到的几篇论文都把它当作此前未决的猜想。
erdosproblems.com 的陈述没有写明基础集有限，那个无限版本有反例；原文写明 S 是有限集，不受影响。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/193.json`](../data/status/math/193.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
