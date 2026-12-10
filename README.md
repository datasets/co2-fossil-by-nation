<a className="gh-badge" href="https://datahub.io/core/co2-fossil-by-nation"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

Per Country CO2 Emissions from fossil-fuels annually since 1751 till 2020.

## Data

Main-table totals and fuel components are thousand metric tons of carbon (ktC), per-capita figures are metric tons of carbon, and the chart uses megatonnes of carbon (Mt C). These are carbon units, not the mass of CO₂; multiply carbon mass by 44/12 to obtain CO₂ mass.

This is a frozen snapshot of the existing data through 2020, retained on 10 December 2026. A newer CDIAC-FF release reaches 2022, but updating this snapshot requires a reviewed country crosswalk and a retention policy for changed territorial coverage.

The legacy chart table includes zero-filled years when a historical country label has no observation in the main table. Those entries are not measured zero emissions; use the main table for historical coverage.

Data comes from the [Carbon Dioxide Information Analysis Center (CDIAC at AppState)][cdiac].
original xlsx: https://rieee.appstate.edu/wp-content/uploads/2024/07/nation.1751_2020.xlsx

## Preparation

The data was prepared by the datahub.io project. You could find it here:  
https://datahub.io/core/co2-fossil-by-nation 

On the github (including the processing script):   
https://github.com/datasets/co2-fossil-by-nation

## Data quirks

- **Per Capita**: values are only available from 1950 onwards; earlier rows contain null.
- **Gas Flaring**: null for many countries where flaring measurements are unavailable.

[cdiac]: https://rieee.appstate.edu/projects-programs/cdiac/

## Citation

Please cite as:

> Hefner, M., and G. Marland. 2023. *Global, Regional, and National Fossil-Fuel CO2 Emissions: 1751-2020*. CDIAC-FF, Research Institute for Environment, Energy, and Economics, Appalachian State University.

## Automation

Automation is not required as the data is only up to 2020.

## License 

This Data Package is licensed by its maintainers under the Public Domain Dedication and License (PDDL).
