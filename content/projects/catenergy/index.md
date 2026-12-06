---
title: 'CatEnergy: free energies for catalytic reaction networks'
summary: 'An open-source Python package that turns DFT energies into potential-dependent free energies and writes CatMAP microkinetic-model inputs.'
authors: [admin]
hide_date: true
reading_time: false
show_breadcrumb: false
---

CatEnergy turns DFT energies for a catalytic reaction network into free energies at a chosen temperature, pH and electrode potential, and writes them as input files for [CatMAP](https://github.com/SUNCAT-Center/catmap) microkinetic models. I started it at the SUNCAT Center (SLAC National Accelerator Laboratory and Stanford University).

[Explore the source on GitHub](https://github.com/vpasumarthi/catenergy)

{{< figure src="catenergy_architecture.png" alt="CatEnergy workflow: Catalysis-Hub DFT energies, vibrational frequencies, the reaction mechanism and run settings feed three blocks (free-energy analysis, electrode and electrolyte models, writers), which produce free-energy diagrams, descriptor maps and CatMAP inputs for product distributions." caption="**How CatEnergy fits together.** Inputs on the left feed three blocks; the writers produce free-energy diagrams, descriptor maps and CatMAP input files, and CatMAP turns those into product distributions." >}}

## What it does

- **Free-energy analysis.** Gases use the ideal-gas approximation, adsorbates the harmonic approximation at their most stable site, and transition states come from nudged elastic band (NEB) paths at each potential.
- **Electrode and electrolyte models.** Potentials on the standard hydrogen electrode (SHE) scale through the computational hydrogen electrode, field and solvation corrections, and charge extrapolation.
- **Writers.** CatMAP input files for each potential, energy tables, and free-energy diagrams.

## Where it was used

CatEnergy produced the free energies behind the facet-dependent CO reduction study on copper (J. Phys. Chem. C, 2025). That study's 1,296 reaction energies are public on [Catalysis-Hub](https://www.catalysis-hub.org/publications/PasumarthiFacetDependence2023), and the package's tutorial runs on Cu(100) data from it.

## Software practice

- Installs with pip and runs on Python 3.10 to 3.13 with current pandas, NumPy and ASE.
- GitHub Actions runs the tests on every push, including a full run of the Cu(100) tutorial whose CatMAP input files must match reference output.
- Released under the GNU General Public License v3.0.

## History

CatEnergy began in 2022 as the `cathub.cat_energy` module of SUNCAT's [CatHub](https://github.com/SUNCAT-Center/CatHub). After CatHub deprecated the module in August 2026, I moved it to its own repository with its full commit history, so it no longer needs CatHub.
