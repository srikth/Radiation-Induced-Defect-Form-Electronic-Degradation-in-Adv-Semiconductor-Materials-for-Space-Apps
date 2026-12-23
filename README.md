# Radiation-Induced Defect Formation and Electronic Degradation in Advanced Semiconductor Materials for Space Applications

<p align="center">
  <strong>A Computational Study of Proton-Induced Radiation Damage and Charge Transport Degradation in Semiconductor Materials</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy" />
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557c" />
  <img src="https://img.shields.io/badge/Domain-Semiconductor%20Physics-purple" />
  <img src="https://img.shields.io/badge/Application-Space%20Electronics-black" />
</p>

## Abstract

Semiconductor devices operating in space environments are continuously exposed to energetic particles, including protons, electrons, and heavy ions. These particles can transfer energy to semiconductor lattices, producing displacement damage and defect states that alter electronic properties and degrade device performance.

This project develops a Python-based computational framework to investigate radiation-induced defect formation and its influence on the electronic transport characteristics of four semiconductor materials: Silicon (Si), Gallium Arsenide (GaAs), 4H-Silicon Carbide (4H-SiC), and Gallium Nitride (GaN).

Using a simplified Non-Ionizing Energy Loss (NIEL)-based displacement damage model and defect-dependent carrier transport relationships, the framework evaluates defect density, minority carrier lifetime, diffusion length, carrier concentration, carrier mobility, and leakage current as functions of proton fluence.

The simulation provides a comparative computational investigation of conventional and wide-bandgap semiconductor materials, with particular relevance to radiation-tolerant electronics, spacecraft instrumentation, satellite systems, and deep-space exploration technologies.

## 1. Research Objectives

- Develop a computational model for proton-induced displacement damage in semiconductor materials.
- Estimate radiation-induced defect density using an NIEL-based approach.
- Investigate defect-assisted minority carrier recombination.
- Analyse degradation in carrier lifetime and diffusion length.
- Model the influence of radiation-induced defects on carrier concentration.
- Investigate mobility degradation under increasing radiation fluence.
- Estimate radiation-induced generation leakage current.
- Compare the radiation response of Si, GaAs, 4H-SiC, and GaN.
- Identify material-dependent degradation trends relevant to space electronics.

## 2. Semiconductor Materials

The framework investigates four semiconductor materials with different electronic and physical properties.

| Material | Bandgap (eV) | Density (g/cm³) | Displacement energy (eV) |
|---|---:|---:|---:|
| Silicon (Si) | 1.12 | 2.33 | 21 |
| Gallium Arsenide (GaAs) | 1.42 | 5.32 | 15 |
| 4H-Silicon Carbide | 3.26 | 3.21 | 25 |
| Gallium Nitride (GaN) | 3.40 | 6.15 | 30 |

The material-dependent parameters are specified in the computational model and used to investigate differences in predicted radiation response.

## 3. Radiation Damage Modelling

### 3.1 Non-Ionizing Energy Loss

The computational framework estimates the energy transferred into displacement damage using a simplified NIEL-based relationship:

\[
E_{\mathrm{damage}}=
\mathrm{NIEL}\times 10^6\times\rho\times\Phi
\]

where:

- NIEL represents the non-ionizing energy loss coefficient in MeV cm²/g.
- \(\rho\) is material density in g/cm³.
- \(\Phi\) is proton fluence in protons/cm².
- \(10^6\) converts MeV into eV.

The resulting energy density is expressed in eV/cm³.

### 3.2 Displacement Defect Density

Defect production is estimated using a simplified NRT-type displacement relationship:

\[
N_d=
\frac{S\cdot0.8\cdot E_{\mathrm{damage}}}
{2E_d}
\]

where:

- \(S\) represents the assumed surviving defect fraction.
- \(E_d\) is the displacement threshold energy.
- \(0.8\) is the assumed displacement damage efficiency factor.

The model uses:

\[
S=0.1
\]

This accounts approximately for prompt defect recombination through an assumed surviving fraction.

### 3.3 Carrier Lifetime Degradation

Radiation-induced defects introduce additional carrier capture and recombination pathways.

The effective minority carrier lifetime is represented as:

\[
\frac{1}{\tau}=
\frac{1}{\tau_0}+
\sigma v_{\mathrm{th}}N_d
\]

where:

- \(\tau_0\) is the initial minority carrier lifetime.
- \(\sigma\) is the effective capture cross-section.
- \(v_{\mathrm{th}}\) is the carrier thermal velocity.
- \(N_d\) is the radiation-induced defect density.

The effective capture cross-section is assumed to be:

\[
\sigma=10^{-15}\ \mathrm{cm^2}
\]

### 3.4 Carrier Mobility Degradation

Mobility degradation is modelled using a defect-density-dependent relationship:

\[
\mu=
\frac{\mu_0}
{1+\frac{N_d}{N_{\mathrm{ref}}}}
\]

where:

- \(\mu_0\) is initial carrier mobility.
- \(N_{\mathrm{ref}}\) is the characteristic defect density.

The simulation uses:

\[
N_{\mathrm{ref}}=10^{17}\ \mathrm{cm^{-3}}
\]

### 3.5 Carrier Concentration Degradation

The effective carrier concentration is approximated by:

\[
n=\max(N_{\mathrm{dope}}-RN_d,0)
\]

where:

- \(N_{\mathrm{dope}}\) is the initial doping concentration.
- \(R\) represents the assumed number of carriers removed per surviving defect.

The model uses:

\[
N_{\mathrm{dope}}=10^{15}\ \mathrm{cm^{-3}}
\]

and:

\[
R=0.5
\]

This is a simplified carrier-compensation model rather than a full semiconductor charge-neutrality calculation.

### 3.6 Diffusion Length

The minority carrier diffusion length is calculated using the Einstein relation:

\[
L=\sqrt{D\tau}
\]

where the diffusion coefficient is approximated by:

\[
D=\mu\frac{kT}{q}
\]

Therefore:

\[
L=\sqrt{\mu\frac{kT}{q}\tau}
\]

The implementation uses the numerical value of thermal energy in eV, which is equivalent to \(kT/q\) in volts.

The resulting diffusion length is converted from centimetres into micrometres for visualization.

### 3.7 Radiation-Induced Leakage Current

A simplified generation-current density model is implemented:

\[
J_{\mathrm{leak}}=
\frac{qn_iW_{\mathrm{dep}}}{2\tau}
\]

where:

- \(q\) is the elementary charge.
- \(n_i\) is intrinsic carrier concentration.
- \(W_{\mathrm{dep}}\) is depletion-region width.
- \(\tau\) is the effective carrier lifetime.

The model uses a fixed depletion width of:

\[
W_{\mathrm{dep}}=10^{-4}\ \mathrm{cm}
\]

## 4. Computational Methodology

The implementation uses Python, NumPy, and Matplotlib to perform material-dependent numerical simulations.

The computational workflow consists of:

1. Defining the semiconductor material parameters.
2. Generating a logarithmically spaced proton fluence range.
3. Calculating radiation-induced energy deposition.
4. Estimating surviving displacement defect density.
5. Calculating effective minority carrier lifetime.
6. Evaluating carrier mobility and concentration.
7. Computing minority carrier diffusion length.
8. Estimating leakage current density.
9. Normalizing selected electronic properties against their initial values.
10. Generating comparative material-response plots.

The investigated proton fluence range is:

\[
10^9\leq\Phi\leq10^{15}
\quad\mathrm{protons/cm^2}
\]

The computational model uses 300 logarithmically spaced fluence points.

## 5. Simulation Results and Discussion

The simulation generates six comparative plots to investigate the influence of increasing proton fluence on semiconductor properties.

![Radiation-induced semiconductor degradation simulation](radiation_damage_results.png)

### 5.1 Defect Density

The first visualization compares radiation-induced defect density across the four semiconductor materials.

The predicted defect population increases with proton fluence.

The differences between materials arise from their specified density, NIEL coefficient, and displacement threshold energy.

The GaAs model produces the highest defect density across the investigated fluence range, while 4H-SiC produces comparatively lower defect density under the selected parameters.

### 5.2 Minority Carrier Lifetime

The second visualization examines normalized minority carrier lifetime.

The model predicts a reduction in carrier lifetime as defect density increases because additional defect-assisted recombination pathways are introduced.

The predicted degradation is material-dependent and reflects the different initial lifetimes and radiation-induced defect densities.

### 5.3 Diffusion Length

The third visualization presents normalized minority carrier diffusion length.

The diffusion length decreases as radiation-induced defects reduce carrier lifetime and mobility.

This behaviour is particularly relevant to semiconductor detector technologies, photovoltaic devices, and charge-collection systems used in radiation environments.

### 5.4 Carrier Concentration

The fourth visualization investigates normalized carrier concentration.

The simplified defect-compensation model predicts a reduction in effective carrier concentration as radiation-induced defects accumulate.

The abrupt reductions in the plotted curves occur when the model reaches its zero-carrier-concentration lower bound.

These transitions should be interpreted as consequences of the assumed mathematical model, not experimentally established material failure thresholds.

### 5.5 Carrier Mobility

The fifth visualization compares normalized carrier mobility.

The model predicts a gradual reduction in mobility with increasing defect density.

The differences between the material curves are determined by the specified characteristic defect density and the radiation damage calculation.

### 5.6 Leakage Current

The sixth visualization examines radiation-induced generation leakage current density.

The predicted leakage current depends on intrinsic carrier concentration and effective carrier lifetime.

The large differences between materials are strongly influenced by their assigned intrinsic carrier concentrations.

The results illustrate how radiation-induced lifetime degradation can affect semiconductor leakage behaviour under the assumptions of the model.

## 6. Simulation Configuration

| Parameter | Value |
|---|---:|
| Temperature | 300 K |
| Thermal energy | 0.02585 eV |
| Carrier thermal velocity | \(10^7\) cm/s |
| Defect survival fraction | 0.1 |
| Effective capture cross-section | \(10^{-15}\) cm² |
| Initial doping concentration | \(10^{15}\) cm⁻³ |
| Characteristic defect density | \(10^{17}\) cm⁻³ |
| Depletion width | \(10^{-4}\) cm |
| Proton fluence range | \(10^9-10^{15}\) cm⁻² |
| Number of fluence points | 300 |

## 7. Technologies and Tools

| Technology | Application |
|---|---|
| Python | Computational implementation |
| NumPy | Numerical calculations |
| Matplotlib | Scientific visualization |
| Semiconductor Physics | Electronic property modelling |
| Radiation Physics | Displacement damage modelling |
| NIEL | Radiation energy deposition |
| Numerical Methods | Parametric simulation |

## 8. Installation and Execution

### Clone the repository

```bash
git clone https://github.com/srikth/Radiation-Induced-Defect-Form-Electronic-Degradation-in-Adv-Semiconductor-Materials-for-Space-Apps.git
```

### Navigate into the project

```bash
cd Radiation-Induced-Defect-Form-Electronic-Degradation-in-Adv-Semiconductor-Materials-for-Space-Apps
```

### Install dependencies

```bash
pip install numpy matplotlib
```

### Execute the simulation

```bash
python main.py
```

The simulation generates:

- `radiation_damage_results.png`
- A comparative numerical report at a proton fluence of \(10^{12}\) protons/cm².

## 9. Project Structure

```text
Radiation-Induced-Defect-Formation/
│
├── main.py
│
├── radiation_damage_results.png
│
├── README.md
│
└── requirements.txt
```

## 10. Model Assumptions and Limitations

The current implementation represents a simplified analytical and computational model of radiation-induced semiconductor degradation.

Important assumptions include:

- A fixed 10 MeV proton-equivalent NIEL coefficient for each material.
- Simplified NRT-type displacement defect estimation.
- A constant surviving defect fraction.
- A single effective defect capture cross-section.
- Constant temperature and carrier thermal velocity.
- Simplified defect-dependent mobility degradation.
- Linear carrier compensation with a zero-concentration lower bound.
- A fixed depletion-region width.
- Simplified generation-current modelling.

The model does not explicitly account for defect charge states, multiple defect energy levels, defect clustering, annealing, temperature-dependent recombination, energy-dependent particle transport, or detailed semiconductor device geometry.

The numerical results are model predictions and should not be interpreted as experimentally measured radiation hardness or validated material performance.

## 11. Future Research Directions

Potential extensions include:

1. **Defect-Level Modelling:** Incorporating multiple radiation-induced defect states and their energy distributions within the semiconductor bandgap.
2. **SRH Recombination:** Implementing Shockley-Read-Hall recombination with defect-specific capture parameters.
3. **Temperature Dependence:** Investigating radiation damage under different operating temperatures.
4. **Particle Energy Dependence:** Extending the model to different proton energies and heavy-ion environments.
5. **Defect Annealing:** Modelling thermal recovery and defect evolution over time.
6. **TCAD Integration:** Comparing analytical predictions with semiconductor device simulations.
7. **Monte Carlo Radiation Transport:** Integrating particle transport and energy deposition calculations.
8. **Radiation Hardness Optimization:** Investigating semiconductor material selection for spacecraft electronics and radiation detectors.
9. **Experimental Validation:** Comparing model predictions against published proton irradiation measurements.

## 12. Scientific Significance

This project provides a computational framework for investigating radiation-induced degradation in semiconductor materials relevant to space-based electronic systems.

By combining displacement damage estimation with simplified carrier recombination and transport models, the framework establishes a basis for comparing conventional silicon technology with wide-bandgap semiconductor materials.

The broader research direction is to understand how radiation-induced defects influence electronic material properties and how semiconductor technologies can be evaluated for reliable operation in harsh space environments.

## Author

**Srikanth Shanmugam**

Computational Physics | Applied Physics | Astronomy and Astrophysics

GitHub: [@srikth](https://github.com/srikth)

---

**Keywords:** Radiation-Induced Defects, Semiconductor Physics, Proton Irradiation, Non-Ionizing Energy Loss, NIEL, Displacement Damage, Silicon, Gallium Arsenide, Silicon Carbide, Gallium Nitride, Carrier Recombination, Carrier Mobility, Diffusion Length, Leakage Current, Space Electronics, Computational Physics.

