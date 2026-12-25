#!/usr/bin/env python3
"""라이브러리마다 서열 수와 microglia 염증 반응 점수를 센다. 제외는 하지 않는다."""
import argparse
import math
import pathlib

from pairs import read_tsv, write_tsv


def reactivity_score(ir_counts, total_reads):
    """염증 반응 유전자군(IR)의 평균 log2(CPM + 1)을 구한다."""
    values = [math.log2(c / total_reads * 1_000_000 + 1.0) for c in ir_counts]
    return sum(values) / len(values)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=pathlib.Path, required=True)
    parser.add_argument("--results", type=pathlib.Path, required=True)
    args = parser.parse_args()

    libraries = read_tsv(args.input / "libraries.tsv")
    counts = read_tsv(args.input / "counts.tsv")
    names = {row["library"] for row in libraries}
    if names != set(counts[0]) - {"gene"}:
        raise SystemExit("두 입력 파일의 라이브러리 이름이 다르다")

    args.results.mkdir(parents=True, exist_ok=True)
    rows = []
    for row in libraries:
        lib = row["library"]
        total = sum(int(gene[lib]) for gene in counts)
        ir_counts = [int(gene[lib]) for gene in counts if gene["gene"].startswith("IR")]
        rows.append(
            {**row, "reads": total, "score": f"{reactivity_score(ir_counts, total):.4f}"}
        )
    write_tsv(args.results / "score.tsv", rows)
    print(f"라이브러리 {len(rows)}개, 마우스 {len({r['mouse'] for r in rows})}마리")


if __name__ == "__main__":
    main()
