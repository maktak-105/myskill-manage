"""複数ルート配下のプロジェクトを再スキャンし、curated_analysis.json との差分を出す。

使い方:
    python rescan_git.py            # 差分レポートのみ（ファイルは変更しない）
    python rescan_git.py --apply    # commit_count / latest_date を curated_analysis.json へマージ

走査ルートは同じフォルダの scan_roots.local.txt（1行1パス、# 以降はコメント、Git 管理外）から読む。
無ければ DEFAULT_ROOTS を使う。業務用フォルダ名などを公開リポジトリに載せないための分離。

マージ規則（tools/README.md の運用メモに準拠）:
- commit_count: `git rev-list --count HEAD`。登録値より減る場合は自動更新せず「要確認」として表示。
- latest_date : 最終コミット日（Git 無しはファイル最終更新日）。登録値より新しい場合のみ更新。
- start_date / スタック欄 / 説明文は手キュレーション値を維持し、変更しない。
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CURATED = os.path.join(HERE, 'curated_analysis.json')
ROOTS_FILE = os.path.join(HERE, 'scan_roots.local.txt')
DEFAULT_ROOTS = [r'~\source\project']

# 走査対象外（開発プロジェクトではない / 空フォルダ / 共通ルール置き場）
EXCLUDE = {'.vscode', '_rules', 'rikonico', 'uipath-tools'}

# フォルダ名 → 登録名（フォルダ名変更・リポジトリ名と異なる登録名の対応）
ALIASES = {
    '過去伝票': 'kako-denpyo',
    '試作システム': 'shisaku-clone',
    'konyu-buhin': 'Spring-boot',
    'dramlog-alma': 'dramlog-bar',
    '___appli-template': 'quick-app-template',
}

# 1リポジトリ内のサブフォルダを別プロジェクトとして登録しているもの
SUBDIR_PROJECTS = {
    'relation': {'clone': 'production-plan-laravel', 'clone2': 'production-plan-go'},
}

# ルート直下フォルダ自体を1プロジェクトとし、配下の入れ子リポジトリのコミットを合算するもの
NESTED_SUM = {'obsidian-claude'}

SKIP_DIRS = {'.git', 'node_modules', '.venv', 'venv', 'bin', 'obj', 'target', '.next', 'dist', 'build', '__pycache__'}


def git(path, *args):
    cmd = ['git', '-c', 'safe.directory=*', '-C', path, *args]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore')
    return res.stdout.strip() if res.returncode == 0 else None


def is_repo_root(path):
    top = git(path, 'rev-parse', '--show-toplevel')
    return top is not None and os.path.normcase(os.path.abspath(top)) == os.path.normcase(os.path.abspath(path))


def git_stats(path, subdir=None):
    spec = ['--', subdir] if subdir else []
    dates = git(path, 'log', '--format=%ad', '--date=short', *spec)
    if not dates:
        return None
    dates = dates.splitlines()
    count = len(dates) if subdir else int(git(path, 'rev-list', '--count', 'HEAD') or 0)
    return {'first': min(dates), 'last': max(dates), 'count': count, 'git': True}


def file_stats(path):
    latest = None
    n = 0
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            try:
                t = os.path.getmtime(os.path.join(root, f))
            except OSError:
                continue
            n += 1
            latest = t if latest is None or t > latest else latest
    if latest is None:
        return None
    from datetime import datetime
    return {'first': None, 'last': datetime.fromtimestamp(latest).strftime('%Y-%m-%d'), 'count': 0, 'git': False, 'files': n}


def load_roots():
    if os.path.exists(ROOTS_FILE):
        with open(ROOTS_FILE, encoding='utf-8') as f:
            roots = [l.split('#', 1)[0].strip() for l in f]
        roots = [r for r in roots if r]
    else:
        roots = DEFAULT_ROOTS
    return [os.path.expanduser(r) for r in roots]


def scan():
    found = {}      # 登録名 -> stats
    unmapped = []   # 登録名に無いフォルダ
    for root in load_roots():
        if not os.path.isdir(root):
            print(f'[warn] ルートが存在しません: {root}')
            continue
        base = os.path.basename(root.rstrip('\\/'))
        if base in NESTED_SUM:
            parts = [p for p in [root] + [os.path.join(root, d) for d in os.listdir(root)] if os.path.isdir(p) and is_repo_root(p)]
            stats = [s for s in (git_stats(p) for p in parts) if s]
            if stats:
                found[base] = {'first': min(s['first'] for s in stats), 'last': max(s['last'] for s in stats),
                               'count': sum(s['count'] for s in stats), 'git': True, 'path': root}
            continue
        for item in sorted(os.listdir(root)):
            p = os.path.join(root, item)
            if not os.path.isdir(p) or item in EXCLUDE or item.startswith('.'):
                continue
            if item in SUBDIR_PROJECTS:
                for sub, name in SUBDIR_PROJECTS[item].items():
                    s = git_stats(p, sub)
                    if s:
                        found[name] = {**s, 'path': os.path.join(p, sub)}
                continue
            name = ALIASES.get(item, item)
            s = git_stats(p) if is_repo_root(p) else file_stats(p)
            if s is None:
                continue  # 空フォルダ等
            if name in found and found[name]['git'] and not s['git']:
                continue  # 同名の残骸フォルダ（Git 無し）より Git 実体を優先
            found[name] = {**s, 'path': p}
    return found


def main():
    apply = '--apply' in sys.argv
    with open(CURATED, encoding='utf-8') as f:
        data = json.load(f)
    by_name = {p['name']: p for p in data}
    found = scan()

    changes, review = [], []
    for name, s in sorted(found.items(), key=lambda x: x[0].lower()):
        p = by_name.get(name)
        if p is None:
            review.append(f'未登録: {name}  ({s["path"]}, first={s["first"]}, last={s["last"]}, commits={s["count"]})')
            continue
        upd = {}
        if s['git']:
            if s['count'] > p['commit_count']:
                upd['commit_count'] = (p['commit_count'], s['count'])
            elif s['count'] < p['commit_count']:
                review.append(f'コミット数減: {name}  登録 {p["commit_count"]} > ローカル {s["count"]}（維持）')
        if s['last'] and s['last'] > p['latest_date']:
            upd['latest_date'] = (p['latest_date'], s['last'])
        if upd:
            changes.append((name, upd))
            if apply:
                for k, (_, new) in upd.items():
                    p[k] = new

    missing = sorted(set(by_name) - set(found), key=str.lower)

    print(f'== 更新 {len(changes)} 件')
    for name, upd in changes:
        print('  ' + name + ': ' + ', '.join(f'{k} {o} -> {n}' for k, (o, n) in upd.items()))
    print(f'== 要確認 {len(review)} 件')
    for r in review:
        print('  ' + r)
    print(f'== 走査ルートに無い登録プロジェクト {len(missing)} 件（登録値維持）')
    print('  ' + ', '.join(missing))
    total = sum(p['commit_count'] for p in data)
    print(f'== 合計: {len(data)} プロジェクト / {total} コミット' + ('（適用後）' if apply else '（現登録値）'))

    if apply and changes:
        # 既存ファイルと同じ書式（indent=2・末尾改行なし・Windows のテキストモード改行）で書き戻す
        with open(CURATED, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print('curated_analysis.json を更新しました。')


if __name__ == '__main__':
    main()
