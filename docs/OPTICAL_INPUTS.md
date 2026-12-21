# Seasonal light extinction

**Smooth seasonal κd** uses one verified lake-specific historical optical cycle throughout the experiment. The same daily seasonal pattern repeats under SSP1-2.6, SSP2-4.5, SSP3-7.0 and SSP5-8.5; future climate forcing still changes daily. Water clarity is held stationary, not projected.

The monthly values are effective light-extinction coefficients already recorded in the historical production inputs. They can include monthly Secchi-derived values and existing annual/climatological fallbacks. They are not twelve new monthly observations, and this update does not recreate missing original Secchi lookup tables. Interpolation is applied to κd, not to Secchi depth.

## Preparation and winter rule

On MSI, the preparation verifies that each lake's monthly values repeat in 1951–2014, including every baseline year in 1995–2014. It then uses the exact 2014 monthly values as the reference; it does not calculate another historical average. A nonstationary historical record is flagged for review rather than averaged automatically.

March–October is interpolated with shape-preserving piecewise cubic Hermite interpolation (PCHIP). Each resolved monthly value is placed at midmonth. The actual winter plateau provides boundary knots, so the spring/autumn joins are gradual. November–February retains the historical winter carryover value. The original 1950 January/February startup fallback, and its spring transition, are retained separately for warm-up. No February 29 is inserted.

The resulting 365-day template repeats exactly in future years and scenarios. Inconsistent archived future optical assignments are replaced by this verified historical cycle in memory. The old daily values remain in an audit column. Original weather NPZs, release bundles and their checksums are unchanged.

PCHIP avoids interpolation overshoot between the positive anchors. It preserves anchor values, **not monthly means or the original radiation budget**. The submonthly variation is an assumption. This is a forcing change that can alter temperatures, mixing, snow and ice; it is not smoothing of temperature outputs and is not evidence of improved observational skill.

## Three controls

- **Smooth seasonal κd:** the daily interpolated historical cycle, repeated through 2099.
- **Monthly cycle:** the same historical cycle as monthly steps, also repeated through 2099. This separates the effect of interpolation from the future-cycle correction.
- **Constant κd:** a chosen positive value throughout warm-up, baseline and future.

Each option has its own warm-up/baseline computation. Future simulations continue from that experiment's complete end-2014 state. Downloaded settings include optical mode and optical-data identity; different modes cannot share incompatible historical caches.

For maintainer comparisons only, `ModelOptions(optics_mode='recorded')` retains the archived optical inputs. This is not the repeating-cycle default. Direct calls to `simulate` use the supplied daily κd in recorded mode (or an explicit constant override). A cycle mode requires inputs prepared by `ExperimentRunner` or `OpticalCycles.apply`; unprepared raw inputs are rejected.

## Files and audit columns

`data/optics_cycles.npz` stores lake IDs, monthly anchors, daily templates, and the original first-year templates. `data/optics_manifest.json` records its SHA-256 and the archived input-manifest identity. Both small files belong in the repository, alongside the code. SciPy is needed during MSI preparation only; Colab evaluates the stored templates with NumPy.

For cycle-based runs, daily output contains:

| Column | Meaning |
|---|---|
| `light_extinction_archive_m_inv` | Original archived daily value |
| `light_extinction_cycle_m_inv` | Verified repeating monthly-step value |
| `light_extinction_m_inv` | Actual value supplied to FLake |
| `light_extinction_method` | Optical mode |

The existing 7.19 GiB weather release is reused. See [verification](../verification/OPTICAL_UPDATE.md) for the generated all-lake input audit and actual model-test scope.

Method reference: [SciPy PCHIP documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.PchipInterpolator.html).
