# 经典拉姆齐 (Ramsey) 函数的估值

Estimating Classical Ramsey Functions

《10000 个科学难题·数学卷》第 195 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

拉姆齐数 r(m,n) 是这样一个人数：只要聚会人数达到它，就必定有 m 个人两两认识，或有 n 个人两两不认识。准确值极难算，原文问的是它随 n 增长的快慢，当时已知的上下界差得很远，能不能改进。成书后两头都有突破。m=n 时，上界的底数第一次降到 4 以下（2023 年预印本，2026 年发表于《数学年刊》），但下界的底数 √2 仍没有动，猜测中的真值 2 也没有证明。固定 m 时，猜测“上界已接近真值”在相差对数因子的意义下得到证明：m=4 是 2024 年发表的，m≥5 是 2026 年的预印本，已被 Erdős 问题列表的维护者写为解决；要精确到常数倍，一般的 m 仍未完成。所以是部分解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 对角拉姆齐数的估界能否改进 | 部分解决 | 上界：能。Campos、Griffiths、Morris、Sahasrabudhe 证明存在 ε>0 使 r(n,n) ≤ (4−ε)^n，是 1935 年以来第一次指数级改进（2023 年 3 月预印本，Annals of Math. 2026 年发表）；Gupta 等人把底数降到约 3.7992（预印本），2026 年下半年一批预印本又声称降到 3 以下。下界：没有动，仍是 1975 年 Spencer 的 √2/e 常数，连比值 r(n,n)/(n·2^{n/2}) 是否趋于无穷都还是悬赏问题。上界那一半已成定理，下界那一半仍开放，所以记部分解决。 |
| 对角猜测：r(n,n) 约为 2^n | 未解决 | 极限是否存在、等于多少都不知道。经评审的结果只说明底数在 √2 与略小于 4 之间；2026 年 12 月的预印本称上界底数已降到约 2.9711，仍大于 2。 |
| 非对角猜测：固定 m 时上界接近真值 | 部分解决 | 在“相差对数因子”的意义下已证，这正是 Erdős 的一个有名字的猜想（Erdős 问题第 986 题）：m=4 由 Mattheus 与 Verstraete 证明（Annals of Math. 2024，下界 n³/log⁴n）；一般 m 由 Bradač 证明（2026 年 5 月预印本，6 月第 3 版得到 n^{m−1}/(log n)^{2m−4}），第 986 题的页面写明问题因此解决。更早，Bohman 与 Keevash（2010 年发表）只把旧下界提高了一个对数因子的幂。要像 m=3 那样精确到常数倍：m=4 有两份 2026 年 12 月中旬的预印本声称做到；m≥5 目前声称到 (log n)^{o(1)}（OpenAI 的两份稿件），都还没有经过评审。 |

**目前进展到哪一步**：（1）对角上界：(4−ε)^n 已发表；Gupta 等人约 3.7992^n；2026 年 9 月以来的预印本依次声称 3.69507、约 3.4986、2.9921、2.982453、2.9711，大多有计算机或 AI 参与，还没有经过评审。（2）对角下界：底数 √2 没有任何改进。成书后有进展的是“近对角”情形：Ma、Shen、Xie 对 r(ℓ,Cℓ)（C>1 固定）给出第一个指数级改进的下界（Inventiones 2026），不适用于 C=1。（3）非对角：下界的幂次从 (m+1)/2 提高到正确的 m−1，只差对数因子；对数的准确幂次由 OpenAI 的稿件声称对 m≥5 定出；m=4 的准确数量级 n³/(log n)² 由两份 2026 年 12 月的预印本分别声称证明；上界的常数由 Ma 与 Yang 的预印本声称缩小到 1/(m−2)!。（4）还没有做到的：√2 的改进、对角极限的存在与取值、m≥5 时精确到常数倍的数量级。

**来源**

- [Campos, Griffiths, Morris, Sahasrabudhe: An exponential improvement for diagonal Ramsey（Ann. of Math. 203 (2026)；Crossref 题录与摘要）](https://doi.org/10.4007/annals.2026.203.3.4)（2026）：对角上界改进已在评审刊物发表。
  > This is the first exponential improvement over the upper bound of Erdős and Szekeres, proved in 1935.
- [Morris: Some recent results in Ramsey theory（综述，arXiv:2601.05221）](https://arxiv.org/pdf/2601.05221)（2026）：说的是定理 1.1，即 R(k) ≤ (4−ε)^k（综述作者是证明者之一）。
  > was finally proved only a couple
- [Chen: On the Ramsey number r(4,t) (arXiv:2612.25670v1，2026-12-16)](https://arxiv.org/pdf/2612.25670)（2026）：作者以外的人把对角上界的改进当作既成结果叙述。
  > The first exponential improvement on the upper bound came in 2023
 with the breakthrough of Campos, Griffiths, Morris and Sahasrabudhe [6], who proved that
- [Bloom: Erdős Problem #1029（无日期，2026-12-25 读取）](https://www.erdosproblems.com/1029)（2026）：对角下界的最好结果仍是 Spencer 1975 年的，与原文所列相同。
  > which Spencer [Sp75] improved by a factor of $2$ to
- [Bloom: Erdős Problem #77（2026-02-08 编辑）](https://www.erdosproblems.com/77)（2026）：r(n,n)^{1/n} 的极限仍列为未解决问题，“等于 2”只是猜测。
  > perhaps it is $2$ but we have no real evidence for this.
- [Chen, Fan, Wang: A new upper bound for diagonal Ramsey numbers R(n, n) (arXiv:2612.04894v2，2026-12-23)](https://arxiv.org/pdf/2612.04894)（2026）：最近的上界声称（底数约 2.9711）及其前史；仍大于 2。
  > were the first to reduce the exponential base below 4.
- [Mattheus, Verstraete: The asymptotics of r(4,t)（Ann. of Math. 199 (2024)；Crossref 题录与摘要）](https://doi.org/10.4007/annals.2024.199.2.8)（2024）：m=4 时幂次为 3，只差 log² 因子。
  > and solves a conjecture of Erdős.
- [Bradač: Off-diagonal Ramsey numbers (arXiv:2605.28793v3)](https://arxiv.org/abs/2605.28793)（2026）：对每个固定 m≥3，下界与上界只差对数因子。
  > which matches, up to polylogarithmic factors, the upper bound established over 90 years ago by Erdős and Szekeres.
- [Bloom: Erdős Problem #986（2026-12-20 编辑）](https://www.erdosproblems.com/986)（2026）：作者以外的领域学者维护的问题列表写明已解决；题目即“下界达到 k^{s−1} 除以对数的某个幂”。
  > The lower bound was proved by Bradač [Br26], in particular resolving this problem.
- [Chen: On the Ramsey number r(4,t) (arXiv:2612.25670v1，2026-12-16)](https://arxiv.org/pdf/2612.25670)（2026）：2010 年的改进只在对数因子上；幂次直到 2026 年才改进。
  > shown by Bohman [3] for s = 4 and by Bohman and Keevash [4] for s ≥ 5. For s ≥ 5, Spencer’s
 exponent (s + 1)/2 remained the best known for nearly half a century.
- [Chen: On the Ramsey number r(4,t) (arXiv:2612.25670v1，2026-12-16)](https://arxiv.org/pdf/2612.25670)（2026）：m≥5 的对数幂次声称（后文给出 r(s,t)=t^{s−1}/(log t)^{s−2+o(1)}）。
  > Two preprints by OpenAI [27, 28] subsequently established
- [Shangguan: A tight lower bound for the Ramsey number r(4,t) (arXiv:2612.25127，2026-12-15)](https://arxiv.org/abs/2612.25127)（2026）：另一份独立的 m=4 精确数量级声称。
  > as conjectured by Mattheus and Verstra
- [Ma, Yang: Improved upper bounds on off-diagonal Ramsey numbers (arXiv:2612.22250)](https://arxiv.org/abs/2612.22250)（2026）：非对角上界的常数改进（预印本）。
  > reducing the leading constant by a factor of $(k-2)!$.
- [Ma, Shen, Xie: An exponential improvement for Ramsey lower bounds (arXiv:2507.12926；Inventiones 2026)](https://arxiv.org/abs/2507.12926)（2025）：近对角情形的下界改进（C>1）。
  > This provides the first exponential improvement over the classical lower bound obtained by Erdős in 1947.

备注：原文每一句未决的话落在哪里：“上述的两个估界是否可以改进”对应第 1 条（对角）和第 3 条（非对角的改进是它的猜测的一步，并进第 3 条，不另记一条 solved）；两处猜测对应第 2、3 条。“已知准确值只有 9 个”是背景，不单列；成书后有没有新的两色准确值没有核到一手来源（动态综述 2026 年 4 月第 18 版只见到目录页）。
第 1 条的另一种读法：只问“能不能改进”，对角上界已改进，照字面可记 solved；但原文的估界含上下两头，下界没动，取严的一档。
第 3 条的两种读法：“接近真值”若指只差对数因子，Bradač 的结果加第 986 题页面的确认可以记 solved；若照紧接着的 m=3 例子指只差常数倍，则 m=4 只有几天前的预印本，m≥5 还差 (log n)^{o(1)}。取严的一档记部分解决，已证的有名字的命题是 Erdős 问题第 986 题和 m=4 的 Erdős 猜想。
两份 m=4 的精确结果（12 月 15、16 日）和底数低于 3 的对角上界都是近几周的纯文字或附计算程序的预印本，按规程只写进 frontier。
AI 参与：第 986 题页面写明，Bradač 稿件从 m−2 调到正确幂次 m−1 是由 OpenAI 的内部模型看出的，作者署名并负责；m≥5 的对数幂次来自 OpenAI 的机构稿件，据第三方整理页说附 Lean 形式化，本次没有打开形式化仓库核对，不作判档依据。
成书时的基线：Conlon 的对角上界是原文自己引用的；Bohman 关于 m=3、4 的下界改进（对数因子）与成书时间接近，没有核到确切年月；Bohman–Keevash 的一般结果 2009 年 8 月贴出、2010 年发表。
Morris 综述的 SIAM 版（https://epubs.siam.org/doi/full/10.1137/25M1833369）返回 403，阅读接口额度用完，没读到；https://doi.org/10.4007/annals.2026.203.3.4 的期刊页同样没读到，引文取自 Crossref 摘要。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/195.json`](../data/status/math/195.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
