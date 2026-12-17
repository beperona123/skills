#!/usr/bin/env python3
"""Scan a repository and print what a portfolio README needs to know about it.

Read-only. Standard library only. Output is Markdown (default) or JSON (--json).

    python discover.py [REPO_PATH] [--json]

It reports: engine/stack signals, language breakdown (files + lines), size of the source tree,
documentation and media already in the repo, binary assets that are kept out of git (ignored or LFS),
tools/scripts, git facts, existing README state and the biggest source files (to find the main systems).
It never decides anything: the skill still has to read the code and ask the user.
"""
import collections
import fnmatch
import json
import os
import re
import subprocess
import sys

SKIP_DIRS = {'.git', 'node_modules', '.venv', 'venv', '__pycache__', 'dist', 'build', 'Library', 'Temp', 'Logs',
             'obj', 'bin', '.idea', '.vs', '.lore', 'Intermediate', 'Saved', 'DerivedDataCache', '.next', 'target'}
LANGS = {'.verse': 'Verse', '.cs': 'C#', '.py': 'Python', '.ps1': 'PowerShell', '.psm1': 'PowerShell',
         '.js': 'JavaScript', '.jsx': 'JavaScript', '.ts': 'TypeScript', '.tsx': 'TypeScript', '.java': 'Java',
         '.kt': 'Kotlin', '.cpp': 'C++', '.cc': 'C++', '.c': 'C', '.h': 'C/C++ header', '.hpp': 'C++ header',
         '.rs': 'Rust', '.go': 'Go', '.gd': 'GDScript', '.lua': 'Lua', '.rb': 'Ruby', '.php': 'PHP', '.swift': 'Swift',
         '.dart': 'Dart', '.sh': 'Shell', '.bat': 'Batch', '.html': 'HTML', '.css': 'CSS', '.scss': 'SCSS',
         '.shader': 'Shader', '.hlsl': 'Shader', '.glsl': 'Shader', '.sql': 'SQL'}
BINARY_EXT = {'.uasset', '.umap', '.uexp', '.ubulk', '.fbx', '.blend', '.psd', '.png', '.jpg', '.jpeg', '.wav', '.mp3',
              '.ogg', '.mp4', '.mov', '.unity', '.prefab', '.asset', '.mat', '.anim', '.controller'}
SIGNALS = [  # (file glob at any depth, what it says)
    ('*.uefnproject', 'UEFN project (Unreal Editor for Fortnite)'), ('*.uproject', 'Unreal Engine project'),
    ('ProjectVersion.txt', 'Unity project (ProjectSettings/ProjectVersion.txt)'), ('project.godot', 'Godot project'),
    ('package.json', 'Node.js / web project'), ('pyproject.toml', 'Python project'), ('requirements.txt', 'Python deps'),
    ('Cargo.toml', 'Rust project'), ('go.mod', 'Go module'), ('pom.xml', 'Maven / Java'), ('build.gradle*', 'Gradle'),
    ('*.csproj', '.NET project'), ('*.sln', '.NET solution'), ('Dockerfile', 'Docker'), ('docker-compose*.yml', 'Docker Compose'),
    ('*.uplugin', 'Unreal plugin metadata'), ('.gitattributes', 'git attributes (look for LFS)'),
    ('AGENTS.md', 'agent instructions (read them)'), ('CLAUDE.md', 'agent instructions (read them)'),
]


def run(args, cwd):
    try:
        return subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        return ''


def walk(root):
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            yield os.path.join(base, f)


def count_lines(path):
    try:
        with open(path, 'rb') as fh:
            return sum(1 for _ in fh)
    except OSError:
        return 0


def tracked_files(root):
    out = run(['git', 'ls-files'], root)
    return set(out.split('\n')) if out else None


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    as_json = '--json' in sys.argv
    root = os.path.abspath(args[0] if args else '.')
    tracked = tracked_files(root)
    rel = lambda p: os.path.relpath(p, root).replace('\\', '/')

    langs = collections.defaultdict(lambda: [0, 0])
    biggest, signals, docs, media, binaries = [], [], [], [], collections.Counter()
    for p in walk(root):
        r = rel(p)
        if tracked is not None and r not in tracked:
            ext = os.path.splitext(p)[1].lower()
            if ext in BINARY_EXT:
                binaries[ext] += 1          # present on disk but not versioned
            continue
        ext = os.path.splitext(p)[1].lower()
        name = os.path.basename(p)
        for glob, what in SIGNALS:
            if fnmatch.fnmatch(name, glob):
                signals.append((r, what))
        if ext in LANGS:
            n = count_lines(p)
            langs[LANGS[ext]][0] += 1
            langs[LANGS[ext]][1] += n
            biggest.append((n, r))
        elif ext in ('.md', '.rst', '.txt') and name.upper() not in ('LICENSE.TXT',):
            docs.append(r)
        elif ext in ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.mp4', '.svg'):
            media.append((r, os.path.getsize(p)))

    gitignore = ''
    gi = os.path.join(root, '.gitignore')
    if os.path.exists(gi):
        gitignore = open(gi, encoding='utf-8', errors='replace').read()
    ignored_binaries = sorted({e for e in BINARY_EXT if re.search(r'^\*?\\?' + re.escape(e) + r'\s*$', gitignore, re.M)})
    lfs = []
    ga = os.path.join(root, '.gitattributes')
    if os.path.exists(ga):
        lfs = [l.split()[0] for l in open(ga, encoding='utf-8', errors='replace') if 'filter=lfs' in l][:12]

    readmes = [rel(p) for p in walk(root) if os.path.basename(p).lower().startswith('readme')
               and (tracked is None or rel(p) in tracked)]
    top = sorted(e for e in os.listdir(root) if e not in SKIP_DIRS and not e.startswith('.git'))
    tools = [r for r in (rel(p) for p in walk(root)) if re.search(r'(^|/)(tools?|scripts?)/', r)
             and (tracked is None or r in tracked)][:25]

    info = {
        'repo': root,
        'name': os.path.basename(root),
        'remote': run(['git', 'remote', 'get-url', 'origin'], root),
        'branch': run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], root),
        'commits': run(['git', 'rev-list', '--count', 'HEAD'], root),
        'first_commit': run(['git', 'log', '--reverse', '--format=%ad', '--date=short', '-1'], root),
        'last_commit': run(['git', 'log', '-1', '--format=%ad', '--date=short'], root),
        'tracked_files': len(tracked) if tracked else None,
        'signals': sorted(set(signals)),
        'languages': {k: {'files': v[0], 'lines': v[1]} for k, v in sorted(langs.items(), key=lambda kv: -kv[1][1])},
        'biggest_source_files': [{'lines': n, 'path': r} for n, r in sorted(biggest, reverse=True)[:12]],
        'docs': sorted(docs)[:60], 'docs_total': len(docs),
        'media_in_repo': [{'path': r, 'kb': s // 1024} for r, s in sorted(media)[:30]],
        'untracked_binary_files_on_disk': dict(binaries),
        'binary_extensions_in_gitignore': ignored_binaries,
        'lfs_patterns': lfs,
        'existing_readmes': readmes,
        'license_file': [e for e in top if e.lower().startswith('license')],
        'top_level': top,
        'tools_and_scripts': tools,
    }
    if as_json:
        print(json.dumps(info, indent=2, ensure_ascii=False))
        return
    L = [f"# Discovery: {info['name']}", '',
         f"- remote: `{info['remote'] or 'none'}` · branch `{info['branch']}` · {info['commits']} commits "
         f"({info['first_commit']} → {info['last_commit']}) · {info['tracked_files']} tracked files",
         f"- existing READMEs: {', '.join(readmes) or 'none'} · license file: {', '.join(info['license_file']) or 'none'}", '',
         '## Stack signals']
    L += [f'- `{p}`: {w}' for p, w in info['signals']] or ['- none detected']
    L += ['', '## Languages (tracked files only)', '| Language | Files | Lines |', '|---|---:|---:|']
    L += [f'| {k} | {v["files"]} | {v["lines"]} |' for k, v in info['languages'].items()]
    L += ['', '## Biggest source files (likely main systems: read these first)']
    L += [f'- {b["lines"]:>5}  `{b["path"]}`' for b in info['biggest_source_files']]
    L += ['', f'## Docs in repo ({info["docs_total"]} markdown/text files; first 15)']
    L += [f'- `{d}`' for d in info['docs'][:15]]
    L += ['', '## Binary assets kept out of git (explain this in the README if relevant)',
          f'- ignored extensions: {", ".join(info["binary_extensions_in_gitignore"]) or "none"}',
          f'- present on disk but untracked: {info["untracked_binary_files_on_disk"] or "none"}',
          f'- Git LFS patterns: {", ".join(info["lfs_patterns"]) or "none"}', '',
          '## Media already in the repo']
    L += [f'- `{m["path"]}` ({m["kb"]} KB)' for m in info['media_in_repo']] or ['- none']
    L += ['', '## Top level'] + [f'- `{t}`' for t in info['top_level']]
    L += ['', '## Tools / scripts'] + ([f'- `{t}`' for t in info['tools_and_scripts']] or ['- none'])
    print('\n'.join(L))


if __name__ == '__main__':
    main()
