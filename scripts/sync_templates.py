#!/usr/bin/env python3
"""본문에 보인 견본과 예를 원본 파일과 같게 맞춘다.

본문의 `<!-- file: 경로 -->`와 `<!-- /file -->` 사이를 그 파일의 내용으로 바꾼다.
경로는 책 폴더에서 시작한다. Markdown 파일은 인용 블록 안에 표와 목록으로 보이고
다른 파일은 코드 블록으로 보인다. chaek의 PDF는 코드 블록의 긴 줄을 자르므로
본문의 코드 블록에 88칸보다 긴 줄이 있으면 알린다.

`--check`는 고치지 않고 다른 곳만 알린다. 다른 곳이나 긴 줄이 있으면 종료 코드가 1이다.
"""
import pathlib
import posixpath
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = re.compile(r"<!-- file: (\S+) -->\n(.*?)<!-- /file -->", re.S)
FENCE = re.compile(r"^```.*?^```", re.S | re.M)
LINK = re.compile(r"(\]\()(?!https?:|#|mailto:)([^)\s]+)(\))")
LANGUAGE = {".py": "python", ".sh": "bash", ".yaml": "yaml", ".json": "json"}
MAX_WIDTH = 88


def width(line):
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in line)


def shown(path, chapter):
    source = (ROOT / path).read_text(encoding="utf-8").strip("\n")
    suffix = pathlib.PurePosixPath(path).suffix
    if suffix != ".md":
        return f"\n```{LANGUAGE.get(suffix, 'text')}\n{source}\n```\n\n"
    if "```" in source:
        raise SystemExit(f"{path}: 코드 블록이 든 Markdown 파일은 본문에 넣을 수 없다")
    folder = posixpath.dirname(path)

    def relink(match):
        target = posixpath.normpath(posixpath.join(folder, match[2]))
        return match[1] + posixpath.relpath(target, chapter.parent.name) + match[3]

    source = LINK.sub(relink, source)
    # 제목은 목차에 들어가지 않는 단계로 낮춘다
    source = re.sub(r"^#+ ", "#### ", source, flags=re.M)
    return "\n" + "\n".join(f"> {line}".rstrip() for line in source.split("\n")) + "\n\n"


def main():
    check = "--check" in sys.argv[1:]
    blocks, stale, wide = 0, [], []
    pages = [page for folder in ("chapters", "appendix") for page in sorted((ROOT / folder).glob("*.md"))]
    for chapter in pages:
        text = chapter.read_text(encoding="utf-8")

        def fill(match):
            nonlocal blocks
            blocks += 1
            new = f"<!-- file: {match[1]} -->\n{shown(match[1], chapter)}<!-- /file -->"
            if new != match[0]:
                stale.append(f"{chapter.name}: {match[1]}")
            return new

        new = MARK.sub(fill, text)
        if text.count("<!-- file:") != len(MARK.findall(text)):
            raise SystemExit(f"{chapter.name}: 끝 표시가 없는 file 표시가 있다")
        for fence in FENCE.findall(new):
            for line in fence.split("\n"):
                if width(line) > MAX_WIDTH:
                    wide.append(f"{chapter.name}: {width(line)}칸 {line[:40]}")
        if new != text and not check:
            chapter.write_text(new, encoding="utf-8")
    print(f"원본을 보인 자리 {blocks}곳, 원본과 다른 자리 {len(stale)}곳" + ("" if check else "을 맞췄다"))
    print("\n".join(stale + [f"긴 줄 {w}" for w in wide]))
    return 1 if (check and stale) or wide else 0


if __name__ == "__main__":
    sys.exit(main())
