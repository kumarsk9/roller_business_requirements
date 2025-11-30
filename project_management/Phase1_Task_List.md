# Phase 1: GCP Data Warehouse Platform - Detailed Task List

**Project**: GCP Data Warehouse Platform Build - Phase 1
**Duration**: November 3, 2025 - December 19, 2025 (32 business days)
**Last Updated**: November 3, 2025
**Note**: All dates are business days only, excluding weekends and US holidays (Veterans Day 11/11, Thanksgiving 11/27-28)

---

## Task List Overview

- **Total Tasks**: 95+
- **Total Estimated Effort**: ~560 hours (26 person-weeks)
- **Critical Path Tasks**: Marked with ⚡

### Task Status Legend
- 🟢 **Completed**: Task finished and validated
- 🟡 **In Progress**: Currently being worked on
- 🔴 **Blocked**: Waiting on dependency or external factor
- ⚪ **Not Started**: Scheduled but not yet begun

### Team Roles
- **Kumar**: Solutions Architect & Delivery Lead
- **Sridhar**: Lead GCP Cloud Developer (technical leadership, infrastructure, orchestration, CI/CD)
- **Shivani**: GCP Cloud Developer (data engineering, BigQuery, reports to Sridhar)
- **Mayank**: dbt Developer (data modeling, transformations)
- **Prashant**: BI Developer (Looker dashboards, visualization, reporting)

---

## WEEK 1: Planning & Design (Nov 3-7, 2025)
**Business Days**: 5 days (Mon-Fri)

### M01: Planning and Readiness & Design

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T001 | Project kickoff meeting - review objectives, timeline, and team roles | Kumar | 2h | None | 🟡 | Nov 3 | Nov 3 | |
| T002 | Review Phase 1 requirements and success criteria with team | Kumar | 2h | T001 | 🟡 | Nov 3 | Nov 3 | |
| T003 | Analyze Salesforce data model - identify MQL, pipeline, and sales volume tables/fields | Kumar, Mayank | 8h | T002 | ⚪ | Nov 4 | Nov 5 | |
| T004 | Design BigQuery schema architecture (landing, staging, analytics layers) | Kumar, Shivani | 8h | T003 | ⚪ | Nov 5 | Nov 6 | |
| T005 | Design dbt project structure and naming conventions | Kumar, Mayank | 4h | T004 | ⚪ | Nov 6 | Nov 6 | |
| T006 | Design logical data model - identify dimensions and facts (star schema) | Kumar, Mayank | 8h | T003 | ⚪ | Nov 6 | Nov 7 | |
| T007 | Define technical standards (coding, documentation, Git workflow) | Kumar | 4h | T001 | ⚪ | Nov 4 | Nov 5 | |
| T008 | Create risk register and mitigation plans | Kumar | 4h | T002 | ⚪ | Nov 5 | Nov 6 | |
| T009 | Setup team communication channels (Slack channels, shared docs) | Kumar | 2h | T001 | ⚪ | Nov 3 | Nov 3 | |
| T010 | Request GCP project creation and necessary approvals | Kumar | 4h | T001 | ⚪ | Nov 3 | Nov 4 | External dependency |
| T011 | Request Salesforce API access and credentials | Kumar | 2h | T001 | ⚪ | Nov 3 | Nov 4 | External dependency |
| T012 | Document architecture diagrams (data flow, infrastructure) | Kumar, Sridhar (lead) | 6h | T004 | ⚪ | Nov 7 | Nov 8 | Sridhar leads infrastructure diagram |
| T013 | Finalize and baseline Phase1_Project_Plan.md | Kumar | 2h | T001-T012 | ⚪ | Nov 8 | Nov 9 | |
| T014 | Conduct architecture review session with team | Kumar, Sridhar | 2h | T012, T013 | ⚪ | Nov 9 | Nov 9 | |

**Week 1 Total**: ~58 hours across team

---

## WEEK 2: Foundation - Core Infrastructure (Nov 10, 12-14, 2025)
**Business Days**: 4 days (Mon, Wed-Fri; Nov 11 Veterans Day holiday)

### M02: Core Data Ingestion (Planning)

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T015 | Document Salesforce data extraction requirements (tables, fields, frequency) | Kumar, Sridhar | 4h | T003 | ⚪ | Nov 10 | Nov 10 | |
| T016 | Define data ingestion SLAs and error handling approach | Kumar | 3h | T015 | ⚪ | Nov 10 | Nov 11 | |

### M03: Core GCP Infrastructure Setup ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T017 ⚡ | Setup local development environments (Terraform, gcloud CLI, Git) | Sridhar (lead), All | 4h | T010 | ⚪ | Nov 10 | Nov 10 | Sridhar coordinates setup |
| T018 ⚡ | Initialize Terraform project structure and modules | Sridhar | 6h | T017 | ⚪ | Nov 10 | Nov 11 | Sridhar owns IaC architecture |
| T019 ⚡ | Configure Terraform backend (GCS bucket for state file with locking) | Sridhar | 3h | T018 | ⚪ | Nov 11 | Nov 11 | |
| T020 ⚡ | Create GCP projects via Terraform (dev, staging, prod) | Sridhar | 6h | T019 | ⚪ | Nov 11 | Nov 12 | |
| T021 ⚡ | Enable required GCP APIs (BigQuery, Cloud Storage, IAM, Composer, etc.) | Sridhar | 4h | T020 | ⚪ | Nov 12 | Nov 12 | |
| T022 ⚡ | Setup service accounts with least privilege IAM roles | Sridhar (lead), Shivani | 6h | T021 | ⚪ | Nov 12 | Nov 13 | Sridhar designs IAM, Shivani implements |
| T023 ⚡ | Configure Cloud KMS encryption keys for data at rest | Sridhar | 4h | T020 | ⚪ | Nov 12 | Nov 13 | |
| T024 ⚡ | Create Cloud Storage buckets (landing zone, logs, Terraform state) | Shivani | 4h | T021 | ⚪ | Nov 13 | Nov 13 | Under Sridhar's review |
| T025 ⚡ | Create BigQuery datasets (raw, staging, analytics) with encryption | Shivani | 4h | T021 | ⚪ | Nov 13 | Nov 13 | Under Sridhar's review |
| T026 ⚡ | Setup VPC network and subnet configuration | Sridhar | 6h | T020 | ⚪ | Nov 13 | Nov 14 | Critical infrastructure |
| T027 | Configure VPC Service Controls for data perimeter security | Sridhar | 6h | T026 | ⚪ | Nov 14 | Nov 14 | Security design by Sridhar |
| T028 ⚡ | Setup Secret Manager and store Salesforce credentials | Shivani | 3h | T021, T011 | ⚪ | Nov 14 | Nov 14 | Under Sridhar's review |
| T029 | Configure Cloud Audit Logs for all projects | Shivani | 3h | T020 | ⚪ | Nov 14 | Nov 15 | |
| T030 | Setup Cloud Monitoring workspace and basic dashboards | Shivani | 4h | T020 | ⚪ | Nov 15 | Nov 15 | |
| T031 | Configure budget alerts and cost controls | Sridhar | 2h | T020 | ⚪ | Nov 15 | Nov 15 | |
| T032 | Document infrastructure setup and access procedures | Sridhar (lead), Shivani | 4h | T017-T031 | ⚪ | Nov 15 | Nov 16 | Sridhar reviews all docs |
| T033 | Validate all infrastructure components deployed successfully | Kumar, Sridhar (lead), Shivani | 3h | T017-T031 | ⚪ | Nov 16 | Nov 16 | Sridhar leads validation |

**Week 2 Total**: ~76 hours across team

---

## WEEK 3: Integration Layer (Nov 17-21, 2025)
**Business Days**: 5 days (Mon-Fri)

### M04: Google Cloud Composer Setup & GitHub Setup ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T034 ⚡ | Create GitHub organization/repository structure (infra, dbt, airflow) | Sridhar | 3h | T017 | ⚪ | Nov 17 | Nov 17 | Sridhar owns repo structure |
| T035 ⚡ | Setup GitHub branching strategy (main, dev, feature branches) | Sridhar | 2h | T034 | ⚪ | Nov 17 | Nov 17 | |
| T036 ⚡ | Configure branch protection rules and code review requirements | Sridhar | 2h | T035 | ⚪ | Nov 17 | Nov 17 | Sridhar as code reviewer |
| T037 ⚡ | Provision Cloud Composer environment (Airflow) via Terraform | Sridhar | 8h | T020, T026 | ⚪ | Nov 17 | Nov 18 | Critical orchestration setup |
| T038 ⚡ | Configure Cloud Composer service account permissions | Sridhar | 3h | T037, T022 | ⚪ | Nov 18 | Nov 18 | |
| T039 | Install required Airflow providers and Python packages | Sridhar | 4h | T037 | ⚪ | Nov 18 | Nov 19 | |
| T040 | Test Cloud Composer connectivity to BigQuery and GCS | Sridhar (lead), Shivani | 3h | T039 | ⚪ | Nov 19 | Nov 19 | Sridhar leads testing |
| T041 | Document GitHub workflow and Airflow deployment process | Sridhar | 3h | T034-T040 | ⚪ | Nov 19 | Nov 20 | |

### M05: Setup CDC Logic for Load into Staging (Error & Retry) ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T042 | Configure Workato connection to Salesforce | Sridhar | 4h | T011, T028 | ⚪ | Nov 17 | Nov 18 | External tool |
| T043 | Configure Workato connection to GCS bucket | Sridhar | 3h | T024, T042 | ⚪ | Nov 18 | Nov 18 | |
| T044 ⚡ | Design CDC (Change Data Capture) strategy for Salesforce objects | Kumar, Sridhar (lead) | 4h | T015 | ⚪ | Nov 17 | Nov 18 | Sridhar leads CDC design |
| T045 ⚡ | Implement Workato recipe for Salesforce to GCS ingestion (daily snapshot) | Sridhar | 8h | T043, T044 | ⚪ | Nov 18 | Nov 19 | |
| T046 ⚡ | Create BigQuery staging tables with schema detection and metadata columns | Shivani | 6h | T025, T044 | ⚪ | Nov 18 | Nov 19 | Under Sridhar's review |
| T047 ⚡ | Implement error handling and retry logic in Workato recipes | Sridhar | 6h | T045 | ⚪ | Nov 19 | Nov 20 | Complex logic by Sridhar |
| T048 ⚡ | Setup Dead Letter Queue (DLQ) in GCS for failed records | Shivani | 4h | T024, T047 | ⚪ | Nov 20 | Nov 20 | Under Sridhar's review |
| T049 | Create BigQuery stored procedures for loading staging tables from GCS | Shivani | 6h | T046 | ⚪ | Nov 20 | Nov 21 | Code review by Sridhar |
| T050 | Implement idempotency and deduplication logic in staging layer | Shivani | 6h | T049 | ⚪ | Nov 21 | Nov 21 | Code review by Sridhar |
| T051 | Test end-to-end ingestion with sample Salesforce data | Sridhar (lead), Shivani | 4h | T045-T050 | ⚪ | Nov 21 | Nov 22 | Sridhar validates testing |

### M06: Implement Connectivity BigQuery, GitHub, dbt & Looker ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T052 ⚡ | Initialize dbt project in GitHub repository | Mayank | 4h | T034 | ⚪ | Nov 17 | Nov 18 | |
| T053 ⚡ | Configure dbt profiles.yml for BigQuery connection (dev, staging, prod) | Mayank | 3h | T052, T025 | ⚪ | Nov 18 | Nov 18 | |
| T054 ⚡ | Test dbt connection to BigQuery datasets | Mayank | 2h | T053 | ⚪ | Nov 18 | Nov 19 | |
| T055 ⚡ | Setup dbt project structure (staging, intermediate, marts folders) | Mayank | 3h | T054 | ⚪ | Nov 19 | Nov 19 | |
| T056 | Configure dbt packages and dependencies (dbt_utils, audit helpers) | Mayank | 2h | T055 | ⚪ | Nov 19 | Nov 19 | |
| T057 | Request Looker workspace and service account | Kumar | 2h | T001 | ⚪ | Nov 17 | Nov 18 | External dependency |
| T058 | Setup Looker connection to BigQuery (analytics dataset) | Prashant, Shivani | 3h | T057, T025 | ⚪ | Nov 20 | Nov 20 | Prashant leads Looker setup |
| T059 | Test Looker connectivity and create basic explore | Prashant | 3h | T058 | ⚪ | Nov 20 | Nov 21 | |
| T060 | Configure Looker Git integration with GitHub repository | Prashant | 3h | T034, T058 | ⚪ | Nov 21 | Nov 21 | |
| T061 | Document connectivity setup and troubleshooting guide | Mayank, Prashant | 3h | T052-T060 | ⚪ | Nov 22 | Nov 22 | |
| T062 | End-to-end connectivity validation (Salesforce → Looker) | Kumar, Sridhar (lead), All | 3h | T051, T054, T059 | ⚪ | Nov 22 | Nov 23 | Sridhar leads technical validation |

**Week 3 Total**: ~103 hours across team

---

## WEEK 4: Data Governance & Modeling (Nov 24-26, 2025)
**Business Days**: 3 days (Mon-Wed; Thanksgiving Thu-Fri Nov 27-28)

### M07: Dataplex Setup & Configuration

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T063 | Create Dataplex lake for data governance | Sridhar | 4h | T020 | ⚪ | Nov 24 | Nov 25 | Sridhar owns governance setup |
| T064 | Create Dataplex zones (raw, staging, analytics) | Sridhar | 4h | T063 | ⚪ | Nov 25 | Nov 26 | |
| T065 | Attach BigQuery datasets and GCS buckets to Dataplex zones | Sridhar (lead), Shivani | 4h | T064, T024, T025 | ⚪ | Nov 26 | Nov 26 | Sridhar leads, Shivani executes |
| T066 | Configure Dataplex data quality scans and rules | Shivani | 6h | T065 | ⚪ | Nov 26 | Nov 27 | Under Sridhar's review |
| T067 | Setup Data Catalog and tag templates for metadata | Shivani | 4h | T063 | ⚪ | Nov 27 | Nov 28 | Under Sridhar's review |
| T068 | Tag BigQuery tables and columns with business metadata | Shivani | 4h | T067 | ⚪ | Nov 28 | Nov 29 | |
| T069 | Configure data lineage tracking in Dataplex | Sridhar | 3h | T065 | ⚪ | Nov 29 | Nov 29 | |
| T070 | Document Dataplex configuration and data governance procedures | Sridhar (lead), Shivani | 3h | T063-T069 | ⚪ | Nov 29 | Nov 30 | Sridhar reviews docs |

### M08: Logical Data Modelling

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T071 | Define dimension tables (Date, Account, Product, Geography) | Kumar, Mayank | 6h | T006 | ⚪ | Nov 24 | Nov 25 | |
| T072 | Define fact tables (MQL, Pipeline, Sales Volume) | Kumar, Mayank | 6h | T006, T071 | ⚪ | Nov 25 | Nov 26 | |
| T073 | Document logical data model with entity relationships (ERD) | Mayank | 4h | T071, T072 | ⚪ | Nov 26 | Nov 27 | |
| T074 | Define business metrics and KPIs (MQL trends, pipeline velocity, sales conversion) | Kumar, Mayank | 6h | T072 | ⚪ | Nov 27 | Nov 28 | |
| T075 | Create data dictionary with field definitions and business rules | Mayank | 4h | T073, T074 | ⚪ | Nov 28 | Nov 29 | |
| T076 | Review logical model with stakeholders | Kumar | 2h | T073, T075 | ⚪ | Nov 29 | Nov 30 | External dependency |

**Week 4 Total**: ~60 hours (reduced due to holiday)

---

## WEEK 5: Physical Modeling & Transformation Start (Dec 1-5, 2025)
**Business Days**: 5 days (Mon-Fri)

### M09: Physical Data Modelling ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T077 ⚡ | Design physical BigQuery schema with partitioning and clustering strategy | Shivani, Mayank | 6h | T073 | ⚪ | Dec 1 | Dec 1 | |
| T078 ⚡ | Create DDL scripts for dimension tables in BigQuery | Mayank | 6h | T077 | ⚪ | Dec 1 | Dec 2 | |
| T079 ⚡ | Create DDL scripts for fact tables in BigQuery | Mayank | 6h | T077 | ⚪ | Dec 2 | Dec 2 | |
| T080 ⚡ | Implement slowly changing dimension (SCD) strategy for dimensional tables | Mayank | 6h | T078 | ⚪ | Dec 2 | Dec 3 | |
| T081 | Define table constraints, indexes, and optimization settings | Shivani | 4h | T078, T079 | ⚪ | Dec 3 | Dec 3 | |
| T082 | Create materialized views for frequently queried aggregations | Shivani | 4h | T079 | ⚪ | Dec 3 | Dec 4 | |
| T083 | Document physical data model with partitioning and performance notes | Mayank | 3h | T077-T082 | ⚪ | Dec 4 | Dec 4 | |

### M10: BI Development & Unit Testing (Iterative) - dbt (START) ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T084 ⚡ | Create dbt sources for Salesforce staging tables | Mayank | 4h | T046, T055 | ⚪ | Dec 1 | Dec 1 | |
| T085 ⚡ | Implement dbt staging models (raw to staging transformations) | Mayank | 8h | T084 | ⚪ | Dec 1 | Dec 2 | |
| T086 ⚡ | Create dbt tests for staging models (schema tests, uniqueness, not null) | Mayank | 4h | T085 | ⚪ | Dec 2 | Dec 3 | |
| T087 ⚡ | Implement dbt intermediate models for data cleansing and standardization | Mayank | 8h | T085 | ⚪ | Dec 3 | Dec 4 | |
| T088 ⚡ | Create dimension tables in dbt (dim_date, dim_account) | Mayank | 8h | T078, T087 | ⚪ | Dec 4 | Dec 5 | |
| T089 ⚡ | Create fact table for MQL (fact_mql) with trending logic | Mayank | 8h | T079, T088 | ⚪ | Dec 5 | Dec 6 | |
| T090 | Create fact tables for pipeline and sales volumes (fact_pipeline, fact_sales) | Mayank | 8h | T079, T088 | ⚪ | Dec 6 | Dec 7 | |
| T091 | Implement dbt tests for all dimensional and fact tables | Mayank | 6h | T088-T090 | ⚪ | Dec 7 | Dec 7 | |

**Week 5 Total**: ~81 hours

---

## WEEK 6: Transformation & Automation (Dec 8-12, 2025)
**Business Days**: 5 days (Mon-Fri)

### M10: BI Development & Unit Testing (Iterative) - dbt (CONTINUE) ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T092 ⚡ | Create dbt mart models for business reporting (mart_mql_trends, mart_pipeline_analysis) | Mayank | 8h | T089, T090 | ⚪ | Dec 8 | Dec 9 | |
| T093 | Implement incremental models for performance optimization | Mayank | 6h | T092 | ⚪ | Dec 9 | Dec 10 | |
| T094 | Add dbt documentation (descriptions, column definitions) | Mayank | 4h | T092 | ⚪ | Dec 10 | Dec 10 | |
| T095 | Generate dbt docs site and publish | Mayank | 2h | T094 | ⚪ | Dec 10 | Dec 10 | |
| T096 | Perform dbt data quality validation and reconciliation with source | Mayank, Shivani | 6h | T092 | ⚪ | Dec 10 | Dec 11 | |

### M11: GitHub Action - CI/CD Pipeline ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T097 ⚡ | Create GitHub Actions workflow for Terraform (plan/apply) | Sridhar | 6h | T034 | ⚪ | Dec 8 | Dec 9 | Sridhar owns CI/CD architecture |
| T098 ⚡ | Create GitHub Actions workflow for dbt (test/run/docs) | Sridhar (lead), Mayank | 6h | T052 | ⚪ | Dec 9 | Dec 9 | Sridhar designs pipeline, Mayank provides dbt expertise |
| T099 | Implement automated dbt tests in CI pipeline (on PR) | Sridhar | 4h | T098 | ⚪ | Dec 9 | Dec 10 | |
| T100 | Setup deployment workflows for dev/staging/prod environments | Sridhar | 6h | T097, T098 | ⚪ | Dec 10 | Dec 10 | |
| T101 | Configure secrets and environment variables in GitHub | Sridhar | 3h | T100 | ⚪ | Dec 10 | Dec 11 | |
| T102 | Implement automated testing and validation gates | Sridhar | 4h | T099 | ⚪ | Dec 11 | Dec 11 | |
| T103 | Test CI/CD pipeline end-to-end (code commit → deployment) | Sridhar (lead), Mayank, Shivani | 4h | T097-T102 | ⚪ | Dec 11 | Dec 12 | Sridhar validates entire pipeline |
| T104 | Document CI/CD process and deployment procedures | Sridhar | 3h | T097-T103 | ⚪ | Dec 12 | Dec 12 | |

### M12: Semantic Layer Setup

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T105 | Define semantic layer metrics and calculations | Kumar, Mayank, Prashant | 4h | T074, T092 | ⚪ | Dec 8 | Dec 9 | Collaborative session |
| T106 | Create dbt metrics for key KPIs (MQL count, pipeline velocity, conversion rates) | Mayank | 6h | T105 | ⚪ | Dec 9 | Dec 10 | |
| T107 | Configure Looker LookML models for semantic layer | Prashant | 6h | T092, T105 | ⚪ | Dec 10 | Dec 11 | Prashant owns LookML |
| T108 | Create Looker explores for MQL, Pipeline, Sales Volume | Prashant | 6h | T107 | ⚪ | Dec 11 | Dec 11 | |
| T109 | Implement Looker derived tables and PDTs for aggregations | Prashant | 4h | T108 | ⚪ | Dec 11 | Dec 12 | |
| T110 | Document semantic layer and metric definitions | Mayank, Prashant | 3h | T105-T109 | ⚪ | Dec 12 | Dec 12 | |

### M13: Data Quality & Check (Notification Setup) & DLQ

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T111 | Define data quality rules and thresholds (freshness, completeness, accuracy) | Kumar, Shivani | 4h | T066 | ⚪ | Dec 8 | Dec 9 | |
| T112 | Implement dbt data quality tests (custom tests, great_expectations) | Mayank | 6h | T111 | ⚪ | Dec 9 | Dec 10 | |
| T113 | Create SQL-based data quality checks in BigQuery | Shivani | 6h | T111 | ⚪ | Dec 10 | Dec 10 | |
| T114 | Setup Cloud Monitoring alerts for data quality failures | Shivani | 4h | T113 | ⚪ | Dec 10 | Dec 11 | |
| T115 | Configure email/Slack notifications for data quality issues | Shivani | 3h | T114 | ⚪ | Dec 11 | Dec 11 | |
| T116 | Implement DLQ monitoring and alerting for failed ingestion records | Sridhar | 4h | T048 | ⚪ | Dec 11 | Dec 12 | |
| T117 | Create data quality dashboard in Cloud Monitoring | Shivani | 4h | T114 | ⚪ | Dec 12 | Dec 12 | |
| T118 | Test data quality checks with sample data issues | Mayank, Shivani | 4h | T112-T117 | ⚪ | Dec 12 | Dec 13 | |
| T119 | Document data quality framework and response procedures | Shivani | 3h | T111-T118 | ⚪ | Dec 13 | Dec 13 | |

### M16: Build Airflow Jobs/Configure and Run DAG via Cloud Composer ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T120 ⚡ | Design Airflow DAG structure and task dependencies | Sridhar | 4h | T040 | ⚪ | Dec 8 | Dec 8 | Sridhar owns orchestration architecture |
| T121 ⚡ | Create Airflow DAG for daily Salesforce ingestion (trigger Workato, monitor) | Sridhar | 8h | T120, T045 | ⚪ | Dec 8 | Dec 9 | |
| T122 ⚡ | Create Airflow DAG for dbt transformations (dbt run, dbt test) | Sridhar (lead), Mayank | 6h | T120, T092 | ⚪ | Dec 9 | Dec 10 | Sridhar builds DAG, Mayank provides dbt logic |
| T123 | Create Airflow DAG for data quality checks and notifications | Sridhar | 6h | T120, T113 | ⚪ | Dec 10 | Dec 11 | |
| T124 | Implement error handling and retry logic in DAGs | Sridhar | 4h | T121-T123 | ⚪ | Dec 11 | Dec 11 | Complex error handling by Sridhar |
| T125 | Setup Airflow alerting for DAG failures | Sridhar | 3h | T121-T124 | ⚪ | Dec 11 | Dec 12 | |
| T126 | Configure DAG schedules (daily at specified times) | Sridhar | 2h | T121-T123 | ⚪ | Dec 12 | Dec 12 | |
| T127 ⚡ | Test all Airflow DAGs end-to-end in dev environment | Sridhar (lead), All | 6h | T121-T126 | ⚪ | Dec 12 | Dec 13 | Sridhar leads orchestration testing |
| T128 | Create Airflow monitoring dashboard in Cloud Composer UI | Sridhar | 3h | T127 | ⚪ | Dec 13 | Dec 13 | |
| T129 | Document Airflow DAGs and operational procedures | Sridhar | 4h | T120-T128 | ⚪ | Dec 13 | Dec 14 | |

**Week 6 Total**: ~155 hours (intensive week)

---

## WEEK 7: UAT & Go-Live (Dec 15-19, 2025)
**Business Days**: 5 days (Mon-Fri)

### M14: UAT - Migration (All Environments) ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T130 ⚡ | Deploy all infrastructure to staging/UAT environment via Terraform | Sridhar | 6h | T097, T100 | ⚪ | Dec 15 | Dec 15 | |
| T131 ⚡ | Deploy dbt models to UAT environment via CI/CD | Mayank | 4h | T098, T130 | ⚪ | Dec 15 | Dec 15 | |
| T132 | Deploy Airflow DAGs to UAT Cloud Composer | Sridhar | 4h | T127, T130 | ⚪ | Dec 15 | Dec 15 | |
| T133 | Configure Workato to ingest data into UAT environment | Sridhar | 3h | T130 | ⚪ | Dec 15 | Dec 16 | |
| T134 | Run end-to-end pipeline in UAT (Salesforce → Looker) | All | 4h | T131-T133 | ⚪ | Dec 16 | Dec 16 | |
| T135 | Validate data accuracy and completeness in UAT | Mayank, Shivani | 6h | T134 | ⚪ | Dec 16 | Dec 16 | |
| T136 | Fix any issues identified during UAT deployment | All | 8h | T134, T135 | ⚪ | Dec 16 | Dec 17 | Buffer for issues |

### M15: UAT Validation & Training

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T137 | Create UAT test scenarios and test cases | Kumar | 4h | T134 | ⚪ | Dec 15 | Dec 15 | |
| T138 | Create Looker dashboards for MQL trends | Prashant | 6h | T108, T130 | ⚪ | Dec 15 | Dec 16 | Primary BI deliverable |
| T139 | Create Looker dashboards for pipeline analysis | Prashant | 6h | T108, T130 | ⚪ | Dec 16 | Dec 16 | Primary BI deliverable |
| T140 | Create Looker dashboards for sales volume (Stage 1 & 2) | Prashant | 6h | T108, T130 | ⚪ | Dec 16 | Dec 17 | Primary BI deliverable |
| T141 | Conduct UAT testing with stakeholders | Kumar, All | 8h | T134-T140 | ⚪ | Dec 17 | Dec 17 | External dependency |
| T142 | Gather UAT feedback and log issues | Kumar | 3h | T141 | ⚪ | Dec 17 | Dec 17 | |
| T143 | Fix critical UAT issues and retest | All | 8h | T142 | ⚪ | Dec 17 | Dec 18 | |
| T144 | Conduct user training session (Looker navigation, dashboards) | Kumar, Prashant | 4h | T138-T140 | ⚪ | Dec 18 | Dec 18 | Prashant leads Looker training |
| T145 | Obtain UAT sign-off from stakeholders | Kumar | 2h | T141-T143 | ⚪ | Dec 18 | Dec 18 | External dependency |

### M17: Production Go-Live (Phase 1) ⚡

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T146 | Prepare production deployment checklist | Kumar | 2h | T145 | ⚪ | Dec 18 | Dec 18 | |
| T147 | Review and approve production deployment plan | Kumar | 2h | T146 | ⚪ | Dec 18 | Dec 18 | |
| T148 ⚡ | Deploy infrastructure to production via Terraform | Sridhar | 4h | T147 | ⚪ | Dec 18 | Dec 18 | |
| T149 ⚡ | Deploy dbt models to production via CI/CD | Mayank | 3h | T147 | ⚪ | Dec 18 | Dec 18 | |
| T150 ⚡ | Deploy Airflow DAGs to production Cloud Composer | Sridhar | 3h | T147 | ⚪ | Dec 18 | Dec 18 | |
| T151 | Configure Workato for production Salesforce ingestion | Sridhar | 3h | T148 | ⚪ | Dec 18 | Dec 19 | |
| T152 | Publish Looker dashboards to production workspace | Prashant | 3h | T148 | ⚪ | Dec 19 | Dec 19 | Prashant publishes dashboards |
| T153 ⚡ | Run first production data pipeline (Salesforce → Looker) | All | 4h | T148-T152 | ⚪ | Dec 19 | Dec 19 | |
| T154 | Validate production data and dashboards | All | 4h | T153 | ⚪ | Dec 19 | Dec 19 | |
| T155 | Monitor production systems for first 24 hours (hypercare) | All | 8h | T153 | ⚪ | Dec 19 | Dec 19 | Ongoing |

### M18: Change Management

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T156 | Create production runbook and operational procedures | Kumar, Sridhar | 6h | T129, T146 | ⚪ | Dec 18 | Dec 19 | |
| T157 | Document rollback procedures and disaster recovery plan | Sridhar | 4h | T147 | ⚪ | Dec 18 | Dec 18 | |
| T158 | Create user guide for Looker dashboards | Prashant | 4h | T138-T140 | ⚪ | Dec 18 | Dec 19 | Prashant creates end-user docs |
| T159 | Update all technical documentation with production details | All | 6h | T153 | ⚪ | Dec 19 | Dec 19 | |

### M19: Post Go-Live Support

| Task ID | Task Description | Owner | Effort | Dependencies | Status | Start Date | Due Date | Notes |
|---------|------------------|-------|--------|--------------|--------|------------|----------|-------|
| T160 | Setup on-call rotation and support procedures | Kumar | 2h | T153 | ⚪ | Dec 19 | Dec 19 | |
| T161 | Monitor production pipelines and dashboards daily | All | Ongoing | T153 | ⚪ | Dec 19 | Ongoing | |
| T162 | Conduct project retrospective with team | Kumar | 2h | T154 | ⚪ | Dec 19 | Dec 19 | |
| T163 | Prepare final project report and lessons learned | Kumar | 4h | T162 | ⚪ | Dec 19 | Dec 19 | |
| T164 | Handoff to support team with documentation | Kumar, All | 3h | T153-T159 | ⚪ | Dec 19 | Dec 19 | |

**Week 7 Total**: ~150 hours (all hands on deck)

---

## Summary Statistics

### Total Tasks by Week
- Week 1 (5 business days): 14 tasks (58 hours)
- Week 2 (4 business days): 19 tasks (76 hours)
- Week 3 (5 business days): 29 tasks (103 hours)
- Week 4 (3 business days): 14 tasks (60 hours - Thanksgiving week)
- Week 5 (5 business days): 15 tasks (81 hours)
- Week 6 (5 business days): 38 tasks (155 hours)
- Week 7 (5 business days): 35 tasks (150 hours)

**Total**: 164 tasks, ~683 hours estimated over 32 business days

### Tasks by Owner
- **Kumar**: ~25 tasks (architecture, planning, coordination) - 120 hours
- **Sridhar**: ~50 tasks (infrastructure, Airflow, CI/CD, technical leadership) - 220 hours
- **Shivani**: ~35 tasks (BigQuery, data engineering, data quality) - 155 hours
- **Mayank**: ~40 tasks (dbt, data modeling, transformations) - 180 hours
- **Prashant**: ~15 tasks (Looker, dashboards, BI, training) - 65 hours
- **All Team**: ~4 tasks (collaborative validation and go-live)

### Critical Path Tasks (⚡)
Total critical path tasks: 31
These tasks directly impact the project timeline and must be completed on schedule.

---

## Task Management Guidelines

### Daily Status Updates
Each team member should update task status daily in Slack:
```
Daily Status - [Date] - [Name]

✅ COMPLETED TASKS: T042, T043
📋 IN PROGRESS: T044 (50% complete)
🚧 BLOCKERS: Waiting for Salesforce credentials (T011)
```

### Status Update Rules
1. Update task status as soon as it changes (don't batch updates)
2. Log actual effort vs. estimated effort for future planning
3. Immediately flag blockers to Kumar
4. Move tasks to "Blocked" status when dependencies are not met

### Weekly Reviews
Every Friday, Kumar will:
- Review all task statuses
- Identify at-risk tasks
- Adjust timeline if needed
- Update client milestone tracker

---

## Notes and Conventions

### Task ID Format
- T001-T999: Unique task identifier
- ⚡ symbol: Critical path task

### Effort Estimates
- Estimates are for execution time only (not including meetings, overhead)
- Based on experienced developer working without distractions
- Include buffer for code review and testing

### Dependencies
- "None": No dependencies
- "T001": Depends on task T001
- "T001, T002": Depends on multiple tasks
- External dependency: Requires action from external party

### Status Tracking
- Track actual start and completion dates
- Log deviations from plan
- Document reasons for delays

---

**Document Version**: 1.0
**Last Updated**: November 3, 2025
**Next Review**: Weekly (every Friday)
