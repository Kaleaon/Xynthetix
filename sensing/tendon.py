"""Xynthetix tendon force sensing model (v0.1.0).

Executable form of docs/tendon-force-sensing.md: every number in that
note that is arithmetic (rather than a sourced measurement) is computed
here from the same formulas, so the note's worked design points can be
re-run, varied, and regression-tested instead of re-typed. Three derived
results the note states only qualitatively are quantified here and
labelled as such in docs/tendon-force-sensing-model.md: the stationary
hysteresis band on the tension ratio, the proximal full-scale trap
(sensor full scale must be sized at the sensor's location, not at the
joint), and the uncertainty of identifying routing friction from a
proximal/distal sensor pair.

Standard library only. Units: newtons, metres, radians, microstrain,
picometres, hertz, unless a name says otherwise.

What this model is NOT:
- not a friction measurement: mu is an assumed effective coefficient
  for a whole routing (note gap G9); nothing here measures it;
- not a flexure FEA: the cantilever formulas are elementary beam
  theory, exactly as in note section 5.3;
- not a control-loop simulation: bandwidth figures are the note's
  sampling >= 10x loop rule of thumb, not a stability analysis.

See docs/tendon-force-sensing-model.md for the validation table
(doc number vs model output, row by row).
"""

import math
from dataclasses import dataclass

# --- Design points carried over from the note (section 2) ---

#: Finger tendon: 50 N sensor full scale, 0.05 N resolution target
#: (0.1% FS), +/-0.25 N accuracy target (0.5% FS), >=150 N overload.
FINGER_FS_N = 50.0
FINGER_RESOLUTION_N = 0.05
FINGER_ACCURACY_N = 0.25
FINGER_OVERLOAD_N = 150.0

#: Knee-extensor tendon: 4,348 N peak working tension (200 Nm at a
#: 46 mm moment arm), 6,000 N sensor full scale, 6 N resolution,
#: +/-30 N accuracy, >=9,000 N overload survival.
KNEE_PEAK_N = 4348.0
KNEE_FS_N = 6000.0
KNEE_RESOLUTION_N = 6.0
KNEE_ACCURACY_N = 30.0
KNEE_OVERLOAD_N = 9000.0
KNEE_MOMENT_ARM_M = 0.046

#: FBG sensitivities at 1,550 nm (note section 5.4).
FBG_PM_PER_MICROSTRAIN = 1.2
FBG_PM_PER_DEG_C = 10.0


def _positive(name, value):
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value


# --- Joint torque <-> tendon tension (note section 2) ---

def torque_from_tension_nm(tension_n: float, moment_arm_m: float) -> float:
    """Joint torque from tendon tension: tau = T * r.

    Note section 2: the 6 N knee resolution target is 0.28 Nm at the
    46 mm moment arm; the +/-30 N accuracy target is +/-1.4 Nm.
    """
    _positive("moment_arm_m", moment_arm_m)
    return tension_n * moment_arm_m


def tension_from_torque_n(torque_nm: float, moment_arm_m: float) -> float:
    """Tendon tension from joint torque: T = tau / r.

    Note section 2: 200 Nm at 46 mm is the 4,348 N knee peak;
    a near-maximal 300 Nm would need 6,522 N and saturate a 6,000 N
    sensor.
    """
    _positive("moment_arm_m", moment_arm_m)
    return torque_nm / moment_arm_m


# --- Sensor sizing at the sensor's location (note sections 2, 4, 7.2) ---

def utilisation(working_n: float, capacity_n: float) -> float:
    """Fraction of rated capacity a working load uses.

    Note section 7.2: the 4,348 N knee peak runs a TLL-2K-class cell
    (8,896 N capacity) at 49% of capacity.
    """
    _positive("capacity_n", capacity_n)
    return working_n / capacity_n


def overload_capacity_n(capacity_n: float, safe_overload_multiple: float) -> float:
    """Safe-overload load: capacity times the rated multiple.

    Note section 7.2: 8,896 N at 150% safe overload is 13,344 N.
    """
    _positive("capacity_n", capacity_n)
    _positive("safe_overload_multiple", safe_overload_multiple)
    return capacity_n * safe_overload_multiple


def headroom_fraction(peak_n: float, full_scale_n: float) -> float:
    """Full-scale headroom over peak working load, as a fraction of peak.

    Note section 2: 6,000 N FS over the 4,348 N knee peak is 38%
    headroom.
    """
    _positive("peak_n", peak_n)
    return full_scale_n / peak_n - 1.0


# --- Capstan friction and sensor placement (note section 4) ---

def capstan_transmission(mu: float, wrap_rad: float) -> float:
    """Fraction of proximal tension delivered distally while pulling.

    T_out / T_in = e^(-mu*theta), theta the total wrap/guide angle.
    Reproduces the note section 4 table (mu assumed, not measured:
    gap G9).
    """
    if mu < 0 or wrap_rad < 0:
        raise ValueError("mu and wrap_rad must be >= 0")
    return math.exp(-mu * wrap_rad)


def distal_tension_n(proximal_n: float, mu: float, wrap_rad: float) -> float:
    """Tension delivered at the joint while pulling against friction."""
    return proximal_n * capstan_transmission(mu, wrap_rad)


def proximal_tension_required_n(distal_n: float, mu: float, wrap_rad: float) -> float:
    """Proximal tension needed to deliver ``distal_n`` at the joint.

    The inverse of distal_tension_n, and the sizing trap the note
    implies but does not tabulate: a proximal sensor sees this larger
    tension, so its full scale must clear it, not the joint tension.
    At mu = 0.1 over pi rad, delivering the 4,348 N knee peak needs
    ~5,953 N proximally -- essentially the whole 6,000 N full scale.
    """
    return distal_n / capstan_transmission(mu, wrap_rad)


def hysteresis_band(mu: float, wrap_rad: float) -> tuple:
    """Stationary tension-ratio band (low, high, factor).

    At rest or on reversal, friction supports any ratio between the
    two sliding limits, e^(-mu*theta) and e^(+mu*theta) (note
    section 4). The factor e^(2*mu*theta) is how far apart the two
    limits sit: at mu = 0.1, theta = pi the distal tension consistent
    with one proximal reading spans a factor of ~1.87; at mu = 0.2,
    theta = 2*pi, a factor of ~12.3. A proximal sensor alone cannot
    resolve where in the band a stationary tendon sits.
    """
    if mu < 0 or wrap_rad < 0:
        raise ValueError("mu and wrap_rad must be >= 0")
    low = math.exp(-mu * wrap_rad)
    high = math.exp(mu * wrap_rad)
    return low, high, high / low


def identify_mu_theta(proximal_n: float, distal_n: float) -> float:
    """Effective mu*theta identified from a proximal/distal pair.

    While pulling, mu*theta = -ln(T_distal / T_proximal). This is the
    quantity note section 7.3 wants identified continuously from
    reference tendons; only the product is observable, never mu and
    theta separately.
    """
    _positive("proximal_n", proximal_n)
    _positive("distal_n", distal_n)
    return -math.log(distal_n / proximal_n)


def identify_mu_theta_uncertainty(proximal_n: float, distal_n: float,
                                  proximal_err_n: float, distal_err_n: float) -> float:
    """1-sigma uncertainty of identify_mu_theta from sensor errors.

    Error propagation through the logarithm: the relative tension
    errors add in quadrature. Because the note's accuracy targets are
    absolute (+/-0.25 N finger, +/-30 N knee), identification is only
    precise at high tension: at the finger design point it is ~0.0085
    in mu*theta near full scale but ~0.085 at a tenth of full scale.
    Identify friction under load, not at pretension.
    """
    _positive("proximal_n", proximal_n)
    _positive("distal_n", distal_n)
    if proximal_err_n < 0 or distal_err_n < 0:
        raise ValueError("sensor errors must be >= 0")
    return math.hypot(proximal_err_n / proximal_n, distal_err_n / distal_n)


# --- Series-elastic deflection sensing (note section 5.2) ---

def sea_deflection_m(force_n: float, spring_n_per_m: float) -> float:
    """Series-spring deflection at a force: x = F / k.

    Note section 5.2 table: 50 N on 50 kN/m is 1 mm; 4,348 N on
    0.87 MN/m is 5 mm. This deflection is extra tendon travel the
    motor must supply (the excursion tax).
    """
    _positive("spring_n_per_m", spring_n_per_m)
    return force_n / spring_n_per_m


def sea_resolution_n(spring_n_per_m: float, displacement_resolution_m: float) -> float:
    """Force resolution of a series spring: k times displacement resolution.

    Note section 5.2: with 10 um displacement sensing, a 50 kN/m
    finger spring resolves 0.5 N and a 2.17 MN/m knee spring 21.7 N.
    """
    _positive("spring_n_per_m", spring_n_per_m)
    _positive("displacement_resolution_m", displacement_resolution_m)
    return spring_n_per_m * displacement_resolution_m


def sea_spring_for_resolution_n_per_m(resolution_target_n: float,
                                      displacement_resolution_m: float) -> float:
    """Stiffest spring that still meets a force-resolution target.

    The note's table stops short of its own section 2 targets; this
    closes the loop. With 10 um displacement sensing, the finger's
    0.05 N target needs k <= 5 kN/m (10 mm deflection at 50 N) and
    the knee's 6 N target needs k <= 0.60 MN/m (7.2 mm at 4,348 N).
    Finer displacement sensing, not a softer spring, is the way to
    keep both resolution and stroke.
    """
    _positive("resolution_target_n", resolution_target_n)
    _positive("displacement_resolution_m", displacement_resolution_m)
    return resolution_target_n / displacement_resolution_m


def sea_displacement_resolution_needed_m(resolution_target_n: float,
                                         spring_n_per_m: float) -> float:
    """Displacement resolution a given spring needs for a force target.

    Inverse of sea_resolution_n: the note's 50 kN/m finger spring
    needs 1 um displacement sensing to hit 0.05 N; its 2.17 MN/m
    knee spring needs 2.8 um to hit 6 N.
    """
    _positive("resolution_target_n", resolution_target_n)
    _positive("spring_n_per_m", spring_n_per_m)
    return resolution_target_n / spring_n_per_m


# --- Cantilever flexure sizing (note section 5.3) ---

@dataclass(frozen=True)
class CantileverResult:
    surface_microstrain: float
    surface_stress_pa: float
    tip_deflection_m: float


def cantilever(force_n: float, length_m: float, width_m: float,
               thickness_m: float, youngs_pa: float) -> CantileverResult:
    """End-loaded cantilever flexure: strain, stress, tip deflection.

    epsilon = 6FL/(E*b*t^2), delta = 4FL^3/(E*b*t^3), stress = E*epsilon
    (note section 5.3). Finger example (aluminium, 20x10x2 mm, 50 N):
    2,092 microstrain, 0.28 mm deflection -- and, computed here, 150 MPa
    surface stress at full scale, 450 MPa at the 3x overload point,
    which is the number an alloy choice has to clear. Knee example
    (steel, 50x30x15 mm, 6,000 N): 1,333 microstrain, 267 MPa.
    """
    _positive("length_m", length_m)
    _positive("width_m", width_m)
    _positive("thickness_m", thickness_m)
    _positive("youngs_pa", youngs_pa)
    strain = 6.0 * force_n * length_m / (youngs_pa * width_m * thickness_m ** 2)
    deflection = 4.0 * force_n * length_m ** 3 / (youngs_pa * width_m * thickness_m ** 3)
    return CantileverResult(
        surface_microstrain=strain * 1e6,
        surface_stress_pa=strain * youngs_pa,
        tip_deflection_m=deflection,
    )


# --- Fiber Bragg grating sensing (note section 5.4) ---

def fbg_sensitivity_pm_per_n(full_scale_n: float,
                             full_scale_microstrain: float = 1000.0) -> float:
    """FBG wavelength sensitivity for a tendon design, pm/N.

    Sensitivity is a design choice set by full-scale strain (note
    section 5.4): at 1,000 microstrain FS (1,200 pm total shift) a
    50 N finger tendon gives 24 pm/N and a 6,000 N knee tendon
    0.2 pm/N.
    """
    _positive("full_scale_n", full_scale_n)
    _positive("full_scale_microstrain", full_scale_microstrain)
    return FBG_PM_PER_MICROSTRAIN * full_scale_microstrain / full_scale_n


def fbg_resolution_n(interrogator_pm: float, sensitivity_pm_per_n: float) -> float:
    """Force resolution from interrogator wavelength resolution.

    Note section 5.4: a <1.5 pm interrogator resolves 0.063 N on the
    finger design and 7.5 N on the knee design; 5 pm stability is
    the accuracy floor, 0.21 N / 25 N.
    """
    _positive("sensitivity_pm_per_n", sensitivity_pm_per_n)
    return interrogator_pm / sensitivity_pm_per_n


def fbg_temperature_error_n_per_c(sensitivity_pm_per_n: float) -> float:
    """Uncompensated temperature error, N per degree C.

    Note section 5.4: 10 pm/degC is 0.42 N/degC on the finger design
    and 50 N/degC on the knee design -- why a strain-free reference
    grating is mandatory.
    """
    _positive("sensitivity_pm_per_n", sensitivity_pm_per_n)
    return FBG_PM_PER_DEG_C / sensitivity_pm_per_n


def fibre_axial_stiffness_n(diameter_m: float, youngs_pa: float) -> float:
    """Axial stiffness EA of a bare fibre, N per unit strain.

    Note section 5.4: a bare 125 um silica fibre (E = 72 GPa assumed)
    has EA ~ 884 N -- it cannot carry a 50 N tendon at 1,000
    microstrain, which would need EA = 50,000 N.
    """
    _positive("diameter_m", diameter_m)
    _positive("youngs_pa", youngs_pa)
    return youngs_pa * math.pi * (diameter_m / 2.0) ** 2


# --- Pulley / axle sensing geometry (note section 5.7) ---

def pulley_axle_force_n(tension_n: float, wrap_rad: float) -> float:
    """Radial axle force for a tendon wrapping a pulley: 2T*sin(theta/2).

    Note section 5.7: 1.414T at 90 degrees of wrap, 2T at 180.
    """
    if wrap_rad < 0:
        raise ValueError("wrap_rad must be >= 0")
    return 2.0 * tension_n * math.sin(wrap_rad / 2.0)


def three_pulley_force_n(tension_n: float, deflection_rad: float) -> float:
    """Central-pulley force in a three-pulley deflection sensor.

    Approximately 2T*sin(alpha) for deflection angle alpha (note
    section 5.7): small alpha scales a large tension down to a small
    cell, at the cost of geometry sensitivity.
    """
    if deflection_rad < 0:
        raise ValueError("deflection_rad must be >= 0")
    return 2.0 * tension_n * math.sin(deflection_rad)


# --- Sampling, multiplexing, body-scale data (note sections 3.1, 3.4) ---

def max_loop_bandwidth_hz(sample_rate_hz: float, samples_per_cycle: float = 10.0) -> float:
    """Force-loop bandwidth a sample rate can support.

    The note's rule of thumb (section 3.1, labelled there as a rule
    of thumb, not a sourced constant): sampling >= 10x loop
    bandwidth, so a 50 Hz force loop wants >= 500 Hz sampling and an
    80 SPS HX711-class readout supports ~8 Hz -- logging, not control.
    """
    _positive("sample_rate_hz", sample_rate_hz)
    _positive("samples_per_cycle", samples_per_cycle)
    return sample_rate_hz / samples_per_cycle


def muxed_sample_rate_hz(total_sps: float, channels: int) -> float:
    """Per-channel rate when one ADC is multiplexed across channels.

    Note section 3.1: a 4 kSPS bridge ADC across six channels is
    ~667 SPS each before settling losses.
    """
    _positive("total_sps", total_sps)
    if channels < 1:
        raise ValueError("channels must be >= 1")
    return total_sps / channels


def body_data_rate_bps(channels: int, sample_rate_hz: float, bits: int = 16) -> float:
    """Raw whole-body tension data rate, bit/s.

    Note section 3.4: 60 channels x 500 Hz x 16 bit is 480 kbit/s --
    data is not the constraint; harness mass and connectors are.
    """
    if channels < 1:
        raise ValueError("channels must be >= 1")
    _positive("sample_rate_hz", sample_rate_hz)
    _positive("bits", bits)
    return channels * sample_rate_hz * bits


def summary() -> str:
    """The two design points and the three derived findings, as text."""
    lines = [
        "Tendon force sensing model (docs/tendon-force-sensing.md)",
        "",
        f"Knee peak {KNEE_PEAK_N:,.0f} N = {tension_from_torque_n(200.0, KNEE_MOMENT_ARM_M):,.0f} N"
        f" (200 Nm at {KNEE_MOMENT_ARM_M * 1000:.0f} mm);"
        f" {KNEE_FS_N:,.0f} N FS is {headroom_fraction(KNEE_PEAK_N, KNEE_FS_N):.0%} headroom",
        f"Resolution targets as joint torque: knee {KNEE_RESOLUTION_N:.0f} N ="
        f" {torque_from_tension_nm(KNEE_RESOLUTION_N, KNEE_MOMENT_ARM_M):.2f} Nm,"
        f" accuracy +/-{KNEE_ACCURACY_N:.0f} N ="
        f" +/-{torque_from_tension_nm(KNEE_ACCURACY_N, KNEE_MOMENT_ARM_M):.1f} Nm",
        "",
        "Derived finding 1 -- proximal full-scale trap (mu assumed, gap G9):",
    ]
    for mu in (0.05, 0.10, 0.20):
        prox = proximal_tension_required_n(KNEE_PEAK_N, mu, math.pi)
        lines.append(
            f"  mu={mu:.2f}, wrap=pi: delivering {KNEE_PEAK_N:,.0f} N at the knee"
            f" needs {prox:,.0f} N proximally"
            f" ({utilisation(prox, KNEE_FS_N):.0%} of {KNEE_FS_N:,.0f} N FS)"
        )
    low, high, factor = hysteresis_band(0.10, math.pi)
    lines += [
        "",
        "Derived finding 2 -- stationary hysteresis band:",
        f"  mu=0.10, wrap=pi: distal/proximal ratio can sit anywhere in"
        f" [{low:.3f}, {high:.3f}], a factor of {factor:.2f},",
        "  so a proximal reading alone does not fix joint tension at rest.",
        "",
        "Derived finding 3 -- friction identification needs load:",
        f"  finger pair, +/-{FINGER_ACCURACY_N} N accuracy: mu*theta uncertainty"
        f" {identify_mu_theta_uncertainty(50.0, 36.52, FINGER_ACCURACY_N, FINGER_ACCURACY_N):.4f}"
        " near full scale,",
        f"  {identify_mu_theta_uncertainty(5.0, 3.652, FINGER_ACCURACY_N, FINGER_ACCURACY_N):.4f}"
        " at a tenth of full scale. Identify under load, not at pretension.",
        "",
        "Series-elastic check against the section 2 targets (10 um readout):",
        f"  finger {FINGER_RESOLUTION_N} N needs k <= "
        f"{sea_spring_for_resolution_n_per_m(FINGER_RESOLUTION_N, 10e-6) / 1000:.0f} kN/m"
        f" ({sea_deflection_m(FINGER_FS_N, sea_spring_for_resolution_n_per_m(FINGER_RESOLUTION_N, 10e-6)) * 1000:.0f} mm at {FINGER_FS_N:.0f} N);",
        f"  knee {KNEE_RESOLUTION_N:.0f} N needs k <= "
        f"{sea_spring_for_resolution_n_per_m(KNEE_RESOLUTION_N, 10e-6) / 1e6:.2f} MN/m"
        f" ({sea_deflection_m(KNEE_PEAK_N, sea_spring_for_resolution_n_per_m(KNEE_RESOLUTION_N, 10e-6)) * 1000:.1f} mm at {KNEE_PEAK_N:,.0f} N).",
    ]
    return "\n".join(lines)
