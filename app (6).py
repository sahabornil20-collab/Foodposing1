import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import base64

st.set_page_config(
    page_title="Food Poisoning Worldwide | Research Portal",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Visual system ----------
NAVY = "#101B2D"
NAVY2 = "#17263B"
TEAL = "#21B6A8"
MINT = "#8CE0D2"
GOLD = "#D9B36C"
PAPER = "#F4F3EF"
INK = "#1B2939"
MUTED = "#A9B6C6"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background: #0b1422; color:#eef4f7;}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#101b2d 0%,#14243a 100%); border-right:1px solid #263b50;}
[data-testid="stSidebar"] * {color:#eaf2f5;}
.block-container {padding-top:1.5rem; padding-bottom:3rem; max-width:1500px;}
h1,h2,h3 {font-family:'Manrope',sans-serif; letter-spacing:-.03em;}
.hero {
 background: radial-gradient(circle at 88% 15%,rgba(33,182,168,.25),transparent 28%),
             radial-gradient(circle at 72% 100%,rgba(217,179,108,.14),transparent 30%),
             linear-gradient(120deg,#17263b,#101b2d 65%,#1b3347);
 border:1px solid #2a4258; border-radius:24px; padding:34px 36px; margin-bottom:22px;
 box-shadow:0 18px 55px rgba(0,0,0,.22); position:relative; overflow:hidden;
}
.eyebrow {color:#8ce0d2; text-transform:uppercase; letter-spacing:.18em; font-size:11px; font-weight:800;}
.hero h1 {font-size:clamp(30px,4vw,50px); line-height:1.05; color:#fff; margin:10px 0 12px;}
.hero p {color:#c3d0dc; max-width:780px; font-size:15px; line-height:1.7; margin:0;}
.hero-orb {position:absolute; right:7%; top:18%; width:150px; height:150px; border-radius:50%;
 border:1px solid rgba(140,224,210,.25); box-shadow:0 0 0 22px rgba(140,224,210,.035),0 0 0 46px rgba(140,224,210,.025);}
.hero-orb:after {content:''; position:absolute; inset:28px; border-radius:50%; border:1px dashed rgba(217,179,108,.55);}
.kpi {background:linear-gradient(145deg,#192b41,#132237); border:1px solid #2a4056; border-radius:18px; padding:18px 20px; min-height:125px;}
.kpi-label {color:#a9b6c6; font-size:11px; text-transform:uppercase; letter-spacing:.13em; font-weight:700;}
.kpi-value {font-family:'Manrope'; color:#fff; font-size:clamp(25px,2.5vw,34px); font-weight:800; margin:8px 0 3px;}
.kpi-note {color:#8ce0d2; font-size:11px;}
.section-head {display:flex; align-items:center; gap:10px; margin:25px 0 12px;}
.section-head span {width:7px;height:25px;border-radius:9px;background:linear-gradient(#21b6a8,#d9b36c);}
.section-head h2 {font-size:22px; margin:0; color:#f4f7fa;}
.panel {background:#14243a; border:1px solid #2a4056; border-radius:18px; padding:18px 20px;}
.panel h3 {font-size:16px;color:#fff;margin:0 0 6px;}
.small-muted {color:#a9b6c6;font-size:12px;line-height:1.6;}
.insight {background:linear-gradient(110deg,rgba(33,182,168,.12),rgba(217,179,108,.08));border:1px solid #315365;border-radius:16px;padding:17px 20px;color:#dce8ec;line-height:1.65;}
.tag {display:inline-block;padding:5px 10px;border-radius:30px;background:#1c394b;color:#8ce0d2;font-size:10px;font-weight:800;letter-spacing:.08em;}
.paper-card {background:#f4f3ef;color:#1b2939;border-radius:20px;padding:28px 30px;margin:10px 0 18px;}
.paper-card h2,.paper-card h3 {color:#17263b;}
.paper-card p,.paper-card li {color:#354456;line-height:1.75;font-size:14px;}
.paper-card h2 {border-bottom:2px solid #d9b36c;padding-bottom:9px;margin-top:24px;}
.paper-card h3 {margin-top:18px;}
.paper-kicker {color:#168f86!important;font-weight:800;text-transform:uppercase;letter-spacing:.12em;font-size:10px!important;}
div[data-testid="stMetric"] {background:#17263b;border:1px solid #2a4056;padding:14px;border-radius:15px;}
.stTabs [data-baseweb="tab-list"] {gap:8px;}
.stTabs [data-baseweb="tab"] {background:#17263b;border:1px solid #2a4056;border-radius:12px 12px 0 0;color:#dce8ec;padding:10px 18px;}
hr {border-color:#2a4056;}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ---------- Data from the supplied research paper ----------
global_data = pd.DataFrame({
    "Indicator": ["Illnesses", "Deaths", "DALYs"],
    "Value": [866, 1.52, 57.1],
    "Unit": ["Million", "Million", "Million"],
    "Source": ["WHO global (2021)", "WHO global (2021)", "WHO global (2021)"]
})

source_data = pd.DataFrame([
    ["WHO global (2021)", "Illnesses", "866 million", "42 hazards; 194 Member States"],
    ["WHO global (2021)", "Deaths", "1.52 million", "Modelled global estimate"],
    ["WHO global (2021)", "DALYs", "57.1 million", "Modelled global estimate"],
    ["CDC United States", "Illnesses", "48 million/year", "National estimate"],
    ["CDC United States", "Hospitalizations", "128,000/year", "National estimate"],
    ["CDC United States", "Deaths", "3,000/year", "National estimate"],
    ["EFSA–ECDC EU (2024)", "Foodborne outbreaks", "6,558", "EU reporting area"],
    ["World Bank LMICs (2019)", "Economic cost", "US$110 billion/year", "Lost productivity and medical expenses"],
], columns=["Source", "Indicator", "Reported figure", "Scope / note"])

hazards = pd.DataFrame([
    ["Biological", "Bacteria, viruses, parasites", "Most illnesses", "Unsafe water, raw materials, infected animals, poor handling"],
    ["Chemical", "Inorganic arsenic, lead", "Disproportionate share of deaths and DALYs", "Pollution, contaminated soil or water, unsafe production"],
], columns=["Hazard group", "Examples", "Main contribution", "Pathway"])

five_keys = pd.DataFrame({
    "Key": ["Keep clean", "Separate raw & cooked", "Cook thoroughly", "Keep safe temperatures", "Use safe water & raw materials"],
    "Value": [20, 20, 20, 20, 20]
})

# ---------- Navigation ----------
with st.sidebar:
    st.markdown("## 🌍 FOOD SAFETY")
    st.markdown("<span class='tag'>GLOBAL RESEARCH PORTAL</span>", unsafe_allow_html=True)
    st.write("")
    page = st.radio("EXPLORE THE PROJECT", ["01  Analysis Dashboard", "02  Research Paper"], label_visibility="visible")
    st.markdown("---")
    st.markdown("**PROJECT DETAILS**")
    st.caption("Food Poisoning Worldwide")
    st.caption("A Global Public Health Perspective")
    st.caption("Daffodil International University")
    st.markdown("---")
    st.caption("Evidence base: WHO • FAO • CDC • EFSA • ECDC • World Bank")
    st.caption("Prepared from the supplied research paper.")

# ---------- Hero ----------
if page.startswith("01"):
    st.markdown("""
    <div class="hero">
      <div class="hero-orb"></div>
      <div class="eyebrow">Global Public Health • Interactive Research Intelligence</div>
      <h1>Food Poisoning<br>Worldwide</h1>
      <p>Explore the global burden, major hazards, regional vulnerabilities and prevention priorities through an evidence-led visual dashboard. All figures are presented within their original reporting scope.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='section-head'><span></span><h2>The global burden at a glance</h2></div>", unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    for col, label, value, note in [
        (c1,"GLOBAL ILLNESSES","866M","WHO • 2021 estimate"),
        (c2,"GLOBAL DEATHS","1.52M","WHO • 2021 estimate"),
        (c3,"HEALTHY YEARS LOST","57.1M","DALYs • WHO 2021"),
        (c4,"HAZARDS ASSESSED","42","Across 194 Member States")
    ]:
        with col:
            st.markdown(f"<div class='kpi'><div class='kpi-label'>{label}</div><div class='kpi-value'>{value}</div><div class='kpi-note'>◈ {note}</div></div>", unsafe_allow_html=True)

    st.markdown("<div class='section-head'><span></span><h2>Global burden visualized</h2></div>", unsafe_allow_html=True)
    left,right = st.columns([1.25,1])
    with left:
        fig = go.Figure()
        vals = [866,1.52,57.1]
        labels = ["Illnesses","Deaths","DALYs"]
        colors = [TEAL,GOLD,"#7897C7"]
        for v,l,c in zip(vals,labels,colors):
            fig.add_trace(go.Bar(x=[l],y=[v],name=l,marker_color=c,
                                 text=[f"{v:g}M"],textposition="outside"))
        fig.update_layout(title="WHO global estimates • 2021", barmode="group",
            yaxis_title="Millions (log scale)", yaxis_type="log",
            paper_bgcolor="#14243a",plot_bgcolor="#14243a",
            font_color="#eaf2f5",legend_title_text="",height=360,
            margin=dict(l=10,r=10,t=55,b=15))
        fig.update_xaxes(showgrid=False)
        fig.update_yaxes(gridcolor="#2a4056")
        st.plotly_chart(fig,use_container_width=True)
        st.caption("Note: illnesses, deaths and DALYs are distinct indicators. WHO figures are modelled estimates, not individually counted cases.")
    with right:
        fig2 = go.Figure(go.Pie(labels=["Illnesses","Deaths","DALYs"],values=[866,1.52,57.1],
            hole=.68,sort=False,marker=dict(colors=[TEAL,GOLD,"#7897C7"]),
            textinfo="label",hovertemplate="%{label}: %{value} million<extra></extra>"))
        fig2.update_layout(title="Indicator composition (millions; scale context only)",
            paper_bgcolor="#14243a",plot_bgcolor="#14243a",font_color="#eaf2f5",
            height=360,showlegend=False,margin=dict(l=10,r=10,t=55,b=10),
            annotations=[dict(text="WHO<br>2021",x=.5,y=.5,font_size=17,showarrow=False,font_color="#fff")])
        st.plotly_chart(fig2,use_container_width=True)
        st.caption("The ring visual separates indicator values for visual exploration; it is not a share-of-total measure.")

    st.markdown("<div class='section-head'><span></span><h2>Institutional evidence comparison</h2></div>", unsafe_allow_html=True)
    st.markdown("<div class='insight'>Different institutions report different populations, years and indicators. These figures are shown side by side for context—not added together and not treated as a single time series.</div>", unsafe_allow_html=True)
    selected = st.multiselect("Filter reporting sources", source_data["Source"].unique().tolist(),
                              default=source_data["Source"].unique().tolist())
    view = source_data[source_data["Source"].isin(selected)]
    st.dataframe(view, use_container_width=True, hide_index=True)
    fig3 = px.bar(view, x="Source", y="Indicator", color="Source", orientation="h",
                  title="Coverage map: which indicators each source reports",
                  hover_data=["Reported figure","Scope / note"])
    fig3.update_layout(paper_bgcolor="#14243a",plot_bgcolor="#14243a",font_color="#eaf2f5",
                       height=390,showlegend=False,margin=dict(l=10,r=10,t=55,b=10))
    fig3.update_xaxes(showgrid=False)
    fig3.update_yaxes(showgrid=False)
    st.plotly_chart(fig3,use_container_width=True)

    st.markdown("<div class='section-head'><span></span><h2>Hazard intelligence</h2></div>", unsafe_allow_html=True)
    a,b = st.columns([1,1.25])
    with a:
        fig4 = go.Figure(go.Sunburst(
            labels=["Foodborne hazards","Biological","Chemical","Bacteria","Viruses","Parasites","Arsenic","Lead"],
            parents=["","Foodborne hazards","Foodborne hazards","Biological","Biological","Biological","Chemical","Chemical"],
            values=[10,7,3,3,2,2,1.5,1.5],
            marker=dict(colors=[NAVY2,TEAL,GOLD,"#38A89D","#66C8BD","#91DAD2","#D9B36C","#F0D29B"]),
            branchvalues="total"))
        fig4.update_layout(title="Hazard classification",paper_bgcolor="#14243a",
                           font_color="#eaf2f5",height=370,margin=dict(l=5,r=5,t=55,b=5))
        st.plotly_chart(fig4,use_container_width=True)
    with b:
        st.markdown("<div class='panel'><h3>Two hazard groups, different consequences</h3><p class='small-muted'>The review finds that diarrhoeal biological hazards account for most illnesses, while chemical hazards contribute disproportionately to deaths and DALYs.</p></div>",unsafe_allow_html=True)
        st.dataframe(hazards,use_container_width=True,hide_index=True)
        st.markdown("<div class='insight'>Biological risk controls: hygiene, safe water, separation, thorough cooking and temperature control. Chemical risk controls: environmental monitoring, safe agricultural inputs and contaminant control in food and water.</div>",unsafe_allow_html=True)

    st.markdown("<div class='section-head'><span></span><h2>Who is most vulnerable?</h2></div>", unsafe_allow_html=True)
    v1,v2,v3 = st.columns(3)
    for col, icon, title, desc in [
        (v1,"👶","Children under five","Higher incidence and DALY rates than older age groups in WHO's updated estimates."),
        (v2,"🌍","High-burden regions","African and South-East Asia regions carry the greatest burden in the updated estimates."),
        (v3,"🛡️","Other at-risk groups","Older adults, pregnant women and people with weakened immune systems may face severe outcomes.")
    ]:
        with col:
            st.markdown(f"<div class='kpi'><div style='font-size:27px'>{icon}</div><h3 style='color:#fff;margin:9px 0'>{title}</h3><div class='small-muted'>{desc}</div></div>",unsafe_allow_html=True)

    st.markdown("<div class='section-head'><span></span><h2>Prevention: the five keys to safer food</h2></div>",unsafe_allow_html=True)
    keys = ["Keep clean","Separate raw and cooked","Cook thoroughly","Keep food at safe temperatures","Use safe water and raw materials"]
    colors = [TEAL,GOLD,"#7897C7","#6BC5B8","#D9A66C"]
    fig5 = go.Figure()
    for i,(key,color) in enumerate(zip(keys,colors)):
        fig5.add_trace(go.Bar(x=[1],y=[key],orientation="h",marker_color=color,
                              text=[f"KEY 0{i+1}"],textposition="inside",showlegend=False,
                              hovertemplate=key+"<extra></extra>"))
    fig5.update_layout(title="WHO Five Keys to Safer Food",barmode="stack",
        paper_bgcolor="#14243a",plot_bgcolor="#14243a",font_color="#eaf2f5",
        xaxis=dict(visible=False),yaxis=dict(autorange="reversed",showgrid=False),
        height=300,margin=dict(l=10,r=10,t=55,b=10))
    st.plotly_chart(fig5,use_container_width=True)

    st.markdown("<div class='insight'><b>Research takeaway</b><br>Food safety is a shared responsibility across the food chain. Safe water, hygienic production, proper cooking and storage, chemical-risk management, surveillance, enforceable standards and international cooperation must work together.</div>",unsafe_allow_html=True)
    st.caption("Source: supplied research paper, Food Poisoning Worldwide, especially pages 9–13. WHO global figures refer to 2021; other source figures retain their original reporting scope.")

else:
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">Research Library • Original Academic Project</div>
      <h1>Research Paper</h1>
      <p>Food Poisoning Worldwide: A Global Public Health Perspective on Causes, Disease Burden, Prevention and Control.</p>
    </div>
    """,unsafe_allow_html=True)

    st.markdown("""
    <div class="paper-card">
      <p class="paper-kicker">University Research Project • Global Public Health</p>
      <h1 style="color:#17263b;font-size:34px;margin:4px 0 12px;">Food Poisoning Worldwide</h1>
      <p style="font-size:17px;color:#667587;">A Global Public Health Perspective on Causes, Disease Burden, Prevention and Control</p>
      <hr style="border-color:#d7d9d8">
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:18px;">
        <div><b>Authors</b><br>Bornil Saha (001)<br>Syed Mehedi Hassan (010)<br>Apon Saha (035)</div>
        <div><b>Supervisor</b><br>S.K.M Shadekul Islam</div>
        <div><b>Department</b><br>Accounting</div>
        <div><b>University</b><br>Daffodil International University</div>
      </div>
    </div>
    """,unsafe_allow_html=True)

    sections = {
    "Executive Summary": """
Foodborne disease remains a major global public-health challenge. This research review examines biological and chemical hazards, the resulting health and economic burden, inequalities between regions and population groups, and prevention systems promoted by international institutions. It synthesizes secondary evidence from WHO, FAO, World Bank, CDC, EFSA, ECDC and peer-reviewed research.

WHO's updated global estimates for 2021, published in 2026, cover 42 biological and chemical hazards across 194 Member States. They estimate approximately 866 million illnesses, 1.52 million deaths and 57.1 million disability-adjusted life years (DALYs). These are modelled estimates, not a count of every individually diagnosed case. Diarrhoeal hazards account for most illnesses, while chemical hazards contribute disproportionately to deaths and DALYs. Young children and populations in the African and South-East Asia regions face particularly high burdens.

The review concludes that food safety requires coordinated prevention throughout the food chain: safe water, hygiene, separation of raw and cooked foods, thorough cooking, safe temperature control, chemical-risk management, effective surveillance and enforceable standards.
""",
    "1. Introduction": """
Food safety is fundamental to public health, human well-being and sustainable development. Contaminated food can transmit infectious organisms or expose consumers to hazardous chemicals. Food poisoning, commonly described as foodborne disease, occurs when people consume food or beverages containing harmful bacteria, viruses, parasites, toxins or chemical contaminants.

Contamination may occur at any stage of the food supply chain: primary production, harvesting, processing, transportation, storage, preparation or serving. Unsafe water, poor sanitation, inadequate refrigeration, insufficient cooking, cross-contamination and unhygienic food handling increase microbial risks. Environmental pollution and unsafe agricultural or industrial practices may introduce chemical contaminants.

The burden is not distributed equally. Children under five are particularly vulnerable to severe outcomes, while the African and South-East Asia regions experience especially high burdens in WHO's updated estimates. Food safety should be treated as a shared responsibility across the entire food system.
""",
    "2. Research Questions": """
**RQ1:** Which biological and chemical hazards are responsible for foodborne diseases, and through what pathways do they contribute to the global burden of illness, mortality and disability?

**RQ2:** How does the burden of foodborne diseases vary across geographical regions and vulnerable population groups, and what health, social and economic consequences arise from these inequalities?

**RQ3:** To what extent can evidence-based food-safety interventions, effective surveillance systems and coordinated institutional policies reduce foodborne risks and strengthen global food safety?
""",
    "3. Research Objectives": """
**General objective:** To critically examine foodborne disease as a global public-health challenge by evaluating its major causes, epidemiological patterns, socioeconomic consequences and evidence-based prevention and control strategies.

**Specific objectives:**
- Identify major biological and chemical hazards and examine their contribution to illness, mortality and disability.
- Assess regional differences and disproportionate effects on vulnerable populations.
- Examine health, social and economic consequences of unsafe food.
- Evaluate international food-safety frameworks, surveillance systems and preventive interventions.
- Identify research gaps and propose evidence-based recommendations.
""",
    "4. Literature Review": """
Biological hazards include pathogenic bacteria, viruses and parasites. Important bacterial pathogens include Salmonella, Campylobacter, pathogenic Escherichia coli and Listeria monocytogenes. Norovirus and hepatitis A virus can also spread through contaminated food, unsafe water or infected food handlers.

CDC (2024) estimates approximately 48 million illnesses, 128,000 hospitalizations and 3,000 deaths annually in the United States. Norovirus causes the largest number of illnesses in CDC estimates, while non-typhoidal Salmonella is a leading cause of foodborne mortality. These are US estimates, not global totals.

Chemical hazards include naturally occurring toxic substances and contaminants introduced through environmental pollution, industrial activity, contaminated soil or water, and unsafe production practices. Inorganic arsenic and lead are important examples.

Havelaar et al. (2015) estimated about 600 million illnesses, 420,000 deaths and 33 million DALYs for 2010, covering 31 hazards. WHO's updated 2021 estimates cover 42 hazards and indicate 866 million illnesses, 1.52 million deaths and 57.1 million DALYs.

The World Bank (2019) estimated unsafe food costs low- and middle-income economies approximately US$110 billion annually through lost productivity and medical expenses. EFSA and ECDC (2025) recorded 6,558 foodborne outbreaks in the EU reporting area for 2024.

The FAO/WHO Codex General Principles of Food Hygiene support preventive systems such as HACCP. WHO's Global Strategy for Food Safety 2022–2030 emphasizes stronger national food-control systems, scientific risk assessment and international cooperation. WHO's Five Keys to Safer Food recommend keeping clean, separating raw and cooked foods, cooking thoroughly, keeping food at safe temperatures, and using safe water and raw materials.
""",
    "5. Methodology": """
This study adopts a structured-search narrative literature review design. It synthesizes secondary evidence from peer-reviewed research and authoritative institutional publications. It does not involve laboratory experiments, primary surveys or interviews.

The population is published research and institutional reports on foodborne hazards, disease burden, socioeconomic consequences and prevention. Sources were selected purposively, prioritizing English-language peer-reviewed studies and official reports, mainly from 2010–2026 while retaining earlier landmark research where relevant.

Sources include Google Scholar, PubMed and ScienceDirect, together with official resources from WHO, FAO, World Bank, CDC, EFSA, ECDC and Codex Alimentarius. Extracted information includes publication year, geographical scope, hazard category, affected population, illnesses, deaths, DALYs, outbreak counts, hospitalizations, economic estimates and recommended prevention measures.

The evidence is analyzed through descriptive comparison and thematic synthesis. The themes are hazard type, geography, population group, health outcome and prevention approach. Illnesses, deaths and DALYs are examined separately because each measures a different dimension of burden.

**Methodological transparency:** This is a narrative review, not a registered systematic review. A complete reproducible search log, formal screening flow diagram and meta-analysis were not conducted. It does not claim exhaustive coverage or statistical pooling.
""",
    "6. Data Collection": """
Only secondary information is used: published research articles, global burden estimates, national and regional surveillance reports, and international food-safety guidelines. The collection process involves identifying relevant sources, screening titles and abstracts, reviewing available full texts, and extracting information relevant to the research questions.

Major global estimates are checked against WHO publications and associated peer-reviewed research. National and regional statistics remain within their original reporting scope. Modelled estimates are identified as such.
""",
    "7. Data Analysis": """
The evidence is analyzed through descriptive comparison and thematic synthesis. Biological and chemical hazards are classified according to sources, transmission pathways and health consequences. Illnesses, deaths and DALYs are examined separately. Regional and age-related differences are reviewed to identify unequal risks. Economic estimates are interpreted in light of reporting periods, valuation methods and geographical coverage.

The analysis avoids combining estimates with incompatible definitions or methods. It also avoids inferring that a particular intervention caused a reduction in disease unless the underlying research supports that conclusion.
""",
    "8. Results and Discussion": """
WHO's updated assessment for 2021 estimated approximately **866 million illnesses, 1.52 million deaths and 57.1 million DALYs** across 42 hazards in 194 Member States. These figures are modelled estimates with uncertainty intervals, not directly counted cases.

The CDC estimates 48 million illnesses, 128,000 hospitalizations and 3,000 deaths annually in the United States. EFSA–ECDC recorded 6,558 foodborne outbreaks in the EU reporting area in 2024. The World Bank estimated an annual cost of approximately US$110 billion in low- and middle-income economies.

Diarrhoeal foodborne hazards accounted for most illnesses, while chemical hazards contributed disproportionately to deaths and DALYs. The African and South-East Asia regions carried the greatest burden in WHO's updated estimates. Children under five had markedly higher incidence and DALY rates than older populations. Older adults, pregnant women and people with weakened immune systems may also face increased risk of severe outcomes.

Foodborne disease reduces workforce participation, disrupts household income, increases medical expenditure and can damage confidence in food businesses and trade. Surveillance systems help identify pathogens, trace contamination sources and guide outbreak responses.

**Policy implications:** Households and food handlers need practical hygiene and temperature-control guidance. Food businesses need preventive systems, traceability and staff training. Governments need risk-based inspection, laboratory capacity, outbreak coordination and monitoring of chemical contaminants. International institutions can support common standards, technical assistance and comparable reporting.
""",
    "9. Limitations and Future Work": """
**Limitations**
- Foodborne illness is underreported, particularly where diagnostic and surveillance capacity is limited.
- Countries use different case definitions and reporting procedures, limiting direct comparisons.
- Global estimates depend on available data, attribution assumptions and statistical modelling.
- The narrative review may not capture every relevant publication because of selected databases and an English-language focus.
- The study uses no primary data or meta-analysis and cannot establish the causal effectiveness of individual interventions.

**Future research priorities**
- Strengthen routine outbreak reporting, laboratory diagnosis and national surveillance.
- Investigate contamination risks in street food, drinking water, fresh produce and cold-chain storage.
- Expand monitoring of arsenic, lead and other chemical contaminants in food and water.
- Evaluate food-handler training through observed practices and measurable health outcomes.
- Study how climate change, environmental conditions and antimicrobial resistance affect food safety.
""",
    "10. Conclusion": """
Foodborne disease remains a major global public-health challenge with consequences for health, livelihoods and economic development. Evidence from WHO and peer-reviewed research shows that biological hazards cause most foodborne illnesses, while chemical hazards contribute a substantial share of deaths and healthy life-years lost. The burden is unequal: children under five and populations in the African and South-East Asia regions face particularly high risks.

Food safety cannot be secured through consumer behaviour alone. Safe water, hygienic production, proper cooking and storage, chemical-risk management, laboratory surveillance, effective regulation and international cooperation must work together. WHO's Five Keys, Codex hygiene principles, HACCP-based controls and One Health collaboration provide complementary foundations for action.

Ultimately, reducing foodborne disease requires sustained investment and shared responsibility among households, food handlers, producers, businesses, regulators and public-health institutions.
"""
    }

    st.markdown("<div class='paper-card'><p class='paper-kicker'>Read the research</p><h2 style='margin-top:0'>Research contents</h2><p>Choose a chapter below to explore the paper. The complete original PDF is also available at the end of this section.</p></div>",unsafe_allow_html=True)
    for title, body in sections.items():
        with st.expander(title, expanded=(title=="Executive Summary")):
            st.markdown(body)

    st.markdown("<div class='paper-card'><h2>Selected evidence tables</h2><p>Figures below retain their original reporting scope and are not combined into a single total.</p></div>",unsafe_allow_html=True)
    st.dataframe(source_data,use_container_width=True,hide_index=True)
    st.dataframe(hazards,use_container_width=True,hide_index=True)

    st.markdown("<div class='paper-card'><h2>11. References</h2><ol><li>CDC (2024). Estimates of foodborne illness in the United States. <a href='https://www.cdc.gov/food-safety/data-research/facts-stats/'>CDC</a></li><li>EFSA & ECDC (2025). The European Union One Health 2024 Zoonoses Report. <a href='https://doi.org/10.2903/j.efsa.2025.9759'>DOI</a></li><li>FAO/WHO Codex Alimentarius Commission (2022). General principles of food hygiene.</li><li>Havelaar et al. (2015). Global estimates and regional comparisons of the burden of foodborne disease in 2010. <a href='https://doi.org/10.1371/journal.pmed.1001923'>PLOS Medicine</a></li><li>World Bank (2019). The Safe Food Imperative. <a href='https://doi.org/10.1596/978-1-4648-1345-0'>DOI</a></li><li>WHO (2006). Five Keys to Safer Food. <a href='https://www.who.int/publications/i/item/9789241594639'>WHO</a></li><li>WHO (2022). Global Strategy for Food Safety 2022–2030. <a href='https://www.who.int/publications/i/item/9789240057685'>WHO</a></li><li>WHO (2026). Estimates of the global burden of foodborne diseases 2000–2021: Key findings.</li><li>Snyder (2019). Literature review as a research methodology. <a href='https://doi.org/10.1016/j.jbusres.2019.07.039'>DOI</a></li><li>Baethge et al. (2019). SANRA—a scale for the quality assessment of narrative review articles. <a href='https://doi.org/10.1186/s41073-019-0064-8'>DOI</a></li></ol><p><b>Verification note:</b> The supplied paper itself advises checking the full bibliographic record for the 2026 WHO report and associated Lancet article against the final publisher record before formal submission.</p></div>",unsafe_allow_html=True)

    pdf_path = Path(__file__).parent / "Food_Poisoning_Worldwide_Research.pdf"
    st.markdown("<div class='paper-card'><h2>Original research paper</h2><p>Open or download the complete 15-page PDF supplied for this project.</p></div>",unsafe_allow_html=True)
    if pdf_path.exists():
        pdf_bytes = pdf_path.read_bytes()
        st.download_button("⬇ Download original research PDF",data=pdf_bytes,
                           file_name="Food_Poisoning_Worldwide_Research.pdf",
                           mime="application/pdf",use_container_width=True)
        encoded = base64.b64encode(pdf_bytes).decode("utf-8")
        st.markdown(f'<iframe src="data:application/pdf;base64,{encoded}" width="100%" height="850" style="border:1px solid #2a4056;border-radius:14px;background:white;"></iframe>',unsafe_allow_html=True)
    else:
        st.warning("Original PDF not found. Place Food_Poisoning_Worldwide_Research.pdf in the same folder as app.py.")

st.markdown("<hr><div style='text-align:center;color:#8292a5;font-size:11px;padding:12px'>FOOD POISONING WORLDWIDE • GLOBAL PUBLIC HEALTH RESEARCH PORTAL<br>Academic companion website • Secondary evidence only</div>",unsafe_allow_html=True)
