# 双线性希尔伯特 (Hilbert) 变换的 $L^{p}$ 有界性

$L^{p}$ Estimates for The Bilinear Hilbert Transform

《10000 个科学难题·数学卷》第 131 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

Hilbert 变换是信号分析里最基本的一种积分运算。把两个函数沿相反方向平移后相乘再做这种积分，就是双线性 Hilbert 变换 H_α（α 是第二个函数平移的比例）。“有界”是说输出的大小能被输入的大小控制住。Lacey 与 Thiele 在 1990 年代证明输出指标 p>2/3 时有界。原文留下两个问题：1/2<p≤2/3 时还成立吗；换成三个函数相乘的三线性版本，有界性如何。2026 年 12 月中旬两组数学家各自贴出预印本，声称第一个问题答案是肯定的，但只处理 α=1 的对称情形，也才贴出不到两周。三线性版本在 2026 年 10 月有了第一个结果：OpenAI 公布了一个特定比例、一个特定指标的证明，数学家 Joris Roos 用 Lean 做了机器检查，另一位数学家 Bingyang Hu 又扩大了指标范围；一般情形仍未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 双线性 Hilbert 变换在 1/2<p≤2/3 时的有界性 | 未解决 | 到 2026 年 11 月仍是公开问题。当月 Di Plinio 与 Hu 各自的预印本得到临界线 p=2/3 上的弱型估计。12 月 13 日Mingming Cao、Dachun Yang、Wen Yuan、Yirui Zhao，12 月 14 日 Alves 与 Grafakos，各自贴出预印本，声称对对称情形 α=1 证明了 1/2<p≤2/3 全部有界。两份都是只有几天的文字稿，都写明用过 AI；Alves–Grafakos 写明推广到其他 α 还需要补上的验证没有给出。 |
| 三线性 Hilbert 变换的有界性 | 未解决 | 成书前只知道反面结果：指标太靠近 1 时无界（Demeter，2007 年预印本）。成书后沿曲线的“弯曲”版本先被解决（Hu–Lie）。2026 年 10 月 OpenAI 公布的稿件证明三个函数平移比例为 1、2、3 时从 L³×L³×L³ 到 L¹ 有界；自动审查工具曾指出其中一条引理漏写条件，Hu 说明补上即可；Joris Roos 完成了 Lean 4 形式化。Hu 的预印本推到 2<p₁,p₂,p₃<∞ 且 2/3<r<2 的范围。其他比例和更大的指标范围没有解决。 |

**目前进展到哪一步**：（1）双线性：2026 年 11 月得到 p=2/3 上的弱型估计；12 月 13、14 日两组人独立声称 α=1 时 1/2<p≤2/3 全部有界；同时 Alves 与 Grafakos 证明端点 (1,1,1/2) 处连受限弱型估计也不成立，所以这个范围若成立就到头了。还缺：一般 α 的证明、同行评审、别人的核对。（2）三线性：比例 1、2、3 且指标为 (3,3,3) 的情形由 OpenAI 的稿件给出，并经 Roos 的 Lean 形式化检查（主定理的陈述由人写，证明由机器生成，2026 年 10 月登记）；Hu 随后扩大到所有输入指标大于 2、输出指标介于 2/3 与 2 之间。还缺：一般比例 α、输入指标不大于 2 的范围，以及同行评审。Benea、Bernicot、Lie 在 2026 年 11 月的论文里仍把三线性情形当作开放的重大问题，理由是稿件写法不规范、没有官方的 Lean 形式化、自动审查工具 OSVerify 标出过疑似缺口；Hu 的论文附注说明 OSVerify 指出的一处是引理漏写了一个包含关系，补上后论证成立。（3）什么情况下改档：α=1 的两份预印本若经几周核对站住，且补上一般 α，第一问应改记“已有解决声称”；评审发表后再改“已解决”。

**来源**

- [Cao, Yang, Yuan, Zhao: The Bilinear Hilbert Transform in the Full Hölder Range (arXiv:2612.20981，2026-12-13)](https://arxiv.org/abs/2612.20981)（2026）：声称解决问题 1（只写 f(x−t)g(x+t) 的对称情形）。
  > This extends the theorem of Lacey and Thiele to the remaining range $\frac12 < r \leq \frac23$.
- [Alves, Grafakos: The bilinear Hilbert transform in the full range of exponents (arXiv:2612.22828，2026-12-14)](https://arxiv.org/abs/2612.22828)（2026）：另一组独立的声称，范围为 1/2<p<∞。
  > We prove that the bilinear Hilbert transform maps
- [Alves, Grafakos（同上，第 2.1 节）](https://arxiv.org/pdf/2612.22828)（2026）：定理只管对称情形；下文说推广到一般斜率还需要进一步的估计。
  > The theorem concerns the symmetric transform (1.1). The extension to arbitrary non-
- [Alves, Grafakos（同上，第 14.2 节）](https://arxiv.org/pdf/2612.22828)（2026）：一般 α 的验证没有给出，所以原文的 H_α 问题没有全部覆盖。
  > These verifications are not supplied here and no uniform assertion
- [Hu: Weak L^{2/3} bounds for the bilinear Hilbert transform (arXiv:2611.13598，2026-11-10)](https://arxiv.org/abs/2611.13598)（2026）：临界线 p=2/3 上的弱型估计。
  > We prove the weak-type estimate
- [Cao, Yang, Yuan, Zhao（同上，致谢）](https://arxiv.org/pdf/2612.20981)（2026）：AI 参与了部分论证。
  > The authors acknowledge the use of generative AI tools to develop part of the mathematical arguments in this article.
- [OpenAI: An L³ bound for the trilinear Hilbert transform（2026-10-05）](https://raw.githubusercontent.com/openai/math/main/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf)（2026）：稿件自己说明只解决 (3,3,3)、比例 1、2、3 的情形，完整猜想范围更广。
  > The full conjecture asks for a broader range of exponents
- [Roos: lean-trilinearht（Lean 4 形式化，2026-10）](https://github.com/roos-j/lean-trilinearht)（2026）：作者以外的数学家完成的机器检查；页面写明定理陈述由人写、证明全部由机器生成。
  > This formalization formally verifies its main result.
- [Hu: Sparse domination and an extended L^p range for the trilinear Hilbert transform (arXiv:2610.39096)](https://arxiv.org/abs/2610.39096)（2026）：沿用 OpenAI 的论证，把指标范围扩大到输入大于 2、输出在 2/3 与 2 之间。
  > We establish sparse bounds for the trilinear Hilbert transform
- [Benea, Bernicot, Lie: On a hybrid trilinear Hilbert transform (arXiv:2611.02167，2026-11-01)](https://arxiv.org/pdf/2611.02167)（2026）：领域专家：平直的三线性情形仍是重大公开问题。
  > trilinear Hilbert transform which still remains a major open problem in harmonic analysis.
- [Benea, Bernicot, Lie（同上，附注 1.1）](https://arxiv.org/pdf/2611.02167)（2026）：对 OpenAI 稿件持保留态度，理由之一是没有官方的 Lean 形式化。
  > we shall continue to treat the boundedness of this transform as still open.
- [Demeter: Divergence of combinatorial averages and the unboundedness of the trilinear Hilbert transform (arXiv:0712.2494)](https://arxiv.org/abs/0712.2494)（2007）：成书前的基线：指标接近 1 时无界。
  > We also prove that the trilinear Hilbert transform is unbounded in a similar range
- [Hu, Lie: On the curved Trilinear Hilbert transform (arXiv:2308.10706)](https://arxiv.org/abs/2308.10706)（2023）：成书后“弯曲”版本的进展。
  > trilinear Hilbert transform along the moment curve
- [Alves, Grafakos（同上，引言）](https://arxiv.org/pdf/2612.22828)（2026）：1/2<p≤2/3 的强型估计此前一直是公开问题。
  > has remained an open question in multilinear harmonic analysis.
- [Alves, Grafakos: The endpoint behavior of the bilinear Hilbert transform (arXiv:2611.11401v3，2026-12-15)](https://arxiv.org/pdf/2611.11401)（2026）：两组独立得到同一结论（作者一方的说法）。
  > was also established independently by Cao, Yang, Yuan and Zhao
- [Alves, Grafakos（同上，摘要）](https://arxiv.org/abs/2611.11401)（2026）：边界上的指标（含 (1,1,1/2)）连受限弱型估计也不成立。
  > is not of restricted weak type
- [Di Plinio: The critical line for modulation invariant bilinear multipliers (arXiv:2611.02768)](https://arxiv.org/abs/2611.02768)（2026）：整条临界线 p=2/3 上的弱型估计。
  > We prove that the bilinear multipliers with symbols singular along a nondegenerate line
- [Hu（同上，附注 2.6）](https://arxiv.org/pdf/2610.39096)（2026）：OSVerify 指出的一处缺漏补上后不影响结论。
  > Adding this inclusion to the hypotheses makes the counting argument valid
- [Benea, Bernicot, Lie（同上，附注 1.1）](https://arxiv.org/pdf/2611.02167)（2026）：自动审查工具对 OpenAI 稿件提出过疑问。
  > have flagged potential structural gaps within the manuscript.

备注：问题 1 为什么记 unsolved：两份稿件 12 月 13、14 日才贴出，只有文字稿、没有形式化、没有别人核对过，按规程只写进 frontier；而且两份的定理都只管 α=1，原文问的是一般 H_α。两组独立、作者又是这一领域的知名学者，可信度比一般新稿高：若把问题理解为只问 α=1，又放宽“近几周”的规定，这一条可记“已有解决声称”，但整篇仍是未解决（问题 2 没有闭合）。
原文定理写 α∈ℝ∖{0,−1}；Alves–Grafakos 的 H_{1,−1} 对应原文的 α=1。其他比例的情形，Alves–Grafakos 说方法有望推广，但所需的验证稿中没有给出。
问题 2 为什么记 unsolved：原文没有给出具体指标，只说研究有界性，文献把它当作一个有名字的公开问题（三线性 Hilbert 变换猜想）。OpenAI 与 Roos 的结果只针对比例 1、2、3，原文没有点名这个情形，所以只写进进展。核查者自己的推断，未经人核对：四个平移量 {0,1,2,3} 成等差，原文的 {0,1,−1,α} 只有 α=±2 时才成等差，所以这个结果至多对应原文 α=±2 的两种情形，而且要在对四个函数对称的指标范围内才能直接换过去。另一种读法：把“指标 (3,3,3)、比例 1、2、3”看作三线性猜想的一个有名情形，它也只是有形式化的声称，没有评审论文，整篇状态不变。
来源与利益关系：三线性稿件来自 OpenAI 的公司稿件仓库，只署机构名。Roos 的形式化说明写明用过 Codex/GPT 和 Claude（Anthropic）；核查者也是 Claude。我只看了仓库首页的说明，它写明定理陈述是人写的，没有逐行读定理文件，也没有重新编译。
成书时的基线：Lacey–Thiele 定理和一致有界性都在成书前，原文自己写明，没有单列。没有查到 2009 年以前对问题 1 的证明或反例。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/131.json`](../data/status/math/131.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
