#!/usr/bin/env python3
"""같은 배의 LPS 마우스와 식염수 마우스를 비교한다. p값은 부호 뒤집기 모든 경우다."""
import argparse
import itertools
import pathlib

from pairs import litter_pairs, read_tsv, write_tsv


def sign_flip_p(diffs):
    observed = abs(sum(diffs))
    flips = itertools.product((1, -1), repeat=len(diffs))
    hits = sum(abs(sum(s * d for s, d in zip(f, diffs))) >= observed - 1e-12 for f in flips)
    return hits / 2 ** len(diffs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=pathlib.Path, required=True)
    parser.add_argument("--min-reads", type=int, nargs="+", default=[10000, 5000, 20000])
    args = parser.parse_args()

    scores = read_tsv(args.results / "score.tsv")
    rows = []
    for cutoff in args.min_reads:
        pairs, counts = litter_pairs(scores, cutoff)
        diffs = [pair["diff"] for pair in pairs]
        rows.append(
            {
                "min_reads": cutoff,
                **counts,
                "mean_diff": f"{sum(diffs) / len(diffs):.2f}",
                "min_diff": f"{min(diffs):.2f}",
                "max_diff": f"{max(diffs):.2f}",
                "n_higher_in_lps": sum(d > 0 for d in diffs),
                "p": f"{sign_flip_p(diffs):.4f}",
            }
        )
        print(rows[-1])
    write_tsv(args.results / "challenge.tsv", rows)


if __name__ == "__main__":
    main()
