# 关于奇数阶阿贝尔 (Abel) 群的 Snevily 猜想

Snevily's Conjecture on Abelian Groups of Odd Orde

《10000 个科学难题·数学卷》第 52 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

题名里的 Snevily 猜想已经解决：Bodan Arsovski 证明了奇数阶阿贝尔群的任意两个 k 元子集都能配对、使乘积两两不同，论文 2011 年发表在 Israel Journal of Mathematics，此后被普遍当作定理引用。原文顺带提到的另外两个猜想（DKSS 猜想，以及 Snevily 的「调序相加」猜想）直到 2026 年 12 月才有人公开给出完整证明，目前都只有 arXiv 预印本。整篇按规则取「声称已解决」，是被后两个猜想拉低的，不表示题名里的猜想还有疑问。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Snevily 猜想（奇数阶阿贝尔群，题名所指） | 已解决 | Arsovski 对全部奇数阶阿贝尔群证明了猜想，用的是阿贝尔群的特征和特征 2 的域上的行列式，论文发表在 Israel J. Math. 182 (2011), 505–508。Harcos、Károlyi、Kós 2010 年给出缩短的证明。2025 年发表在 Inventiones 的论文明确写「Arsovski 完全解决了 Snevily 猜想的第一种情形」（即奇数阶）。 |
| DKSS 猜想（Dasgupta–Károlyi–Serra–Szegedy） | 有解决声称，待确认 | 2026 年 12 月 2 日Yueyang Hao 和 Bo Ning（南开大学）的预印本 arXiv:2612.04436 宣布完全证明。稿件写明论证和初稿来自与生成式 AI 的讨论，两位作者随后补充了证明细节，主定理已用 Lean 形式化验证；稿件没有给出 Lean 代码的地址。两周后 Di 和 Peng 的预印本把它当作已证明的结果引用。尚未见正式发表。这一条记「声称已解决」，依据的是有作者以外的人在自己核对过的稿件里复述它。 |
| Snevily 的另一个调序相加猜想（又称 Kézdy–Snevily 猜想） | 有解决声称，待确认 | 2025 年 2 月的 Müyesser–Pokrovskiy 论文定稿还说它「似乎完全开放」。2026 年 12 月有两份独立的完整证明：福州大学 Hou 等三人（arXiv:2612.18393，12 月 11 日）用初等的配对交换加极值论证；安徽大学 Di 和 Peng（arXiv:2612.26628，12 月 16 日）用「反射」操作加一个超图引理。两份都声明用过生成式 AI，也都声明作者自己核对过并负全责。均未正式发表。 |

**声称的解法**：Arsovski（2011 年发表）：在特征 2 的有限域上取群特征的一个线性组合 φ，使行列式 det(φ(a_i+b_j)) 不为零；这个行列式能展开成对所有置换求和的一组特征行列式，如果每个置换都会产生两个相同的和，每一项都有两行相同、全为零，矛盾。Hao–Ning（2026 年预印本）：沿用冯涛、孙智伟、向青的判据（只要找到一组特征使行列式和积和式同时不为零就有合适的置换），用有限阿贝尔群上的不确定性原理逐个选取特征，选不出来的情形改用组合方法直接调整配对。Hou–Hu–Wang（2026 年预印本）：先由 Hall 1952 年的定理得到一个位置不受控制的配对，再反复交换配对，用一个加权和的极值论证把空出的位置推成一段连续区间。

- 结果：题名所指的 Snevily 猜想成立（已正式发表并公认）；原文另提的 DKSS 猜想和 Snevily 调序相加猜想也被宣布成立（预印本）。
- 作者与年份：Snevily 猜想：Bodan Arsovski；DKSS 猜想：Yueyang Hao、Bo Ning；调序相加猜想：Jianfeng Hou、Caiyun Hu、Hezhi Wang，以及独立的 Yaoxiang Di、Xing Peng，2026

**目前进展到哪一步**：题名里的猜想已闭合。两个附带猜想的确认情况：（1）DKSS 猜想：有作者自称的 Lean 形式化验证，有另一组作者在自己核对过的预印本里把它当已证结果引用；缺正式发表，缺公开可查的 Lean 代码以及「形式化的命题就是原猜想」的独立确认。（2）调序相加猜想：有两组人用不同方法独立证明，互相印证较强；缺正式发表。两篇各自经同行评审刊出，或被作者以外的人在已评审的论文里当定理引用后，这两条和整篇都应改成「已解决」。更远的推广仍开放：Müyesser 和 Pokrovskiy 对所有足够大的子方阵刻画了一般有限群乘法表何时有拉丁横截（2025 年发表），这也覆盖了 Snevily 对偶数阶循环群的那一半猜想的大 k 情形，但他们把「对所有大小都成立」列为猜想；孙智伟和 Lilu Zhao 2026 年把 p-群情形推广到非交换 p-群（预印本）。

**来源**

- [Müyesser, Pokrovskiy: A random Hall-Paige conjecture (arXiv:2204.09666v3; Invent. Math. 240 (2025), 779–867)](https://arxiv.org/pdf/2204.09666)（2025）：Arsovski 完全解决了 Snevily 猜想的奇数阶阿贝尔群情形，即题名所指的猜想；作者以外的人在同行评审刊物的论文里把它当作已成立的结果。
  > A decade later, Arsovski fully resolved the first case of Snevily’s conjecture, using character theory [7].
- [Kush: Deconstructing Arsovski's Proof of Snevily's Conjecture (Resonance 22, 2017)](https://www.ias.ac.in/article/fulltext/reso/022/09/0879-0887)（2017）：Arsovski 的完整解决发表于 2011 年（该文文献表给出 Israel Journal of Mathematics 182, 505–508）。
  > Arsovski’s complete resolution of this conjecture [4], which was published in 2011
- [Harcos, Károlyi, Kós: Remarks to Arsovski's proof of Snevily's conjecture (Ann. Univ. Sci. Budapest. 54 (2011), 57–61)](https://arxiv.org/abs/1004.0253)（2010）：另一组作者核对并缩短了 Arsovski 的证明。
  > Based on the recent work of Arsovski, we confirm a conjecture of Feng, Sun, and Xiang, and we give a shortened proof of Snevily's conjecture.
- [Hao, Ning: A proof of the Dasgupta–Károlyi–Serra–Szegedy conjecture (arXiv:2612.04436v1)](https://arxiv.org/pdf/2612.04436)（2026）：预印本宣布完全证明 DKSS 猜想，正文第 2 节给出证明。
  > Theorem 1.2. The DKSS conjecture is true.
- [Hao, Ning: A proof of the Dasgupta–Károlyi–Serra–Szegedy conjecture (arXiv:2612.04436v1)](https://arxiv.org/pdf/2612.04436)（2026）：稿件的 AI 声明：初稿由生成式 AI 写出，作者补充证明细节，主定理已在 Lean 中形式化验证。
  > The tool produced the initial draft of the manuscript, and the authors then added further details to the proof. The proof of the main theorem has been formally verified in Lean.
- [Hou, Hu, Wang: A Proof of the Kézdy–Snevily Conjecture (arXiv:2612.18393v1)](https://arxiv.org/pdf/2612.18393)（2026）：第一份对调序相加猜想的完整证明（预印本）。
  > Our main result resolves the Kézdy–Snevily conjecture in full generality.
- [Hou, Hu, Wang: A Proof of the Kézdy–Snevily Conjecture (arXiv:2612.18393v1)](https://arxiv.org/pdf/2612.18393)（2026）：作者声明核对过稿件并负全责。
  > The authors reviewed and edited the AI-assisted material and take full responsibility for the content of the manuscript.
- [Di, Peng: A proof of Snevily's rearrangement conjecture (arXiv:2612.26628v1)](https://arxiv.org/pdf/2612.26628)（2026）：第二份独立证明：作者自己核对并负全责，方法与第一份不同。
  > The proof was independently checked and rewritten by the authors, who take full responsibility for the manuscript. When we were finalizing this paper, we learned that Hou, Hu, and Wang [11] proved Conjecture 2 independently using a different approach.
- [Di, Peng: A proof of Snevily's rearrangement conjecture (arXiv:2612.26628v1)](https://arxiv.org/pdf/2612.26628)（2026）：作者以外的学者在自己核对过的稿件里把 DKSS 猜想当作已证明的结果引用。
  > Hao and Ning [10] recently proved this conjecture.
- [Müyesser, Pokrovskiy: A random Hall-Paige conjecture (arXiv:2204.09666v3; Invent. Math. 240 (2025), 779–867)](https://arxiv.org/pdf/2204.09666)（2025）：2025 年 2 月的定稿里，调序相加猜想在 2k>n+1 时仍被认为开放（仅知素数 n、k=n−1 和无重复且 k 很大的情形）。
  > Otherwise, the problem seems to be wide open.
- [Sun, Zhao: Exterior Algebra and an Extension of the Feng-Sun-Xiang Theorem in p-groups (arXiv:2606.30506)](https://arxiv.org/abs/2606.30506)（2026）：p-群情形从阿贝尔群推广到任意有限 p-群。
  > This extends a theorem of Feng, Sun and Xiang, who proved that the conclusion holds in abelian $p$-groups.

备注：拿不准的地方：（1）原文没有直接写「DKSS 猜想未解决」，只说它在三种情形下得证；它是原文具名提出、当时只有部分情形成立的猜想，所以单列，posed 抄的是原文提出它的那句。去掉这一条，整篇状态不变。DKSS 记 claimed 靠的是规程门槛 (c)：Di–Peng 在作者自己核对过的稿件里把它当已证结果引用。门槛 (a) 不够明确（稿件只说 AI 出初稿、作者补充细节，没说全文核对过），门槛 (b) 没有公开的 Lean 代码可查。（2）三篇 2026 年 12 月的预印本我都翻看了全文：Hou–Hu–Wang 的证明是初等的，我顺着读了一遍，关键不等式（势函数严格增加）自己重推无误，没有发现漏洞；Di–Peng 依赖一篇 2025 年预印本里的超图引理，那条引理没有去核；Hao–Ning 的证明只读了结构（四个论断加收尾），没有逐步核对。这些都是我的阅读，不算同行确认。（3）Arsovski 论文的方法描述依据 Harcos–Károlyi–Kós 的转述，原文页面没读到。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/052.json`](../data/status/math/052.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
