# Optical-forcing update: scope of verification

This update changes model inputs while retaining the original physics, daily integration and profile reconstruction. Old numerical agreements with production apply to archived optical inputs, not automatically to the new default.

The MSI builder writes `optics_cycle_checks.csv`, `optics_build_summary.json`, and `optics_model_checks.json` here. Read their actual statuses and scopes; the presence of this explanatory file is not a PASS result.

- The all-lake build checks each historical NPZ against its original SHA-256, complete noleap dates, positive finite values, monthly constancy, repeated historical cycles and the retained startup exception.
- The compact optical dataset is checksum-linked to the existing forcing manifest. Runtime processing uses that checked dataset; it does not alter meteorology or snowfall and applies no snow retention.
- The model pilot runs selected real lakes using recorded, repeated-monthly and repeated-interpolated optical modes. Each starts in 1950, recomputes its own baseline, and continues into the selected actual SSP forcing. It checks finite states, historical/future continuity, distinct caches and daily optical identities.
- A successful pilot is a sensitivity/integration check, not a new observational validation or a claim of production identity with changed forcing. Read the statistics and plots before publishing.

The original example images predate this forcing update. Their captions identify that limitation. Regenerating public preview figures can be done after reviewing the new model results.
