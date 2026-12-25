# Smashing 子范畴上的公开问题

An Open Problem on Smashing Subcategories

《10000 个科学难题·数学卷》第 27 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

原文问「已知的紧生成三角范畴里哪些满足 smashing 猜想」，并点了两个当时未决的范畴。其一已有答案：稳定同伦范畴不满足。Burklund、Hahn、Levy、Schlank 2023 年证明在每个素数、每个不小于 2 的高度上，望远镜局部化与色展局部化不同，即 Ravenel 的望远镜猜想不成立（高度 1 成立，是原文提到的 Mahowald、Miller 的结果）。其二，自入射 Artin 代数的稳定模范畴，一般情形没有查到证明或反例，已知情形从有限群代数扩大到了有限群概形。「哪些范畴满足」这个总问题本身没有终点，仍在逐类推进。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 稳定同伦范畴（Ravenel 望远镜猜想） | 已解决 | 答案是否定的。Burklund–Hahn–Levy–Schlank（预印本 2023 年 10 月）证明：对每个素数 p 和每个高度 n+1≥2，望远镜局部化与色展局部化不同。反例来自代数 K 理论：让 Z 通过 Adams 运算作用在 BP⟨n⟩ 上，其同伦不动点的 T(n+1)-局部化代数 K 理论不是 K(n+1)-局部的。论文到 2026 年 12 月仍只有 arXiv 第一版，但已被他人在同行评审刊物上当作定论引用（Hrbek，Tunisian J. Math. 2025：「已被否定地解决」），按规程记为已解决。 |
| 自入射 Artin 代数的稳定模范畴 | 未解决 | 一般情形没有查到证明，也没有查到反例。已知情形有扩大：Benson–Iyengar–Krause–Pevtsova（J. Amer. Math. Soc.，2017 年在线发表）把有限群代数的结果推广到域上的有限群概形，对张量理想的 smashing 子范畴证实了猜想。模范畴版本的望远镜猜想方面，2021 年的一份综述性报告称一般命题的进展仍限于带额外有限性假设的特例，已证明的是把「有限型」换成「可数型」的弱化版本（Šaroch–Šťovíček）。 |
| 总问题：哪些紧生成三角范畴满足 smashing 猜想 | 开放方向（无明确判据） | 这是分类性的问题，没有单一的完成判据。交换环和概形的导出范畴是推进得最细的一类：诺特概形都满足，一般不满足；Hrbek（2025）证明拟紧拟分离概形 X 的导出范畴满足猜想，当且仅当每个茎 O_x 的剩余域作为可定义张量理想生成 D(O_x)，从而把问题化到局部环上。Balchin–Tecklenburg（2024 预印本）分类了有限维赋值整环导出范畴的全部 smashing 理想，并构造出猜想不成立的无穷多个交换环。 |

**目前进展到哪一步**：点名的两个范畴一个有了定论、一个没有。稳定同伦范畴：望远镜猜想在高度 1 成立、在所有不小于 2 的高度和所有素数处不成立（Burklund–Hahn–Levy–Schlank 2023），所以它不满足 smashing 猜想。自入射代数的稳定模范畴：已知范围从有限群代数扩大到有限群概形（2017），一般的自入射 Artin 代数仍未决。总问题上，交换环与概形的导出范畴已有茎局部的判据（Hrbek 2025）和成批的正反例（Bazzoni–Šťovíček、Balchin–Tecklenburg），但没有适用于一切紧生成三角范畴的刻画。

**来源**

- [Burklund, Hahn, Levy, Schlank: K-theoretic counterexamples to Ravenel's telescope conjecture (arXiv:2310.17459v1)](https://arxiv.org/abs/2310.17459)（2023）：一手来源：在每个素数、每个不小于 2 的高度上，望远镜局部化与色展局部化不同，并给出具体反例。
  > At each prime $p$ and height $n+1 \ge 2$, we prove that the telescopic and chromatic localizations of spectra differ. Specifically, for $\mathbb{Z}$ acting by Adams operations on $\mathrm{BP}\langle n \rangle$, we prove that the $T(n+1)$-localized algebraic $K$-theory of $\mathrm{BP}\langle n \rangle^{h\mathbb{Z}}$ is not $K(n+1)$-local.
- [Hrbek: Telescope conjecture via homological residue fields with applications to schemes (arXiv:2311.00601v5; Tunisian J. Math. 7 (2025), no. 1)](https://arxiv.org/pdf/2311.00601)（2024）：作者以外的人在同行评审刊物的论文里把该结果当作定论；并说明望远镜猜想等价于「稳定同伦范畴的每个 smashing 局部化都由有限谱给出」，即原文说的 smashing 猜想。
  > The (TC) for SH has had a long and rocky history, but has been recently settled in the negative by Burklund, Hahn, Levy, and Schlank [BHLS23]. In an equivalent formulation, (TC) asks if every smashing localization of SH is equivalent to a localization away from a set of finite spectra, a property formulated by Bousfield [Bou79].
- [Wikipedia: Ravenel's conjectures](https://en.wikipedia.org/wiki/Ravenel%27s_conjectures)（2026）：否证的公布时间（2023 年 6 月 6 日）和预印本提交时间。
  > On June 6, 2023, Robert Burklund, Jeremy Hahn, Ishan Levy, and Tomer Schlank announced a disproof of the telescope conjecture. Their preprint was submitted to the arXiv on October 26, 2023.
- [Benson, Iyengar, Krause, Pevtsova: Stratification for module categories of finite group schemes (arXiv:1510.06773v3; J. Amer. Math. Soc., doi:10.1090/jams/887)](https://arxiv.org/pdf/1510.06773)（2017）：有限群概形的稳定模范畴：对张量理想的 smashing 子范畴，望远镜猜想成立（由有限群推广而来）。
  > The following result confirms this conjecture for StMod G, at least for all smashing sub- categories that are tensor ideal.
- [Pacchiarotti (advised by J. Trlifaj): A Proof of the Countable Telescope Conjecture for Module Categories (arXiv:2201.10347v1)](https://arxiv.org/pdf/2201.10347)（2021）：模范畴版本的望远镜猜想（Krause–Solberg 为自入射 Artin 代数的稳定模范畴提出、后推广到一般环）：到 2021 年一般命题只在特例下成立，已证明的是可数型的弱化版本。
  > However, the advancements towards the general statement are again only limited to special cases satisfying some further finiteness assumptions, whereas in [20] Saroch and Stovicek proved a weaker and arguably more natural version of it, namely the Countable Telescope Conjecture for Module Categories (CTCM).
- [Hrbek: Telescope conjecture via homological residue fields with applications to schemes (arXiv:2311.00601v5; Tunisian J. Math. 7 (2025), no. 1)](https://arxiv.org/pdf/2311.00601)（2024）：概形的导出范畴：诺特概形都满足，一般不满足，所以「哪些满足」是个需要逐类回答的问题。
  > There, it turns out that (TC) is a property rather than a conjecture, as it is satisfied by some schemes including all of the noetherian ones (as shown by Neeman [Nee92] in the affine case, and Alonso, Jeremías, and Souto [ATJLSS04] in the non-affine case), but fails in general (Keller’s counterexample [Kel94]).
- [Hrbek: Telescope conjecture via homological residue fields with applications to schemes (arXiv:2311.00601v5; Tunisian J. Math. 7 (2025), no. 1)](https://arxiv.org/pdf/2311.00601)（2024）：2025 年的判据：概形导出范畴上的望远镜猜想可以逐茎检验。
  > Theorem A (Theorem 4.2). Let X be a quasi-compact and quasi-separated scheme. Then the following are equivalent: (i) (TC) holds for D(X), (ii) for each x ∈ X, the residue field k(x) generates D(Ox ) as a definable ⊗- ideal.
- [Hrbek: Telescope conjecture via homological residue fields with applications to schemes (arXiv:2311.00601v5; Tunisian J. Math. 7 (2025), no. 1)](https://arxiv.org/pdf/2311.00601)（2024）：交换环导出范畴上已知的正反例（Neeman、Stevenson、Bazzoni–Šťovíček、Dwyer–Palmieri）。
  > our method recovers most, if not all, of the known examples and counterexamples for validity of (TC) in D(R), including the results of Neeman [Nee92], Stevenson [Ste14], Bazzoni and Šťovíček [BŠ17], and Dwyer and Palmieri [DP08].
- [Balchin, Tecklenburg: Classifying smashing ideals in derived categories of valuation domains (arXiv:2407.11791)](https://arxiv.org/abs/2407.11791)（2024）：有限维赋值整环的导出范畴：smashing 理想已完全分类，并得到猜想不成立的无穷多个交换环。
  > we give a complete classification of the frame of smashing ideals for the derived category of a finite dimensional valuation domain. In particular, we give an explicit construction of an infinite family of commutative rings such that the telescope conjecture fails and which generalise an example of Keller.

备注：判定依据的说明。（1）子问题一按「同行公认」记为已解决：Burklund–Hahn–Levy–Schlank 的论文在 arXiv 上仍是 2023 年 10 月的第一版、没有期刊信息（2026-12-25 查看摘要页）；tinyfish 命中的作者简历（2026 年 6 月）也只列 arXiv 号，这一条只看了搜索摘要、没有读原页。Hrbek 的论文发表在 Tunisian J. Math. 7 卷 1 期（2025，已读期刊页确认），正文把它当作已成立的结果并引用其 Theorem A。若日后该预印本被撤回或发现缺口，这一条应退回 claimed。（2）子问题二记为未解决是基于「没有查到一般情形的证明或反例」，并没有找到 2019 年以后明确写着「自入射 Artin 代数的稳定模范畴上该猜想仍开放」的同行评审来源；能引的最近表述是 2021 年一份由 Trlifaj 指导的综述性报告（非同行评审），所以整篇置信度记 medium。原文说 Benson–Iyengar–Krause 对群代数「已证明该猜想」，而他们后续论文的原话是对张量理想的 smashing 子范畴证实了猜想（平凡模生成 stmod 时一切局部化子范畴都是张量理想）。（3）整篇状态按规程的多子问题规则取：有子问题已解决、其余仍开放，记部分解决。2024–2026 年专门搜过：除上面列的导出范畴方向的新结果和一篇把望远镜猜想推广到一般对称幺半 ∞-范畴的预印本（arXiv:2609.03375）外，没有发现针对自入射代数稳定模范畴的新结论。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/027.json`](../data/status/math/027.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
