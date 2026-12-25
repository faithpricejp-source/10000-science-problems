# r = r _ {\\omega}? \\text {及} s = s _ {\\omega}?

r = r _ {\\omega}? \\text {and} s = s _ {\\omega}?

《10000 个科学难题·数学卷》第 6 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文的两个问题都还没有解决：ZFC 能否证明 r = r_σ（书中记作 r_ω，Vojtáš 提出）以及它的对偶 s = s_σ（书中记作 s_ω，Malykhin 提出）。至今既没有相等的证明，也没有人构造出 r < r_σ 或 s < s_σ 的模型。2024 年修订的一篇论文明确写着前者是开放问题；2026 年 3 月 MathOverflow 上专门问后者的帖子，回答的结论也是「看来仍然开放」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| r = r_σ（Vojtáš 问题） | 未解决 | 按定义 r ≤ r_σ。书中已说明要造出 r < r_σ 的模型需要新的力迫技巧（Brendle–Just–Laflamme 2000）。Cruz Chapital–Goto–Hayashi 的论文（arXiv 2023 年初版、2024 年 12 月修订，载 RIMS Kôkyûroku 2025）在证明 max{r, d} ≤ r^I_game ≤ max{r_σ, d} 时写明：r ≠ r_σ 是否相容仍是开放问题。没有检索到书成之后针对这个问题本身的特例或弱化结果。 |
| s = s_σ（Malykhin 问题） | 未解决 | 书成之前已知 s ≤ s_σ ≤ max{b, s}，并且 s < cov(M) 时 s = s_σ（Kamburelis–Węglorz 1996）。书成之后相关的结果有两条：Mildenberger–Raghavan–Steprāns 在 ZFC 中证明了 s = s_{ω,ω}，s_{ω,ω} 是夹在 s 与 s_σ 之间的另一个基数；Brendle–Raghavan 证明若存在长度为 s 的 club-splitting 序列则 s = s_σ。原问题本身没有闭合：2026 年 3 月 MathOverflow 上的回答写的是「ZFC 能否证明 s = s_σ 看来仍是开放的」。 |

**目前进展到哪一步**：两个问题都停在同一个位置：相等证不出来，不等的模型也造不出来。r 这一侧，2024 年的文献仍只能把相关的博弈型基数夹在 max{r, d} 与 max{r_σ, d} 之间，并直接说 r ≠ r_σ 的相容性是开放问题。s 这一侧，已知的限制是 s_σ ≤ max{b, s} 和「s < cov(M) 推出 s = s_σ」，所以要造 s < s_σ 的模型必须同时让 s < b，而且不能用不断加 Cohen 实数的迭代；2014 年得到的 ZFC 定理 s = s_{ω,ω} 只处理了一个更弱的中间基数。

**来源**

- [Cruz Chapital, Goto, Hayashi: Game-theoretic variants of cardinal invariants (arXiv:2308.12136v3; RIMS Kôkyûroku No.2315, 2025)](https://arxiv.org/pdf/2308.12136)（2024）：r 与 r_σ 能否不等（即 ZFC 是否证明 r = r_σ）在 2024 年仍是开放问题。该文对 σ-reaping 族的定义与书中 r_ω 的定义一致。
  > Of course, if r = rσ it would turn out that max{r, d} = rIgame . It is in fact an open question if it is consistent that r ̸= rσ .
- [MathOverflow: Cardinal characteristic s_σ（提问 Dominic van der Zypen，回答 Tristan van der Vlugt）](https://mathoverflow.net/questions/508929/cardinal-characteristic-frak-s-sigma)（2026）：s = s_σ 在 2026 年 3 月仍被认为是开放问题（措辞是「看来仍开放」），Blass 在《集合论手册》里也把它列为开放问题。
  > it appears to be open whether $\mathfrak s=\mathfrak s_\sigma$ is provable in $\mathsf{ZFC}$. The problem is mentioned as an open question in the chapter by Blass in the Handbook of Set Theory (Remark 4.7).
- [MathOverflow: Cardinal characteristic s_σ（同上，回答中的已知部分结果）](https://mathoverflow.net/questions/508929/cardinal-characteristic-frak-s-sigma)（2026）：Kamburelis–Węglorz 1996 的部分结果：s ≤ s_σ ≤ max{b, s}；s < cov(M) 时两者相等。
  > it is proved that $\mathfrak s\leq \mathfrak s_\sigma\leq\mathfrak{bs}=\max\{\mathfrak b,\mathfrak s\}$ (hence the appropriate notation $\mathfrak{bs}$) and furthermore that $\mathfrak s<\mathrm{cov}(\mathcal M)$ implies $\mathfrak s =\mathfrak s_\sigma$.
- [MathOverflow: Cardinal characteristic s_σ（同上，回答中关于 s_{ω,ω} 的部分）](https://mathoverflow.net/questions/508929/cardinal-characteristic-frak-s-sigma)（2026）：书成之后的相关结果：中间基数 s_{ω,ω}（s ≤ s_{ω,ω} ≤ s_σ）在 ZFC 中等于 s。
  > Mildenberger, Raghavan & Steprāns (2014) showed that $\mathfrak s=\mathfrak s_{\omega,\omega}$ is provable in $\mathsf{ZFC}$, using the characterisation $\mathfrak{bs}=\max\{\mathfrak b,\mathfrak s\}$ of Kamburelis & Węglorz.
- [Mildenberger, Raghavan, Steprāns: Splitting families and complete separability (arXiv 2012; Canad. Math. Bull. 2014)](https://arxiv.org/abs/1204.1810)（2012）：s = s_{ω,ω} 的一手来源。作者把它表述为回答 Raghavan–Steprāns 的问题，没有把它表述为 Malykhin 问题的部分解。
  > We answer a question from Raghavan and Stepr{ā}ns' paper on weakly tight families by showing that $\mathfrak{s} = {\mathfrak{s}}_{ω, ω}$.

备注：记号：书里的 r_ω、s_ω 在近年文献里写作 r_σ、s_σ（旧文献也有 ℵ0-splitting、s_ω 的写法）；引用前已核对来源里的定义与书中公式一致。s 一侧 2019 年以后的证据是 MathOverflow 上的一条回答，原文措辞是 appears to be open，不是经同行评审的论文，所以整篇置信度记 medium；r 一侧有 2024 年论文的明确表述。判断（推断，非来源原话）：s = s_{ω,ω}（2014）在逻辑上是 s = s_σ 的一个弱化形式，但 (ω,ω)-splitting 的要求比 σ-splitting 弱得多，原作者也没有把它当作 Malykhin 问题的部分解，所以没有据此把该子问题记成 partially_solved；按字面从宽解读规程也可以记 partially_solved，这一点请复核人裁量。2024–2026 专项检索没有找到声称证明或否定任一等式的论文或预印本；2024 年 12 月的 arXiv 2412.19556 仍把 s 与 s_σ 当作两个不同的基数分别处理（其中的模型里两者相等）。检索中见到一份 2026 年、来自不熟悉站点 hexagonmath.org 的预印本，只把 r = r_σ 称作 Vojtáš 的问题，未声称解决，没有用作证据。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/006.json`](../data/status/math/006.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
