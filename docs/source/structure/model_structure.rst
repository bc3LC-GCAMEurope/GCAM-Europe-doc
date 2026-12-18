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

.. only:: html

   .. raw:: html
      :file: ../_static/gcam_systems.html

.. only:: not html

   .. figure:: ../_static/Overview_of_GCAM_modelling_framework.png
      :width: 85%
      :align: center

      Overview of the GCAM modelling framework.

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
markets, technologies, households, and socioeconomic conditions. The regional
representation and the data sources apply to all sectors and are described on
this page. Each sector is described on its own page (see `Sectors`_).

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

.. only:: html

   .. raw:: html
      :file: ../_static/world_regions.html

.. only:: not html

   .. figure:: ../_static/Regional_disaggregation_in_GCAM_Europe.png
      :width: 85%
      :align: center

      Regional representation implemented in GCAM-Europe.

.. _region-map:

The interactive map below shows the European regions of GCAM-Europe, coloured by
the electricity grid region to which they belong. Click a region to see the
input data that the model uses for it in the base year (2021): population, GDP,
electricity production by technology and electricity trade. Each region also
shows the source of its energy balance in every historical year.

.. only:: html

   .. raw:: html
      :file: ../_static/region_map.html

The energy balances of the European regions come from Eurostat (``nrg_bal_c``)
from 1990 onwards. The IEA World Energy Balances, processed by the GCAM-core
data system, are used in the following cases:

* years before 1990, for all regions;
* years in which a country of the region has no Eurostat data. For example, the
  United Kingdom uses the IEA for 2020 and 2021, Ukraine for 2021, Bosnia and
  Herzegovina before 2014, Moldova before 2010, and Serbia and Montenegro before
  2005;
* countries that are not in the Eurostat energy balance (Switzerland and
  Belarus), for all years.

.. note::

   The values in the map are input data, not model results. The electricity
   values for Eurostat countries are the gross electricity production in the
   Eurostat energy balance, which can differ slightly from the calibrated output
   of the model. The map is generated with ``docs/tools/region_map``.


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
(see :doc:`electricity`).

Sectors
-------

.. grid:: 1 2 2 2
   :gutter: 3

   .. grid-item-card:: :octicon:`zap` Electricity
      :link: electricity
      :link-type: doc

      Grid regions, load segments, offshore wind, storage, costs, and nuclear.

   .. grid-item-card:: :octicon:`flame` Fuels and resources
      :link: fuels_resources
      :link-type: doc

      Hydrogen, fossil resources, and municipal solid waste.

   .. grid-item-card:: :octicon:`home` Buildings and households
      :link: buildings_households
      :link-type: doc

      End uses, heat pumps, and households by income decile.

   .. grid-item-card:: :octicon:`package` Transport and industry
      :link: transport_industry
      :link-type: doc

      JRC-IDEES transport calibration and industrial data.

   .. grid-item-card:: :octicon:`globe` Agriculture, land use, and food
      :link: agriculture_land
      :link-type: doc

      Food demand by decile and protected land.

   .. grid-item-card:: :octicon:`arrow-switch` Commodity trade
      :link: trade
      :link-type: doc

      European Single Market within the Armington structure.

   .. grid-item-card:: :octicon:`pulse` Non-CO\ :sub:`2` emissions
      :link: emissions
      :link-type: doc

      Air pollutants by load segment and emission factor corrections.

   .. grid-item-card:: :octicon:`graph` Macroeconomic module
      :link: macroeconomy
      :link-type: doc

      MACRO with fixed or endogenous GDP.

.. toctree::
   :hidden:

   electricity
   fuels_resources
   buildings_households
   transport_industry
   agriculture_land
   trade
   emissions
   macroeconomy
