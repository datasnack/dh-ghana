# Prepare Data

To prepare new data inputs for the Data Hub, please follow this guideline. All data requires both spatial and temporal information to enable harmonization within the Data Hub engine.

<br>

#### 1. Spatial classification:

Spatial information can be provided as GPS coordinates, geometries (e.g. POLYGON, POINT), or as a reference to one of the available shapes — either via the **shape `key` value** (the P-code of the administrative unit from the country’s COD-AB dataset), or via the **shape name**. Note that shape names are not unique and can vary in spelling, so matching requires the full combination of Region and District name (ADM1 name and ADM2 name). Using the `key` is therefore strongly recommended.

The following `key` values are used for Ghana:

<div style="margin-left: 30px;">

| Level     | Key          | Example |
| --------- | ------------ | ------- |
| Country   | `adm0_pcode` | `GH`    |
| Region    | `adm1_pcode` | `GH07`    |
| District  | `adm2_pcode` | `GH0701`  |

</div>

<br>

#### 2. Temporal classification:

Temporal information can be provided at different resolutions, i.e., year, month, calendar week, or date. The appropriate resolution depends on the nature of the original data and the intended use case. All temporal values should follow [ISO 8601 {% icon "link-external" %}](https://en.wikipedia.org/wiki/ISO_8601) format to ensure consistent harmonization within the Data Hub.

<div style="margin-left: 30px;">

| Level                                    | Format       | Example    |
| ---------------------------------------- | ------------ | ---------- |
| Year                                     | `yyyy`       | 2025       |
| Month                                    | `yyyy-mm`    | 2025-01    |
| Calendar Week (ISO, first day is Monday) | `yyyy-Www`   | 2025-W10   |
| Date                                     | `yyyy-mm-dd` | 2025-01-02 |

</div>

<br>

#### 3. File type

CSV and Excel are the preferred file formats for data ingestion. If your data originates from a domain-specific source, other established file formats may be accepted — please consult the project team in that case.

When preparing a file, ensure it includes spatial and temporal columns as well as a referenced target column providing data values to be transferred into a Data Layer. Preferred column names are:

<div style="margin-left: 30px;">

| Column       | Preferred name                              |
| ------------ | ------------------------------------------- |
| Spatial      | `dh_spatial`                                |
| Temporal     | `dh_temporal`                               |
| Data         | `value` (or another clear, documented name) |

</div>

Raw data should be kept intact — do not remove columns even if they are not currently required!
Where a file contains multiple data columns intended for separate Data Layers, please document this clearly in the data dictionary (see below).

<br>

#### 4. Data Dictionary

Each dataset submitted to the Data Hub must be accompanied by a data dictionary. The dictionary documents the structure and content of the dataset to be transferred into a Data Layer and provides the minimum metadata needed to correctly integrate, and interpret the data. The data dictionary should be prepared as an Excel file with two sheets:

<div style="margin-left: 30px;">

##### Dictionary sheet:

| Field               | Input |
| ------------------- | ----- |
| Column name         | Exact column name as it appears in the dataset |
| Description         | What the column contains |
| Data type           | integer / float / boolean / string / date / ... |
| Unit                | Unit of measurement (where applicable) |
| Missing values      | How missing values are represented (e.g. empty, NA, -999) |
| Spatial resolution  | Resolution of the original data (e.g. district, province, geopoints) |
| Temporal resolution | Resolution of the original data (e.g. annually, monthly, daily, cross-sectional, continuous) |
| Notes               | Any additional remarks |

##### Metadata sheet:

| Field                       | Input |
| --------------------------- | ----- |
| Title                       | Proposed name of Data Layer |
| Reference Data Value column | Column name of the data values to be transferred into the Data Layer (only required if multiple columns are to be transferred as separate Data Layers) |
| Creator                     | Person or organisation responsible for the data |
| Contact                     | Email (voluntary) |
| Date                        | Date the dataset was created or last updated (`yyyy-mm-dd`) |
| Version                     | Version identifier of the dataset, where applicable (e.g. v1.0) |
| Data origin                 | Primary data / Secondary data |
| Description                 | What the Data Layer represents |
| Caveats                     | Known limitations, assumptions, or data quality issues (where applicable) |
| Target data columns         | List colum names to be integrated into the Data Hub |
| Source name                 | Original data source |
| Source ID                   | Source link, e.g., DOI, ISBN, URL (where applicable) |
| Source license              | Source license (where applicable) |

</div>

<br>
<br>

#### 5. Data Sharing

Both files should be shared together in a dedicated project SharePoint folder.

To ensure dataset and dictionary can be unambiguously linked, both files should follow a shared naming convention based on the dataset key and dataset version. The dictionary version identifier must always match the version of the dataset it describes — when a dataset is updated, the accompanying dictionary must be updated and versioned accordingly.

<div style="margin-left: 30px;">

| File       | Naming convention          |
| ---------- | -------------------------- |
| Dataset    | [key]_dataset_v1.0.csv     |
|            | [key]_dataset_v1.0.xlsx    |
| Dictionary | [key]_dictionary_v1.0.xlsx |

</div>

<br>
