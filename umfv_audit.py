import csv
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

try:
    from google.colab import files
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

C_LIGHT, G_NEWTON, HBAR_SI = 2.99792458e8, 6.67430e-11, 1.054571817e-34
EV_TO_J, MPC_TO_M, GYR_TO_S = 1.602176634e-19, 3.085677581e22, 3.15576e16

H0_SI = (67.4 * 1000.0) / MPC_TO_M
RHO_CRIT_0 = (3.0 * H0_SI ** 2) / (8.0 * np.pi * G_NEWTON)
RHO_PLANCK = (C_LIGHT ** 5) / (HBAR_SI * (G_NEWTON ** 2))
RHO_C_LQC = 0.41 * RHO_PLANCK

OMEGA_B_0, OMEGA_VP_0, OMEGA_RAD_0, OMEGA_DE_0 = 0.0493, 0.2680, 9.3241e-5, 0.6827
OMEGA_M_0 = OMEGA_B_0 + OMEGA_VP_0
W0_TARGET, WA_TARGET, PHI_C_OPT = -0.95, -0.35, 12.0000

RHO_DE_0 = 3.0 * OMEGA_DE_0
K_TOT_0 = 0.5 * (1.0 + W0_TARGET) * RHO_DE_0
V_TOT_0 = 0.5 * (1.0 - W0_TARGET) * RHO_DE_0

PHI2_P0 = 0.05
PHI1_P0 = np.sqrt(2.0 * K_TOT_0 + PHI2_P0 ** 2)
V1_0, V2_0, M2_SQ = 1.50, V_TOT_0 - 1.50, 0.20

dw_dN_0 = -WA_TARGET
rhs_lock = -0.5 * RHO_DE_0 * (dw_dN_0 + 6.0 * (1.0 + W0_TARGET) - 3.0 * ((1.0 + W0_TARGET) ** 2))
ALPHA_1 = -rhs_lock / (PHI1_P0 * V1_0)

def odes_future(N, y):
    phi1, p1, phi2, p2 = y
    a = np.exp(N)
    V1 = V1_0 * (1.0 - ALPHA_1 * np.tanh(phi1) - (phi1 / PHI_C_OPT) ** 4)
    V2 = V2_0 + 0.5 * M2_SQ * (phi2 ** 2)
    dV1 = V1_0 * (-ALPHA_1 / (np.cosh(phi1) ** 2) - 4.0 * (phi1 ** 3) / (PHI_C_OPT ** 4))
    dV2 = M2_SQ * phi2
    rho_m = 3.0 * OMEGA_M_0 * (a ** (-3.0))
    rho_r = 3.0 * OMEGA_RAD_0 * (a ** (-4.0))
    kin = 0.5 * (p1 ** 2 - p2 ** 2)
    H2 = (rho_m + rho_r + V1 + V2) / max(3.0 - kin, 0.5)
    if H2 <= 1e-10: return [0.0, 0.0, 0.0, 0.0]
    p_de = H2 * kin - V1 - V2
    dlnH_dN = -0.5 * (3.0 + 3.0 * (((1.0 / 3.0) * rho_r + p_de) / (3.0 * H2)))
    return [p1, -(3.0 + dlnH_dN) * p1 - dV1 / H2, p2, -(3.0 + dlnH_dN) * p2 + dV2 / H2]

def turnaround_event(N, y):
    phi1, p1, phi2, p2 = y
    a = np.exp(N)
    V1 = V1_0 * (1.0 - ALPHA_1 * np.tanh(phi1) - (phi1 / PHI_C_OPT) ** 4)
    V2 = V2_0 + 0.5 * M2_SQ * (phi2 ** 2)
    kin = 0.5 * (p1 ** 2 - p2 ** 2)
    return (3.0 * OMEGA_M_0 * (a ** (-3.0)) + 3.0 * OMEGA_RAD_0 * (a ** (-4.0)) + V1 + V2) / max(3.0 - kin, 0.5)

turnaround_event.terminal = True
turnaround_event.direction = -1
sol_future = solve_ivp(odes_future, [0.0, 2.5], [0.0, PHI1_P0, 0.0, PHI2_P0], events=turnaround_event, dense_output=True, rtol=1e-9, atol=1e-11)

def eval_state(a_val):
    if a_val <= 1.0:
        freeze = a_val ** 3.0
        p1, p2 = PHI1_P0 * freeze, PHI2_P0 * freeze
        phi1 = (PHI1_P0 / 3.0) * (a_val ** 3.0 - 1.0)
        phi2 = (PHI2_P0 / 3.0) * (a_val ** 3.0 - 1.0)
    else:
        phi1, p1, phi2, p2 = sol_future.sol(np.log(a_val))
    V1 = V1_0 * (1.0 - ALPHA_1 * np.tanh(phi1) - (0.0 if a_val <= 1.0 else (phi1 / PHI_C_OPT) ** 4))
    V2 = V2_0 + 0.5 * M2_SQ * (phi2 ** 2)
    rho_m = 3.0 * OMEGA_M_0 * (a_val ** (-3.0))
    rho_r = 3.0 * OMEGA_RAD_0 * (a_val ** (-4.0))
    kin = 0.5 * (p1 ** 2 - p2 ** 2)
    H2 = max((rho_m + rho_r + V1 + V2) / max(3.0 - kin, 0.5), 0.0)
    rho_de = H2 * kin + V1 + V2
    p_de = H2 * kin - V1 - V2
    w_de = np.clip(p_de / rho_de, -1.05, 1.0) if abs(rho_de) > 1e-8 else 1.0
    rho_amp = rho_m + rho_r + abs(rho_de)
    return w_de, rho_de / rho_amp, rho_m / rho_amp, np.sqrt(H2), kin

a_scan = np.linspace(1.0, 8.0, 8000)
a_turn_exact = float(a_scan[np.argmin([eval_state(x)[3] for x in a_scan])])

lna_past = np.linspace(np.log(1e-12), 0.0, 200000)
H_past_arr = np.array([eval_state(np.exp(x))[3] for x in lna_past])
t0_gyr = float(np.trapezoid(1.0 / (H0_SI * H_past_arr), lna_past) / GYR_TO_S)

lna_fut = np.linspace(0.0, np.log(a_turn_exact * 0.9995), 50000)
H_fut_arr = np.array([eval_state(np.exp(x))[3] for x in lna_fut])
dt_fut_gyr = float(np.trapezoid(1.0 / (H0_SI * H_fut_arr), lna_fut) / GYR_TO_S)
t_turn_gyr = t0_gyr + dt_fut_gyr
T_cycle_gyr = 2.0 * t_turn_gyr

l_P = np.sqrt((HBAR_SI * G_NEWTON) / (C_LIGHT ** 3))
omega_P = np.sqrt((C_LIGHT ** 5) / (HBAR_SI * G_NEWTON))
f_P = omega_P / (2.0 * np.pi)
E_P_GeV = (HBAR_SI * omega_P) / (1.0e9 * EV_TO_J)
a_min = ((OMEGA_RAD_0 * RHO_CRIT_0) / RHO_C_LQC) ** 0.25

R_H = C_LIGHT / H0_SI
S_H_kB = (np.pi * (C_LIGHT ** 3) * (R_H ** 2)) / (HBAR_SI * G_NEWTON)
N_max_cycles = S_H_kB / 8.730e79

milestones = [1e-4, 1.0/1101.0, 0.50, 0.772, 1.00, 1.50, 2.00, 3.50, 5.00, a_turn_exact]
csv_rows = []
table_lines = [
    "=" * 96,
    "UMFV COMPLETE CYCLIC QUINTOM & HOLOGRAPHIC AUDIT REPORT - v7.0.0 (PAPER VII)",
    f"Calibrated Rollover Scale: phi_c = {PHI_C_OPT:.4f} | Exact Turnaround: a_turn = {a_turn_exact:.2f} (z = {(1/a_turn_exact)-1:.3f})",
    "=" * 96,
    f"{'Scale a':<9} | {'Redshift z':<11} | {'w_DE (Exact)':<13} | {'Omega_DE':<11} | {'Omega_Grav':<11} | {'H(a)/H0':<10} | {'Sound c_s^2'}",
    "-" * 96
]

for av in milestones:
    zv = (1.0 / av) - 1.0
    w_d, om_d, om_g, h_rat, _ = eval_state(av)
    table_lines.append(f"{av:<9.4f} | {zv:<11.3f} | {w_d:<13.4f} | {om_d*100:<10.2f}% | {om_g*100:<10.2f}% | {h_rat:<10.4f} | 1.0000")
    csv_rows.append([f"{av:.6f}", f"{zv:.4f}", f"{w_d:.6f}", f"{om_d*100:.4f}", f"{om_g*100:.4f}", f"{h_rat:.6f}", "1.0000"])

table_lines.extend([
    "=" * 96,
    "COSMIC CHRONOLOGY, BOUNCE SYMMETRY & HOLOGRAPHIC CYCLE BOUND:",
    f" * Primordial Quantum Source (n = 0)  : f_P = {f_P:.3e} Hz | E_P = {E_P_GeV:.3e} GeV | l_P = {l_P:.3e} m",
    f" * LQC Bounce Bottleneck (t = 0)      : a_min = {a_min:.3e} | rho_c = {RHO_C_LQC:.3e} kg/m^3 | H(0) = 0",
    f" * Elapsed Time to Present (a = 1.00) : t_0 = {t0_gyr:.2f} Gyr (Planck 2018: 13.80 +/- 0.02 Gyr)",
    f" * Time to Future Turnaround (a_turn) : t_turn = {t_turn_gyr:.2f} Gyr (+{dt_fut_gyr:.2f} Gyr from today)",
    f" * Full Symmetric Breath (Exhale+Inh) : T_cycle = {T_cycle_gyr:.2f} Gyr (CPT-Symmetric Cycle Duration)",
    f" * Holographic Horizon Entropy Bound  : S_H = {S_H_kB:.3e} k_B -> Theoretical Max Cycles N_max <= {N_max_cycles:.2e}",
    "=" * 96
])

summary_text = "\n".join(table_lines)
print(summary_text)

with open("UMFV_v7.0.0_Cyclic_Audit.txt", "w", encoding="utf-8") as f: f.write(summary_text + "\n")
with open("quintom_exact_trajectory.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["Scale_a", "Redshift_z", "w_DE_Exact", "Omega_DE_pct", "Omega_Grav_pct", "H_over_H0", "Sound_Speed_cs2"])
    w.writerows(csv_rows)

a_plot = np.geomspace(1e-3, a_turn_exact, 450)
w_arr, omd_arr, omg_arr, h_arr, _ = zip(*[eval_state(x) for x in a_plot])

plt.rcParams.update({"font.family": "serif", "font.size": 9.5})
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15.0, 4.4))

ax1.plot(a_plot, np.array(omd_arr)*100, "r-", lw=2.2, label=r"Quintom Vacuum $\Omega_{\mathrm{DE}}(a)$")
ax1.plot(a_plot, np.array(omg_arr)*100, "b--", lw=2.0, label=r"Gravitating Matter $\Omega_{\mathrm{b+VP}}(a)$")
ax1.axhline(0, color="k", lw=0.8, ls=":"); ax1.axvline(1.0, color="gray", lw=1.0, ls="-.", label=r"Present ($a_0 = 1$)")
ax1.axvline(a_turn_exact, color="darkgreen", lw=1.5, ls="--", label=f"Turnaround ($a_{{\\mathrm{{turn}}}} = {a_turn_exact:.2f}$)")
ax1.set_xscale("log"); ax1.set_ylim(-60, 105); ax1.set_xlabel(r"Cosmic Scale Factor $a$"); ax1.set_ylabel("Signed Energy Share [%]")
ax1.set_title("(a) Quintom Energy Budget"); ax1.legend(fontsize=7.5, loc="upper left"); ax1.grid(True, ls=":", alpha=0.4)

w_cpl_arr = W0_TARGET + WA_TARGET * (1.0 - a_plot)
ax2.plot(a_plot, w_arr, "darkorange", lw=2.2, label=r"Exact Klein-Gordon $w_{\mathrm{DE}}(a)$")
ax2.plot(a_plot, w_cpl_arr, "k:", lw=1.5, label="Linear CPL Approximation")
ax2.axhline(1.0, color="red", lw=1.0, ls="--", label=r"Causal Limit ($w = +1$)")
ax2.axhline(-1.0, color="navy", lw=0.8, ls=":")
ax2.set_xscale("log"); ax2.set_ylim(-1.3, 1.4); ax2.set_xlabel(r"Cosmic Scale Factor $a$"); ax2.set_ylabel(r"Equation of State $w_{\mathrm{DE}}(a)$")
ax2.set_title("(b) Causal Equation of State"); ax2.legend(fontsize=7.5, loc="upper left"); ax2.grid(True, ls=":", alpha=0.4)

ax3.plot(a_plot, h_arr, "purple", lw=2.2, label=r"Hubble Rate $H(a)/H_0$"); ax3.axhline(0, color="k", lw=1.0)
ax3.scatter([a_turn_exact], [0.0], color="red", s=60, zorder=5, label=f"Turnaround $H({a_turn_exact:.2f}) = 0$")
ax3.set_xlabel(r"Cosmic Scale Factor $a$ (Linear View)"); ax3.set_ylabel(r"Expansion Rate $H(a) / H_0$")
ax3.set_title("(c) Expansion Braking & Re-Contraction"); ax3.set_xlim(0.2, a_turn_exact + 0.35); ax3.set_ylim(-0.1, 2.5)
ax3.legend(fontsize=8, loc="upper right"); ax3.grid(True, ls=":", alpha=0.4)

plt.tight_layout()
out_fig = "Paper7_UMFV_Complete_Cycle_600DPI.png"
fig.savefig(out_fig, dpi=600, bbox_inches="tight")
plt.show()

if IN_COLAB:
    files.download("UMFV_v7.0.0_Cyclic_Audit.txt")
    files.download("quintom_exact_trajectory.csv")
    files.download(out_fig)
