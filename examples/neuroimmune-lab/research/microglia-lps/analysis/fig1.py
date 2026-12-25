#!/usr/bin/env python3
"""Fig. 1을 그리고 그림에 쓴 값을 표로 함께 저장한다."""
import argparse
import pathlib

from pairs import litter_pairs, read_tsv, write_tsv

BLUE, ORANGE, INK, GRAY = "#2b6ca3", "#c8661e", "#222222", "#9a9a9a"


def text(x, y, body, size=13, anchor="middle", extra=""):
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" '
        f'text-anchor="{anchor}" fill="{INK}" {extra}>{body}</text>'
    )


def line(x1, y1, x2, y2, color=INK, width=1.0):
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{width}"/>'
    )


def dot(x, y, color):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>'


def scale(low, high, start, end):
    return lambda value: start + (value - low) / (high - low) * (end - start)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=pathlib.Path, required=True)
    parser.add_argument("--figures", type=pathlib.Path, required=True)
    parser.add_argument("--min-reads", type=int, default=10000)
    args = parser.parse_args()

    pairs, _ = litter_pairs(read_tsv(args.results / "score.tsv"), args.min_reads)
    args.figures.mkdir(parents=True, exist_ok=True)
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 350" '
        'font-family="Pretendard, Helvetica, Arial, sans-serif">',
        '<rect width="740" height="350" fill="white"/>',
    ]

    # a: 한배새끼 쌍마다 식염수와 LPS를 잇는다
    y = scale(12.0, 14.5, 286, 42)
    out += [
        text(14, 26, "a", 18, "start", 'font-weight="bold"'),
        line(76, 286, 316, 286),
        line(76, 286, 76, 42),
    ]
    for tick in (12.0, 12.5, 13.0, 13.5, 14.0, 14.5):
        out += [line(71, y(tick), 76, y(tick)), text(66, y(tick) + 4, f"{tick:.1f}", 12, "end")]
    for pair in pairs:
        out.append(line(134, y(pair["saline"]), 258, y(pair["lps"]), GRAY, 1.3))
        out += [dot(134, y(pair["saline"]), BLUE), dot(258, y(pair["lps"]), ORANGE)]
    out += [text(134, 308, "식염수"), text(258, 308, "LPS")]
    out.append(
        text(22, 164, "Microglia 염증 반응 점수", 13, "middle", 'transform="rotate(-90 22 164)"')
    )

    # b: 혈청 IL-6 차이와 염증 반응 점수 차이
    x = scale(0, 150, 446, 706)
    y = scale(0.0, 2.0, 286, 42)
    out += [
        text(380, 26, "b", 18, "start", 'font-weight="bold"'),
        line(446, 286, 706, 286),
        line(446, 286, 446, 42),
    ]
    for tick in (0, 30, 60, 90, 120, 150):
        out += [line(x(tick), 286, x(tick), 291), text(x(tick), 308, tick, 12)]
    for tick in (0.0, 0.5, 1.0, 1.5, 2.0):
        out += [line(441, y(tick), 446, y(tick)), text(436, y(tick) + 4, f"{tick:.1f}", 12, "end")]
    for pair in pairs:
        out.append(dot(x(pair["il6_diff"]), y(pair["diff"]), INK))
    out.append(text(576, 334, "혈청 IL-6 차이 (LPS \u2212 식염수, pg/mL)"))
    out.append(
        text(
            396,
            164,
            "염증 반응 점수 차이 (LPS \u2212 식염수)",
            13,
            "middle",
            'transform="rotate(-90 396 164)"',
        )
    )
    out.append("</svg>")

    (args.figures / "fig1.svg").write_text("\n".join(out) + "\n", encoding="utf-8")
    write_tsv(
        args.figures / "fig1_values.tsv",
        [{k: v if k == "litter" else f"{v:.4f}" for k, v in pair.items()} for pair in pairs],
    )
    print(f"한배새끼 쌍 {len(pairs)}개를 그렸다")


if __name__ == "__main__":
    main()
