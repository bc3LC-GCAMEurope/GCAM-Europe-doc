.. _macro-module:

Macroeconomic module
====================

All GCAM-Europe scenarios load the GCAM macroeconomic module (MACRO) by default.
The ``FixedGDP-Path`` option of the configuration file controls how GDP is
determined:

* ``1`` (default): GDP is calibrated to the exogenous path.
* ``0``: GDP is endogenous and responds to changes in the modelled system.
