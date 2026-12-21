"""Checked, precomputed lake optical cycles; NumPy-only runtime processing.

The historical-cycle preparation and SciPy interpolation run on MSI. Archived
weather is verified before this separate optical forcing transformation.
"""
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd


def _sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


class OpticalCycles:
    def __init__(self, root, input_identity):
        root = Path(root)
        manifest_path = root/'data/optics_manifest.json'
        packed_path = root/'data/optics_cycles.npz'
        self.manifest = json.loads(manifest_path.read_text())
        if self.manifest['input_manifest_sha256'] != input_identity:
            raise ValueError('Optical cycles belong to a different weather export.')
        if _sha(packed_path) != self.manifest['cycles_sha256']:
            raise ValueError('Optical-cycle checksum failed.')
        self.identity = _sha(manifest_path)
        with np.load(str(packed_path), allow_pickle=False) as packed:
            if set(packed.files) != {'lake_ids', 'monthly_kd', 'daily_kd', 'first_year_kd', 'first_year_monthly_kd'}:
                raise ValueError('Unexpected optical-cycle variables.')
            self.ids = packed['lake_ids'].astype(str)
            self.monthly = packed['monthly_kd'].astype(float)
            self.daily = packed['daily_kd'].astype(float)
            self.first_year = packed['first_year_kd'].astype(float)
            self.first_monthly = packed['first_year_monthly_kd'].astype(float)
        n = len(self.ids)
        if len(set(self.ids)) != n or n != self.manifest['lake_count']:
            raise ValueError('Optical-cycle lake IDs are inconsistent.')
        for a, size in [(self.monthly, 12), (self.daily, 365), (self.first_year, 365), (self.first_monthly, 12)]:
            if a.shape != (n, size) or not np.isfinite(a).all() or (a <= 0).any():
                raise ValueError('Invalid optical-cycle shape or values.')
        self.index = {lake_id: i for i, lake_id in enumerate(self.ids)}

    def apply(self, frame, lake_id, mode):
        if mode == 'recorded':
            return frame.copy()
        if mode not in ('historical_cycle_pchip', 'historical_cycle_monthly'):
            raise ValueError('Unsupported optical mode.')
        if lake_id not in self.index:
            raise ValueError('No verified optical cycle for lake '+str(lake_id))
        i = self.index[lake_id]
        dates = pd.DatetimeIndex(pd.to_datetime(frame.date))
        if dates.empty or dates.hasnans or dates.has_duplicates or not dates.is_monotonic_increasing or not dates.equals(dates.normalize()):
            raise ValueError('Optical input dates must be valid daily dates.')
        if ((dates.month == 2) & (dates.day == 29)).any():
            raise ValueError('Optical cycles use the model 365-day calendar.')
        if (dates.year < 1950).any() or (dates.year > 2099).any():
            raise ValueError('Bundled optical cycles cover the 1950–2099 experiment.')
        ordinal = dates.dayofyear.to_numpy()-1-(dates.is_leap_year & (dates.month > 2)).astype(int)
        month = dates.month.to_numpy()-1
        daily = self.daily[i, ordinal].copy()
        monthly = self.monthly[i, month].copy()
        first = dates.year == 1950
        daily[first] = self.first_year[i, ordinal[first]]
        monthly[first] = self.first_monthly[i, month[first]]
        d = frame.copy()
        d['light_extinction_archive_m_inv'] = frame.light_extinction_m_inv.to_numpy(float)
        d['light_extinction_cycle_m_inv'] = monthly
        d['light_extinction_m_inv'] = daily if mode == 'historical_cycle_pchip' else monthly
        d['light_extinction_method'] = mode
        d.attrs.update(frame.attrs)
        d.attrs['optics_identity'] = self.identity
        d.attrs['optics_mode'] = mode
        return d
