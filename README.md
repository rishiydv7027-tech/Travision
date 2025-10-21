**Progress log (append each work session):**
| Date | Task | Status | Notes |
|------|------|--------|-------|
| 2025-10-05 | Setup Python & dev tools | Done | Python 3.10+ installed, VS Code optional |
| 2025-10-05 | Project scaffold (folders created) | Done | Created folders: backend, frontend, ml, data/raw, data/processed, mobile, docs |
| 2025-10-05 | Virtual environment + dependencies | Done | fastapi, uvicorn, pandas, scikit-learn installed and verified |
| 2025-10-05 | Backend upload route test | Done | Tested upload with curl.exe; sample_trip.csv uploaded successfully |
| 2025-10-05 | Split backend into routes | Done | data_api.py and model_api.py created; tested via /upload-data and /predict |
| 2025-10-05 | Manual test of backend routes | Done | All three routes tested in Swagger UI; responses verified successfully |
| 2025-10-06 | Data preprocessing script (Kritika K1) | Done | data/preprocess.py created and tested; cleaned files saved to data/processed/ |
| 2025-10-06 | Data preprocessing summary (Kritika K2) | Done | preprocess.py updated to include logging and stats summary |
| 2025-10-06 | ML model training (Ekta E1) | Done | ml/train.py created; model.pkl trained and saved using RandomForest |
| 2025-10-06 | Model evaluation (Ekta E2) | Done | ml/evaluate.py created; accuracy and classification report generated |
| 2025-10-06 | /predict model integration (Garvit G1) | Done | model_api.py now loads ml/model.pkl and returns real predictions |
| 2025-10-06 | Prediction logging (Garvit G2) | Done | model_api.py updated to log each prediction in logs/predictions_log.txt |
| 2025-10-07 | React Frontend (Tanu T1) | Done | frontend created using CRA; connected to /predict API successfully |
| 2025-10-07 | React Frontend (Tanu T1 Part 2) | Done | frontend cleaned and connected to backend /predict API |
| 2025-10-07 | UI Enhancement + File Upload (Tanu T2) | Done | Added upload-data feature and improved dashboard layout |
| 2025-10-08 | UI Polish Setup (Amrit A1 Bootstrap Version) | In Progress | Tailwind replaced with Bootstrap 5; React app recreated and verified working |
| 2025-10-08 | Navbar Component (Amrit A1 Part 1) | Done | React-Bootstrap Navbar added and verified |
| 2025-10-08 | Hero Section (Amrit A1 Part 2) | Done | Added responsive hero section with Bootstrap grid |
| 2025-10-08 | Dashboard Cards Section (Amrit A1 Part 3) | Done | Added responsive Bootstrap cards showing key stats |
| 2025-10-08 | File Upload + Prediction Form (Amrit A1 Part 4) | Done | Added CSV upload UI connected to FastAPI backend |
| 2025-10-09 | Prediction Results UI (Amrit A1 Part 5) | Done | Added summary cards + PieChart for predictions |
| 2025-10-10 | UI Polish + Footer (Amrit A1 Part 6) | Done | Added footer and improved global styles using Bootstrap |
| 2025-10-10 | Frontend Deployment (Amrit A1 Final) | Done | Deployed React frontend on Netlify successfully -
| 2025-10-19 | Backend Setup (FastAPI)      | Done   | Created FastAPI app with proper folder structure and CORS setup                 |
| 2025-10-19 | API Routes Setup             | Done   | Added `data_api.py` for file upload and `model_api.py` for ML predictions       |
| 2025-10-20 | Frontend Setup (React)       | Done   | Integrated React frontend with backend APIs using Axios                         |
| 2025-10-20 | File Upload Functionality    | Done   | CSV upload endpoint tested and working successfully                             |
| 2025-10-20 | Chart Integration            | Done   | Displayed analytics chart (Safe %, Danger %, etc.) on successful CSV upload     |
| 2025-10-21 | Full System Integration Test | Done   | Verified complete workflow: upload → backend process → frontend chart rendering |

---