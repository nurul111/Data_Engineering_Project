# Data-Driven Project Report: Grocery Inventory Data Pipeline


**Course:** Data Driven Computing Architectures

**Group Name:** Online10


### Team Members & Contributions

**Group Member 01: Md Belayet Hossain (2402183)**


**Role:** Data Engineer (Infrastructure & ETL)


  **Contributions:** Created the repository structure and the Bronze and Silver layer ingestion pipelines (CSV and JSON), implemented the ETL transforms (regex, schema evolution) and automated the Data Contract testing scripts.



**Group Member 02: Nurul Amin (2402350)**


  **Role:** Data Scientist / Analyst (ML, Serving & Visualization)


  **Contributions:** Created the Gold layer business aggregations, built the two PySpark MLlib models (Demand Regressor and Stockout Classifier), designed the Flask REST API to share data, and built the pipeline telemetry logging and dashboard visualizations.


## AI Usage Declaration

As per the course rules, we announce the use of AI tools in this project as:

 **[Gemini]:** Used to discuss ideas about data pipeline architecture, and to help with finding bugs/syntax issues in PySpark and Flask code.

 **[Grammarly]:** Used to check grammar and spelling of this README

 **[Grok]:** Used to rate and check if something is missing.

 

## Table of Contents
1. [Project Overview](#1-project-overview)
2. [Implemented Tasks & Rubric Fulfillment](#2-implemented-tasks--rubric-fulfillment)
3. [Pipeline Architecture Flow](#3-pipeline-architecture-flow)
4. [Data Schemas](#4-data-schemas)
5. [Illustrative Examples & Proof of Work](#5-illustrative-examples--proof-of-work)
6. [Repository Structure & Navigation](#6-repository-structure--navigation)






## 1. Project Overview


Our solution consists of a production-grade data pipeline for managing, analysing and serving fresh grocery inventory data. The data architecture is based on the Medallion Architecture (Bronze, Silver, Gold layers) using Apache Spark (PySpark) and Delta Lake to manage data with ACID transactions.
We aim to ingest grocery inventory and review data, clean and enrich it through automated Extract-Transform-Load (ETL) processing, produce predictive analytics with Machine Learning and export the data products to our clients through a RESTful API.



🔗 **[View Main Pipeline Code Here](code/Final_Project.ipynb)**






## 2. Implemented Tasks & Rubric Fulfillment

We have completed all the tasks in the evaluation rubric. Here are the details of how the tasks were undertaken:


### Data Ingestion (30)
**Structured Data:** Batch ingestion of Grocery_Inventory_new_v1.csv using spark.read.csv().



**Unstructured Data:** Batch ingestion of semi-structured customer reviews (reviews_data.json) using Spark's multiline=true JSON ingestion.


**Real-time / Automated Batch:** Automated the ingestion by encapsulating the logic into atomic execution functions (ingest_bronze_layer) and used structured continuous read (spark.readStream) and checkpointing.



### Data Processing & Cleaning (15)
**ETL Implementation:** Preprocessed the Unit_Price column via dynamic removal of dollar ($) and comma using the regexp_replace function, and type casting to numeric.


**Deduplication & Type Validation:** Imposed data integrity with extreme duplication removal through aggressive duplicates removal using .dropDuplicates(["Product_ID"]).

**Advanced Metadata (Schema Evolution):** Set Delta Lake's .option("mergeSchema", "true") during the write process for the Silver layer to automatically evolve the schema.


### Architecture & Advanced Features (25)
**Medallion Architecture:** Rigorously separated the pipeline into /bronze_layer, /silver_layer and /gold_layer Delta tables.



**Data Lineage:** Applied enhanced metadata to Silver tables via ALTER TABLE ... SET TBLPROPERTIES.



**Performance Tuning:** Tuned querying performance on the Silver layer using OPTIMIZE ... ZORDER BY (Catagory).



**AI/ML Integration:** Set up an automated Spark MLlib pipeline with a RandomForestRegressor (Demand Forecasting) and a RandomForestClassifier (Stockout Risk).



### Visualization & Dashboard (10)
**Basic Visualization:** Created in-depth Seaborn/Matplotlib dashboards for Top 10 Sales, Warehouse Backorders and AI Stockout Risks.



**Pipeline Statistics:** Created a custom decorator to count the number of rows processed and time it takes for a pipeline to run.



### Data Sharing & Data Product (25)

**Data Contract & Automated Testing:** Implemented strict validation via `assert` statements to ensure zero null `Product_ID`s and no negative `Unit_Price`s. 

**[View Test Script](test/test_data_quality.py)**

**Data Product via API:** Deployed a background Flask server thread that serves the aggregated `product_performance` Gold table over HTTP.

**External Sharing:** Successfully tested external retrieval using a `urllib` client.

**[View API Example](example/api_client_example.py)**


### Logging (5)
**Structured Logging & Error Handling:** Utilized Python's standard `logging` module (`logging.basicConfig`), wrapping pipeline executions in robust `try...except` blocks.






## 3. Pipeline Architecture Flow


The data flows systematically through three distinct refinement layers:


1. **Bronze Layer (Raw):** Ingests raw CSV and JSON data "as-is" into Delta format to maintain an immutable history.
2. **Silver Layer (Cleaned & Enriched):** Applies ETL transformations, executes the Data Contract, and aggregates JSON reviews into the main inventory data. Saved with Z-Order optimization.
3. **Gold Layer (Business Value & ML):** Aggregates Silver data into specific business-level tables (`product_performance`, `supplier_performance`, `warehouse_health`) and appends ML predictions.






```mermaid
flowchart TD
   CSV["📄 Grocery_Inventory.csv\nStructured · 17 columns · 1,000 rows"]
   JSON["📄 reviews_data.json\nSemi-structured · multiline JSON"]


   CSV -->|"spark.read.csv(inferSchema=True)"| BRONZE
   JSON -->|"spark.read.json(multiline=true)"| BRONZE


   subgraph BRONZE["🟡 Bronze Layer — Raw Ingestion"]
       B1["ingest_bronze_layer()\nData stored as-is · Delta format · immutable history"]
   end


   BRONZE -->|"ETL transformations"| SILVER


   subgraph SILVER["🟢 Silver Layer — Clean & Enriched"]
       S1["regexp_replace() → strip '$' from Unit_Price\ncast() → Double, Integer types\ndropDuplicates('Product_ID')\njoin reviews → Avg_Customer_Rating\ntest_data_contract() · OPTIMIZE ZORDER BY Catagory"]
   end


   SILVER -->|"groupBy aggregations"| G1
   SILVER -->|"VectorAssembler + RandomForest ×2"| G2
   SILVER -->|"groupBy aggregations"| G3


   subgraph GOLD["🟣 Gold Layer — Curated Data Products"]
       G1["product_performance\nAvg price · total sales · category rating"]
       G2["ml_predictions\nPredicted demand · stockout risk score"]
       G3["warehouse_health\nStock totals · backorders · reorder alerts"]
   end


   G1 --> API
   G2 --> API
   G3 --> API


   subgraph API["🔵 Serving Layer"]
       API1["Flask REST API\nGET /api/v1/product_performance · port 5000\nExternal client tested via urllib"]
   end
```


## 4. Data Schemas


**1. Bronze Layer (Raw Input Mappings)**
*Inventory Data:* `Product_ID`, `Product_Name`, `Catagory`, `Supplier_Name`, `Warehouse_Location`, `Status`, `Stock_Quantity`, `Unit_Price`, `Sales_Volume`
*Review Data:* `Customer_ID`, `Product_ID`, `Rating`, `Review_Text`


**2. Silver Layer (Cleaned & Enriched)**
Corrected types: `Unit_Price` (Double), `Stock_Quantity` (Integer)
Appended fields: `Avg_Customer_Rating` (Double)


**3. Gold Layer (Curated Data Products)**
*`product_performance`*: `Product_Name` (String), `Catagory` (String), `Avg_Price` (Double), `Total_Sales` (Integer), `Category_Rating` (Double)
*`ml_predictions`*: `Product_Name` (String), `Catagory` (String), `Predicted_Demand` (Double), `Predicted_Stockout_Risk` (Double)






## 5. Illustrative Examples & Proof of Work


To verify the pipeline execution, we have provided screenshots and examples of the final outputs in the `example/` and `docs/` folders.


**[View Pipeline Operational Statistics](docs/Pipeline_Operational_Statistics.png):** Demonstrates our custom execution time and record tracking.


**[View Executive Dashboard](docs/Grocery_Inventory_Pipeline_executive.png):** Visualizations built from the Gold aggregated tables.


**[View AI ML Insights](docs/AI_Insights_Demand_Stockout_Risk.png):** Dual Random Forest model outputs mapping Predicted Demand vs. Stockout Risk.


**[View API Output Evidence](docs/Screenshot_API.png):** The successful JSON payload response captured by our external client simulator.






## 6. Repository Structure & Navigation


Please use the links below to navigate our submission:


* 📁 **[code/](code/)**: Contains the main pipeline execution scripts.
 * 📄 `Final_Project.ipynb` (Main PySpark Pipeline)
* 📁 **[data/](data/)**: Contains the sample datasets.
 * 📄 `Grocery_Inventory_new_v1.csv`
 * 📄 `reviews_data.json`
* 📁 **[docs/](docs/)**: Contains system architecture and visual outputs.
 * 🖼️ `Pipeline_Operational_Statistics.png`
 * 🖼️ `Grocery_Inventory_Pipeline_executive.jpg`
 * 🖼️ `AI_Insights_Demand_Stockout_Risk.jpg`
* 📁 **[example/](example/)**: Contains examples of the pipeline working and external connection tests.
 * 📄 `api_client_example.py`
 * 🖼️ `Screenshot_API.png`
* 📁 **[test/](test/)**: Contains data validation logic.
