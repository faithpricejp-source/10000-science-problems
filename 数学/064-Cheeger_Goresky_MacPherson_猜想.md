# Cheeger-Goresky-MacPherson 猜想

Cheeger-Goresky-MacPherson Conjecture

《10000 个科学难题·数学卷》第 64 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 low）

原文问：复射影空间里的代数簇 V，去掉奇点后带上 Fubini–Study 度量，它的 L² de Rham 上同调是否同构于 V 的交叉上同调（Cheeger–Goresky–MacPherson 猜想，1982 年）。成书时只知道维数不超过 2 和奇点孤立的情形；2021 年的论文仍写「一般情形未知」。2026 年 12 月 14 日，Zhi Hu 和黄鹏飞两位作者在南京大学主页上贴出 30 页稿件，宣布对任意复射影簇证明了整个猜想。这是一份十天前的初稿，作者自己说明是征求意见的预备版本，还没有查到任何作者以外的确认。

**声称的解法**：沿用 Ohsawa 处理孤立奇点的办法：给不完备的诱导度量 g 加上一个小的完备项得到 g_ε，再让 ε 趋于零。奇点不孤立时，围绕奇点的每个环形区域都碰到奇异集，原来的收敛论证失效；关键新步骤是证明中间次数上「闭形式有原函数，且原函数的范数被一个与 ε 无关的常数控制」。做法是反证：把一列可能的反例拼成一个取值在有界数列空间 ℓ^∞ 里的复形，用对维数的归纳证明这个复形算出的就是系数为 ℓ^∞ 的交叉上同调，从而得到一致的界。最后用一个带对数权的估计把结论从 g_ε 传回 g。

- 结果：声称：对任意纯维数的复射影簇 X，正则部分带诱导的 Fubini–Study 度量时，L² de Rham 上同调典范同构于 X 的中间 perversity 交叉上同调；同时得到 L² Stokes 定理（外微分的最小与最大闭延拓相同）和交叉上同调的 Hodge 分解。
- 作者与年份：Zhi Hu（南京理工大学）、Pengfei Huang（黄鹏飞，南京大学），2026

**目前进展到哪一步**：已有的确认：没有。稿件由两位具名、有单位的作者负责，摘要和主定理都不带保留地写「我们证明了」；声明说明用 ChatGPT 探索证明思路和润色文字，并把这份预备版本贴出来征求意见和更正。黄鹏飞主页写明修订版以后会上 arXiv，截至 2026 年 12 月 25 日 arXiv 上没有检索到。还缺：作者以外的专家核对、正式发表。若经同行评审发表，或被作者以外的人在已评审的论文、专家综述里当作已证结果引用，应改成「已解决」；若被指出漏洞或作者撤回，应退回「未解决」。声称之前已确认的状态是「未解决」：猜想只在正规曲面（Hsiang–Pati）和孤立奇点（Ohsawa）等成书前已知的情形成立。成书后的相关进展：Shentu 和 Zhao 2021 年的预印本对任意紧复空间构造了一个完备的埃尔米特度量，使 L² 上同调同构于交叉上同调，但那不是原问题里的 Fubini–Study 度量，也不典范。另有 Jiaming Luo 2025 年的预印本（arXiv:2508.17833）也宣布证明整个猜想，但它把「奇异层附近的度量渐近于链环上的锥型模型、链环是 Sasaki–Einstein 流形」当作给定，决定性的同构一步只以引用别人的理论带过，而一般代数簇上的 Fubini–Study 度量并不都是锥型的；Hu 和 Huang 的稿子也只称它为「一份提出的证明」。因此不把它算作解决声称。

**来源**

- [Hu, Huang: The Cheeger–Goresky–MacPherson conjecture for complex projective varieties（作者主页稿，2026-12-14）](https://math.nju.edu.cn/DFS/file/2026/12/16/20261216100138470rrmbi1.pdf)（2026）：两位作者宣布对任意复射影簇证明了整个猜想，度量就是诱导的 Fubini–Study 度量，与原文所问一致。
  > We prove the Cheeger–Goresky– MacPherson conjecture that the L2 de Rham cohomology of Xreg is canonically isomorphic to the middle perversity intersection cohomology of X. We also prove the L2 Stokes theorem and the Hodge decomposition.
- [Hu, Huang: The Cheeger–Goresky–MacPherson conjecture for complex projective varieties（作者主页稿，2026-12-14）](https://math.nju.edu.cn/DFS/file/2026/12/16/20261216100138470rrmbi1.pdf)（2026）：作者的保留：这是征求意见和更正的预备版本。
  > The authors have posted this preliminary version here to invite comments and corrections.
- [Hu, Huang: The Cheeger–Goresky–MacPherson conjecture for complex projective varieties（作者主页稿，2026-12-14）](https://math.nju.edu.cn/DFS/file/2026/12/16/20261216100138470rrmbi1.pdf)（2026）：稿件的 AI 使用声明。
  > the authors used OpenAI’s ChatGPT Plus (versions 6.1, 6.2, and 6.3) to explore proof strategies and to improve the exposition.
- [黄鹏飞主页（南京大学数学学院）](https://math.nju.edu.cn/jzyg/apypl/20250902/i336232.html)（2026）：作者主页确认稿件出处和状态：预备版本，修订版以后上 arXiv。
  > Comments on this draft: this is a preliminary version, posted here first, a revised version will appear on arXiv, any comments on this draft are welcome!
- [Shentu, Zhao: L²-representation of Hodge Modules (arXiv:2103.04030v1)](https://arxiv.org/pdf/2103.04030)（2021）：2021 年：猜想的一般情形仍未知，只有成书前的两类情形已证。
  > Conjecture 1.3 is solved affirmatively by W. C. Hsiang and V. Pati [18] for the case of normal surfaces, and by Ohsawa [29] for the case when X admits only isolated singularities. The general case is still unknown.
- [Shentu, Zhao: L²-representation of Hodge Modules (arXiv:2103.04030v1)](https://arxiv.org/pdf/2103.04030)（2021）：Shentu–Zhao 得到同构用的是自己构造的完备度量，不是 Fubini–Study 度量，也不典范。
  > However, the distinguished metric is not canonical.
- [Jayasinghe: An analytic approach to Lefschetz and Morse theory on stratified pseudomanifolds (arXiv:2309.15845v3)](https://arxiv.org/pdf/2309.15845)（2024）：2024 年版预印本的综述段落：已证的仍只有曲线、曲面和孤立奇点。
  > This was proven for the case of complex curves and surfaces and for the case of isolated singularities (see [Cru20, §2.4] for history, and progress on the conjecture).
- [Jayasinghe: An analytic approach to Lefschetz and Morse theory on stratified pseudomanifolds (arXiv:2309.15845v3)](https://arxiv.org/pdf/2309.15845)（2024）：一般代数簇上的 Fubini–Study 度量不必是（迭代）锥型度量，这正是 Luo 稿件当作给定的地方。
  > It is well known that the Fubini-Study metric on arbitrary algebraic varieties need not be a wedge metric
- [Hu, Huang: The Cheeger–Goresky–MacPherson conjecture for complex projective varieties（作者主页稿，2026-12-14）](https://math.nju.edu.cn/DFS/file/2026/12/16/20261216100138470rrmbi1.pdf)（2026）：Hu–Huang 对 Luo 2025 年稿件（文献 [22]）的提法：只是「一份提出的证明」。
  > See also [22, Proposition 6.1] for a proposed proof of the comparison.
- [Luo: Derived Stratified-Microlocal Framework and Moduli Space Resolution for the Cheeger-Goresky-Macpherson Conjecture (arXiv:2508.17833v2)](https://arxiv.org/pdf/2508.17833)（2025）：Luo 2025 年的预印本也宣布证明了整个猜想（未采信为解决声称，理由见 frontier）。
  > This work not only proves the CGM conjecture but also pioneers a universal framework

备注：定档理由和拿不准处：（1）记 claimed 依的是规程门槛 (a)：作者不带保留地断言已证明，没有称「候选证明」，也没有写人工核对未完成；保留的话只针对稿子还要修订。但稿件也没有明说全文已核对过，只叫 preliminary version，所以 confidence 记 low。若认为预备版本不够门槛，应改记 unsolved，稿件留在 frontier。（2）我把 Hu–Huang 稿的第 1–4 节（比较定理的全部证明）读了一遍，决定性的几步（一致估计 Proposition 3.1、中间次数 Proposition 4.8）都有写出的论证，不是只写断言；我没有逐步验算，这不算专家核对。（3）对 Luo 稿的评价（决定性一步只有断言）是我读第 3、6 节后的判断，属推断；「锥型度量一般不成立」有 Jayasinghe 的话为据。（4）Hu–Huang 提到 Ohsawa 1992 年曾为一般的比较定理引用自己的另一篇论文，但之后的文献（1998 年 Bressler–Saito–Youssin 谈其中的 Hodge 分解，2021 年 Shentu–Zhao 谈比较定理本身）仍当作未解决，所以不算成书前已解决。（5）检索时看到 Luo 和 Li 2025 年的预印本摘要自称补上了 Ohsawa 孤立奇点证明的一个缺口，正文没读，没有写进 frontier。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/064.json`](../data/status/math/064.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
