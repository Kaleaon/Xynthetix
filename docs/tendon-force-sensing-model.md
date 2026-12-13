# Tendon Force Sensing — Executable Model

**Status:** model note, 2026-12-13 (Sunday build & verify, serving the
sensing & control workstream). Companion to
[tendon-force-sensing.md](tendon-force-sensing.md): that note is the
research; this page and `sensing/` are its arithmetic made runnable,
plus three consequences the note states in words and this model puts
numbers on.

**What was built.** A standard-library-only Python package,
`sensing/`, computing every derived number in the tendon note from
the same formulas, with `tests/test_sensing.py` pinning each one.
Run it:

```
python -m sensing                      # design points + derived findings
python -m unittest discover -s tests   # 82 tests: 21 braid + 32 thermal + 29 sensing
```

**What it computes.** `sensing/tendon.py` — one function per formula
in the note, with the note's section cited in each docstring:

| Function | Note section | What it does |
|---|---|---|
| `tension_from_torque_n` / `torque_from_tension_nm` | §2 | Joint torque ↔ tendon tension at a moment arm |
| `utilisation` / `overload_capacity_n` / `headroom_fraction` | §2, §7.2 | Sensor sizing against capacity and safe overload |
| `capstan_transmission` / `distal_tension_n` | §4 | Tension decay along a routing, e^(−μθ) |
| `proximal_tension_required_n` | §4 (derived) | Inverse: what a proximal sensor actually sees |
| `hysteresis_band` | §4 (derived) | Stationary tension-ratio band between the sliding limits |
| `identify_mu_theta` (+ uncertainty) | §7.3 (derived) | Friction identification from a proximal/distal pair |
| `sea_deflection_m` / `sea_resolution_n` | §5.2 | Series-spring excursion tax and force resolution |
| `sea_spring_for_resolution_n_per_m` / `sea_displacement_resolution_needed_m` | §5.2 (derived) | Closing the spring table against the §2 targets |
| `cantilever` | §5.3 | Flexure strain, stress, and tip deflection (beam theory) |
| `fbg_sensitivity_pm_per_n` / `fbg_resolution_n` / `fbg_temperature_error_n_per_c` | §5.4 | FBG sensitivity, resolution floor, temperature error |
| `fibre_axial_stiffness_n` | §5.4 | Bare-fibre EA load-sharing check |
| `pulley_axle_force_n` / `three_pulley_force_n` | §5.7 | Axle-load geometry, 2T·sin(θ/2) and 2T·sin α |
| `max_loop_bandwidth_hz` / `muxed_sample_rate_hz` / `body_data_rate_bps` | §3.1, §3.4 | Sampling rule, ADC multiplexing, whole-body data rate |

**Validation — doc number vs model output.** Every row is covered by
a test that recomputes the expected value from the formula in the
note, independently of the model code:

| Check (note §) | Doc number | Model output |
|---|---|---|
| Knee peak, 200 Nm at 46 mm (§2) | 4,348 N | 4,348 N |
| Near-maximal 300 Nm (§2) | 6,522 N, saturates 6,000 N FS | 6,522 N |
| Knee FS headroom (§2) | 38% | 38% |
| Resolution / accuracy as torque (§2) | 0.28 Nm / ±1.4 Nm | 0.28 Nm / ±1.38 Nm |
| TLL-2K utilisation at peak (§7.2) | 49% of 8,896 N | 48.9% |
| TLL-2K safe overload, 150% (§7.2) | 13,344 N | 13,344 N |
| Safety trip 7,500 N as torque (§7.2) | ~350 Nm | 345 Nm |
| Capstan table, 12 entries (§4) | 0.924 … 0.152 | match to 0.001 |
| SEA table, 4 rows (§5.2) | 1/5/2/5 mm; 0.5/0.1/21.7/8.7 N | match |
| Finger flexure strain / deflection (§5.3) | 2,092 µε / 0.28 mm | 2,092 µε / 0.279 mm |
| Knee flexure strain / stress (§5.3) | 1,333 µε / 267 MPa | 1,333 µε / 267 MPa |
| Knee flexure at 1.5× overload (§5.3) | 400 MPa | 400 MPa |
| FBG sensitivity, finger / knee (§5.4) | 24 / 0.2 pm/N | 24 / 0.2 pm/N |
| FBG resolution at 1.5 pm (§5.4) | 0.063 N / 7.5 N | 0.063 N / 7.5 N |
| FBG stability floor at 5 pm (§5.4) | 0.21 N / 25 N | 0.21 N / 25 N |
| FBG temperature error (§5.4) | 0.42 / 50 N/°C | 0.42 / 50 N/°C |
| Bare 125 µm fibre EA (§5.4) | ~884 N | 884 N |
| Pulley axle force (§5.7) | 1.414T at 90°, 2T at 180° | 1.414T / 2T |
| Muxed bridge ADC (§3.1) | 4 kSPS ÷ 6 ≈ 667 SPS | 667 SPS |
| Whole-body data rate (§3.4) | 480 kbit/s | 480 kbit/s |

Nothing in the note's arithmetic failed. The 7,500 N trip is the one
loose rounding: it is 345 Nm at 46 mm, which the note phrases as the
"350 Nm maximal-voluntary equivalent" — close enough for a trip
setting, worth knowing if the number is ever copied into a spec.

**Three derived findings.** These are computations from the note's
own formulas and assumed μ values (gap G9: real routing μ is still
unmeasured, experiment E4), not new measurements:

1. **Full scale must be sized at the sensor, not at the joint.** The
   note's 6,000 N knee FS is 38% headroom over the 4,348 N *joint*
   peak — but a proximal sensor sees the pre-friction tension.
   Delivering 4,348 N distally through a π-rad routing needs 5,088 N
   proximally at μ = 0.05 (85% of FS), 5,953 N at μ = 0.10 (99% of
   FS — the headroom is gone), and 8,150 N at μ = 0.20 (136% of FS,
   inside the 9,000 N overload survival but no longer measuring).
   The finger scale has the same shape: 50 N delivered is ~68 N
   proximal at μ = 0.10, past the 50 N FS. Either the routing μθ
   product is measured and the FS chosen against the proximal
   number, or the sensor goes distal, or the FS grows. The §7.2
   TLL-2K recommendation survives this — 8,896 N capacity covers
   even the μ = 0.20 proximal figure at 92% of capacity — but the
   generic "6,000 N FS" design point does not, unless μθ is small.
2. **At rest, a proximal reading leaves joint tension uncertain by a
   factor, not a percentage.** The note says friction supports a
   range of ratios between the sliding limits; the range is
   e^(−μθ) to e^(+μθ), a factor of e^(2μθ) wide. At μ = 0.10,
   θ = π that factor is 1.87; at μ = 0.20, θ = 2π it is 12.3. So
   during a stationary hold — exactly when a contact-force ceiling
   matters — proximal sensing plus a friction model cannot bound
   joint tension tightly. This is the quantitative case for the
   note's distal reference tendons (§7.3), and for enforcing contact
   ceilings from fingertip tactile sensing rather than tendon data
   alone (§7.1).
3. **Friction identification only works under load.** Identifying
   μθ = −ln(T_distal/T_proximal) from a sensor pair, with the note's
   absolute accuracy targets, gives an uncertainty of ~0.0085 in μθ
   near finger full scale but ~0.085 at a tenth of full scale —
   ten times worse, because the ±0.25 N error does not shrink with
   the tension. The §7.3 "re-identify continuously" plan therefore
   needs a load gate: update the friction estimate during
   high-tension excursions, hold it during pretension and slack.
   The same arithmetic at knee scale (±30 N, near peak) gives
   ~0.0085, so a loaded knee identifies its routing as precisely
   as a loaded finger.

**Two smaller closures.** The §5.2 spring table never quite reaches
the §2 resolution targets with its assumed 10 µm displacement
readout: meeting 0.05 N at the finger needs k ≤ 5 kN/m and 10 mm of
deflection at 50 N; meeting 6 N at the knee needs k ≤ 0.60 MN/m and
7.2 mm at 4,348 N. Read the other way, the note's springs need 1 µm
(finger, 50 kN/m) and 2.8 µm (knee, 2.17 MN/m) displacement
resolution — finer readout is the cheaper side of the trade. And
the §5.3 finger flexure, whose stress the note does not state, runs
at 150 MPa surface stress at full scale and 450 MPa at its 3×
overload point; whether that is safe is an alloy-and-temper
question the E2 build must answer before the overload stop is
trusted, since a yielded flexure reads wrong silently (§3.3).

**Limitations.** μ is assumed throughout, exactly as in the note;
every friction number above moves with the real routing (E4
measures it). The cantilever formulas are elementary beam theory —
no stress concentration at the fillet, no gauge-placement averaging.
The bandwidth figures use the note's sampling ≥ 10× loop rule of
thumb, not a stability analysis. No new external sources were
opened for this model; every input is the note's, and the note's
Sources section carries the citations.

**Next steps this sets up.** E4 (routing friction identification)
now has its analysis code waiting: log proximal/distal pairs, gate
on tension, fit μθ and the hysteresis band with
`identify_mu_theta`. When a real μθ lands, finding 1 decides whether
the 6,000 N knee FS stands or the design point moves to the
TLL-2K's capacity as the floor.
