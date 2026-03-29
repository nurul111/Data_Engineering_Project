# Data-Driven Project Report: Grocery Inventory Data Pipeline


**Course:** Data Driven Computing Architectures

**Group Name:** Online10


### Team Members & Contributions
**Group Member 01: Md Belayet Hossain**


**Role:** Data Engineer (Infrastructure & ETL)


  **Contributions:** Set up the repository structure, implemented the Bronze and Silver layer ingestion pipelines (handling both CSV and JSON data), developed the ETL transformations (regex cleaning, schema evolution), and wrote the automated Data Contract testing scripts.


**Group Member 02: Nurul Amin**


  **Role:** Data Scientist / Analyst (ML, Serving & Visualization)


  **Contributions:** Developed the Gold layer business aggregations, implemented the dual PySpark MLlib models (Demand Regressor and Stockout Classifier), built the Flask REST API for data sharing, and created the pipeline telemetry logging and dashboard visualizations.


## AI Usage Declaration

In accordance with course guidelines, we declare the following use of AI-based tools in this project:

 **[Gemini]:** Used for sparring regarding data pipeline architecture ideas and for assistance in identifying bugs/syntax errors within the PySpark and Flask code.
 
 **[Grammarly]:** Used to review and improve the language, grammar, and clarity of this README file.
 
 **[Grok]:** Used to get final review (Rate) and check anything is missing or not.
 

## Table of Contents
1. [Project Overview](#1-project-overview)
2. [Implemented Tasks & Rubric Fulfillment](#2-implemented-tasks--rubric-fulfillment)
3. [Pipeline Architecture Flow](#3-pipeline-architecture-flow)
4. [Data Schemas](#4-data-schemas)
5. [Illustrative Examples & Proof of Work](#5-illustrative-examples--proof-of-work)
6. [Repository Structure & Navigation](#6-repository-structure--navigation)






## 1. Project Overview


This project implements an end-to-end, production-grade data pipeline to manage, analyze, and serve grocery inventory data. The solution is built upon the **Medallion Architecture** (Bronze, Silver, Gold layers) utilizing **Apache Spark (PySpark)** and **Delta Lake** for robust, ACID-compliant data management.


Our primary objective is to ingest raw inventory and review data, clean and enrich it through an automated ETL process, generate forward-looking intelligence using Machine Learning, and serve the final data products to external clients via a RESTful API.


🔗 **[View Main Pipeline Code Here](code/Final_Project.ipynb)**

