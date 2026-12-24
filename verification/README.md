# Verification scope

- `input_export_summary.json`: all 9,625 input cases passed full daily validation and lossless readback. The release manifest records input and bundle hashes.
- `model_summary.json`, `model_case_checks.json`: 60 numerical comparisons for 12 representative lakes, historical 1950–2014 and four SSPs 2015–2099; all passed. These use the same physics and daily integration source bundled here.
- `model_module_checks.json`: snow-off, sediment-off and customization smoke checks passed.
- `dashboard_wrapper_summary.json`, `dashboard_wrapper_checks.json`: six additional comparisons for Riley and the shallowest/deepest catalogue lakes passed, covering the new setup, warm-up and SSP2-4.5 wrapper. Complete annual metrics also passed. `preview_check.py` reproduces these checks on MSI.

The new annual definition averages all ice-free days, replacing the old manuscript analysis's fixed month filter intentionally. Calendar and seasonal-coordinate edge cases are checked separately. Source physics, integration and vertical-profile reconstruction remain unchanged.

No observations are bundled in this interface. Numerical reproduction of production runs is distinct from validation against measured lake conditions.

## Repeating optical-cycle update

The original numerical comparisons above refer to archived optical inputs. The current default uses a separate repeating/interpolated historical optical cycle and can produce different results. Read [Optical update verification](OPTICAL_UPDATE.md) and its generated build/model reports for the scope of the new checks. The physical engine, integration loop and temperature-profile reconstruction remain unchanged.


## Publication review, 24 December 2026

The public snapshot reviewed was `2999455356bbd5c1e47025deee149ffbf4044fe9` (52 files). All repository file bytes were matched against Git blob identities. The catalogue contains 1,925 unique lake IDs; all 9,625 forcing-manifest records and all 78 release asset metadata entries were checked. Asset names, sizes and published SHA-256 digests match the manifest. The full 7.19 GiB release was not downloaded and rehashed in this review.

All optical arrays and linked file hashes were checked. All 1,920 bundled outline features and their archive checksums were read. Python modules and notebook cells compiled; both notebooks passed schema validation and `CITATION.cff` passed its schema validation.

A fresh Riley SSP2-4.5 experiment ran from the 1950 state through 2099 using the current repeating/interpolated optics. It produced 38,325 displayed daily rows and 105 complete annual records. Thermal, winter and annual figures rendered; experiment CSV/JSON/PNG/PDF export was inspected. Python widget construction, linked lake selection, read-only area, changed-settings invalidation and reset passed. No live Colab browser session was re-tested as part of that check.

This review does not establish all-lake numerical reproduction, all-scenario convergence or new observational validation. The user guide records the outstanding timestep-sensitivity qualification. The final release tag and public Colab entry point must be checked after publication.
