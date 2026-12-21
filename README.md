# Newsletter Lab · 2027年1月号

**[GitHub Pagesで5つの実験を体験する](https://sssshun664.github.io/2027-newsletter-lab/)**

ブラウザーで index.html を開くと、5つの実験を体験できます。外部通信は出典をクリックした時だけです。単一HTML版は画像も内包しています。入力した情報の送信やオンライン推論はありません。

## 15分の勉強会

| 時間 | 画面 | 参加者への問い |
|---|---|---|
| 4分 | SPECTER3 | 検索の上位10件しか読めないなら、どちらを使うか。論文から特許を探し、BM25だけが拾った例も確認する。下の地図ではテーマが違う論文の共通点を読む。 |
| 2分 | Navigator | 材料科学の517件から221件になるまでに、何が除かれたか。AIで未解決なら、科学全体でも未解決か。 |
| 3分 | MolParser | 乳酸 A を384、48 pxの順に切り替える。結合を表すくさびと、出力の @ は残っているか。 |
| 3分 | MatScout | 表の最初の行から引張強度を当てる。次に本文に切り替え、700 MPaと817 MPaのどちらを選ぶか。 |
| 3分 | 鋼材 | 1,000 MPa・20%を満たす点から原文に戻る。次に未知の論文で予測すると誤差が変わる理由を考える。 |

最後に、検索対象・本文と表の関係・画像解像度・出典IDのどれが自分の扱うデータに残っているかを確認します。

## データと制約

- [SPECTER-Bench](https://huggingface.co/datasets/allenai/specter-bench) の LitSearch と PatRepEval paper–patent retrieval を使用。原セットの著者とAi2に帰属。PatRepEvalはCC BY-NC 4.0。表示は問い・タイトル・識別子と独自の順位。引用関係の有無や権利範囲は判定しません。
- [AI Science Navigator](https://doi.org/10.5281/zenodo.25184794) Sun ほか。分析表を再集計。個票と非公開分の集計を併用。事例の実験結果は再現対象外。
- [MolParser-Mobile-V2](https://huggingface.co/UniParser/MolParser-Mobile-V2) UniParser。非営利の学習用途で自作構造式を認識。重みはCC BY-NC-SA 4.0で再配布しません。商用API不使用。
- [鋼材データ](https://doi.org/10.5281/zenodo.24231683) Taniushkina ほか。Metals 各原著の抜粋は表示するDOIに帰属。数値を選択・結合して評価用に加工。Navigatorの独自分析表と鋼材データは [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- MatScoutは[原論文](https://arxiv.org/abs/2612.16907)の評価の考え方を参考にした独自の対照実験。著者のモデルの評価値とは比較できません。

## 検証コード

experiments/ に使用した分析コードを収録。依存ライブラリとデータは同梱しません。既存のサイトを閲覧するだけなら実行不要です。
