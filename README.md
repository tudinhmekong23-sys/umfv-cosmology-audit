Part 1: Header & Scientific Overview (README.md v3.0.0)
•	Title: UMFV Audit Engine (v3.0.0)
•	Author: Tu Dinh, M.Sc. (ORCID: 0009-0008-0980-567X)
•	Script & License:
umfv_audit.py (v3.0.0) | CC-BY-4.0 / MIT Open-Source Scientific License
•	Companion Publications:
o	Book 4: The Symphony of Energy Waves and the Quantum Vacuum: Decoding the Hardware Source Code of Level 5 & 6 RAO Crucibles from Subatomic Quarks to Cosmic Galaxies Through Empirical Evidence and the UMFV Model (Chapters XII–XVIII & Technical Appendix)
o	Paper I (v1.0.3): A Reproducible Computational Audit Framework Bridging Sub-Femtoscale QCD Vacuum Confinement and Dynamical Dark Energy Cosmology (Zenodo DOI: 10.5281/zenodo.25371329)
o	Paper II (v2.0.1): Covariant Field Dynamics of Gravitational Vacuum Polarization in the Unified Multi-Field Vacuum Framework: Galactic Rotation Curves and Linear Perturbations (Zenodo DOI: 10.5281/zenodo.25519509)
o	Paper III (v3.0.0): Large-Scale Statistical Verification of Covariant Gravitational Vacuum Polarization Across 131 Independent SPARC Galaxies: Morphological Trends, Quality Stratification, and Stellar Mass-to-Light Calibration (Version DOI: 10.5281/zenodo....... | Concept DOI: 10.5281/zenodo.25319789)
I. Overview & Scientific Objectives
This repository hosts the open-source numerical verification suite (umfv_audit.py, v3.0.0) bridging sub-femtoscale QCD (r <= 10^-15 m), galactic rotation dynamics (r ~ 10^20 m), and macroscale cosmology (r ~ 10^26 m). Adhering to the Correspondence Principle and CERN ALPHA-g free-fall bounds, the engine validates 9/9 empirical benchmarks without exotic dark matter particles, expanding Paper II to an out-of-sample test across 131 independent SPARC galaxies (SPARC_Lelli2016c.mrt).
Part 2: Core Equations & Repository Contents (README.md v3.0.0)
II. Core Physical Equations (Papers I–III)
1.	Sub-Femtoscale Proton Rest Mass (r <= 10^-15 m | Paper I):
o	Bag Energy: E(R) = (4.28 * hbar * c / R) + (4/3) * pi * R^3 * B_QCD
o	Proton Mass: m_p = E_conf(R_0) + (2*m_u + m_d) + (Delta_E_spin / c^2) = 938.291 MeV/c^2, where 99.04% originates from gluon confinement and bag pressure (B_QCD = 57.53 MeV/fm^3, R_0 = 1.0396 fm).
2.	QGP Transition & Vacuum Condensate (Paper I):
o	At T_c = 156.5 MeV (1.816 * 10^12 K), CP violation (eta = 6.10 * 10^-10) channels 99.99999995% of annihilation energy into the CMB (T_CMB,0 = 2.7255 K) and neutrino background. The remaining fraction forms baryons (Omega_b,0 = 0.0493) and polarizes the vacuum condensate (Omega_VP,0 = 0.2680, susceptibility chi_VP ~ 5.436).
3.	Modified Friedmann & Loop Quantum Bounce (t <= 0 | Paper I):
o	Expansion Rate (k = 0): H^2(a) = (8*pi*G / 3) * rho_total(a) * [1 - rho_total(a) / rho_c] with bounce threshold rho_c = 2.113 * 10^96 kg/m^3 and a_min = 2.477 * 10^-32.
o	Energy Density Budget: rho_total(a) / rho_crit,0 = Omega_L,0 * a^[-3*(1 + w_0 + w_a)] * exp[-3*w_a*(1 - a)] + (Omega_b,0 + Omega_VP,0) * a^-3 + Omega_rad,0 * a^-4
4.	Covariant Superfluid Dynamics & Galactic Asymptotics (Papers II & III):
o	Effective Lagrangian: L_VP = alpha * X + (2/3) * M_VP * |X|^(3/2) - V_eff
o	Cosmological Regime (X > 0): Sound speed vanishes (c_s^2 << 10^-6), matching pressureless cold matter (a^-3) and preserving Planck 2018 CMB peak ratios (R_32 = 0.973).
o	Galactic Regime (X < 0): Yields asymptotic circular velocity v_UMFV = (G * M_b * a_0)^(1/4) with a_0 = 1.20 * 10^-10 m/s^2 and M_b = Upsilon_star * L_3.6 + 1.33 * M_HI (zero free dark-matter halo parameters).
III. Repository Contents & Execution (v3.0.0)
•	umfv_audit.py: Complete 5-module Python verification engine (v3.0.0).
•	SPARC_Lelli2016c.mrt: Primary 175-galaxy SPARC catalog (Lelli et al. 2016).
•	sparc_131_audit_ledger.csv: Galaxy-by-galaxy audit table for the N = 131 independent sample.
•	UMFV_v3.0.0_Summary.txt: Automated 9/9 multi-scale benchmark report.
•	Run Command: python umfv_audit.py (requires Python 3.8+ and numpy).
Part 3: Benchmark Ledger & Scientific Citation (README.md v3.0.0)
IV. Verified Empirical Benchmark Ledger (9/9 Metrics Matched)
1.	Proton Rest Mass (m_p): UMFV Output = 938.291 MeV/c^2 vs. CODATA 938.272088 MeV/c^2 (0.0020% relative error; 99.04% QCD confinement energy).
2.	QGP Crossover Temperature (T_c): UMFV Output = 1.816 * 10^12 K (156.5 MeV | LHC ALICE benchmark).
3.	Baryon-to-Photon Asymmetry (eta): UMFV Output = 6.10 * 10^-10 (Planck 2018: (6.10 +/- 0.04) * 10^-10).
4.	Primordial Helium-4 Mass Fraction (Y_p): UMFV Output = 0.2471 (BBN spectroscopy: 0.2450 +/- 0.0030).
5.	Matter–Radiation Equality Redshift (z_eq): UMFV Output = 3,402.0 (Planck 2018: 3,402 +/- 26).
6.	Present CMB Radiation Temperature (T_CMB,0): UMFV Output = 2.7255 K (COBE/FIRAS: 2.72548 +/- 0.00057 K).
7.	CMB 3rd-to-2nd Acoustic Peak Ratio (R_32): UMFV Output = 0.973 (Planck 2018 TT spectrum: 0.973 +/- 0.014).
8.	SPARC 4-Galaxy Rotation Curve Profiles (Paper II): MAPE = 0.67% across DDO 154, NGC 6503, NGC 2403, and NGC 3198 (0 free dark-matter halo parameters).
9.	SPARC 131-Galaxy Independent Statistical Audit (Paper III):
o	High-Quality Subsample (Q = 1, N = 84): MAPE = 12.23% (Median = 10.69%) at fixed Upsilon_star = 0.50 M_sun/L_sun, improving to MAPE = 10.91% at global optimal Upsilon_star_opt = 0.672 M_sun/L_sun (sigma_int = 0.250 dex).
o	Medium-Quality Subsample (Q = 2, N = 41): MAPE = 14.23% (Median = 8.63%).
o	Full Independent Sample (N = 131): MAPE = 15.39% (Median = 10.82%), with low-quality outliers (Q = 3, N = 6) isolated to face-on inclination projection effects and dwarf gas asymmetric drift.
V. Scientific Citation (Cập nhật đồng bộ cuối file README.md v3.0.0)
Dinh, Tu (2026). Unified Multi-Field Vacuum Model (UMFV): Quantitative Audit, Galactic Dynamics & Large-Scale SPARC Statistical Engine (v3.0.0). Companion open-source software to The Symphony of Energy Waves and the Quantum Vacuum and UMFV Papers I–III (Large-Scale Statistical Verification of Covariant Gravitational Vacuum Polarization Across 131 Independent SPARC Galaxies). Zenodo Archive (Version DOI: 10.5281/zenodo....... | Concept DOI: 10.5281/zenodo.25319789).
