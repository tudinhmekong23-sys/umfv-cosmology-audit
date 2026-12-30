Unified Multi-Field Vacuum (UMFV) — Linear Boltzmann Solver (v4.0.0)
•	Author: Tu Dinh, M.Sc. (ORCID: 0009-0008-0980-567X)
•	Primary Executable Script: umfv_boltzmann.py (v4.0.0)
•	Repository & License: github.com | CC-BY-4.0 / MIT Open-Source Scientific License
•	Companion Publications (Concept DOI: 10.5281/zenodo.25319789):
o	Book 4: The Symphony of Energy Waves and the Quantum Vacuum: Decoding the Hardware Source Code of Level 5 & 6 RAO Crucibles from Subatomic Quarks to Cosmic Galaxies Through Empirical Evidence and the UMFV Model (Chapters XII–XVIII & Technical Appendix)
o	Paper I (v1.0.3): A Reproducible Computational Audit Framework Bridging Sub-Femtoscale QCD Vacuum Confinement and Dynamical Dark Energy Cosmology — Zenodo DOI: 10.5281/zenodo.25371329
o	Paper II (v2.0.1): Covariant Field Dynamics of Gravitational Vacuum Polarization in the Unified Multi-Field Vacuum Framework: Galactic Rotation Curves and Linear Perturbations — Zenodo DOI: 10.5281/zenodo.25519509
o	Paper III (v3.0.0): Large-Scale Statistical Verification of Covariant Gravitational Vacuum Polarization Across 131 Independent SPARC Galaxies: Morphological Trends, Quality Stratification, and Stellar Mass-to-Light Calibration — Zenodo DOI: 10.5281/zenodo.25751362
o	Paper IV (v4.0.0): Full Linear Boltzmann Perturbations and Power Spectrum Constraints of Covariant Gravitational Vacuum Polarization (Φₘ̄) Against Planck 2018 ΛCDM — Version DOI: 10.5281/zenodo....... | Concept DOI: 10.5281/zenodo.25319789
1. Overview & Scientific Objective
This self-contained computational pipeline (umfv_boltzmann.py, v4.0.0) interfaces the Unified Multi-Field Vacuum (UMFV) framework with the official CLASS Einstein–Boltzmann solver (Lesgourgues, 2011). Eliminating exotic dark matter particles, the pipeline replaces standard Cold Dark Matter (Ωcdm) with the homogeneous pressureless branch of the gravitationally induced dipolar vacuum condensate Φₘ̄ (ΩVP,0 = χVP · Ωb,0 = 0.2680, effective sound speed cs² ≪ 10⁻⁶) coupled to dynamical Quintom zero-point energy (w0 = −0.95, wa = −0.35 with smooth Parameterized Post-Friedmann phantom-barrier crossing). The solver performs a full numerical integration from the early radiation era (z ~ 10⁹) to the present epoch (z = 0) across multipoles 2 ≤ ℓ ≤ 2500 and wavenumbers 10⁻⁴ ≤ k ≤ 10 h Mpc⁻¹.
2. Core Boltzmann Equations (Synchronous Gauge)
1.	Background Energy Density Evolution:
o	ρtotal(a) / ρcrit,0 = Ωrad,0 · a⁻⁴ + (Ωb,0 + ΩVP,0) · a⁻³ + ΩΛ,0 · a^[−3(1 + w0 + wa)] · exp[−3wa(1 − a)]
2.	Linear Condensate Perturbations (X > 0, wVP = 0):
o	δ̇VP = −(1 + wVP) · (θVP + ḣ / 2) − 3 · ℋ · [cs²(k, a) − wVP] · δVP
o	θ̇VP = −ℋ · [1 − 3 · cs²(k, a)] · θVP + [cs²(k, a) · k² / (1 + wVP)] · δVP
o	Effective Jeans sound speed: cs²(k, a) = [k² / (4α · mΦ² · a²)] / [1 + k² / (4α · mΦ² · a²)] ≪ 10⁻⁶ (k ≤ 10 h Mpc⁻¹)
3. Repository Contents & Quick Start
•	umfv_boltzmann.py: Single-file automated Python pipeline (v4.0.0) that clones and compiles CLASS, executes both UMFV and Planck 2018 ΛCDM baseline runs, exports numerical tables, and generates 600 DPI publication figures.
•	Paper4_UMFV_Boltzmann_Spectra_600DPI.png: Direct comparison of lensed CMB temperature (Dℓᵀᵀ), E-mode polarization (Dℓᴱᴱ), and linear matter power spectrum P(k) at z = 0 against Planck 2018 ΛCDM.
•	Paper4_UMFV_Boltzmann_Residuals_600DPI.png: Fractional relative residuals (ΔDℓ / Dℓ and ΔP(k) / P(k)).
•	UMFV_v4.0.0_Boltzmann_Summary.txt: Automated numerical audit summary report.
Execution Command (Linux / macOS / Google Colab):
python umfv_boltzmann.py
(System Requirements: Python 3.8+, numpy, matplotlib, gcc, and make.)
4. Key Boltzmann Audit Results (v4.0.0)
1.	Full Acoustic Peak Preservation (2 ≤ ℓ ≤ 2500): Both Dℓᵀᵀ and Dℓᴱᴱ spectra reproduce the Planck 2018 ΛCDM acoustic peak hierarchy (1st peak at ℓ ≈ 220, 2nd peak at ℓ ≈ 540, 3rd peak at ℓ ≈ 810; preserving the 3rd-to-2nd peak ratio R₃₂ = 0.973) without damping or phase distortion.
2.	Late-Time ISW Suppression at Low Multipoles (ℓ < 30): Dynamical Quintom relaxation (wa = −0.35) induces a coherent low-multipole temperature suppression reaching a minimum of −1.18% at ℓ = 5, providing a clean observational discriminator against a static cosmological constant (w = −1).
3.	Linear Matter Power Spectrum Enhancement (z = 0): Across linear cosmological scales (10⁻³ ≤ k ≤ 0.5 h Mpc⁻¹), P(k) exhibits a mean +2.37% clustering enhancement (corresponding to ~1.18% increase in σ₈ at fixed As) relative to Planck 2018 ΛCDM.
5. Scientific Citation
Dinh, Tu (2026). Unified Multi-Field Vacuum (UMFV) — Full Linear Boltzmann Solver (v4.0.0). Companion open-source software to The Symphony of Energy Waves and the Quantum Vacuum and UMFV Papers I–IV (Full Linear Boltzmann Perturbations and Power Spectrum Constraints of Covariant Gravitational Vacuum Polarization Against Planck 2018 ΛCDM). Zenodo Archive (Version DOI: 10.5281/zenodo....... | Concept DOI: 10.5281/zenodo.25319789| GitHub: https://github.com/tudinhmekong23-sys/umfv-cosmology-audit.
