#!/usr/bin/env python3
"""プランファイル内のファイルリンクを検証する

使い方: python3 -I check_links.py [プランファイルのパス] [--show]
  パスを省略すると、~/.claude/plans/ の最終更新が最新の .md を対象にする。相対パスは絶対パスに直して扱う

書式のルール（画面ごとの実測結果。承認ダイアログは絶対パス、IDEは相対パスのMarkdownリンクだけが開ける）:
  - 正本（~/.claude/plans/ 直下。承認ダイアログで見る）: [名前](/絶対パス#L開始-L終了)
  - コピー（それ以外のフォルダ。/keep-plan の保存先で、IDEで見る）: [名前](そのフォルダ基準の相対パス#L開始-L終了)
  - <a href> は承認ダイアログで生表示になるため使わない

チェック内容:
  - 書式: 正本なら絶対パス、コピーなら相対パスか。<a href> が残っていないか
  - リンク先が実在するか（コピーはプランファイルのフォルダ基準で解決する）
  - #L開始 / #L開始-L終了 の行番号がファイルの行数の範囲内か
  - --show: アンカーの先頭行の内容を表示（意図した行を指しているかの目視確認用）
  - コードブロック・インラインコード内は「書式の例」なので対象外
  - http:// など `://` を含むURLは対象外
終了コード: 0=すべてOK / 1=NGあり / 2=使い方の誤り（引数が2つ以上・ファイルが存在しない・最新ファイルが見つからない）
"""
import os
import re
import sys

args = [a for a in sys.argv[1:] if a != "--show"]
if len(args) > 1:
    print("使い方: python3 -I check_links.py [プランファイルのパス] [--show]")
    sys.exit(2)

if args:
    plan = os.path.abspath(args[0])
else:
    # 引数なし: ~/.claude/plans/ の最終更新が最新の .md を対象にする
    plans_dir = os.path.expanduser("~/.claude/plans")
    cands = [os.path.join(plans_dir, f) for f in os.listdir(plans_dir) if f.endswith(".md")] if os.path.isdir(plans_dir) else []
    if not cands:
        print("対象のプランファイルがありません:", plans_dir)
        sys.exit(2)
    plan = max(cands, key=os.path.getmtime)
    print("対象(最新のプランファイル):", plan)

show = "--show" in sys.argv
if not os.path.isfile(plan):
    print("ファイルが存在しません:", plan)
    sys.exit(2)

base = os.path.dirname(plan)
is_master = os.path.realpath(base) == os.path.realpath(os.path.expanduser("~/.claude/plans"))
text = open(plan, encoding="utf-8").read()

# コードブロックとインラインコードの中は「書式の例」なのでリンクとして扱わない
text = re.sub(r"```.*?```", "", text, flags=re.S)
text = re.sub(r"`[^`\n]*`", "", text)

ng = 0

# 1) <a> タグは使わない（承認ダイアログで生表示になる）
for h in re.findall(r'<a\s[^>]*href="([^"]*)"', text):
    print("NG(<a>タグ。Markdownリンクにする):", h)
    ng += 1

# 2) Markdown のファイルリンク（パス部分が拡張子で終わるもの）を集める
links = []
for t in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", text):
    if "://" in t:
        continue
    if re.search(r"\.[A-Za-z0-9]+$", t.partition("#")[0]):
        links.append(t)

# 3) 書式・実在・行範囲チェック
seen = set()
for h in links:
    path, _, frag = h.partition("#")
    if is_master and not path.startswith("/"):
        print("NG(正本は絶対パス):", h)
        ng += 1
        continue
    if not is_master and path.startswith("/"):
        print("NG(コピーは相対パス):", h)
        ng += 1
        continue
    target = path if is_master else os.path.normpath(os.path.join(base, path))
    if not os.path.exists(target):
        print("NG(存在しない):", h)
        ng += 1
        continue
    if not frag:
        continue
    m = re.fullmatch(r"L(\d+)(?:-L(\d+))?", frag)
    if not m:
        print("NG(アンカー形式):", h)
        ng += 1
        continue
    start = int(m.group(1))
    end = int(m.group(2) or start)
    lines = open(target, encoding="utf-8-sig").read().split("\n")
    if start < 1 or start > end or end > len(lines):
        print("NG(行範囲外):", h, "全{}行".format(len(lines)))
        ng += 1
        continue
    if show and (path, frag) not in seen:
        seen.add((path, frag))
        print("  {} #{} -> {}".format(os.path.basename(path), frag, lines[start - 1].strip()[:70]))

print("リンク数={} NG={}".format(len(links), ng))
sys.exit(1 if ng else 0)
