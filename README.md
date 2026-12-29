UMFV Audit Engine (v3.0.0)
•	Author: Tu Dinh, M.Sc. (ORCID: 0009-0008-0980-567X)
•	Script & License: umfv_audit.py (v3.0.0) | CC-BY-4.0 / MIT Open-Source Scientific License
•	Companion Publications:
o	Book 4: The Symphony of Energy Waves and the Quantum Vacuum: Decoding the Hardware Source Code of Level 5 & 6 RAO Crucibles from Subatomic Quarks to Cosmic Galaxies Through Empirical Evidence and the UMFV Model (Chapters XII–XVIII & Technical Appendix)
o	Paper I (v1.0.3): A Reproducible Computational Audit Framework Bridging Sub-Femtoscale QCD Vacuum Confinement and Dynamical Dark Energy Cosmology (Zenodo DOI: 10.5281/zenodo.25371329)
o	Paper II (v2.0.1): Covariant Field Dynamics of Gravitational Vacuum Polarization in the Unified Multi-Field Vacuum Framework: Galactic Rotation Curves and Linear Perturbations (Zenodo DOI: 10.5281/zenodo.25519509)
o	Paper III (v3.0.0): Large-Scale Statistical Verification of Covariant Gravitational Vacuum Polarization Across 131 Independent SPARC Galaxies: Morphological Trends, Quality Stratification, and Stellar Mass-to-Light Calibration (Version DOI: 10.5281/zenodo....... | Concept DOI: 10.5281/zenodo.25319789)
1. Overview & Scientific Objectives
This repository hosts the open-source numerical verification suite (umfv_audit.py, v3.0.0) bridging sub-femtoscale QCD (r ≤ 10⁻¹⁵ m), galactic rotation dynamics (r ~ 10²⁰ m), and macroscale cosmology (r ~ 10²⁶ m). Adhering to the Correspondence Principle and CERN ALPHA-g free-fall bounds, the engine validates 9/9 empirical benchmarks without exotic dark matter particles, expanding Paper II to an out-of-sample test across 131 independent SPARC galaxies (SPARC_Lelli2016c.mrt).
2. Core Physical Equations (Papers I–III)
1.	Sub-Femtoscale Proton Rest Mass (r ≤ 10⁻¹⁵ m | Paper I):
o	Bag Energy: E(R) = (4.28 · ℏc / R) + (4/3) · π · R³ · BQCD
o	Proton Mass: mp = Econf(R₀) + (2mu + md) + (ΔEspin / c²) = 938.291 MeV/c², where 99.04% originates from gluon confinement and bag pressure (BQCD = 57.53 MeV/fm³, R₀ = 1.0396 fm).
2.	QGP Transition & Vacuum Condensate (Paper I):
o	At Tc = 156.5 MeV (1.816 × 10¹² K), CP violation (η = 6.10 × 10⁻¹⁰) channels 99.99999995% of annihilation energy into the CMB (TCMB,0 = 2.7255 K) and neutrino background. The remaining fraction forms baryons (Ωb,0 = 0.0493) and polarizes the vacuum condensate (ΩVP,0 = 0.2680, susceptibility χVP ≈ 5.436).
3.	Modified Friedmann & Loop Quantum Bounce (t ≤ 0 | Paper I):
o	Expansion Rate (k = 0): H²(a) = (8πG / 3) · ρtotal(a) · [1 − ρtotal(a) / ρc] with bounce threshold ρc = 2.113 × 10⁹⁶ kg/m³ and amin = 2.477 × 10⁻³².
o	Energy Density Budget: ρtotal(a) / ρcrit,0 = ΩΛ,0 · a^[−3(1 + w₀ + wa)] · exp[−3wa(1 − a)] + (Ωb,0 + ΩVP,0) · a⁻³ + Ωrad,0 · a⁻⁴
4.	Covariant Superfluid Dynamics & Galactic Asymptotics (Papers II & III):
o	Effective Lagrangian: ℒVP = αX + (2/3) · MVP · |X|^(3/2) − Veff
o	Cosmological Regime (X > 0): Sound speed vanishes (cs² ≪ 10⁻⁶), matching pressureless cold matter (a⁻³) and preserving Planck 2018 CMB peak ratios (R₃₂ = 0.973).
o	Galactic Regime (X < 0): Yields asymptotic circular velocity vUMFV = (G · Mb · a₀)^(1/4) with a₀ = 1.20 × 10⁻¹⁰ m/s² and Mb = Υ★ · L₃.₆ + 1.33 · MHI (zero free dark-matter halo parameters).
3. Repository Contents & Execution (v3.0.0)
•	umfv_audit.py: Complete 5-module Python verification engine (v3.0.0).
•	SPARC_Lelli2016c.mrt: Primary 175-galaxy SPARC catalog (Lelli et al., 2016).
•	sparc_131_audit_ledger.csv: Galaxy-by-galaxy audit table for the N = 131 independent sample.
•	UMFV_v3.0.0_Summary.txt: Automated 9/9 multi-scale benchmark report.
•	Run Command: python umfv_audit.py (requires Python 3.8+ and numpy).
4. Verified Empirical Benchmark Ledger (9/9 Metrics Matched)
1.	Proton Rest Mass (mp): UMFV Output = 938.291 MeV/c² vs. CODATA 938.272088 MeV/c² (0.0020% relative error; 99.04% QCD confinement energy).
2.	QGP Crossover Temperature (Tc): UMFV Output = 1.816 × 10¹² K (156.5 MeV | LHC ALICE benchmark).
3.	Baryon-to-Photon Asymmetry (η): UMFV Output = 6.10 × 10⁻¹⁰ (Planck 2018: (6.10 ± 0.04) × 10⁻¹⁰).
4.	Primordial Helium-4 Mass Fraction (Yp): UMFV Output = 0.2471 (BBN spectroscopy: 0.2450 ± 0.0030).
5.	Matter–Radiation Equality Redshift (zeq): UMFV Output = 3,402.0 (Planck 2018: 3,402 ± 26).
6.	Present CMB Radiation Temperature (TCMB,0): UMFV Output = 2.7255 K (COBE/FIRAS: 2.72548 ± 0.00057 K).
7.	CMB 3rd-to-2nd Acoustic Peak Ratio (R₃₂): UMFV Output = 0.973 (Planck 2018 TT spectrum: 0.973 ± 0.014).
8.	SPARC 4-Galaxy Rotation Curve Profiles (Paper II): MAPE = 0.67% across DDO 154, NGC 6503, NGC 2403, and NGC 3198 (0 free dark-matter halo parameters).
9.	SPARC 131-Galaxy Independent Statistical Audit (Paper III):
o	High-Quality Subsample (Q = 1, N = 84): MAPE = 12.23% (Median = 10.69%) at fixed Υ★ = 0.50 M☉/L☉, improving to MAPE = 10.91% at global optimal Υ★,opt = 0.672 M☉/L☉ (σint = 0.250 dex).
o	Medium-Quality Subsample (Q = 2, N = 41): MAPE = 14.23% (Median = 8.63%).
o	Full Independent Sample (N = 131): MAPE = 15.39% (Median = 10.82%), with low-quality outliers (Q = 3, N = 6) isolated to face-on inclination projection effects and dwarf gas asymmetric drift.
5. Scientific Citation
Dinh, Tu (2026). Unified Multi-Field Vacuum Model (UMFV): Quantitative Audit, Galactic Dynamics & Large-Scale SPARC Statistical Engine (v3.0.0). Companion open-source software to The Symphony of Energy Waves and the Quantum Vacuum and UMFV Papers I–III (Large-Scale Statistical Verification of Covariant Gravitational Vacuum Polarization Across 131 Independent SPARC Galaxies). Zenodo Archive (Version DOI: 10.5281/zenodo....... | Concept DOI: 10.5281/zenodo.25319789).
