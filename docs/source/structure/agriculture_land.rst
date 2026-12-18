Agriculture, land use, and food
===============================

Food demand
-----------

By default, food demand is represented by a single consumer per region, as in
GCAM-core.

Optionally, food demand can be represented across household income deciles, which
allows the model to capture heterogeneous consumption patterns and distributional
impacts across socioeconomic groups.

.. note::

   Food demand by income decile is not active in any of the scenarios provided. To
   activate it, edit the configuration file:

   1. Comment out the line that loads ``ag_an_demand_input.xml``.
   2. Uncomment the line that loads ``ag_an_demand_input_multiple_consumers.xml``.


Land use
--------

Land-use data follow GCAM-core 8.10. In Europe, the protected fraction of
unmanaged land is now taken from the observed data (about 0.37) instead of the
default value of 0.9.

.. warning::

   This changes land-use emissions substantially with respect to versions 8.7.3 to
   8.9. See :ref:`release-8-10`.
