# 图灵 (Turing) 等价问题

The Turing Equivalence Problem

《10000 个科学难题·数学卷》第 10 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

原文问：图灵等价关系 ≡_T 在全体可数 Borel 等价关系中是否通用（Kechris 提出的问题）。2021 年出版的综述仍写明这个问题是开放的。2026 年 12 月 8 日 Tomasz Steifer 在 arXiv 贴出预印本，声称在 ZF+DC 下证明了否定答案：两份 ≡_T 的不交并不能 Borel 归约到一份 ≡_T，所以 ≡_T 不是通用的。作者说明证明是用 OpenAI 的模型得到、再经人工整理的。到核查日这份预印本只贴出 17 天，没有正式发表，也没有查到已完成的独立核验，所以记为「有解决声称，待确认」，不记为「已解决」。

**声称的解法**：在 ZF 加依赖选择公理下、不假设 Martin 猜想，直接证明作者称为「值域共尾性」的性质：任何保持图灵等价的可数对一 Borel 映射，其值域与每个图灵锥相交。再用 Martin 的 Borel 锥定理，推出两份 ≡_T 的不交并不能 Borel 归约到一份 ≡_T，所以 ≡_T 不通用。

- 结果：否定：图灵等价 ≡_T 在可数 Borel 等价关系中不是通用的；两份 ≡_T 的不交并不能 Borel 归约到一份 ≡_T。
- 作者与年份：Tomasz Steifer（作者说明证明由 OpenAI 的模型得到，再经人工整理成文），2026

**目前进展到哪一步**：声称出现之前的已知结果：算术等价是通用的（Slaman–Steel）；图灵等价不是「一致通用」的（Montalbán–Reimann–Slaman，未发表）；Martin 猜想蕴含 ≡_T 不通用（Dougherty–Kechris），所以肯定答案会否定 Martin 猜想。Steifer 的预印本不假设 Martin 猜想，直接证明他称为「值域共尾性」的性质：任何保持图灵等价的可数对一 Borel 映射，其值域与每个图灵锥相交；由此加上 Martin 的 Borel 锥定理推出 ≡_T 不通用。2026 年 12 月 23 日 Lu Liu 的预印本把它当作已有结果引用，并称自己的定理可看作它的推广。还差的一步是同行核验或正式发表。

**来源**

- [Steifer: On the nonuniversality of Turing equivalence (arXiv:2612.13960v1, 2026-12-08)](https://arxiv.org/pdf/2612.13960)（2026）：预印本的主定理：否定回答原文的问题（≡_T 不通用）。这是作者的声称，尚未经同行评审。
  > Main Theorem. In ZF + DC, the disjoint union of two copies of Turing equivalence does not Borel reduce to Turing equivalence. Hence Turing equivalence is not a universal countable Borel equivalence relation.
- [Steifer: On the nonuniversality of Turing equivalence (arXiv:2612.13960v1, 2026-12-08)](https://arxiv.org/pdf/2612.13960)（2026）：证明由 AI 模型得到、作者整理成文，属于 AI 主导的证明声称。
  > I used OpenAI model GPT 6.2 Astra to obtain the proof and for drafting the manuscript.
- [AI Proof Watch: Nonuniversality of Turing equivalence: assessment (2026-12-10)](https://aiproofwatch.com/updates/nonuniversality-of-turing-equivalence-c39e12af)（2026）：第三方跟踪页在 2026-12-10 没有找到已完成的证明核验。
  > The preprint gives the argument in §3 and the reduction in §2. No completed proof check was identified.
- [Lu Liu: Lebesgue measure version of Martin conjecture (arXiv:2612.38576v1, 2026-12-23)](https://arxiv.org/pdf/2612.38576)（2026）：两周后另一位作者的预印本把 Steifer 的结论当作已有结果引用并沿用其论证。这是引用，不是独立核验报告。
  > One of the motivation also comes from a recent remarkable result of Tomasz Steifer [8], which says that Turing equivalence is not a universal countable Borel equivalence relation.
- [Caicedo, Löwe: The Fourteen Victoria Delfino Problems and their Status in the Year 2020 (The Cabal Seminar, Vol. IV, CUP 2021)](https://pure.uva.nl/ws/files/61758191/hbm770.pdf)（2021）：2021 年出版的综述：Kechris 的问题对图灵等价仍然开放；算术等价已知是通用的。
  > Slaman and Steel have also shown that arithmetic equivalence is universal [MSS16, § 2], but the question remains open for Turing equivalence.
- [Caicedo, Löwe: The Fourteen Victoria Delfino Problems and their Status in the Year 2020 (The Cabal Seminar, Vol. IV, CUP 2021)](https://pure.uva.nl/ws/files/61758191/hbm770.pdf)（2021）：此前的弱化结果：图灵等价不是「一致通用」的（Montalbán、Reimann、Slaman）。
  > have shown (in unpublished work) that Turing equivalence is not uniformly universal [Sla09].

备注：1) 判定口径：有完整的否定证明声称，只是预印本、尚无确认，按规程记 claimed（有解决声称，待确认）。若 Steifer 的证明通过核验或正式发表，应改为 solved（答案：否，≡_T 不通用）。2) 没有搜到指出证明有错的来源，也没有搜到完成的形式化验证或第三方的完整复述；AI Proof Watch 2026-12-10 的评估栏写的是 Technical verification: Unclear。3) 推断（非来源原话）：Lu Liu 的引用说明已有同行在读并沿用这一论证，但这还不是规程意义上的「同行公认」；与 011 相比，这里还没有第三方独立写出的完整证明。4) 检索结果里还有 Hexagon、Zenodo 上几篇 2026 年的相关预印本（Tanaka、Lupini 署名），其中一篇的摘要片段称该结论由 Steifer 首证；这些平台和稿件我无法核实，没有用作证据。5) confidence 记 medium 的原因：「此前开放、现有未确认的否定证明」这一点证据充分；证明本身对不对，我无法判断。 6) 跨家族二审（Gemini，2026-12-25，可联网）：同意本条状态。它称 Palomar Registry 上有 Kjos-Hanssen 依 Steifer 的论证做的 Lean 形式化登记；我读该站首页没有核到（页面只取到 1071 字，无相关字样），未采用，第 2 点的「没有搜到」只代表我查过的来源。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/010.json`](../data/status/math/010.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
