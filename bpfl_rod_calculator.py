#!/usr/bin/env python3
"""
bpfl_rod_calculator.py — Open-source biomechanical utility for mechanical traction hardware.

Calculates:
1. Localized coronal contact pressure (Force / Surface Area) comparing a single 4 mm tube
   against dual parallel silicone straps (Double Strap System geometry).
2. Recommended day-one modular extension rod stack from a baseline Bone-Pressed Flaccid
   Length (BPFL) reading in millimeters or inches, leaving spring gauge travel headroom.

Educational engineering tool only; not medical advice.
"""

import argparse


def compare_strap_pressure(force_grams: float, circumference_mm: float = 95.0) -> dict:
    """Compare focal pressure (g/mm^2) between single 4mm loop and dual 2x6mm straps."""
    single_width_mm = 4.0
    dual_total_width_mm = 12.0  # Two parallel 6 mm medical-grade silicone bands
    contact_arc_ratio = 0.65    # Effective dorsal/lateral load-bearing arc

    area_single = circumference_mm * contact_arc_ratio * single_width_mm
    area_dual = circumference_mm * contact_arc_ratio * dual_total_width_mm

    p_single = force_grams / area_single
    p_dual = force_grams / area_dual
    reduction_pct = (1.0 - (p_dual / p_single)) * 100.0

    return {
        "force_grams": round(force_grams, 1),
        "single_loop_area_mm2": round(area_single, 1),
        "dual_strap_area_mm2": round(area_dual, 1),
        "single_loop_pressure_g_mm2": round(p_single, 2),
        "dual_strap_pressure_g_mm2": round(p_dual, 2),
        "pressure_reduction_pct": round(reduction_pct, 1),
    }


def recommend_starting_rods(bpfl_mm: float) -> dict:
    """Recommend conservative day-one modular rod stack with 15 mm base + 20 mm cradle."""
    hardware_dead_length_mm = 35.0
    spring_travel_headroom_mm = 10.0
    target_rod_stack_mm = max(10.0, bpfl_mm - hardware_dead_length_mm - spring_travel_headroom_mm)

    available_segments_mm = [50, 25, 12.5, 5]
    remaining = target_rod_stack_mm
    chosen = []
    for seg in available_segments_mm:
        while remaining >= seg:
            chosen.append(seg)
            remaining -= seg

    return {
        "bpfl_mm": round(bpfl_mm, 1),
        "bpfl_inches": round(bpfl_mm / 25.4, 2),
        "recommended_rod_stack_mm": round(sum(chosen), 1),
        "segments_per_side_mm": chosen,
        "initial_spring_band_g": "1,200g - 2,000g (Weeks 1-2 conditioning)",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Traction strap pressure & BPFL rod stack calculator.")
    parser.add_argument("--bpfl-mm", type=float, default=125.0, help="Baseline BPFL in millimeters (default: 125)")
    parser.add_argument("--force-g", type=float, default=2500.0, help="Applied spring tension in grams (default: 2500)")
    args = parser.parse_args()

    pressure = compare_strap_pressure(args.force_g)
    rods = recommend_starting_rods(args.bpfl_mm)

    print("=== 1. Coronal Contact Pressure Comparison ===")
    print(f"Applied Spring Load      : {pressure['force_grams']} g")
    print(f"Single 4mm Tube Pressure : {pressure['single_loop_pressure_g_mm2']} g/mm^2 ({pressure['single_loop_area_mm2']} mm^2)")
    print(f"Dual-Strap (DSS) Pressure: {pressure['dual_strap_pressure_g_mm2']} g/mm^2 ({pressure['dual_strap_area_mm2']} mm^2)")
    print(f"Focal Pressure Reduction : -{pressure['pressure_reduction_pct']}%")
    print("\n=== 2. Day-One Modular Rod Sizing ===")
    print(f"Baseline BPFL            : {rods['bpfl_mm']} mm ({rods['bpfl_inches']} in)")
    print(f"Target Rod Stack / Side  : {rods['recommended_rod_stack_mm']} mm -> segments {rods['segments_per_side_mm']}")
    print(f"Starting Spring Zone     : {rods['initial_spring_band_g']}")
    print("Safety Note              : Daytime waking wear only (60-120 min blocks + 15 min breaks). Never wear asleep.")


if __name__ == "__main__":
    main()
