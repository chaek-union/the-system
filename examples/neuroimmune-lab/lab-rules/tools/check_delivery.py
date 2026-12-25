#!/usr/bin/env python3
"""받은 서열 자료의 파일 수, 체크섬과 라이브러리 이름을 센다. 파일을 고치지 않는다.

    python3 check_delivery.py <받은 폴더> --sheet <우리 라이브러리 표>
"""
import argparse
import csv
import hashlib
import pathlib
import sys


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=pathlib.Path)
    parser.add_argument("--sheet", type=pathlib.Path, required=True)
    args = parser.parse_args()

    manifest = read_tsv(args.folder / "manifest.tsv")
    ours = {row["library"] for row in read_tsv(args.sheet)}
    sent = {row["library"] for row in manifest}
    listed = {row["file"] for row in manifest}
    present = {path.name for path in (args.folder / "files").iterdir() if path.is_file()}

    problems = [f"목록에 있으나 없는 파일: {name}" for name in sorted(listed - present)]
    problems += [f"목록에 없는 파일: {name}" for name in sorted(present - listed)]
    good = 0
    for row in manifest:
        path = args.folder / "files" / row["file"]
        if path.exists():
            if hashlib.md5(path.read_bytes()).hexdigest() == row["md5"]:
                good += 1
            else:
                problems.append(f"체크섬이 다른 파일: {row['file']}")
    problems += [f"우리 표에 없는 이름: {name}" for name in sorted(sent - ours)]
    problems += [f"받지 못한 라이브러리: {name}" for name in sorted(ours - sent)]

    print(f"파일 {len(listed & present)}/{len(manifest)}")
    print(f"체크섬 {good}/{len(manifest)}")
    print(f"라이브러리 이름 {len(ours & sent)}/{len(ours)}")
    print("\n".join(problems) if problems else "문제를 찾지 못했다")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
