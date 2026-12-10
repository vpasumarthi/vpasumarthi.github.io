---
title: 'PyCD: Python-based Charge Dynamics'
summary: 'Open-source lattice kinetic Monte Carlo software that connects first-principles polaron-hopping parameters to interacting charge-carrier dynamics in crystalline materials.'
logo: /home/pycd-logo.svg
authors: [admin]
hide_date: true
reading_time: false
show_breadcrumb: false
---

PyCD (Python-based Charge Dynamics) is an open-source, object-oriented Python framework for fixed-lattice kinetic Monte Carlo simulations. It was developed as part of a broader effort to model solar energy conversion across multiple scales and physical processes. PyCD addresses the charge transport component, connecting first-principles polaron hopping rates and electrostatic interactions to material-scale properties such as diffusivity and conductivity.

{{< figure src="pycd_architecture.png" alt="PyCD workflow in four steps: set up reads the crystal structure (POSCAR) and sys_config.yml to build hopping neighbors and Ewald electrostatics; pre-production reads simulation_parameters.yml to assign dopant sites and initialize trajectories; the KMC engine runs a loop over event classes (photon absorption, exciton dissociation, polaron hopping, recombination, surface redox) that calculates rates, selects an event, advances the clock and executes the event until the end time; analysis turns the trajectories into transport properties and event rates." caption="**How PyCD fits together.** Set up builds the lattice, hopping network and electrostatics; pre-production places dopants and starts each trajectory; the KMC engine repeats the event loop until the end time; analysis turns the trajectories into transport properties." >}}

The framework supports three-dimensional periodic crystals, slabs with two-dimensional periodicity, and finite particles. Dopants can be distributed randomly, arranged in concentration gradients, or placed at specified lattice sites. This makes it possible to compare material geometries and doping strategies before selecting candidates for experimental testing.

PyCD adapts Ewald summation to the fixed lattice by precomputing geometry-dependent interaction terms and reusing them as site occupancies change.

## Research applications

- Hole transport in BiVO₄. Simulations revealed why fast local hops do not translate into efficient long-range transport. Slower hops between neighboring tetrahedra limit how far holes travel. This finding guided follow-up simulations of sulfur doping as a way to suppress unproductive local hopping.
- Conductivity in W/Mo-doped BiVO₄. Simulations distinguished two possible effects of doping. Conductivity increased primarily because the dopants supplied more mobile electrons, rather than because electrons moved faster.

[Source code](https://github.com/vpasumarthi/PyCD) · [Documentation](https://pycd.readthedocs.io/en/latest/)
