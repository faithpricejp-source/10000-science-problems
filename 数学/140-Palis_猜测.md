# Palis 猜测

Palis' Conjecture

《10000 个科学难题·数学卷》第 140 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

微分同胚可以理解为一个空间到自身的光滑可逆变换，反复作用就成了动力系统。Palis 猜测说：任何这样的系统，只要允许作任意小的改动，要么能变成「双曲」的（行为规整、受得起扰动），要么能变成带有两种经典不稳定现象（同宿切、异维环）之一的。原文写作时，只有曲面上、并且只在最粗的一种「接近」标准（C¹）下得到证明。成书后，三维及以上有了较弱的版本，原猜测仍未得到确认的证明。2026 年 12 月 16 日两位数学家贴出由 ChatGPT 生成的证明草稿，但写明自己还没有核对完。更精细的接近标准（C²以上）下仍基本没有进展。

| 子问题 | 状态 | 进展 |
|---|---|---|
| C¹ 拓扑、维数 ≥ 3 的情形 | 未解决 | 没有得到确认的证明。成书后已证的是较弱的结论：把「双曲」换成「本质双曲」后对任何维数成立（Crovisier、Pujals，2010 年 11 月贴出）；远离同宿切的系统可逼近为部分双曲系统（Crovisier、Sambarino、D. Yang，2011 年贴出）。2026 年 12 月 16 日 F. Yang 与 J. Yang 的公告称 ChatGPT 6.3 Astra 在他们指导下给出了任何维数的证明，但写明两人都没有完整核对，草稿标着「未经核实」，不够记作解决声称。 |
| C^r 拓扑、r ≥ 2 的情形 | 未解决 | 没有查到证明、反例或完整解决的声称，曲面情形也没有。查到的只有局部工作：Crovisier 与 Pujals 对中心方向一维的部分双曲吸引子给出 C^{1+α}（α 很小）下的部分版本；Gourmelon 2014 年公告了一个 C^r 下的分类计划。2026 年 12 月的证明草稿只涉及 C¹。 |

**目前进展到哪一步**：（1）C¹、三维及以上：Crovisier 与 Pujals 2010 年贴出的论文证明了把「双曲」放宽为「本质双曲」（有限个双曲吸引子，吸引域合起来稠密）之后的结论，对任何维数成立；Crovisier、Sambarino、D. Yang 2011 年贴出的论文证明，不能用小改动造出同宿切的系统可以逼近为部分双曲的系统。原猜测要的是整个非游荡集双曲，还差一步。（2）最新的声称：Fan Yang 与 Jiagang Yang 2026 年 12 月 16 日贴出研究公告和草稿，称在任何维数证明了 C¹ 情形，三维另有单独论证；草稿由 ChatGPT 6.3 Astra 在两人指导下生成，两人都写明没有完整核对。若两人核对完并对证明负责，应改成 claimed；经评审发表并被引用后再改 solved。（3）C^r（r ≥ 2）：连曲面情形也没有查到证明；Gourmelon 2014 年的公告提出过一个分类同宿点附近 C^r 通有动力学的计划。（4）三维流（常微分方程）的相应猜测已由 Crovisier 与 D. Yang 在 C¹ 下证明，那是 Palis 的另一个命题，不是本篇说的微分同胚情形。

**来源**

- [F. Yang, J. Yang: Aperiodic Classes, Newhouse Phenomenon and the Strong Palis Conjecture（研究公告，arXiv:2612.26711v1，2026-12-16）](https://arxiv.org/pdf/2612.26711)（2026）：声称 C¹ 情形的证明由 ChatGPT 生成；署名作者写明没有完整核对。
  > Neither of us has checked the proofs fully.
- [F. Yang, J. Yang（同上，定理 C）](https://arxiv.org/pdf/2612.26711)（2026）：公告声称的命题就是 C¹ 的 Palis 猜测。
  > -approximated by a diffeomorphism satisfying Axiom A and the no-cycle condition, or exhibiting a homoclinic tangency or a heterodimensional cycle.
- [F. Yang, J. Yang（同上，第 4 节）](https://arxiv.org/pdf/2612.26711)（2026）：已确认的只有曲面情形；下文说 Crovisier 与 Pujals 证明的是本质双曲的稠密性。
  > proved the strong conjecture on surfaces. Crovisier and Pujals
- [The strong C¹ Palis conjecture in dimension three and in arbitrary dimension（讨论稿，2026-12-16，F. Yang 主页）](https://fanyang-math.github.io/Palis_2026-12-16.pdf)（2026）：证明草稿自述的地位。
  > This manuscript has not been fully verified by human mathematicians.
- [Crovisier, Pujals: Essential hyperbolicity and homoclinic bifurcations (arXiv:1011.3836)](https://arxiv.org/abs/1011.3836)（2010）：成书后的弱化版本：任何维数，C¹。
  > or by one which is essentially hyperbolic
- [Crovisier, Pujals（同上，引言）](https://arxiv.org/pdf/1011.3836)（2010）：作者自己说明证明的是较弱双曲概念下的猜测。
  > topology for a weaker notion of hyperbolicity.
- [Crovisier, Sambarino, D. Yang: Partial hyperbolicity and homoclinic tangencies (arXiv:1103.0869)](https://arxiv.org/abs/1103.0869)（2011）：远离同宿切的系统可 C¹ 逼近为部分双曲系统（摘要）。
  > approximated by diffeomorphisms exhibiting a homoclinic tangency or by diffeomorphisms having a partial hyperbolic structure
- [Crovisier: Dynamics of C1-diffeomorphisms: global description and prospects for classification (arXiv:1405.0305，ICM 2014 综述)](https://arxiv.org/pdf/1405.0305)（2014）：综述：曲面 C¹ 已解决，高维只有部分结果。
  > In higher dimensions some partial results have been obtained
- [Chaidez, Huang: Convex hypersurfaces and robust heterodimensional dynamics (arXiv:2607.03649)](https://arxiv.org/pdf/2607.03649)（2026）：2026 年 7 月仍作为猜想引用。
  > is exhibited by the following famous conjecture of Palis
- [Barrientos, Díaz 等: Robust heterodimensional cycles of co-index two via split blending machines (arXiv:2511.12412)](https://arxiv.org/pdf/2511.12412)（2025）：2025 年仍是猜想。
  > Homoclinic tangencies and heterodimensional cycles are conjectured to be the two primary
- [Crovisier: Birth of homoclinic intersections (arXiv:math/0605387)](https://arxiv.org/abs/math/0605387)（2006）：成书前的基线：Palis 的弱猜测，2006 年已贴出证明。
  > can be C1-approximated by a Morse-Smale diffeomorphism or by a diffeomorphism having a transverse homoclinic intersection
- [Gourmelon: Steps towards a classification of C^r-generic dynamics close to homoclinic points (arXiv:1410.1758)](https://arxiv.org/abs/1410.1758)（2014）：C^r 情形只有计划和公告。
  > This paper only contains announcements and a few sketches of proofs
- [Crovisier, Yang: On the density of singular hyperbolic three-dimensional vector fields: a conjecture of Palis (arXiv:1404.5130)](https://arxiv.org/abs/1404.5130)（2014）：三维流的相应猜测已证（不是微分同胚情形）。
  > those who are singular hyperbolic or exhibit a homoclinic tangency form a dense subset of the space of $C^1$-vector fields

备注：为什么没有把 C¹ 高维一条记 partially_solved：Crovisier–Pujals 的「本质双曲」版本是成书后证出的弱化形式，Crovisier 2014 年的综述把它列在「partial results」之下，但它在文献里没有作为 Palis 猜测某个情形的专名，原文也没有点名；文献里有名字的「弱 Palis 猜测」（Morse–Smale 或横截同宿相交）是成书前的结果（arXiv 2006 年 5 月）。按「拿不准记 unsolved」取严的一档。另一种读法：把这个弱化形式算作文献明确承认的部分解决，则这一条和整篇都是 partially_solved。
为什么 Yang–Yang 的公告不记 claimed：证明由 AI 生成，两位作者写明没有完整核对，没有形式化，又是只贴出 9 天的纯文字稿；三个理由各自都够。
基线：成书前已有曲面的 C¹ 情形（2000 年，原文已写）、三维和任何维数的弱 Palis 猜测（Crovisier 2006 年预印本，据 Crovisier 综述三维情形更早）。综述还说保守系统（保体积、辛）的 C¹ Palis 猜测成立，引的也是上述论文；原文没有点名，没有单列。没有查到 2009 年 5 月以前对 C¹ 高维原猜测或 C^r（r ≥ 2）情形的证明。
相近而不同的结果：Arroyo 与 Pujals 2009 年 4 月的预印本（arXiv:0904.2561）说，带边界曲面上的一个相应版本在 C² 拓扑下不成立；那是成书前的，也不是原文说的无边界情形。文献里另有一个「Palis 猜测」讲吸引子个数有限、吸引域占满测度，与本篇不是同一命题；三维流的情形见 frontier。
r ≥ 2 一条只有「没有查到」的依据，检索以 arXiv 和 tinyfish 为限；没有找到近年综述明写「C^r 情形仍开放」的原句，所以 confidence 记 medium。
Matheus 2020 年的综述 PALIS' CONJECTURES（carlos.matheus.perso.math.cnrs.fr）连不上，Berger 的 ICM 2026 综述在 HAL 上只抓到一千余字的页面，都没有引用。Crovisier–Sambarino–Yang 一文（arXiv:1103.0869）只读了摘要。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/140.json`](../data/status/math/140.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
