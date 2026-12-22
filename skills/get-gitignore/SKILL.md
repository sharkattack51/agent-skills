---
name: get-gitignore
description: GitHub公式の gitignore テンプレート集(github/gitignore)から、該当する .gitignore を取得してプロジェクトに作成する。ユーザーが「.gitignore作って」「Unity用のgitignore欲しい」「gitignore設定して」のように言ったとき、または新規プロジェクトのセットアップ中に .gitignore が存在しない/空だと気づいたときは、自分でテンプレートを探したり空ファイルを作ったりせず、必ずこのスキルを使うこと。Unity, UnrealEngine(ue), VisualStudio(vs), CakePHP, Node, Python, Go, Vue などの環境名・言語名・略称を解釈し、複数環境の組み合わせ指定にも対応する。
---

# get-gitignore

`github/gitignore` (https://github.com/github/gitignore) が提供する公式テンプレートから、指定された開発環境・プログラミング言語に対応する `.gitignore` を取得し、プロジェクトに配置するスキル。

## なぜこの手順が必要か

`github/gitignore` リポジトリのファイル名は単純な先頭大文字化では再現できないものが多い（`CakePHP`, `VisualStudio`, `UnrealEngine`, `TeX` など）。
適当に推測すると 404 になりやすいので、下記の正規化ルールに従うこと。

## 手順

### 1. 環境名・言語名を正規化する

ユーザーが指定した文字列ごとに、以下の順で正規化する:

1. **`/` を含む場合**（例: `community/JavaScript/Vue`）は、リポジトリ内のサブディレクトリを直接指しているので、そのまま使う。大文字小文字も入力どおりに扱う。
2. **含まない場合**は、小文字化してから `references/special-case-names.md` の対応表を確認する。一致するキーがあれば、その変換後の表記を使う（例: `vs`→`VisualStudio`、`ue`→`UnrealEngine`、`cakephp`→`CakePHP`）。
3. **表にも無い場合**は、先頭を大文字にしたキャメルケースに変換する（例: `unity`→`Unity`、`python`→`Python`、`go`→`Go`、`node`→`Node`）。区切り文字（`-`, `_`, スペース）がある場合は各単語の先頭を大文字にして連結する。

### 2. テンプレートを取得する

正規化した名前を使ってURLを組み立てる:

```
https://raw.githubusercontent.com/github/gitignore/main/{正規化した名前}.gitignore
```

このURLを `curl` で取得する。`WebFetch` は内容を加工して返すことがあり、原文の保存には使わない。

- レスポンス結果が `404` であれば、そのテンプレートは存在しない。ユーザーにその旨を伝え、綴りが近い候補を提案するか、 https://github.com/github/gitignore のディレクトリを検索して正しいパスを探す。当てずっぽうで別名を何度も試すより、一度確認したほうがよい。
- 取得できた場合は次のステップへ進む。

### 3. 保存先を決める

- 特に指定がなければカレントディレクトリ（プロジェクトルート）に `.gitignore` として保存する。
- **既に `.gitignore` が存在する場合は上書きしない。** 中身をユーザーに見せて、「末尾に追記する」「別ファイル(`.gitignore.new`など)に保存する」「マージして重複行を除いた内容にする」のどれを望むか確認する。

### 4. 末尾の追記処理

取得した内容に `.DS_Store` という行が含まれていなければ、末尾に以下を追記する（macOS利用者向けの慣例）。すでに含まれていれば何もしない。

```

# Append Ignores
.DS_Store
```

### 5. 複数環境を一度に指定された場合

例:「UnityとVisualStudio用」「Node.jsとPythonの両方」のように複数指定された場合は、それぞれのテンプレートを取得したうえで1つの `.gitignore` にまとめる。各テンプレートの前に区切りコメントを入れ、行単位の重複は1つにまとめる:

```
# ==== Unity ====
...(Unityのルール)...

# ==== VisualStudio ====
...(VisualStudioのルール、Unityと重複する行は省略)...

# Append Ignores
.DS_Store
```

### 6. 完了報告

保存したファイルパスと、含めたテンプレート名を報告する。

## 参考

- テンプレート一覧: https://github.com/github/gitignore
- 生ファイルの直リンク規則: `https://raw.githubusercontent.com/github/gitignore/main/{Name}.gitignore`
- 特殊表記の対応表: `references/special-case-names.md`
