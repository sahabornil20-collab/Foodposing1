# Food Poisoning Worldwide — Research Portal

A two-part Streamlit website based on the supplied 15-page research paper.

## Features
- Interactive analysis dashboard with KPI cards, Plotly charts, source comparison, hazard classification, vulnerability and prevention sections.
- Research Paper area with chapter navigation, evidence tables, references and embedded/downloadable original PDF.
- Dark navy, emerald teal, soft gold and ivory academic visual theme.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, and `Food_Poisoning_Worldwide_Research.pdf` to the same GitHub repository.
2. Open https://share.streamlit.io/
3. Choose the repository and branch.
4. Set the main file path to `app.py`.
5. Deploy.

## Evidence note
The dashboard uses figures and interpretations from the supplied research paper. WHO 2021 estimates are modelled estimates. CDC, EFSA–ECDC and World Bank figures retain their original geographic and reporting scope and are not added together.
