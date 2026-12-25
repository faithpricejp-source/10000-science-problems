# 阿诺德 (Arnold) 猜想

Arnold Conjecture

《10000 个科学难题·数学卷》第 135 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

在一类带特殊几何结构的封闭空间（辛流形）上，一种保结构的变换（哈密顿微分同胚）至少有多少个不动点？阿诺德猜：不会少于这个空间上光滑函数临界点（山顶、谷底、鞍点一类）的最少个数。原文说不动点「退化」时这个下界还没有完全证明。2026 年 9 月起情况反转：清华大学的 Hao Jiao 造出两个球面的乘积上只有两个不动点的变换，而猜想要求至少三个；OpenAI 的模型稿件和两位学者 Blakey、Krutowski 的论文又给出另外的反例。这些结果已被几位同行在自己的论文里承认，但都还是预印本，所以这一条记「声称已解决（否定）」。原文的另一半，即两个拉格朗日子流形交点个数的猜想，原文自己说一般情况不对、要找合适的附加条件，这是没有终点的研究方向；按规则整篇仍记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 猜想 A 的退化情况：不动点数不少于畴数或 cup 积长给出的下界 | 有解决声称，待确认 | 声称否定的解决，方法不同的反例有好几个：S²×S² 上恰有两个不动点（Jiao 2026）；三维复二次曲面上恰有三个不动点，而临界点数和 cup 积长给出的下界都是 4（OpenAI 稿件 2026；Blakey、Krutowski 2026 另给证明并推广到无穷多族）。做法：Jiao 从有四个不动点的映射出发，把鞍点两两合并；Blakey 与 Krutowski 取不动点集为子流形的哈密顿微分同胚做小扰动，使不动点数等于该子流形上函数的最少临界点数，再在旗流形上选紧李群元素让它小于整个流形的最少临界点数。都是 2026 年 9 月以后的预印本，未经评审。 |
| 猜想 B：拉格朗日子流形相交数的下界需要什么附加条件 | 开放方向（无明确判据） | 没有限定条件或对象，定不出哪一天算做完。里程碑：阿诺德–吉文塔尔猜想（L 为反辛对合的不动点集、横截相交、F₂ 系数 Betti 数之和）2026 年 8 月有四位作者的预印本称完整证明；同类 L 的退化情形 2026 年 10 月有预印本给出反例（S²×S² 的 Clifford 环面与其像只交于两点）。 |

**目前进展到哪一步**：（1）退化情形的反例：Jiao（arXiv 2026 年 9 月 27 日）在 S²×S² 上造出恰有两个不动点的哈密顿微分同胚，低于临界点数和 cup 积长给出的 3；OpenAI 的稿件（2026 年 9–10 月，附 Lean 形式化）在三维复二次曲面上给出恰有三个不动点的例子（猜想要求 4）；Blakey 与 Krutowski（11 月 6 日）用紧李群作用给出无穷多族旗流形上的反例，缺口可任意大；Jiao 与 Yuan（12 月 6 日）称六维以上有一大类流形最少只要一两个不动点。已有的确认：Blakey–Krutowski 明说强阿诺德猜想已被这两份稿件否定，并给出自己的完整证明；Gong 在论文里说 Jiao 的结果打破了他六年来的看法。还缺：同行评审发表，或领域综述、问题列表写明。达到任一条，这一子问题应改为已解决（否定的解决）。（2）猜想仍成立的范围：标准环面、复射影空间、辛无球面（symplectically aspherical）的流形、曲面，都是成书前证明的。最少不动点数到底是多少，对一般流形仍完全不知道。（3）非退化情形的弱形式（不动点数不少于 Betti 数之和）：原文说实系数已在成书前证明；成书后 Abouzaid 与 Blumberg（2021）推广到任意特征的域，Bai 与 Xu、Rezchikov（2022）推广到整系数、计入挠部分。用莫尔斯函数最少临界点数作下界的强形式，OpenAI 的稿件声称也不对，这一部分没有形式化。（4）拉格朗日相交：Bai、Shelukhin、Wang、Xu（2026 年 8 月预印本）称完整证明了阿诺德–吉文塔尔猜想，即 L 是反辛对合的不动点集、且横截相交时，交点数不少于 L 的 F₂ 系数 Betti 数之和；Gong（2026 年 10 月预印本）给出反例，说明去掉横截条件就不对。

**来源**

- [Hao Jiao: A Smooth Hamiltonian Diffeomorphism with Two Fixed Points on S²×S²（arXiv:2609.33626v3，2026 年 10 月 23 日，预印本）](https://arxiv.org/pdf/2609.33626)（2026）：一手来源：S²×S² 上恰有两个不动点的例子。
  > We give a construction of a Hamiltonian diffeomorphism of the equal-area symplectic product
- [同上，摘要](https://arxiv.org/pdf/2609.33626)（2026）：作者具名断言这是退化阿诺德猜想的反例。
  > These constructions give counterexamples to the degenerate version of Arnold’s conjecture proposed by Arnold [2]
- [Blakey, Krutowski: On the strong Arnold conjecture for Grassmannians（arXiv:2611.09694v1，预印本）](https://arxiv.org/pdf/2611.09694)（2026）：作者以外的学者把两个反例当作既成结果，并在同一篇里给出自己的证明和推广。
  > Finally, the strong Arnold conjecture was recently disproved, using generative AI, in [Jia26, Ope26] via two different counterexamples that we discuss below.
- [同上，引言](https://arxiv.org/pdf/2611.09694)（2026）：最少不动点数究竟是多少仍不知道。
  > Nevertheless, the question of determining Arn(M ) for an arbitrary M is still completely open.
- [同上，引言](https://arxiv.org/pdf/2611.09694)（2026）：接着列出成书前证明的各种特殊情形（复射影空间、环面、曲面、辛无球面流形）。
  > In the degenerate case, much less is known.
- [Wenmin Gong: Two degenerate intersections of Clifford tori（arXiv:2610.02965v2，预印本），致谢](https://arxiv.org/pdf/2610.02965)（2026）：长期研究这一猜想的学者承认 Jiao 的反例（下一句说 Jiao 的论文打破了他的看法）。
  > Over the past period of time, I had always believed that the degenerate Arnol’d(-Givental) conjecture was correct
- [同上，摘要](https://arxiv.org/pdf/2610.02965)（2026）：拉格朗日相交的退化情形也有反例。
  > The product example disproves the degenerate Arnol’d–Givental conjecture.
- [OpenAI: Three fixed points on the symplectic quadric threefold（第三方索引页所载摘要）](https://aixiv.online/abs/2610.00941)（2026）：第二个反例：只有三个不动点，低于临界点数和 cup 积长两种下界。
  > The critical number and the unit-inclusive rational cup length of this manifold are both four.
- [OpenAI：上述稿件的 Lean 形式化范围说明（openai/math 仓库，2026 年 10 月 8 日的提交）](https://raw.githubusercontent.com/openai/math/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/docs/347.md)（2026）：第二个反例有形式化证明；非退化情形的构造不在其中。
  > The formalized counterexample is a Hamiltonian diffeomorphism of the complex quadric threefold with exactly three fixed points, while every smooth function on that manifold has at least four critical points.
- [Jiao, Yuan: Hamiltonian diffeomorphisms with one or two fixed points（arXiv:2612.09909，预印本）](https://arxiv.org/abs/2612.09909)（2026）：更极端的反例。
  > We exhibit a large class of closed connected symplectic manifolds of real dimension at least six that admit a Hamiltonian diffeomorphism with only one or two fixed points.
- [Bai, Shelukhin, Wang, Xu: A proof of the Arnold-Givental conjecture（arXiv:2608.27242，预印本）](https://arxiv.org/abs/2608.27242)（2026）：猜想 B 在反辛对合条件下的横截情形。
  > We prove the Arnold-Givental conjecture in full generality
- [Abouzaid, Blumberg: Arnold Conjecture and Morava K-theory（arXiv:2103.01507）](https://arxiv.org/abs/2103.01507)（2021）：非退化弱形式推广到特征 p 的域。
  > We prove that the rank of the cohomology of a closed symplectic manifold with coefficients in a field of characteristic $p$ is smaller than the number of periodic orbits of any non-degenerate Hamiltonian flow.
- [Bai, Xu: Arnold conjecture over integers（arXiv:2209.08599）](https://arxiv.org/abs/2209.08599)（2022）：非退化弱形式的整系数版本。
  > the number of 1-periodic orbits of a nondegenerate Hamiltonian thereon is bounded from below by a version of total Betti number over Z
- [Asselle, Starostka: On the degenerate Arnold conjecture on T^{2m}×CP^n（arXiv:2411.19636）](https://arxiv.org/abs/2411.19636)（2024）：反例出现之前（2024 年）仍被称为开放问题。
  > is one of the most famous (and still nowadays open in its full generality) problems in symplectic geometry

备注：整篇记 unsolved 是规则推出来的：两条子问题一条 claimed、一条 open_direction，没有 solved 或 partially_solved。读者应注意：原文真正说「没有完全被证明」的那件事，已有多份反例。
猜想 A 记 claimed 而不记 solved：没有一份反例经过评审发表，也没有查到综述或专家维护的问题列表写明已否定（MathWorld 2026 年 12 月更新的条目仍归在「未解决问题」，只复述命题，没有提反例）。不适用「近几周的预印本不记 claimed」：Jiao 的稿件公布已近三个月、改到第三版，且有具名学者（Blakey、Krutowski）独立写出完整证明，这也同时满足门槛 (a) 和 (c)。
我翻看了 Jiao 的证明思路和 Blakey–Krutowski 命题 2.2 的证明，没有逐步核对。核查者自己的推断，未经人核对：三维二次曲面的例子很容易看懂，取 SO(5) 里在四维子空间上为 −1 的元素，不动点集是二维二次曲面 S²×S²，它上面的函数最少有 3 个临界点，小于整个流形的 4。
AI 相关：Jiao 声明工作与 ChatGPT 合作完成，Gong 声明用了语言模型；OpenAI 稿件由其内部模型写出，来源是公司的稿件发布，不是评审论文，没有具名负责人；Blakey–Krutowski 说正文由作者自己写，语言模型用于部分计算、查文献和审读。三维复二次曲面的反例附有 Lean 形式化：我读了它的命题文件前半（射影空间里的二次曲面、辛形式、哈密顿道路、临界点数的最小值都按通常意义写出，不是自造谓词）和范围说明，允许的公理只有 Lean 的三条标准公理；没有自己运行检查，也没有读证明，第三方页面 aiproofwatch.com 说社区的检查程序已接受。这一形式化不包括非退化情形的稿件。
基线：中英文检索没有查到 2009 年 5 月以前的反例。Oh 1990 年已经猜测 S²×S² 或 T²×S² 上可能有反例（据 Blakey–Krutowski 的引言）。Renyi Ma 2008 年的预印本 arXiv:0808.0613 题为《Proofs On Arnold Conjectures》，声称证明不动点猜想；它若包括退化情形就与上述反例矛盾，我只看到摘要，没有查到别人采用。
非退化情形没有立子问题：原文只说它的实系数弱形式已经证明，没有说哪一部分尚未证明；整系数、特征 p 的推广原文未点名，写进 frontier。另一种读法是把整系数版本当作「文献里有自己名字的情形」单列为 solved 或 partially_solved，那样整篇会变成部分解决；我取严的一档，也没有查到这两篇的评审发表信息。
原书猜想 A 的原始形式（临界点数的最小值）与退化情况用同一批反例否定，所以并成一条。阿诺德–吉文塔尔猜想原文未点名，没有单列；若单列应记 claimed，不改变整篇结果。
Mohammed Abouzaid 2026 年 10 月有一个讲座录像谈这个反例（YouTube，OVMmMkR7X6M），页面抓不到文字，只见检索摘录，没有引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/135.json`](../data/status/math/135.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
