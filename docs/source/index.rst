GCAM-Europe Documentation
=========================

**GCAM-Europe** is a version of the Global Change Analysis Model (GCAM) in which each European country is
represented as a separate region. It was developed within the Horizon Europe DIAMOND project to analyse European
climate and energy policies at country level, while keeping the global consistency of GCAM.

This documentation describes the model's structure, data sources, assumptions, and how to run it.

.. card:: :octicon:`book` Reference paper
   :class-card: gcam-eu-paper

   Sampedro, J., Horowitz, R., Rodés-Bachs, C., Koasidis, K., and Van de Ven, D.-J. (2026).
   **GCAM-Europe v7.2.0: enhancing policy-relevant climate modelling through spatial and sectoral detail.**
   *Geoscientific Model Development*, 19, 7741–7766. https://doi.org/10.5194/gmd-19-7741-2026

   :bdg-link-primary:`Read the paper <https://gmd.copernicus.org/articles/19/7741/2026/>`
   :bdg-link-secondary:`Preprint and review discussion <https://egusphere.copernicus.org/preprints/2025/egusphere-2025-3546/>`
   :bdg-ref-secondary:`Studies using GCAM-Europe <key-references>`

   .. dropdown:: How to cite GCAM-Europe
      :icon: quote
      :color: light
      :class-container: gcam-eu-cite

      If you use GCAM-Europe, please cite:

      Sampedro, J., Horowitz, R., Rodés-Bachs, C., Koasidis, K., and Van de Ven, D.-J., 2026. GCAM-Europe v7.2.0:
      enhancing policy-relevant climate modelling through spatial and sectoral detail. Geoscientific Model
      Development 19, 7741–7766. https://doi.org/10.5194/gmd-19-7741-2026

      .. code-block:: bibtex

         @Article{gmd-19-7741-2026,
           AUTHOR  = {Sampedro, J. and Horowitz, R. and Rod\'es-Bachs, C. and Koasidis, K. and Van de Ven, D.-J.},
           TITLE   = {GCAM-Europe v7.2.0: enhancing policy-relevant climate modelling through spatial and sectoral detail},
           JOURNAL = {Geoscientific Model Development},
           VOLUME  = {19},
           NUMBER  = {16},
           PAGES   = {7741--7766},
           YEAR    = {2026},
           URL     = {https://gmd.copernicus.org/articles/19/7741/2026/},
           DOI     = {10.5194/gmd-19-7741-2026}
         }

      To cite the exact version of the code, see :ref:`how-to-cite`.

.. container:: gcam-eu-banner

   **Current version: v8.11.3**, based on GCAM-core 8.11. See the :doc:`releases/release_notes` for the changes
   since v8.7.1.


Where to start
--------------

.. grid:: 1 2 2 2
   :gutter: 3

   .. grid-item-card:: :octicon:`rocket` Getting started
      :link: manual/getting_started
      :link-type: doc

      Download or clone the model, run a scenario, and open the results.

   .. grid-item-card:: :octicon:`stack` Model structure
      :link: structure/model_structure
      :link-type: doc

      Regions, electricity, buildings and households, trade, emissions, and the other sectors of the model.

   .. grid-item-card:: :octicon:`tag` What's new in v8.11.3
      :link: releases/release_notes
      :link-type: doc

      Updated Eurostat balances, JRC electricity costs, and grid storage. All changes since v8.7.1.

   .. grid-item-card:: :octicon:`git-compare` Differences from GCAM-core
      :link: structure/differences_gcam_core
      :link-type: doc

      Electricity costs and energy balances: what GCAM-Europe changes with respect to GCAM-core 8.11.


GCAM-Europe at a glance
-----------------------

.. grid:: 2 2 4 4
   :gutter: 2

   .. grid-item-card:: 39
      :class-card: gcam-eu-stat

      European countries

   .. grid-item-card:: 8
      :class-card: gcam-eu-stat

      Electricity grid regions

   .. grid-item-card:: 4
      :class-card: gcam-eu-stat

      Electricity load segments

   .. grid-item-card:: 10
      :class-card: gcam-eu-stat

      Household income deciles

The rest of the world is represented with the 27 non-European regions of GCAM-core, so the model has 66 regions in
total.

----

*Funded by the European Union (Grant Agreement 101081179). Licences, project information, and contributors are
listed in* :doc:`about`.


.. toctree::
   :hidden:
   :maxdepth: 2
   :caption: Introduction

   introduction/intro
   introduction/model_overview

.. toctree::
   :hidden:
   :maxdepth: 2
   :caption: User Manual

   manual/getting_started
   manual/manual

.. toctree::
   :hidden:
   :maxdepth: 2
   :caption: Model Structure

   structure/model_structure
   structure/differences_gcam_core

.. toctree::
   :hidden:
   :maxdepth: 2
   :caption: Limitations & Improvements

   limitations/limitations

.. toctree::
   :hidden:
   :maxdepth: 2
   :caption: References

   references/references

.. toctree::
   :hidden:
   :maxdepth: 2
   :caption: Release Notes

   releases/release_notes

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: About

   about
