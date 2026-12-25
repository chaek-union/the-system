#!/usr/bin/env python3
"""연구과제 폴더에서 근거 없는 상태, 빈 근거와 지난 마감을 찾는다.

    python3 check_grants.py <과제 폴더들이 있는 폴더> [--today 2026-11-20]

과제마다 grant.json, sources.md, evidence.md와 call.md를 읽는다. 뒤의 두 파일은
없어도 된다. 한국어와 영어 견본을 모두 읽고 sources.md의 언어로 알린다.
근거의 내용이 맞는지는 보지 않는다. 오류가 있으면 종료 코드가 1이다.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

KO = {
    "states": ["기획 중", "신청 중", "제출 후 보관", "수행 중", "수행 종료"],
    "done": ["완료", "일부", "시작 전"],
    "none": "근거 없음",
    "heads": {"sources": "코드", "evidence": "목표", "call": "요구 사항"},
}
EN = {
    "states": ["planning", "applying", "submitted", "active", "closed"],
    "done": ["done", "partial", "not started"],
    "none": "no evidence",
    "heads": {"sources": "Code", "evidence": "Goal", "call": "Requirement"},
}
LINK = re.compile(r"\]\((?!https?:|#)([^)#\s]+)")


def rows(path, first):
    """첫 칸의 제목이 first로 시작하는 표의 행을 돌려준다."""
    found, inside = [], False
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif inside:
            if not set(cells[0]) <= {"-", ":"}:
                found.append(cells)
        elif cells[0].startswith(first):
            inside = True
    return found


def check(folder, today):
    grant = json.loads((folder / "grant.json").read_text(encoding="utf-8"))
    errors, notes = [], []

    record = folder / "sources.md"
    header = record.read_text(encoding="utf-8") if record.exists() else ""
    words = EN if re.search(rf"^\| {EN['heads']['sources']} \|", header, flags=re.M) else KO
    say = (lambda ko, en: en) if words is EN else (lambda ko, en: ko)
    heads, none = words["heads"], words["none"]
    searched = re.compile(rf"{none} ?\(.+\)")

    status, basis = grant.get("status"), grant.get("status_basis")
    events = {row[0] for row in rows(record, heads["sources"]) if row[1]}
    if status not in words["states"]:
        errors.append(say(f"정하지 않은 상태: {status}", f"unknown status: {status}"))
    if status in words["states"][2:] and basis not in events:
        errors.append(
            say(f"상태 `{status}`의 근거가 sources.md의 사건에 없다: {basis}",
                f"no event in sources.md supports status `{status}`: {basis}"))

    ahead = []
    for item in grant.get("deadlines", []):
        if not item.get("date") or not item.get("basis"):
            name = item.get("name")
            errors.append(say(f"날짜나 근거가 없는 마감: {name}", f"deadline without date or basis: {name}"))
        elif not item.get("submitted"):
            ahead.append((item["date"], item["name"]))
    late = [pair for pair in sorted(ahead) if pair[0] < today]
    passed = say("경고: 마감이 지났고 제출 기록이 없다", "warning: past deadline, no submission recorded")
    notes += [f"{passed}: {n} {d}" for d, n in late]
    coming = [pair for pair in sorted(ahead) if pair[0] >= today]
    following = f"{coming[0][1]} {coming[0][0]}" if coming else say("없음", "none")
    notes.append(f"{say('다음 마감', 'next deadline')}: {following}")

    for goal, _, proof, state, *_ in rows(folder / "evidence.md", heads["evidence"]):
        if not proof or (proof.startswith(none) and not searched.match(proof)):
            errors.append(
                say(f"근거 칸이 비었거나 찾아본 곳이 없다: {goal}",
                    f"evidence is blank or does not say where you searched: {goal}"))
        elif searched.match(proof):
            notes.append(say(f"근거 없는 목표: {goal}", f"goal without evidence: {goal}"))
            if state == words["done"][0]:
                errors.append(say(f"근거 없이 완료로 적었다: {goal}", f"marked done without evidence: {goal}"))
        if state not in words["done"]:
            errors.append(say(f"정하지 않은 달성 값: {goal} {state}", f"unknown progress value: {goal} {state}"))
        for target in LINK.findall(proof):
            if not (folder / target).exists():
                errors.append(say(f"근거 파일이 없다: {goal} {target}", f"missing evidence file: {goal} {target}"))
    for need, section, *_ in rows(folder / "call.md", heads["call"]):
        if not section:
            errors.append(say(f"답할 절이 없는 요구 사항: {need}", f"requirement without a section: {need}"))
    return grant.get("id"), status, errors, notes, say


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=pathlib.Path)
    parser.add_argument("--today", default=datetime.date.today().isoformat())
    args = parser.parse_args()

    configs = sorted(args.folder.glob("*/grant.json"))
    failed = False
    say = lambda ko, en: ko
    for config in configs:
        name, status, errors, notes, say = check(config.parent, args.today)
        print(f"{name}: {status}")
        print("".join(f"  {note}\n" for note in notes), end="")
        print("".join(f"  {say('오류', 'error')}: {error}\n" for error in errors), end="")
        failed = failed or bool(errors)
    print(say(f"과제 {len(configs)}개를 보았다", f"checked {len(configs)} grant(s)"))
    return 1 if failed or not configs else 0


if __name__ == "__main__":
    sys.exit(main())
