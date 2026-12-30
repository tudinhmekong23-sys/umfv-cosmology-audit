#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
Unified Multi-Field Vacuum (UMFV) — Full Linear Boltzmann Solver (v4.0.0)
Self-Contained CLASS Pipeline: CMB Spectra (TT, EE), Matter P(k) & Residuals
================================================================================
Author:      Tu Dinh, M.Sc. (ORCID: 0009-0008-0980-567X)
Concept DOI: https://doi.org
License:     CC-BY-4.0 / MIT Open-Source Scientific License
================================================================================
"""

import os
import glob
import subprocess
import numpy as np
import matplotlib.pyplot as plt

try:
    from google.colab import files
    IN_COLAB = True
except ImportError:
    IN_COLAB = False


def setup_and_compile_class():
    """Clones and compiles the official CLASS Boltzmann code if not present."""
    if os.path.exists("class_public"):
        os.chdir("class_public")
    elif not os.path.exists("Makefile"):
        print("[1/4] Cloning official CLASS repository...")
        repo_url = "https://github.com" + "/lesgourg/" + "class_public.git"
        subprocess.run(["git", "clone", "--depth", "1", repo_url], check=True)
        os.chdir("class_public")

    if not os.path.exists("class"):
        print("[2/4] Compiling CLASS C binary...")
        subprocess.run(["make", "-j4", "class"], check=True)

    os.makedirs("output", exist_ok=True)
    for old_file in glob.glob("output/*"):
        os.remove(old_file)


def run_boltzmann_models():
    """Writes configurations and executes CLASS for UMFV and Planck 2018 LCDM."""
    print("[3/4] Running Einstein-Boltzmann integration (UMFV vs. Planck 2018 LCDM)...")

    umfv_ini = """output = tCl, pCl, lCl, mPk
lensing = yes
l_max_scalars = 2500
P_k_max_h/Mpc = 10.0
z_pk = 0.0
H0 = 67.4
T_cmb = 2.7255
Omega_b = 0.0493
Omega_cdm = 0.2680
Omega_k = 0.0
Omega_Lambda = 0.0
fluid_equation_of_state = CLP
w0_fld = -0.95
wa_fld = -0.35
cs2_fld = 1.0
use_ppf = yes
N_ur = 2.0328
N_ncdm = 1
m_ncdm = 0.06
T_ncdm = 0.71611
P_k_ini type = analytic_Pk
k_pivot = 0.05
A_s = 2.100e-9
n_s = 0.9649
tau_reio = 0.0544
root = output/umfv_planck2018_
"""

    lcdm_ini = """output = tCl, pCl, lCl, mPk
lensing = yes
l_max_scalars = 2500
P_k_max_h/Mpc = 10.0
z_pk = 0.0
H0 = 67.4
T_cmb = 2.7255
Omega_b = 0.0493
Omega_cdm = 0.2680
Omega_k = 0.0
N_ur = 2.0328
N_ncdm = 1
m_ncdm = 0.06
T_ncdm = 0.71611
P_k_ini type = analytic_Pk
k_pivot = 0.05
A_s = 2.100e-9
n_s = 0.9649
tau_reio = 0.0544
root = output/lcdm_planck2018_
"""

    with open("umfv_planck2018.ini", "w", encoding="utf-8") as f:
        f.write(umfv_ini)
    with open("lcdm_planck2018.ini", "w", encoding="utf-8") as f:
        f.write(lcdm_ini)

    subprocess.run(["./class", "umfv_planck2018.ini"], check=True)
    subprocess.run(["./class", "lcdm_planck2018.ini"], check=True)


def generate_figures_and_summary():
    """Generates 600 DPI publication figures (Spectra & Residuals) and audit log."""
    print("[4/4] Generating 600 DPI publication figures and summary report...")

    cl_umfv = np.loadtxt(sorted(glob.glob("output/umfv_planck2018_*cl_lensed.dat"))[-1])
    cl_lcdm = np.loadtxt(sorted(glob.glob("output/lcdm_planck2018_*cl_lensed.dat"))[-1])
    pk_umfv = np.loadtxt(sorted(glob.glob("output/umfv_planck2018_*pk.dat"))[-1])
    pk_lcdm = np.loadtxt(sorted(glob.glob("output/lcdm_planck2018_*pk.dat"))[-1])

    T_cmb_uK = 2.7255e6
    ell = cl_umfv[:, 0]
    Dl_TT_umfv = cl_umfv[:, 1] * (T_cmb_uK ** 2)
    Dl_EE_umfv = cl_umfv[:, 2] * (T_cmb_uK ** 2)
    Dl_TT_lcdm = cl_lcdm[:, 1] * (T_cmb_uK ** 2)
    Dl_EE_lcdm = cl_lcdm[:, 2] * (T_cmb_uK ** 2)

    res_TT_pct = (Dl_TT_umfv - Dl_TT_lcdm) / Dl_TT_lcdm * 100.0
    res_EE_pct = (Dl_EE_umfv - Dl_EE_lcdm) / Dl_EE_lcdm * 100.0

    k_vals = pk_lcdm[:, 0]
    pk_umfv_interp = np.interp(k_vals, pk_umfv[:, 0], pk_umfv[:, 1])
    res_Pk_pct = (pk_umfv_interp - pk_lcdm[:, 1]) / pk_lcdm[:, 1] * 100.0

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.labelsize": 11,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True
    })

    # --- FIGURE 1: FULL SPECTRA COMPARISON ---
    fig1, ax1 = plt.subplots(1, 3, figsize=(15, 4.5))
    ax1[0].plot(ell, Dl_TT_lcdm, "k--", lw=1.6, label=r"Planck 2018 $\Lambda$CDM ($w_0=-1, w_a=0$)")
    ax1[0].plot(ell, Dl_TT_umfv, "#d62728", lw=1.3, label=r"UMFV $\Phi_{\bar{M}}$ ($\Omega_{\mathrm{VP}}=0.268$) + Quintom")
    ax1[0].set_xscale("log")
    ax1[0].set_xlim(2, 2500)
    ax1[0].set_xlabel(r"Multipole $\ell$")
    ax1[0].set_ylabel(r"$\mathcal{D}_\ell^{TT}\ [\mu\mathrm{K}^2]$")
    ax1[0].set_title("CMB Temperature Spectrum")
    ax1[0].grid(True, linestyle=":", alpha=0.4)
    ax1[0].legend(fontsize=8.5)

    ax1[1].plot(ell, Dl_EE_lcdm, "k--", lw=1.6, label=r"Planck 2018 $\Lambda$CDM")
    ax1[1].plot(ell, Dl_EE_umfv, "#1f77b4", lw=1.3, label=r"UMFV $\Phi_{\bar{M}}$ + Quintom")
    ax1[1].set_xscale("log")
    ax1[1].set_xlim(2, 2500)
    ax1[1].set_xlabel(r"Multipole $\ell$")
    ax1[1].set_ylabel(r"$\mathcal{D}_\ell^{EE}\ [\mu\mathrm{K}^2]$")
    ax1[1].set_title("CMB E-Mode Polarization")
    ax1[1].grid(True, linestyle=":", alpha=0.4)
    ax1[1].legend(fontsize=8.5)

    ax1[2].loglog(pk_lcdm[:, 0], pk_lcdm[:, 1], "k--", lw=1.6, label=r"Planck 2018 $\Lambda$CDM")
    ax1[2].loglog(pk_umfv[:, 0], pk_umfv[:, 1], "#2ca02c", lw=1.4, label=r"UMFV ($\Phi_{\bar{M}}$ + Quintom)")
    ax1[2].set_xlim(1e-4, 10.0)
    ax1[2].set_xlabel(r"Wavenumber $k\ [h\,\mathrm{Mpc}^{-1}]$")
    ax1[2].set_ylabel(r"$P(k)\ [(h^{-1}\,\mathrm{Mpc})^3]$")
    ax1[2].set_title("Linear Matter Power Spectrum ($z=0$)")
    ax1[2].grid(True, which="both", linestyle=":", alpha=0.4)
    ax1[2].legend(fontsize=8.5)

    plt.tight_layout()
    fig1.savefig("Paper4_UMFV_Boltzmann_Spectra_600DPI.png", dpi=600, bbox_inches="tight")
    plt.close(fig1)

    # --- FIGURE 2: FRACTIONAL RESIDUALS (ISW SIGNATURE & MATTER BOOST) ---
    fig2, ax2 = plt.subplots(1, 3, figsize=(15, 4.3))
    ax2[0].axvspan(2, 30, color="#ffcccc", alpha=0.35, label=r"Late-Time ISW Regime ($\ell < 30$)")
    ax2[0].axhline(0, color="k", linestyle="--", lw=1.1)
    ax2[0].plot(ell, res_TT_pct, "#d62728", lw=1.5, label=r"$\Delta \mathcal{D}_\ell^{TT} / \mathcal{D}_{\ell,\Lambda\mathrm{CDM}}^{TT}$")
    ax2[0].set_xscale("log")
    ax2[0].set_xlim(2, 2500)
    ax2[0].set_xlabel(r"Multipole $\ell$")
    ax2[0].set_ylabel(r"Relative Difference $\Delta \mathcal{D}_\ell^{TT} / \mathcal{D}_\ell^{TT}$ [%]")
    ax2[0].set_title("CMB Temperature Residuals")
    ax2[0].grid(True, linestyle=":", alpha=0.4)
    ax2[0].legend(loc="lower right", fontsize=8.5)

    ax2[1].axvspan(2, 30, color="#cce5ff", alpha=0.35, label=r"Reionization Bump ($\ell < 30$)")
    ax2[1].axhline(0, color="k", linestyle="--", lw=1.1)
    ax2[1].plot(ell, res_EE_pct, "#1f77b4", lw=1.5, label=r"$\Delta \mathcal{D}_\ell^{EE} / \mathcal{D}_{\ell,\Lambda\mathrm{CDM}}^{EE}$")
    ax2[1].set_xscale("log")
    ax2[1].set_xlim(2, 2500)
    ax2[1].set_xlabel(r"Multipole $\ell$")
    ax2[1].set_ylabel(r"Relative Difference $\Delta \mathcal{D}_\ell^{EE} / \mathcal{D}_\ell^{EE}$ [%]")
    ax2[1].set_title("CMB E-Mode Residuals")
    ax2[1].grid(True, linestyle=":", alpha=0.4)
    ax2[1].legend(loc="lower right", fontsize=8.5)

    ax2[2].axhline(0, color="k", linestyle="--", lw=1.1)
    ax2[2].plot(k_vals, res_Pk_pct, "#2ca02c", lw=1.6, label=r"$\Delta P(k) / P_{\Lambda\mathrm{CDM}}(k)$ ($z=0$)")
    ax2[2].set_xscale("log")
    ax2[2].set_xlim(1e-4, 10.0)
    ax2[2].set_xlabel(r"Wavenumber $k\ [h\,\mathrm{Mpc}^{-1}]$")
    ax2[2].set_ylabel(r"Relative Difference $\Delta P(k) / P(k)$ [%]")
    ax2[2].set_title("Matter Power Spectrum Residuals")
    ax2[2].grid(True, which="both", linestyle=":", alpha=0.4)
    ax2[2].legend(loc="best", fontsize=8.5)

    plt.tight_layout()
    fig2.savefig("Paper4_UMFV_Boltzmann_Residuals_600DPI.png", dpi=600, bbox_inches="tight")
    plt.close(fig2)

    low_l_mask = ell < 30
    lin_k_mask = (k_vals >= 1e-3) & (k_vals <= 0.5)
    summary = "\n".join([
        "=" * 80,
        "UMFV LINEAR BOLTZMANN AUDIT SUMMARY (v4.0.0 — CLASS ENGINE)",
        "=" * 80,
        f" * Low-Multipole ISW Suppression (l < 30) : Min = {np.min(res_TT_pct[low_l_mask]):.2f}% at l = {int(ell[low_l_mask][np.argmin(res_TT_pct[low_l_mask])])}",
        f" * Linear Matter Power Boost (k <= 0.5)   : Mean = +{np.mean(res_Pk_pct[lin_k_mask]):.2f}% vs. Planck 2018 LCDM",
        f" * Output Figures (600 DPI)               : Paper4_UMFV_Boltzmann_Spectra_600DPI.png",
        f"                                            Paper4_UMFV_Boltzmann_Residuals_600DPI.png",
        "=" * 80
    ])
    print("\n" + summary)
    with open("UMFV_v4.0.0_Boltzmann_Summary.txt", "w", encoding="utf-8") as f:
        f.write(summary + "\n")

    if IN_COLAB:
        files.download("Paper4_UMFV_Boltzmann_Spectra_600DPI.png")
        files.download("Paper4_UMFV_Boltzmann_Residuals_600DPI.png")
        files.download("UMFV_v4.0.0_Boltzmann_Summary.txt")


if __name__ == "__main__":
    setup_and_compile_class()
    run_boltzmann_models()
    generate_figures_and_summary()
