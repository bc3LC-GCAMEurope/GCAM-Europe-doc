Release Notes
=============

This page summarises the changes introduced in GCAM-Europe since v8.7.1. Each version corresponds to a
tag in the `GCAM-Europe repository <https://github.com/bc3LC-GCAMEurope/gcam-core>`_, and the linked pull
requests (PRs) contain the full technical detail.

The results quoted on this page are those reported in the pull requests.

.. list-table::
   :header-rows: 1
   :widths: 12 16 18 54

   * - Version
     - Date
     - Pull requests
     - Main changes
   * - v8.11.3
     - 17 Dec 2026
     - `#20`_
     - Updated Eurostat balances; JRC costs for offshore wind and rooftop PV; grid storage
   * - v8.11.2
     - 15 Nov 2026
     - `#18`_, `#19`_
     - JRC electricity costs; air pollutants in electricity segments
   * - v8.11.1
     - 21 Oct 2026
     - `#17`_
     - Fixed-bottom and floating offshore wind
   * - v8.11
     - 20 Oct 2026
     - `#16`_
     - GCAM-core 8.11: fossil resources
   * - v8.10
     - 17 Oct 2026
     - `#16`_
     - GCAM-core 8.10: land use
   * - v8.9
     - 17 Oct 2026
     - `#16`_
     - GCAM-core 8.9: non-CO\ :sub:`2` abatement costs
   * - v8.8
     - 16 Oct 2026
     - `#14`_, `#15`_
     - GCAM-core 8.8; wind, solar, nuclear, and hydrogen adjustments
   * - v8.7.3
     - 30 Sep 2026
     - `#13`_
     - MACRO module by default; solver improvements; income distribution
   * - v8.7.2
     - 20 Aug 2026
     - `#10`_
     - DIAMOND household database; heat pump consumption by decile


Upgrading from v8.7.1
---------------------

* **Use the executable of the new version.** The C++ code changed in v8.7.2, v8.7.3, and v8.11, so an older
  ``gcam.exe`` should not be combined with the new input files.
* **Run the data system again** to regenerate all XML files.
* **Update custom configuration files.** Add the new components listed in :ref:`scenario-configurations` and
  replace any reference to ``cal_broyden_config_diamond.xml`` with ``cal_broyden_config.xml``.
* **Update custom policy files and queries** that refer to ``wind_offshore`` or to the Generation III nuclear
  technology, as both have been replaced by new technologies.

.. warning::

   **Do not mix results from different versions.** Electricity costs, energy balances, land-use emissions, and air
   pollutant emissions are not directly comparable with those of v8.7.1.


v8.11.3
-------

Energy balances (`#20`_)
^^^^^^^^^^^^^^^^^^^^^^^^

* The Eurostat energy balances and the household, heat pump, and dwelling data are updated to the 2026 releases. See
  :ref:`Energy balances <balance-updates>`.
* The consumption of pumped hydro is included in the own use of electricity.
* Solar thermal energy in buildings is no longer counted twice. In the EU-27, it changes from 0.208 to 0.104 EJ in
  2021.
* Heat pumps in the United Kingdom are restored in the calibration years.
* Municipal solid waste uses supply curves by country.

Electricity costs (`#20`_)
^^^^^^^^^^^^^^^^^^^^^^^^^^

* Offshore wind and rooftop PV use JRC costs instead of ATB costs.
* Existing nuclear reactors use the JRC cost of refurbishment instead of the cost of a new reactor.
* The cost ratios of the advanced and low technology scenarios are corrected. The largest effect is on nuclear.

See :ref:`Electricity costs <cost-updates>`.

Electricity sector (`#20`_)
^^^^^^^^^^^^^^^^^^^^^^^^^^^

* All load segments use the GCAM-core capacity factors. Previously, they were reduced in the intermediate,
  sub-peak, and peak segments.
* Grid storage also supplies the sub-peak segment and can charge with intermediate electricity. The ``battery``
  technology is replaced by ``battery_off`` and ``battery_int``. See :ref:`Grid storage <grid-storage>`.
* The nuclear share-weight in the peak segment is limited to 0.02.
* Wind share-weights are adjusted in Belgium, Denmark, Germany, the Netherlands, and the United Kingdom.

Bioenergy and fuel production (`#20`_)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* European countries have their own share-weights for refining and gas processing.
* The cost of biomass gasification in Europe is reduced to represent biogas from manure.
* The expansion of dedicated bioenergy crops is limited in all regions, and more strongly in Europe.
* Biofuel and coal-to-liquids technologies with carbon capture are introduced more slowly in all regions.

Fossil resources (`#20`_)
^^^^^^^^^^^^^^^^^^^^^^^^^

* The capacity of historical vintages is scaled after calibration, so that production does not increase artificially
  in the first projection period.

.. note::

   **Known issue.** The European onshore wind file, ``onshore_wind_EUR.xml``, is generated but not loaded by the
   GCAM-Europe configurations. The correction is planned for v8.11.4.


v8.11.2
-------

Electricity costs (`#19`_)
^^^^^^^^^^^^^^^^^^^^^^^^^^

* Capital, fixed O&M, and variable O&M costs of the segmented electricity technologies are based on the JRC
  technology assumptions instead of the ATB. See :ref:`Electricity technology costs <electricity-costs>`.
* Costs in the calibration years also change, because the 2020 JRC value is used for all historical years.

Effect on the Reference scenario in Europe:

.. list-table::
   :header-rows: 1
   :widths: 55 15 15 15

   * - Change with respect to the previous costs
     - 2030
     - 2040
     - 2050
   * - Total electricity generation
     - +3.7%
     - +2.4%
     - -1.0%

* In 2050, generation increases for biomass (+51%) and onshore wind with storage (+0.49 EJ), and decreases for
  utility-scale PV (-21%), nuclear (-20%), and onshore wind without storage (-0.27 EJ).
* Electricity prices fall by 14% to 23% in 2030 and by 1% to 7% in 2050, depending on the segment.

Emissions (`#18`_)
^^^^^^^^^^^^^^^^^^

* The electricity load segments report air pollutants and their emission controls. Previously, they only
  reported CH\ :sub:`4` and N\ :sub:`2`\ O.
* Emissions from cogeneration in grid region countries are now linked to the correct technologies
  (``<fuel> cogen_grid``).
* Implausible emission factors and electricity efficiencies are corrected. See :ref:`non-co2-emissions`.

European electricity emissions in 2021 are now in line with GCAM-core:

.. list-table::
   :header-rows: 1
   :widths: 25 25 25 25

   * - Pollutant (Tg)
     - Before
     - v8.11.2
     - GCAM-core 8.11
   * - SO\ :sub:`2`
     - 2.27
     - 3.79
     - 3.78
   * - NO\ :sub:`x`
     - 0.31
     - 1.15
     - 1.14
   * - CO
     - 0.04
     - 0.45
     - 0.45

Data system and solver (`#18`_)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* The inputs and outputs declared in the ``zgcameurope_*`` modules match the code, so ``driver()`` and
  ``driver_drake()`` behave in the same way.
* Empty agricultural and F-gas emission blocks are no longer written to the XML files.
* Natural gas tolerance exceptions have been removed from ``cal_broyden_config.xml``. Four exceptions remain, for
  the pasture and fodder grass markets of Iceland and Cyprus.


v8.11.1
-------

Offshore wind (`#17`_)
^^^^^^^^^^^^^^^^^^^^^^

* Offshore wind is divided into ``wind_offshore_fixed`` and ``wind_offshore_floating``, with separate resources,
  costs, and share-weights by country. See :ref:`Offshore wind <offshore-wind>`.
* Electricity segments, cooling, trade, emissions, and the DIAMOND policy file
  ``policy_ccap_eu_fixdiamond.xml`` use the new technologies.
* Calibrated offshore generation in Europe is 0.081 EJ in 2015 and 0.300 EJ in 2021.

This version is based on earlier work by GitHub contributor ``blancaplorenzo`` (PR #6).


v8.11
-----

Fossil resources (`#16`_)
^^^^^^^^^^^^^^^^^^^^^^^^^

* Integrates the resource and gas trade changes of GCAM-core 8.11.
* Adds zero calibrated production of unconventional oil in regions without it, as required by the new C++ code.
* Keeps the GCAM-Europe back-calculation of historical reserves for crude oil, natural gas, and coal, because the
  GCAM-core algorithm does not converge in 2025.
* Total calibrated reserves decrease by 7%: crude oil from 781 to 672 EJ, natural gas from 803 to 722 EJ, and coal
  from 1225 to 1206 EJ.


.. _release-8-10:

v8.10
-----

Land use (`#16`_)
^^^^^^^^^^^^^^^^^

* Integrates the land-use data and preprocessing changes of GCAM-core 8.10.
* Corrects the pasture land type of Malta in the calibration years.

.. warning::

   Land-use change (LUC) emissions are not comparable with earlier versions. In 2025, Europe changes from a sink
   of about 32 MtC/yr to a source of about 73 MtC/yr, and global LUC emissions increase from 337 to 836 MtC/yr.

   This is an expected correction. From v8.7.3 to v8.9, no protected-area data were available for 2021, and
   the model used a default protected fraction of 0.9 for unmanaged land. From v8.10 onwards, it uses the observed
   fraction (about 0.37), as GCAM-core does.


v8.9
----

Non-CO\ :sub:`2` abatement costs (`#16`_)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* Marginal abatement cost curves use the EPA 2025 data instead of the EPA 2019 data.
* The raw EPA file is not included in the repository because of its size. The data system uses prebuilt data
  instead. The raw data are available at https://doi.org/10.5281/zenodo.20337889.


v8.8
----

GCAM-core 8.8 (`#14`_)
^^^^^^^^^^^^^^^^^^^^^^

* Integrates GCAM-core 8.8 while keeping the GCAM-Europe sector structure.
* Generation III nuclear is replaced by ``large reactor`` and ``SMR``.
* Electricity costs are based on the ATB 2024, and the PV capacity factor varies over time. For the load segments,
  these costs were later replaced in v8.11.2.
* The hydrogen sector is rewritten with updated techno-economic data.

Wind, solar, and nuclear (`#14`_)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* Wind and solar retire gradually for all vintages from the final calibration year.
* The nuclear share-weight is 0 until 2040 and increases to 0.3 by 2060.
* All periods solve in about 8,700 iterations, compared with about 26,000 before these adjustments.

Hydrogen (`#14`_)
^^^^^^^^^^^^^^^^^

* End-use hydrogen sectors consistently use ``elect_td_h2``. Previously, hydrogen delivered by pipeline used
  ``elect_td_en``.

Queries (`#15`_)
^^^^^^^^^^^^^^^^

* The ``elec gen by gen tech`` query in ``Main_queries.xml`` is corrected for European countries.


v8.7.3
------

Macroeconomic module (`#13`_)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* MACRO is loaded by default in the Reference, ClimPol, and DIAMOND scenarios. See :ref:`macro-module`.
* The three scenarios were verified with both fixed and endogenous GDP. With endogenous GDP, convergence was
  verified through 2050.

Solver (`#13`_)
^^^^^^^^^^^^^^^

* Markets that stop being solved during a run no longer block the solution of a period.
* The ``max-price-step`` parameter limits the relative price change per iteration.
* Solution parameters can be applied to a good in all regions.
* All scenarios share ``cal_broyden_config.xml``.

Data (`#13`_)
^^^^^^^^^^^^^

* Future household income shares use the DIAMOND income distribution.
* Oil-credit constraints are applied to the segmented European electricity technologies through
  ``liquids_limits_europe.xml``.
* Historical gas export shares are recalculated, so that LNG and pipeline trade are consistent.
* Oil resource data are corrected for regions of the former Soviet Union.
* The demand function for traditional biomass and coal in buildings no longer includes the squared income term.


v8.7.2
------

Households (`#10`_)
^^^^^^^^^^^^^^^^^^^

* Residential energy consumption by income decile is based on the DIAMOND household database.
* Heat pump consumption by decile is estimated with a smoothed income threshold. Four alternative rules are
  available. See :ref:`Heat pump consumption by decile <heat-pump-shares>`.


.. _#10: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/10
.. _#13: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/13
.. _#14: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/14
.. _#15: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/15
.. _#16: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/16
.. _#17: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/17
.. _#18: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/18
.. _#19: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/19
.. _#20: https://github.com/bc3LC-GCAMEurope/gcam-core/pull/20
