#!/usr/bin/env python3
"""연구 설계도에서 빠진 근거와 끊긴 연결을 찾는다.

    python3 check_blueprint.py <설계도 폴더> [--data <공유 폴더의 연구 폴더>]

스크립트는 저장소의 analysis/에, 결과 파일은 연구 폴더의 results/에 있다고 본다.
근거가 적혀 있는지만 본다. 그 근거가 주장을 뒷받침하는지는 사람이 판단한다.
한국어와 영어 견본을 모두 읽고 색인의 언어로 알린다.
찾은 것이 있으면 종료 코드가 1이다. Python 3의 표준 라이브러리만 쓴다.
"""
import argparse
import pathlib
import re
import subprocess
import sys

# 영어 견본의 말. 왼쪽은 이 스크립트가 쓰는 한국어 견본의 말이다.
ENGLISH = {
    "섹션 순서": "Section order", "자료 코드": "Result codes", "문헌": "References",
    "받는 질문": "Question received", "넘기는 질문": "Question passed on",
    "답하는 섹션": "Answered in", "토의": "Discussion",
    "스크립트": "Script", "결과 파일": "Result file", "커밋": "Commit", "값의 근거": "Values from",
    "상태": "Status", "분석 근거": "Analysis evidence", "문헌 근거": "Literature evidence",
    "패널": "Panels", "설계": "planned", "대기": "waiting", "작성": "drafted", "확정": "confirmed",
}
CODE = re.compile(r"\[([AL]\d+)\]")
LINK = re.compile(r"\]\((?!https?:|mailto:)([^)#\s]+)")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def table(text, heading):
    """제목 아래의 첫 표를 {첫 칸: {열 이름: 값}}으로 읽는다."""
    part = re.split(rf"^## {re.escape(heading)}\s*$", text, flags=re.M)
    if len(part) < 2:
        return {}
    return first_table(re.split(r"^## ", part[1], flags=re.M)[0])


def first_table(text):
    rows = []
    for line in text.splitlines():
        if line.startswith("|"):
            rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
        elif rows:
            break
    if len(rows) < 3:
        return {}
    return {row[0]: dict(zip(rows[0], row)) for row in rows[2:]}


def field(block, name):
    found = re.search(rf"^- {name}:[ \t]*(.*)$", block, flags=re.M)
    return found[1].strip() if found else ""


def sentences(block):
    text = " ".join(line[1:].strip() for line in block.splitlines() if line.startswith(">"))
    text = re.sub(r"\b(Fig|Figs|vs|et al)\. ", r"\1 ", text)
    return [part for part in re.split(r"(?<=[.?!])\s+", text) if part]


def has_number(sentence):
    """코드, 그림 번호와 B07, IL-6 같은 이름을 뺀 뒤에도 숫자가 남는지 본다."""
    rest = CODE.sub("", sentence)
    rest = re.sub(r"\bFig \w+", "", rest)
    rest = re.sub(r"[A-Za-z]+-?\d+\w*", "", rest)
    return bool(re.search(r"\d", rest))


def committed(folder, commit, script):
    """그 커밋에 그 스크립트가 있는지 본다."""
    top = folder.resolve().parent
    result = subprocess.run(
        ["git", "-C", str(top), "cat-file", "-e", f"{commit}:./analysis/{script}"], capture_output=True
    )
    return result.returncode == 0


def check(folder, data):
    problems = []
    index = (folder / "index.md").read_text(encoding="utf-8")
    english = bool(re.search(rf"^## {ENGLISH['섹션 순서']}\s*$", index, flags=re.M))
    say = lambda ko, en: en if english else ko
    word = lambda name: ENGLISH[name] if english else name
    _, waiting, drafted, confirmed = states = [word(s) for s in ("설계", "대기", "작성", "확정")]
    sections = table(index, word("섹션 순서"))
    results = table(index, word("자료 코드"))
    papers = table(index, word("문헌"))
    known = set(results) | set(papers)

    for page in sorted(folder.rglob("*.md")):
        for target in LINK.findall(page.read_text(encoding="utf-8")):
            if not (page.parent / target).exists():
                problems.append(f"{say('끊긴 링크', 'broken link')}: {page.relative_to(folder)} -> {target}")

    for name, row in sections.items():
        for column in (word("받는 질문"), word("넘기는 질문")):
            if not row.get(column):
                problems.append(say(f"빈 질문: {name}의 {column}", f"blank question: {name}, {column}"))
        if row.get(word("답하는 섹션")) not in set(sections) | {word("토의")}:
            problems.append(
                say(f"답이 없는 질문: {name}의 넘기는 질문에 답하는 섹션이 없다",
                    f"unanswered question: no section answers the question {name} passes on"))

    panels = {}
    for page in sorted((folder / "figures").glob("*.md")):
        for name, row in first_table(page.read_text(encoding="utf-8")).items():
            panels[name] = CODE.findall(row.get(word("값의 근거"), ""))
            if not panels[name]:
                problems.append(say(f"근거 없는 패널: {name}", f"panel without a result code: {name}"))

    count = dict.fromkeys(states, 0)
    used, shown = set(), set()
    for page in sorted((folder / "sections").glob("*.md")):
        for block in re.split(r"^## ", page.read_text(encoding="utf-8"), flags=re.M)[1:]:
            name = block.split()[0]
            state = field(block, word("상태"))
            value = state.split(" ")[0] if state else ""
            basis = CODE.findall(field(block, word("분석 근거")) + field(block, word("문헌 근거")))
            shown |= set(re.findall(r"\[(\d+[a-z])\]", field(block, word("패널"))))
            if value not in states:
                problems.append(
                    say(f"정해지지 않은 상태: {name}: {state or '빈칸'}", f"unknown status: {name}: {state or 'blank'}"))
                continue
            count[value] += 1
            if value == confirmed and not re.search(r"\(\S.* " + DATE.pattern + r"\)", state):
                problems.append(
                    say(f"확정한 사람이나 날짜가 없음: {name}", f"confirmed without a person or date: {name}"))
            if value == waiting and not (re.search(r"A\d+", state) and DATE.search(state)):
                problems.append(
                    say(f"기다리는 자료나 날짜가 없음: {name}", f"waiting without a result code or date: {name}"))
            if value in (drafted, confirmed):
                used |= set(basis)
                if not sentences(block):
                    problems.append(say(f"원고 문장이 없음: {name}", f"no manuscript text: {name}"))
                for number, sentence in enumerate(sentences(block), 1):
                    codes = CODE.findall(sentence)
                    if has_number(sentence) and not codes:
                        problems.append(
                            say(f"근거 없는 숫자: {name}의 {number}번째 문장: {sentence[:40]}",
                                f"number without a code: {name}, sentence {number}: {sentence[:60]}"))
                    for code in sorted(set(codes) - set(basis)):
                        problems.append(
                            say(f"문단에 적지 않은 근거: {name}의 {number}번째 문장의 {code}",
                                f"code not listed for the paragraph: {name}, sentence {number}, {code}"))
            for code in basis:
                if code not in known:
                    problems.append(say(f"정의되지 않은 코드: {name}의 {code}", f"undefined code: {name}, {code}"))

    for name in sorted(set(panels) - shown):
        problems.append(say(f"설명하지 않은 패널: {name}", f"panel no paragraph describes: {name}"))
    for name in sorted(shown - set(panels)):
        problems.append(say(f"정의되지 않은 패널: {name}", f"undefined panel: {name}"))
    for codes in panels.values():
        used |= set(codes)

    script, output, commit = word("스크립트"), word("결과 파일"), word("커밋")
    for code in sorted(used & set(results)):
        row = {column: value.strip("`") for column, value in results[code].items()}
        for column in (script, output, commit):
            if not row.get(column):
                problems.append(say(f"빈칸: {code}의 {column}", f"blank cell: {code}, {column}"))
        if data and row.get(output) and not (data / "results" / row[output]).exists():
            problems.append(say(f"없는 결과 파일: {code}의 {row[output]}", f"missing result file: {code}, {row[output]}"))
        if row.get(commit) and row.get(script):
            if not committed(folder, row[commit], row[script]):
                problems.append(
                    say(f"커밋에 없는 스크립트: {code}의 {row[script]} ({row[commit]})",
                        f"script not in that commit: {code}, {row[script]} ({row[commit]})"))
    return count, problems, say


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=pathlib.Path, help="index.md가 있는 설계도 폴더")
    parser.add_argument("--data", type=pathlib.Path, help="결과 파일이 있는 연구 폴더")
    args = parser.parse_args()
    count, problems, say = check(args.folder, args.data)
    total = ", ".join(f"{state} {number}{say('개', '')}" for state, number in count.items())
    print(f"{say('문단', 'paragraphs')}: {total}")
    print("\n".join(problems) or say("빠진 근거와 끊긴 연결이 없다", "no missing evidence or broken links"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
