> target_commit: cd834906aeab4cf90783e439bffa739a10d7c510 tree.src: d1c59e3dfa955b1a4a25fd9c6a8bd1336bd691db tree.templates: c09b0f1ed02368da9e3bcd5b5e7932e1fe38baf0 

# Graph gate: target

- 295 nodes, 560 edges
- Edges added by harness enrichers: 316

## Required types (profile graph.require)

- node `table`: 2
- node `endpoint`: 23
- edge `reads_from`: 13
- edge `writes_to`: 2
- edge `routes`: 41
- edge `calls`: 145

## Data paths (slice specs data_paths)

- `fees-payments` **endpoint=GET /fees/<str:loan_id>**: `GET /fees/<str:loan_id>` →routes `fee_detail` →calls `fee_or_404` →calls `FeeApplication.fee_for` →calls `DjangoFeeLoanRepository.find` →reads_from `loans_loan` — reaches 2 data node(s): holds_hold, loans_loan
- `fees-payments` **endpoint=POST /payments/<str:loan_id>**: `POST /payments/<str:loan_id>` →routes `payment` →calls `gateway_result` →calls `FeeApplication.pay` →calls `DjangoFeeLoanRepository.find` →reads_from `loans_loan` — reaches 2 data node(s): holds_hold, loans_loan
- `fees-payments` **endpoint=GET /ui/fees/<str:loan_id>/**: `GET /ui/fees/<str:loan_id>/` →routes `fee_page` →calls `fee_or_404` →calls `FeeApplication.fee_for` →calls `DjangoFeeLoanRepository.find` →reads_from `loans_loan` — reaches 2 data node(s): holds_hold, loans_loan
- `fees-payments` **endpoint=POST /ui/payments/<str:loan_id>/**: `POST /ui/payments/<str:loan_id>/` →routes `payment_page` →calls `FeeApplication.fee_for` →calls `DjangoFeeLoanRepository.find` →reads_from `loans_loan` — reaches 2 data node(s): holds_hold, loans_loan
- `hold-management` **endpoint=GET /holds**: `GET /holds` →routes `hold_collection[GET]` →calls `HoldApplication.list_active_text` →calls `HoldApplication.list_active` →calls `DjangoHoldRepository.active` →reads_from `holds_hold`
- `hold-management` **endpoint=POST /holds**: `POST /holds` →routes `hold_collection[POST]` →calls `HoldApplication.place` →calls `DjangoHoldRepository.create` →writes_to `holds_hold` — reaches 2 data node(s): holds_hold, loans_loan
- `hold-management` **endpoint=POST /holds/<str:hold_id>/cancel**: `POST /holds/<str:hold_id>/cancel` →routes `hold_cancel` →calls `HoldApplication.cancel` →calls `DjangoHoldRepository.find` →reads_from `holds_hold`
- `loan-catalog` **endpoint=GET /loans**: `GET /loans` →routes `loan_collection[GET]` →calls `LoanApplication.list_loans_text` →calls `DjangoLoanRepository.all` →reads_from `loans_loan`
- `loan-catalog` **endpoint=/loans/<str:loan_id>**: `/loans/<str:loan_id>` →routes `loan_detail` →calls `LoanApplication.get_loan_text` →calls `DjangoLoanRepository.find` →reads_from `loans_loan`
- `loan-catalog` **endpoint=/ui/loans/**: `/ui/loans/` →routes `loan_catalog` →reads_from `loans_loan`
- `loan-catalog` **endpoint=/ui/loans/<str:loan_id>/**: `/ui/loans/<str:loan_id>/` →routes `loan_catalog_detail` →reads_from `loans_loan`
- `loan-circulation` **endpoint=POST /loans**: `POST /loans` →routes `loan_collection[POST]` →calls `loan_lend` →calls `LoanApplication.lend` →calls `DjangoLoanRepository.create` →writes_to `loans_loan`
- `loan-circulation` **endpoint=POST /loans/<str:loan_id>/return**: `POST /loans/<str:loan_id>/return` →routes `loan_return` →calls `LoanApplication.return_loan` →calls `DjangoLoanRepository.mark_returned` →reads_from `loans_loan`
- `loan-circulation` **endpoint=POST /ui/loans/new/**: `POST /ui/loans/new/` →routes `loan_lend_page` →calls `LoanApplication.lend` →calls `DjangoLoanRepository.create` →writes_to `loans_loan`
- `loan-circulation` **endpoint=POST /ui/loans/<str:loan_id>/return/**: `POST /ui/loans/<str:loan_id>/return/` →routes `loan_return_page` →calls `LoanApplication.return_loan` →calls `DjangoLoanRepository.mark_returned` →reads_from `loans_loan`
- `monthly-report` **command=monthly_report**: `monthly_report` →routes `Command` →contains `Command.handle` →calls `MonthlyReportApplication.for_previous_month` →calls `DjangoMonthlyReportRepository.started_between` →reads_from `loans_loan` — reaches 2 data node(s): holds_hold, loans_loan

## Entry points owned by a slice (ADR-0026)

- 19 owned, 5 not owned
  - endpoint=GET /about/ (src/library_info/urls.py) is owned by no slice: reach it from a slice's data_paths.target or list it in its entry_points.target, or remove it
  - endpoint=HEAD /about (src/library_info/urls.py) is owned by no slice: reach it from a slice's data_paths.target or list it in its entry_points.target, or remove it
  - endpoint=HEAD /about/ (src/library_info/urls.py) is owned by no slice: reach it from a slice's data_paths.target or list it in its entry_points.target, or remove it
  - endpoint=OPTIONS /about (src/library_info/urls.py) is owned by no slice: reach it from a slice's data_paths.target or list it in its entry_points.target, or remove it
  - endpoint=OPTIONS /about/ (src/library_info/urls.py) is owned by no slice: reach it from a slice's data_paths.target or list it in its entry_points.target, or remove it

## Entry points reaching data (for review)

- 21 of 35 pages/endpoints
  - no path: page `templates/fees/payment-status.html`
  - no path: page `templates/library_info/legacy_about.html`
  - no path: page `templates/library_info/about.html`
  - no path: page `templates/loans/list.html`
  - no path: page `templates/loans/loan-created.html`
  - no path: page `templates/loans/return-status.html`
  - no path: endpoint `GET /about`
  - no path: endpoint `HEAD /about`
  - no path: endpoint `OPTIONS /about`
  - no path: endpoint `GET /about/`
  - no path: endpoint `HEAD /about/`
  - no path: endpoint `OPTIONS /about/`
  - no path: endpoint `GET /ui/about/`
  - no path: page `templates/base.html`

## Gate

- PASS

AFS-RESULT gate=graph side=target verdict=pass failures=0 entry_points=35 reaching_data=21 enriched_edges=316

# Graph check: analyze

- Commit: `cd834906aeab4cf90783e439bffa739a10d7c510` · analyzed 2026-12-20T14:29:56.161Z
- Languages: html, json, python, xml · frameworks: Django
- 295 nodes, 560 edges, 6 layers

## Required node types

| Type | Count | Needed for |
|---|---|---|
| `endpoint` | 23 | entry points for slices (HTTP) |
| `screen` | **0** | UI screens (ledger kind: ui) |
| `page` | 12 | UI pages (alternative to screen) |
| `table` | 2 | data capabilities and data-migration slices |
| `service` | **0** | service boundaries |
| `domain` | 5 | bounded contexts |
| `flow` | 10 | business flows → slice anchors |
| `step` | 40 | flow steps → capabilities |

## Required edge types

| Type | Count | Needed for |
|---|---|---|
| `calls` | 145 | dependency resolution |
| `reads_from` | 13 | data access (read) |
| `writes_to` | 2 | data access (write) |
| `routes` | 41 | UI/HTTP routing |
| `tested_by` | **0** | legacy test inventory |
| `contains_flow` | 10 | domain → flow |
| `flow_step` | 40 | flow → step |

## All node types

`method` 68, `file` 55, `class` 43, `step` 40, `function` 35, `endpoint` 23, `page` 12, `flow` 10, `domain` 5, `table` 2, `config` 1, `command` 1

## All edge types

`contains` 153, `calls` 145, `exports` 53, `implements` 44, `routes` 41, `flow_step` 40, `imports` 36, `depends_on` 15, `reads_from` 13, `contains_flow` 10, `cross_domain` 4, `related` 2, `defines_schema` 2, `writes_to` 2
