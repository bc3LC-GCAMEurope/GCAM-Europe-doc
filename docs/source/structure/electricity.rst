Electricity
===========

The electricity sector is the part of the energy system that GCAM-Europe changes the most with respect to
GCAM-core.

Electricity markets
-------------------

Electricity is represented through interconnected grid regions that closely
follow the wholesale electricity regions defined by the European Commission.
Within each grid region, electricity markets are further divided into four
representative load segments (base, intermediate, sub-peak, and peak) derived
from the openTEPES electricity model. This structure enables a more realistic
representation of renewable integration, electricity storage, and
cross-border transmission.

Load segments are defined for the 36 countries assigned to a grid region.
Belarus, Iceland, and Turkey are not part of any grid region and use the
standard, non-segmented GCAM electricity sector.

.. mermaid::
   :caption: Schematic structure of the electricity sector in a grid region.

   flowchart TB
       T["Generation technologies, by load segment"] --> GR
       subgraph GR["Grid region (for example, Iberian Peninsula)"]
           direction LR
           B["Base load"] -- "charges" --> ST
           I["Intermediate"] -- "charges" --> ST
           ST["Grid storage<br/>battery_off, battery_int"] -- "supplies" --> S["Sub-peak"]
           ST -- "supplies" --> P["Peak"]
       end
       GR --> D["Electricity demand of each country in the grid region"]
       GR <-- "trade" --> O["Other grid regions"]

.. figure:: ../_static/Electricity_grid_regions_GCAM_Europe.png
   :width: 85%
   :target: ../_static/Electricity_grid_regions_GCAM_Europe.png
   :align: center

   Electricity grid regions represented in GCAM-Europe.

Variable renewable electricity
------------------------------

Wind and solar technologies incorporate technology-specific value adjustments
derived from the Regional Energy Deployment System (ReEDS) model. These
adjustments account for the declining market value of intermittent generation
at increasing penetration levels, providing a more realistic representation of
variable renewable electricity deployment.

Wind and solar capacity built from the final calibration year (2021) onwards
retires gradually, following an S-curve. The median lifetime equals the fixed
lifetime used in GCAM-core (30 years, or 25 years for offshore wind), which
avoids the simultaneous retirement of all the capacity built in one period.

.. _offshore-wind:

Offshore wind
-------------

Offshore wind is divided into two technologies, each with its own resource
curves, grid connection costs, technical change, and maximum capacity factor:

.. list-table::
   :header-rows: 1
   :widths: 28 24 22 26

   * - Technology
     - Water depth classes
     - Historical calibration
     - Share-weight
   * - ``wind_offshore_fixed``
     - Shallow and transitional
     - Eurostat and national data
     - 1 from 2025
   * - ``wind_offshore_floating``
     - Deep
     - None
     - 0 in 2025, 0.5 in 2030, 1 from 2040

Each technology is only available in the countries that have the corresponding
resource. Capital and O&M costs are based on the JRC technology assumptions (see
:ref:`Electricity technology costs <electricity-costs>`).

In Belgium, Denmark, Germany, the Netherlands, and the United Kingdom, the
share-weights of onshore and fixed-bottom offshore wind are adjusted through
``wind_offshore_cal_swadjust.xml`` to keep them consistent with the calibrated
historical offshore generation.

.. _grid-storage:

Grid storage
------------

Grid batteries supply the peak and sub-peak segments. Two technologies are
represented, according to the segment in which they charge:

* ``battery_off`` charges with off-peak electricity.
* ``battery_int`` charges with intermediate electricity.

Share-weights by country are defined in ``gridstorage_sw_edittogas.xml``.

.. _electricity-costs:

Electricity technology costs
----------------------------

Capital, fixed O&M, and variable O&M costs of the technologies in the load
segments are based on the JRC technology assumptions prepared for the European
Commission's 2040 climate target (power and heat, and clean fuels).

* Costs are **EU-wide**: the source has no country dimension.
* Data are available for 2020, 2030, 2040, and 2050 and are interpolated between
  those years. Historical years use the 2020 value. After 2050, costs follow the
  trend of the ATB data.
* Costs are converted at 1.15 USD per EUR and deflated to 1975 USD. Battery
  costs are instead scaled with the ratio between the ATB and JRC battery costs.
* Only costs are taken from the JRC. Efficiencies and capacity factors remain
  those of GCAM-core.
* Existing nuclear reactors use the JRC cost of refurbishment.

The following cases are treated separately:

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - Technology or region
     - Cost source
   * - ``wind_offshore_fixed``, ``wind_offshore_floating``
     - JRC, as the mean of the low and high cost cases: shallow near-shore for
       fixed-bottom, and floating for floating
   * - ``rooftop_pv``
     - JRC, as the mean of residential and commercial PV, in the 37 countries
       covered by Eurostat. Belarus and Switzerland keep the GCAM-core cost
   * - ``biomass (IGCC CCS)``, ``CSP``, refined liquids technologies
     - JRC cost of a related technology, scaled by the ATB cost ratio between both
   * - Other technologies in Belarus, Iceland, and Turkey
     - GCAM-core (ATB)

Nuclear
-------

New nuclear capacity is represented by two technologies, ``large reactor`` and
``SMR`` (small modular reactor), which replace the former Generation III
technology. The nuclear share-weight in the load segments is 0 until 2040,
increases linearly to 0.3 in 2060, and remains constant afterwards. In the peak
segment, it is 0 until 2030 and increases to only 0.02 in 2040. This reflects the
assumption that new reactors will not play a major role in Europe.
