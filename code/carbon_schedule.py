"""Compare immediate and carbon-aware batch scheduling on a toy grid profile."""

import argparse
from dataclasses import dataclass
from pathlib import Path

# Teaching assumptions, not measurements from the Sichuan grid or UESTC.
# Each value is the assumed carbon intensity in kg CO2e/kWh for one hour.
CARBON_INTENSITY = {10: 0.50, 11: 0.46, 12: 0.38, 13: 0.30, 14: 0.20, 15: 0.28}
RELEASE_HOUR = min(CARBON_INTENSITY)
LAST_FINISH_HOUR = max(CARBON_INTENSITY) + 1
DEFAULT_OUTPUT = Path(__file__).resolve().parents[1] / "pics"


@dataclass(frozen=True)
class Slot:
    start: int
    finish: int
    emissions: float


def feasible_slots(deadline: int, duration: int, energy: float) -> list[Slot]:
    """Estimate emissions for each contiguous whole-hour window that meets the deadline."""
    energy_per_hour = energy / duration
    return [
        Slot(
            start,
            start + duration,
            energy_per_hour * sum(CARBON_INTENSITY[hour] for hour in range(start, start + duration)),
        )
        for start in range(RELEASE_HOUR, deadline - duration + 1)
    ]


def choose_slots(deadline: int, duration: int, energy: float) -> tuple[Slot, Slot] | None:
    slots = feasible_slots(deadline, duration, energy)
    if not slots:
        return None
    return slots[0], min(slots, key=lambda slot: (slot.emissions, slot.start))


def print_results(deadlines: list[int], duration: int, energy: float) -> None:
    print("CARBON-AWARE SCHEDULING | classroom simulation")
    print(f"Release {RELEASE_HOUR:02d}:00   Duration {duration} h   Energy {energy:g} kWh")
    print("Assumed hourly carbon intensity (not grid measurements).")
    print()
    print(" Deadline   Immediate start    Carbon-aware start   Avoided")
    print(" ----------------------------------------------------------")
    for deadline in deadlines:
        comparison = choose_slots(deadline, duration, energy)
        if comparison is None:
            print(f" {deadline:02d}:00      No feasible schedule")
            continue
        immediate, scheduled = comparison
        print(
            f" {deadline:02d}:00      {immediate.start:02d}:00  {immediate.emissions:5.2f}    "
            f"    {scheduled.start:02d}:00  {scheduled.emissions:5.2f}        "
            f"{immediate.emissions - scheduled.emissions:5.2f}"
        )
    print(" Emissions and avoided amount in kg CO2e.")


def make_charts(deadline: int, duration: int, energy: float, output_dir: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager

    ink, blue, orange, grid = "#20354D", "#164C8C", "#A9502E", "#DDE4EB"
    installed_fonts = {font.name for font in font_manager.fontManager.ttflist}
    chinese_font = next(
        (name for name in ("Microsoft YaHei", "Source Han Sans CN", "Noto Sans CJK SC",
                           "PingFang SC", "SimHei") if name in installed_fonts),
        None,
    )
    immediate_label = "立即执行" if chinese_font else "Immediate"
    scheduled_label = "择时执行" if chinese_font else "Carbon-aware"
    plt.rcParams.update({
        "font.size": 11,
        "font.family": [chinese_font, "DejaVu Sans"] if chinese_font else "DejaVu Sans",
        "text.color": ink,
        "axes.labelcolor": ink,
        "axes.edgecolor": "#A7B4C2",
        "axes.linewidth": 0.65,
        "axes.spines.right": False,
        "axes.spines.top": False,
        "xtick.color": ink,
        "ytick.color": ink,
        "grid.color": grid,
        "grid.linewidth": 0.65,
        "savefig.facecolor": "white",
    })
    output_dir.mkdir(parents=True, exist_ok=True)
    hours = list(CARBON_INTENSITY) + [LAST_FINISH_HOUR]
    intensity = list(CARBON_INTENSITY.values()) + [CARBON_INTENSITY[LAST_FINISH_HOUR - 1]]
    fig, ax = plt.subplots(figsize=(9.6, 4.15), layout="constrained")
    ax.set_axisbelow(True)
    ax.grid(axis="y")
    ax.step(hours, intensity, where="post", color=blue, lw=1.5)
    ax.axvline(deadline, color="#67798C", ls=(0, (3, 3)), lw=0.9)
    comparison = choose_slots(deadline, duration, energy)
    if comparison:
        immediate, scheduled = comparison
        highlighted = [(scheduled, blue, scheduled_label)]
        if immediate.start != scheduled.start:
            highlighted.insert(0, (immediate, orange, immediate_label))
        for slot, color, name in highlighted:
            ax.axvspan(slot.start, slot.finish, color=color, alpha=0.12, linewidth=0)
            ax.text(slot.start + 0.11, 0.563, name, fontsize=11, weight="bold", color=color)
            ax.text(slot.start + 0.11, 0.525, f"{slot.emissions:g} kg CO2e", fontsize=10.5, color=color)
    ax.set(xlim=(RELEASE_HOUR, LAST_FINISH_HOUR + 0.12), ylim=(0, 0.60),
           ylabel="碳强度 (kg CO2e/kWh)" if chinese_font else "Carbon intensity (kg CO2e/kWh)",
           xlabel="时间" if chinese_font else "Time of day")
    ax.set_xticks(hours, [f"{hour:02d}:00" for hour in hours])
    ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
    fig.savefig(output_dir / "模拟_分时碳强度.png", dpi=225)
    plt.close(fig)

    deadlines = list(range(RELEASE_HOUR + duration, LAST_FINISH_HOUR + 1))
    comparisons = [choose_slots(hour, duration, energy) for hour in deadlines]
    immediate = [comparison[0].emissions for comparison in comparisons]
    best = [comparison[1].emissions for comparison in comparisons]
    fig, ax = plt.subplots(figsize=(5.2, 3.7), layout="constrained")
    ax.set_axisbelow(True)
    ax.grid(axis="y")
    ax.plot(deadlines, immediate, ls=(0, (4, 3)), color=orange, lw=1.05, label=immediate_label)
    ax.plot(deadlines, best, drawstyle="steps-post", marker="o", ms=4.5, color=blue,
            lw=1.45, label=scheduled_label)
    ax.set(ylim=(0, 1.28 * max(immediate)),
           xlabel="交付截止时间" if chinese_font else "Deadline",
           ylabel="估算排放 (kg CO2e)" if chinese_font else "Emissions (kg CO2e)")
    ax.set_xticks(deadlines, [f"{hour:02d}:00" for hour in deadlines])
    ax.tick_params(axis="x", labelsize=9.5)
    ax.legend(frameon=False, ncols=2, fontsize=9, loc="upper left")
    fig.savefig(output_dir / "模拟_截止时间敏感性.png", dpi=225)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deadline", type=int, nargs="+", default=[16, 14],
                        choices=range(RELEASE_HOUR, LAST_FINISH_HOUR + 1),
                        help="one or more deadline hours, default: 16 14")
    parser.add_argument("--duration", type=int, default=1,
                        choices=range(1, LAST_FINISH_HOUR - RELEASE_HOUR + 1),
                        help="continuous execution time in hours, default: 1")
    parser.add_argument("--energy", type=float, default=10.0,
                        help="total job electricity use in kWh, default: 10")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--no-plots", action="store_true", help="print results without importing Matplotlib")
    args = parser.parse_args()
    if not 0 < args.energy < float("inf"):
        parser.error("--energy must be positive and finite")
    print_results(args.deadline, args.duration, args.energy)
    if not args.no_plots:
        make_charts(args.deadline[0], args.duration, args.energy, args.out_dir)


if __name__ == "__main__":
    main()
