がが

# 最近の活動

- C言語で書かれたソースコードの2038年問題をASTを用いた静的解析で検出するツール、[y2038detect](https://github.com/mar-tusita/y2038detect)をとりあえず作りました。「ぜひ皆さんお使いください」と言うにはまだまだ不十分な点は多いのですが、「ずたぼろじゃねえの」って感じでもなく、とりあえず動きますね使えますね、くらいにはなっています。中身の話は[SIGSS 2026年12月研究会](https://ken.ieice.org/ken/paper/20261210q2Aw/)で話しました。
  - 研究会投稿版には入り切らなかった分などを追加などした英文版を[arXivにだして](https://arxiv.org/abs/2612.18319)あります。
  - 現在はv0.9.5.1です（コードは0.9.5と同じ、0.9.5で動かした実験結果がついてくる版）。SIGSS 2026年12月研究会で話をした版（v0.9.4）のbugfixです。 
  - DOIも一応取ってみました: [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24271688.svg)](https://doi.org/10.5281/zenodo.24271688)
- [scholist](https://github.com/mar-tusita/scholist)は現状alpha release位、最低限変なことが起きずに使えるくらいにはなっている、はず。FeaturesというよりはUXまわりが全然鍛えられてないので、そのへんが現状の課題（JSONファイルを人間が書く、のはなんとかしたいけど、さてどうしましょう）。
- pLaTeX卒業したいな、と思ったので、[情報処理学会のスタイルファイルをLuaLaTeX対応](https://mar-tusita.github.io/ipsj-lualatex/)させてみました。なんか変だった、とか、IPSJ側のスタイルファイルが更新された、とかがあれば教えてください。
- 世の中たくさんあるのは理解してますが、単に私の需要を満たしたかったので、[情報処理学会LaTeXスタイルファイル](https://github.com/mar-tusita/ipsj-platex)と[IEICE 和文論文用LaTeXスタイルファイル](https://github.com/mar-tusita/ieicej-platex)と[IEICE 英文論文用LaTeXスタイルファイル](https://github.com/mar-tusita/ieice-platex)のテンプレートリポジトリを作ってあります。他とちょっとだけ違うのは、TeX Live 2026動作確認済latexmkrcつき、なのでそのままOverleafに持っていって使ってもいい、はず。
- 昔GistいまNotion上にある小ネタ
  - [Windows上でVSCodeを使うLaTeX環境の構築](https://matusita.notion.site/Windows-VSCode-LaTeX-394560f65725807f8218e830f5e532ce): あんまり見たことない気がするんですけど、WSLでコンテナ叩いてLaTeXコンパイルさせる＋エディタとしてのVSCode、で案外まともな環境は低コストで作れる、ってはなし。
  - [LaTeXコンパイルできるGitHub Actions](https://matusita.notion.site/LaTeX-GitHub-Actions-394560f657258022b33fe70953971a87?pvs=74): 2回遠回りしながら、手元にLaTeXコンパイル環境がなくてもGitHub Actionsでなんとかしたい、ってはなし。

# Upcoming SE events

<!-- CALENDAR:START -->
- **2026/12/15 (Tue)**: 【締切】SANER 2027 Workshops & Tutorials（Tutorials）投稿締切 （Richmond, Virginia, USA）
- **2026/12/18 (Fri)**: 【締切】ICPC 2027 Replications and Negative Results (RENE) 論文締切 （Dublin, Ireland）
- **2026/12/18 (Fri)**: 【締切】JSSST「ソフトウェア論文」特集 投稿締切
- **2026/12/18 (Fri)**: 【締切】MSR 2027 Industry Track / Mining Challenge abstract 締切
- **2026/12/18 (Fri)**: 【締切】SANER 2027 Doctoral Symposium 論文締切 （Richmond, Virginia, USA）
- **2026/12/23 (Wed)**: 【締切】MSR 2027 Mining Challenge 論文締切
- **2026/12/23 (Wed)**: 【締切】SIGSE ウィンターワークショップ2027 参加申込締切（事前申込価格）
- **2027/01/08 (Fri)**: 【締切】ISSTA 2027 abstract締切
- **2027/01/08 (Fri)**: 【締切】SIGSS 2027年3月研究会 発表申込締切
- **2027/01/08 (Fri) - 01/09 (Sat)**: 【開催】SIGSE ウィンターワークショップ2027・イン・姫路 （姫路商工会議所）
<!-- CALENDAR:END -->

これ以降の予定は[Google Calendar](https://calendar.google.com/calendar/embed?src=399fd7c5e87af04d741237e3c7c32a26970d6b4ada90dfdbea5441b024e141ad%40group.calendar.google.com&ctz=Asia%2FTokyo&mode=agenda)にあります。

<!--
### Hi there 👋

**mar-tusita/mar-tusita** is a ✨ _special_ ✨ repository because its `README.md` (this file) appears on your GitHub profile.

Here are some ideas to get you started:

- 🔭 I’m currently working on ...
- 🌱 I’m currently learning ...
- 👯 I’m looking to collaborate on ...
- 🤔 I’m looking for help with ...
- 💬 Ask me about ...
- 📫 How to reach me: ...
- 😄 Pronouns: ...
- ⚡ Fun fact: ...
-->
