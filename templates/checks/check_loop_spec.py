#!/usr/bin/env python3
"""루프 문서와 기계가 읽는 명세가 어긋난 곳을 찾는다.

    python3 check_loop_spec.py <루프 폴더>

폴더의 JSON 명세마다 document에 적힌 Markdown 루프를 열어 시작하는 사건, 끝난 상태,
단계의 수와 순서, 승인을 견주고 루프 선택 표에 그 루프가 있는지 본다. 한국어와 영어
견본을 모두 읽는다. 명세대로 실행했는지는 보지 않는다. 찾은 것이 있으면 종료 코드가 1이다.
"""
import argparse
import json
import pathlib
import re
import sys

KO = {"start": "시작하는 사건", "done": "끝난 상태", "order": "순서", "step": "단계", "approval": "승인"}
EN = {"start": "Starts when", "done": "Done when", "order": "Order", "step": "Step", "approval": "Approval"}


def field(text, name):
    found = re.search(rf"^- {name}:[ \t]*(.*)$", text, flags=re.M)
    return found[1].strip() if found else ""


def step_table(text, words):
    """첫 칸의 제목이 단계인 표를 (이름, 승인)의 목록으로 읽는다."""
    head, steps = None, []
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            if head:
                break
        elif head:
            if not set(cells[0]) <= {"-", ":"}:
                row = dict(zip(head, cells))
                name = re.sub(r"^\d+\.\s*", "", row[words["step"]])
                steps.append((name, row.get(words["approval"], "")))
        elif cells[0] == words["step"]:
            head = cells
    return steps


def check(path, index):
    spec = json.loads(path.read_text(encoding="utf-8"))
    document = path.parent / spec.get("document", "")
    if not document.is_file():
        return [f"문서가 없다 / no such document: {spec.get('document')}"]
    text = document.read_text(encoding="utf-8")
    words = EN if re.search(rf"^- {EN['start']}:", text, flags=re.M) else KO
    say = (lambda ko, en: en) if words is EN else (lambda ko, en: ko)
    problems = []

    for key, name in (("starts_when", "start"), ("done_when", "done")):
        if spec.get(key) != field(text, words[name]):
            problems.append(say(f"{words[name]}이 다르다", f"'{words[name]}' differs"))

    wanted = [(step.get("name"), step.get("approval")) for step in spec.get("steps", [])]
    written = step_table(text, words)
    if len(wanted) != len(written):
        problems.append(
            say(f"단계의 수가 다르다: 명세 {len(wanted)}, 문서 {len(written)}",
                f"number of steps differs: spec {len(wanted)}, document {len(written)}"))
    for number, (one, other) in enumerate(zip(wanted, written), 1):
        if one[0] != other[0]:
            problems.append(
                say(f"{number}단계의 이름이 다르다: 명세 {one[0]}, 문서 {other[0]}",
                    f"step {number} has another name: spec {one[0]}, document {other[0]}"))
        if one[1] != other[1]:
            problems.append(
                say(f"{number}단계의 승인이 다르다: 명세 {one[1]}, 문서 {other[1]}",
                    f"step {number} has another approval: spec {one[1]}, document {other[1]}"))
    order = [name.strip() for name in field(text, words["order"]).split("→")]
    if order != [name for name, _ in written]:
        problems.append(say("문서의 순서 줄과 단계 표가 다르다", "the Order line and the step table differ"))
    if f"]({document.name})" not in index:
        problems.append(say("루프 선택 표에 이 루프가 없다", "the loop is not in the selection table"))
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=pathlib.Path)
    folder = parser.parse_args().folder
    table = folder / "index.md"
    index = table.read_text(encoding="utf-8") if table.exists() else ""

    specs, failed = sorted(folder.glob("*.json")), False
    for path in specs:
        problems = check(path, index)
        print(f"{path.name}: {'OK' if not problems else len(problems)}")
        print("".join(f"  {problem}\n" for problem in problems), end="")
        failed = failed or bool(problems)
    if not specs:
        print("명세가 없다 / no spec files")
    return 1 if failed or not specs else 0


if __name__ == "__main__":
    sys.exit(main())
