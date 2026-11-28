# PricePulse Frontend Update

The Streamlit frontend has been redesigned with a responsive dark navigation sidebar, polished dashboard, KPI cards, charts, catalogue forms, and operational workflows. It continues to use the existing FastAPI endpoints and SQLite database.

## Run on Windows

1. Extract the complete project ZIP.
2. Open the extracted `PricePulse` folder in VS Code.
3. Open Terminal and run `setup_windows.bat` once (or activate your existing `.venv`).
4. Run `run_windows.bat`, or use two terminals:

   Backend:
   ```powershell
   .venv\Scripts\activate
   uvicorn backend.app.main:app --reload
   ```

   Frontend:
   ```powershell
   .venv\Scripts\activate
   streamlit run frontend/app.py
   ```

5. Open `http://localhost:8501`.
6. Sign in with the administrator credentials configured in `.env`. In the original development configuration, these are `admin` / `ChangeMe123!` unless changed.

API documentation: `http://127.0.0.1:8000/docs`

## Notes

- Existing `pricepulse.db` is retained in the project archive; do not delete it if you want to keep existing records.
- The frontend now sends the bearer token on authenticated API calls, including product listing and product creation.
- Product creation validates SKU, required fields and the minimum/selling/maximum price relationship before sending data.
- Automatic price application remains disabled. Recommendations require approval.
- Competitor observations are manually entered; no live competitor data feed is included.
- The demand dataset is synthetic training data, not real customer transactions.
