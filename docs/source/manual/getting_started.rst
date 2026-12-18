Getting started
===============

This page takes you from getting the model to the results of the reference scenario. The steps follow the
:ref:`modelling workflow <workflow-overview>`, and each one is described in more detail in the rest of the user
manual.

.. _gs-get-model:

1. Get the model
----------------

You can get GCAM-Europe in two ways:

.. tab-set::

   .. tab-item:: Download a release package

      Go to the `GCAM-Europe releases page <https://github.com/bc3LC-GCAMEurope/gcam-core/releases>`_ on GitHub and,
      under **Assets** of the release you want, download the Windows release package
      (``gcam-europe-<version>-Windows-Release-Package.zip``, about 400 MB). Unzip it.

      The package is ready to run. It includes the compiled model (``exe/gcam.exe`` and ``exe/run-gcam.bat``), the
      libraries it needs, the XML input files, and the ModelInterface, so you can go directly to :ref:`gs-run`.
      Steps 2 and 3 are only needed if you want to change the input data.

      .. note::

         Release packages are published for selected versions. Check that there is one for the version you need: at
         the time of writing, the latest package is v7.2.0. For the version described in this documentation
         (v8.11.3), clone the repository if there is no package yet.

   .. tab-item:: Clone the repository

      Clone the repository and select the version described in this documentation:

      .. code-block:: console

         $ git clone https://github.com/bc3LC-GCAMEurope/gcam-core.git
         $ cd gcam-core
         $ git checkout gcam-europe-v8.11.3

      The repository contains the source code and the data system, but not the compiled model (``gcam.exe``), the
      ``libs/`` folder with the libraries it needs, or the ``run-gcam.bat`` launch script. Take them from a release
      package, or compile the model as described in the
      `GCAM documentation <https://jgcri.github.io/gcam-doc/gcam-build.html>`_. Then follow steps 2 to 5.


2. Set up R
-----------

Open ``input/gcamdata/gcamdata.Rproj`` in RStudio, with R 4.4.0, and install the R packages:

.. code-block:: r

   > renv::restore()
   > install.packages("nloptr")

``renv::restore()`` installs the package versions defined in ``input/gcamdata/renv.lock``. The ``nloptr`` package is
not in that file but is needed to calibrate the electricity load segments.


3. Generate the input files
---------------------------

Run the data system from the same R session:

.. code-block:: r

   > devtools::load_all()
   > driver_drake()

The XML input files are written to ``input/gcamdata/xml/``. A complete run of the data system can take a long time.
Later runs with ``driver_drake()`` only rebuild the parts whose inputs have changed.


.. _gs-run:

4. Run a scenario
-----------------

Each scenario is defined by a configuration file in ``exe/`` (see :ref:`scenario-configurations`). To run the
reference scenario, either:

* copy ``configuration_eur_ref.xml`` to ``configuration.xml`` and run ``run-gcam.bat``; or
* pass the configuration file directly to the model:

  .. code-block:: console

     $ cd exe
     $ gcam.exe -C configuration_eur_ref.xml

.. tip::

   Results are written to ``output/database_basexdb``, except for the DIAMOND scenario, which writes to
   ``output/database_basexdb_diamond``. A new run with the same scenario name replaces the previous results in the
   database.


5. Explore the results
----------------------

**With the ModelInterface.** Open ``output/modelinterface/ModelInterface.jar`` (Java is required), open the output
database, and run the queries in ``output/queries/Main_queries.xml``.

**With R.** The ``rgcam`` package reads the database directly. It is not part of ``renv.lock`` and is installed from
GitHub:

.. code-block:: r

   > remotes::install_github("JGCRI/rgcam")
   > library(rgcam)
   > conn <- localDBConn("output", "database_basexdb")
   > prj <- addScenario(conn, "gcam_europe.dat", "Ref", "output/queries/Main_queries.xml")
   > getQuery(prj, "CO2 emissions by region")

The paths are relative to the root of the repository. In Python, the ``gcamreader`` package offers the same
functions. Other ways to analyse the results are described in the :ref:`workflow overview <workflow-overview>`.
