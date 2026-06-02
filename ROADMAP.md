# Portfolio Website Roadmap

This repo is the public professional website for Viswanath Pasumarthi. It should give recruiters, hiring managers, collaborators, and faculty search committees a fast, accurate view of the work: computational catalysis, DFT/AIMD, scientific Python software, high performance computing, and research-to-application translation.

The site is not the source of truth for career facts. Use `~/Gits/my-cv/profile.md` as the canonical source for bio, dates, roles, publications, awards, skills, and career narrative. Use `~/Gits/my-resume/` for the current resume PDF.

## Operating Model

- Track concrete work in GitHub Issues.
- Keep this file as the product view: goals, milestones, epics, priorities, and task inventory.
- Every content-changing issue must name the source it used, usually `~/Gits/my-cv/profile.md`, `~/Gits/my-resume/`, Google Scholar, ORCID, or a manuscript/project repo.
- Do not fabricate dates, publications, awards, metrics, or affiliations.
- Prefer small, reviewable website changes over broad redesigns.

## Priority Rubric

- P0: Blocks launch credibility, deployment, or basic correctness.
- P1: Important career-facing MVP work.
- P2: Useful polish, automation, and discoverability.
- P3: Later ideas that are not needed for the current career push.

## Size Rubric

- S: A focused edit or audit that should fit in one short session.
- M: One coherent feature, page, or audit with verification.
- L: Cross-page work or a feature that touches multiple repo boundaries.
- XL: Split before implementation.

## Current Snapshot - 2026-05-31

- Hugo Blox site exists with a GitHub Pages workflow.
- Home page is mostly a single resume/biography landing page.
- Author profile content exists in `content/authors/admin/_index.md`.
- `static/uploads/Resume.pdf` exists, but needs a source-of-truth freshness check.
- `config/_default/hugo.yaml` still has `baseURL: 'https://example.com/'`.
- `config/_default/params.yaml` still has template metadata, including empty identity name, HugoBlox template description, and `BuildLore` Twitter handle.
- `README.md` is still the upstream HugoBlox starter README, not a project README.
- Only unrelated working-tree changes observed before this roadmap were agent-structure files: `CLAUDE.md` symlink state and untracked `AGENTS.md`.

## Product Goals

1. Career credibility: the first viewport should clearly answer who Vish is, what he does, and why his computational science/software background is relevant to industry, national labs, and faculty-facing roles.
2. Accurate public record: bio, role, publications, awards, resume, links, and project descriptions stay synced with canonical sources.
3. Portfolio depth: selected software and research projects should have inspectable pages with problem, method, output, and relevance.
4. Low-maintenance publishing: build, deploy, and update workflows should be boring, documented, and easy to verify.

## Milestones

### M0 - Site Trust and Deployment

Goal: remove template leftovers and verify the site can be built and deployed without credibility issues.

Acceptance:
- `pnpm install` and `pnpm build` or the repo-approved build path succeeds locally.
- GitHub Pages workflow is understood and documented.
- Production URL/baseURL is correct.
- README describes this repo, not the upstream starter template.
- Site metadata uses Vish's name, tagline, and description.
- No visible HugoBlox starter content remains in public-facing metadata or docs.

### M1 - Career MVP

Goal: make the site useful for current job search and interview follow-up.

Acceptance:
- Homepage communicates computational scientist/software builder positioning clearly.
- Current resume PDF is refreshed from `~/Gits/my-resume/`.
- Profile content is audited against `~/Gits/my-cv/profile.md`.
- Contact/social links are current.
- Selected work sections point to project pages or external repos with enough context.

### M2 - Portfolio Depth

Goal: turn the website from a profile page into a portfolio that demonstrates judgment and technical range.

Acceptance:
- Project pages exist for the most relevant software/research assets.
- Each project page explains problem, method, output, and relevance without overclaiming.
- Figures/screenshots are real project artifacts or generated from source data, not decorative filler.
- Publications and software sections cross-link naturally.

### M3 - Maintenance and Automation

Goal: keep the website current with minimal repeated manual work.

Acceptance:
- Resume/profile update path is documented.
- Publication import workflow is reviewed or fixed.
- Stale-content audit can be run periodically.
- Important website updates can flow from `BRAG.md`, `profile.md`, or related repos without rewriting from scratch.

## Epics

### Site Trust and Deployment

Scope:
- Build/deploy verification.
- Correct baseURL/domain.
- README replacement.
- Template metadata cleanup.
- Workflow documentation.

Representative tasks:
- P0 S: Verify local build and GitHub Pages build assumptions.
- P0 S: Set correct `baseURL` or document why the workflow-supplied Pages URL overrides it.
- P0 S: Replace template README with a project-specific README.
- P0 S: Clean HugoBlox template metadata in `config/_default/params.yaml`.
- P0 S: Confirm the public site URL renders the expected homepage.

### Profile and Resume Sync

Scope:
- `content/authors/admin/_index.md`
- `static/uploads/Resume.pdf`
- links to GitHub, LinkedIn, Scholar, ORCID, email
- career-positioning text

Representative tasks:
- P0 M: Audit website profile against `~/Gits/my-cv/profile.md`.
- P1 S: Refresh `static/uploads/Resume.pdf` from the current resume build.
- P1 M: Tighten homepage positioning for industry roles while preserving academic credibility.
- P1 S: Verify contact/social links and remove stale accounts if needed.

### Project Showcases

Scope:
- Software and research project pages for the most useful proof points.
- Cross-links to GitHub repos, manuscripts, tutorials, and selected figures.

Representative tasks:
- P1 M: Define project page template and content checklist.
- P1 M: Add a CatEnergy project page.
- P1 M: Add a PyCD project page.
- P1 M: Add an AIMD tutorial project page.
- P1 M: Add an Atomix project page once the package direction is stable.
- P2 M: Add MLIP/free-energy-barrier proof-of-concept page after the MLIP repo has a clearer intended-work task.
- P2 M: Add ADH@Pt manuscript/research showcase page after figures and claims are source-backed.

### Research, Publications, and Talks

Scope:
- selected publications
- manuscript pages
- talks/posters/decks
- Google Scholar/ORCID consistency

Representative tasks:
- P1 M: Audit selected publications against Google Scholar/ORCID and `profile.md`.
- P1 M: Add a talks or presentations section if recent decks are useful for interview follow-up.
- P2 M: Review `.github/workflows/import-publications.yml` and decide whether to keep, fix, or remove it.
- P2 S: Add DOI/link consistency checks for selected publications.

### Design, UX, and SEO

Scope:
- first viewport clarity
- mobile rendering
- typography and spacing
- metadata for search/social previews
- accessibility basics

Representative tasks:
- P1 M: Verify first viewport and mobile layout with a local screenshot pass.
- P1 S: Ensure the site description and title are accurate for search/social cards.
- P2 S: Add or update Open Graph image if needed.
- P2 M: Improve section navigation if the single-page layout gets too dense.
- P2 S: Check basic accessibility: headings, link labels, contrast, and image alt text.

### Automation and Maintenance

Scope:
- repeatable update workflow
- profile/resume sync
- stale content detection
- release/deploy checks

Representative tasks:
- P2 M: Document the profile-to-website update workflow.
- P2 M: Add a periodic stale-content audit issue template or checklist.
- P2 M: Explore a script to compare visible website facts against `profile.md`.
- P3 M: Feed selected `BRAG.md` accomplishments into future website update candidates.

## Ready-To-Delegate Tasks

### Website Trust Audit

Priority: P0
Size: M
Compute: light agent

Goal: find and fix public credibility blockers left from the HugoBlox starter.

Scope:
- `README.md`
- `config/_default/hugo.yaml`
- `config/_default/params.yaml`
- `.github/workflows/deploy.yml`
- public-facing template strings

Acceptance:
- List every template/starter value that remains.
- Propose exact replacements using only `~/Gits/my-cv/profile.md` or repo-local facts.
- Run the local build if dependencies are available.
- Do not change biographical facts without citing the source.

### Profile Sync Audit

Priority: P0
Size: M
Compute: light agent

Goal: compare the website profile and resume PDF against canonical career sources.

Scope:
- `content/authors/admin/_index.md`
- `static/uploads/Resume.pdf`
- `~/Gits/my-cv/profile.md`
- `~/Gits/my-resume/`

Acceptance:
- Report mismatches, stale claims, missing high-value items, and uncertain items.
- Separate factual corrections from positioning suggestions.
- Do not rewrite the website unless explicitly asked.

### Project Showcase Plan

Priority: P1
Size: M
Compute: light agent

Goal: decide which project pages should exist first and what each page must prove.

Scope:
- CatEnergy
- PyCD
- AIMD tutorial
- Atomix
- ADH@Pt manuscript
- MLIP manuscript/proof-of-concept

Acceptance:
- Propose 4-6 project pages in priority order.
- For each page, define audience, proof point, source repo/files, figures/assets, and acceptance criteria.
- Flag claims that need source verification before publishing.

## Initial Issue Seeds

Use these as the first GitHub Issues:

1. P0 M: Website Trust Audit
2. P0 M: Profile Sync Audit
3. P0 S: Replace template README with a project README
4. P0 S: Fix site metadata and baseURL/domain assumptions
5. P1 S: Refresh public resume PDF
6. P1 M: Define project showcase template
7. P1 M: Add first two project showcase pages
8. P1 M: Verify mobile/desktop first viewport
9. P2 M: Review publication import workflow
10. P2 M: Document profile/resume update workflow

## Recommended Next Task

Start with **Website Trust Audit**. It is the best first task because visible template metadata, `example.com`, and a starter README can hurt credibility before any deeper portfolio feature matters.
