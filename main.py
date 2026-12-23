
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

q, kT = 1.602e-19, 0.02585          # C, eV at 300 K
V_TH = 1e7                          # carrier thermal velocity, cm/s

# Eg (eV), density (g/cm^3), Ed (eV), NIEL for 10 MeV protons (MeV cm^2/g),
# ni (cm^-3), minority lifetime (s), mobility (cm^2/Vs)
MATERIALS = {
    "Si":     dict(Eg=1.12, rho=2.33, Ed=21, niel=7.0e-3, ni=1e10,  tau0=1e-4, mu0=1350),
    "GaAs":   dict(Eg=1.42, rho=5.32, Ed=15, niel=6.0e-3, ni=2e6,   tau0=1e-8, mu0=8000),
    "4H-SiC": dict(Eg=3.26, rho=3.21, Ed=25, niel=5.5e-3, ni=5e-9,  tau0=1e-6, mu0=900),
    "GaN":    dict(Eg=3.40, rho=6.15, Ed=30, niel=5.0e-3, ni=2e-10, tau0=1e-8, mu0=1000),
}
SURVIVAL = 0.1      # fraction of defects surviving prompt recombination
SIGMA = 1e-15       # effective capture cross-section, cm^2
REMOVAL = 0.5       # carriers removed per surviving defect
N_REF = 1e17        # defect density that halves mobility, cm^-3
N_DOPE = 1e15       # initial doping, cm^-3
W_DEP = 1e-4        # depletion width, cm

def degrade(m, fluence):
    """fluence: 10 MeV proton equivalent, cm^-2"""
    damage_eV = m["niel"] * 1e6 * m["rho"] * fluence            # eV/cm^3
    Nd = SURVIVAL * 0.8 * damage_eV / (2 * m["Ed"])             # NRT defects
    tau = 1 / (1 / m["tau0"] + SIGMA * V_TH * Nd)
    mu = m["mu0"] / (1 + Nd / N_REF)
    n = np.maximum(N_DOPE - REMOVAL * Nd, 0)
    L_um = np.sqrt(mu * kT * tau) * 1e4                         # diffusion length
    J_leak = q * m["ni"] * W_DEP / (2 * tau)                    # generation current
    return dict(Nd=Nd, tau=tau, mu=mu, n=n, L=L_um, J=J_leak)

if __name__ == "__main__":
    fluence = np.logspace(9, 15, 300)
    fig, ax = plt.subplots(2, 3, figsize=(15, 8))
    panels = [("Nd", "Defect density (cm$^{-3}$)"), ("tau", "Lifetime / initial"),
              ("L", "Diffusion length / initial"), ("n", "Carrier density / initial"),
              ("mu", "Mobility / initial"), ("J", "Leakage current (A/cm$^2$)")]
    for name, m in MATERIALS.items():
        r, r0 = degrade(m, fluence), degrade(m, 0.0)
        for a, (key, label) in zip(ax.flat, panels):
            y = r[key] if key in ("Nd", "J") else r[key] / r0[key]
            a.plot(fluence, y, label=name)
            a.set(xscale="log", xlabel="Fluence (p/cm$^2$)", title=label)
    for a, (key, _) in zip(ax.flat, panels):
        if key in ("Nd", "J"):
            a.set_yscale("log")
        a.grid(alpha=0.3)
    ax[0, 0].legend()
    fig.tight_layout()
    fig.savefig("radiation_damage_results.png", dpi=140)

    F = 1e12   # example mission fluence
    print(f"At {F:.0e} p/cm^2:")
    for name, m in MATERIALS.items():
        r = degrade(m, F)
        print(f"{name:7s} Nd={r['Nd']:.2e}  tau/tau0={r['tau']/m['tau0']:.3f}  "
              f"n/n0={r['n']/N_DOPE:.3f}  J={r['J']:.1e} A/cm^2")
