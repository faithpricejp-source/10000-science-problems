# Calabi-Yau 模空间的陈数不等式

Chern Number Inequalities on Calabi-Yau Moduli

《10000 个科学难题·数学卷》第 78 篇。原文不在本仓库，下面是核查记录。

> **现状**：开放方向（无明确判据）（核查日期 2026-12-25，把握 medium）

卡拉比–丘流形是弦论里用来卷起多余维度的一类空间，把同一类型的卡拉比–丘流形全部收在一起，得到的参数空间叫模空间。陈数是刻画空间弯曲和拓扑的一组数，陈数之间的不等式往往能说明空间有哪些限制。原文希望在卡拉比–丘模空间上建立这样的不等式，但没有写出具体是哪一条，也没有说做到什么程度算完成，所以这是研究方向。原文作者陆志勤与 Douglas 的论文（2009 年 2 月上网，2013 年发表于《数学年刊》Math. Ann.）给出了一批：各种陈数积分都不超过霍奇度量体积的一个固定倍数。此后别人在一维参数的族上得到不等式，在高维参数的族上得到推广。没有查到像曲面的宫冈–丘不等式那样精确、并能说明等号何时成立的结果。

**目前进展到哪一步**：（1）与成书同时：Lu–Douglas 2009 年 2 月的预印本证明模空间上陈–Weil 形式的高斯–博涅–陈型定理，并由此得到有理性；文中还有两条直接叫「陈数不等式」的推论，用霍奇度量的体积控制霍奇丛和 Weil–Petersson 度量的陈数积分。2013 年正式发表。原文文献 [3] 当时写的是「准备中」。（2）第一陈类：Liu 与 Yin 2014 年证明，在霍奇度量或 Weil–Petersson 度量下，模空间的第一陈形式代表紧化上典则延拓的第一陈类。（3）一维底：Liu 与 Xia 2018 年（《中国科学：数学》2019 年）对紧黎曼面上的 3 维和 4 维卡拉比–丘族证明 Arakelov 型不等式，并得到一般纤维欧拉数的界。（4）曲率：Li（Qiongling）2020 年给出卡拉比–丘模空间上霍奇度量全纯截面曲率的精确上界。（5）高维底：Shentu（Junchao）2023 年预印本把 Arakelov 型不等式推广到高维底上的族，用于证明有界性。这些不等式多为上界估计；等号情形的刻画，没有查到针对卡拉比–丘模空间的一般结果（只在有限检索范围内）。

**来源**

- [Lu, Douglas: Gauss-Bonnet-Chern theorem on moduli space (arXiv:0902.3839；Math. Ann. 357 (2013), 469–511)](https://arxiv.org/abs/0902.3839)（2009）：原文提到的「准备中」的工作：模空间上的高斯–博涅–陈型定理。
  > In this paper, we proved the Gauss-Bonnet-Chern theorem on moduli space of polarized Kahler manifolds. Using our results, we proved the rationality of the Chern-Weil forms (with respect to the Weil-Petersson metric) on CY moduli.
- [Lu, Douglas: Gauss-Bonnet-Chern theorem on moduli space（arXiv 第 1 版全文，2009 年 2 月）](https://arxiv.org/pdf/0902.3839v1)（2009）：第 1 版（成书前三个月）就已经给出可视为陈数不等式的上界。
  > we give the intrinsic upper bound of the integrals, which can be regarded as Chern number inequalities on moduli space.
- [Lu, Douglas: Gauss-Bonnet-Chern theorem on moduli space（arXiv 第 2 版全文，2014 年 3 月）](https://arxiv.org/pdf/0902.3839)（2014）：推论 6.1：Weil–Petersson 度量的陈数积分由霍奇度量的体积控制。
  > Moreover, we have the following Chern number inequalities
- [Liu, Yin: Remarks on the Chern classes of Calabi-Yau moduli (arXiv:1412.7221)](https://arxiv.org/abs/1412.7221)（2014）：第一陈形式代表紧化上的第一陈类。
  > We prove that the first Chern form of the moduli space of polarized Calabi-Yau manifolds, with the Hodge metric or the Weil-Petersson metric, represent the first Chern class of the canonical extensions of the tangent bundle to the compactification of the moduli space with normal crossing divisors.
- [Liu, Xia: Remarks on BCOV invariants and degenerations of Calabi-Yau manifolds (arXiv:1801.06281；Sci. China Math. 2019)](https://arxiv.org/abs/1801.06281)（2018）：一维底上卡拉比–丘族的 Arakelov 型不等式和欧拉数的界。
  > by using Yau's Schwarz lemma, we prove Arakelov type inequalities and Euler number bound for Calabi-Yau family over a compact R
- [Li: Nilpotent Higgs bundles and the Hodge metric on the Calabi-Yau moduli (arXiv:2005.13939；IMRN 2022)](https://arxiv.org/abs/2005.13939)（2020）：霍奇度量曲率的精确上界。
  > obtaining a sharp upper bound of the holomorphic sectional curvatures of the period domain and the Hodge metric on the Calabi-Yau moduli.
- [Shentu: Arakelov Type Inequalities and Deformation Boundedness of polarized varieties (arXiv:2302.10200)](https://arxiv.org/abs/2302.10200)（2023）：高维底上的 Arakelov 型不等式（预印本）；正文例 1.9 把卡拉比–丘族列为适用对象。
  > We give two kinds of generalizations of Arakelov type inequalities for higher dimensional families.

备注：原文没有一句说某件具体的事尚未做到、尚未证明；末段只说「建立 Calabi-Yau 空间的陈数不等式更有物理的背景. 这是一个很重要的问题」，没有给出要证的不等式，因此整篇记研究方向，不立子问题。原文提到的 BCOV 猜想两部分，原文自己说都已解决，不是未决问题。基线：Lu–Douglas 预印本是 2009 年 2 月 23 日贴出，早于成书三个月，第 1 版已含两条「陈数不等式」；若把原文的要求读成「给出任何一批陈数不等式」，那么答案在成书时就由原文作者自己给出了，不算成书后的进展。若把「建立陈数不等式」读成要一个像宫冈–丘那样精确、带等号刻画的不等式，则没有查到有人做到；这一读法是我的推断，原文没有写。Li 与 Liu–Xia 的刊名年份取自检索条目，没有打开期刊页核对。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/078.json`](../data/status/math/078.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
