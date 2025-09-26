# app.py
import streamlit as st
from PIL import Image

# ------------------------------
# TITRE & INTRODUCTION
# ------------------------------
st.title("🌍 UrbanVoice - Impact du trafic et de la météo sur la qualité de l’air")
st.markdown("""
Cette application analyse l’évolution de la pollution (NO₂, PM10) dans le métro parisien,
en fonction du **trafic** et des **conditions météorologiques**, puis applique du Machine Learning
(RandomForest & GradientBoosting) pour évaluer leur influence.
""")

# ------------------------------
# EXPLORATION DES DONNÉES
# ------------------------------
st.header("🔎 Exploration des données")

# --- Corrélations pollution-météo
st.subheader("Corrélations pollution - météo")
corr_img = Image.open("figures/corr_pollution_meteo.png")
st.image(corr_img, caption="Corrélations pollution - météo")
st.markdown("""
👉 On observe que :  
- L’**humidité** et le **vent** sont les facteurs météo les plus liés aux variations des polluants.  
- La **température** joue un rôle plus secondaire.  
""")

# --- Corrélations entre polluants
st.subheader("Corrélation entre polluants (NO₂, PM10, PM2.5)")
st.image("figures/corr_polluants.png", caption="Corrélations entre NO₂, PM10 et PM2.5")
st.markdown("""
👉 Résultats :  
- **PM10 et PM2.5** sont très fortement corrélés (**corrélation ≈ 0.9**), indiquant des sources communes (trafic, poussières).  
- **NO₂** est beaucoup moins corrélé avec ces particules → il provient surtout de la combustion et du trafic motorisé.  
""")

# --- Relations directes
st.subheader("Relations directes")
col1, col2 = st.columns(2)
with col1:
    st.image("figures/NO2_vs_temperature.png", caption="Relation NO₂ - Température")
with col2:
    st.image("figures/PM10_vs_vent.png", caption="Relation PM10 - Vitesse du vent")

# ------------------------------
# EVOLUTION ANNUELLE
# ------------------------------
st.header("📈 Évolution annuelle par station")
st.image("figures/pollution_NO2_par_station.png", caption="Évolution annuelle du NO₂ par station")
st.image("figures/pollution_PM10_par_station.png", caption="Évolution annuelle du PM10 par station")
st.markdown("""
👉 On remarque une **tendance générale à la baisse** des concentrations de NO₂ et PM10 entre 2013 et 2020,  
signe que les politiques publiques (zones à faibles émissions, modernisation du métro, etc.) commencent à porter leurs fruits.
""")

# ------------------------------
# MACHINE LEARNING
# ------------------------------
st.header("🤖 Résultats Machine Learning")

st.markdown("### Importance des variables (RandomForest vs GradientBoosting)")
col1, col2 = st.columns(2)
with col1:
    st.image("figures/feature_importance_NO2_RandomForest.png", caption="Importance des variables - NO₂ (RF)")
    st.image("figures/feature_importance_PM10_RandomForest.png", caption="Importance des variables - PM10 (RF)")
with col2:
    st.image("figures/feature_importance_NO2_GradientBoosting.png", caption="Importance des variables - NO₂ (GB)")
    st.image("figures/feature_importance_PM10_GradientBoosting.png", caption="Importance des variables - PM10 (GB)")

st.markdown("""
👉 Analyse :  
- Pour **NO₂**, les variables météo dominent, le **trafic n’apparaît pas comme principal facteur explicatif** (probablement car la ventilation et l’accumulation dans le métro modifient les niveaux).  
- Pour **PM10**, les précipitations et la température sont des facteurs importants (pluie = nettoyage de l’air, température = réactions chimiques).
""")

st.markdown("### Prédit vs Réel")
col1, col2 = st.columns(2)
with col1:
    st.image("figures/pred_vs_real_NO2_RandomForest.png", caption="NO₂ - RF")
    st.image("figures/pred_vs_real_PM10_RandomForest.png", caption="PM10 - RF")
with col2:
    st.image("figures/pred_vs_real_NO2_GradientBoosting.png", caption="NO₂ - GB")
    st.image("figures/pred_vs_real_PM10_GradientBoosting.png", caption="PM10 - GB")

st.markdown("""
**Scores obtenus :**

- **NO₂**
  - RandomForest : RMSE = 1.79, R² = 0.05
  - GradientBoosting : RMSE = 3.30, R² = -2.23

- **PM10**
  - RandomForest : RMSE = 14.19, R² = 0.44
  - GradientBoosting : RMSE = 14.07, R² = 0.45
""")

# ------------------------------
# CONCLUSION
# ------------------------------
st.header("✅ Conclusion & Recommandations")
st.markdown("""
- La pollution **NO₂ et PM10 a diminué entre 2013 et 2020**, surtout grâce aux politiques publiques.  
- Les **facteurs météo (vent, humidité, précipitations)** ont un **impact direct** sur les niveaux de pollution dans le métro.  
- Le **PM10 est mieux prédit que le NO₂** par nos modèles, probablement car NO₂ dépend de phénomènes plus complexes (trafic, ventilation, réactions chimiques).

### Solutions possibles :
- **Réduire le trafic motorisé** autour et dans les stations → encourager transports propres.  
- **Améliorer la ventilation** dans les stations pour limiter l’accumulation des particules.  
- **Surveiller les conditions météo** (précipitations, vent) pour anticiper les pics.  
- **Renforcer les politiques publiques** de réduction des émissions et modernisation du matériel roulant.
""")
#streamlit run utils/app.py