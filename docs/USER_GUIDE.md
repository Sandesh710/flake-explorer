# Using the Python FLake model

Open `Run_FLake.ipynb`, run setup, then launch the dashboard. A standard Colab CPU runtime is sufficient. The initial download is usually longer than the model calculation. Inputs and results are cached only within the current session unless you save them separately.

## Lake selection and properties

Search by lake name, county or eight-digit ID. Click a point on the map to select that lake; selection reloads its physical defaults and highlights its location. The overview button returns to Minnesota. The interactive background uses bundled state boundaries and makes no requests to raster tile servers. Point locations are from the catalogue; a selected lake shows its available outline and a star marker. The outline is not a bathymetric map. Colors show mean depth, and point size follows lake area.

| Symbol | Quantity | Unit |
|---|---|---|
| D | Mean column depth, not maximum lake depth | m |
| F | Wind fetch | m |
| A | Surface area | km² |
| κd | Light extinction | m⁻¹ |
| Rs | Snow-retention factor | dimensionless, 0–1 |

**Smooth seasonal κd** is the default: the verified historical monthly cycle is interpolated to daily values and repeated in every future year/SSP. **Monthly cycle** retains that repeating cycle as monthly steps. **Constant κd** uses your chosen value throughout warm-up, baseline and projections. These are input experiments, not smoothing of model outputs. See [Optical inputs](OPTICAL_INPUTS.md) for assumptions, fallback handling and verification.

Automatic snow retention uses the final Minnesota relationship, with A in km²:

$$R_s(A)=0.10+0.90\exp\left[-(A/0.5104)^{0.2116}\right].$$

Lake area is read-only. Automatic retention uses its recorded area; manual mode lets you set retention independently. Retention changes modeled snow accumulation and the resulting snow depth. It is applied exactly once to the raw snowfall input. The model does not explicitly resolve spatial snow redistribution.

## Initial conditions and components

Expand **Initial conditions** to set the mixed-layer and bottom-water temperatures independently, mixed-layer depth, thermocline shape, surface-cover thicknesses and temperatures, and active sediment state. All values apply before the step for 1 January 1950. The production defaults include the original adjustment of the initial bottom-water temperature near the freshwater density maximum (approximately 3.98 °C).

The bulk water temperature is derived consistently from the selected layer states. Initial mixed-layer depth must be between zero and the configured mean depth; the shape factor is 0.5–0.8. Snow requires ice. Cover temperatures cannot exceed 0 °C. Invalid values are reported before integration.

**Snow cover off** prevents snow accumulation but keeps ice physics active. **Sediment heat exchange off** disables bottom-sediment heat exchange. The initial active sediment state HB1,0 / TB1,0 is distinct from the prescribed lower-boundary depth/temperature Dbs / Tbs.

Surface exchange and albedo controls are optional. Defaults use 10 m wind, 2 m air temperature/humidity and 100,000 Pa air pressure. The density range is fixed at 100–400 kg m⁻³; the snow-density coefficient defaults to 2000 and can be changed in the optional settings. The daily timestep is fixed; no unsupported subdaily option is offered.

## Annual results

Water metrics use complete 365-day calendar years. Temperature averages every modeled ice-free day, including qualifying days outside March–October. An entirely covered year has zero open-water days and undefined open-water mean temperature.

Ice dates refer to complete July–June winters ending in the displayed year. Ice-on is the first day of the first run of at least three days with ice ≥1 cm. Ice-off is the first day of a run of at least three below-threshold days after the last persistent ice run. Winters without persistent ice have no ice-event dates. A winter with no completed breakup retains an undefined ice-off date.

Both dates are stored as actual dates and as noleap days since the preceding July 1. Changes from baseline use this continuous coordinate rather than a wrapped calendar day-of-year. Baseline means use valid values from 1995–2014 for the **same lake and experiment settings**, and the experiment download retains valid-year counts. Winter 1994–1995 is supported by the warm-up context. Winter 2099–2100 is not offered.

## Figures and download

The thermal view shows **weekly mean thermal structure** over the longest continuous open-water interval in the chosen year. Daily temperature profiles are reconstructed with the preserved FLake method first, then temperatures are averaged at each depth over non-overlapping seven-model-day windows starting at the first displayed day. The final shorter window uses its available days, and no February 29 values are inserted. Weekly means are positioned at their mean contributing dates; contours interpolate between these means, with the edge means extended to the interval bounds. Bulk state variables are not averaged before profile reconstruction. There is no mixed-layer-depth overlay. This is a visualization only: daily downloads, the simulation and annual statistics remain unchanged. Annual open-water duration includes all qualifying ice-free days.

The winter view uses snow above the interface and ice extending downward, cropped around the modeled cover season. Year selectors redraw without recalculating the model.

**Download results** includes daily output for 1995–2099, annual indicators, a JSON record of the experiment and data identity, and the selected figures as PNG and PDF. The preceding 1994 winter context is included separately so the first winter’s indicators can be reconstructed. State columns describe the start of each labeled day; fluxes describe that day's integration step. Changing scientific controls marks previous results as out of date and disables downloading until a new run completes.

## Other lakes and meteorology

The Python model can accept other lakes. Instantiate `Lake`, `ModelOptions` and `InitialConditions`, create a pandas DataFrame with the required daily columns, and call `simulate`. Use `flake/inputs.py` for the column names and validation. Native longwave removes the need for cloud fraction. Supply raw, already-partitioned snowfall; do not multiply it by retention before calling this runner.

The bundled catalogue and area-retention relation are specific to the Minnesota application. Another region needs appropriate lake properties and snow settings. The notebook is an experiment interface; it does not imply that altered settings are calibrated or independently validated.

## Trend annotations

Annual figures show Sen’s slope over 2015–2099 as the median of all valid pairwise annual slopes, scaled to one decade: °C per decade for open-water mean mixed-layer temperature and days per decade for open-water duration and the two ice dates. Missing events are omitted, never replaced by zeros. Ice-date slopes use the continuous seasonal coordinate. Shading marks 2020–2040, 2050–2070 and 2080–2099. The same slopes are recorded in the experiment download.



## Limitations and interpretation

FLake represents a basin-mean water column using a bulk, self-similar temperature profile. Display depths are reconstructed coordinates, not independently simulated layers or local bathymetry. Results are driven by one climate model and do not express inter-model projection uncertainty. Changes to the user settings are experiments, not new calibrations.

The integration uses daily meteorological forcing and a one-day timestep. A diagnostic of selected rapid mixed-layer shoaling events in Bde Maka Ska showed sensitivity to shorter integration steps under fixed daily forcing. A full timestep-convergence study has not been completed. Weekly averaging improves the seasonal figure but does not demonstrate numerical convergence or remove sensitivity in the daily states. Consult the daily outputs before interpreting individual rapid transitions.

The original production comparisons apply to recorded optical forcing. Current default runs use the interpolated repeating historical cycle and may differ from those results. The Explorer also summarizes temperature over all modeled ice-free days. The archived manuscript code and outputs, rather than the current interactive defaults, define the exact study analysis.
