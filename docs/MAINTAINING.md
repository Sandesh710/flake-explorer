# Maintaining FLake Explorer

## Applying the optical-forcing update

Run the supplied MSI update notebook. It creates a new scratch-global staging directory, verifies all historical lake cycles, builds the compact optical dataset, updates a copy of the current code/documentation, and tests representative real lake experiments. Original research files and the live repository are not modified.

Review `OPTICS_UPDATE_REPORTS.zip` and the model sensitivity statistics. If any lake fails the historical-cycle audit, the builder reports it rather than averaging it or silently shrinking the catalogue. A public update ZIP is produced only when all required build and model checks pass.

Test `FLake_Optics_Colab_Preview.zip` with the generated preview notebook in Colab before committing. It includes four real lakes and the selected pilot SSP; the code and optical data match the staged public version. The restricted preview is separate from the full catalogue.

## Files to commit

Upload the contents of the generated `flake-explorer` folder with directories preserved. Commit the changed Python modules, the two small `data/optics_*` files, the notebooks, README, documentation and generated verification reports together. Suggested message: `Use a repeating historical optical cycle with daily interpolation`.

Do not upload the build's local input export, caches, model-output folder or the Colab preview ZIP into Git history. No token or automated commit is required for this workflow. Use the existing GitHub web editor/manual commit workflow.

The weather release **data-v2.0.0 is already published**. Its 78 assets and `data/data_manifest.json` stay unchanged. No re-upload of the 7.19 GiB weather data is needed for this optical update. Archive checksums are verified first; the documented optical transformation occurs afterward in the experiment wrapper.

## Scientific verification

`data/optics_manifest.json` identifies the compact optical file, original input manifest and preparation method. `flake/optics.py` checks the identity before use. Optical mode and optical manifest identity participate in experiment cache keys and exported settings. A new optical dataset therefore needs an updated optical manifest and fresh tests.

The default is an interpolated repeating historical cycle. Monthly-cycle and constant alternatives run through their own warm-up. Archived-input reproduction remains available through the Python recorded mode. Do not label new default results as identical to archived production output.

Retain the original source notices, citations and unchanged physics. Do not overwrite old research outputs or reinterpret past manuscript results as recalculated with the new optical forcing. The old verification reports and example images remain historical records; their scope is stated in the README.

## Test after the manual update

Open the public notebook in a fresh Colab runtime. Run a default lake/scenario, change the optical mode, change the plot year, try a second SSP, and inspect the downloaded settings and daily Kd columns. Test snow off, sediment off and a changed depth. The map, search, lake outlines and integrated result navigation should retain their accepted behavior.

Live Colab runtimes retain loaded code and caches until restarted/reloaded. GitHub notebook viewing authorization does not authenticate Python downloads from a private repository. The current public repository and published data release must remain accessible to users.

## Other maintenance

Edit user-facing controls in `flake/dashboard.py`, annual indicators in `flake/indicators.py`, and figures in the plotting modules. Keep definitions documented. The direct `simulate` API uses supplied daily input Kd in recorded mode; cycle modes require inputs prepared by `ExperimentRunner` or `OpticalCycles.apply`.

Update the original weather manifest only when exporting a separate verified weather dataset. Preserve existing release assets for older code versions. No blanket license for inherited third-party code is asserted by this update.
