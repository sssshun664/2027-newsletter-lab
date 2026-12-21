# 実験ノート

実験ごとにPython 3.11の依存環境を切り替えた。元ファイルを別の空の作業フォルダに用意し、そこで各スクリプトを呼び出す。Webサーバー、APIキー、追加学習は不要。モデルの配布条件はそれぞれの配布元で確認する。

## 文献検索

[allenai/specter-bench](https://huggingface.co/datasets/allenai/specter-bench/tree/main/data) から、T を litsearch と patrepeval_paper_patent_retrieval に置き換え、次の名前で保存する。

- T.arrow ← data/T/test/document_store.arrow
- T.parquet ← data/T/test/query_records/dataset_setting=T/split=test/part-00000.parquet

pyarrow、NumPy 1.26.4、torch、transformersを使用。tasks.py は各クエリの候補集合を統合してから選ぶ。文書ID単位なので同一タイトルが複数出ることもある。配布済み候補に正解を含めた再順位付けに近く、巨大な外部コーパスでの性能を保証しない。

1. search.py は mini/ に sentence-transformers/all-MiniLM-L6-v2 を配置。torch 2.5.1、transformers 4.57.3でマスク付き平均。
2. oldrun.py は old/ 配下に allenai の specter2_base、specter2、specter2_adhoc_query の各フォルダを配置。adapters 1.2.0、transformers 4.51.3。質問だけadhoc、その他はproximity。CLSを使用。
3. final.py は model/ に allenai/specter3-small を配置。torch 2.10.0、transformers 5.14.1、float32、eager attention、末尾の非パディングトークンを使用。BOSとEOSを確認。指示文は短い問いにのみ追加。各モデルのトークン上限は160。全文の比較ではない。
4. score.py は上記3モデルとBM25を比較。map.py で論文の主成分と異なるテーマの近傍を計算。簡易タグはタイトルの正規表現による先勝ち。関連性の判定は人が行う。

## データ分析と画像

- data.py は full.zip（steel_pp_v1_data.zip）と nav.zip（ai-science-navigator-data-v1.2.0.zip）を使用。scikit-learn 1.9.1。抽出実験では記号、桁区切り、指数表記や単位変換を扱わない。最初の数値が材料名や図番号になる場合もある。
- molecules.py は [UniParser/MolParser-Mobile-V2](https://huggingface.co/UniParser/MolParser-Mobile-V2) のPythonコード・重み・設定を mobile/ に保存し、出力用 repo/img/ を作って使う。transformers 5.14.1、torch 2.10.0、timm、opencv、RDKit。モデル出力のSMILES部分を再描画。切り出しや学習は評価しない。
- 各JSONは分析用の中間結果。サイトの data.js は結果をまとめ、長い抜粋等を表示用に絞ったもの。モデル重みや原文抄録の一括データは含まない。
