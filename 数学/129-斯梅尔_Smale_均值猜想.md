# 斯梅尔 (Smale) 均值猜想

Smale's Mean Value Conjecture

《10000 个科学难题·数学卷》第 129 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

对一个复多项式，任选一点，总能找到一个临界点（导数为零的点），使两点连线的“斜率”不超过该点导数的某个固定倍数。Smale 1981 年证明 4 倍够用，猜想 1 倍（甚至 (d−1)/d 倍，d 是次数）就够。2026 年 9 月，OpenAI 的模型 GPT-6 Astra 给出反例，并附通过机器检查的 Lean 证明：1 倍不够。随后数学家写出了人能读的证明和一个 29984 次的显式反例，另有预印本进一步证明对所有次数通用的最小倍数正好就是 4。这些都还是预印本和形式化证明，没有查到经评审的论文，所以记“已有解决声称”。

**声称的解法**：取一个非凸的解析区域，使边界上某点的外法线走出区域后又回到区域内；在区域上用 Blaschke 因子造一个导数不为零、且在边界上“斜率”大于 1 的全纯函数，用多项式逼近它；再加一个很小的高次扰动，把所有临界点都逼到边界附近，于是每个临界点处的比值都大于 1。原始版本有 Lean 4 形式化证明，29984 次的显式例子用区间算术核验。

- 结果：否定解决（声称）：存在次数很高的多项式 p，p(0)=0、p′(0)=1，而在每个临界点 c 处都有 |p(c)/c|>1，所以 K=1 不成立，更小的 K=(d−1)/d 也不成立；从某个次数起每个次数都有反例。后续预印本称对所有次数通用的最佳常数恰为 4，即 Smale 1981 年的界不能再改进。
- 作者与年份：GPT-6 Astra（OpenAI 的模型；Tom Adamczewski 设计并运行实验、维护形式化仓库）；人工讲解与显式反例：Tom Adamczewski、Matthew J. Colbrook；下界 1.1018：Aneesh Jatar、Tuen-Wai Ng；常数等于 4：Dave Goel（大量使用 AI），2026

**目前进展到哪一步**：（1）已有的确认：原始反例的 Lean 4 证明 2026 年 9 月产生，仓库称只用三条标准公理、没有 sorry，被比较的命题就是“K=1 的猜想不成立”，用的是标准的多项式和导数；Adamczewski 与 Colbrook 2026 年 10 月的预印本给出更一般的几何判据和人能读的证明，并给出 29984 次的显式反例；做这个问题多年的 Ng 与 Jatar 在两篇预印本里把反例当作成立，并用自己的方法证明最佳常数大于 1.1018；别人又给出次数更低的显式例子（如 7299 次）。（2）进一步的声称：Goel 的预印本（2026 年 11 月，附 Lean 证明）称最佳常数恰为 4，Jatar 与 Ng 2026 年 11 月 30 日的修订版已采用这个说法。（3）还缺什么：没有查到经同行评审发表的论文，也没有查到评审刊物上的论文或领域综述把它当既成结果引用；一旦有其中之一，就应改成“已解决”。（4）仍开放的：猜想在哪些较低次数成立、最小的反例次数是多少；每个固定次数的最佳常数。

**来源**

- [Adamczewski（仓库维护）：Smale's mean value conjecture (K = 1): disproof（Lean 4，GPT-6 Astra 所写）](https://github.com/tadamcz/mean-value-problem)（2026）：形式化证明的命题就是 K=1 猜想的否定；同页列出了完整的 Lean 命题。
  > Formally, the theorem proved is the
negation of the Formal Conjectures statement MeanValueProblem.mean_value_problem.
- [Adamczewski（同上）](https://github.com/tadamcz/mean-value-problem)（2026）：没有未填的缺口，没有自定义公理（仓库自述，附独立检查程序）。
  > The compared theorem depends on no sorry and on no axioms beyond propext, Quot.sound and
Classical.choice.
- [Adamczewski, Colbrook: From boundary geometry to counterexamples in Smale's mean value problem (arXiv:2610.36158)](https://arxiv.org/abs/2610.36158)（2026）：具名作者负责的人工证明和推广。
  > This paper provides a human digestion of the recent counterexample to Smale's mean value problem found by GPT-6 Astra.
- [Adamczewski, Colbrook（同上，第 1.1 节）](https://arxiv.org/pdf/2610.36158)（2026）：由 29984 次的显式例子得到此后每个次数的反例。
  > this example yields counterexamples in every degree
- [Jatar, Ng: Smale's mean value constant and admissible univalent Blaschke pairs (arXiv:2610.21472)](https://arxiv.org/pdf/2610.21472)（2026）：作者以外的专家在论文里叙述并沿用这个反例，再用自己的方法得到更大的下界。
  > proof that the constant-1 form of the conjecture is false: there is a polynomial P of large, unspecified degree with S(P ) > 1.
- [Jatar, Ng: Smale's Mean Value Conjecture and its Dual Conjecture for Complex Polynomials (arXiv:2608.27047v2，2026-11-30)](https://arxiv.org/pdf/2608.27047)（2026）：作者以外的专家在预印本里当作既成结果叙述。
  > Thus Smale’s conjecture M = 1 is false, and Smale’s original upper bound M ≤ 4 is sharp.
- [Goel: Smale's mean value constant (1981) equals 4 (arXiv:2611.17373v4，2026-12-07)](https://arxiv.org/abs/2611.17373)（2026）：声称最佳常数等于 4；正文写明附 Lean 证明、工作绝大部分由 AI 模型完成、作者负全责。
  > We prove that Smale's mean value constant $\sup_dK(d)$ equals $4$
- [Besevic: A Machine-Certified Degree-7,299 Counterexample to Smale's Mean Value Conjecture (hexagon:2611.01013v1)](https://hexagonmath.org/pdf/2611.01013v1)（2026）：次数更低的显式反例（预印本）。
  > By standard leading-term perturbation, this establishes explicit counterexamples for every degree n ≥ 7,299.
- [王跃飞：On Smale's Mean Value Conjecture (arXiv:1703.06627v2，已撤回)](https://arxiv.org/abs/1703.06627)（2017）：原文作者 2017 年声称证明猜想的预印本，十二天后撤回。
  > This paper has been withdrawn by the author due to an error in page 10
- [Giraudin: An explicit counterexample of degree 29 440 to Smale's mean value problem with constant one (hexagon:2611.00187)](https://hexagonmath.org/pdf/2611.00187v1)（2026）：转述 Jatar 与 Ng 的下界 1.1018（该稿件的计算用了 Claude 协助）。
  > Smale’s constant supp S(p, 0) exceeds 1.1018, through polynomials

备注：原文只有一个命题，两种常数写法（K=1 或 K=(d−1)/d）一并被反例否定：(d−1)/d<1，违反前者就违反后者。所以不拆子问题。posed 抄的是原文末句。
为什么不记 solved：规程只认评审论文里当既成结果引用，或领域学者的综述、问题列表写明已解决；目前查到的确认都是预印本、形式化和仓库说明，取严的一档。为什么够 claimed：门槛 (a) 有 Colbrook、Ng 等具名作者写的完整人工证明，(b) 有完整形式化，(c) 有作者以外的专家在自己的论文里沿用。
形式化核对的范围：我读了仓库首页给出的完整 Lean 命题，它对每个次数至少为 2 的复多项式、每个点 z 断言存在临界点 c 使 ‖p(z)−p(c)‖/‖z−c‖ ≤ ‖p′(z)‖，然后取否定；对象都是标准库里的多项式和导数，与原文一致。命题里有一个没用到的参数 K，不影响内容。Lean 约定除以零得零，只会让原猜想更容易成立，反例因此更强。没有 sorry 和自定义公理是仓库自述；证明文件本身我没有逐行读，也没有在本机重新编译。仓库里那段文字版证明说明写明是机器生成、没有经数学家核对，所以没有拿它当依据。
来源与利益关系：反例由 OpenAI 的模型在 Epoch AI 的评测里找到，来源是评测方的仓库和论文，不是公司公告。Goel 的稿件和一份 29440 次的显式反例写明用了 Claude（Anthropic）协助，核查者也是 Claude；判定不依赖这两份。
成书时的基线：成书前只有 4 减去随次数趋于零的量这一类上界和特殊多项式的结果，没有查到 2009 年以前的证明或反例。原文作者王跃飞 2017 年贴过声称证明猜想的预印本，因第 10 页有错自行撤回，与现在的反例不冲突。2026 年 11 月另一篇预印本（arXiv:2611.31546）仍把它称作猜想，只讨论若干子类，没有提到反例，也没有反驳。
zenodo.org/records/24583653（称反例次数低到 1231、9 次以内成立）抓取返回 403，没有引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/129.json`](../data/status/math/129.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
