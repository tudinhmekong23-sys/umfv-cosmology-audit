import os, re, csv, subprocess, sys
import numpy as np
import matplotlib.pyplot as plt

try:
    import emcee
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "emcee"])
    import emcee

try:
    from google.colab import files
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

G_SI, KPC_TO_M, A0_UMFV, RHO_CRIT_0 = 6.67430e-11, 3.085677581e19, 1.20e-10, 8.53e-27

def load_sparc_full():
    meta, radial = {}, {}
    with open("SPARC_Lelli2016c.mrt", "r", encoding="utf-8-sig", errors="ignore") as f:
        for line in f:
            p = line.split()
            if len(p) < 18: continue
            try:
                meta[p[0]] = {"D": float(p[2]), "e_D": max(float(p[3]), 0.05*float(p[2])), "Inc": float(p[5]), "e_Inc": max(float(p[6]), 2.0), "Q": int(p[17])}
            except ValueError: continue

    rc_file = None
    for cand in ["RC_MRT.txt", "MaximumDiskMassModels.mrt", "MassModels_Lelli2016c.mrt"]:
        if os.path.exists(cand):
            rc_file = cand
            break
    if not rc_file:
        raise FileNotFoundError("Vui long tai tep RC_MRT.txt (hoac MaximumDiskMassModels.mrt) len thanh Files ben trai Colab!")

    with open(rc_file, "r", encoding="utf-8-sig", errors="ignore") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith(("Title", "Authors", "Table", "=", "-", "Byte", "Note", "ID", "#")): continue
            parts = s.split()
            name = parts[0]
            if name not in meta or len(parts) < 11: continue
            try:
                # Format of RC_MRT.txt / MaximumDiskMassModels.mrt:
                # 0:ID, 1:R, 2:Vobs, 3:e_Vobs, 4:Vgas, 5:Vdisk, 6:e_Vdisk, 7:SBdisk, 8:e_SBdisk, 9:Vbul, 10:SBbul
                r_kpc = float(parts[1])
                v_obs = float(parts[2])
                e_vobs = max(float(parts[3]), 1.0)
                v_gas = float(parts[4])
                v_disk = float(parts[5])
                v_bul = float(parts[9])
                if r_kpc <= 0 or v_obs <= 0: continue
                if name not in radial:
                    radial[name] = {"r": [], "v_obs": [], "e_vobs": [], "v_gas": [], "v_disk": [], "v_bul": []}
                radial[name]["r"].append(r_kpc)
                radial[name]["v_obs"].append(v_obs)
                radial[name]["e_vobs"].append(e_vobs)
                radial[name]["v_gas"].append(v_gas)
                radial[name]["v_disk"].append(v_disk)
                radial[name]["v_bul"].append(v_bul)
            except ValueError: continue

    galaxies = []
    for name, rd in radial.items():
        if len(rd["r"]) >= 4:
            g = {**meta[name], "name": name}
            for k in ["r", "v_obs", "e_vobs", "v_gas", "v_disk", "v_bul"]:
                g[k] = np.array(rd[k], dtype=float)
            g["has_bulge"] = bool(np.any(g["v_bul"] > 0.0))
            galaxies.append(g)
    return galaxies

def sv2(v): return v * np.abs(v)

def v_umfv(g, ud, ub, dr, inc):
    rm = g["r"] * dr * KPC_TO_M
    gb = np.maximum(dr * (sv2(g["v_gas"]) + ud * sv2(g["v_disk"]) + ub * sv2(g["v_bul"])) * 1e6 / rm, 1e-16)
    nu = 1.0 / (1.0 - np.exp(-np.sqrt(gb / A0_UMFV)))
    return (np.sqrt(gb * nu * rm) / 1000.0) * (np.sin(np.deg2rad(inc)) / np.sin(np.deg2rad(g["Inc"])))

def v_nfw(g, ud, ub, lm, lc):
    M200 = (10.0 ** lm) * 1.98847e30
    c200 = 10.0 ** lc
    r200 = ((3.0 * M200) / (4.0 * np.pi * 200.0 * RHO_CRIT_0)) ** (1.0 / 3.0)
    rm = g["r"] * KPC_TO_M
    x = rm / (r200 / c200)
    v2n = (G_SI * M200 / rm) * ((np.log(1.0 + x) - x / (1.0 + x)) / (np.log(1.0 + c200) - c200 / (1.0 + c200))) / 1e6
    v2b = sv2(g["v_gas"]) + ud * sv2(g["v_disk"]) + ub * sv2(g["v_bul"])
    return np.sqrt(np.maximum(v2b + v2n, 1.0))

def fit_mcmc(g):
    hb, inc0, ei, d0, ed = g["has_bulge"], g["Inc"], g["e_Inc"], g["D"], g["e_D"]
    def lp(th):
        if hb:
            ud, ub, dr, inc = th
            if not (0.05 <= ud <= 1.5 and 0.05 <= ub <= 1.8): return -np.inf
        else:
            ud, dr, inc = th; ub = 0.70
            if not (0.05 <= ud <= 1.5): return -np.inf
        if not (0.4 <= dr <= 1.8 and 10.0 <= inc <= 89.5): return -np.inf
        prior = -0.5 * ((np.log10(ud/0.50)/0.15)**2 + ((dr-1.0)/(ed/d0))**2 + ((inc-inc0)/ei)**2)
        if hb: prior -= 0.5 * (np.log10(ub/0.70)/0.15)**2
        return prior - 0.5 * np.sum(((g["v_obs"] - v_umfv(g, ud, ub, dr, inc)) / g["e_vobs"]) ** 2)
    p0c = np.array([0.50, 0.70, 1.00, np.clip(inc0, 15.0, 85.0)]) if hb else np.array([0.50, 1.00, np.clip(inc0, 15.0, 85.0)])
    nd = len(p0c)
    smp = emcee.EnsembleSampler(16, nd, lp)
    smp.run_mcmc(p0c + 1e-2 * np.random.default_rng(42).standard_normal((16, nd)), 350, progress=False)
    med = np.median(smp.get_chain(discard=150, thin=5, flat=True), axis=0)
    udm, ubm, drm, incm = (med[0], med[1], med[2], med[3]) if hb else (med[0], 0.70, med[1], med[2])
    vb = v_umfv(g, udm, ubm, drm, incm)
    c2u = float(np.sum(((g["v_obs"] - vb) / g["e_vobs"]) ** 2))
    np_ = len(g["r"])
    bicu = c2u + nd * np.log(np_)
    c2n = min(float(np.sum(((g["v_obs"] - v_nfw(g, udm, ubm, lm, lc)) / g["e_vobs"]) ** 2)) for lm in np.linspace(9.5, 13.0, 15) for lc in np.linspace(0.4, 1.5, 12))
    bicn = c2n + (nd + 2) * np.log(np_)
    return {"name": g["name"], "Q": g["Q"], "N_pts": np_, "k_umfv": nd, "ud": float(udm), "ub": float(ubm), "dr": float(drm), "inc": float(incm), "c2u": c2u, "rc2": c2u/max(np_-nd, 1), "bicu": bicu, "c2n": c2n, "bicn": bicn, "dbic": bicn - bicu, "vb": vb}

galaxies = load_sparc_full()
tpts = sum(len(g["r"]) for g in galaxies)
print(f"Loaded {len(galaxies)} SPARC galaxies ({tpts} radial points). Running Bayesian MCMC...")
res, fmap = [], {}
for i, g in enumerate(galaxies, 1):
    r = fit_mcmc(g)
    res.append(r); fmap[g["name"]] = (g, r)
    if i % 35 == 0 or i == len(galaxies): print(f"  Completed {i}/{len(galaxies)}...")

csv_f = "sparc_175_mcmc_ledger.csv"
with open(csv_f, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["Galaxy", "Q", "N_pts", "k_UMFV", "Ups_disk_rel", "Ups_bulge_rel", "D_ratio", "Inc_fit", "Chi2_UMFV", "Red_Chi2", "BIC_UMFV", "Chi2_NFW", "BIC_NFW", "Delta_BIC"])
    for r in res: w.writerow([r["name"], r["Q"], r["N_pts"], r["k_umfv"], f"{r['ud']:.3f}", f"{r['ub']:.3f}", f"{r['dr']:.3f}", f"{r['inc']:.2f}", f"{r['c2u']:.2f}", f"{r['rc2']:.3f}", f"{r['bicu']:.2f}", f"{r['c2n']:.2f}", f"{r['bicn']:.2f}", f"{r['dbic']:.2f}"])

q1 = [r for r in res if r["Q"] == 1]
wins = sum(1 for r in res if r["dbic"] > 0)
summary = "\n".join([
    "=" * 84,
    "UMFV FULL 175-GALAXY SPARC BAYESIAN MCMC AUDIT REPORT - v6.0.0 (PAPER VI)",
    "=" * 84,
    f"Total SPARC Galaxies Analyzed       : N = {len(res)} ({tpts} radial points)",
    f"Dark-Matter Halo Parameters Saved   : {len(res)*2} fewer free parameters than NFW",
    f"Median Reduced Chi^2 (All N={len(res)})   : {np.median([r['rc2'] for r in res]):.3f}",
    f"Median Reduced Chi^2 (Q=1, N={len(q1)})    : {np.median([r['rc2'] for r in q1]):.3f}",
    f"Median Posterior Disk Scaling       : {np.median([r['ud'] for r in res]):.3f} (relative to Max-Disk template)",
    f"Bayesian Information Criterion (BIC): UMFV favored over NFW in {wins}/{len(res)} galaxies ({wins/len(res)*100:.1f}%)",
    "=" * 84
])
print("\n" + summary)
with open("UMFV_v6.0.0_MCMC_Summary.txt", "w", encoding="utf-8") as f: f.write(summary + "\n")

fig, axes = plt.subplots(2, 2, figsize=(11, 8))
for ax, gn in zip(axes.flat, ["NGC2403", "NGC3198", "NGC6503", "DDO154"]):
    if gn in fmap:
        g, r = fmap[gn]
        ax.errorbar(g["r"], g["v_obs"], yerr=g["e_vobs"], fmt="ko", ms=4, label="SPARC Obs")
        ax.plot(g["r"], r["vb"], "r-", lw=2, label=f"UMFV ($\\chi^2_\\nu={r['rc2']:.2f}$)")
        ax.plot(g["r"], np.abs(g["v_gas"]), "g:", label="Gas")
        ax.plot(g["r"], np.sqrt(r["ud"])*g["v_disk"], "b--", label="Disk")
        ax.set_title(f"{gn} ($\\chi^2_\\nu={r['rc2']:.2f}$, $\\Delta$BIC={r['dbic']:+.1f})")
        ax.set_xlabel("Radius $r$ [kpc]"); ax.set_ylabel("$V(r)$ [km/s]"); ax.legend(fontsize=8)
plt.tight_layout(); fig.savefig("Paper6_UMFV_SPARC_175_MCMC_600DPI.png", dpi=600); plt.show()
if IN_COLAB:
    files.download(csv_f); files.download("UMFV_v6.0.0_MCMC_Summary.txt"); files.download("Paper6_UMFV_SPARC_175_MCMC_600DPI.png")
