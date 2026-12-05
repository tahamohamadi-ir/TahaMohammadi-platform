# Neuro resources register

فهرست همه‌ی منابع بیرونی‌ای که برای درس‌های علوم اعصاب شناختی و Neuro Lab بررسی شد: هر منبع چیست،
مجوزش چیست، کجا ذخیره شده، چه اعتباری (credit) لازم دارد و حکم استفاده. بررسی در ۲۰۲۶-۱۲-۰۵ انجام شد؛
پیش از هر استفاده‌ی واقعی، مجوز همان فایل را دوباره در منبع اصلی ببینید.

Reviewed 2026-12-05. Licences were read at the source (GitHub `LICENSE`/`ATTRIBUTION` files,
licence pages, Sketchfab `license.txt`). Notes that came inside the downloaded packs were treated as
hints only and re-checked.

## Rules this register applies

- The site is commercial (paid courses). **NC, research-only, "Standard" or unknown licences are not used on
  the site**; they may be read as reference.
- CC BY: credit line on the page that shows the asset (and in a site-wide credits page).
- CC BY-SA: allowed, but the derived asset (the GLB/PNG we make from it) must also be CC BY-SA and say so.
  Our own code stays ours; only the derived asset is share-alike.
- We never embed third-party viewers or pages; we take licensed data and draw it ourselves.
- Diagrams stay language-neutral; labels come from our own text in both languages. Baked-in English labels
  (e.g. the "Labels" mesh of Brain Diagram) are hidden.
- The professor's slides are never a source.
- Downloads are data. Nothing from them is executed; code from them is read, not run.

## Verdicts

| verdict | meaning |
|---|---|
| **use now** | licence fits; useful for a current lesson widget or figure |
| **Neuro Lab** | licence fits; for the later 3D/interactive Neuro Lab |
| **reference** | read for ideas, accuracy or structure; nothing copied |
| **no** | licence blocks use on the site |

Local root: `D:\Project\neuro-art` (owner's machine; not in any repo). Extracted packs: `D:\Project\neuro-art\_x\`.

## 1. 3D anatomy models

| resource | what | licence (checked) | local | verdict |
|---|---|---|---|---|
| **Brain Diagram** — Aeceus, [Sketchfab](https://sketchfab.com/3d-models/brain-diagram-4a8c8a85ec3243f4bfed6017b468460a) | 4.3 MB GLB, 112k tris, **separate meshes: frontal, parietal, temporal, occipital, cerebellum, brainstem+nerves**, plus a "Labels" mesh with English text | CC BY 4.0 | `brain_diagram.glb`, `_x/brain_diagram/` (gltf + `license.txt`), `Brain_Diagram.usdz` | **use now** — first choice for the 3D exploded brain; hide "Labels", decimate/Draco to ≤1 MB |
| **Brain Project** — Dean Lavery, [Sketchfab](https://sketchfab.com/3d-models/brain-project-24ec03412dd8432bb0d3e750a72608e0) | 3.1 MB GLB, 95k tris, 6 parts ("Brain_Part_01…06"), one colour texture | CC BY 4.0 | `brain_project.glb`, `_x/brain_project/`, `Brain_Project.usdz` | Neuro Lab (backup; parts unnamed) |
| **Rhodopsin overlay** — Dr_Ben_Peters, [Sketchfab](https://sketchfab.com/3d-models/rhodopsin-overlay-4848e7ee006d421e97193f9dc12655a4) | 9.7 MB GLB, 395k tris, PDB 1GZM/3PXO ribbons, atoms, labels | CC BY 4.0 | `rhodopsin_overlay.glb`, `_x/rhodopsin_overlay/` | Neuro Lab (phototransduction); too heavy for a lesson as is |
| **BodyParts3D 4.0** — DBCLS, [archive](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/) | whole-body OBJ meshes, IS-A and PART-OF trees, 99 % reduced | **CC BY 4.0** (official [licence page](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html); older 2.x/3.x was CC BY-SA 2.1 JP) | `isa_BP3D_4.0_obj_99.zip` (143 MB), `partof_BP3D_4.0_obj_99.zip` (65 MB) | **use now** — the best source for our own region meshes (thalamus, hippocampus, amygdala, eye parts…). Credit: "BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International" |
| **Brain Architecture Studio** region GLBs (toby-bridges) | 49 `FJ*.glb` brain region meshes + `regions.ts` mapping | meshes BodyParts3D (repo cites CC BY-SA 2.1 JP; the FJ ids are 4.0-era, so we can rebuild them from the 4.0 archive under CC BY 4.0); code MIT | `_x/Anatomy_02_Brain/02-Brain/regions/` | reference — use its FJ id list to pick meshes from our own 4.0 archive |
| **Brain Project** (itayinbarr/brainproject, different from Sketchfab one) | 4.5 MB GLB, **437 named meshes**, 1.38 M tris: arteries, sinuses, nuclei, white matter, nerves | code Apache 2.0; model CC BY-SA 4.0 (Z-Anatomy derived, per pack README; re-check upstream) | `_x/Anatomy_02_Brain/02-Brain/BrainProject/brain.glb` | Neuro Lab (vasculature, nuclei); share-alike applies |
| **OrganUI Ear** model | 986 KB GLB, 16 named parts (helix … malleus, incus, stapes, cochlea, vestibule, nerve) | CC BY-SA 4.0 (Z-Anatomy); **cochlea/inner ear from Univ. of Dundee is CC BY-NC-SA** per Z-Anatomy credits | `_x/Anatomy_01_Eye_and_Ear/01-Senses/OrganUI-Ear/` | Neuro Lab **only after replacing cochlea/vestibule** with BodyParts3D or our own mesh |
| **HRA eye** — HuBMAP Human Reference Atlas | `VH_F_Eye_L`, eye muscles, nerves, vasculature GLBs | CC BY 4.0 | `_x/Anatomy_01_Eye_and_Ear/01-Senses/HRA-Eye/` | Neuro Lab (3D eye) |
| HRA organs | heart, lungs, kidneys … GLBs | CC BY 4.0 | `_x/Anatomy_03_Internal_Organs/` | reference (not neuro) |
| FreeSurfer fsaverage brain (pack "FreeSurfer-research-only") | brain.glb from fsaverage | FreeSurfer licence, research use | `_x/Neuro_04…/FreeSurfer-research-only/` | **no** |
| takuhironishimura/[Brain_Model](https://github.com/takuhironishimura/Brain_Model) | fsaverage pial + aseg → GLB pipeline | no repo licence; data FreeSurfer | not downloaded | **no** (method reference only) |
| Z-Anatomy ([models](https://github.com/Z-Anatomy/Models-of-human-anatomy)) | full Blender atlas | CC BY-SA 4.0, some parts NC (inner ear, others) | not downloaded (104 MB) | reference; per-part licence check if ever used |
| tspiriev/[Anatomia-Aperta-3D](https://github.com/tspiriev/Anatomia-Aperta-3D), [anatomiaaperta.org/sources](https://www.anatomiaaperta.org/sources) | BodyParts3D + Z-Anatomy atlas, expanded nervous system | models CC BY-SA 4.0, code MIT; inherits Z-Anatomy NC parts | not downloaded | reference / Neuro Lab with per-part check |
| [NIH 3D](https://3d.nih.gov/) | 12k+ models | per model (PD, CC BY, others); no NIH logos/endorsement | none chosen | search per need; record each model's licence here before use |
| [OpenSim models](https://github.com/opensim-org/opensim-models) | musculoskeletal `.osim` models | no repo licence (SimTK, per model) | not downloaded (300 MB) | reference (motor control, not neuro) |
| [SimNIBS head models](https://simnibs.github.io/simnibs/build/html/dataset.html) | "ernie", MNI152, macaque heads for TMS/tDCS | Ernie Extended and macaque CC BY-NC 4.0; others not stated | not downloaded | **no** for the site; reference for the TMS/tDCS figure (draw our own) |

## 2. 3D viewer apps (code)

All read as reference; we write our own lazy three.js viewer.

| repo | what | licence | verdict |
|---|---|---|---|
| organui/[brain-3d](https://github.com/organui/brain-3d) | React/three brain explorer, 19 groups, "reveal inside", guided tour, reduced motion, text fallback | code MIT; model BodyParts3D 4.0 CC BY 4.0 | reference — good UX checklist (named views, ghosting, tour, fallback); its `prepare:model` shows how to build a GLB from the 4.0 archive |
| organui/[eye-3d](https://github.com/organui/eye-3d) | 21 eye structures | code MIT; model BodyParts3D 4.3 CC BY-SA 2.1 JP | reference |
| organui/[ear-3d](https://github.com/organui/ear-3d) | 16 ear structures | code MIT; model CC BY-SA 4.0 + NC inner ear | reference |
| toby-bridges/[brain-architecture-studio](https://github.com/toby-bridges/brain-architecture-studio) | 49 regions, imaging-mode materials, clipping planes | code MIT | reference (cross-section idea) |
| linkbag/[neuroaxis-atlas](https://github.com/linkbag/neuroaxis-atlas) | brainstem/diencephalon atlas, section plates synced to clipping planes, cranial nerves | code + authored art MIT; BodyParts3D 4.0 CC BY 4.0; MRI OpenNeuro ds007313 CC0; Visible Human (NLM terms); **UBC micrographs CC BY-NC-SA** | reference; its MIT-authored SVG plates and the CC0 T1 could be used later with credit |
| juanbermudez/[perception-and-attention](https://github.com/juanbermudez/perception-and-attention) | 3D guide to sensory pathways and attention | code MIT; geometry Z-Anatomy CC BY-SA 4.0, cochleae CC BY-NC-SA | reference (sensory-pathway storytelling) |
| JaneliaSciComp/[SharkViewer](https://github.com/JaneliaSciComp/SharkViewer) | three.js SWC neuron viewer | Janelia Software Copyright 1.1 (BSD-like) | reference for drawing SWC |
| niivue/[niivue](https://github.com/niivue/niivue) | WebGL MRI/NIfTI viewer | BSD-2-Clause | Neuro Lab — the one third-party library worth bundling (as a dependency, not an embed) for MRI slices |
| niivue/[niivue-demo-images](https://github.com/niivue/niivue-demo-images) | sample NIfTI | BSD-2-Clause repo; each image keeps its upstream licence | `_x/Neuro_07…/03-Sample-data/MRI/T1_ds000031.nii.gz` (+ `UPSTREAM.md`) — Neuro Lab |

`niivue-0.69.0.tgz` is in `_x/Neuro_05…/02-Software-and-analysis/`; when the Neuro Lab starts, install it from npm (`npm i @niivue/niivue`) instead of the tarball.

## 3. Interactive simulations and demos

| resource | what | licence | verdict |
|---|---|---|---|
| [NeuroSims](https://nelurad.github.io/neurosims/) (nelurad/neurosims) | ~30 intro-neuro sims: action potential, saltatory conduction, synapses, receptor pharmacology, LTP, visual streams, sleep, dopamine pathways | content **CC BY 4.0**, code MIT; site says free to embed, translate, remix | **use now** as idea source; we rebuild in our widgets (no embed). Credit if a sim's design is adapted: "Radpour, N. (2026). NeuroSims. https://nelurad.github.io/neurosims/ CC BY 4.0" |
| [PhET](https://phet.colorado.edu/en/simulations/filter?subjects=biology) / [phetsims](https://github.com/phetsims) | Neuron, Color Vision, Membrane Transport sims | PhET sims are CC BY 4.0 (licensing page is JS-rendered and could not be re-read today — confirm before use) | reference; Neuron and Color Vision are models for our LIF and colour widgets |
| [ISLE 3.0](https://isle.hanover.edu/isle3/) | perception demos for Krantz & Schwartz (SAGE) | © SAGE, no open licence | reference only |
| hkperceptionlab/[cognitive-tasks](https://github.com/hkperceptionlab/cognitive-tasks) | web cognitive tasks (demo, no data collected) | MIT | reference / Neuro Lab |

## 4. Experiment frameworks (cognitive tasks)

| resource | what | licence | verdict |
|---|---|---|---|
| [jsPsych](https://github.com/jspsych/jsPsych) | browser experiments | MIT | Neuro Lab — if we run real tasks (Stroop, flanker, RT); source in `_x/Neuro_06…/jsPsych-source.zip`, install from npm when used |
| [PsychoJS](https://github.com/psychopy/psychojs) | online PsychoPy runtime | MIT | reference (heavier than jsPsych) |
| [TaskBeacon task registry](https://taskbeacon.github.io/task-registry/) | index of tasks (AX-CPT, ANT, flanker, Stroop, SST…) for psyFlow | MIT unless a task folder says otherwise; GitHub repo has no licence file | reference: list of task designs |
| [PsyToolkit library](https://www.psytoolkit.org/) | ready experiments | free for non-commercial teaching/research; commercial needs permission | **no** (reference) |
| [OpenViBE](https://openvibe.inria.fr/) | BCI software | AGPL-3.0 | reference (desktop) |
| [OpenBCI GUI](https://github.com/OpenBCI/OpenBCI_GUI) | EEG hardware GUI | MIT | reference (EEG-cap figure, montage ideas) |

## 5. Data: EEG, ERP, MRI, neurons, molecules

| resource | what | licence | local | verdict |
|---|---|---|---|---|
| PhysioNet [EEG Motor Movement/Imagery](https://physionet.org/content/eegmmidb/1.0.0/) | 64-ch EEG, 109 subjects | ODC-By 1.0 | `_x/Neuro_07…/03-Sample-data/S001R01–R04.edf` (R01 eyes open, R02 eyes closed) | **use now** — real alpha (eyes closed vs open) for the signal/EEG lesson. Credit: Schalk G et al., PhysioNet, doi 10.13026/C28G6P; Schalk 2004 BCI2000 |
| [ERP CORE](https://erpinfo.org/erp-core) code, lucklab/[ERP_CORE](https://github.com/lucklab/ERP_CORE) | paradigms, scripts for N170, MMN, N2pc, N400, P3, LRP, ERN | CC BY-SA 4.0. Credit "ERP CORE by Emily S. Kappenman and Steven J. Luck" | `_x/Neuro_07…/04-ERP-N170/` (scripts, PDF) | reference; our ERP widget stays synthetic |
| ERP CORE data, [NEMAR nm000132](https://nemar.org/dataset/nm000132) | 40 adults, raw BIDS EEG, 17.5 GB | **CC BY 4.0** | not downloaded (size) | later: one subject's N170 grand average could feed a "real data" ERP figure. Cite doi 10.82901/nemar.nm000132 and 10.1016/j.neuroimage.2020.117465 |
| [NEMAR](https://nemar.org/), [OpenNeuro](https://openneuro.org/) | EEG/MEG/MRI dataset hosts | per dataset (OpenNeuro is usually CC0; check each) | — | search per need; record each dataset here |
| [MNE datasets](https://mne.tools/stable/documentation/datasets.html) | sample, EEGBCI, faces, sleep… | per dataset; MNE "sample" is for learning MNE | `mne-1.13.2` wheel in `_x/Neuro_06…` | tool for preparing figures offline (install with `pip install mne` in a venv, not from the wheel) |
| OpenNeuro ds000031 T1 (via niivue demo) | one T1 MRI | CC0 (OpenNeuro; see `UPSTREAM.md`) | `_x/Neuro_07…/03-Sample-data/MRI/` | Neuro Lab (MRI slice viewer) |
| [BigBrain](https://bigbrainproject.org/maps-and-models.html) | 20 µm histology brain | **CC BY-NC-SA 4.0** (licence file; site text says CC BY-SA, conflicting) | — | **no** |
| Allen [Cell Types](https://celltypes.brain-map.org/), [Human Brain Atlas](https://human.brain-map.org/), [brain-map.org](https://brain-map.org/) | cell data, atlases | Allen Terms: non-commercial | — | **no** (reference) |
| McGill [BIC atlases](https://www.mcgill.ca/bic/resources/brain-atlases) (MNI ICBM152) | template brains | page refused automated reading (403); MNI templates carry a permissive custom notice — read before use | — | reference until checked by hand |
| [NeuroMorpho.Org](https://neuromorpho.org/) | 300k neuron reconstructions (SWC) | **CC BY 4.0**; API or direct file URLs only | `NeuroMorpho-SWC/` (3 cells: human L5 pyramidal, mouse Purkinje, rat medium spiny; see its README) | **use now** — real neuron shapes for the neuron/cell-types figure (project SWC to SVG at build time) |
| PubChem SDFs | 3D conformers: ACh, dopamine, GABA, glutamate, noradrenaline, serotonin | public domain (NCBI) | `_x/Neuro_07…/03-Sample-data/*.sdf` | use now — draw molecules ourselves (2D skeletal or 3D ball-and-stick) |

## 6. 2D illustrations and icons

| resource | what | licence | local | verdict |
|---|---|---|---|---|
| [Servier Medical Art](https://smart.servier.com/) | ~3,000 medical drawings; 49 PowerPoint kits | CC BY 4.0, commercial OK. Credit: "Image(s) provided by Servier Medical Art (https://smart.servier.com), licensed under CC BY 4.0" | `ServierMedicalArt-all-kits.zip` (all 49 kits), `SMART-Nervous-system.pptx`, `SMART-Neural-cells.pptx`; samples `_x/Neuro_07…/05-Illustrations/` | **use now** — relevant kits: Nervous-system, Neural-cells, Receptors-channels, Ophthalmology, ENT, Dermatology (skin receptors), Cell-membrane, Scientific-graphs. Restyle to our palette; keep credit |
| [Bioicons](https://bioicons.com/) (duerrsimon/bioicons) | 2,800+ science icons | per icon: CC0, CC BY, CC BY-SA, MIT, BSD | `_x/Neuro_07…/05-Illustrations/*.svg` (Pyramidal_Neuron CC0; neuron DBCLS CC BY 4.0; sensory_neuron CC BY 4.0) | use now — check each icon's licence; prefer CC0 |
| [SciDraw](https://scidraw.io/) | neuroscience drawings (rodents, neurons, apparatus) | CC BY 4.0 per item (home page says "CC-BY images") | — | use per item with credit |
| [OpenStax Anatomy & Physiology 2e](https://openstax.org/details/books/anatomy-and-physiology-2e) | textbook, nervous system and senses chapters | **CC BY-NC-SA 4.0** (OpenStax API, checked today) | — | **no** for figures; reference for accuracy |
| Owner's AI infographics (ChatGPT) | exploded-brain images with English text | owner-generated | `D:\Project\neuro-art\*.png` | reference; final figures come from the text-free prompts in [NEURO-IMAGE-PROMPTS.md](NEURO-IMAGE-PROMPTS.md) |

## 7. Housekeeping in `D:\Project\neuro-art`

- `Unconfirmed 853748.crdownload` (41 MB) is an interrupted second download of the Servier all-kits zip
  (it starts with `SMART-Animals.pptx`). The complete zip is already there, so it can be deleted.
- `brain-diagram.zip` / `brain_diagram.zip` and `brain-project.zip` / `brain_project.zip` are the gltf and the
  original-format downloads of the same Sketchfab models; keep the GLB and one gltf zip.
- Nothing from the packs was installed or run. Source zips (brain-3d, ear-3d, eye-3d, brain-architecture-studio,
  neurosims, perception-and-attention, task-registry, jsPsych) stay unopened; read them on GitHub instead.

## 8. What to build from this (order)

1. **3D exploded brain widget** from Brain Diagram (CC BY 4.0): hide Labels, Draco-compress, lazy three.js,
   SVG `deep` view as fallback, credit line under the figure.
2. **Real EEG figure**: alpha from PhysioNet S001 R02 (eyes closed) vs R01, pre-rendered to SVG at build time.
3. **Neuron types figure** from the three NeuroMorpho SWCs, projected to SVG.
4. **Our own region meshes** (thalamus, hippocampus, amygdala, basal ganglia, eye) from the BodyParts3D 4.0
   archive, for the Neuro Lab.
5. **Neuro Lab**: NiiVue MRI slices (CC0 T1), jsPsych tasks, 3D eye (HRA), sim ideas from NeuroSims.

## Credits block (copy as needed)

- This work is based on "Brain Diagram" (https://sketchfab.com/3d-models/brain-diagram-4a8c8a85ec3243f4bfed6017b468460a) by Aeceus (https://sketchfab.com/adamknight468), licensed under CC BY 4.0.
- This work is based on "Brain Project" (https://sketchfab.com/3d-models/brain-project-24ec03412dd8432bb0d3e750a72608e0) by Dean Lavery (https://sketchfab.com/dean.lavery), licensed under CC BY 4.0.
- This work is based on "Rhodopsin overlay" (https://sketchfab.com/3d-models/rhodopsin-overlay-4848e7ee006d421e97193f9dc12655a4) by Dr_Ben_Peters (https://sketchfab.com/benmaister), licensed under CC BY 4.0.
- BodyParts3D, © The Database Center for Life Science, licensed under CC Attribution 4.0 International.
- Human Reference Atlas 3D reference objects, HuBMAP, CC BY 4.0.
- Image(s) provided by Servier Medical Art (https://smart.servier.com), licensed under CC BY 4.0.
- Neuron reconstructions from NeuroMorpho.Org (RRID:SCR_002145), CC BY 4.0, with the source paper of each cell.
- EEG data: Schalk G et al., EEG Motor Movement/Imagery Dataset, PhysioNet, doi 10.13026/C28G6P (ODC-By 1.0).
