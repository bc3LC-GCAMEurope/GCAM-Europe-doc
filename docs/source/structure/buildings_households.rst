Buildings and households
========================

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

Income distribution
-------------------

After 2015, income shares by decile come from the DIAMOND income distribution
projections. Moldova, Romania, and Serbia and Montenegro are not covered and keep
the default GCAM projections.

Energy consumption by decile
----------------------------

The DIAMOND household database combines EU-SILC and Household Budget Survey
microdata for 2015 and covers 26 EU Member States. Austria and ten non-EU
countries use the consumption shares of a proxy country (Germany in the case of
Austria). The mapping is defined in
``zgcameurope_L107.en_consumption_shares.R``.

.. _heat-pump-shares:

Heat pump consumption by decile
-------------------------------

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
