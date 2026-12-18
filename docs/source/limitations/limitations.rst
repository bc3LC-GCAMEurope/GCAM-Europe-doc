Limitations
==========================

Several limitations have been identified in the current implementation of the GCAM-Europe model.
These limitations reflect both structural constraints inherited from the GCAM framework and additional
challenges arising from the regional disaggregation of Europe. The points below summarise key areas
for improvement that can be addressed in future model developments.

a) **Computational complexity**  
   GCAM-Europe increases the spatial resolution of GCAM by explicitly representing individual European
   countries. This additional disaggregation significantly increases computational demand and model run
   time compared to the global GCAM configuration.

   Future improvements could focus on optimisation of data structures, solver efficiency, and potential
   reduction of unnecessary sectoral resolution where appropriate.

b) **Model documentation and transparency**  
   Although GCAM is well documented at the global level, the European disaggregation introduces additional
   layers of complexity that are not yet fully documented in a unified manner.

   Future work will aim to improve documentation of:

   - country-level data structures and harmonisation rules  
   - sectoral mapping between GCAM global regions and European countries  
   - assumptions introduced during downscaling and calibration  

c) **Data harmonisation and regional downscaling**  
   GCAM-Europe relies on the downscaling of global GCAM datasets to European countries. This process
   requires harmonisation of heterogeneous data sources and introduces uncertainty in sectoral and
   country-level allocations.

   In particular, differences in statistical definitions across Eurostat, national inventories, and GCAM
   base datasets may lead to inconsistencies in baseline calibration.

d) **Representation of intra-European heterogeneity**  
   While GCAM-Europe resolves individual countries, intra-country heterogeneity (e.g. regional differences
   within large Member States) is not explicitly represented.

   This may limit the model’s ability to capture sub-national policy effects or regional variation in
   resource availability and technology deployment.

e) **Temporal and technological resolution constraints**  
   As in the original GCAM framework, temporal dynamics are represented in discrete time steps and do not
   fully capture intra-annual variability.

   In addition, certain technologies and transition dynamics may be simplified due to computational
   constraints and data availability at the European level.

f) **Sectoral coupling and simplifications**  
   Although GCAM integrates energy, land, water, and economic systems, some cross-sectoral feedbacks remain
   simplified.

   For example, detailed representations of certain industrial processes or non-CO₂ greenhouse gas pathways
   may not fully capture all mitigation options available in European-specific contexts.

g) **Exogenous demand assumptions**  
   Final energy service demands are largely determined exogenously within GCAM.

   This implies that behavioural changes, structural economic shifts, and policy-induced demand reductions
   are not endogenously modelled but must be introduced through scenario assumptions.

   The MACRO module partially addresses this limitation, as it allows GDP to be determined endogenously.
   However, all scenarios use a fixed GDP path by default (see :ref:`macro-module`).

h) **Electricity technology costs without country detail**  
   The JRC costs used for European electricity technologies are EU-wide and do not capture cost differences
   between countries. After 2050, they follow the trend of the ATB data, which are not specific to Europe
   (see :ref:`Electricity technology costs <electricity-costs>`).

i) **Assumptions on new nuclear capacity**  
   The limited role of new nuclear reactors in Europe is an exogenous assumption, introduced through
   share-weights, and not a result of the model. The value used in the peak segment is provisional. These
   assumptions should be reviewed in studies focused on nuclear power.

j) **Heat pump consumption by income decile**  
   The distribution of heat pump consumption across deciles is estimated and not observed. The steepness of the
   default function is not calibrated, and the method can behave counterintuitively when consumption is highly
   concentrated in the top decile, as in Croatia. Distributional results for heat pumps should be tested with the
   alternative rules (see :ref:`Heat pump consumption by decile <heat-pump-shares>`).

k) **Biomass use in buildings**  
   Biomass in European buildings is represented as modern biomass, so it does not phase out as traditional biomass
   does in GCAM-core. As a result, CO emissions from this source in Europe remain at around 7 Tg in 2050, compared
   with about 3.5 Tg in GCAM-core 8.11.

l) **Differences with GCAM-core outside Europe**  
   GCAM-Europe includes a correction of traditional fuel demand that is not part of GCAM-core. In 2050, global
   emissions of CO, BC, OC, and NMVOC are between 7% and 14% higher than in GCAM-core 8.11, mainly due to Africa,
   Pakistan, and South Asia.

The works cited on this page are listed in :doc:`../references/references`.
