# 满足正规子群极小条件的可解群的 Fitting 子群是否是幂零的？

Is The Fitting Subgroup of A Soluble Group with Minimal Condition on Normal Subgroups Nilpotent?

《10000 个科学难题·数学卷》第 37 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

仍未解决。Robinson 2019 年在 Journal of Group Theory 上的论文给出了目前查到的最好结果：一般的可解 min-n 群，Fitting 子群是超中心群（比幂零弱）；亚幂零群的 Fitting 子群幂零。他在文中说 Baer 定理（这类群局部有限）仍是关于一般可解 min-n 群唯一已知的一般性结果，可见到 2019 年一般情形下 Fitting 子群是否幂零还没有答案。此后到 2026 年 12 月没有查到证明或反例，2026 年 12 月版的 Kourovka 问题集也没有收录这个问题。

**目前进展到哪一步**：一般可解 min-n 群：局部有限（Baer 1964）；Fitting 子群是超中心群（Robinson 2019，定理 4.1(i)）。亚幂零 min-n 群：Fitting 子群幂零，并与 Baer 根重合（Robinson 2019，定理 4.1(ii)）。复杂性方面：存在导长 3 的不可数可解 min-n 群（Hartley 1977，Kourovka 5.60、11.49），Robinson 称这是把亚幂零情形的结论推广到导长大于 2 时会出问题的第一个迹象；存在 p-子群幂零长度任意大的可解 min-n 群（Silcock 1975）。2019 年以后没有查到针对一般可解 min-n 群 Fitting 子群幂零性的新结果，2024–2026 年的检索和对 Hexagon、GitHub 上 AI 生成稿的检索也没有结果。

**来源**

- [D. J. S. Robinson: On metanilpotent groups satisfying the minimal condition on normal subgroups (J. Group Theory 22(5), 809–836；Wayback 存档的出版社 PDF)](https://web.archive.org/web/2020/https://www.degruyter.com/downloadpdf/journals/jgth/22/5/article-p809.pdf)（2019）：2019 年已证明的范围：一般的可解 min-n 群，Fitting 子群是超中心群（比幂零弱）；亚幂零时 Baer 根幂零并且等于 Fitting 子群，即 Fitting 子群幂零。
  > Theorem 4.1. Let G be a soluble group with min-n. Then the following hold. (i) The Fitting subgroup of G is a hypercentral group. (ii) If G is metanilpotent, then the Baer radical of G is nilpotent and coincides with the Fitting subgroup.
- [D. J. S. Robinson: On metanilpotent groups satisfying the minimal condition on normal subgroups (J. Group Theory 22(5), 809–836；Wayback 存档的出版社 PDF)](https://web.archive.org/web/2020/https://www.degruyter.com/downloadpdf/journals/jgth/22/5/article-p809.pdf)（2019）：2019 年专家的说法：Baer 定理仍是关于一般可解 min-n 群唯一已知的一般性结果。据此推断当时一般情形下 Fitting 子群是否幂零并不清楚。
  > We begin with a fundamental theorem of Baer, which is still the only general result known for soluble groups with min-n. Theorem 2.1 (Baer [4]). A soluble group with min-n is locally finite.
- [D. J. S. Robinson: On metanilpotent groups satisfying the minimal condition on normal subgroups (J. Group Theory 22(5), 809–836；Wayback 存档的出版社 PDF)](https://web.archive.org/web/2020/https://www.degruyter.com/downloadpdf/journals/jgth/22/5/article-p809.pdf)（2019）：同一篇引言：自 Baer 1964 年以来，一般可解 min-n 群的研究进展很少。
  > However, since that time, there has been relatively little progress in research on soluble groups with min-n in general.
- [D. J. S. Robinson: On metanilpotent groups satisfying the minimal condition on normal subgroups (J. Group Theory 22(5), 809–836；Wayback 存档的出版社 PDF)](https://web.archive.org/web/2020/https://www.degruyter.com/downloadpdf/journals/jgth/22/5/article-p809.pdf)（2019）：亚幂零情形的结论推广到导长大于 2 的可解群会出问题的第一个迹象：Hartley 的导长 3 的不可数可解 min-n 群。
  > On the other hand, Hartley [8] has constructed uncountable soluble groups of derived length 3 which have min-n. This is the first indication that things can go wrong when we try to extend results proven for metanilpotent groups to soluble groups with derived length greater than 2.
- [E. I. Khukhro, V. D. Mazurov (eds.): Unsolved Problems in Group Theory. The Kourovka Notebook, No. 21 (arXiv:1401.0300v52)](https://arxiv.org/pdf/1401.0300)（2026）：2026 年 12 月版 Kourovka 问题集里与本题最接近的条目：满足正规子群极小条件的可解群不一定可数（Hartley 1977）。问题集没有收录 Fitting 子群是否幂零这个问题。
  > 5.60. Is an arbitrary soluble group that satisfies the minimum condition for normal subgroups countable? B. Hartley Not always (B. Hartley, Proc. London Math. Soc., 33 (1977), 55–75).
- [E. I. Khukhro, V. D. Mazurov (eds.): Unsolved Problems in Group Theory. The Kourovka Notebook, No. 21 (arXiv:1401.0300v52)](https://arxiv.org/pdf/1401.0300)（2026）：存在导长为 3 的不可数可解 Min-n 群，说明一般可解情形比亚 Abel 情形复杂。
  > It follows that there exists a non-countable soluble group (of derived length 3) satisfying Min-n.
- [H. L. Silcock: On the construction of soluble groups satisfying the minimal condition for normal subgroups (Bull. Austral. Math. Soc. 12, 231–257)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0004972700023844)（1975）：背景：亚 Abel、亚幂零情形有较完整的结果，更一般的可解 min-n 群进展缓慢（引文照录扫描件文字层，部分单词被拆成单个字母）。
  > However, progress with the study of more general classes of soluble groups satisfying min-n is likely to be slow u n t i l we have more examples to i l l u s t r a t e the complexities that can arise.
- [H. L. Silcock: On the construction of soluble groups satisfying the minimal condition for normal subgroups (Bull. Austral. Math. Soc. 12, 231–257)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0004972700023844)（1975）：一般可解 min-n 群的复杂性：存在这样的群，它有一个中心平凡、幂零长度等于任意给定 n 的 p-子群（引文照录扫描件文字层）。
  > THEOREM B. For every prime p and every integer n > 1 , there is a pQrgroup satisfying min-n that has a p-subgroup with trivial centre whose nilpotent length is equal to n .
- [H. Heineken, J. S. Wilson: Locally soluble groups with Min-n (J. Austral. Math. Soc. 17, 305–318)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S1446788700017079)（1974）：原文引用的 Baer 定理：满足 Min-n 的可解群是挠群。
  > It was shown by Baer in [1] that every soluble group satisfying Min-n, the min- imal condition for normal subgroups, is a torsion group.

备注：（1）「到 2019 年仍未解决」是推断：Robinson 2019 没有一句话直接说「一般情形下 Fitting 子群是否幂零未知」，依据是他只对一般情形证了超中心、对亚幂零情形证了幂零，并说 Baer 定理仍是唯一已知的一般性结果。（2）「2019 年以后仍未解决」是从缺席推出的：六次 tinyfish 检索（含 2024–2026 年专搜和对 hexagonmath.org、github.com 的检索）、arXiv 检索和 2026 年 12 月版 Kourovka 问题集里都没有出现证明或反例。Kourovka 问题集没有收录这个问题，所以它的「没有标注已解决」不能当作仍然开放的证据。（3）Robinson 2019 的全文在 De Gruyter 上直接抓不到，读的是 Wayback Machine 存档的出版社 PDF。他 2018 年 Ischia 会议的幻灯片（服务器证书错误）和原文文献 [5] Lennox–Robinson 2004 年的专著（付费）读不到，问题的出处没有回原书核对。（4）超中心性没有记成「部分解决」：文献里没有把它称作这个问题的部分解决，亚幂零情形又是成书前原文已说的。（5）GitHub 上 facebookresearch/atlas-lean 的 Min-n 目录只有可数性等节点，没有 Fitting 子群这一条。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/037.json`](../data/status/math/037.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
