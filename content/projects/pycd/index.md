---
title: 'PyCD: Python-based Charge Dynamics'
summary: 'Open-source lattice kinetic Monte Carlo software that connects first-principles polaron-hopping parameters to interacting charge-carrier dynamics in crystalline materials.'
authors: [admin]
hide_date: true
reading_time: false
show_breadcrumb: false
---

PyCD (Python-based Charge Dynamics) is an open-source, object-oriented Python framework for fixed-lattice kinetic Monte Carlo simulations. It was developed as part of a broader effort to model solar energy conversion across multiple scales and physical processes. PyCD addresses the charge transport component, connecting first-principles polaron hopping rates and electrostatic interactions to material-scale properties such as diffusivity and conductivity.

{{< figure src="pycd_structure.png" alt="PyCD structure: data files, the workflow from system setup to mean squared displacement, and the simulation engine (lattice, neighbors, electrostatics, kinetic Monte Carlo, analysis)" caption="**How PyCD fits together.** Data files feed the workflow, from system setup to mean squared displacement, which runs on the simulation engine." >}}

The framework supports three-dimensional periodic crystals, slabs with two-dimensional periodicity, and finite particles. Dopants can be distributed randomly, arranged in concentration gradients, or placed at specified lattice sites. This makes it possible to compare material geometries and doping strategies before selecting candidates for experimental testing.

PyCD adapts Ewald summation to the fixed lattice by precomputing geometry-dependent interaction terms and reusing them as site occupancies change. It uses Ewald-based treatments for periodic bulk and slab systems and a nonperiodic electrostatic treatment for finite particles.

## Research applications

- Hole transport in BiVO₄. Simulations revealed why fast local hops do not translate into efficient long-range transport. Slower hops between neighboring tetrahedra limit how far holes travel. This finding guided follow-up simulations of sulfur doping as a way to suppress unproductive local hopping.
- Conductivity in W/Mo-doped BiVO₄. Simulations distinguished two possible effects of doping. Conductivity increased primarily because the dopants supplied more mobile electrons, rather than because electrons moved faster.

[Source code](https://github.com/vpasumarthi/PyCD) · [Documentation](https://pycd.readthedocs.io/en/latest/)
