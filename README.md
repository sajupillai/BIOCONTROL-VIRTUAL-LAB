# BioControl Virtual Laboratory

An educational Streamlit application with 18 experiments covering mathematical modelling, transfer functions, time and frequency responses, mechanical systems, stability, PID and five physiological feedback examples.

## Local installation
Use Python 3.11 or 3.12.
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## GitHub and deployment
1. Create a new repository at https://github.com/new named `BioControl-Virtual-Lab`.
2. Extract the ZIP. Upload the contents of the project folder (not the ZIP) using Add file > Upload files. Commit to main.
3. Visit https://share.streamlit.io and sign in with GitHub.
4. Create an app from your repository, branch `main`, entrypoint `app.py`.
5. Choose Python 3.11 or 3.12 if offered, then deploy.
6. Share the generated app URL with students. Subsequent commits trigger updates.

## Usage
Select an experiment in the sidebar, change parameters, inspect plots and poles, and export CSV data and observation notes. For arbitrary transfer functions enter descending-power coefficients separated by commas.

## Limitations
Physiological models are illustrative linear feedback systems, not clinically validated models. Nyquist plots are sampled loci rather than a full contour proof. Routh zero pivots use a numerical epsilon. Time specifications depend on the simulation window. No login, AI service, or database is included. This version has not been browser-tested in the generation environment.
