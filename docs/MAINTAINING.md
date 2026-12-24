# Maintaining FLake Explorer

## What belongs in the repository

Keep the notebook, model modules, catalogue, checked optical cycles, map assets, documentation, citations and verification records together. Use `.gitignore` for caches, local weather exports and generated results. The old root file named `download` contains ignore patterns; after adding `.gitignore`, that redundant file can be removed.

Weather remains in the existing `data-v2.0.0` release. Its 78 asset names, bytes and hashes match `data/data_manifest.json`. Do not replace these assets or re-upload the weather for documentation or figure updates. Old versions depend on their identities.

## Scientific boundaries

Preserve `flake/physics.py`, the integration loop and the archived verification results. New default optical processing is documented separately from recorded-input reproduction. The weekly figure averages reconstructed daily temperature at each depth and does not modify the simulation or annual indicators. See the interpretation notes in the user guide.

The old verification JSON files retain the status and paths recorded when they were generated. They are historical evidence, not claims that every current interface change or every default scenario has been rerun.

## Preparing a software release

1. Apply the approved code, documentation and Riley preview changes with folders preserved.
2. Keep the official FLake attribution and upstream permission notices. The upstream download page identifies MIT licensing. Decide the reuse terms for original project contributions explicitly; do not imply that model/data citation alone grants those permissions.
3. Validate `CITATION.cff`, compile the notebook cells and Python modules, verify the catalogue/optics identities, then run a real default experiment. Test lake selection, changed settings, plots and export. Save the tested package versions with the release.
4. The publication notebook is configured to clone the software tag `v2.0.0`. Commit its final files, then create that software tag/release from the same commit. Until that tag exists, the new notebook cannot clone it in a fresh Colab runtime. The existing data tag is distinct and must stay unchanged.
5. Enable the public repository in Zenodo before creating a software release if using its GitHub integration. Alternatively archive the exact software snapshot manually. Do not assign an existing study-data DOI to different software contents without confirming that the DOI record actually contains that software/version.
6. Verify the published record and cite its exact DOI/version. A reserved DOI or private draft is not yet a publicly accessible archive.
7. Open the tagged notebook in a fresh Colab runtime and run Setup and Open FLake. Confirm the resolved source revision, a default run, a seasonal figure and the downloaded experiment. This final public-URL test follows creation of the tag.

If the companion study archive already contains the exact software snapshot, it can serve as the persistent archive; a second DOI is not automatically required. The manuscript should distinguish the study archive, original FLake source and live Explorer.

## Editing and testing

Interface controls live in `flake/dashboard.py`; model options in `flake/configuration.py`; scientific annual definitions in `flake/indicators.py`; figures in `flake/plotting.py` and `flake/annual_plot.py`. Clear loaded modules and restart a live runtime after replacing code. Existing sessions can otherwise retain old modules, results and figures.

For original production comparisons, `verification/preview_check.py` requires the verified MSI input export and original reference output files; these references are not bundled in GitHub. Use a documented MSI path and retain the reports.

`Preview_FLake_Colab.ipynb` is an optional developer upload workflow, not the public entry point. Keep it only if that separate preview ZIP is still maintained. Users should open `Run_FLake.ipynb`.
