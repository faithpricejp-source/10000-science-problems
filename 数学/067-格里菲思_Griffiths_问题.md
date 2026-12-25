# 格里菲思 (Griffiths) 问题

Problem of Griffiths

《10000 个科学难题·数学卷》第 67 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

紧复流形上的向量丛有两种「正」：一种是代数的，叫丰富；一种是微分几何的，要求能配上一个处处正弯曲的度量（Griffiths 正定）。后者推出前者早就知道，Griffiths 1969 年猜想反过来也对。曲线（一维）情形 1973 年已证。2026 年 9 月，Du 与 Xie 的预印本声称给出反例：在一个二维阿贝尔曲面上有秩 2 的丰富向量丛，配不出这样的度量，也就是猜想从二维起就不成立。此后 OpenAI 的模型用另一种方法、Liu 与 Wan 沿用 Du–Xie 的思路，又各给出反例，别的学者已在预印本里写「猜想已被推翻」；但到 2026 年 12 月没有查到哪一份经过期刊评审，所以记为「有解决声称」。

**声称的解法**：先在两个线丛的直和附近找出一个积分形式的曲率障碍，它排除半正度量，并且在小形变下保持；再在同样陈类的稳定层模空间里找到一个丰富的丛（由射影平面上的丛拉回）。模空间不可约，「丰富」又是开条件，所以丰富的丛处处稠密，其中必有落在障碍邻域里的，就是反例。

- 结果：否定解决（声称）：存在阿贝尔曲面 X=C×C（C 是椭圆曲线 y²=x³−x）上的秩 2 丰富全纯向量丛，它不容许任何光滑的 Griffiths 半正定 Hermite 度量，因而更没有 Griffiths 正定度量。
- 作者与年份：Yun-Heng Du, Song-Yan Xie，2026

**目前进展到哪一步**：声称与确认：（1）Du–Xie 的预印本 arXiv:2609.26504（2026 年 9 月 22 日）给出完整证明；两位作者说明探索和打磨部分构造与证明时用过生成式 AI，最终论证由他们自己核对并负责。（2）OpenAI 一个未公开的内部模型在 9 月 24 日的稿件里用另一种方法，在二次曲面 P¹×P¹ 上给出一族反例，附 Lean 形式化；来源是公司公开的稿件库，不是经评审的论文，库的说明自称是「原始研究数据」。（3）Kefeng Liu 与 Xueyuan Wan 9 月底的预印本借用 Du–Xie 的思路，在每个 Hirzebruch 曲面上造出更强的反例，连更宽的 Finsler 型度量也排除。（4）Pingali（此前多年研究这一猜想的正面路线）参与的一篇 2026 年 11 月预印本（他写附录）写明猜想「最近已被推翻」，引的就是 Du–Xie。还缺：期刊评审，或专家综述写明已解决。Du–Xie 或其中任何一份正式发表，或在经评审的论文里被当作定理引用，就应改记已解决（否定）。
反例不影响的部分：曲线情形仍是定理，Murakami 又给出一个用 Demailly 方程组的新证明（2026 年发表于 Mathematische Annalen）；E⊗det E 的正定性（Berndtsson）仍然成立。反例之后的新问题是哪些自然的丰富丛（例如丰富的余切丛）有正定度量。

**来源**

- [Du, Xie: Ample vector bundles without Griffiths-semipositive metrics (arXiv:2609.26504v1)](https://arxiv.org/abs/2609.26504)（2026）：一手来源：猜想的反例（预印本）。
  > We construct a rank-two ample holomorphic vector bundle on an abelian surface that admits no smooth Griffiths-semipositive Hermitian metric, thereby giving a counterexample to the Griffiths conjecture.
- [Du, Xie（arXiv 全文 v1）](https://arxiv.org/pdf/2609.26504)（2026）：主定理的准确陈述。
  > Theorem 1.1. There exists an ample holomorphic vector bundle E of rank two on X which admits no smooth Griffiths-semipositive Hermitian metric. In particular, E admits no smooth Griffiths-positive Hermitian metric.
- [Du, Xie（arXiv 全文 v1）](https://arxiv.org/pdf/2609.26504)（2026）：作者用过生成式 AI，但全文由作者核对并负责。
  > The authors independently verified the final arguments and take full responsibility for the paper.
- [Damase, Khare（附录 Vamsi P. Pingali）: Strong Bessis-Moussa-Villani property, commutation of operators, and applications (arXiv:2611.37945)](https://arxiv.org/pdf/2611.37945)（2026）：别的作者把反例当既成事实；文献 [23] 就是 Du–Xie 的 arXiv:2609.26504。
  > Unfortunately, the Griffiths conjecture has been disproven recently [23].
- [Liu, Wan: Stable ample vector bundles without semipositive Kobayashi curvature (arXiv:2609.37309)](https://arxiv.org/pdf/2609.37309)（2026）：别的作者复述反例。
  > Recently, Du–Xie [4] constructed a counterexample to the Griffiths conjecture: an ample rank-two vector bundle on an abelian surface admitting no Griffiths-semipositive Hermitian metric.
- [Liu, Wan（arXiv 全文）](https://arxiv.org/pdf/2609.37309)（2026）：他们自己的例子（Hirzebruch 曲面上）同样排除 Griffiths 半正定度量，是另一份反例。
  > This also excludes positive Kobayashi curvature and Griffiths-semipositive Hermitian metrics, as noted in Remark 3.6.
- [OpenAI: Ample rank-two bundles on the quadric surface without Griffiths-positive metrics（公司稿件库，2026 年 9 月 24 日）](https://raw.githubusercontent.com/openai/math/main/preprints/ample-rank-two-bundles-on-the-quadric-surface-without-griffiths-positive-metrics-September-24-2026/paper.pdf)（2026）：AI 系统给出的另一份反例，在 P¹×P¹ 上。
  > but admit no smooth strictly Griffiths-positive Hermitian metric for all sufficiently large powers.
- [openai/math 稿件库：第 050 号的 Lean 形式化说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/050.md)（2026）：形式化的范围包括这族丛的丰富性和没有正定度量。
  > are ample for every positive power but admit no such metric for all sufficiently large powers.
- [openai/math 稿件库说明](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：该稿件库自己的定性：不是经评审的论文。
  > In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers.
- [On a construction of hermitian metrics on holomorphic vector bundles (arXiv:2609.00326)](https://arxiv.org/pdf/2609.00326)（2026）：反例出现前三周，文献仍称二维以上开放。
  > Proofs have been attempted repeatedly, but for dim S ≥ 2 the conjecture is still open.
- [Murakami: An analytic proof of Griffiths' conjecture on compact Riemann surfaces (arXiv:2509.23201)](https://arxiv.org/abs/2509.23201)（2025）：曲线情形是定理，近年又有新证明。
  > In this paper, we present a new proof of this conjecture on compact Riemann surfaces using a system of PDEs introduced by Demailly.
- [Berndtsson: Curvature of vector bundles associated to holomorphic fibrations (Ann. of Math. 169 (2009), 531–560)](https://arxiv.org/abs/math/0511225)（2005）：成书时的基线：原文说的「实质性突破」。
  > among them a partial result on a conjecture of Griffiths on the positivity of ample bu

备注：原文的命题「丰富的向量丛必定是 Griffiths 正定的」按通行说法理解为「容许一个 Griffiths 正定的 Hermite 度量」。预印本贴出已三个月，不属于「近几周」；满足 claimed 门槛的 (a)（具名作者断言已证并核对过全文）和 (c)（作者以外的学者复述、沿用）。没有记 solved 的理由：没有查到期刊发表，复述它的也都是预印本。我读了 Du–Xie 的定理、构造和最后一步的论证，没有逐步核对计算。
MathWorld 条目（2026 年 10 月）写 Toledo（2026）独立验证了 OpenAI 那份的形式化定理，我没有找到 Toledo 的原文，只当线索。OpenAI 稿件是否由人核对过全文，稿件没有说明；它附有 Lean 形式化，形式化的命题与猜想是否一致，我没有打开代码核对。Du–Xie 没有写明用的是哪家的模型，无法排除 Claude；核查者自己是 Claude，特此说明。Liu–Wan 写明用过 ChatGPT 辅助。
有没有经评审的论文引用反例：查了 Ballal–Pingali（J. Geom. Phys. 2026，doi 10.1016/j.geomphys.2026.105934），期刊页返回验证码页，读不到正文；它的 arXiv 版 2409.00321 没有提到反例。若期刊版或别的经评审论文把反例当作既成结果引用，就应改记 solved。
成书前没有反例或证明：2026 年 9 月初的论文仍称二维以上开放。Griffiths 同一时期还猜想过正定丛的陈形式的正性（另一问题，2026 年 10 月 Du 也有反例声称），原文没有提，不列。springer.com 上 Murakami 论文的页面返回 503，发表信息（Math. Ann. 394 (2026), article 36）取自 Du–Xie 的文献表。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/067.json`](../data/status/math/067.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
