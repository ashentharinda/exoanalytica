from pathlib import Path
import csv
import math

# ============================================================
# EXOANALYTICA - ORBITAL CHARACTERIZATION V1
# ============================================================

BASE = Path.cwd()

EXPERIMENT = (
    BASE
    / "research/phase_2/rv_ai_model/stage_5_keplerian_rv_detection"
    / "experiments/HD115617_keplerian_validation_v1"
)

INPUT = EXPERIMENT / "parameter_estimates.csv"

REPORT_DIR = (
    BASE / "research/phase_2/rv_ai_model/reports"
)

OUTPUT_CSV = REPORT_DIR / "hd115617_orbital_characterization_v1.csv"
OUTPUT_REPORT = REPORT_DIR / "hd115617_orbital_characterization_v1.txt"

# SI constants
G = 6.67430e-11
M_SUN = 1.98847e30
M_EARTH = 5.9722e24
AU = 1.495978707e11
SECONDS_PER_DAY = 86400.0

# Published stellar mass reference.
STELLAR_MASS_SOLAR = 0.915
STELLAR_MASS_UNCERTAINTY_SOLAR = 0.053

MODEL = "PLUS_BOTH"

# NASA reference periods and minimum masses.
NASA_REFERENCE = {
    "P_4.214d": {
        "planet": "61 Vir b",
        "period_days": 4.215,
        "minimum_mass_earth": 5.1,
    },
    "P_38.051d": {
        "planet": "61 Vir c",
        "period_days": 38.021,
        "minimum_mass_earth": 18.2,
    },
    "P_123.666d": {
        "planet": "61 Vir d",
        "period_days": 123.01,
        "minimum_mass_earth": 22.9,
    },
}

# ------------------------------------------------------------
# Solve the RV mass function for sin(i) = 1.
# This gives the minimum mass, not the true mass.
# ------------------------------------------------------------

def solve_minimum_mass(period_days, K_mps, eccentricity, stellar_mass_kg):

    if period_days <= 0:
        raise ValueError("Period must be positive.")

    if K_mps <= 0:
        raise ValueError("RV semi-amplitude must be positive.")

    if not 0 <= eccentricity < 1:
        raise ValueError("Eccentricity must be in [0, 1).")

    period_seconds = period_days * SECONDS_PER_DAY

    mass_function = (
        period_seconds * K_mps**3
        / (2.0 * math.pi * G)
    ) * (1.0 - eccentricity**2)**1.5

    # Solve: mp^3 / (Mstar + mp)^2 = mass_function
    # Bisection with sin(i) = 1.

    low = 0.0
    high = stellar_mass_kg

    def equation(mp):
        return (
            mp**3 / (stellar_mass_kg + mp)**2
            - mass_function
        )

    while equation(high) < 0:
        high *= 2.0

    for _ in range(250):
        middle = (low + high) / 2.0

        if equation(middle) > 0:
            high = middle
        else:
            low = middle

    return (low + high) / 2.0


# ------------------------------------------------------------
# Kepler's Third Law
# ------------------------------------------------------------

def calculate_semi_major_axis(period_days, total_mass_kg):

    period_seconds = period_days * SECONDS_PER_DAY

    axis_m = (
        G * total_mass_kg * period_seconds**2
        / (4.0 * math.pi**2)
    ) ** (1.0 / 3.0)

    return axis_m / AU


# ------------------------------------------------------------
# Load fitted parameters
# ------------------------------------------------------------

if not INPUT.exists():
    raise FileNotFoundError(f"Missing input: {INPUT}")

with INPUT.open("r", encoding="utf-8-sig", newline="") as f:
    parameter_rows = list(csv.DictReader(f))

selected = {}

for row in parameter_rows:
    if row["model"] != MODEL:
        continue

    selected[row["parameter"]] = float(row["value"])

stellar_mass_kg = STELLAR_MASS_SOLAR * M_SUN

candidate_periods = [
    key[:-7] if key.endswith("_period") else key
    for key in selected
    if key.endswith("_period")
]

results = []

for candidate in sorted(candidate_periods):

    period = selected[f"{candidate}_period"]
    K = selected[f"{candidate}_semi_amplitude_K"]
    eccentricity = selected[f"{candidate}_eccentricity"]

    minimum_mass_kg = solve_minimum_mass(
        period,
        K,
        eccentricity,
        stellar_mass_kg,
    )

    minimum_mass_earth = minimum_mass_kg / M_EARTH

    # Inclination is unknown. Use the minimum mass only
    # for the negligible-planet-mass Keplerian approximation.
    semi_major_axis_au = calculate_semi_major_axis(
        period,
        stellar_mass_kg + minimum_mass_kg,
    )

    reference = NASA_REFERENCE.get(candidate)

    if reference:
        reference_planet = reference["planet"]
        reference_period = reference["period_days"]
        reference_mass = reference["minimum_mass_earth"]
        period_difference = period - reference_period
        mass_difference = minimum_mass_earth - reference_mass
    else:
        reference_planet = "No matching reference"
        reference_period = None
        reference_mass = None
        period_difference = None
        mass_difference = None

    results.append({
        "candidate": candidate,
        "reference_planet": reference_planet,
        "period_days": period,
        "K_mps": K,
        "eccentricity": eccentricity,
        "minimum_mass_earth": minimum_mass_earth,
        "semi_major_axis_au": semi_major_axis_au,
        "NASA_period_days": reference_period,
        "NASA_minimum_mass_earth": reference_mass,
        "period_difference_days": period_difference,
        "mass_difference_earth": mass_difference,
        "inclination_known": False,
        "mass_interpretation": "Mp_sin_i_minimum_mass",
    })

# ------------------------------------------------------------
# Save CSV
# ------------------------------------------------------------

REPORT_DIR.mkdir(parents=True, exist_ok=True)

with OUTPUT_CSV.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=list(results[0].keys()),
    )
    writer.writeheader()
    writer.writerows(results)

# ------------------------------------------------------------
# Save scientific report
# ------------------------------------------------------------

lines = [
    "EXOANALYTICA - ORBITAL CHARACTERIZATION V1",
    "=" * 65,
    "",
    "Target: HD115617 / 61 Virginis",
    f"Input model: {MODEL}",
    f"Stellar mass: {STELLAR_MASS_SOLAR} +/- "
    f"{STELLAR_MASS_UNCERTAINTY_SOLAR} Solar masses",
    "",
    "METHOD",
    "- RV mass function solved numerically using bisection.",
    "- sin(i) = 1 assumed to calculate minimum mass Mp sin(i).",
    "- Semi-major axis calculated using Kepler's Third Law.",
    "- Inclination is unknown.",
    "- Stellar mass uncertainty is recorded but not propagated.",
    "- Formal fitted parameter uncertainties are unavailable.",
    "- Candidate periods were fixed using the same dataset.",
    "",
    "RESULTS",
    "",
]

for row in results:
    lines.extend([
        f"Candidate: {row['candidate']}",
        f"Reference: {row['reference_planet']}",
        f"Period: {row['period_days']:.6f} days",
        f"RV semi-amplitude K: {row['K_mps']:.6f} m/s",
        f"Eccentricity: {row['eccentricity']:.6f}",
        f"Minimum mass Mp sin(i): "
        f"{row['minimum_mass_earth']:.6f} Earth masses",
        f"Semi-major axis: {row['semi_major_axis_au']:.8f} AU",
        f"NASA reference minimum mass: "
        f"{row['NASA_minimum_mass_earth']}",
        "",
    ])

lines.extend([
    "SCIENTIFIC LIMITATIONS",
    "- Results are conditional on the fitted fixed-period model.",
    "- These calculations do not confirm planet candidates.",
    "- No formal uncertainty propagation was performed.",
    "- True planetary mass cannot be determined without inclination.",
    "- Stellar mass is a literature input, not measured by this module.",
    "",
    "Raw observations and existing Stage 5 scripts were not modified.",
])

OUTPUT_REPORT.write_text("\n".join(lines), encoding="utf-8")

print("\n===== ORBITAL CHARACTERIZATION V1 =====")

for row in results:
    print(
        f"{row['candidate']}: "
        f"Mp sin(i)={row['minimum_mass_earth']:.4f} Earth masses, "
        f"a={row['semi_major_axis_au']:.6f} AU"
    )

print("\nSaved:")
print(OUTPUT_CSV)
print(OUTPUT_REPORT)

print("\nCOMPLETED")
