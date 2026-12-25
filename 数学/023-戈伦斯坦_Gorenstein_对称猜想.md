# 戈伦斯坦 (Gorenstein) 对称猜想

Gorenstein Symmetric Conjecture

《10000 个科学难题·数学卷》第 23 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

Gorenstein 对称猜想说：Artin 代数 A 的左正则模内射维数有限，则右正则模内射维数也有限。到 2026 年 8 月文献还把它列为未解决。2026 年 12 月 12 日，Haruhisa Enomoto 在预印本平台 Hexagon 贴出反例：对任意域 k 都有一个有限维 k-代数，左边内射维数有限、右边无穷，即猜想不成立。反例和证明由 AI（GPT-6.3 Astra）给出，作者写明自己几乎没有读懂、也没有亲自核对证明；随后有 Qiyue Tang 的简化版证明、作者主持的 Lean 4 形式化（未记录独立的人工复核），Hongxing Chen 与 Jiangsheng Hu 的 arXiv 论文也转述了这一结果。尚未经同行评审，所以记为「有否定的声称，待确认」。此前 2026 年 7 月有人在 arXiv 声称证明了猜想，次日因证明有错撤稿。

**声称的解法**：把问题翻译成 Serre 函子：对有限维代数 R，左边内射维数有限等价于完满导出范畴 per(R) 有左 Serre 函子，右边有限等价于有右 Serre 函子。于是先造一个只有左 Serre 函子、没有右 Serre 函子的三角范畴，其中有一个 silting 对象；再用逐次的万有扩张（沿用 Tang 此前的构造）消去负次数的自扩张，得到带 tilting 对象的这种范畴，由 tilting 对象的自同态代数得到反例。第一步用到某个导出范畴上的满忠实自函子，其本质像不含任何单模；稿中从一个 17 个顶点的有向代数出发构造它。

- 结果：否定。对任意域 k，存在有限维 k-代数 R，使左正则模的内射维数有限而右正则模的内射维数无穷（Enomoto 稿的 Theorem A）；同一个代数的小有限维数左边有限、右边无穷。
- 作者与年份：Haruhisa Enomoto（署名作者；按其说明，反例与证明由 GPT-6.3 Astra 找到，初稿由 Gemini 4 Neon 撰写），2026

**目前进展到哪一步**：已有的确认：（1）Tang 沿 Enomoto 的思路给出一份更短、自足的构造（Hexagon 2612.01633v2，同样借助 AI，注明功劳归 Enomoto）；（2）Enomoto 的 Lean 4 项目证明了 Theorem A（不含关于小有限维数的推论），只用到 propext、Classical.choice、Quot.sound 三条标准公理，但 Lean 证明由 AI 写成，项目说明写着没有记录独立的人工复核；（3）Chen–Hu 2026 年 12 月 14 日的 arXiv 论文转述为「Enomoto 最近宣布了一个反例」，并在「假设猜想不成立」的条件下推出进一步的结论，没有把它当作已成立的定理使用。还缺：领域专家通读证明或同行评审；有人确认 Lean 里形式化的命题就是原猜想的否定；作者本人也说还没有核对证明。若该稿正式发表，或有同行评审的论文、专家综述把反例当作已成立的结果，应改记「已解决（否定）」；若被指出无法修补的错误，应退回「未解决」。相关背景：原文说有限维数猜想蕴涵本猜想；据 Enomoto 稿，2026 年 OpenAI 与 Tang 已分别给出小有限维数无穷的有限维代数（即有限维数猜想的反例声称），Shaul 在 Artin 情形之外构造了左内射维数为 1、右内射维数无穷的双边诺特环。反方向的声称：Weiqing Li 2026 年 7 月 30 日在 arXiv 贴出「证明」，7 月 31 日撤回，撤稿说明是证明有错。

**来源**

- [Enomoto: A counterexample to the Gorenstein symmetry conjecture (Hexagon 2612.01488v1)](https://hexagonmath.org/2612.01488v1)（2026）：否定的声称本身：结果、适用范围（任意域上的有限维代数）和方法梗概。一手来源。
  > In this paper, we disprove the Gorenstein symmetry conjecture for Artin algebras. More precisely, over any field we construct a finite-dimensional algebra whose left regular module has finite injective dimension and whose right regular module has infinite injective dimension. Moreover, the little finitistic dimension of this algebra is finite on the left and infinite on the right. To prove this, we construct a triangulated category with a left Serre functor and no right Serre functor. By using successive universal extensions, we obtain such a category with a tilting object.
- [Enomoto: A counterexample to the Gorenstein symmetry conjecture (Hexagon 2612.01488v1, PDF, Section 8)](https://hexagonmath.org/pdf/2612.01488v1)（2026）：作者说明：反例、证明和稿件都出自 AI，他本人几乎没有读懂、也没有核对 Theorem A 的证明。
  > AI systems found the counterexample, developed the proof and wrote this paper. At the time of writing, I understand almost none of the proof of Theorem A. I have not checked it myself.
- [Tang: On the Gorenstein symmetry conjecture: an attempt to simplify the counterexample (Hexagon 2612.01633v2)](https://hexagonmath.org/2612.01633v2)（2026）：作者以外的人沿用并尝试简化：给出自足的构造，结论相同。
  > Enomoto gave a counterexample to the Gorenstein symmetry conjecture in a preprint dated December 12, 2026. The conjecture goes back to a question of Auslander and Reiten (1991). Following Enomoto's approach, we attempt to simplify the proof by giving a self-contained construction over every field of a finite-dimensional algebra with finite left self-injective dimension and infinite right self-injective dimension.
- [Chen, Hu: Gorenstein symmetry for trivial extensions of finite-dimensional algebras (arXiv:2612.22255)](https://arxiv.org/html/2612.22255)（2026）：领域学者在 arXiv 论文里转述该反例，用词是「announced」。
  > Enomoto recently announced a counterexample over every field (see [18, Theorem 7.5]). Following the same approach, Tang proposed a shorter, self-contained proof (see [37, Theorem 1.1]).
- [haruhisa-enomoto/gorenstein-symmetry-counterexample (Lean 4 project README)](https://github.com/haruhisa-enomoto/gorenstein-symmetry-counterexample)（2026）：形式化的现状：Lean 证明由 AI 写成，没有记录独立的人工复核。
  > AI agents wrote the Lean proofs. A separate Codex session reviewed the initial proof. No independent human review is recorded.
- [haruhisa-enomoto/gorenstein-symmetry-counterexample (Lean 4 project README)](https://github.com/haruhisa-enomoto/gorenstein-symmetry-counterexample)（2026）：Lean 4 项目声称证明了 Enomoto 稿的 Theorem A。
  > This Lean 4 project proves Theorem A of Haruhisa Enomoto's preprint, Hexagon v1.
- [haruhisa-enomoto/gorenstein-symmetry-counterexample (Lean 4 project README)](https://github.com/haruhisa-enomoto/gorenstein-symmetry-counterexample)（2026）：形式化只覆盖 Theorem A（左右内射维数的不对称），不含关于小有限维数的 Corollary B。
  > The comparison covers Theorem A alone. It excludes Corollary B on little finitistic dimensions and the consequence for commutative Artinian base rings.
- [haruhisa-enomoto/gorenstein-symmetry-counterexample (Lean 4 project README)](https://github.com/haruhisa-enomoto/gorenstein-symmetry-counterexample)（2026）：Lean 证明只依赖三条标准公理。
  > The proof uses only propext, Classical.choice and Quot.sound.
- [Li: On a proof of the Gorenstein Symmetry Conjecture (arXiv:2607.28011v2, withdrawn)](https://arxiv.org/abs/2607.28011)（2026）：方向相反的声称（证明猜想成立）已由作者本人撤回。
  > Since there is an error in the proof, I hereby withdraw the article
- [Li: Virtually Gorenstein Artin algebras are weakly Gorenstein (arXiv:2608.10049)](https://arxiv.org/html/2608.10049)（2026）：反例贴出之前的状态：2026 年 8 月的论文把 Gorenstein 对称猜想连同有限维数猜想等一并列为未解决。
  > the full resolution of all these conjectures still remains open.
- [Enomoto: A counterexample to the Gorenstein symmetry conjecture (Hexagon 2612.01488v1, PDF, Introduction)](https://hexagonmath.org/pdf/2612.01488v1)（2026）：背景：有限维数猜想在 2026 年已有反例声称（OpenAI、Tang）。
  > Examples of finite-dimensional algebras with infinite little finitistic dimension were constructed by OpenAI [OAI26a] over the complex numbers and by Tang [Tan26a] over arbitrary fields.
- [Enomoto: A counterexample to the Gorenstein symmetry conjecture (Hexagon 2612.01488v1, PDF, Introduction)](https://hexagonmath.org/pdf/2612.01488v1)（2026）：背景：Artin 情形之外，对称性对双边诺特环不成立（Shaul 2026）。
  > Outside the Artin setting, Shaul [Sha26] constructed a two-sided noetherian ring with id(R R) = 1 and id(RR ) = ∞.

备注：1) 为什么记「有声称」而不是「已解决」：反例贴出才两周，没有同行评审；作者自述没有核对；Lean 形式化没有独立的人工复核；Chen–Hu 只说「announced」。为什么够得上「有声称」：署名作者明确写了 we disprove，且有作者以外的人沿用（Tang）和转述（Chen–Hu）。平台对 Enomoto 稿的标注是「Primarily AI-generated text / Human understanding: some parts」。2) 把握记中：这一档本身有据，但两周内随时可能被专家确认或指出错误。3) 反例针对的正是原文的陈述：域上的有限维代数是 Artin 代数，Theorem A 给出左有限、右无穷。4) OpenAI 与 Tang 的有限维数猜想反例、Shaul 的诺特环例子，我只读到 Enomoto 稿里的转述，没有读原稿。5) aiproofwatch、postcutoff、leanweekly、MathWorld 等第三方页面只当线索，没有采用。6) 原文所说的成书时进展（内射维数不超过 1 的情形、virtually Gorenstein 代数）在 2026 年 8 月的论文里仍是这样表述；成书后到反例之前，文献里是对更多代数类验证猜想，没有搜到一般性的证明。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/023.json`](../data/status/math/023.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
