# 庞加莱 (Poincaré) 圆盘上调和映射的 舍恩 (Schoen) 猜想

The Schoen's Conjecture on Harmonic Maps of The Poincaré Disc

《10000 个科学难题·数学卷》第 126 篇。原文不在本仓库，下面是核查记录。

> **现状**：已解决（核查日期 2026-12-25，把握 high）

给定圆周到自身的一个不太剧烈的变形（拟对称同胚），能不能把它延伸到整个圆盘内部，使延伸出来的映射在双曲几何下能量最均衡（调和），同时形状畸变有界（拟共形），而且只有一种延伸办法？Schoen 猜想答案是肯定的；用原文的话说，就是映射 ψ 是双射。唯一性在 1990 年代初已由 Li 与 Tam 证明，难点是存在性（ψ 是满射）。Marković 证明了存在性，论文 2017 年发表在《美国数学会杂志》，猜想由此成立，并被后来的文献当作定理使用。

**解决方法**：关键是一个只依赖于畸变常数 K 的估计：同一边界值的调和拟共形映射与任一 K-拟共形映射之间的双曲距离有一致上界。做法是分析映射到原点的双曲距离函数，用格林公式和调和映射方程推出矛盾；再用光滑边界值的已知结果逼近一般边界值。

- 结果：肯定的解决：单位圆周的每个拟对称同胚都有唯一的拟共形调和扩张到双曲平面，即 ψ: B(Δ)→T(Δ) 是双射。
- 作者与年份：Vladimir Marković（存在性）；唯一性由 Peter Li 与 Luen-Fai Tam 在成书前证明，2017

**目前进展到哪一步**：（1）推广：Marković 2015 年先证明了三维双曲空间的对应命题；Lemm 与 Marković 证明了三维以上的实双曲空间；Benoist 与 Hulin 2017 年在《数学年刊》证明了所有秩一对称空间之间的拟等距映射都与唯一的调和映射相距有界。（2）另外的证明：Riestenberg 与 Smillie 2025 年的预印本给出一个更一般的判据，推广到目标为高秩对称空间的情形；Martin 与 Yao 2026 年 10 月的预印本用变分方法重新证明了 Schoen 猜想，并给出显式常数。（3）拟共形条件去掉之后唯一性不再成立：Kalaj 与 Zhong 2026 年 12 月的预印本称，圆周的每个同胚都有连续统多个调和微分同胚扩张；这与本猜想不矛盾，因为本猜想的唯一性限于拟共形的扩张。

**来源**

- [Marković: Harmonic maps and the Schoen conjecture（J. Amer. Math. Soc. 30 (2017) 799–817；摘要）](https://doi.org/10.1090/jams/881)（2017）：一手来源：评审刊物上的证明。
  > This proves the Schoen conjecture.
- [Marković（同上，牛津大学机构库稿件，2017-02-11）](https://ora.ox.ac.uk/objects/uuid:330dbef7-4011-4b7f-a921-cb025d00a01b/files/s3n203z49h)（2017）：前面是 Schoen 猜想的完整陈述（存在且唯一）；唯一性是成书前 Li–Tam 的结果。
  > The uniqueness part of this conjecture was established in
- [Marković（同上，引言，定理 1.2 之后）](https://ora.ox.ac.uk/objects/uuid:330dbef7-4011-4b7f-a921-cb025d00a01b/files/s3n203z49h)（2017）：万有 Teichmüller 空间由有界全纯二次微分空间参数化，即原文的 ψ 是双射。
  > can be parametrized by the space of bounded holomorphic quadratic differentials by taking the Hopf differential of the harmonic
- [Benoist, Hulin: Harmonic quasi-isometric maps between rank one symmetric spaces（Ann. of Math. 185 (2017)；读到的是 arXiv:1508.06425v1）](https://arxiv.org/pdf/1508.06425)（2015）：作者以外的学者在评审刊物的论文里把它当作已解决。
  > thus solving the initial Schoen conjecture
- [Riestenberg, Smillie: Harmonic maps to Hadamard spaces and a universal higher Teichmüller space (arXiv:2511.11469)](https://arxiv.org/pdf/2511.11469)（2025）：近年文献当作既成事实。
  > until it was finally resolved in the affirmative by Markovic in 2015
- [Martin, Yao: Integrable distortion I (arXiv:2610.25580)](https://arxiv.org/pdf/2610.25580)（2026）：2026 年的文献仍认可，并给出另一个证明。
  > resolved the general existence problem
- [Marković: Harmonic maps between 3-dimensional hyperbolic spaces（Invent. Math. 199 (2015)）](https://arxiv.org/abs/1308.1710)（2013）：三维的对应命题。
  > thus confirming the well known Schoen Conjecture in dimension 3
- [Lemm, Marković: Heat flows on hyperbolic spaces（J. Differential Geom. 108 (2018)）](https://arxiv.org/abs/1506.04345)（2015）：三维以上的实双曲空间。
  > This implies the Schoen-Li-Wang conjecture
- [Kalaj, Zhong: Hyperbolic harmonic extensions of circle homeomorphisms (arXiv:2612.25698)](https://arxiv.org/abs/2612.25698)（2026）：不要求拟共形时唯一性不成立。
  > Even with these data fixed, there are continuum many extensions.

备注：原文的未决句子有两处：“ψ 是否是双射”和“ψ 是否为满射，即是否每个拟对称同胚都能拟共形调和扩张”。后一句是前一句里未解决的一半，并进同一个命题判，没有另列。没有别的未决句子被并掉。
基线：单射（唯一性）成书前已由 Li–Tam 证明，原文引了这两篇但没有说明；满射（存在性）成书后才由 Marković 证明。Marković 自己 2002 年的论文（原文文献 [9]）只是部分结果。没有查到 2009 年 5 月以前的完整证明或反例。
最容易被反对的一点：有没有人独立验证。发表在评审刊物，Benoist–Hulin 在《数学年刊》的论文里引为已解决，并在更一般的情形另给证明，所以不成问题。
posed 里的问句没有“尚未证明”字样，但原文称它为猜想，并说“许多人对此进行了研究”。
Benoist–Hulin 的 arXiv 稿把 Marković 的论文标为 2015 年预印本；没有在 arXiv 上找到它的预印本，全文读的是牛津大学机构库稿件。美国数学会的文章页经阅读接口只抓到期刊首页，没有引用。Benoist–Hulin 读到的是 2015 年 8 月的 arXiv 第 1 版，年份按它写。
Martin 与 Yao 的稿件写明用 Claude 和 GPT 校对，并由它们提示补上了论证中的缺口；核查者也是 Claude，特此说明，判定不依赖这份稿件。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/126.json`](../data/status/math/126.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
