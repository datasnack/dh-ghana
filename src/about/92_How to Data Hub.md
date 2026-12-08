---
title: How to Data Hub
---

# How to Data Hub

<br>

The **Data Hub** is an open-source software framework for spatiotemporal data curation, harmonization, and collaboration — modular in design, deployable on-premise, and extensible to support a range of data products and analytical features. It is tailored to the needs of Global Health research teams and integrates diverse data layers across domains. Data availability, resolution, and timeliness reflect the respective original sources.

The **{{ datahub_name }}** covers data from the region of **Ghana** up to 2026, encompassing multiple categories including demographic, socioeconomic, environmental, meteorological, health, and infrastructure data. **Ghana** was chosen as a demo region due to its long-standing partnership with the Bernhard Nocht Institute for Tropical Medicine (BNITM), which maintains the Kumasi Centre for Collaborative Research in Tropical Medicine (KCCR) in Kumasi, Ghana.

<a href="#navigation" class="btn btn-outline-primary btn-sm">{% icon "browser" size=16 %} Navigation</a>
<a href="#tools" class="btn btn-outline-primary btn-sm">{% icon "tools" size=16 %} Tools</a>
<a href="#shapes" class="btn btn-outline-primary btn-sm">{% icon "location" size=16 %} Shapes</a>
<a href="#data-layers" class="btn btn-outline-primary btn-sm">{% icon "stack" size=16 %} Data Layers</a>
<a href="#docs" class="btn btn-outline-primary btn-sm">{% icon "pencil" size=16 %} Docs</a>
<a href="#about" class="btn btn-outline-primary btn-sm">{% icon "book" size=16 %} About</a>

<br>

<div style="margin-left: 30px;">

<!-- Integration of Navigation Icon derived from external source -->
<a id="navigation"></a>
#### {% icon "browser" size=24 %} Navigation
--------------------------------
The Data Hub offers a range of interactions and useful links related to the Data Hub project:

The **sidebar** provides an overview of all features available in the Data Hub - including ***Tools***, integrated ***Shapes*** and ***Data Layers***, and ***Documentation*** (if applicable). Hover over a section and click it to navigate there.

The **top bar** is split into a left and right section
{% icon "arrow-left" size=16 %} On the left, you'll find the Home Button for a quick jump back to the Data Hub landing page, and a search bar
{% icon "arrow-right" size=16 %} On the right, icons link to key areas and configuration settings connected to the Data Hub:

- {% icon "cloud" size=16 %} associated project repository (if applicable)

- {% icon "issue-opened" size=16 %} development and issue management (if applicable)

- {% icon "git-branch" size=16 %} Data Hub code repository

- {% icon "globe" size=16 %} language selection
currently inactive, however, you can translate the Data Hub's content into any language using your browser's built-in translation tool, as the Data Hub is built to be machine-readable wherever possible

- {% icon "person" size=16 %} account section, with access to
*Settings* — to change your password or generate API tokens, which are required for API-based data extraction into external software environments
*Administration* — available to advanced users, this section allows you to manage Data Hub content editorially (e.g., data layer categories, metadata), manage user permissions and roles, and define the visibility and accessibility of Data Layers.

<br>

<!-- Integration of Tool Icon derived from external source -->
<a id="tools"></a>
#### {% icon "tools" size=24 %} Tools
--------------------------------
The **Tools** section hosts extensions built on the core Data Hub framework - ranging from enhanced data layer interactions to analytical algorithms and data products such as dashboards or interactive maps. Tools can also be combined to form more complex data pipelines. New tools are continuously developed and shared as open-source extensions, where relevant to the community or projects.

Tools of relevance to the **{{ datahub_name }}** include:

<div style="margin-left: 20px;">

[Location picker]({% url "app:tools_picker" %})
Retrieves the most recent Data Layer information available for a specified location and time
— useful, for example, to enrich event-based surveillance or early warning signals with local context

[Data explorer]({% url "app:tools_explore" %})
Visualizes and compares Data Layers across space and time through interactive maps and time-series plots
— useful, for example, to identify spatial patterns or temporal trends, or to explore relationships between variables

</div>




<br>

<!-- Integration of Shapes Icon derived from external source -->
<a id="shapes"></a>
#### {% icon "location" size=24 %} Shapes
--------------------------------
[Ghana {% icon "link-external" %}](https://en.wikipedia.org/wiki/Ghana) is a West African country bordered by Burkina Faso to the north, Togo to the east, and Côte d'Ivoire to the west, with a southern coastline along the Gulf of Guinea. The landscape transitions from coastal plains in the south through forested highlands in the center to savanna regions in the north. Population is concentrated in the southern half, particularly around the capital Accra and the inland commercial center of Kumasi.

The country is organized into administrative units, ranging from terrestrial plains to regions, districts and councils.
The **{{ datahub_name }}** currently holds shapes from the following types:

<ul>
{% for type in nav_shape_types %}
<li><a href="{{ type.get_absolute_url }}">{{ type.name }}</a> ({{ type.shapes.all.count }})</li>
{% endfor %}
</ul>

You can find an overview of all available geographic units in the [Shapes]({% url "shapes:shape_detail_all" %}) section. From there, you can examine individual shapes in detail and extract them either via REST-like API or as downloadable geodata files (GeoPackage, GeoJSON, CSV (WKT)) for further analysis. In-depth documentation is provided under [Shapes details]({% url "app:docs_page" "shapes-details" %}).

<br>

<!-- Integration of Stack Icon derived from external source -->
<a id="data-layers"></a>
#### {% icon "stack" size=24 %} Data Layers
--------------------------------
Data Layers are compiled from both user-contributed and open data sources, with some layers derived from the same source. To access Data Layers, you can
- browse the full catalog via [Data Layers]({% url "datalayers:datalayer_index" %}) overview
- use the **shape types** or [Location Picker]({% url "app:tools_picker" %}) to discover all available Data Layers for a specific geographic area of interest.

Each Data Layer can be explored in-depth through a summary panel, see example [Forest land cover]({% url "datalayers:datalayer_detail" "copernicus_forest" %}). The panel features interactive map previews and temporal visualization that reveal spatial patterns and trends over time. It further includes detailed metadata, allowing you to examine data coverage, quality indicators, and key statistical attributes before proceeding with analysis. Data can be accessed via Rest-like API or as downloadable files.

<br>

<!-- Integration of Docs Icon derived from external source -->
<a id="docs"></a>
#### {% icon "pencil" size=24 %} Docs
--------------------------------
The documentation section provides project-relevant reference material and auxiliary documentation, such as
- **Project** details (e.g., ESIDA, SMART II)
- **Methodology** description (e.g., ESIDA Risk Index algorithm)
- **Analyses** outputs (e.g., R outputs)
- **Shapefile details**
- and useful **Guidelines** (e.g., how to prepare data for Data Hub integration)

The project team can maintain these sections as Markdown or HTML files in the Data Hub repository.

<br>

<!-- Integration of Data Hub Icon derived from external source -->
<a id="about"></a>
#### {% icon "book" size=24 %} About
--------------------------------
The **About** section gives you quick access to everything you need to work with the Data Hub as a collaborative framework:
- an introduction to the [Data Snack]({% url "app:about_page" "data-snack" %}) initiative
- a **How to Data Hub** tutorial
- the [Terms of Use]({% url "app:about_page" "terms-of-use" %}) for the Data Hub and its integrated data
- and the **Technical Documentation** of the open-source software framework

<br>

</div>

<br>


### Found our work useful?

When using data provided through the **Data Hub**, please refer to the applicable [Terms of Use]({% url "app:about_page" "terms-of-use" %}) and license statement for each dataset, as these may vary by source.

If you used the **Data Hub** for data processing, metadata integration, or visualization in your work, please cite it as a contributing service:

<div style="margin-left: 30px;">
<!--html-->
<div class="row g-4 align-items-center">
  <div class="col-md-8">
<!--/html-->
{% include "app/citation.html" %}
<!--html-->
  </div>
  <div class="col-md-4 text-center">
<!--/html-->
<img style="height: 240px; width: auto;" src="{% file 'images/pxl_gha_birdie.png' %}" alt="Pixel art of a Tawny eagle">
<p style="font-size: 0.85em; margin-top: 6px;">I'm <a href="https://www.gbif.org/taxon/FZLX"><em>Aquila rapax</em></a>, the national bird of Ghana.</p>
<!--html-->
  </div>
</div>
<!--/html-->
</div>

<br>
<br>

<!-- Integration of Grey Info Box design "alert-secondary" -->
<div class="alert alert-secondary">

**Disclaimer**: The {{ datahub_name }} offers a glimpse into our open-source data collaboration framework, developed by the [Data Snack initiative](https://datasnack.org) at the Bernhard Nocht Institute for Tropical Medicine. Integrated tools and features are included for research purposes only — this does not constitute an official monitoring or surveillance system, and no claim is made regarding the accuracy of any derived outputs. The framework is under active development; for details, visit [github.com/datasnack/datahub](https://github.com/datasnack/datahub).

**Usage Metrics**: We use self-hosted [Umami Analytics](https://umami.is/) (an open-source, privacy-focused tool) to track basic usage metrics anonymously, without PII or cookies. Monitoring traffic patterns also
helps us detect unexpected access to the platform.

</div>
