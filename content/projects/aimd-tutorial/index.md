---
title: 'AIMD tutorial: from setup to analysis'
summary: 'Three executable notebooks connect VASP setup exercises with trajectory analysis, documented data provenance, and explicit scientific limits.'
authors: [admin]
hide_date: true
reading_time: false
show_breadcrumb: false
---

A personal instructional project for researchers starting *ab initio* molecular dynamics. I built this Jupyter Book around three self-contained notebooks that connect simulation setup with Python analysis and make the origin and limits of each dataset explicit.

[Read the tutorial](https://vpasumarthi.github.io/aimd-tutorial/) · [Explore the source](https://github.com/vpasumarthi/aimd-tutorial)

**Local development preview:** the own-data workflow described below is verified in the local checkout but has not been published. The public tutorial, GitHub, and Colab links do not yet include these changes.

{{< aimd-workflow alt="Two separate tutorial routes: setup sketches lead to licensed VASP runs on HPC; published trajectories or synthetic REPORT excerpts feed Python analysis locally or in Colab." caption="Bundled practice route. Original schematic: gray atoms represent Pt, coral O, and white H; the drawings are not simulation snapshots or exact atom counts. The setup and analysis routes are independent. The notebooks analyze supplied data; they do not launch VASP or claim that the setup sketches generated those data." >}}

## Three worked examples

- **Bulk liquid water.** A 64-water VASP setup sketch accompanies analysis of a published trajectory: radial distribution functions, periodic unwrapping checks, and qualitative mean squared displacement. The short, thinned sample supports a teaching exercise, not a converged diffusion estimate.
- **Water on Pt(111).** A minimal Pt₁₂ + 10 H₂O setup introduces slab construction. Analysis then uses a separate, published Pt₁₄₄ + 151 H₂O trajectory to examine water density, orientation, and lateral pair correlations. The small setup did not generate the analysis data.
- **Constrained MD.** A single-distance Blue-Moon exercise covers constraint syntax, defensive REPORT parsing, gradient estimation, and integration. Synthetic excerpts demonstrate the workflow and uncertainty calculations; they are not research free energies.

## Bring back your own constrained-MD outputs

The local constrained-MD update supports a manual **prepare → run on your cluster → retrieve outputs → analyze** workflow. It provides INCAR, ICONST, and KPOINTS templates plus a run-and-return guide. Learners supply physically prepared structures, licensed POTCAR files, and their cluster’s job script; the notebook does not connect to a cluster, submit jobs, or retrieve files.

After a run, learners list their full REPORT files, target distances, provenance, and per-window equilibration cutoffs in a JSON manifest. Setting `ROUTE = "user"` and `MANIFEST` in the notebook’s configuration cell selects those files without editing the analysis code. Supported inputs use one primitive distance constraint; missing or invalid files stop execution rather than falling back to samples. The separate `sample` route remains available for practice with explicitly synthetic data.

**Validation boundary:** the local book executed all 21 code cells and rendered 11 figures without warnings or errors. Eight focused checks exercised sample analysis, generated user-file fixtures, and invalid inputs; five earlier regression checks also passed. This verifies execution and handling of test inputs, not a real VASP run, physical convergence, cluster access, or public Colab downloads. Own-data support here applies to constrained MD; the bulk-water and Pt-water notebooks still analyze their bundled published trajectories.

## What the analysis looks like

{{< figure src="visuals/pt-water-density.png" alt="Oxygen and hydrogen number-density profiles versus distance above the top Pt plane, computed from the published Pt144 plus 151-water trajectory subset." caption="**Published trajectory.** Oxygen and hydrogen density from 453 analyzed frames after the notebook discards the first 50. The far-side peak belongs to water beside the opposite periodic Pt face. Replotted from the tutorial analysis of Yong-Bin Zhuang’s [ElectroFace dataset](https://doi.org/10.12463/AI4EC/8NPZZC), associated with Le et al. (2017), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This short subset illustrates analysis, not convergence." >}}

{{< figure src="visuals/synthetic-profile.png" alt="Clearly labeled synthetic integrated free-energy profile over constrained O-H distances of 1.0 to 2.0 angstrom, with an illustrative uncertainty band." caption="**Synthetic teaching data, not a research result.** The constrained-MD notebook parses 11 synthetic REPORT windows and integrates their gradient estimates. Shading is one propagated standard error assuming independent windows; it excludes quadrature error and is not a simultaneous confidence band. The vertical scale is illustrative." >}}

[Figure sources, transformations, and reproduction details](visuals/provenance.txt) · [Rendering script](visuals/render.py)

## Real trajectories, explicit provenance

The bulk-water example uses a temporal subset from Guo, Ambrosio, and Pasquarello’s [Materials Cloud dataset](https://doi.org/10.24435/materialscloud:2019.0030/v1). The Pt-water example uses an [ElectroFace trajectory](https://doi.org/10.12463/AI4EC/8NPZZC) associated with Le *et al.* (2017). Both source datasets are licensed CC BY 4.0. All atoms are retained while frames are selected in time and converted to compressed extended XYZ.

These published trajectories are separate from the VASP input sketches. The constrained-MD files are deterministic synthetic teaching data, clearly marked in their filenames and notebook. Dataset READMEs record attribution, selected frames, transformations, and regeneration steps; metadata records checksums for the two trajectory subsets.

## Reproducibility in the workflow

Structure setup and analysis run locally or in Colab using Python, ASE, pymatgen, NumPy, SciPy, and Matplotlib. VASP simulations require a separate licensed installation and HPC resources; the notebooks do not launch them.

The book configuration forces notebook execution and stops on execution errors. Analysis code checks missing data, system composition, periodic geometry, and malformed constrained-MD records rather than silently accepting invalid inputs. The source includes dependency requirements and scripts to recreate the teaching datasets.

To explore the implementation, start with the [bulk-water notebook](https://github.com/vpasumarthi/aimd-tutorial/blob/main/notebooks/01_bulk_water.ipynb), [Pt-water notebook](https://github.com/vpasumarthi/aimd-tutorial/blob/main/notebooks/02_water_on_pt111.ipynb), or [constrained-MD notebook](https://github.com/vpasumarthi/aimd-tutorial/blob/main/notebooks/03_constrained_md.ipynb).

[Back to Software & Tools](/#software)
