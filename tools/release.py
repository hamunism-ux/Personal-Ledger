#!/usr/bin/env python3
"""
記帳本的發版工具：每次推上線都走這裡，版本號、更新紀錄、git 標籤才會一致。

  發新版：  python3 tools/release.py minor "做了什麼"            （新功能、行為改變）
            python3 tools/release.py patch "修了什麼"            （修正、小調整）
            加 --backend "說明"   表示這版需要同時更新 Apps Script 的 Code.gs
  回溯：    python3 tools/release.py rollback v1.12.0 "為什麼回去"
            把 App 的檔案換回 v1.12.0 的內容，再當成一個新版本發出去（歷史不刪除，之後也能再回來）。
  其他：    --trailer "Co-Authored-By: …"  可重複，附在 commit 訊息最後
            --dry-run                         只改檔案、不 commit／tag／push

版本號規則（語意化版本 MAJOR.MINOR.PATCH）：
  MINOR＋1：新功能或行為改變；PATCH＋1：修正、文字、小版面；MAJOR 留給資料格式不相容的大改。
每個版本會：
  1. 產生新的 build 代號，寫進 index.html 的 app-version、sw.js 的快取名、version.json（手機靠它自動更新）
  2. 把版本號寫進 index.html 的 app-release（設定頁顯示）
  3. 在 releases.json 加一筆，重新產生 CHANGELOG.md
  4. commit（訊息以「vX.Y.Z：」開頭）並 push；本機另打標籤 vX.Y.Z
版本對應的 commit：舊版本記在 releases.json 的 commit 欄；新版本從 commit 訊息開頭找。
（Claude 的工作環境不能推 git 標籤到 GitHub，所以不靠遠端標籤；本機標籤只是方便。）
"""
import hashlib, json, os, re, subprocess, sys, time, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_FILES = ['index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png']   # 回溯時換回的檔案（sw.js 只換快取名）
REPO_URL = 'https://github.com/hamunism-ux/Personal-Ledger'

def P(*a): return os.path.join(ROOT, *a)
def sh(*cmd, capture=False):
    r = subprocess.run(cmd, cwd=ROOT, check=True, text=True, capture_output=capture)
    return r.stdout.strip() if capture else None
def read(f): return open(P(f), encoding='utf-8').read()
def write(f, s): open(P(f), 'w', encoding='utf-8').write(s)

def load(): return json.load(open(P('releases.json'), encoding='utf-8'))
def bump(v, kind):
    a, b, c = map(int, v.split('.'))
    return f'{a + 1}.0.0' if kind == 'major' else f'{a}.{b + 1}.0' if kind == 'minor' else f'{a}.{b}.{c + 1}'

def stamp(release):
    """換 build 代號與版本號。回傳新的 build。"""
    html = read('index.html')
    build = hashlib.sha1((html + str(time.time())).encode()).hexdigest()[:8]
    html = re.sub(r'<meta name="app-version" content="[^"]*">', f'<meta name="app-version" content="{build}">', html, count=1)
    if '<meta name="app-release"' in html:
        html = re.sub(r'<meta name="app-release" content="[^"]*">', f'<meta name="app-release" content="{release}">', html, count=1)
    else:
        html = html.replace(f'<meta name="app-version" content="{build}">', f'<meta name="app-version" content="{build}">\n<meta name="app-release" content="{release}">', 1)
    write('index.html', html)
    sw = re.sub(r"const CACHE = 'ledger-[^']*';", f"const CACHE = 'ledger-{build}';", read('sw.js'), count=1)
    write('sw.js', sw)
    write('version.json', json.dumps({'v': build, 'release': release}, ensure_ascii=False))
    return build

def changelog(rel):
    out = ['# 更新紀錄', '',
           '每個版本都對應 GitHub 上的一個 commit（舊版本列在下方，新版本的 commit 訊息以版本號開頭），可以隨時回到那一版。',
           '版本號規則：中間的數字＋1 是新功能或行為改變，最後的數字＋1 是修正或小調整。',
           '', '## 怎麼回到某個版本', '',
           '跟 Claude 說「回到 v1.12.0」，或自己執行 `python3 tools/release.py rollback v1.12.0 "原因"`。',
           '回溯會把 App 的檔案換回那一版，再當成一個**新版本**發出去：手機會像平常一樣自動更新，歷史不會被刪掉，之後也能再回來。', '',
           '回溯只影響 App 本身，要注意兩件事：',
           '- **帳本資料**在 Google 試算表，不跟著回去。要還原資料，用試算表的「檔案 → 版本記錄」。',
           '- **後端** `Code.gs` 在 Apps Script，不在這個儲存庫。標了「需要更新後端」的版本，回到它之前的版本時，後端通常不用動（新後端相容舊 App）；'
           '若要連後端一起回去，在 Apps Script 的「部署 → 管理部署作業」選舊的部署版本。有些後端升級（例如分類改名）已經改過試算表的資料，退回後端也不會復原。',
           '']
    for r in rel:
        out.append(f"## v{r['version']} — {r['date']}")
        out.append('')
        out.append(f"- {r['summary']}")
        if r.get('backend'): out.append(f"- 需要更新後端：{r['backend']}")
        ref = f"build `{r['build']}`" + (f" · commit [`{r['commit']}`]({REPO_URL}/commit/{r['commit']})" if r.get('commit') else '')
        out.append(f"- {ref}")
        out.append('')
    write('CHANGELOG.md', '\n'.join(out))

def resolve(ver, rel):
    """版本號 → commit：本機標籤 > releases.json 的 commit > commit 訊息開頭「vX.Y.Z：」"""
    for ref in (f'v{ver}^{{commit}}',):
        r = subprocess.run(['git', 'rev-parse', '-q', '--verify', ref], cwd=ROOT, capture_output=True, text=True)
        if r.returncode == 0: return r.stdout.strip()
    c = next((r.get('commit') for r in rel if r['version'] == ver and r.get('commit')), '')
    if c: return c
    r = sh('git', 'log', '--format=%H', f'--grep=^v{ver}：', '-n', '1', capture=True)
    return r or ''

def main():
    args = sys.argv[1:]
    dry = '--dry-run' in args; args = [a for a in args if a != '--dry-run']
    trailers, backend, rest, i = [], '', [], 0
    while i < len(args):
        if args[i] == '--trailer': trailers.append(args[i + 1]); i += 2
        elif args[i] == '--backend': backend = args[i + 1]; i += 2
        else: rest.append(args[i]); i += 1
    if not rest or rest[0] not in ('major', 'minor', 'patch', 'rollback'): print(__doc__); sys.exit(1)
    rel = load(); cur = rel[0]['version']
    if rest[0] == 'rollback':
        target = rest[1].lstrip('v'); why = rest[2] if len(rest) > 2 else ''
        if not any(r['version'] == target for r in rel): sys.exit(f'找不到 v{target}')
        ref = resolve(target, rel)
        if not ref: sys.exit(f'找不到 v{target} 對應的 commit')
        has = lambda f: subprocess.run(['git', 'cat-file', '-e', f'{ref}:{f}'], cwd=ROOT, capture_output=True).returncode == 0
        sh('git', 'checkout', ref, '--', *[f for f in APP_FILES if has(f)])
        kind, summary = 'minor', f'回溯到 v{target}' + (f'：{why}' if why else '')
    else:
        kind, summary = rest[0], rest[1]
    ver = bump(cur, kind)
    build = stamp(ver)
    entry = {'version': ver, 'date': datetime.date.today().isoformat(), 'build': build, 'summary': summary}
    if backend: entry['backend'] = backend
    rel.insert(0, entry)
    json.dump(rel, open(P('releases.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    changelog(rel)
    print(f'v{cur} → v{ver}（build {build}）：{summary}')
    if dry: return
    msg = f'v{ver}：{summary}' + ('\n\n' + '\n'.join(trailers) if trailers else '')
    sh('git', 'add', '-A')
    sh('git', 'commit', '-q', '-m', msg)
    sh('git', 'tag', '-a', f'v{ver}', '-m', f'v{ver}：{summary}')
    sh('git', 'push', '-q', 'origin', 'HEAD:main')
    print('已推上 GitHub：', f'v{ver}')

if __name__ == '__main__':
    main()
