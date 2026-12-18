Model Structure
===============

The Global Change Analysis Model (GCAM)
---------------------------------------

The Global Change Analysis Model (GCAM) is an open-source integrated assessment
model (IAM) developed to explore long-term interactions between human and Earth
systems under alternative socioeconomic, technological, and policy assumptions.
Rather than predicting the future, GCAM evaluates *what-if* scenarios,
supporting analyses of energy systems, land use, water resources, emissions,
economic development, and climate change. The model is calibrated to historical
years up to 2021 and produces projections from 2025 to 2100 in five-year time
steps.

GCAM represents the coupled evolution of multiple sectors within a
recursive-dynamic partial-equilibrium framework. Market prices are determined
endogenously through supply-demand equilibrium, allowing interactions and
feedbacks to emerge consistently across energy, agriculture, forestry and land
use (AFOLU), water, the economy, emissions, and the climate system.

The model has been continuously developed for more than three decades by the
Joint Global Change Research Institute (JGCRI) and is maintained as an
open-source community model. Source code, documentation, and input datasets are
publicly available, enabling users to extend the model, develop regional
implementations, and contribute improvements back to the community.

The core GCAM framework consists of several tightly coupled components:

* Energy systems
* Agriculture, Forestry and Land Use (AFOLU)
* Water resources
* Macroeconomic drivers
* Emissions
* Climate

.. figure:: ../_static/Overview_of_GCAM_modelling_framework.png
   :width: 85%
   :align: center

Further information on the global GCAM framework is available in the official
documentation:

https://github.com/JGCRI/gcam-doc


From GCAM to GCAM-Europe
------------------------

GCAM-Europe builds directly upon the GCAM core framework. Rather than
developing a new integrated assessment model from scratch, GCAM-Europe extends
the global model by increasing the spatial, technological, and behavioural
resolution of Europe while preserving the global consistency of GCAM.

The development of GCAM-Europe is based on two complementary principles:

* **Regional disaggregation**, replacing aggregated European regions with
  explicit country-level representation.

* **Regional refinement**, incorporating European datasets and introducing
  structural enhancements tailored to European technologies, markets, and
  policy analyses.

Because GCAM-Europe preserves the underlying architecture of GCAM, the standard
workflow, XML configuration, calibration procedure, and model execution remain
unchanged. Users familiar with GCAM can therefore work with GCAM-Europe using
the same modelling workflow while benefiting from a substantially more detailed
representation of Europe.


Main structural extensions
--------------------------

GCAM-Europe extends the core GCAM framework through several structural
enhancements designed to improve the representation of European energy systems,
markets, technologies, households, and socioeconomic conditions.

Regional representation
^^^^^^^^^^^^^^^^^^^^^^^

GCAM-Europe replaces the five aggregated European regions of the global model
with explicit country-level representation.

The model includes all 27 European Union Member States together with additional
European countries such as the United Kingdom and Switzerland. For land-use and
water systems, the spatial resolution is further increased through the
definition of 119 land regions based on the intersection of geopolitical
boundaries and major river basins.

This regionalization enables detailed country-level analyses while preserving
the global interactions represented by the original GCAM framework.

.. figure:: ../_static/Regional_disaggregation_in_GCAM_Europe.png
   :width: 85%
   :align: center

   Regional representation implemented in GCAM-Europe.


Regional data integration
^^^^^^^^^^^^^^^^^^^^^^^^^

GCAM-Europe replaces many default global datasets with specialized European
data sources wherever available.

Energy statistics are primarily obtained from Eurostat, transportation data are
derived from the JRC-IDEES database, electricity infrastructure is harmonized
with ENTSO-E planning scenarios, and demographic projections follow the
European Commission Ageing Report. Population and macroeconomic drivers are
also consistent with the latest Shared Socioeconomic Pathways (SSPs). When
European data are unavailable, the model falls back to the standard datasets
used by GCAM, ensuring consistency with the global framework.

Electricity technology costs are taken from the JRC technology assumptions, and
historical offshore wind generation is calibrated to Eurostat and national data
(see `Energy system`_).


Energy system
^^^^^^^^^^^^^

The energy system incorporates several structural refinements specifically
designed for European analyses.

**Electricity markets**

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

.. figure:: ../_static/Electricity_grid_regions_GCAM_Europe.png
   :width: 85%
   :align: center

   Electricity grid regions represented in GCAM-Europe.

**Variable renewable electricity**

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

**Offshore wind**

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

**Grid storage**

Grid batteries supply the peak and sub-peak segments. Two technologies are
represented, according to the segment in which they charge:

* ``battery_off`` charges with off-peak electricity.
* ``battery_int`` charges with intermediate electricity.

Share-weights by country are defined in ``gridstorage_sw_edittogas.xml``.

.. _electricity-costs:

**Electricity technology costs**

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

**Nuclear**

New nuclear capacity is represented by two technologies, ``large reactor`` and
``SMR`` (small modular reactor), which replace the former Generation III
technology. The nuclear share-weight in the load segments is 0 until 2040,
increases linearly to 0.3 in 2060, and remains constant afterwards. In the peak
segment, it is 0 until 2030 and increases to only 0.02 in 2040. This reflects the
assumption that new reactors will not play a major role in Europe.

**Hydrogen**

The hydrogen sector follows the structure introduced in GCAM-core 8.8, with
updated techno-economic data. Two electricity inputs are distinguished, because
the policy files treat them differently:

* ``elect_td_h2`` supplies end-use hydrogen (``H2 LDV``, ``H2 MHDV``, and
  ``LH2``), whether produced on site or delivered by truck or pipeline.
* ``elect_td_en`` supplies on-site electrolysis for industrial hydrogen and the
  pipeline and liquid truck distribution sectors.

**Fossil resources**

Fossil resources follow GCAM-core 8.11, with one deliberate difference.
GCAM-Europe keeps its own back-calculation of historical reserve additions, in
which every historical vintage produces at full capacity during its lifetime and
is then replaced. With the GCAM-core algorithm, the European fossil resource
markets do not converge in 2025. After calibration, the capacity of the historical
vintages is scaled to match production in the final calibration year.

**Municipal solid waste**

Supply curves for municipal solid waste are defined by country for the 37
countries covered by Eurostat. Belarus and Switzerland keep the GCAM-core curves.

**Transportation**

The transportation sector is calibrated using the JRC-IDEES database,
providing detailed historical information on energy consumption, technology
deployment, transport activity, and emissions across all major transport modes
for European countries.

**Industrial sectors**

Industrial processes incorporate updated datasets for cement production,
energy intensities, and process emissions, providing a more accurate
representation of one of the most important industrial sources of greenhouse
gas emissions.


Buildings and households
^^^^^^^^^^^^^^^^^^^^^^^^

GCAM-Europe substantially expands the representation of residential energy
demand and household behaviour.

Residential demand is disaggregated into additional end-use categories aligned
with Eurostat statistics, including cooking, domestic hot water, and household
appliances, complementing the standard heating and cooling demands represented
in the global model.

The technology portfolio explicitly represents multiple heat pump
configurations together with solar thermal technologies. Future technology
adoption is represented through country-specific technology preference
trajectories, allowing behavioural aspects of technology diffusion to be
represented alongside conventional cost-based decision making.

Households are stratified into income deciles, enabling the model to capture
heterogeneous residential energy demand, technology adoption, and distributional
effects. Household energy consumption is further informed by survey-based data
derived from the DIAMOND household database, improving the representation of
within-country socioeconomic heterogeneity.

**Income distribution**

After 2015, income shares by decile come from the DIAMOND income distribution
projections. Moldova, Romania, and Serbia and Montenegro are not covered and keep
the default GCAM projections.

**Energy consumption by decile**

The DIAMOND household database combines EU-SILC and Household Budget Survey
microdata for 2015 and covers 26 EU Member States. Austria and ten non-EU
countries use the consumption shares of a proxy country (Germany in the case of
Austria). The mapping is defined in
``zgcameurope_L107.en_consumption_shares.R``.

.. _heat-pump-shares:

**Heat pump consumption by decile**

Heat pump consumption by decile is not taken from the household database but
estimated separately. Five alternative allocation rules are available in ``A44.en_consumption_shares_hp_EUR.csv``:

.. list-table::
   :header-rows: 1
   :widths: 18 82

   * - Rule
     - Description
   * - ``smoothed``
     - **Default.** Logistic function of GDP per capita, anchored to the point
       where the cumulative share of the original model crosses 0.5 (steepness 6)
   * - ``liquidity``
     - Original liquidity model, in which the lowest deciles can have zero
       consumption
   * - ``blend``
     - 90% of the ``liquidity`` share plus 10% of a share proportional to GDP per
       capita
   * - ``engel``
     - Power function of GDP per capita, with the exponent fitted to the original
       share of the top decile
   * - ``quadratic``
     - Power function of GDP per capita with a fixed exponent of 2

To use another rule, change ``hp_model`` in
``zgcameurope_L107.en_consumption_shares.R`` and run the data system again.


Food system
^^^^^^^^^^^

By default, food demand is represented by a single consumer per region, as in
GCAM-core.

Optionally, food demand can be represented across household income deciles, which
allows the model to capture heterogeneous consumption patterns and distributional
impacts across socioeconomic groups. This option is not active in any of the
scenarios provided. To activate it, edit the configuration file:

1. Comment out the line that loads ``ag_an_demand_input.xml``.
2. Uncomment the line that loads ``ag_an_demand_input_multiple_consumers.xml``.


Commodity trade
^^^^^^^^^^^^^^^

GCAM-Europe extends the standard GCAM Armington trade structure by introducing
a dedicated representation of the European Economic Area (EEA).

While trade between Europe and the rest of the world follows the standard GCAM
trade formulation, intra-European trade is represented through an additional
nested Armington structure with substantially reduced trade barriers. This
allows the model to reproduce the integrated European internal market while
supporting analyses of policies such as the Carbon Border Adjustment Mechanism
(CBAM).

.. figure:: ../_static/Commodity_trade_structure_GCAM_Europe.png
   :width: 85%
   :align: center

   Trade structure implemented in GCAM-Europe.


.. _macro-module:

Macroeconomic module
^^^^^^^^^^^^^^^^^^^^

All GCAM-Europe scenarios load the GCAM macroeconomic module (MACRO) by default.
The ``FixedGDP-Path`` option of the configuration file controls how GDP is
determined:

* ``1`` (default): GDP is calibrated to the exogenous path.
* ``0``: GDP is endogenous and responds to changes in the modelled system.


.. _non-co2-emissions:

Non-CO\ :sub:`2` emissions
^^^^^^^^^^^^^^^^^^^^^^^^^^^

The four electricity load segments report greenhouse gases (CH\ :sub:`4` and
N\ :sub:`2`\ O) and air pollutants (SO\ :sub:`2`, NO\ :sub:`x`, CO, NMVOC, BC,
and OC), together with their emission controls. National electricity emissions are
distributed across load segments and cooling technologies according to fuel input.

Some countries report emissions for fuels with almost no generation, which leads
to implausible emission factors. Three corrections are applied:

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - Data
     - Correction
   * - Electricity emission factors (last calibration year)
     - Limited to 10 times the European median for greenhouse gases and 100 times
       for air pollutants
   * - Other SSP emission factors
     - Limited to 10 times the European median, when at least 8 regions have a
       positive value
   * - Electricity efficiency (final calibration year)
     - Values below 0.05 are replaced by the median of the other regions

Marginal abatement cost curves for non-CO\ :sub:`2` gases use the EPA 2025 data
introduced in GCAM-core 8.9.


Land use
^^^^^^^^

Land-use data follow GCAM-core 8.10. In Europe, the protected fraction of
unmanaged land is now taken from the observed data (about 0.37) instead of the
default value of 0.9. This changes land-use emissions substantially with respect
to versions 8.7.3 to 8.9. See :ref:`release-8-10`.
