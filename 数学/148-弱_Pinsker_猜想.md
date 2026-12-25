# 弱 Pinsker 猜想

Weak Pinsker Conjecture

《10000 个科学难题·数学卷》第 148 篇。原文不在本仓库，下面是核查记录。

> **现状**：已解决（核查日期 2026-12-25，把握 high）

一个随时间演化的随机系统有多「难预测」，可以用一个叫熵的数来度量。最彻底的随机是独立重复抛骰子（Bernoulli 系统）。弱 Pinsker 猜想说：任何熵为正的遍历系统，都能干净地拆成互不相关的两部分，一部分就是抛骰子，另一部分的随机性可以小到任意程度。原文写作时这还是熵理论里主要的公开问题，没有本质性突破。Tim Austin 2017 年证明了它，论文 2018 年发表在 Publ. Math. IHÉS；提出猜想的 Thouvenot 本人后来撰文确认问题已解决。

**解决方法**：核心是一个关于有限乘积空间上概率测度的新结果：若测度的熵与各坐标熵之和相差不大，它就能写成不太多个测度的混合，其中大部分具有很强的「测度集中」性质。把这个结果反复用在系统的长段观测上，逐步造出一个熵很小的因子，再用 Thouvenot 的相对 Ornstein 理论证明系统相对于该因子是 Bernoulli 的。

- 结果：猜想成立：每个遍历的保测变换，对任意 ε > 0，都同构于一个 Bernoulli 系统与一个熵小于 ε 的系统的直积。并有相对版本，也对可数顺从群的自由遍历作用成立。
- 作者与年份：Tim Austin，2018

**目前进展到哪一步**：（1）解决：Austin 2017 年 4 月贴出，2018 年正式发表，比原猜想更强，给出相对版本和可数顺从群版本。（2）公认：Glasner–Thouvenot–Weiss、Gabor、Bowen 等人的论文把它当定理直接使用；Thouvenot 2023 年为 Austin 获 Brin 奖撰文介绍该定理。（3）边界：Bowen 2018 年给出非交换自由群作用下的反例，Austin–Bowen–Shriver 又用纠错码构造出显式代数反例，说明结论不能推广到一般的非顺从群；Gabor 证明「有限记忆」的加强版不成立。（4）后续：Benzoni 2025 年研究反复拆分得到的「弱 Pinsker 滤子」是否唯一。

**来源**

- [Austin: Measure concentration and the weak Pinsker property (Publ. Math. IHÉS 128, 2018；引自 arXiv:1705.00302v4，摘要)](https://arxiv.org/abs/1705.00302)（2018）：摘要紧接着的一句是「This paper proves that it does」。
  > This property was introduced by Thouvenot, who asked whether it holds for all ergodic automorphisms.
- [Austin（同上，正文引言）](https://arxiv.org/pdf/1705.00302)（2018）：一手来源：猜想的完整证明，已在评审期刊发表。
  > In this paper we prove that all ergodic automorphisms have the weak Pinsker property.
- [Thouvenot: The Brin Prize works of Tim Austin (J. Mod. Dyn. 19, 2023, 835–845)](https://par.nsf.gov/servlets/purl/10634542)（2023）：猜想提出者本人的综述文章写明问题已解决。
  > The theorem of Tim Austin which solves a question that goes back to 1976 is the following [4]:
- [Thouvenot（同上，第 3 节）](https://par.nsf.gov/servlets/purl/10634542)（2023）：基线：成书时没有已知证明，连能否非平凡拆分都不知道。
  > It was not even known, before Tim’s result, whether every ergodic positive entropy transformation could be written as a direct product.
- [Glasner, Thouvenot, Weiss: On some generic classes of ergodic measure preserving transformations (Trans. Moscow Math. Soc. 82, 2021；引自 arXiv:2009.06901)](https://arxiv.org/pdf/2009.06901)（2020）：作者以外的评审论文把它当定理用在证明里。
  > Finally, by Austin’s recent result [5], the weak Pinsker property always holds and our proof is complete.
- [Gabor: On the failure of Ornstein theory in the finitary category (Trans. Amer. Math. Soc. 377, 2024；引自 arXiv:1909.11453)](https://arxiv.org/pdf/1909.11453)（2019）：另一篇评审论文确认，表述与原文「熵为 a」的写法一致。
  > a long standing conjecture proved recently by T. Austin [1], which asserts that for any ergodic system and a Bernoulli system of strictly smaller entropy, the former system splits as a product of the latter with another system.
- [Bowen: Sofic homological invariants and the Weak Pinsker Property (Amer. J. Math., 2022；引自 arXiv:1807.08191)](https://arxiv.org/abs/1807.08191)（2018）：独立专家确认，并给出非交换自由群作用下的反例。
  > In a recent breakthrough, Tim Austin proved that every ergodic transformation satisfies this property.
- [Benzoni: Introduction to weak Pinsker filtrations (arXiv:2504.00681)](https://arxiv.org/pdf/2504.00681)（2025）：2025 年仍作既成定理使用，没有出现异议。
  > But in 2018, Austin published a paper on the subject [1] in which he proved that all ergodic systems satisfy the weak Pinsker property.

备注：原文说「还没做到」的只有一处：弱 Pinsker 猜想「还没有本质性的突破」，就是本条，没有并掉别的问题。Pinsker 原猜想原文写明 1973 年已被 Ornstein 否定，是背景，不单列。基线：检索 2010 年以前的文献，只见 Thouvenot、Fieldsteel、Rosenthal 等人的部分结果，没有证明；Austin 的证明 2017 年 4 月才贴出，确属成书后的进展。最容易被反对的一点：原文的定义要求小的那一部分熵恰好为 a，Austin 的定理写的是熵小于 ε。两者等价：先拆出熵小于 a 的部分，再从 Bernoulli 部分里分出一块补足到 a（Bernoulli 系统可按熵任意拆分，这是 Ornstein 同构定理的推论）；这一步是核查者自己的推断，未经人核对，但 Gabor 论文里的表述就是「任何熵严格更小的 Bernoulli 系统都能拆出」，与原文一致。期刊版未直接打开，引的是 arXiv 第 4 版，摘要页的期刊信息写明它是 IHÉS 2018 年文章的预印本。Austin 在 2026 年国际数学家大会文集里有一篇综述（SIAM），网站拦截没有读到，没有当证据。hexagonmath.org 上 2026 年 12 月有一份相关稿件，只见到检索摘录，没有采用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/148.json`](../data/status/math/148.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
