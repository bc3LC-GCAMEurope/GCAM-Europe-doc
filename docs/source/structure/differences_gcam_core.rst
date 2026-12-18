Updates with respect to GCAM-core 8.11
======================================

The first two numbers of a GCAM-Europe version identify the GCAM-core version on which it is based, and the third
number identifies the GCAM-Europe update. GCAM-Europe v8.11.3 is therefore the third update based on GCAM-core 8.11.

This page describes the two main data updates of GCAM-Europe with respect to GCAM-core 8.11:

* :ref:`Electricity costs <cost-updates>`
* :ref:`Energy balances <balance-updates>`

The structural extensions of GCAM-Europe, such as the country-level regions and the electricity load segments, are
described in :doc:`model_structure`, and the electricity sector in :doc:`electricity`.


.. _cost-updates:

Electricity costs
-----------------

GCAM-core uses the NREL Annual Technology Baseline (ATB) for electricity technology costs in all regions. GCAM-Europe
replaces these costs in European countries with the JRC technology assumptions prepared for the European Commission's
2040 climate target.

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Element
     - GCAM-core 8.11
     - GCAM-Europe v8.11.3
   * - Cost source
     - ATB 2024
     - JRC (EU-wide values)
   * - Costs replaced
     -
     - Capital, fixed O&M, and variable O&M
   * - Offshore wind
     - One technology
     - Fixed-bottom and floating, with separate JRC costs
   * - Rooftop PV
     - ATB 2024
     - JRC, mean of residential and commercial PV
   * - Existing nuclear reactors
     - ATB 2024
     - JRC cost of refurbishment
   * - After 2050
     - ATB 2024
     - JRC value for 2050, with the trend of the ATB data
   * - Efficiencies and capacity factors
     - GCAM-core
     - GCAM-core

The following table shows the JRC capital costs used for some technologies, before conversion to 1975 USD:

.. list-table::
   :header-rows: 1
   :widths: 40 15 15 15 15

   * - Capital cost (EUR/kW)
     - 2020
     - 2030
     - 2040
     - 2050
   * - Offshore wind, fixed-bottom
     - 2526
     - 1969
     - 1648
     - 1558
   * - Offshore wind, floating
     - 5107
     - 3213
     - 2531
     - 2479
   * - Rooftop PV
     - 1172
     - 890
     - 730
     - 703

The conversion method and the exceptions are described in
:ref:`Electricity technology costs <electricity-costs>`.

**Main files**

* ``2040CT_TechnologyAssumptions_Energy_PowerHeat.csv`` and ``2040CT_TechnologyAssumptions_Energy_CleanFuels.csv``:
  JRC cost data.
* ``mappings/jrc_gcam_elec_tech_mapping.csv``: correspondence between JRC and GCAM technologies.
* ``zgcameurope_L1233.elec_cost_data.R``: processing of the costs.


.. _balance-updates:

Energy balances
---------------

GCAM-core is calibrated to the IEA energy balances. GCAM-Europe uses the Eurostat balances for the 37 European
countries covered by Eurostat. Belarus and Switzerland keep the IEA data.

In v8.11.3, the Eurostat data are updated to the releases available in 2026.

.. note::

   The balances include data up to 2024, but the model only uses them up to 2021, the final calibration year.

.. list-table::
   :header-rows: 1
   :widths: 34 34 32

   * - Data
     - Eurostat dataset
     - File
   * - Complete energy balances
     - ``nrg_bal_c``
     - ``nrg_bal_c.csv.gz``
   * - Household energy consumption by end use
     - ``nrg_d_hhq``
     - ``estat_nrg_d_hhq_filtered_en.csv``
   * - Ambient heat captured by heat pumps
     - ``nrg_ind_ahbtc``
     - ``estat_nrg_ind_ahbtc_filtered_en.csv``
   * - Average household size
     - ``ilc_lvph01``
     - ``estat_ilc_lvph01_filtered_en.csv``
   * - Average dwelling size
     - ``ilc_lvho32``
     - ``estat_ilc_hcmh02_filtered_en.csv``

The update also changes how some data are processed:

* **Floorspace:** residential floorspace per person is based on dwelling sizes from 2023 instead of 2012.
* **Pumped hydro:** its electricity consumption is included in the own use of the electricity sector.
* **Solar thermal:** energy used in buildings is no longer counted twice.
* **Heat pumps in the United Kingdom:** the last Eurostat observation (2019) is extended to 2021.
* **Municipal solid waste:** supply curves are defined by country from Eurostat data, instead of being downscaled from
  the aggregated European curves.

**Main files**

* ``zgcameurope_L101.en_bal_Eurostat.R``: energy balances by country.
* ``zgcameurope_L144.building_det_en.R`` and ``zgcameurope_L144.building_det_flsp.R``: energy consumption and
  floorspace in buildings.
* ``zgcameurope_L113.MSW.R``: municipal solid waste.

The input data are stored in ``input/gcamdata/inst/extdata/gcam-europe/``, and the R files in ``input/gcamdata/R/``.
