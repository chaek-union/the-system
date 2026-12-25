#!/usr/bin/env python3
"""가상의 신경면역학 연구실이 서열 분석실에서 받은 회복기(7일차) 자료를 지어낸다.

한배새끼 쌍 6개에서 LPS 투여 7일 뒤(회복기)에 얻은 해마 microglia 라이브러리
12개다. 루프를 시험하려고 문제 두 개를 일부러 넣는다. 파일 하나는 뒤가 잘렸고
라이브러리 하나는 이름이 다르다.
"""
import hashlib
import pathlib
import random

SHARED = pathlib.Path(__file__).resolve().parent.parent / "examples/neuroimmune-lab/shared"
INCOMING = SHARED / "incoming/2026-11-16"
INPUT = SHARED / "projects/recovery-lps/input"
CUT = "B03-R-2"
RENAMED = {"B05-R-2": "B05-R-3"}
rng = random.Random(20261116)


def fastq(name, reads=24, length=60):
    lines = []
    for number in range(1, reads + 1):
        bases = "".join(rng.choices("ACGT", k=length))
        lines += [f"@{name}.{number}", bases, "+", "I" * length]
    return "\n".join(lines) + "\n"


def main():
    (INCOMING / "files").mkdir(parents=True, exist_ok=True)
    INPUT.mkdir(parents=True, exist_ok=True)
    sheet = ["library\tmouse\tlitter\ttreatment"]
    manifest = ["library\tfile\tmd5"]
    for litter in range(1, 7):
        for repeat in (1, 2):
            library = f"B{litter:02d}-R-{repeat}"
            sheet.append(f"{library}\tB{litter:02d}-R\tB{litter:02d}\trecovery")
            sent = RENAMED.get(library, library)
            body = fastq(sent)
            md5 = hashlib.md5(body.encode()).hexdigest()
            manifest.append(f"{sent}\t{sent}.fastq\t{md5}")
            if library == CUT:
                body = body[: len(body) * 2 // 3]
            (INCOMING / "files" / f"{sent}.fastq").write_text(body, encoding="utf-8")
    (INCOMING / "manifest.tsv").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    (INPUT / "libraries.tsv").write_text("\n".join(sheet) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
