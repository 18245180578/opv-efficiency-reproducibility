# Champion and mean efficiencies in organic solar cells

Reproduction files for *Do champion and mean efficiencies favor the same organic solar cell configuration?*

The analysis compares the best single-cell and mean efficiencies reported for alternative configurations within an article and material pair. The results describe published records. They do not estimate the effect of changing a fabrication protocol.

## Reproduce the analysis

Use Python 3.13.5. From the repository root, install the dependencies and run the scripts in order.

```sh
python -m pip install -r requirements.txt
cd analysis
python run.py
python verify.py
python checks.py
python tolerance.py
python figures.py
```

The source is [OPV-DB v1.1.0 by Jiangjie Qiu and Xuan Yang](https://doi.org/10.5281/zenodo.22177960), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The first script downloads and checks the original archive. For offline use, put the source ZIP in `analysis/opvdb.zip`. Derived data in `reference/` reflect filtering, grouping and numerical analysis of the source. The original archive is not redistributed.

See the [analysis notes](analysis/README.md) for definitions and limitations. Compare generated CSV and JSON outputs in `analysis/` against [the reference outputs](reference/). The study includes 3,225 complete comparison sets and 41 reversals. The figures are generated from the computed values.
