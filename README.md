# BioControl VLab 2.0 | KIT Biomedical Engineering
18 experiments, animated signal-flow schematics, theory, procedures, three MCQs per experiment, CSV and PDF reports.
## Upgrade existing GitHub repository
Download and extract ZIP. In existing repository main branch, upload app.py, content.py, extras.py, requirements.txt and README.md at repository root, replacing same-named files. Commit together. Streamlit normally rebuilds automatically. If necessary reboot from app management. Keep entrypoint app.py. Existing URL remains unchanged. To roll back, revert the upgrade commit.
## Local run
Python 3.11 or 3.12: pip install -r requirements.txt; streamlit run app.py.
## Limitations
Physiological models are illustrative linear models, not clinically validated. Diagrams show schematic signal flow, not simulated physical motion. Student details and scores are session-local; no central database or authentication. PDF contains textual results, not graph images. Three questions per experiment include two common methodology questions. No official logo supplied; text branding only. Syntax checked; full browser/runtime tests pending.
