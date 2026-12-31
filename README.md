Unified Multi-Field Vacuum (UMFV) — Full 175-Galaxy SPARC Bayesian MCMC Engine (v6.0.0)
•	Author: Tu Dinh, M.Sc. (ORCID: 0009-0008-0980-567X)
•	Primary Executable Script: umfv_audit.py (v6.0.0)
•	Repository & License: github.com | CC-BY-4.0 / MIT Open-Source Scientific License
•	Companion Publications & Complete Series Archive (Concept DOI: 10.5281/zenodo.25319789):
o	Companion Book: The Symphony of Energy Waves and the Quantum Vacuum: Decoding the Hardware Source Code of Level 5 & 6 RAO Crucibles from Subatomic Quarks to Cosmic Galaxies Through Empirical Evidence and the UMFV Model (Chapters XII–XVIII & Appendices I–III)
o	Paper I (v1.0.3): A Reproducible Computational Audit Framework Bridging Sub-Femtoscale QCD Vacuum Confinement and Dynamical Dark Energy Cosmology — Zenodo DOI: 10.5281/zenodo.25371329
o	Paper II (v2.0.1): Covariant Field Dynamics of Gravitational Vacuum Polarization in the Unified Multi-Field Vacuum Framework: Galactic Rotation Curves and Linear Perturbations — Zenodo DOI: 10.5281/zenodo.25519509
o	Paper III (v3.0.0): Large-Scale Statistical Verification of Covariant Gravitational Vacuum Polarization Across 131 Independent SPARC Galaxies: Morphological Trends, Quality Stratification, and Stellar Mass-to-Light Calibration — Zenodo DOI: 10.5281/zenodo.25751362
o	Paper IV (v4.0.0): Full Linear Boltzmann Perturbations and Power Spectrum Constraints of Covariant Gravitational Vacuum Polarization (Φₘ̄) Against Planck 2018 ΛCDM — Zenodo DOI: 10.5281/zenodo.25795263
o	Paper V (v5.0.0): Pre-Bounce Quantum Void Conservation, Ultraviolet Planck Oscillators, and the 60-Order-of-Magnitude Cosmic Frequency Cascade in the Unified Multi-Field Vacuum Framework — Zenodo DOI: 10.5281/zenodo.25825207
o	Paper VI (v6.0.0): Full Radial Bayesian MCMC Decomposition of All 175 SPARC Galaxies in the Covariant Gravitational Vacuum Polarization Framework: Inner-Disk Dynamics and Information-Criterion Superiority Over NFW Dark Matter Halos — Version DOI: 10.5281/zenodo....... | Concept DOI: 10.5281/zenodo.25319789
1. Overview & Scientific Objective
This self-contained Bayesian Markov Chain Monte Carlo (MCMC) pipeline (umfv_audit.py, v6.0.0) extends our asymptotic flat-velocity verification (Paper III) to every radial velocity measurement across all N = 175 galaxies (3,391 radial data points) in the Spitzer Photometry and Accurate Rotation Curves (SPARC) database (Lelli et al., 2016). Decomposing each galaxy into neutral gas (Vgas), stellar disk (Vdisk), and central bulge (Vbulge) contributions governed by the fixed cosmological vacuum polarization acceleration scale a₀ = 1.20 × 10⁻¹⁰ m/s² (zero free dark-matter halo parameters), the pipeline samples posterior distributions via emcee with informative priors on stellar mass-to-light scaling, distance, and inclination, and performs direct Bayesian Information Criterion (BIC) model selection against standard two-parameter ΛCDM Navarro–Frenk–White (NFW) dark matter halos.
2. Core Radial Decomposition & BIC Selection Equations
1.	Enclosed Newtonian Baryonic Acceleration:
o	gbar(r) = dratio · [Vgas|Vgas| + Υdisk · Vdisk|Vdisk| + Υbulge · Vbulge|Vbulge|] / r
2.	Covariant Vacuum Polarization Radial Acceleration (a₀ = 1.20 × 10⁻¹⁰ m/s² fixed):
o	gtot(r) = gbar(r) / [1 − exp(−√(gbar(r) / a₀))]
o	VUMFV(r) = √[gtot(r) · r] · [sin(i) / sin(icat)]
3.	Bayesian Information Criterion (BIC) Against NFW Halos (kNFW = kUMFV + 2):
o	BIC = χ²min + k · ln(Npts), ΔBIC ≡ BICNFW − BICUMFV
3. Repository Contents & Quick Start
•	umfv_audit.py: Single-file automated Python pipeline (v6.0.0) executing Bayesian MCMC across all 175 SPARC galaxies, comparing against NFW halos, exporting the full posterior table, and generating the 600 DPI 4-galaxy showcase figure.
•	SPARC_Lelli2016c.mrt & RC_MRT.txt: Primary SPARC galaxy metadata and full 3,391-point radial mass-model tables.
•	sparc_175_mcmc_ledger.csv: Complete galaxy-by-galaxy posterior audit ledger (N = 175) reporting Υdisk, Υbulge, dratio, ifit, χ²ν, BICUMFV, BICNFW, and ΔBIC.
•	UMFV_v6.0.0_MCMC_Summary.txt: Automated global Bayesian MCMC verification summary.
•	Paper6_UMFV_SPARC_175_MCMC_600DPI.png: 600 DPI radial rotation curve decomposition across four canonical systems (NGC 2403, NGC 3198, NGC 6503, DDO 154).
Execution Command (Linux / macOS / Windows / Google Colab):
python umfv_audit.py
(System Requirements: Python 3.8+, numpy, matplotlib, and emcee — auto-installed if missing.)
4. Key Bayesian MCMC Audit Results (v6.0.0)
1.	Full Catalog Coverage & Parameter Economy: Analyzed all N = 175 SPARC galaxies (3,391 radial points) with a₀ = 1.20 × 10⁻¹⁰ m/s² fixed globally, eliminating 350 free dark-matter halo parameters relative to ΛCDM NFW models.
2.	Global Goodness-of-Fit: Achieved a median reduced chi-square of χ²ν = 1.790 across all 175 galaxies and χ²ν = 1.751 across the high-quality subsample (Q = 1, N = 99).
3.	Physical Stellar Mass-to-Light Convergence: Converged to a median posterior disk scaling of 0.539 relative to maximum-disk templates, matching stellar population synthesis expectations at 3.6 μm (Υ★ ≈ 0.50 M☉/L☉).
4.	Bayesian Information Criterion Superiority: Favored over two-parameter NFW dark matter halos (ΔBIC > 0) in 134 out of 175 galaxies (76.6%).
5. Scientific Citation
Dinh, Tu (2026). Unified Multi-Field Vacuum (UMFV) — Full 175-Galaxy SPARC Bayesian MCMC Engine (v6.0.0). Companion open-source software to The Symphony of Energy Waves and the Quantum Vacuum and UMFV Papers I–VI. Zenodo Archive (Version DOI: 10.5281/zenodo....... | Concept DOI: 10.5281/zenodo.25319789) | GitHub: https://github.com/tudinhmekong23-sys/umfv-cosmology-audit
