# 亚纯函数与其导函数有公共的波雷尔 (Borel) 方向吗？

Do A Meromorphic Function and Its Derivates Share A Common Borel Direction?

《10000 个科学难题·数学卷》第 133 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

复平面上的一个亚纯函数（除了一些极点外处处解析的函数），总有这样一条从原点出发的射线：在它附近任意窄的扇形里，函数几乎把每个值都取到「该有的那么多次」，这叫波雷尔方向。瓦利隆（Valiron）1928 年问：函数和它的导函数有没有一条共同的波雷尔方向？没有极点的情形（整函数）早已证明有；一般情形成书后多年没有定论。2026 年 12 月 15 日，贵州师范大学的 Mingjin Li 和 Xuxu Xiang 贴出预印本，声称造出了反例，即答案是「不一定有」。这份稿件公布才十天，初稿由 AI 起草，平台标注人对内容只有部分理解，也没有形式化验证或别人的确认，所以仍按未解决记。

**目前进展到哪一步**：（1）2026 年 12 月 15 日的预印本（Mingjin Li、Xuxu Xiang，hexagon:2612.02280）声称否定地解决了瓦利隆问题：存在一个有限正级亚纯函数，它自己的波雷尔方向和导函数的波雷尔方向分别落在两个不相交的角区间里，因此没有公共方向；构造用拟共形映射把环域上的模型拼到全平面，让函数在一个扇形里趋于无穷、而导函数的取值全挤在这个扇形里。稿件还给出有公共方向的充要条件，用两者球面导数的加权积分表述。还缺的：专家核对、同行评审或形式化验证；稿件声明主要借助 GPT 和 Gemini 完成，初稿由 ChatGPT 起草，平台标注「Human understanding: some parts」。若经评审发表并被别人当既成结果引用，本篇应改为已解决（否定的解决）。（2）在此之前，2009 年以后查到的都是变体：代数体函数在单位圆盘里的波雷尔半径（Wu、Xuan）、整函数与其 q 差分算子的公共波雷尔方向（Qin、Long、Wang 2024）等，没有触及原题。（3）成书前的结果：整函数情形由 Milloux 证明；庄圻泰 1997 年又给出一个充分条件；张庆德与 Dai 1989 年的例子说明导函数的波雷尔方向不一定是原函数的，但那个例子里两者仍有别的公共方向。

**来源**

- [Mingjin Li, Xuxu Xiang: On a Problem of Valiron Concerning Common Borel Directions（hexagon:2612.02280v1，2026 年 12 月 15 日，预印本）](https://hexagonmath.org/pdf/2612.02280)（2026）：推论 1.2：声称的反例（B(f) 是 f 的全部波雷尔方向）。未经评审。
  > There exists a meromorphic function f of finite positive order such that B(f ) ∩ B(f ′ ) = ∅.
- [同上，引言](https://hexagonmath.org/pdf/2612.02280)（2026）：整函数情形早已肯定解决，剩下的是有极点的一般情形。
  > For entire functions, Milloux [6] proved that every Borel direction of f ′ is also a Borel direction of f . Thus the above question has an affirmative answer for entire functions.
- [同上，AI Declarations](https://hexagonmath.org/pdf/2612.02280)（2026）：稿件初稿由 AI 起草。
  > Chat GPT also used to produce the initial draft, with the assistance of Gemini 4 Neon, we revised the original manuscript.
- [同上，平台摘要页](https://hexagonmath.org/abs/2612.02280)（2026）：平台标注：人对稿件内容的理解只到「部分」；公布日期 2026 年 12 月 15 日。
  > Human understanding: some parts
- [关于代数体函数及其导数波雷尔半径的预印本（arXiv:0906.4409）](https://arxiv.org/pdf/0906.4409)（2009）：成书时文献对瓦利隆问题的表述，与原文一致。
  > Does there exist a common Borel direction of a meromorphic function and its derivative?
- [庄圻泰：关于一个亚纯函数与其各级导数的公共Borel方向，北京大学学报（自然科学版）33(1), 1997](https://xbna.pku.edu.cn/CN/abstract/abstract1690.shtml)（1997）：成书前的附条件结果（摘要的结论 2，前面有附加假设）。
  > 若L为f(z)的一个λ级Borel 方向, 则L为f(z)和所有各级导数 f(m)(z) (m=1,2,...)的一个公共λ级Borel方向。

备注：按规程「近几周才贴出的纯文字预印本声称解决著名难题的不记 claimed」记 unsolved；另外平台标注只有部分内容经人掌握，也达不到 claimed 门槛 (a)「稿件全文经人核对过」。我读了引言、定理陈述和证明前半的一部分，没有核对证明。
稿件的问题表述（有限正级、公共波雷尔方向、至多两个例外值）与原文一致，不是名字相近的另一个问题。
基线：专门查过 2009 年以前有没有反例或证明，中英文检索都没查到；张庆德、Dai 1989 年的《公共 Borel 方向的一个反例》（只从上面稿件的引言得知内容，没读到原文）否定的是「导函数的波雷尔方向都是原函数的」，不是瓦利隆问题。
2024 年 Qin–Long–Wang 一文（doi 10.1007/s44198-024-00205-0）的检索摘录里有「open for the case of meromorphic function with finite positive order」，但 Springer 整站 503、互联网档案馆也没有，没读到上下文，所以没有当证据；2024 年时仍算开放这一点因此只有间接依据，confidence 记 medium。
原书波雷尔方向定义的公式分子印作 n(r,θ₀,ε,f=a)，少了 log；按通行定义理解为 log n / log r。「Varilon」也是原书所印。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/133.json`](../data/status/math/133.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
