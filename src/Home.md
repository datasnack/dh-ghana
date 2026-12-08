# Welcome to Demo Data Hub for Ghana!

<!-- Integration of Grey Info Box design "alert-primary" -->
<div class="alert alert-primary" role="alert">
<b>DISCLAIMER:</b> This  <b>Demo Data Hub</b>, developed by the <a href="https://datasnack.org">Data Snack initiative</a> at the <b>Bernhard Nocht Institute for Tropical Medicine</b>, offers a glimpse into our open-source data collaboration framework. Features like data downloads and API access are included for demonstration purposes only. The software framework is under active development. For more details, visit <a href="https://github.com/datasnack/datahub">https://github.com/datasnack/datahub</a>.
</div>


<!-- Integration of Country Map -->
<img style="max-width: 170px; min-width: 90px; width: 18%; height: auto; margin: 1rem 0 1rem 2rem;" src="{% file 'images/pixelated-geojson-gha.svg' %}" width="299" height="281" alt="" class="float-end">

<br>

## Crunching Digital Resources to Strengthen Global Health Research and Action

The world's health challenges are growing more complex, shaped by shifting demographics, societies, ecosystems, and climate. Infectious diseases, in particular, don't emerge in isolation; they unfold within tangled socio-ecological systems. Understanding them takes evidence from many disciplines and actors working together. But too often that evidence is scattered, locked in inaccessible silos, formats, and repositories.

That's why **DATA SNACK** - a Data Science initiative at BNITM - aims to break down the silos between data and domains to drive innovation — through digital tools, open-source solutions, and collaborative intelligence.

<a href="{% url "app:about_page" "data-snack" %}" class="btn btn-primary btn-sm">About DATA SNACK</a>
<a href="https://datasnack.org/" class="btn btn-outline-primary btn-sm" target="_blank">About Our Work {% icon "link-external" %}</a>

<br>

## Give me a spin, I'm your Data Hub in action!

The **Data Hub** turns that aim into a working tool: an open-source software framework for spatiotemporal data curation, harmonization, and collaboration — modular in design, deployable on-premise, and extensible to support a range of data products and analytical features. It integrates diverse data layers across domains, enabling teams to share, manage, and connect heterogeneous data, delivering the consistency and reproducibility that collaborative research and action depend on.

<!--html-->
<div class="row g-4 align-items-stretch">
  <div class="col-md-6">
    <div class="p-4 rounded h-100" style="border: 1px solid #dee2e6;">
<!--/html-->

### 🇬🇭 Data Hub Ghana

The **Data Hub Ghana** is your space to get to know the framework and a wide range of data, covering the whole country down to individual locations. A growing set of integrated data tools shows what such a data foundation makes possible for your team’s work.

It currently covers {% dl_count %} Data Layers with records up to 2026. Coverage varies by Data Layer, reflecting each source dataset's characteristics.

<a href="{% url "app:about_page" "how-to-data-hub" %}" class="btn btn-primary btn-sm">How to Data Hub</a>
<a href="{% url "datalayers:datalayer_index" %}" class="btn btn-outline-primary btn-sm">Data Layers</a>
<a href="{% url "app:about_page" "terms-of-use" %}" class="btn btn-outline-primary btn-sm">Terms of Use</a>

<!--html-->
    </div>
  </div>
  <div class="col-md-6">
    <div class="p-4 rounded h-100" style="border: 1px solid #dee2e6;">
<!--/html-->

### From Data to Action

Every location has a profile: who lives there, what the climate and environment are like, how accessible health care is. The **Data Hub** brings these layers together and links them to space and time. That context is what turns an observation into meaningful information.

Explore it for a single location, compare Data Layers freely, or see it applied in our research on epidemic intelligence and risk assessment at subnational level:

<a href="{% url "app:tools_picker" %}" class="btn btn-outline-primary btn-sm">Location picker</a>
<a href="{% url "app:tools_explore" %}" class="btn btn-outline-primary btn-sm">Data explorer</a>

<!--html-->
    </div>
  </div>
</div>
<!--/html-->

<br>
<br>

### Contribution & Acknowledgement

We thank our collaborating partners for supporting the development of the Data Hub, especially the German-Costa Rican Center for Climate Adaptation and Infectious Diseases and the SMART II project at BNITM, the Institute of Virology/Center for Global Health at Charité University Medicine Berlin, and the FRED project team at the University Medical Center Hamburg-Eppendorf.

<div class="d-flex justify-content-evenly align-items-center flex-wrap my-4">
  <img src="{% file 'images/Data_Snack.svg' %}" width="200" height="41" alt="Data Snack">
  <img src="{% file 'images/BNITM.svg' %}" width="200" height="41" alt="BNITM">
  <img src="{% file 'images/JHS_Hauptlogo_violett_RGB.svg' %}" width="200" height="41" alt="JHS">
  <img src="{% file 'images/BMFTR_logo_en.svg' %}" height="150" alt="BMFTR">
</div>


<!-- Integration of Grey Info Box design "alert-secondary" -->
<div class="alert alert-secondary">
<b>USAGE TRACKING: </b> We use self-hosted <a href="https://umami.is/">Umami Analytics</a> to monitor and improve our website's performance. Umami is an open-source, privacy-focused tool that tracks basic usage metrics anonymously, without collecting any personally identifiable information (PII) or using cookies. All data is aggregated to help us understand site traffic and user interactions while respecting your privacy.
</div>

<br>
