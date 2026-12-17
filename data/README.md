# Data provenance

## DFO Global Flood Records

- Provider: DFO - Flood Observatory. Global Flood Records, v0.9.0, Zenodo, 2026. https://doi.org/10.5281/zenodo.19288171
- Source: https://zenodo.org/records/19288171/files/Global_Flood_Records.gpkg?download=1
- Input file: `Global_Flood_Records.gpkg`, MD5 `96d8ae15108b4314c8238954fd90f2cc`, SHA-256 `8a85b7971b0165dc6a04333fd337c8dab3d63b6edaf8e4675e8a30eafe99bfca`.
- Local source: existing user-provided copy, verified 17 December 2026 against the MD5 published on the Zenodo record. Original download date unknown.
- Zenodo metadata lists CC BY 4.0 and CC0 1.0; consult the source LICENSE.txt for the scope of each. This derivative attributes the creator and indicates changes (filtering and plotting). Other source content remains under its own terms.
- Layer: `combined_floods`, EPSG:4326. Analysis filters country containing `Australia`, records year of `BeginDate`, and selects `ReportNumber` 5494. The processed CSV omits geometry; maps are plotted from the original. The input is not stored in git, but download code and checksum are included.
- 152 selected records. Catalogue event polygons denote broad event areas, not actual household inundation. Counts are influenced by selection and reporting, and do not establish changes in flood incidence.
