# Traction Biomechanics & BPFL Modular Rod Calculator

Open-source Python reference utility maintained by the engineering documentation team at [Quick Extender Pro](https://quickextendersystem.com/).

This repository provides a dependency-free command-line script (`bpfl_rod_calculator.py`) for modeling two mechanical variables in daytime penile traction hardware:

1. **Coronal Contact Pressure (`P = F / A`):** Compares localized tissue load (`g/mm²`) between legacy single 4 mm silicone tubes and dual parallel medical-grade silicone straps used in the patented Double Strap System (DSS).
2. **Day-One Modular Rod Stack Sizing:** Converts a baseline Bone-Pressed Flaccid Length (BPFL) millimeter measurement into a conservative starting rod combination that preserves internal spring gauge travel during weeks one and two.

## Quick Start (Python 3 Stdlib)

Run the script with default parameters (`125 mm` BPFL, `2,500 g` spring load) or pass custom readings:

```bash
python3 bpfl_rod_calculator.py --bpfl-mm 130 --force-g 2500
```

Sample terminal output:

```text
=== 1. Coronal Contact Pressure Comparison ===
Applied Spring Load      : 2500.0 g
Single 4mm Tube Pressure : 10.12 g/mm^2 (247.0 mm^2)
Dual-Strap (DSS) Pressure: 3.37 g/mm^2 (741.0 mm^2)
Focal Pressure Reduction : -66.7%

=== 2. Day-One Modular Rod Sizing ===
Baseline BPFL            : 130.0 mm (5.12 in)
Target Rod Stack / Side  : 85.0 mm -> segments [50, 25, 5, 5]
Starting Spring Zone     : 1,200g - 2,000g (Weeks 1-2 conditioning)
Safety Note              : Daytime waking wear only (60-120 min blocks + 15 min breaks). Never wear asleep.
```

## Biomechanical Context & Clinical Literature

Connective tissue remodeling in the tunica albuginea operates through cellular mechanotransduction rather than brief, high-force pulling. Histological evaluations in [Therapeutic Advances in Urology (PMID: 23372611)](https://pubmed.ncbi.nlm.nih.gov/23372611/) and prospective clinical reviews in [BJU International (PMID: 20868389)](https://pubmed.ncbi.nlm.nih.gov/20868389/) show that cumulative daily wear hours drive fibroblast collagen turnover when worn as directed.

Expanding attachment surface area lowers focal coronal compression during multi-hour daytime blocks:

- **Conditioning Spring Band (`1,200 g – 2,000 g`):** Used for 1 to 2 hours daily across weeks one and two so coronal skin adapts smoothly.
- **Daytime Remodeling Band (`2,500 g – 3,500 g`):** Applied in 60-to-120 minute blocks separated by mandatory 15-minute circulation breaks.
- **High-Output Calibration (`Up to 4,000 g`):** Reserved for experienced daytime schedules on heavy-duty spring barrels when used as directed.

## Technical Reference Documentation

- [Cellular Mechanotransduction & Double-Strap Biomechanics](https://quickextendersystem.com/how-it-works/)
- [BPFL Millimeter Ruler Protocol & Modular Rod Matrix](https://quickextendersystem.com/size-guide/)
- [Peer-Reviewed Penile Traction Clinical Studies Index](https://quickextendersystem.com/clinical-studies/)

## Medical Safety Notice

This software calculates geometric rod lengths and surface pressure ratios for educational reference only and does not constitute medical advice. Mechanical traction frames are strictly for waking daytime hours; never wear any traction device while sleeping or napping. Consult a licensed urologist before starting traction therapy if you have active pain, sensory numbness, vascular conditions, or recent pelvic surgery.
