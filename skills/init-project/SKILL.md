---
name: init-project
description: プロジェクトの初期化を行う。プロジェクト内容を確認して各必要ドキュメントを作成。また、セッション中の指摘事項への自己改善用 SessionStart hook を利用するための準備も行う。
---

# 作成するドキュメントと内容

- `CLAUDE.md`: 機能概要・開発環境・アーキテクチャ概要・出力仕様などの高レベル情報
- `.claude/project-architecture.md`: クラスシグネチャ・データフロー・アニメーション仕様などコード由来の構造詳細
- `.claude/project-structure.md`: フォルダツリー・ファイル一覧
- `.claude/tasks/lessons.md`: 過去のミスから学んだパターンと再発防止ルール
- （任意）`MEMORY.md`（auto-memory ディレクトリ配下）: コードから読み取れない主要決定事項のメモリー情報の索引

# 作業手順

`CLAUDE.md` や `.claude/` 配下のドキュメントがすでにある場合は上書きせず、変更案を示して確認を取ってから更新する。

## 1. コンテキストの初期化

`/init` を実行して `CLAUDE.md` を作成。プロジェクト内容を確認してコンテキスト情報として記載する。

## 2. プロジェクト情報ドキュメントの初期化

`.claude/project-architecture.md` `.claude/project-structure.md` を作成。プロジェクト内容を確認して記載する。

## 3. lessons.md の初期化

テンプレートをコピーして `lessons.md` を初期化する。パスは `.claude/tasks/lessons.md` 固定（SessionStart hook がこのパスを読み込むため）。
既存ファイルは上書きしない（存在チェックでスキップ）。

```bash
mkdir -p {プロジェクト}/.claude/tasks && { [ -f {プロジェクト}/.claude/tasks/lessons.md ] || cp ~/.claude/templates/lessons.md {プロジェクト}/.claude/tasks/lessons.md; }
```

## 4. メモリーの初期化（任意）

コードから読み取れない主要決定事項（理由・経緯など）がある場合のみ、auto-memory 機能でメモリーとして保存する。無ければ作成しない（`MEMORY.md` はメモリー保存時に自動で作られる）。

- 実装状況など、コードやドキュメントから導出できる情報は記録しない
- 内容は個別のメモリーファイル（frontmatter 付き）に書く
- `MEMORY.md` には各メモリーファイルへの1行ポインタのみを記載する（索引として運用）

# 完了条件（チェックリスト）

- [ ] `CLAUDE.md` が存在し、機能概要・開発環境・アーキテクチャ・出力仕様が記載されている
- [ ] `.claude/project-architecture.md` が存在し、アーキテクチャ詳細が記載されている
- [ ] `.claude/project-structure.md` が存在し、ディレクトリ構造が記載されている
- [ ] `.claude/tasks/lessons.md` が存在する
