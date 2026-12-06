---
# Display name
title: Viswanath Pasumarthi

# Name pronunciation (optional)
name_pronunciation: ''

# Full name (for SEO)
first_name: Viswanath
last_name: Pasumarthi

# Pronouns (optional)
pronouns: ''

# Status emoji
status:
  icon:

# Is this the primary user of the site?
superuser: true

# Highlight the author in author lists? (true/false)
highlight_name: true

# Role/position/tagline
role: Computational Scientist and Postdoctoral Research Associate

# Organizations/Affiliations to display in Biography blox
organizations:
  - name: Purdue University
    url: https://www.purdue.edu/

# Social network links
# Need to use another icon? Simply download the SVG icon to your `assets/media/icons/` folder.
profiles:
  - icon: at-symbol
    url: 'mailto:pasumarv@purdue.edu'
    label: E-mail Me
  - icon: brands/x
    url: https://x.com/ChemicalVish
  - icon: brands/github
    url: https://github.com/vpasumarthi
  - icon: brands/linkedin
    url: https://www.linkedin.com/in/vpasumarthi/
  - icon: academicons/google-scholar
    url: https://scholar.google.com/citations?user=-dJHTLsAAAAJ
  - icon: academicons/orcid
    url: https://orcid.org/0000-0001-8104-4918

interests: []

# education:
#   - area: Ph.D. in Chemical Engineering
#     institution: University at Buffalo, The State University of New York
#     icon: ""
#     date_start: ''
#     date_end: ''
#     summary: ''
#     button:
#       text: ''
#       url: ''
#   - area: M.Tech in Chemical Engineering
#     institution: Indian Institute of Technology, Guwahati
#     icon: ""
#     date_start: ''
#     date_end: ''
#     summary: ''
#   - area: B.Tech in Chemical Engineering
#     institution: National Institute of Technology, Calicut
#     icon: ""
#     date_start: ''
#     date_end: ''
#     summary: ''

work:
  - position: Postdoctoral Research Associate
    company_name: Purdue University
    company_url: 'https://www.purdue.edu/'
    icon: ''
    date_start: ''
    date_end: ''
    summary: |2-
      Conducting extensive *ab initio* molecular dynamics simulations for low-temperature electrocatalytic alkane dehydrogenation on Pt-based catalysts. Elucidating effects of solvation and surface charge on adsorption and reactivity.
  - position: Postdoctoral Scholar
    company_name: SUNCAT Center for Interface Science and Catalysis, SLAC National Accelerator Laboratory
    company_url: 'https://suncat.stanford.edu/'
    icon: ''
    date_start: ''
    date_end: ''
    summary: |
      Developed CatEnergy, an open-source Python tool automating free energy computations in catalysis. Led collaborative efforts comparing solvation models for CO₂ electroreduction on copper catalysts. Characterized catalytic activity of CO₂ reduction on multi-faceted crystalline CuNPs using DFT and microkinetic modeling.

# Skills
# Add your own SVG icons to `assets/media/icons/`
skills:
  - name: Technical Skills
    items:
      - name: Python scientific software & automation
        description: ''
        percent: 95
        icon: code-bracket
      - name: DFT, ab initio MD, and multiscale modeling
        description: ''
        percent: 90
        icon: chart-bar
      - name: High performance computing for materials simulations
        description: ''
        percent: 90
        icon: cpu-chip
  - name: Hobbies
    color: '#eeac02'
    color_border: '#f0bf23'
    items:
      - name: Science outreach and mentoring
        description: ''
        percent: 80
        icon: person-simple-walk
      - name: Exploring local trails and parks
        description: ''
        percent: 70
        icon: book-open

languages:
  - name: English
    percent: 100

awards: []
---

I am a computational scientist and postdoctoral research associate working at the intersection of chemistry, catalysis, and materials science. I use *ab initio* molecular dynamics, density functional theory, and multiscale modeling to understand surface reactions that matter for energy conversion and electrocatalysis. My work also includes building open source scientific software and automated workflows in Python that run on high performance computers. I enjoy taking ideas from first principles simulations to practical insight, and collaborating with both academic and industrial teams. I previously worked with the SUNCAT Center at SLAC and am currently based in Lafayette, Indiana, USA.


## Research {#research}

- Computational catalysis and surface reaction mechanisms for energy conversion and electrocatalysis
- Methods across density functional theory, *ab initio* molecular dynamics, and multiscale modeling to bridge atomic-scale insights to device-level behavior
- Python-based scientific software, automated workflows, and high performance computing for large simulation campaigns
- Data-driven modeling and machine learning for materials, integrated with first-principles simulations
- Collaboration with academic and industrial partners to translate simulations into process-level guidance

## 💻 Software & Tools {#software}

- **[PyCD](https://github.com/vpasumarthi/PyCD)** - First-principles kinetic Monte Carlo framework in Python for charge-carrier dynamics in crystalline materials. Sole author. Implements Ewald-summation lattice electrostatics and an extensible engine spanning bulk, gradient-doped, and nanoparticle geometries, built to MolSSI best practices (unit tests, CI/CD, packaging, documentation).
- **[Catalysis-Hub dataset](https://www.catalysis-hub.org/publications/PasumarthiFacetDependence2023)** - Publicly archived dataset of 1,296 reaction energies from a high-throughput VASP DFT screening pipeline I designed at SLAC/SUNCAT, with a documented schema. Companion Python tutorials cover [potential-dependent reaction-energy retrieval](https://github.com/SUNCAT-Center/CatHub/tree/master/tutorials/4_potential_dependent_reaction_energies) and [microkinetic-model input generation](https://github.com/SUNCAT-Center/CatHub/tree/master/tutorials/5_mkm_input_files_generation).
- **[CatEnergy](/projects/catenergy/)** - Object-oriented Python toolkit automating free-energy corrections for catalytic reaction networks, integrated with Catalysis-Hub and adopted as the group standard within SUNCAT. [Source on GitHub](https://github.com/vpasumarthi/catenergy).
- **[aimd-tutorial](https://vpasumarthi.github.io/aimd-tutorial/)** - Open-source Jupyter Book teaching hands-on *ab initio* molecular dynamics: self-contained notebooks with runnable Colab exercises, HPC job templates, and trajectory visualization, auto-published via CI.
- **[atomix](https://github.com/vpasumarthi/atomix)** - Early-stage personal toolkit I am building to explore a natural-language interface to atomistic workflows and foundation machine-learned interatomic potentials (MACE, UMA).

## 📝 Publications {#publications}

**Selected Publications** ([Full list on Google Scholar](https://scholar.google.com/citations?user=-dJHTLsAAAAJ))

- V. Pasumarthi, et al. **Facet-Dependent Catalytic Selectivity for Electrochemical Reduction of CO on Copper.** *J. Phys. Chem. C* 2025, 129, 3498–3509. [[DOI]](https://doi.org/10.1021/acs.jpcc.4c07279)
- V. Pasumarthi, et al. **A Comparative Study of Electrical Double Layer Effects for CO Reduction Reaction Kinetics.** *J. Phys. Chem. C* 2023, 127, 16850–16860. [[DOI]](https://doi.org/10.1021/acs.jpcc.3c02953)
- V. Pasumarthi, et al. **Charge Carrier Transport Dynamics in W/Mo-doped BiVO₄: First Principles-Based Mesoscale Characterization.** *J. Mater. Chem. A* 2019, 7, 3054–3065. [[DOI]](https://doi.org/10.1039/c8ta09899a)
- T. Liu, V. Pasumarthi, et al. **Bimodal Hole Transport in Bulk BiVO₄ from Computation.** *J. Mater. Chem. A* 2018, 6, 3714–3723. [[DOI]](https://doi.org/10.1039/C7TA10170H)
- A. K. Singh, S. Rarotra, V. Pasumarthi, et al. **Formic acid powered reusable autonomous ferrobots for efficient hydrogen generation under ambient conditions.** *J. Mater. Chem. A* 2018, 6, 9209-9219. [[DOI]](https://doi.org/10.1039/C8TA02205D)

## 🎖️ Honors & Awards {#awards}

- **ACS CATL Travel Award** — American Chemical Society, Division of Catalysis Science and Technology
- **Gandhian Young Technological Innovation Award** — SRISTI

## 🎓 Education {#education}

- **Ph.D. in Chemical Engineering** — University at Buffalo, The State University of New York
- **M.Tech in Chemical Engineering** — Indian Institute of Technology, Guwahati
- **B.Tech in Chemical Engineering** — National Institute of Technology, Calicut

