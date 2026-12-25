#!/usr/bin/env python3
"""한배새끼 쌍마다 혈청 IL-6 차이와 염증 반응 점수 차이가 함께 커지는지 본다."""
import argparse
import math
import pathlib
import random

from pairs import litter_pairs, read_tsv, write_tsv


def pearson(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=pathlib.Path, required=True)
    parser.add_argument("--min-reads", type=int, nargs="+", default=[10000, 5000, 20000])
    parser.add_argument("--permutations", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    scores = read_tsv(args.results / "score.tsv")
    rows = []
    for cutoff in args.min_reads:
        rng = random.Random(args.seed)
        pairs, counts = litter_pairs(scores, cutoff)
        x = [pair["il6_diff"] for pair in pairs]
        y = [pair["diff"] for pair in pairs]
        r = pearson(x, y)
        shuffled = y[:]
        hits = 0
        for _ in range(args.permutations):
            rng.shuffle(shuffled)
            hits += abs(pearson(x, shuffled)) >= abs(r) - 1e-12
        rows.append(
            {
                "min_reads": cutoff,
                "n_litters": counts["n_litters"],
                "r": f"{r:.2f}",
                "p": f"{(hits + 1) / (args.permutations + 1):.4f}",
                "permutations": args.permutations,
                "seed": args.seed,
            }
        )
        print(rows[-1])
    write_tsv(args.results / "cytokine.tsv", rows)


if __name__ == "__main__":
    main()
