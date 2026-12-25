#!/usr/bin/env python3
"""규칙 저장소에서 끊긴 링크와 읽히지 않는 파일을 찾는다.

    python3 check_links.py <규칙 저장소> [--entry <진입 파일>] [--max-lines 20]

규칙 색인(rules/index.md)에서 링크를 따라가 닿지 않는 Markdown 파일을 알린다.
규칙이 맞는지, 에이전트가 규칙을 지키는지는 보지 않는다. 색인이 영어이면 영어로 알린다.
찾은 것이 있으면 종료 코드가 1이다.
"""
import argparse
import pathlib
import re
import sys

LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)#\s]+)")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=pathlib.Path)
    parser.add_argument("--entry", type=pathlib.Path, help="길이를 볼 진입 파일")
    parser.add_argument("--max-lines", type=int, default=20)
    args = parser.parse_args()

    root = args.folder.resolve()
    start = root / "rules" / "index.md"
    if not start.exists():
        raise SystemExit(f"규칙 색인이 없다: {start}")
    files = {p.resolve() for p in root.rglob("*.md") if ".git" not in p.parts}
    entry = (args.entry or root / "entry.md").resolve()
    english = not re.search("[가-힣]", start.read_text(encoding="utf-8"))
    say = lambda ko, en: en if english else ko

    problems, links = [], {}
    for path in sorted(files):
        links[path] = set()
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            goal = (path.parent / target).resolve()
            links[path].add(goal)
            if not goal.exists():
                problems.append(f"{say('끊긴 링크', 'broken link')}: {path.relative_to(root)} -> {target}")

    reached, waiting = set(), [start]
    while waiting:
        path = waiting.pop()
        if path not in reached:
            reached.add(path)
            waiting += [goal for goal in links.get(path, ()) if goal in files]
    for path in sorted(files - reached - {entry}):
        unread = say("색인에서 닿지 않는 파일", "not reachable from the index")
        problems.append(f"{unread}: {path.relative_to(root)}")

    if entry.exists():
        lines = len(entry.read_text(encoding="utf-8").splitlines())
        if lines > args.max_lines:
            problems.append(
                say(f"긴 진입 파일: {lines}줄, 상한 {args.max_lines}줄",
                    f"long entry file: {lines} lines, limit {args.max_lines}"))

    total = sum(len(goals) for goals in links.values())
    print(say(f"Markdown 파일 {len(files)}개, 링크 {total}개를 보았다",
              f"checked {len(files)} Markdown files and {total} links"))
    print("\n".join(problems) or say("끊긴 링크와 닿지 않는 파일이 없다", "no broken links or unreachable files"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
