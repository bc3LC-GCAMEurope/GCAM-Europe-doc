GCAM-Europe documentation
=========================

This repository holds the source of the documentation of **GCAM-Europe**, a
version of the Global Change Analysis Model (GCAM) with a detailed
representation of Europe, developed at the Basque Centre for Climate Change
(BC3). The site is built with `Sphinx <https://www.sphinx-doc.org/>`_ and
published on `Read the Docs <https://about.readthedocs.com/>`_.

The documentation describes **GCAM-Europe v8.11.3**, which is based on
GCAM-core 8.11. The model itself is in a separate repository:
`bc3LC-GCAMEurope/gcam-core <https://github.com/bc3LC-GCAMEurope/gcam-core>`_.

Contents of the documentation
-----------------------------

- **Introduction**: what GCAM-Europe is and an overview of the model.
- **User manual**: a getting-started guide, the folder structure, the
  modelling workflow, scenario configurations and output analysis.
- **Model structure**: the regional representation and one page per sector
  (electricity, fuels and resources, buildings, transport and industry,
  agriculture and land use, trade, non-CO2 emissions, macroeconomy), plus the
  differences from GCAM-core.
- **Limitations** of the model.
- **Release notes** for each GCAM-Europe version.
- **About**: project information, consortium, funding and licence.

Repository structure
--------------------

::

    .readthedocs.yaml        Read the Docs build configuration
    docs/
    ├── requirements.txt     Python packages needed to build the site
    ├── Makefile, make.bat   Build commands for Linux/macOS and Windows
    └── source/
        ├── conf.py          Sphinx configuration
        ├── index.rst        Home page
        ├── about.rst
        ├── introduction/
        ├── manual/
        ├── structure/       Model structure, one page per sector
        ├── limitations/
        ├── releases/
        └── _static/         Figures, logo and custom.css

Building the documentation locally
----------------------------------

You need Python 3.10 or later.

1. Install the packages listed in ``docs/requirements.txt``::

       pip install -r docs/requirements.txt

2. Build the HTML site::

       cd docs
       make html          # Linux or macOS
       make.bat html      # Windows

3. Open ``docs/build/html/index.html`` in a browser.

The diagrams are drawn with Mermaid, which the browser loads from the
internet. They are not shown when you view the site offline.

Writing and editing pages
-------------------------

Pages are written in reStructuredText (``.rst``). Besides standard Sphinx,
the site uses these extensions:

- `sphinx-design <https://sphinx-design.readthedocs.io/>`_ for cards, grids,
  icons and drop-down sections;
- `sphinx-copybutton <https://sphinx-copybutton.readthedocs.io/>`_ for the
  copy button on code blocks;
- `sphinxcontrib-mermaid <https://github.com/mgaitan/sphinxcontrib-mermaid>`_
  for diagrams (``.. mermaid::``).

Some conventions:

- Put figures in ``docs/source/_static/`` and give each one a caption, so
  that it is numbered. Add ``:target:`` with the image path, so that readers
  can open the full-size image with a click.
- Use ``.. note::``, ``.. tip::`` and ``.. warning::`` for information that
  readers should not miss.
- To add a page, create the ``.rst`` file and add it to a ``toctree``: in
  ``index.rst`` for a new section, or in the overview page of an existing
  section (for a new sector, ``structure/model_structure.rst``).

Publishing
----------

Read the Docs builds the site from this repository with the settings in
``.readthedocs.yaml``. When you add an extension in ``conf.py``, also add the
package to ``docs/requirements.txt``. Otherwise the online build fails.

Updating to a new GCAM-Europe version
-------------------------------------

1. Add a section to ``releases/release_notes.rst`` that describes the changes.
2. Change ``version`` in ``conf.py`` and the version banner in ``index.rst``.
3. Check the pages that refer to the changed parts of the model, and the
   version tag in ``manual/getting_started.rst``.

Licence and funding
-------------------

The licence, funding and consortium information are on the **About** page of
the documentation (``docs/source/about.rst``).
