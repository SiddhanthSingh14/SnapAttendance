# Snap (SnapAttendance)

A dual-biometric classroom attendance system powered by face and voice recognition, built with Streamlit and Supabase.

[![Python](https://img.shields.io/badge/Python-3.12%20%7C%203.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-3ECF8E?logo=supabase&logoColor=white)](https://supabase.com/)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-snap--attendance.streamlit.app-0F766E)](https://snap--attendance.streamlit.app/)

**Live Demo:** https://snap--attendance.streamlit.app/

---

## Overview

Snap replaces manual roll calls with automated face and voice verification across two role-based portals. Teachers can capture classroom photos or short audio clips, review detected matches before saving, and sync session logs directly to PostgreSQL via Supabase. Students register once with FaceID (and optional voice enrollment), join courses by code or QR link, and track their attendance totals per subject.

### Key Features

**Student Portal**
- **FaceID Login & Onboarding:** Camera-based face verification; unrecognized faces transition directly to one-time profile registration with optional voice recording.
- **Course Enrollment:** Join subjects manually by subject code or automatically via shared `?join-code=<code>` links and QR codes, with one-click unenrollment.
- **Attendance Tracking:** Subject cards display total sessions conducted and sessions attended per enrolled course.

**Teacher Portal**
- **Password Authentication:** Teacher signup and login backed by `bcrypt` salted password hashes stored in Supabase.
- **Subject Management:** Create subjects (code, name, section), view student and session counts, and generate shareable join links and QR codes (`segno`).
- **Face Recognition Attendance:** Capture webcam snapshots or upload multiple classroom photos, run batch face scanning with an SVM classifier + Euclidean distance verification, preview present/absent results, and confirm before syncing.
- **Voice Attendance:** Record classroom audio in-browser, split utterances by silence (`librosa`), match speakers against enrolled voice profiles (`resemblyzer`), and review results before saving.
- **Attendance Records:** Aggregated session history grouped by timestamp and subject, showing present/total ratios.

**Privacy by Design**
- Raw photos and audio recordings are processed strictly in memory and never uploaded to object storage.
- Only numerical biometric vectors—128-d face embeddings (`dlib` ResNet) and 256-d speaker embeddings (`resemblyzer`)—are persisted in the `students` table.

---

## Tech Stack & Architecture

| Layer | Technology / Library | Notes |
| --- | --- | --- |
| Frontend & Routing | `streamlit`, custom CSS / `st.html` | Single-page portal routing via `st.session_state`; Slate & Emerald theme in `.streamlit/config.toml` |
| Backend & Database | `supabase` (PostgreSQL via PostgREST) | Queries and relational joins in `src/database/db.py`; credentials loaded via `st.secrets` |
| Face Pipeline | `dlib-bin`, `face_recognition_models`, `scikit-learn`, `numpy`, `pillow` | 68-landmark alignment, 128-d face descriptors, linear `SVC` (`class_weight="balanced"`) with L2 distance threshold `0.6` |
| Voice Pipeline | `resemblyzer`, `librosa`, `numpy` | 16 kHz loading, silence segmentation (`top_db=30`, min `0.5s`), speaker matching via dot-product similarity threshold `0.65` |
| Auth & Utilities | `bcrypt`, `segno`, `pandas` | Password hashing, QR PNG generation, and attendance summary tables |
| Deployment | Streamlit Community Cloud | `packages.txt` installs `ffmpeg`, `libsndfile1`, `build-essential`, and `python3-dev`; `setuptools<70.0.0` preserves `pkg_resources` |

### Project Structure

```text
SnapAttendance/
├── .streamlit/
│   └── config.toml                        # Native Streamlit theme configuration
├── .gitignore
├── app.py                                 # Entry point, page config, portal & ?join-code routing
├── packages.txt                           # Linux system dependencies for Streamlit Cloud
├── requirements.txt                       # Python dependencies
└── src/
    ├── components/
    │   ├── dialog_add_photo.py            # Webcam capture / multi-image upload dialog
    │   ├── dialog_attendance_results.py   # Review & confirm attendance modal
    │   ├── dialog_auto_enroll.py          # Quick-join modal triggered by ?join-code=
    │   ├── dialog_create_subject.py       # Teacher subject creation modal
    │   ├── dialog_enroll.py               # Student join-by-code modal
    │   ├── dialog_share_subject.py        # Shareable link + QR code modal
    │   ├── dialog_voice_attendance.py     # In-browser voice recording & matching modal
    │   ├── footer.py                      # Home & dashboard footers
    │   ├── header.py                      # Home hero & dashboard brand header
    │   └── subject_card.py                # Reusable subject card with stats
    ├── database/
    │   ├── config.py                      # Supabase client initialization (st.secrets)
    │   └── db.py                          # Auth helpers & all Supabase CRUD/join queries
    ├── pipelines/
    │   ├── face_pipeline.py               # dlib feature extraction & SVM attendance matching
    │   └── voice_pipeline.py              # Resemblyzer embeddings & bulk speaker matching
    ├── screens/
    │   ├── home_screen.py                 # Landing page & portal selector
    │   ├── student_screen.py              # FaceID login, registration & student dashboard
    │   └── teacher_screen.py              # Teacher auth & tabbed dashboard
    └── ui/
        ├── base_layout.py                 # Scoped CSS layout & Slate & Emerald design tokens
        └── snap_icon.svg                  # Browser tab favicon
```

---

## Database Schema (Supabase / PostgreSQL)

The application expects five tables in the `public` schema. Foreign keys are required so PostgREST can resolve the embedded joins used in `src/database/db.py` (such as `subject_students(count)`, `subjects(*)`, and `students(*)`).

| Table | Key Columns | Relationships & Notes |
| --- | --- | --- |
| `teachers` | `teacher_id` (PK), `username`, `password`, `name` | Stores `bcrypt`-hashed teacher passwords |
| `students` | `student_id` (PK), `name`, `face_embedding`, `voice_embedding` | Embedding columns store numeric arrays/JSON (`128-d` face, nullable `256-d` voice) |
| `subjects` | `subject_id` (PK), `subject_code`, `name`, `section`, `teacher_id` (FK) | `teacher_id` references `teachers.teacher_id` |
| `subject_students` | `student_id` (FK), `subject_id` (FK) | Junction table linking `students` and `subjects` |
| `attendance_logs` | `student_id` (FK), `subject_id` (FK), `timestamp`, `is_present` | Per-student session records; `timestamp` uses ISO-8601 (`%Y-%m-%dT%H:%M:%S`) |

No Supabase Storage buckets are required.

**Permissions / RLS Note:** Because the app uses custom `bcrypt` authentication with a Supabase `anon` key (rather than Supabase Auth), the `anon` role needs table and sequence privileges (`SELECT`, `INSERT`, `UPDATE`, `DELETE` on all five tables, plus `USAGE, SELECT` on sequences) and matching RLS policies—or RLS disabled for local learning. If you deploy publicly with sensitive data, migrate authentication to Supabase Auth and tighten RLS policies per user role.

---

## Local Setup & Running

### 1. Clone the repository

```bash
git clone https://github.com/SiddhanthSingh14/SnapAttendance.git
cd SnapAttendance
```

### 2. Create and activate a virtual environment (Python 3.12 or 3.13)

Python 3.12 is recommended for the smoothest wheel compatibility with `dlib-bin`, `numba`, and `resemblyzer`.

```bash
python -m venv venv

# Windows (PowerShell)
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Supabase secrets

Create `.streamlit/secrets.toml` (already excluded by `.gitignore`) with your project credentials:

```toml
SUPABASE_URL = "https://your-project-ref.supabase.co"
SUPABASE_KEY = "your-supabase-anon-key"
```

### 5. Run the app

```bash
streamlit run app.py
```

The first startup takes longer than subsequent reruns because `torch`, `librosa`, `resemblyzer`, and `dlib` initialize when imported. Once loaded, models are cached with `@st.cache_resource`.

---

## Screenshots

<!-- Add your screenshots under docs/ and uncomment the lines below -->
<!-- ![Home Landing Page](docs/home.png) -->
<!-- ![Student Portal](docs/student_portal.png) -->
<!-- ![Teacher Dashboard](docs/teacher_dashboard.png) -->
<!-- ![Face & Voice Attendance](docs/attendance_capture.png) -->

---

## Author

**Siddhanth Singh** — [@SiddhanthSingh14](https://github.com/SiddhanthSingh14)
