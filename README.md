
# Potato Plant Disease Classification using Deep learning

**Contents**
- `data/` (not included) — put your images in `data/train/<class>` and `data/val/<class>`
- `models/` — saved model and model code
- `backend/` — FastAPI backend for inference
- `frontend/` — React frontend (minimal)
- `notebooks/` — training notebook / scripts
- `Dockerfile`, `requirements.txt`, `.gitignore`

## Quick start (local)
1. Clone the repo.
2. Create a virtual env and install backend requirements:
   ```
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
3. Train a model (optional) or place a saved model at `models/potato_model.h5`.
   ```
   python notebooks/train.py
   ```
4. Run the backend:
   ```
   uvicorn backend.main:app --reload --port 8000
   ```
5. Start the frontend:
   ```
   cd frontend
   npm install
   npm start
   ```

## Notes
- The training script expects image folders under `data/train/<class>` and `data/val/<class>`.
- This is a starter project — you should tune the model, add augmentations, and improve preprocessing for production.
