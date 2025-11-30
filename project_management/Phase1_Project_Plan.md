# Phase 1: GCP Data Warehouse Platform - Project Plan

## Executive Summary

**Project Name**: GCP Data Warehouse Platform Build - Phase 1
**Project Duration**: November 3, 2025 - December 19, 2025 (7 weeks, 32 business days)
**Project Manager/Architect**: Kumar Kothapalli
**Status**: In Progress
**Note**: Schedule excludes weekends and US holidays (Veterans Day 11/11, Thanksgiving 11/27-28)

### Objectives
Build foundational GCP data platform with Salesforce as the initial data source, enabling:
- Automated daily snapshots of MQL, pipelines, and sales volumes
- Trending and analytics capabilities
- Secure, governed, and scalable data infrastructure
- CI/CD automation for rapid iterations

### Key Deliverables
1. Fully operational GCP data platform infrastructure
2. Salesforce data ingestion pipeline (Workato → GCS → BigQuery)
3. dbt transformations for data modeling
4. Looker dashboards for MQL, pipeline trends, and sales volumes
5. Security, governance, and CI/CD frameworks

### Team Composition
- **Kumar Kothapalli**: Solutions Architect & Delivery Lead
- **Sridhar**: Lead GCP Cloud Developer (Infrastructure, Data Engineering, Technical Leadership)
- **Shivani**: GCP Cloud Developer (Infrastructure, Data Engineering)
- **Mayank**: dbt Developer (Data Modeling, Transformations)
- **Prashant**: BI Developer (Looker Dashboards, Visualization, Reporting)

---

## Scope & Requirements

### In Scope
✅ GCP infrastructure setup (projects, IAM, networking, service accounts)
✅ Data ingestion from Salesforce using Workato
✅ BigQuery data warehouse with staging and analytics layers
✅ dbt for data transformations and modeling
✅ Looker for visualization (MQL, pipelines, sales volumes)
✅ Dataplex for data governance and cataloging
✅ Security framework (IAM, KMS, VPC Service Controls, Audit Logs)
✅ CI/CD pipelines using GitHub Actions
✅ Cloud Composer for orchestration
✅ Terraform for infrastructure as code
✅ Data quality checks and DLQ (Dead Letter Queue)
✅ UAT environment and validation
✅ Production deployment

### Out of Scope
❌ Additional data sources beyond Salesforce
❌ Advanced ML/AI models
❌ Real-time streaming (Phase 1 is batch-based daily snapshots)
❌ Cost optimization (focus on functionality first)
❌ Extensive historical data migration (only recent snapshots)

### Success Criteria
1. All infrastructure provisioned via Terraform and version-controlled
2. Daily Salesforce data successfully landing in BigQuery
3. dbt models producing accurate dimensional and fact tables
4. Looker dashboards showing MQL trends, pipeline metrics, and sales volumes
5. Data quality checks in place with notifications
6. CI/CD pipeline executing successfully
7. UAT completed and signed off by stakeholders
8. Production go-live by December 19, 2025

---

## Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Data Ingestion** | Workato | Salesforce to GCS connector |
| **Storage** | Google Cloud Storage (GCS) | Raw data lake (landing zone) |
| **Data Warehouse** | BigQuery | Staging and analytics layers |
| **Transformations** | dbt (Data Build Tool) | Data modeling and business logic |
| **Visualization** | Looker | Dashboards and reports |
| **Orchestration** | Cloud Composer (Airflow) | Workflow scheduling and DAG management |
| **Governance** | Dataplex + Data Catalog | Data discovery, lineage, and metadata |
| **Security** | Cloud IAM, KMS, VPC SC | Access control, encryption, perimeter security |
| **Monitoring** | Cloud Monitoring, Audit Logs | Performance tracking and audit trails |
| **IaC** | Terraform | Infrastructure provisioning |
| **Version Control** | GitHub | Code repository |
| **CI/CD** | GitHub Actions | Automated testing and deployment |
| **Secrets** | Secret Manager | Credential management |

---

## GCP Architecture Overview

### Data Flow
```
Salesforce (Source)
    ↓
Workato (Ingestion)
    ↓
Cloud Storage (Landing Zone - Raw Data)
    ↓
BigQuery Staging (Raw tables with CDC logic)
    ↓
dbt Transformations (Data modeling)
    ↓
BigQuery Analytics (Dimensional & Fact tables)
    ↓
Looker (Visualization & Reporting)
```

### Environment Strategy
- **Development**: For active development and testing
- **Staging/UAT**: For user acceptance testing
- **Production**: Live environment for business users

### GCP Services Configuration
- **Project Structure**: Separate GCP projects for dev, staging, prod
- **BigQuery**: Datasets for raw, staging, analytics layers
- **Cloud Storage**: Buckets for raw data, logs, Terraform state
- **Cloud Composer**: Airflow environment for orchestration
- **Dataplex**: Data zones for governance and cataloging
- **IAM**: Least privilege access with service accounts
- **VPC Service Controls**: Perimeter security for data protection

---

## Work Breakdown Structure

### Phase A: Planning & Design (Week 1: Nov 3-7)
**Duration**: 5 business days (Mon-Fri)
**Owner**: Kumar (Lead), All team members

**Milestones**:
- M01: Planning and Readiness & Design (Nov 3-7)

**Key Activities**:
- Finalize technical architecture
- Review Salesforce data model (MQL, pipelines, sales volumes)
- Design BigQuery schema (staging + analytics)
- Define dbt project structure
- Establish naming conventions and standards
- Risk assessment and mitigation planning
- Team onboarding and access provisioning

---

### Phase B: Foundation - Core Infrastructure (Week 2: Nov 10, 12-14)
**Duration**: 4 business days (Mon, Wed-Fri; Nov 11 Veterans Day holiday)
**Owners**: Kumar, Sridhar, Shivani

**Milestones**:
- M02: Core Data Ingestion (planning) (Nov 10-14)
- M03: Core GCP Infrastructure Setup (Nov 10-14)

**Key Activities**:
- Terraform setup for infrastructure as code
- GCP project creation (dev, staging, prod)
- IAM roles and service accounts setup
- BigQuery datasets and tables creation
- Cloud Storage buckets setup
- VPC and networking configuration
- Secret Manager setup for credentials
- Cloud KMS for encryption keys

---

### Phase C: Integration Layer (Week 3: Nov 17-21)
**Duration**: 5 business days (Mon-Fri)
**Owners**: Sridhar, Shivani, Kumar, Prashant

**Milestones**:
- M04: Google Cloud Composer setup & GitHub setup (Nov 17-19)
- M05: Setup CDC logic for Load into Staging (Error & Retry) (Nov 17-21)
- M06: Implement Connectivity BigQuery, GitHub, dbt & Looker (Nov 17-21)

**Key Activities**:
- Cloud Composer environment setup
- GitHub repository structure and branching strategy
- Workato connector configuration for Salesforce
- CDC (Change Data Capture) logic implementation
- Error handling and retry mechanisms
- DLQ (Dead Letter Queue) setup
- Connectivity testing between all components
- dbt project initialization
- Looker workspace setup (Prashant)

**Note**: Thanksgiving week follows (Nov 24-26: 3 business days only)

---

### Phase D: Data Governance & Modeling (Week 4-5: Nov 24-26, Dec 1-5)
**Duration**: 8 business days (Week 4: 3 days Mon-Wed; Week 5: 5 days Mon-Fri)
**Owners**: Kumar, Mayank, Sridhar

**Note**: Week 4 has only 3 business days (Nov 24-26) due to Thanksgiving holiday (Thu-Fri)

**Milestones**:
- M07: Dataplex setup & Configuration (Nov 24-26)
- M08: Logical Data Modelling (Nov 24-26)
- M09: Physical Data Modelling (Dec 1-3)

**Key Activities**:
- Week 4 (Nov 24-26): Dataplex zones and assets configuration, Data Catalog metadata setup, Logical data model design (star schema)
- Week 5 (Dec 1-5): Physical data model implementation in BigQuery, Define dimensions (Date, Product, Account, etc.), Define facts (MQL, Pipeline, Sales Volume), Document data lineage, Create data dictionary

---

### Phase E: Transformation & Visualization (Week 5-6: Dec 1-12)
**Duration**: 10 business days (Week 5: 5 days Mon-Fri; Week 6: 5 days Mon-Fri)
**Owners**: Mayank, Prashant, Shivani, Kumar

**Milestones**:
- M10: BI Development & Unit Testing (Iterative) - dbt (Dec 1-12)
- M12: Semantic Layer Setup (Dec 8-11)
- M13: Data Quality & Check (Notification Setup) & DLQ (Dec 8-12)

**Key Activities**:
- Week 5 (Dec 1-5): dbt models development (staging, intermediate, marts), Data transformations for MQL trending, Pipeline metrics calculations, Sales volume aggregations
- Week 6 (Dec 8-12): dbt tests, Semantic layer configuration (Mayank + Prashant), Data quality rules implementation, Alerting and notification setup, Unit testing all dbt models

---

### Phase F: Automation & CI/CD (Week 6: Dec 8-12)
**Duration**: 5 business days (Mon-Fri)
**Owners**: Sridhar, Kumar

**Milestones**:
- M11: GitHub Action - CI/CD Pipeline (Dec 8-11)
- M16: Build Airflow Jobs/Configure and Run DAG via Cloud Composer (Dec 8-12)

**Key Activities**:
- GitHub Actions workflows for dbt and Terraform
- CI/CD for Terraform deployments
- Automated testing pipeline
- Cloud Composer DAGs development (Sridhar)
- Schedule daily Salesforce ingestion jobs
- dbt orchestration via Airflow
- Data quality job scheduling
- End-to-end pipeline testing

---

### Phase G: UAT & Go-Live (Week 7: Dec 15-19)
**Duration**: 5 business days (Mon-Fri)
**Owners**: All team members, Kumar (Lead)

**Milestones**:
- M14: UAT - Migration (All Environments) (Dec 15-17)
- M15: UAT Validation & Training (Dec 15-17)
- M17: Production Go-Live (Phase 1) (Dec 18-19)
- M18: Change Management (Dec 18-19)
- M19: Post Go-Live Support (Dec 19)

**Key Activities**:
- Mon-Wed (Dec 15-17): Deploy to staging/UAT environment, User acceptance testing execution, Stakeholder training sessions (Prashant for Looker), Bug fixes and adjustments
- Thu-Fri (Dec 18-19): Production deployment (Sridhar leads), Go-live checklist validation, Hypercare support, Change management documentation, Handoff to support team

---

## Detailed Timeline with Milestones

| Week | Business Days | Dates | Milestones | Owner(s) | Status |
|------|---------------|-------|------------|----------|--------|
| 1 | 5 days | Nov 3-7 (Mon-Fri) | M01: Planning and Readiness & Design | Kumar, All | In Progress |
| 2 | 4 days | Nov 10, 12-14 (Mon, Wed-Fri)<br>*Nov 11 Veterans Day* | M02: Core Data Ingestion<br>M03: Core GCP Infrastructure Setup | Sridhar (Lead), Shivani | Not Started |
| 3 | 5 days | Nov 17-21 (Mon-Fri) | M04: Cloud Composer & GitHub<br>M05: CDC Logic & Staging<br>M06: Connectivity (BQ, dbt, Looker) | Sridhar (Lead), Shivani, Prashant | Not Started |
| 4 | 3 days | Nov 24-26 (Mon-Wed)<br>*Nov 27-28 Thanksgiving* | M07: Dataplex Configuration<br>M08: Logical Data Modelling | Sridhar (Lead), Mayank | Not Started |
| 5 | 5 days | Dec 1-5 (Mon-Fri) | M09: Physical Data Modelling<br>M10: dbt Development (Start) | Mayank, Shivani | Not Started |
| 6 | 5 days | Dec 8-12 (Mon-Fri) | M10: dbt Development (Continue)<br>M11: CI/CD Pipeline<br>M12: Semantic Layer<br>M13: Data Quality<br>M16: Airflow DAGs | Sridhar (Lead), Mayank, Prashant | Not Started |
| 7 | 5 days | Dec 15-19 (Mon-Fri) | M14: UAT Migration<br>M15: UAT Validation<br>M17: Production Go-Live<br>M18: Change Management<br>M19: Post Go-Live Support | All Team | Not Started |

**Total Business Days**: 32 days (excluding 4 weekend days per week + 3 holiday days)

---

## Resource Allocation

### Kumar Kothapalli (Architect & Delivery Lead)
- **Allocation**: 100% (40 hours/week)
- **Primary Responsibilities**:
  - Overall architecture and technical leadership
  - Design reviews and approvals
  - Risk management and escalation
  - Client communication and stakeholder management
  - Week 1: Architecture finalization, team onboarding
  - Week 2: Infrastructure design oversight
  - Week 3: Integration architecture and CDC design
  - Week 4-5: Data modeling review and governance setup
  - Week 6: CI/CD and orchestration review
  - Week 7: UAT coordination and go-live leadership

### Sridhar (Lead GCP Cloud Developer)
- **Allocation**: 100% (40 hours/week)
- **Primary Responsibilities**:
  - Technical leadership for cloud development team
  - GCP infrastructure architecture and implementation
  - Terraform development and deployment (lead)
  - Cloud Composer and Airflow development (lead)
  - CI/CD pipeline design and setup
  - Code reviews and technical guidance for Shivani
  - Complex integration problem-solving
  - Week 1: Environment setup, team technical planning
  - Week 2: Lead infrastructure provisioning (Terraform, GCP projects, IAM, networking)
  - Week 3: Lead Cloud Composer setup, Workato integration architecture, GitHub workflows
  - Week 4: Lead Dataplex configuration, governance framework
  - Week 5-6: Lead Airflow DAGs development, CI/CD pipelines, orchestration architecture
  - Week 7: Lead production deployment and go-live technical coordination

### Shivani (GCP Cloud Developer)
- **Allocation**: 100% (40 hours/week)
- **Primary Responsibilities**:
  - GCP data engineering (under Sridhar's technical leadership)
  - BigQuery setup and optimization
  - Data ingestion pipeline implementation
  - Security and monitoring setup
  - Data quality checks implementation
  - Week 1: Environment setup and access
  - Week 2: BigQuery datasets/tables, Cloud Storage buckets (support Sridhar on infrastructure)
  - Week 3: CDC logic implementation, error handling, connectivity testing, Looker initial setup
  - Week 4: Data Catalog metadata, data governance support
  - Week 5-6: Data quality checks, BigQuery optimization, support Prashant on Looker connectivity
  - Week 7: UAT support, production validation, monitoring

### Mayank (dbt Developer)
- **Allocation**: 100% (40 hours/week)
- **Primary Responsibilities**:
  - dbt project development
  - Data modeling (logical and physical)
  - Transformations and business logic
  - dbt testing and documentation
  - Collaboration with Prashant on semantic layer
  - Week 1: dbt training and setup
  - Week 2: dbt project structure
  - Week 3: Source configuration and connectivity
  - Week 4-5: Data modeling, dimensional design
  - Week 5-6: dbt models development, testing, semantic layer (work with Prashant)
  - Week 7: UAT support and production deployment

### Prashant (BI Developer)
- **Allocation**: 100% (40 hours/week)
- **Primary Responsibilities**:
  - Looker development and dashboard creation
  - Visualization design and best practices
  - LookML model development
  - Semantic layer configuration
  - Report building and user training
  - Collaboration with Mayank on data models
  - Week 1: Looker training and environment access
  - Week 2: Looker workspace familiarization
  - Week 3: Looker connectivity setup, initial explores
  - Week 4-5: Dashboard design and prototyping
  - Week 5-6: Full dashboard development (MQL trends, pipeline analysis, sales volumes), semantic layer with Mayank
  - Week 7: UAT dashboards, user training, production deployment

### Capacity Considerations
- **Total Business Days**: 32 days (Nov 3 - Dec 19)
- **Total Team Capacity**: 5 FTEs × 32 business days = 160 person-days (32 person-weeks)
- **Holidays Impact**:
  - Veterans Day (Nov 11): -5 person-days
  - Thanksgiving (Nov 27-28): -10 person-days
  - **Total Holiday Impact**: -15 person-days
- **Effective Capacity**: 145 person-days (~29 person-weeks)
- **PTO/Time-off**: Team to communicate planned PTO by Nov 10

### Team Structure
- **Reporting Structure**:
  - Shivani reports to Sridhar for technical guidance and code reviews
  - Prashant works independently on Looker but coordinates with Mayank on data models
- **Decision Making**:
  - Strategic/Architecture: Kumar
  - Cloud Infrastructure/Engineering: Sridhar (lead), with Kumar oversight
  - Data Modeling: Mayank (lead), with Kumar oversight
  - BI/Visualization: Prashant (lead), with Kumar oversight
- **Collaboration Model**:
  - Sridhar provides technical leadership and mentoring to Shivani on GCP best practices, code quality, and complex problem-solving
  - Prashant and Mayank collaborate closely on semantic layer and data model alignment

---

## Dependencies

### Critical Path Dependencies

```
M01 (Planning)
  → M03 (Infrastructure)
    → M04 (Composer & GitHub)
      → M05 (CDC & Staging)
        → M09 (Physical Modeling)
          → M10 (dbt Development)
            → M16 (Airflow DAGs)
              → M14 (UAT)
                → M17 (Go-Live)
```

### Detailed Dependencies

| Milestone | Depends On | Blocks |
|-----------|------------|--------|
| M01: Planning & Design | None | M02, M03 |
| M02: Core Data Ingestion | M01 | M05 |
| M03: Infrastructure Setup | M01 | M04, M06, M07 |
| M04: Composer & GitHub | M03 | M05, M11, M16 |
| M05: CDC & Staging Logic | M02, M03, M04 | M10 |
| M06: Connectivity (BQ/dbt/Looker) | M03 | M10, M12 |
| M07: Dataplex Configuration | M03 | M08 |
| M08: Logical Data Modeling | M07 | M09 |
| M09: Physical Data Modeling | M08, M05 | M10 |
| M10: dbt Development | M06, M09 | M12, M13, M16 |
| M11: CI/CD Pipeline | M04 | M14 |
| M12: Semantic Layer | M10 | M15 |
| M13: Data Quality | M10 | M15 |
| M16: Airflow DAGs | M04, M10 | M14 |
| M14: UAT Migration | M11, M16 | M15 |
| M15: UAT Validation | M12, M13, M14 | M17 |
| M17: Production Go-Live | M15 | M18, M19 |
| M18: Change Management | M17 | M19 |
| M19: Post Go-Live Support | M17, M18 | None |

### External Dependencies
- **Salesforce API Access**: Required by Week 3 (Workato integration)
- **GCP Project Approval**: Required by Week 2 (infrastructure provisioning)
- **Looker Licenses**: Required by Week 5 (visualization development)
- **Stakeholder Availability for UAT**: Required Week 7 (Dec 15-19)

---

## Risk Register

### High Priority Risks

| Risk ID | Risk Description | Impact | Probability | Mitigation Strategy | Owner |
|---------|------------------|--------|-------------|---------------------|-------|
| R01 | **Tight Timeline** - 7 weeks for full platform build | High | High | Prioritize MVP features, parallel workstreams, daily standups, early issue escalation | Kumar |
| R02 | **Thanksgiving Holiday** - Reduced capacity Week 4 | Medium | High | Front-load critical work to Weeks 2-3, adjust schedule expectations | Kumar |
| R03 | **Salesforce API Limitations** - Rate limits or data access issues | High | Medium | Early testing in Week 3, implement retry logic, coordinate with Salesforce admin | Sridhar |
| R04 | **GCP Quota Limits** - BigQuery slots, API limits | Medium | Medium | Request quota increases early, monitor usage, implement throttling | Shivani |
| R05 | **Team Skill Gaps** - New technologies (dbt, Cloud Composer, Dataplex) | Medium | Medium | Early training (Week 1), documentation, pair programming, knowledge sharing | Kumar |
| R06 | **Dependency Delays** - Blockers on critical path | High | Medium | Daily dependency tracking, parallel work where possible, buffer in schedule | Kumar |
| R07 | **Data Quality Issues** - Unexpected Salesforce data problems | Medium | Medium | Early data profiling (Week 3), DLQ setup, data validation rules | Mayank |
| R08 | **UAT Delays** - Stakeholder unavailability in Week 7 | High | Medium | Confirm UAT participants by Week 5, early demos in Week 6, clear test plans | Kumar |

### Medium Priority Risks

| Risk ID | Risk Description | Impact | Probability | Mitigation Strategy | Owner |
|---------|------------------|--------|-------------|---------------------|-------|
| R09 | **Terraform State Management** - State file conflicts | Low | Medium | Use GCS backend for state, implement state locking, clear procedures | Sridhar |
| R10 | **CI/CD Pipeline Issues** - Failed deployments | Medium | Low | Thorough testing in dev, rollback procedures, incremental deployments | Sridhar |
| R11 | **Looker Connectivity** - Integration challenges | Medium | Low | Early connectivity testing (Week 3), Looker support engagement | Shivani |
| R12 | **Cost Overruns** - Unexpected GCP charges | Low | Medium | Set budget alerts, monitor daily, optimize queries, use budget controls | Kumar |

### Risk Monitoring
- **Daily**: Review blockers in team status updates
- **Weekly**: Risk register review in status meetings
- **As-needed**: Escalate high-impact risks immediately

---

## Communication Plan

### Daily Communication (Asynchronous)
- **Daily Slack Status Updates** (End of day or start of next day)
- Format:
  ```
  Daily Status - [Date] - [Name]

  ✅ ACCOMPLISHED YESTERDAY:
  - [Specific accomplishment]

  📋 PLAN FOR TODAY:
  - [Specific planned work]

  🚧 BLOCKERS / HELP NEEDED:
  - [Any impediments or "None"]
  ```

### Weekly Communication
- **Weekly Status Report**: Every Friday by Kumar
- **Format**: See Phase1_Weekly_Status_Template.md
- **Audience**: Internal team + Client stakeholders
- **Includes**: Milestone progress, accomplishments, risks, upcoming week plan

### Ad-Hoc Communication
- **Blocker Escalation**: Immediate Slack notification to Kumar
- **Risk Escalation**: Same-day notification for high-impact risks
- **Client Questions**: Route through Kumar for consistency

### Key Meetings
- **Week 1**: Kickoff meeting (architecture review, team alignment)
- **Week 3**: Mid-point checkpoint (infrastructure complete, integration testing)
- **Week 6**: Pre-UAT demo (showcase working system)
- **Week 7**: Daily UAT standups, Go-Live readiness review

---

## Quality Assurance & Testing Strategy

### Unit Testing
- **dbt tests**: Uniqueness, not null, relationships, accepted values
- **SQL validation**: Query correctness, performance testing
- **Data validation**: Row counts, sum checks, data type validation

### Integration Testing
- **End-to-end pipeline**: Salesforce → Workato → GCS → BigQuery → dbt → Looker
- **Connectivity tests**: All component integrations
- **Orchestration tests**: Airflow DAG execution

### Data Quality Checks
- **Freshness**: Data ingestion daily within SLA
- **Completeness**: Expected row counts and field populations
- **Accuracy**: Reconciliation with source systems
- **Consistency**: Cross-table validations

### UAT (Week 7)
- **Test Scenarios**: MQL trending, pipeline analysis, sales volume reporting
- **Test Data**: Real Salesforce data from staging environment
- **Acceptance Criteria**: All dashboards functional, data accurate, performance acceptable

---

## Change Management & Go-Live

### Go-Live Checklist
- [ ] All infrastructure provisioned in production
- [ ] Data pipelines tested end-to-end
- [ ] dbt models deployed and tested
- [ ] Looker dashboards published
- [ ] Security controls validated
- [ ] CI/CD pipelines operational
- [ ] Monitoring and alerts configured
- [ ] Documentation complete
- [ ] UAT sign-off received
- [ ] Rollback plan documented
- [ ] Support team briefed

### Hypercare (Post Go-Live)
- **Duration**: First 48 hours after production launch
- **Coverage**: All team members available for immediate support
- **Monitoring**: Continuous monitoring of pipelines, data quality, system performance
- **Communication**: Hourly status updates during first day

### Post Go-Live Support (Week 7+)
- **Support Hours**: Business hours (9 AM - 5 PM) for first week
- **Issue Tracking**: All issues logged in tracking system
- **Response SLA**: Critical issues within 1 hour, non-critical within 4 hours

---

## Success Metrics

### Project Delivery Metrics
- **Timeline**: Deliver by December 19, 2025 ✓
- **Milestones**: Complete all 19 client milestones ✓
- **Quality**: Zero critical defects in production

### Technical Metrics
- **Data Freshness**: Daily Salesforce data loaded by 8 AM
- **Pipeline Success Rate**: >95% success rate for data pipelines
- **Query Performance**: Looker dashboard load time <5 seconds
- **Data Quality**: >99% data quality check pass rate

### Business Metrics
- **MQL Trending**: Historical and daily trending visible
- **Pipeline Metrics**: Stage 1 and Stage 2 sales volumes tracked
- **User Adoption**: Stakeholders using Looker dashboards daily

---

## Appendix

### Key Contacts
- **Project Manager/Architect**: Kumar Kothapalli
- **GCP Developers**: Sridhar, Shivani
- **dbt Developer**: Mayank

### Document References
- Phase1_Task_List.md - Detailed task breakdown
- Phase1_Weekly_Status_Template.md - Status reporting format
- client_project_template.xlsx - Client milestone tracking
- CLAUDE.md - Project management methodology

### Definitions
- **MQL**: Marketing Qualified Lead
- **CDC**: Change Data Capture
- **DLQ**: Dead Letter Queue
- **UAT**: User Acceptance Testing
- **DAG**: Directed Acyclic Graph (Airflow workflow)
- **IaC**: Infrastructure as Code

---

**Document Version**: 1.0
**Last Updated**: November 3, 2025
**Next Review**: Weekly (every Friday)
