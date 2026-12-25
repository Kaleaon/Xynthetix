# IMU / Vestibular Sensing and Balance State Estimation

**Date:** 2026-12-25
**Status:** Research note v1.0 — companion to `sensing-proprioception-survey.md`,
`joint-position-sensing.md`, `tendon-force-sensing.md`, and
`sensor-readout-electronics.md`. Those cover joint position, tendon force,
tactile skin, and readout; none covers inertial sensing. This fills that gap.
**Reference body:** ~100 kg, 1.8 m, centre of mass (CoM) ~0.99 m in quiet
standing (assumption stated, not measured). Scaling notes for 1.4 m
(CoM ~0.77 m) and 2.7 m (CoM ~1.49 m) use the same CoM-height fraction.
**Rule used throughout:** a number is either (a) cited to a source opened for
this draft, (b) arithmetic shown from cited numbers / stated assumptions, or
(c) marked *unverified*. Vendor marketing grades ("tactical", "industrial")
are reported as vendor labels, not as measured performance.

## Key findings (up front)

1. **Balance does not need a navigation-grade IMU; it needs a low-latency,
   well-placed, honestly calibrated one, corrected by contact every step.**
   The unstable time constant at 1 m CoM height is √(L/g) ≈ 0.32 s (§7).
   Between foot contacts (~0.4 s in walking, stated assumption) even an
   8 °/hr bias-instability gyro drifts only ~0.0009° from bias instability
   alone; an *uncalibrated* ±0.5 °/s zero-rate offset drifts 0.2° in the
   same interval. Calibration and contact correction dominate; bias
   instability is a yaw / long-stand problem, not a step-to-step balance
   problem.
2. **Consumer MEMS noise is already below the balance noise floor.**
   The best consumer parts publish 2.8 mdps/√Hz gyro and 60–70 µg/√Hz
   accel noise density [3][7]; at 50 Hz bandwidth that is ~20 mdps rms
   rate noise and ~0.45 mg rms accel noise, i.e. ~0.026° of equivalent
   static tilt noise. What consumer datasheets mostly do *not* publish —
   in-run bias instability — is exactly what a calibrated module sells
   (ADIS16505-1: 2.3 °/hr; ADIS16545-1: 0.5 °/hr) [13][15].
3. **One pelvis IMU is the published humanoid norm; feet IMUs are for
   contact, head IMU is for gaze.** Atlas (research version) carried one
   tactical pelvis IMU [18]; Berkeley Humanoid a torso cellphone-grade
   IMU [21]; Unitree does not publish the G1 body-IMU model [24]. iCub's
   original inertial sensor sat in the head, and its compass was reported
   as noisy and of scarce utility due to interference from the robot
   structure [25] — a direct warning against magnetometer heading inside
   a body full of motors.
4. **The estimator, not the chip, is the hard part.** Contact-aided
   invariant EKF (InEKF) fusing IMU + forward kinematics + contact state
   is the published state of the art for legged proprioception [27];
   Pronto-style EKF (IMU + leg odometry, 250–1,000 Hz proprioceptive
   thread) is the deployed humanoid pattern [19]. Complementary /
   Mahony / Madgwick filters give orientation only — no velocity, no
   contact, no capture point.
5. **Foot force sensing beats IMU-only contact detection where it
   matters, and both beat thresholds alone.** Atlas classified contact
   with a 575 N Schmitt trigger on 3-axis foot force sensors [18];
   momentum-observer contact estimation without foot sensors reached
   98.44% in low-noise simulation but 77.12% on hardware data [31].
   Pressure insoles give centre of pressure (CoP) to ~3–8 mm RMSE in
   published wearable studies, with 20–60 ms class event-timing errors
   [33][34] — good for CoP, marginal as the sole contact-timing source.
6. **The soft body is the IMU's worst enemy, not gravity.** Lever-arm
   acceleration at a head IMU 0.8 m from the CoM under 20 rad/s² angular
   acceleration is 16 m/s² (1.6 g) of specific force that is not tilt;
   a compliant mount with a 25–50 Hz resonance sits inside the balance
   bandwidth and amplifies actuator vibration into apparent rotation.
   Rigid pelvis mounting on the skeleton, not in the soft tissue, is
   non-negotiable (§3, §6).
7. **Cost is not the constraint.** A pelvis + 2 feet + head set of
   consumer IMUs on breakout-class boards is roughly US$100–160 at
   single-unit board prices found for this draft; one calibrated
   ADIS16470-class pelvis module alone lists around US$456–548 [37][38].
   Phase 1 should buy redundancy and calibration time, not one exotic
   part (§7.5).

---

## 1. What balance control actually needs from inertial sensing

### 1.1 The quantities, in order of how fast they kill you

A standing/walking biped is an inverted pendulum on a small support
polygon. The classical reductions, all still load-bearing inside modern
controllers:

- **Zero moment point (ZMP) / centre of pressure (CoP).** The point on
  the ground where the horizontal components of the net inertial +
  gravitational moment vanish; if the ZMP leaves the support polygon,
  the foot rolls about its edge [1]. ZMP is *measured* at the feet
  (force sensing, §5) or *computed* from CoM acceleration and angular
  momentum rate — which is where the IMU enters: CoM acceleration
  cannot be obtained from joint encoders alone once the base is
  floating.
- **Capture point / divergent component of motion (DCM).** For the
  linear inverted pendulum (LIP) with CoM height z₀, ω = √(g/z₀), the
  instantaneous capture point is ξ = x + ẋ/ω: step there (and hold CoP
  there) and the CoM comes to rest in one step under LIP dynamics
  [1][2]. This is the single most IMU-sensitive quantity in balance:
  it needs CoM position *and velocity* relative to the feet, at low
  latency. Velocity error maps directly: δξ = δẋ/ω, so at ω ≈ 3.13
  rad/s (z₀ = 1 m), a 0.05 m/s velocity error is a 1.6 cm capture-point
  error, and 0.1 m/s is 3.2 cm (arithmetic, §7). A foot is ~25 cm long
  (stated assumption for the reference body); a 3 cm systematic error
  is a meaningful fraction of the ankle-strategy margin.
- **Centroidal angular momentum (CAM).** The aggregate linear + angular
  momentum about the CoM, h_G = A_G(q)·v via the centroidal momentum
  matrix, is what contact wrenches act on directly; concerted control
  of linear and angular momentum reduces unnecessary trunk bending
  under disturbance [16]. CAM is computed from the kinematic model and
  joint velocities, but its *rate* and the trunk's contribution need a
  trustworthy base angular velocity — the gyro — especially when the
  torso is compliant and encoder-derived trunk rate is wrong.
- **Base orientation (roll/pitch) and angular rate.** The minimum
  viable vestibular signal: which way is down, and how fast is that
  changing. Every published humanoid controller consumes at least
  projected gravity + base angular velocity; Berkeley Humanoid's RL
  policy observation is exactly angular velocity + projected gravity +
  joint state [21][22].
- **Yaw / heading.** Needed for navigation and footstep placement in
  the world frame, *not* for staying upright in the next 300 ms.
  Gravity gives no yaw reference; magnetometers indoors are corrupted
  by structure and motors (§6.3); contact-aided inertial estimation
  leaves yaw (and absolute position) unobservable without exteroception
  [27]. Budget yaw as a slow, externally corrected quantity.

### 1.2 Rates and latency: published practice

| Platform / system | Published inertial / estimation practice | Rate |
|---|---|---|
| Atlas (DRC research version) | KVH 1750 tactical IMU (fibre-optic gyros + MEMS accels) in pelvis, 9 cm behind pelvis link, rotated 45°; EKF fusing IMU + leg kinematics, second LIDAR-corrected estimator [18] | 333 Hz proprioceptive estimate; LIDAR corrections at 40 Hz [18] |
| Atlas (same, contact) | 3-axis foot force sensors, Schmitt trigger 575 N for contact classification [18] | striking contact: 20–30 N rising force held >5 ms [18] |
| Pronto (Atlas, Valkyrie, HyQ, ANYmal) | EKF, IMU + leg odometry core, loosely coupled vision/LIDAR corrections; open-source ROS packages [19] | 250–1,000 Hz proprioceptive thread; 1–15 Hz exteroceptive updates [19] |
| SARCOS humanoid (Rotella et al.) | MicroStrain 3DM-GX3-25 IMU, proprioceptive EKF [20] | 1,000 Hz — the platform control frequency and fastest IMU stream rate [20] |
| Berkeley Humanoid (0.85 m, 16 kg) | Cellphone-grade IMU in torso, <$1 class part; EtherCAT actuator latency 0.5–2 ms [21] | RL policy 50 Hz output [21] |
| Berkeley Humanoid Lite | BNO085 IMU listed in BOM summaries (*secondary source, unverified against primary BOM*) [22] | 250 Hz actuators / 25 Hz policy (*secondary*) [22] |
| Unitree G1 | Torso IMU present; model not published by Unitree [24]; low-level state (joints + IMU) reported at 500 Hz in SDK documentation summaries (*secondary*) [23] | 500 Hz state (*secondary*) [23] |
| iCub (original) | Xsens MTx (gyro + accel + compass) in head; custom 6-axis F/T in arms/legs over CAN at up to 1 kHz [25] | F/T CAN max 1 kHz [25] |

Honest gaps in that table are the point: **no current commercial
humanoid vendor publishes IMU model, noise, or estimator latency** in
the sources opened for this draft. Anyone quoting an Atlas-electric,
Digit, or H1 IMU part number is guessing. What *is* published, across
two decades of research humanoids, is a consistent architecture:

1. IMU propagation at the control rate (333–1,000 Hz in the systems
   above [18][19][20]).
2. Leg-kinematic / contact corrections at the same or similar rate.
3. Exteroceptive (vision/LIDAR) correction one to two orders of
   magnitude slower, kept out of the balance-critical path [18][19].
4. Learned policies, where used, run slower (25–50 Hz in the Berkeley
   examples [21][22]) on top of a faster proprioceptive state.

The Fallon review states the underlying reason plainly: locomotion
control bandwidth is of order 10 Hz, which "allows little margin for
error when introducing latency or delay in the filtering/estimation
process", and correcting a stumble hundreds of milliseconds late is
useless [18]. Design target derived in §7: **end-to-end inertial
latency (sample → estimator → controller) ≤ 10 ms, estimator output
≥ 250 Hz, IMU ODR ≥ 500 Hz with anti-alias filtering** — comfortably
inside published practice, achievable with every part in §2.

Fall *detection* (protective response) has until impact: angle growth 2°→10° takes ~0.73 s (§7), head free-fall from 1.7 m ~0.59 s. Detect within 50–100 ms. Human VOR latency ~7–15 ms (secondary [39]) — biology's fastest loop is gaze; split head-IMU gaze from pelvis-IMU balance likewise.

---

## 2. MEMS IMU landscape, from datasheets

Noise density: RMS = density×√bandwidth; ARW (°/√hr) ≈ gyro density (°/s/√Hz)×60/√2 (checks vs ADIS16470 [14]). In-run bias stability is the Allan floor consumer sheets omit [14]. ODR ≠ bandwidth; LPF corner/group delay set latency [3].

### 2.1 Consumer / performance MEMS (bare die, you calibrate)

| Part | Gyro noise | Accel noise | Ranges (gyro / accel) | ODR | Interface | Current | Bias stability | TCO (gyro) |
|---|---|---|---|---|---|---|---|---|
| Bosch BMI270 [3][4] | 7 mdps/√Hz (perf. mode) | 160 µg/√Hz | ±125–2000 dps / ±2–16 g | gyro ≤6.4 kHz, accel ≤1.6 kHz | SPI, I²C, AUX/OIS | 685 µA full ODR | not published | ±0.02 dps/K |
| Bosch BMI323 [5] | 7 mdps/√Hz | 180 µg/√Hz | ±125–2000 dps / ±2–16 g | ≤6.4 kHz | SPI, I²C, I3C | ~790 µA full ODR (datasheet summary) | not published | ±0.04 dps/K |
| Bosch BMI088 [6] | 14 mdps/√Hz | 160/190 µg/√Hz (XY/Z) | ±125–2000 dps / ±3–24 g | gyro ≤2 kHz, accel ≤1.6 kHz | SPI, I²C | — (*unverified here*) | not published | ±0.015 dps/K |
| TDK ICM-42688-P [7][8] | 2.8 mdps/√Hz | 65/70 µg/√Hz (XY/Z) | ±15.6–2000 dps / ±2–16 g | ≤32 kHz | SPI 24 MHz, I²C 1 MHz, I3C | 0.88 mA low-noise 6-axis | not published | ±0.005 dps/°C |
| TDK ICM-45686 [9][10] | 3.8 mdps/√Hz | 70 µg/√Hz | ±15.6–4000 dps / ±2–32 g | ≤6.4 kHz | SPI, I²C, I3C, AUX | 0.42 mA @1.6 kHz low-noise | not published in sources opened | — |
| ST LSM6DSV [11][12] | 2.8 mdps/√Hz | 60 µg/√Hz | ±125–4000 dps / ±2–16 g | ≤7.68 kHz | SPI, I²C, I3C | 0.65 mA high-performance | ~1–3 °/hr claimed in secondary/ family material (*treat as unverified for the base part*) [11][12] | ±0.006 dps/°C |

Notes that matter more than the headline noise:

- **Zero offsets are large everywhere in this tier:** BMI270 ±0.5 dps /
  ±20 mg [3]; ICM-42688-P ±0.5 dps initial zero-rate, ±20 mg zero-g
  [8]; LSM6DSV ±1 dps zero-rate, ±12 mg zero-g (secondary datasheet
  summary) [11]. Uncalibrated, ±0.5 dps is 30°/min of invented rotation.
  Every design in this tier needs power-on stillness calibration +
  online bias estimation; that is normal, not a defect.
- **PCB strain is a specified error source:** BMI270 gyro offset vs
  strain ±1.5 mdps/µε, accel ±0.01 mg/µε [3]. In a soft body where
  boards flex, mounting strain can exceed the noise floor by orders of
  magnitude. Rigid sub-boards, symmetric layout, no flexing substrate
  under the IMU (§3).
- **Range headroom differs:** ICM-45686 (±4000 dps / ±32 g) and BMI088
  (±24 g accel, drone/robot-targeted, 10,000 g shock survival in
  secondary summary [6]) are the fall/impact-tolerant options in this
  tier; ±16 g / ±2000 dps parts saturate in hard falls (§6.1) — which
  may be acceptable if saturation is *detected* and the estimator
  coasts, but must be a decision, not a surprise.
- **Clock accuracy is an orientation error:** consumer IMU internal
  ODR accuracy of order ±1–3% (BMI323 ODR accuracy specified 1.7%
  with gyro enabled [5]) integrates directly into angle scale error
  if the host trusts nominal dt. Timestamp on the host against a
  known clock, or use parts with external-clock / hardware-sync
  options (ICM-42688-P supports external clock input to reduce
  sensitivity error [7]).

### 2.2 Calibrated modules (factory calibration, printed bias stability)

| Part | Gyro noise | Accel noise | Bias stability (gyro / accel) | Ranges | Power | Notes |
|---|---|---|---|---|---|---|
| ADI ADIS16470 [13] | 8 mdps/√Hz | — (13 µg in-run bias stability) | 8 °/hr / 13 µg | ±2000 dps / ±40 g | — | Factory-calibrated sensitivity, bias, alignment, linear-g and point-of-percussion; calibration −10…+75 °C; SPI [13] |
| ADI ADIS16505-1 [43] | ~3.0 mdps/√Hz (derived in [14]) | — | 2.3 °/hr (y-axis; 1.5/1.7 x/z) / 26.5 µm/s² | ±125 dps (‑1), ±500 (‑2), ±2000 (‑3); accel ±8 g | — | Bias stability degrades with range variant: ‑3 (±2000 dps) is 7.5–8.1 °/hr [15]. Range choice is a stability choice. |
| ADI ADIS16545-1 [15][17] | 1.6 mdps/√Hz | 15 µg/√Hz | 0.5 °/hr / 2.8 µg | ±125 dps (‑1) … ±2000 (‑3); accel ±8 g (16545) / ±40 g (16547) | 140 mA [17] | Vendor-labelled tactical grade; 47×44×14 mm aluminium package [15] — a module, not a die. |
| MicroStrain 3DM-GX5-IMU [40] | 5 mdps/√Hz | 20 µg/√Hz (2 g range) | 8 °/hr / ±0.04 mg | ±300 dps std / ±8 g std | — | Publishes vibration rectification error 0.001 °/s/g² and vibration-induced noise 0.072 °/s rms/g rms [40] — the rows consumer sheets omit. |

Prices (dated snapshots): consumer dies ~US$2.61–3.59 reel / ~US$4.67 single (secondary [36]); ICM-42688-P breakout US$24.95, LSM6DSV16X breakout ~US$25 [37]; ADIS16470 US$456–548 qty 1 [38]; ADIS16545 price *unverified* (no public listing opened). ICM-42688-P supply volatility reported 2026 (*unverified* [36]) — dual-source.

---

## 3. Placement: pelvis, torso, head, feet

### 3.1 The physics that decides it

A gyro measures angular rate of its own rigid frame — placement
changes little if the body were rigid. An accelerometer measures
specific force at its location:

  a_measured = a_CoM + α × r − ω²·r⊥ − g   (signs per convention)

where r is the offset from the CoM, α angular acceleration, ω angular
rate. Worked magnitudes (arithmetic; α = 20 rad/s², ω = 3 rad/s as a
brisk balance correction / stumble):

| Site | r from CoM (assumed) | α×r at 20 rad/s² | ω²r at 3 rad/s |
|---|---|---|---|
| Pelvis, near CoM | 0.09 m (Atlas offset [18]) | 1.8 m/s² (0.18 g) | 0.81 m/s² |
| Chest / upper torso | 0.30 m | 6.0 m/s² (0.61 g) | 2.7 m/s² |
| Head | 0.80 m | 16 m/s² (1.6 g) | 7.2 m/s² |
| Foot (swing) | ~1.0 m + leg motion | ≥20 m/s², plus swing accel | large |

Consequences:

- **Pelvis (primary balance IMU).** Closest to CoM, smallest lever-arm
  contamination, rigidly attachable to the pelvic skeleton, and the
  kinematic root link most estimators already use [18][19][27]. This
  is the published norm for a reason. Mount it on structure, aligned
  to the pelvis frame, with the offset surveyed to ~mm and entered in
  the estimator — Atlas's 9 cm offset is modelled, not ignored [18].
- **Torso/chest.** Acceptable if the pelvis is crowded, but in a body
  with a compliant spine the chest frame is *not* the pelvis frame;
  trunk flex becomes orientation error. Berkeley Humanoid's torso IMU
  works because the torso is one rigid link [21]. With an articulated
  spine, a chest IMU measures chest, and balance needs pelvis + a
  spine model. If fitted, treat it as a second segment IMU (trunk
  state for CAM), not a pelvis substitute.
- **Head.** Correct site for gaze stabilisation (the biological
  arrangement: vestibular organs in the skull, VOR latency ~7–15 ms
  secondary [39]) and for head-pose estimation; wrong site for
  balance — neck compliance + 0.8 m lever arm mean the head IMU
  reports head motion, from which pelvis state must be inferred
  through the neck/spine kinematics. iCub's head-only inertial sensor
  [25] reflects its cognitive-robotics priorities, not a balance
  optimum. Fit a head IMU for eyes/ears; do not balance on it.
- **Feet (one per foot).** Not for base state — for contact timing,
  foot orientation at touchdown, slip detection, and swing trajectory.
  Foot IMUs are the input to published IMU-only contact estimation
  [30][31] and to unsupervised contact learning (foot F/T + IMU
  windows) [32]. They live in the harshest shock environment (§6.1):
  choose ±32 g / ±4000 dps class parts (ICM-45686 [9]) or accept
  saturation-and-flag.
- **Shanks / thighs / upper arms (segment IMUs).** The human
  motion-capture arrangement (pelvis, head, arms, legs, feet — 12
  sites in one recent unified-encoder study, secondary [22]) buys
  segment orientation without trusting joint encoders through
  compliant transmissions. For a tendon/DEA body where joint angle ≠
  link angle under load, segment IMUs may be the *only* honest link
  orientation. Cost is synchronisation and calibration labour, not
  silicon (§7.5). Phase 1: provision wiring/mounts; populate pelvis
  + feet + head first.

### 3.2 Soft-body specifics

- **Never mount the balance IMU in soft tissue.** A compliant mount is
  a spring-mass system: f = (1/2π)√(k/m). For a 20 g IMU board,
  k = 500 N/m (soft silicone pad, assumed) resonates at ~25 Hz;
  k = 2,000 N/m at ~50 Hz; k = 10,000 N/m at ~113 Hz (arithmetic).
  Balance control bandwidth is ~10 Hz [18]; a 25 Hz mount resonance
  with low damping amplifies actuator/foot-strike vibration into the
  band the estimator trusts, and adds phase lag. Rigid mount to
  skeleton; if isolation is needed for shock, its resonance must be
  placed and damped deliberately (target >100 Hz or <5 Hz with
  modelling — the latter is a gimbal, not a pad).
- **Actuator vibration is a signal, then a contaminant.** Hydraulic
  Atlas needed notch filters at its 85 Hz pressuriser line [18].
  DEA drive (kHz-class ripple, *assumed from actuator family, not
  measured here*), tendon motor cogging, and foot-strike transients
  will each draw lines. Record raw spectra early (E4, §8) before
  choosing filter corners; anti-alias in the IMU (programmable LPF
  [3][7]), notch in the estimator only with measured frequencies.
- **Thermal:** calibrate at 35–37 °C operating temperature (§6.4).
- **Magnetic placement:** keep any magnetometer away from motors,
  high-current bus, and ferromagnetic structure, or omit it (§6.3).
  iCub's head compass was already compromised by robot structure
  [25]; a body with distributed electric actuation is worse.

### 3.3 How many IMUs, and redundancy

Published minimum: one pelvis/torso IMU [18][21]. Published useful:
pelvis + foot sensing (force or IMU) [18][30]. Aviation-style dual/
triple voting IMUs are now practical at MEMS size/power (dual/triple
configurations with voting logic, modules ~15×15 mm, <1.3 g, ~44 mA
in the cited example) [17] — for a 100 kg body that can fall on
people, **two dissimilar pelvis IMUs** (e.g. one consumer die + one
calibrated module, or two consumer dies on separate boards/buses)
with disagreement detection is cheap insurance against a single
solder joint, connector, or die failure taking balance with it.
Dissimilar parts also decorrelate temperature/vibration failure modes.
Recommended Phase 1 count: **2× pelvis (dissimilar), 1× per foot,
1× head = 5 IMUs**, mounts/wiring provisioned for shank/thigh pairs.

---

## 4. Fusion: from orientation filter to contact-aided estimation

| Approach | State estimated | Needs | Strengths | Limits | Open implementations / licence |
|---|---|---|---|---|---|
| Complementary filter | Orientation (roll/pitch; yaw if mag) | Gyro + accel (± mag) | Trivial, deterministic latency, no tuning beyond time constant | No bias state (basic form), no velocity/position, accel fooled by linear acceleration | ROS `imu_complementary_filter`, BSD [28] |
| Mahony (nonlinear complementary on SO(3)) | Orientation + gyro bias (PI form) | Gyro + accel (± mag) | Proven observer structure for low-cost IMUs [29]; bias learning | Still orientation-only | Implementations vary; check licence per repo |
| Madgwick | Orientation | Gyro + accel (± mag) | Single gain, embedded-friendly | Orientation-only; gradient step tuning | ROS `imu_filter_madgwick`, GPL following original [28]; x-io Fusion library, MIT (secondary listing) [28] |
| EKF (quaternion / error-state) | Orientation, velocity, position, biases | IMU + aiding (kinematics, GPS, vision…) | Covariance, multi-rate aiding, the humanoid workhorse [18][19] | Linearisation inconsistency if careless; tuning labour | ROS 2 `robot_localization` EKF/UKF, Apache-2.0 [26] — generic, no contact model |
| Contact-aided InEKF | Base pose/velocity, contact points, IMU biases | IMU + joint encoders + contact state | Log-linear error dynamics, trajectory-independent convergence domain, consistent observability; beat quaternion EKF on Cassie hardware [27] | Needs reliable contact detection (§5); yaw/position unobservable without exteroception [27] | `invariant-ekf` C++ library referenced by the authors [27]; licence *unverified in sources opened — check before use* |
| Pronto-style EKF + leg odometry | Base pose/velocity + drift-corrected localisation | IMU + kinematics + optional vision/LIDAR | Deployed on Atlas/Valkyrie/HyQ/ANYmal; 250–1,000 Hz proprioceptive thread [19] | Contact classification quality bounds it | Open-source ROS packages per the paper [19]; licence *unverified here* |
| Factor graph / smoothing (GTSAM) | Full trajectory, biases, landmarks | IMU preintegration + any factors | Relinearisation, loop closure, offline calibration; IMU preintegration on manifold [41] | Latency/compute for the inner balance loop; best as slow layer | GTSAM, BSD [41]; Basalt VIO, BSD-3 (secondary) [26]; OpenVINS MSCKF VIO, GPL-3.0 [26] |
| Learned state estimation | Velocity, contact, etc. from proprioception history | Training data / sim | Handles unmodelled compliance; Berkeley-style policies consume raw IMU + joints directly [21] | Verification, distribution shift; still needs the IMU hardware right | Project-specific |

Architecture: (1) inner contact-aided InEKF/Pronto EKF ≥250 Hz, no vision/mag; (2) independent Mahony sanity filter on 2nd pelvis IMU, disagreement flags fault; (3) outer factor-graph/EKF localisation 1–40 Hz for yaw/position, feeding footstep planning only [18][19][41].

---

## 5. Foot/ankle sensing interplay

| Modality | Measures | Published performance anchors | Failure modes |
|---|---|---|---|
| 6-axis F/T at ankle/foot | Full contact wrench, CoP, friction margin | iCub custom F/T in legs (hip–knee and ankle–foot), CAN ≤1 kHz [25]; Atlas 3-axis foot force, 575 N contact threshold, 20–30 N strike detection held >5 ms [18] | Cost (wrist-class ATI Mini45 listed ~US$2,499, ±145/±290 N, 7 kHz — *undersized for a 100 kg foot; price anchor only* [35]); impact damage; temperature drift, in-situ calibration needed [25] |
| Pressure insole / plantar array | Normal pressure distribution, CoP, gait events | CoP RMSE 8.0→3.2 mm as cells increase 2→7 (wearable study) [34]; optoelectronic insole CoP correlation ρ=0.96 vs force plate, heel-strike/toe-off median abs. error 0.06/0.04 s [33]; low-cost FSR insole + ANN: GRF RMSE 31 N, CoP RMSE 8.07 mm [34]; Tekscan F-Scan peak delays 20–30 ms vs force plate (cited in [33]) | No shear/friction info; hysteresis, drift, durability in a robot foot; event timing tens of ms — late for contact-aided EKF switching |
| Foot IMU only | Foot accel/gyro; contact inferred | Probabilistic IMU contact estimation assessed on Atlas/Talos/Go1 in simulation/real scenarios [30]; momentum-observer (no foot sensor) 98.44% sim / 77.12% hardware [31] | Inference, not measurement; slip vs contact ambiguity; needs training/thresholds per gait/surface |
| Joint torque / tendon force inference | Estimated contact force via Jacobian | Thresholding estimated contact forces is a standard approach; assumes body frame ≈ inertial and light legs — assumptions that fail on humanoids [31] | Model error exactly when dynamics are violent |
| Fused (F/T + IMU + kinematics) | Contact probability per DoF | Unsupervised fuzzy-clustering contact learning from foot F/T + IMU outperformed fixed thresholds in simulation on rough/slippery terrain (*simulation result*) [32] | Complexity; training data |

Sizing for the reference body: static load per foot standing is
~490 N (100 kg × 9.81 / 2, arithmetic); single-support walking peaks
of 1.2–1.5× body weight are a stated planning assumption, i.e.
~1.2–1.5 kN vertical, before stumble/impact factors. Any ankle F/T
must be rated in kN, not the ±290 N wrist class [35] — budget and
mass follow from that, and a custom strain-gauge ankle (iCub route
[25]) or a plantar pressure array + shear-estimating structure is
likely cheaper than catalogue 6-axis units at this scale (*cost
unverified; obtain quotes*).

Recommendation: **plantar pressure array (CoP + contact) + foot IMU
(timing/slip) + tendon-force-derived ankle torque estimate**, fused
into a contact probability for the InEKF; reserve a true 6-axis ankle
F/T for a later iteration if friction-margin estimation proves
necessary. Contact detection latency target ≤10 ms from force rise
(Atlas strike criterion resolves in >5 ms [18]); pressure-only event
timing at 40–60 ms median error [33] does not meet that alone — the
foot IMU's impact transient is the fast edge, pressure is the
confirmation.

---

## 6. Failure modes

### 6.1 Saturation in falls (range selection)

Head drop from 1.7 m reaches 5.8 m/s; stopping in 1/2/5/10 cm needs
~170/85/34/17 g average deceleration (arithmetic, §7). No ±16 g or
±32 g accelerometer measures that impact; it saturates, and the
question is whether it recovers cleanly and whether the estimator
knows. Gyro: a falling body rotating about the feet reaches
ω ≈ √(2g(1−cosθ)/L)-class rates — order 100–300 dps at impact for
L≈1 m (arithmetic estimate), inside ±500 dps; a head-first tumble or
limb flail can exceed ±2000 dps locally (*unverified; measure in
drop tests, E6*). Selection:

- Pelvis: ±16 g / ±1000–2000 dps (consumer) or ±40 g (ADIS16470/16547
  class [13][15]). Saturation during the fall itself is acceptable
  *if* flagged (rail detection) and the estimator coasts on gyro +
  kinematics; saturation during normal walking is not.
- Feet: ±32 g / ±4000 dps class (ICM-45686 [9]) — heel strike and
  toe stub are routine shocks.
- Head: ±16–32 g; its job after impact is fall confirmation and
  damage assessment, not precision.
- Shock survival (die alive afterwards) is a separate spec from
  range: 10,000–20,000 g class claims appear for BMI088/ICM-45686 in
  secondary summaries [6][9] — verify in datasheet before relying.

### 6.2 Vibration and rectification

Vibration rectification error (VRE) turns zero-mean vibration into a
DC bias: published coefficients include gyro 0.001 °/s/g² and
vibration-induced noise 0.072 °/s rms per g rms for a calibrated
industrial IMU [40]. At 2 g rms vibration (assumed), that is
0.004 °/s rectified bias (14 °/hr equivalent) — larger than the same
part's 8 °/hr bias instability [40]. Consumer parts rarely publish
VRE [14]; BalancedGyro-class parts claim improved out-of-band
vibration immunity [9] (*vendor claim*). In a soft body, vibration is
also *filtered* by tissue — differently at each site, which corrupts
multi-IMU consistency checks unless mounts are rigid (§3.2).

### 6.3 Magnetic heading indoors

Earth field is ~25–65 µT (secondary [42]); structural steel, rebar,
motors, and high-current wiring distort it in magnitude and direction
over metre scales, and hard/soft-iron effects bias any compass
[42]. iCub's compass was already "quite noisy and in practice of
scarce utility, probably because of interference with the mechanical
structure" [25]. Conclusion: **no magnetometer in the balance or
heading-critical path.** If fitted at all (head or pelvis, far from
drives), use it as a slow, gated, sanity-checked yaw hint outdoors,
with field-magnitude/dip-angle rejection — and expect to reject it
indoors most of the time. Yaw comes from contact-aided odometry +
vision/LIDAR localisation (§4), accepting drift between corrections.

### 6.4 Temperature drift in a warm body

Gyro TCO examples: BMI270 ±0.02 dps/K [3], BMI323 ±0.04 dps/K [5],
ICM-42688-P ±0.005 dps/°C [8], LSM6DSV ±0.006 dps/°C [11]. A 12 K
warm-up (25 °C bench → 37 °C body core) therefore shifts zero-rate by
0.06–0.48 dps depending on part — 3.6–28.8 °/min if uncorrected
(arithmetic). Mitigations, all cheap: calibrate at operating
temperature; log IMU die temperature (on-chip sensors are standard
[5]) and fit per-unit TCO; keep the estimator's bias states active
with temperature as a known input; prefer low-TCO parts for the
pelvis (ICM-42688-P / LSM6DSV class) and accept high-TCO parts only
where bias is continuously re-estimated (feet). The warm body is
actually an ally once soaked: a body held at 35–37 °C is a thermostat,
and bias stability at constant temperature is the datasheet condition
[13][15]. Cold-start behaviour (first 10–30 min, *duration assumed —
measure, E2*) is the risk window: restrict dynamic manoeuvres or
widen estimator process noise until die temperature settles.

### 6.5 Estimator-specific failures

- **Contact misclassification** injects false kinematic corrections —
  the InEKF's strength (contact points in state [27]) is also its
  exposure. Gate corrections by contact probability (§5), not binary
  state, where possible.
- **Bias-state divergence during flight / both-feet-off** (jump,
  fall): no contact correction exists; covariance must grow honestly
  and control must degrade gracefully.
- **Timestamp misalignment** between IMU, encoders, and foot sensors:
  at 3 rad/s, 1 ms skew is 0.17° of orientation mismatch (arithmetic).
  Hardware sync / timestamping (BMI270 sensortime <40 µs class [4];
  external clock options [7]) beats software arrival stamps.
- **Yaw unobservability** mistaken for yaw accuracy [27]: publish
  covariance to the planner; do not let footstep planning trust a
  drifted heading.

---

## 7. Worked numbers

Assumptions stated once: g = 9.81 m/s²; reference CoM height
z₀ = 0.99 m (≈1 m for round numbers); step time 0.4 s; foot length
0.25 m. All results are arithmetic from these + cited datasheet
values.

### 7.1 Time constants and fall budget

ω = √(g/z₀), τ = 1/ω:

| Body | Height | z₀ (assumed) | ω (rad/s) | τ (ms) | Error-doubling time ln2/ω (ms) |
|---|---|---|---|---|---|
| Small | 1.4 m | 0.77 m | 3.57 | 280 | 194 |
| Reference | 1.8 m | 0.99 m | 3.15 | 318 | 220 |
| Large | 2.7 m | 1.49 m | 2.57 | 389 | 270 |

Smaller bodies fall faster in normalised terms — the 1.4 m variant
needs ~15% lower latency than the reference for the same phase
margin; the 2.7 m variant gains ~22% time but its capture-point
excursions and impact energies scale up (mass scaling is covered in
`scaling-laws-body-size.md`). Angle growth under LIP dynamics,
θ(t) ≈ θ₀·cosh(ωt): ×2 in 420 ms, ×5 in 732 ms, ×10 in 956 ms
(z₀ = 1 m). A 50 ms sensing+estimation delay therefore costs a factor
cosh(3.13×0.05) ≈ 1.012 — negligible growth, but 50 ms is 16% of τ of
*phase* in the correction loop, which is what destabilises controllers.
Hence the ≤10 ms end-to-end target in §1.2 (3% of τ), with estimator
output ≥250 Hz so discretisation adds ≤4 ms.

### 7.2 Required gyro bandwidth and rate

Balance-relevant angular motion: postural sway <1 Hz, step-frequency
content 1–2 Hz, stumble transients and foot-strike ringing to tens of
Hz. A gyro low-pass corner at 50–100 Hz with ODR 500–1,000 Hz keeps
group delay in the low-ms range for typical 2nd-order filters
(*filter-dependent; measure, E3*) while rejecting actuator lines
above the corner. Every part in §2.2 offers programmable bandwidth
covering this (BMI270 gyro 11–751 Hz [3]; ICM-42688-P LPF 5–500 Hz
below 1 kHz ODR [8]). Noise at 50 Hz bandwidth: ICM-42688-P
2.8×√50 ≈ 20 mdps rms; BMI270 7×√50 ≈ 50 mdps rms; ADIS16545-1
1.6×√50 ≈ 11 mdps rms. Against balance angular rates of
10–100 dps, all are >46 dB below signal. **Bandwidth/latency, not
noise, is the gyro selection criterion.**

### 7.3 Angle error growth between contact corrections

Bias-instability drift over one 0.4 s step and over 60 s standing
(arithmetic; bias in °/hr × t):

| Source | Bias | 0.4 s | 10 s | 60 s |
|---|---|---|---|---|
| ADIS16545-1 in-run stability [15] | 0.5 °/hr | 0.00006° | 0.0014° | 0.008° |
| ADIS16505-1 [43] | 2.3 °/hr | 0.0003° | 0.006° | 0.038° |
| ADIS16470 [13] | 8 °/hr | 0.0009° | 0.022° | 0.13° |
| Consumer, assumed 20 °/hr class [17] | 20 °/hr | 0.002° | 0.056° | 0.33° |
| Uncalibrated zero-rate offset [3][8] | 0.5 dps = 1800 °/hr | 0.20° | 5.0° | 30° |

Reading: with power-on calibration + online bias estimation, *any*
part in §2 holds roll/pitch to ≪0.1° between steps; gravity + contact
corrections bound it thereafter. The calibrated-module premium shows
up in yaw over minutes and in warm-up behaviour, not in step balance.
Accel noise as tilt: 65 µg/√Hz at 10 Hz bandwidth = 0.21 mg rms ≈
0.012° static tilt noise; 160 µg/√Hz (BMI270) ≈ 0.029°. Static tilt
accuracy is instead set by offset/alignment: ±20 mg zero-g [3] is
1.15° if uncalibrated; ±0.5° package alignment [4] is 0.5° until
calibrated out. **Calibration procedure quality is the accuracy
spec.**

### 7.4 Capture-point error budget (reference body)

δξ contributions (arithmetic): velocity error 0.05 m/s → 1.6 cm;
tilt error 0.5° → CoM horizontal offset error z₀·sinθ ≈ 0.87 cm;
1° → 1.7 cm; timestamp skew 5 ms at CoM velocity 1 m/s → 0.5 cm.
Root-sum-square of (0.05 m/s, 0.5°, 5 ms) ≈ 1.9 cm — inside a 25 cm
foot with margin, provided errors are *random*, not systematic.
Systematic tilt bias (misalignment, warm-up TCO) shifts every step
the same way and is the dangerous term; hence dissimilar dual pelvis
IMUs + stillness recalibration opportunities (standing, sitting,
charging) in the operating concept.

### 7.5 Costed BOM: pelvis + feet + head (Phase 1)

Single-unit / breakout-class pricing from §2.4; board, connector, and
harness allowances are stated estimates, not quotes.

| Item | Qty | Unit (US$) | Line (US$) | Basis |
|---|---|---|---|---|
| Pelvis primary IMU board (ICM-42688-P or LSM6DSV16X class) | 1 | 25 | 25 | Breakout listings [37] |
| Pelvis secondary IMU board (dissimilar: BMI270/BMI323 class) | 1 | 25 | 25 | Same class, estimated |
| Foot IMU boards (ICM-45686 class, ±32 g) | 2 | 25 | 50 | Estimated at breakout class |
| Head IMU board | 1 | 25 | 25 | Estimated |
| Rigid island PCBs, locking connectors, harness, mounts | 1 set | 40 | 40 | Estimate |
| **Consumer-tier total** | | | **~165** | |
| Alternative: ADIS16470 pelvis module instead of primary board | 1 | 456–548 | +~430–520 vs above | Distributor listings [38] |
| Plantar pressure arrays (2) + readout | 1 set | — | *unverified — quote required* | §5 |
| Ankle 6-axis F/T (kN class, if later adopted) | 2 | — | *unverified; wrist-class anchor US$2,499 ea. is undersized* [35] | §5 |

Power: consumer IMUs draw 0.42–0.88 mA each [7][9][11] — five IMUs
under ~5 mW total at 3.3 V (arithmetic), negligible against body
power/thermal budgets. A 140 mA calibrated module [17] is ~0.46 W —
still small, but it is a local heat source inside the pelvis; place
it away from temperature-sensitive structure and count it in the
thermal model.

---

## 8. Recommendation for Phase 1, gaps, experiments

### 8.1 Phase 1 recommendation

1. **Hardware:** 5 IMUs as §3.3 — dual dissimilar pelvis (one
   low-TCO consumer die, ICM-42688-P/LSM6DSV class [7][11]; one
   BMI270/BMI323 class [3][5]), ICM-45686-class feet [9], consumer
   head IMU. Rigid skeleton mounts, surveyed offsets, hardware
   timestamps, SPI buses (I²C at 400 kHz–1 MHz is marginal for
   multi-IMU 500 Hz+ streams; SPI 10–24 MHz is specified on these
   parts [5][7]). Provision segment-IMU mounts/wiring.
   Defer the calibrated module until E2/E4 data show whether bias/
   vibration actually limit performance; the footprint decision can
   reserve pelvis volume for an ADIS-class module (47×44×14 mm for
   ADIS16545 [15]) without populating it.
2. **Ranges/ODR:** pelvis ±16 g / ±1000 dps, ODR 1 kHz, LPF ~100 Hz;
   feet ±32 g / ±4000 dps, ODR 1 kHz; head ±16 g / ±1000 dps,
   ODR 500 Hz–1 kHz for gaze. Rail/saturation flags in firmware.
3. **Estimator:** contact-aided InEKF (evaluate `invariant-ekf`
   licence first [27]) or Pronto-style EKF [19] at ≥250 Hz;
   independent Mahony sanity filter on the second pelvis IMU;
   factor-graph outer layer (GTSAM, BSD [41]) when vision/LIDAR
   localisation arrives. No magnetometer in any balance path.
4. **Contact:** plantar pressure + foot IMU fusion → contact
   probability + CoP (§5); tendon-force ankle-torque estimate as a
   third vote.
5. **Calibration regime:** power-on stillness bias capture; per-unit
   temperature-coefficient fit over 20–40 °C; six-position accel +
   alignment calibration on a rigid fixture; opportunistic
   recalibration when standing/sitting still; calibration data
   versioned with the body, not the board.

### 8.2 Gaps (G1..)

- **G1.** No published IMU model/rate/latency for current commercial
  humanoids (Atlas electric, Digit, H1/G1) in sources opened —
  competitive benchmarking is architecture-level only.
- **G2.** Consumer-part in-run bias instability and VRE are largely
  unpublished [14]; Phase 1 parts must be characterised in-house
  (Allan deviation, vibration table) before estimator tuning is
  trusted.
- **G3.** `invariant-ekf` and Pronto licences unverified in sources
  opened; verify before any code adoption.
- **G4.** Foot-IMU contact-detection accuracy on a compliant,
  soft-soled foot (vs rigid robot feet [30][31]) is unknown;
  pressure-array durability/hysteresis under 100 kg cyclic load is
  unquantified here.
- **G5.** Actuator vibration spectrum of the actual body (DEA drive,
  tendon motors, pumps if any) is unmeasured; notch/filter design
  waits on E4.
- **G6.** Fall-impact gyro/accel peaks at pelvis/head/feet for this
  body mass and compliance are estimates (§6.1), not measurements.
- **G7.** Segment-IMU benefit through compliant transmissions is
  argued (§3.1), not demonstrated for this actuator family.
- **G8.** Long-duration yaw drift with contact-aided odometry alone
  (no vision) on this body: unmeasured; sets how often outer-layer
  correction must run.

### 8.3 Cheap bench experiments (E1..)

- **E1. Allan deviation, candidate parts.** Two each of pelvis
  candidates, 2 hr static log at 1 kHz, room + 37 °C chamber
  (insulated box + heater). Output: bias instability, ARW, warm-up
  curve. Cost: boards + time. Closes G2 (partially).
- **E2. Warm-up drift.** Cold start at 20 °C into a 37 °C enclosure;
  log zero-rate vs die temperature; fit TCO per unit; measure time
  to settle within 0.01 dps. Closes §6.4 duration assumption.
- **E3. Latency chain.** IMU on a pendulum / rotary stage with an
  optical index; measure sample→host→estimator-output delay vs LPF
  corner and ODR. Verify ≤10 ms budget (§7.1).
- **E4. Vibration survey.** IMUs rigid-mounted to actuator test rigs
  (DEA stack, tendon drive) and to a foot-strike drop rig; spectra
  to 1 kHz; identify lines, measure rectified bias vs vibration
  level. Closes G5, informs §6.2.
- **E5. Soft-mount resonance.** Same IMU on rigid plate vs silicone
  pads of graded stiffness; swept sine / tap test; confirm §3.2
  resonance arithmetic and damping. 
- **E6. Drop / saturation.** Instrumented dummy pelvis/head/foot
  drops from 0.5/1.0/1.7 m onto mats of graded compliance; record
  peak g/dps, saturation duration, recovery, offset shift after
  impact. Closes G6, validates range choices (§6.1).
- **E7. Contact detection bake-off.** Foot rig with force plate
  ground truth: pressure array vs foot IMU vs fused; report
  latency + accuracy vs Atlas-style thresholds [18] and published
  insole errors [33][34]. Closes G4.
- **E8. Estimator replay.** Log IMU + encoders + contact on a
  push-recovery rig (inverted-pendulum cart or tethered leg);
  replay through complementary vs EKF vs InEKF; score capture-point
  error and latency. De-risks §4 before a full body exists.
- **E9. Magnetic survey.** Magnetometer walk-around of actuator rigs
  and a steel-framed room; map field magnitude/direction deviation.
  Expected result: confirms §6.3 exclusion with local numbers.

---

## Sources

[1] https://algorithm.tamnd.com/capture-point/
[2] https://compendium-01j.pages.dev/Engineering-and-Robotics/Robotics/humanoid-balance
[3] https://www.bosch-sensortec.com/en/products/motion-sensors/imus/bmi270
[4] https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/datasheet/core/K128%20CoreS3/BMI270.PDF
[5] https://www.bosch-sensortec.com/en/products/motion-sensors/imus/bmi323
[6] https://pcbsync.com/bmi088/
[7] https://mosaic-component-datasheets.s3.eu-north-1.amazonaws.com/9/TDK_Invensense-ICM-42688P.pdf
[8] https://opulion.dev/parts/icm-42688-p
[9] https://pcbsync.com/icm-45686/
[10] https://www.embedr.app/datasheets/ds_9d14a98259112bb90f5e
[11] https://pcbsync.com/lsm6dsvtr/
[12] https://www.st.com/content/dam/ces23/pdf/new-imu-presentation-ces-2023.pdf
[13] https://media.ic-find.com/datasheets/245e5f76d493dde1f17910a87fe283cf.pdf
[14] https://hlcpcb.com/imu-selection-guide/
[15] https://www.analog.com/media/en/technical-documentation/data-sheets/adis16545-adis16547.pdf
[16] https://motionlab.kaist.ac.kr/wp-content/uploads/2017/06/2013_AURO_OGL.pdf
[17] https://www.analog.com/en/resources/technical-articles/game-of-drones-part-1.html
[18] https://pmc.ncbi.nlm.nih.gov/articles/PMC6015814/
[19] https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00068/pdf
[20] https://ia601005.us.archive.org/17/items/arxiv-1402.5450/1402.5450.pdf
[21] https://peasant98.github.io/digest/2407.21781/
[22] https://vnrobo.com/en/blog/berkeley-humanoid-lite-build-guide
[23] https://robotics.dinno.be/docs-unitree-g1.html
[24] https://dexorarobotics.com/blog/humanoid-robot-sensor-stack
[25] https://citeseerx.ist.psu.edu/document?doi=d62e49dc039e3871f16d091b2bc4a61df2c1c7ff&repid=rep1&type=pdf
[26] https://index.ros.org/p/robot_localization/
[27] https://arxiv.org/abs/1904.09251
[28] https://hysenlabs.com/projects/ccnyroboticslab-imu-tools
[29] https://www.mikrocontroller.net/attachment/197058/2007_Mahony.etal_TAC-06-396_v3.pdf
[30] https://arxiv.org/pdf/2303.00538
[31] https://arxiv.org/html/2412.03462v1
[32] https://lacuna.dev.tiptreesystems.com/work/unsupervised-contact-learning-for-humanoid-estimation
[33] https://robolab.si/wp-content/uploads/Publication/Pages/2020/20_Munih_sensors.pdf
[34] https://pmc.ncbi.nlm.nih.gov/articles/PMC5080789/
[35] https://www.roboticscenter.ai/blog/force-torque-sensing
[36] https://www.sci-tech-today.com/stats/drone-chips-statistics/
[37] https://www.sparkfun.com/mikroe-6dof-imu-14-click-sen-18783.html
[38] http://www.findchips.com/search/164701JT
[39] https://unseel.com/biology/vestibular-system
[40] https://www.mouser.com/datasheet/2/1083/3dm_gx5_10_datasheet_8400_0095_rev_l-2399720.pdf?srsltid=AfmBOoqQ6bS4p6UqPZx82HmHJU1lqNq3-WvjQL5cIVToT5za4f_-KqHR
[41] https://github.com/borglab/gtsam
[42] https://lacuna.tiptreesystems.com/direction/indoor-magnetic-interference/rdr_af50860c164e4d3e83a5a514837bbc00
[43] https://media.ic-find.com/datasheets/fe82c5f72d5eb1f31c0dee55644794a6.pdf
