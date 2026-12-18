Software and hardware requirements
==================================

GCAM-Europe is distributed as a pre-configured release based on the Global
Change Analysis Model (GCAM). The release includes all files required to run
the reference model and therefore does not require users to compile the model
from source. The repository contains the complete workflow, from data
pre-processing to model execution and output visualisation.

Software requirements
---------------------

The GCAM-Europe release provides a complete working environment. Additional
software is only required for specific tasks within the modelling workflow.

The following software components are used:

- **R**, required to run the data system that prepares the model input data. Use
  **R 4.4.0**, the version defined in ``input/gcamdata/renv.lock``. The R
  packages listed in this file can be installed with ``renv::restore()``. The
  ``nloptr`` package, used to calibrate the electricity load segments, is not
  included and must be installed separately.
- **gcamdata**, the R package responsible for reading the raw input datasets,
  processing them, and generating the XML files used by GCAM.
- **Java Runtime Environment (JRE)**, required to run the GCAM
  ``ModelInterface`` for exploring model outputs and executing database queries.

GCAM itself is implemented in **C++**, although users of the distributed
release do not need to interact with the source code or compile the model.

Further information about the GCAM workflow and software architecture is
available in the official GCAM documentation:

https://jgcri.github.io/gcam-doc/user-guide.html

Hardware requirements
---------------------

The computational requirements of GCAM-Europe depend on the selected scenario
and model configuration. A modern multi-core processor and sufficient memory
are recommended for efficient execution.

.. list-table::
   :header-rows: 1
   :widths: 45 25

   * - Component
     - Minimum requirement
   * - Processor
     - 64-bit multi-core CPU
   * - Memory (RAM)
     - 4 GB
   * - Available disk space
     - At least 9 GB
   * - Operating system
     - 64-bit Windows, Linux, or macOS

Repository structure
====================

The GCAM-Europe repository is organised into a number of directories
corresponding to different stages of the modelling workflow.

::

   CONTRIBUTING.md
   LICENSE.md
   README.md
   Makefile

   exe/
   input/
   output/
      modelinterface/
   libs/
   cvs/
   util/

The main directories are described below.

``input/``
-----------

The ``input`` directory contains the complete GCAM data system.

This includes:

- the R scripts that configure and execute the data system;
- the initial input datasets;
- the **gcamdata** package configuration; and
- the XML files generated during data processing.

The data system reads the raw input datasets, performs all necessary
pre-processing steps, and generates a complete set of XML files describing the
GCAM-Europe model. These XML files constitute the direct inputs to the GCAM
simulation engine.

``exe/``
--------

The ``exe`` directory contains the executable version of GCAM-Europe.

Model simulations should be launched using ``run-gcam.bat``, which executes
GCAM with the appropriate configuration. The executable itself
(``gcam.exe``) is normally not run directly.

This directory also contains the main configuration file
(``configuration.xml``), which controls the simulation settings, including:

- the simulation time horizon;
- the location of output files;
- the XML input files included in the model;
- and the policy files activated for a given scenario.

Policy files are provided as additional XML files specifying assumptions such
as carbon prices, taxes, subsidies and other policy measures affecting
different regions, markets and simulation periods.

.. _scenario-configurations:

Scenario configurations
^^^^^^^^^^^^^^^^^^^^^^^

Three GCAM-Europe configuration files are provided in ``exe/``:

.. list-table::
   :header-rows: 1
   :widths: 34 18 48

   * - Configuration file
     - Scenario name
     - Description
   * - ``configuration_eur_ref.xml``
     - ``Ref``
     - Reference scenario, mainly consistent with SSP2
   * - ``configuration_eur_CLIMPOL.xml``
     - ``ClimPol``
     - Reference assumptions plus a fossil CO\ :sub:`2` constraint for the EU-27,
       climate policies in non-EU regions, and a bioenergy constraint
   * - ``configuration_eur_DIAMOND.xml``
     - ``DIAMOND_Baseline``
     - Reference assumptions plus the DIAMOND policy files. Results are written to
       ``output/database_basexdb_diamond``

To run one of them, use it as the ``configuration.xml`` file read by
``run-gcam.bat``, or pass it to the model with ``gcam.exe -C <file>``.

.. note::

   The other configuration files in ``exe/`` belong to GCAM-core and are not
   maintained for GCAM-Europe.

The three scenarios share the following settings:

- the MACRO module is loaded, with a fixed GDP path (see :ref:`macro-module`);
- ``liquids_limits_europe.xml`` applies the oil-credit constraints to the
  segmented European electricity technologies;
- ``emission_factor_controls_elecS_EUR.xml`` applies emission controls to the
  electricity load segments;
- ``wind_offshore_cal_swadjust.xml`` adjusts the wind share-weights of five
  countries with historical offshore wind;
- ``gridstorage_sw_edittogas.xml`` defines the share-weights of grid storage by
  country; and
- ``biogas_manure_adp.xml`` reduces the cost of biomass gasification, as most
  biogas in Europe is produced from manure at a lower cost.

Two optional files are included but commented out:

- ``EV_calib_basel.xml``, with survey-based electric vehicle adoption rates; and
- ``eea_trade_tax.xml``, which avoids circular trade within the EEA.

Solver configuration
^^^^^^^^^^^^^^^^^^^^

All scenarios use the same solver file,
``input/solution/cal_broyden_config.xml``. The former
``cal_broyden_config_diamond.xml`` has been removed.

Two options are specific to the GCAM-Europe solver:

- ``max-price-step`` limits the relative price change in each Broyden iteration,
  which improves stability; and
- a solution parameter defined for a ``good`` without a ``region`` applies to all
  regions.

``output/``
-----------

The ``output`` directory stores the results generated after each model run.

By default, simulation outputs are written to this directory, although the
destination can be modified through ``configuration.xml``.

This directory also contains the XML query files used by the GCAM
``ModelInterface`` to retrieve specific information from the output database.

``output/modelinterface/``
--------------------------

The ``output/modelinterface`` directory contains the Java-based graphical interface
used to inspect GCAM output databases.

The software allows users to execute predefined XML queries, explore simulation
results and export selected outputs for further analysis.

``libs/`` and ``cvs/``
----------------------

These directories contain the C++ libraries and supporting configuration files
required internally by GCAM.

Users working with the distributed release normally do not need to modify these
directories.

.. _workflow-overview:

Workflow overview
=================

The GCAM-Europe modelling workflow consists of three main stages.

.. mermaid::
   :caption: Modelling workflow of GCAM-Europe.

   flowchart TB
       subgraph S1["1. Data preparation"]
           direction LR
           RAW["Raw data<br/>Eurostat, JRC, IEA, ..."] --> GD["gcamdata (R)"] --> XML["XML input files<br/>input/gcamdata/xml"]
       end
       subgraph S2["2. Model execution"]
           direction LR
           CFG["Configuration file<br/>exe/configuration_eur_*.xml"] --> GCAM["GCAM-Europe (C++)<br/>gcam.exe"] --> DB["Output database<br/>output/database_basexdb"]
       end
       subgraph S3["3. Output analysis"]
           direction LR
           MI["ModelInterface"]
           RP["rgcam / gcamreader"]
           GR["gcamreport<br/>IAMC format"]
       end
       XML --> CFG
       DB --> MI & RP & GR


1. **Data preparation**

   The data system, implemented in R through the ``gcamdata`` package, reads
   the raw input datasets and generates the XML files required by GCAM.


2. **Model execution**

   The generated XML files are read by the GCAM simulation engine, implemented
   in C++, which executes the selected scenario according to the options
   defined in ``configuration.xml``.


3. **Output analysis**

   Simulation results are stored in the output database and can be analysed
   through several complementary approaches depending on the user's workflow
   and analysis requirements.

   - **Graphical interface** using the Java-based ``ModelInterface``, which
     allows users to browse the output database, inspect model results, and
     export data for further analysis.

   - **Programmatic analysis** using external scripting environments:
     
     - **R-based workflow** through the ``rgcam`` package, which provides
       direct access to GCAM databases for data extraction, post-processing,
       scenario comparison, and visualization.

     - **Python-based workflow** through the ``gcamreader`` package, enabling
       automated extraction of results, integration with the scientific Python
       ecosystem (e.g. pandas, numpy, matplotlib), and advanced scenario
       analysis.

   - **Standardized reporting** using the ``gcamreport`` package, which generates consistent datasets from GCAM and GCAM-Europe scenarios that comply with the Integrated Assessment Modeling Consortium (IAMC) reporting standards defined in the Common Definitions repository. This facilitates the harmonization, comparison, and dissemination of model results across different scenarios and modelling exercises.