# Best versus mean efficiency in organic photovoltaics

Source data by Jiangjie Qiu and Xuan Yang. OPV-DB, v1.1.0, https://doi.org/10.5281/zenodo.22177960. The source is licensed under CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. Derived tables reorganize and filter the original records and add calculated columns. No endorsement by the original creators is implied.

## Reproduce

Unpack the archive preserving paths. In the analysis directory run the following in sequence using Python 3.13.5 with NumPy 2.1.3 and pandas 2.2.3. For plots install matplotlib, Pillow and tifffile. The figure script uses Arial and Microsoft YaHei on Windows. Font substitution can affect labels.

    python run.py
    python verify.py
    python checks.py
    python tolerance.py
    python figures.py

The first script downloads opvdb_2026_q3.zip as opvdb.zip if the source is not present and verifies its SHA-256. The later scripts are offline. To work without networking, put the original Zenodo ZIP beside run.py as opvdb.zip before starting. Scripts overwrite their derived outputs. The supplied reference outputs are in a separate directory in the archive.

## Files

* groups.csv stores one comparison per article and canonical pair. ids, B and V are aligned lists of source row IDs, best efficiencies and average efficiencies in descending order of B. D and A are the canonical donor and acceptor strings. Loss and gap are percentage points. The field two is loss after retaining all rows at least tied for second.
* result.json records article-weighted summaries, percentile intervals and counts.
* reading.csv and bounds.csv are rebuilt from source with decimal arithmetic. k counts mean entries until a maximum is certified. lower and upper in bounds.csv are the two possible extremes of the binary indicator, not efficiency values. extra.json contains aggregate results.
* cases.json contains comparisons discussed in the manuscript. The numerical examples are selected after inspection. checks.py also tests the inequalities on small integer grids.
* tolerance.json lists reversal certain, unresolved, reversal ruled out and one lookup, in this order, indexed by epsilon in percentage points. The one-lookup count is a subset of the ruled-out count.
* Reading counts, partial identification, precision perturbations and source checks were developed after the main outcomes were observed. The study was not externally preregistered. The data contain reported values, not raw cell replicates. A common article identifier does not prove a common experimental series.
