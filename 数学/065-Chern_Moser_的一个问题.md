# Chern-Moser 的一个问题

Problem of Chen-Moser

《10000 个科学难题·数学卷》第 65 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

在二维复空间里，有界区域的边界是三维曲面；如果边界在某一点与球面贴合得比一般情形更紧，这一点叫 CR 脐点。原文提了两个问题：强凸的紧超曲面是否至少有两个脐点；有没有完全没有脐点的紧例子（Chern 与 Moser 1974 年提出）。后一个已解决：Ebenfelt、Son、Zaitsev（2018 年发表于 Mathematical Research Letters）给出二维复空间里没有脐点的紧强拟凸超曲面，形状是三维环面。前一个还没有经过确认的答案：2026 年 12 月 15 日有一份预印本声称造出没有任何脐点的强凸例子，若正确，答案就是否定的，但贴出才十天，尚无评审或别人的确认。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1：强凸超曲面的脐点个数（CR 型 Hamburger 定理） | 未解决 | 已确认的只有特殊情形：成书前黄孝军与嵇善瑜证明实椭球面至少有 4 个脐点；成书后 Ebenfelt 与 Son（2017 年发表于 Mathematische Annalen）证明，带自由横截圆周对称、且商曲面不是环面的紧三维强拟凸 CR 流形至少有一整圈脐点，有界完全圆形区域的边界是其中一例。2026 年 12 月 15 日Zhiwei Wang 与 Chenlong Yue 的预印本声称给出否定答案：有强凸有界区域，边界是光滑实代数曲面，可任意接近标准球面，却没有任何脐点。作者称存在性命题已在 Lean 4 里形式化。稿件贴出仅十天，按规程不记「有解决声称」。 |
| 问题 2（Chern–Moser）：没有脐点的紧三维 CR 流形 | 已解决 | 存在。Ebenfelt、Son、Zaitsev 证明：对 ε>0，C² 中由 (log\|z\|)²+(log\|w\|)²<ε² 给出的有界强拟凸区域，边界是紧的，并且没有脐点；论文 2016 年上网，2018 年发表于 Mathematical Research Letters 25 卷。边界同胚于三维环面。Ebenfelt 2017 年的综述又给出拓扑更复杂的例子。Chern–Moser 原文还接着问有没有同胚于三维球面的例子，本文没有抄这半句；它是文献里说「尚未完全解决」的部分，2026 年 12 月的预印本声称也已解决。 |

**目前进展到哪一步**：（1）没有脐点的紧超曲面在 C² 中确实存在，已正式发表并被后来的论文引用；已知的已发表例子都不是球面形状。（2）2026 年 12 月 15 日的预印本 arXiv:2612.24659 声称造出边界同胚于三维球面、而且强凸的无脐点例子，会同时否定问题 1 并补完 Chern–Moser 问题的后半句。方法是把标准球面作小扰动，把「没有脐点」化成二维球面上一个六阶微分算子作用后处处不为零的条件，再构造显式多项式。已有的确认：作者说在 Lean 4 里形式化了存在性命题。还缺：别的专家的核对、同行评审，以及确认形式化的命题就是原问题。得到这些确认后，问题 1 应改记已解决（否定），整篇随之改为已解决。（3）三维欧氏空间里的对应猜想（凸闭曲面至少两个脐点）在实解析情形是定理；光滑情形 2026 年也有反例的声称（Alpöge 宣布，Ando 与 Umehara 另给简化构造），上述预印本的思路由此而来。

**来源**

- [Barrett, Grundmeier: Projective-umbilic points of circular real hypersurfaces in C^2 (Proc. Amer. Math. Soc. 2020; arXiv:1909.09542)](https://arxiv.org/pdf/1909.09542)（2019）：作者以外的经评审论文把 Ebenfelt–Son–Zaitsev 的例子（文中 [ESZ]）当既成事实使用。
  > of a compact strongly pseudoconvex hypersurface in ℂ2 without CR-umbilic points also
- [Wang, Yue: Three Spheres without CR Umbilics（arXiv:2612.24659v1，转引 Chern–Moser 1974 年论文第 247 页）](https://arxiv.org/pdf/2612.24659)（2026）：Chern–Moser 的原问写明嵌入 C²（转引）。
  > Are there compact manifolds(embedded in C2 ) without umbilical points?
- [Ebenfelt, Son, Zaitsev: A family of compact strictly pseudoconvex hypersurfaces in C^2 without umbilical points (Math. Res. Lett. 25 (2018), 75–84)](https://arxiv.org/abs/1609.02415)（2016）：一手来源：C² 中没有脐点的紧强拟凸超曲面，解决 Chern–Moser 问题。
  > is a compact strictly pseudoconvex CR manifold without umbilical points. This resolves a long-standing question in complex analysis that goes back to the work of S.-S. Chern and J. K. Moser in 1974.
- [Wang, Yue: Three Spheres without CR Umbilics (arXiv:2612.24659v1)](https://arxiv.org/pdf/2612.24659)（2026）：别的作者确认：问题 2 已由 Ebenfelt–Son–Zaitsev 解决，例子是三维环面。
  > resolved the first part of the Chern-Moser question by con- structing compact strictly pseudoconvex hypersurfaces without CR umbilics having the topology of a three-torus
- [Ebenfelt, Xiao, Xu: On the analytic and geometric aspects of obstruction flatness (Acta Math. Sinica)](https://arxiv.org/pdf/2212.04034)（2022）：两问（有没有紧例子、能不能在 C² 中）答案都是肯定的；Cartan 1933 年的例子不能嵌入 C²。
  > The answers to both questions turn out to be affirmative: An example in CP2 was actually found earlier by E. Cartan in [Car33] but it is not embeddable into C2 .
- [Ebenfelt, Son, Zaitsev（arXiv 全文 v1）](https://arxiv.org/pdf/1609.02415)（2016）：环面例子之后，球面形状的情形仍开放。
  > One could refine the Chern–Moser question in the introduction, so as to make it open again, by asking if the domain D ⊂ C2 could be found such that D is also diffeomorphic to the closed unit ball in C2
- [Son: The CR umbilical locus of a real ellipsoid in C^2 (J. Math. Anal. Appl. 518 (2023))](https://arxiv.org/pdf/2205.03342)（2022）：2022 年仍称没有「完全」解决，指球面形状的一半；环面例子当作既成事实。
  > Chern–Moser also posed a question (which has not been fully resolved yet) about the existence of nowhere umbilical boundaries in C2 , see [6] for a construction of such a boundary diffeomorphic to a three-torus.
- [Wang, Yue: Three Spheres without CR Umbilics (arXiv:2612.24659)](https://arxiv.org/abs/2612.24659)（2026）：对问题 1 的否定答案的声称，2026 年 12 月 15 日贴出的预印本。
  > We construct bounded strongly convex domains in $\mathbb{C}^2$ whose real algebraic boundaries have no CR umbilical points.
- [Wang, Yue: Three Spheres without CR Umbilics (arXiv:2612.24659v1)](https://arxiv.org/pdf/2612.24659)（2026）：预印本点明它回答的正是黄孝军–嵇善瑜提出的问题 1。
  > they asked whether every compact strongly convex hypersurface in C2 must have at least two CR umbilical points?
- [Wang, Yue: Three Spheres without CR Umbilics (arXiv:2612.24659v1)](https://arxiv.org/pdf/2612.24659)（2026）：作者自述存在性命题已在 Lean 4 里形式化。
  > we have formalized in Lean 4 the existence of a polynomial
- [Ebenfelt, Son: Umbilical points on three dimensional strictly pseudoconvex CR manifolds I (Math. Ann. 368 (2017), 537–560)](https://arxiv.org/abs/1508.02612)（2015）：带自由横截圆周对称时至少有一整圈脐点（商曲面不是环面）。
  > In the present paper, we consider compact, three dimensional, strictly pseudoconvex CR manifolds that possess a free, transverse action by the circle group $U(1)$. We show that every such CR manifold $M$ has at least one orbit of umbilical points
- [Ebenfelt, Son, Zaitsev（arXiv 全文 v1）](https://arxiv.org/pdf/1609.02415)（2016）：有界完全圆形区域的边界必有脐点。
  > boundaries of bounded, complete circular domains must have umbilical points.
- [Ebenfelt: The umbilical locus on the boundary of strictly pseudoconvex domains in C^2 (Int. J. Math. 2017)](https://arxiv.org/pdf/1704.03283)（2017）：综述给出拓扑更复杂的无脐点例子。
  > For every integer χ ≤ 0 such that χ = 0 mod 4, there exists a bounded strictly pseudoconvex domain D ⊂ C2
- [Ando, Umehara: A simple construction of smooth counterexamples to the Loewner and Carathéodory conjectures (arXiv:2610.34036v2)](https://arxiv.org/abs/2610.34036)（2026）：经典脐点猜想光滑情形的反例声称，是上述预印本的思路来源。
  > In a recent announcement, Alpöge presented smooth counterexamples to the Loewner and Carathéodory conjectures and credited John-Paul Smith.

备注：二审情况（2026-12-25）：Gemini 把问题 1 判有解决声称，理由是 Wang–Yue 的预印本附 Lean 形式化，占门槛 (b)。主会话打开了作者固定在 3ffc87a 的仓库（README、IntegerExample.lean、Verify.lean、Cartan.lean）：机器检查的主定理是「存在四元整系数多项式 S，S(0)<0、零点集非空、{S≤0} 在闭单位球内、实 Hessian 处处不小于 2I、行列式 Q(S) 在 {S=0} 上处处非零」，强凸和 Q 非零都在内；Verify.lean 写着只依赖 Lean 的三条标准公理（我没有自己编译）。但 Q 是仓库自己定义的行列式，「Q 的零点就是 CR 脐点」（Ebenfelt–Zaitsev 2019 年已发表的判据）、与球面微分同胚、C∞ 逼近三步，README 写明不在形式化范围内。所以形式化的是构造的代数部分，不是「没有 CR 脐点」这个命题本身，命题也不是用公认定义的对象写出的，不够门槛 (b)；稿件贴出才十天，问题 1 维持未解决。若「近几周的预印本不记声称」这条判法改了（已列为拍板项），或过几周没有人指出问题，问题 1 改记有解决声称，整篇随之变成有解决声称。
整篇的部分解决只靠问题 2 一条：它是原文单列、并明写「现在仍然没有解决」的问题，不是背景。基线：若把原文「可嵌入」读成可嵌入任意维复空间，Cartan 1932–33 年分类出的齐性例子（球面与 C³ 中二次曲面的交）早就是答案；但原文说的是 Chern–Moser 提出而未解决的那一问，Chern–Moser 原文写明嵌入 C²（2612.24659 第 1 页转引 1974 年论文第 247 页，已列入证据；我没有直接核对 1974 年原文），而 Cartan 的例子都不能嵌入 C²，所以按 C² 判。作者以外的确认：Barrett–Grundmeier 2020 年发表的论文把它的例子当事实用；Son 2022 年与 Ebenfelt–Xiao–Xu 两篇都有原作者在内。Son 2022 年说「not fully resolved yet」指同胚于球面的后半句，原文没有抄这半句，因此不影响这一条。若坚持读成任意维可嵌入，这一条就属「成书前已有答案」，按现行规则记 unsolved，整篇也变成 unsolved。最容易被反对的一点就是这两种读法，confidence 记 medium。问题 1 的预印本只有十天，按「近几周的预印本不记 claimed」处理；我读了全文的定理和证明思路，没有逐步核对，也没有打开它的 Lean 仓库。作者披露用过 ChatGPT 帮助搜索种子函数。经典脐点猜想的反例由 Alpöge 宣布并写明用了 AI，用的是哪家模型我没有查；他另有工作借助 Claude，核查者也是 Claude，特此说明，这部分只作背景，不影响判档。原文末段说研究不变曲线的动力学「将是一个非常有意义的问题」，只是展望，没有可判定的问句，不单列。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/065.json`](../data/status/math/065.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
