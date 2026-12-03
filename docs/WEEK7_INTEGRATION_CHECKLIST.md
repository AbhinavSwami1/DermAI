# Integration Notes and Checklist

## Endpoints added during integration (Bearer token required)
| Method | Route | Purpose | Errors |
|---|---|---|---|
| GET | `/api/v1/reports/{prediction_id}?format=pdf\|json\|csv` | Export a saved analysis (owner only) | 401, 404, 422 |
| GET | `/api/v1/images/{image_id}/file` | Original stored image (owner only) | 401, 404 |
| GET | `/api/v1/images/{image_id}/processed` and `/processed/info` | Model input (resized, before normalisation) and its description | 401, 404, 422 |
| GET | `/api/v1/insights/model-info` | Deployed model version and classes | 401 |
| GET | `/api/v1/insights/model-metrics` | Saved evaluation metrics (research and staff roles) | 401, 403 |
| GET | `/api/v1/dashboard/clinician` \| `/research` \| `/admin` | Aggregate figures by role | 401, 403 |
| GET | `/api/v1/admin/users` | User list with roles (administrator) | 401, 403 |
| DELETE | `/api/v1/admin/users/{user_id}/roles/{role_name}` | Remove a role (administrator) | 400, 401, 403, 404 |
| PATCH | `/api/v1/cases/{case_id}/notes` | Clinical notes (max 2000 characters) and follow-up date; owner only | 401, 404, 422 |
| GET | `/api/v1/predictions/history?date_from=&date_to=` | UTC date filter, inclusive | 401, 422 |
| GET | `/api/v1/notifications` | Alerts derived from the user's own records | 401 |

Prediction responses include `top_predictions` (rank, class name, score). The analysis time is the stored `created_at`. Alembic migration `a7c4d9e2b6f1` adds `cases.clinical_notes` and `cases.follow_up_date`; run `alembic upgrade head`.

## Frontend
Landing page, register, login, analysis screen with Choose image and Take photo, result with Top-3, model input and Grad-CAM, history with date filter and case notes, compare analyses, dashboards by role, users and roles, research insights. `Root.tsx` separates the landing page from the signed-in application.

## Workflow verification
- [x] Landing, register, login, application
- [x] Upload, quality check, prediction with Top-3, Grad-CAM
- [x] Analysis appears in history; a saved record can be reopened
- [x] PDF, CSV and JSON export match the record
- [x] Compare two analyses
- [x] Dashboards: access denied for the Patient role, data for the Administrator role

## Image quality behaviour (version 1.1.0)
Possible blur gives a `WARNING` that the user must acknowledge (`acknowledge_quality_warning=true`); brightness and pixel-fraction flags block prediction (`REVIEW_REQUIRED`). See `docs/IMAGE_QUALITY_VALIDATION.md`.

## Known incomplete
- Notifications have no read state and no email or SMS delivery.
- The dashboard home shows the dataset class distribution and the model information panel as labelled static values.
- The administrator dashboard has no platform health or prediction statistics.
- Report export has no database-backed test; it is covered by formatting tests and manual export.
- The manual reference comparison for image quality was not done.
- Take photo has not been verified on a physical phone.
- Responsive layout was not checked systematically.
