Fuels and resources
===================

Hydrogen
--------

The hydrogen sector follows the structure introduced in GCAM-core 8.8, with
updated techno-economic data. Two electricity inputs are distinguished, because
the policy files treat them differently:

* ``elect_td_h2`` supplies end-use hydrogen (``H2 LDV``, ``H2 MHDV``, and
  ``LH2``), whether produced on site or delivered by truck or pipeline.
* ``elect_td_en`` supplies on-site electrolysis for industrial hydrogen and the
  pipeline and liquid truck distribution sectors.

Fossil resources
----------------

Fossil resources follow GCAM-core 8.11, with one deliberate difference.
GCAM-Europe keeps its own back-calculation of historical reserve additions, in
which every historical vintage produces at full capacity during its lifetime and
is then replaced. With the GCAM-core algorithm, the European fossil resource
markets do not converge in 2025. After calibration, the capacity of the historical
vintages is scaled to match production in the final calibration year.

Municipal solid waste
---------------------

Supply curves for municipal solid waste are defined by country for the 37
countries covered by Eurostat. Belarus and Switzerland keep the GCAM-core curves.
