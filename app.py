import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# ==============================================================================
# CONFIGURACIÓN DE PÁGINA
# ==============================================================================
st.set_page_config(
    page_title="SOC NovaTech · Analítica de Riesgo ante Phishing",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Paleta Cyber-SOC (Rosa neón, Lila eléctrico y Cian)
BG_APP = "#0D0A14"
BG_CARD = "#171226"
COLOR_CRITICO = "#FF2A85"     # Rosa neón / alerta de riesgo
COLOR_SEGURO = "#00F5D4"      # Cian cibernético / entorno protegido
COLOR_LILA = "#B565FF"        # Lila / violeta acento
COLOR_TEXTO = "#F3EFFF"
COLOR_SUBTEXTO = "#A99EC9"
plt.rcParams["axes.titlecolor"] = "#FFFFFF"
plt.rcParams["text.color"] = "#FFFFFF"

# ==============================================================================
# ESTILOS CSS PERSONALIZADOS (Look de Página Web Cyber-SOC)
# ==============================================================================
st.markdown(f"""
<style>
    /* Fondo general y tipografía */
    .stApp {{
        background: radial-gradient(circle at top right, #1F1338 0%, {BG_APP} 55%);
        color: {COLOR_TEXTO};
    }}
    section[data-testid="stSidebar"] {{
        background-color: #120E1F;
        border-right: 1px solid rgba(181, 101, 255, 0.25);
    }}

    /* Banner Hero tipo Web */
    .hero-banner {{
        background: linear-gradient(135deg, rgba(255, 42, 133, 0.16) 0%, rgba(181, 101, 255, 0.18) 50%, rgba(0, 245, 212, 0.10) 100%);
        border: 1px solid rgba(255, 42, 133, 0.45);
        border-radius: 16px;
        padding: 24px 28px;
        margin-bottom: 22px;
        box-shadow: 0 8px 32px rgba(255, 42, 133, 0.12);
    }}
    .hero-badge {{
        display: inline-block;
        background: rgba(255, 42, 133, 0.22);
        color: #FF75B5;
        border: 1px solid #FF2A85;
        border-radius: 999px;
        padding: 4px 14px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 10px;
    }}
    .hero-title {{
        font-size: 2rem;
        font-weight: 800;
        margin: 0 0 8px 0;
        background: linear-gradient(90deg, #FFFFFF 0%, #FF85C0 55%, #C77DFF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    .hero-sub {{
        color: #D6CCF0;
        font-size: 0.98rem;
        margin: 0;
        line-height: 1.5;
    }}

    /* Tarjetas KPI personalizadas */
    .kpi-card {{
        background: {BG_CARD};
        border-radius: 14px;
        padding: 18px 20px;
        border: 1px solid rgba(181, 101, 255, 0.25);
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.35);
        transition: transform 0.2s ease;
    }}
    .kpi-card:hover {{
        transform: translateY(-3px);
        border-color: {COLOR_CRITICO};
    }}
    .kpi-label {{
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        color: {COLOR_SUBTEXTO};
        margin-bottom: 6px;
    }}
    .kpi-value {{
        font-size: 1.85rem;
        font-weight: 800;
        color: #FFFFFF;
        margin-bottom: 6px;
    }}
    .kpi-delta-bad {{
        display: inline-block;
        background: rgba(255, 42, 133, 0.18);
        color: #FF6BAE;
        padding: 3px 10px;
        border-radius: 8px;
        font-size: 0.8rem;
        font-weight: 600;
    }}
    .kpi-delta-ok {{
        display: inline-block;
        background: rgba(0, 245, 212, 0.15);
        color: #00F5D4;
        padding: 3px 10px;
        border-radius: 8px;
        font-size: 0.8rem;
        font-weight: 600;
    }}

    /* Cajas de contenido / secciones */
    .cyber-box {{
        background: {BG_CARD};
        border-left: 4px solid {COLOR_LILA};
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 16px;
    }}
    .cyber-box-pink {{
        background: {BG_CARD};
        border-left: 4px solid {COLOR_CRITICO};
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 16px;
    }}
    .cyber-box-cyan {{
        background: {BG_CARD};
        border-left: 4px solid {COLOR_SEGURO};
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 16px;
    }}

    /* Pestañas estilo barra de navegación */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 10px;
        background-color: rgba(23, 18, 38, 0.85);
        padding: 8px;
        border-radius: 12px;
        border: 1px solid rgba(181, 101, 255, 0.2);
    }}
    .stTabs [data-baseweb="tab"] {{
        border-radius: 8px;
        padding: 10px 18px;
        color: {COLOR_SUBTEXTO};
        font-weight: 600;
    }}
    .stTabs [aria-selected="true"] {{
        background: linear-gradient(90deg, rgba(255, 42, 133, 0.28), rgba(181, 101, 255, 0.28)) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(255, 42, 133, 0.5);
    }}
</style>
""", unsafe_allow_html=True)

# Estilo oscuro limpio para Matplotlib (sin ruido visual)
def estilizar_ax(ax):
    ax.set_facecolor(BG_CARD)
    ax.figure.set_facecolor(BG_CARD)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#3B3054')
    ax.spines['bottom'].set_color('#3B3054')
    ax.tick_params(colors=COLOR_SUBTEXTO, labelsize=9)
    ax.xaxis.label.set_color(COLOR_TEXTO)
    ax.yaxis.label.set_color(COLOR_TEXTO)
    ax.title.set_color('#FFFFFF')
    ax.grid(True, linestyle='--', alpha=0.15, color='#B565FF')

# ==============================================================================
# CARGA DE DATOS
# ==============================================================================
@st.cache_data
def cargar_datos():
    df_raw = pd.read_csv("phishing_iloveyou_raw.csv")
    df_clean = pd.read_csv("phishing_iloveyou_clean.csv")
    df_seg = pd.read_csv("phishing_iloveyou_segmentado.csv")
    return df_raw, df_clean, df_seg

df_raw, df_clean, df_seg = cargar_datos()

# Renombrar etiqueta de cluster para enfatizar el caso propio (NovaTech México)
df_seg["segmento_riesgo"] = df_seg["segmento_riesgo"].replace({
    "Perfil Crítico (Tipo ILOVEYOU)": "Perfil Crítico (Alta Exposición)"
})

# ==============================================================================
# BARRA LATERAL: PANEL DE CONTROL SOC (U6)
# ==============================================================================
st.sidebar.markdown("## 🛡️ SOC · NovaTech México")
st.sidebar.caption("Monitoreo interno de correos señuelo con adjuntos maliciosos")

deptos = st.sidebar.multiselect(
    "🏢 Departamento:",
    options=sorted(df_seg["departamento"].unique()),
    default=sorted(df_seg["departamento"].unique())
)

senuelos = st.sidebar.multiselect(
    "🎣 Vector / Señuelo empleado:",
    options=sorted(df_seg["senuelo_usado"].unique()),
    default=sorted(df_seg["senuelo_usado"].unique())
)

cap_filtro = st.sidebar.radio(
    "🎓 Capacitación previa (6 meses):",
    options=["Todos", "Si", "No"],
    index=0
)

df_filtrado = df_seg[
    (df_seg["departamento"].isin(deptos)) &
    (df_seg["senuelo_usado"].isin(senuelos))
]
if cap_filtro != "Todos":
    df_filtrado = df_filtrado[df_filtrado["capacitacion_previa"] == cap_filtro]

if df_filtrado.empty:
    st.warning("⚠️ No hay registros con esa combinación de filtros. Selecciona al menos una opción en cada filtro.")
    st.stop()

st.sidebar.markdown("---")
st.sidebar.info("📌 **Proyecto Final INC-2505**\n\nAnálisis y Exploración de Datos · Caso NovaTech México")

# ==============================================================================
# HERO BANNER SUPERIOR (STORYTELLING)
# ==============================================================================
st.markdown("""
<div class="hero-banner">
    <div class="hero-badge">🛡️ THREAT ANALYTICS · CASO DE ESTUDIO NOVATECH MÉXICO</div>
    <h1 class="hero-title">Evaluación de Riesgo e Impacto Económico ante Phishing con Adjuntos</h1>
    <p class="hero-sub">
        <strong>Pregunta de decisión:</strong> ¿Qué factores de exposición y perfiles de usuarios determinan una mayor vulnerabilidad
        ante correos señuelo con carga maliciosa en <em>NovaTech México</em>, y dónde debe priorizarse la capacitación para reducir el impacto económico?
    </p>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# FRANJA DE KPIs EJECUTIVOS (TARJETAS WEB)
# ==============================================================================
tasa_infeccion = (df_filtrado["abrio_adjunto"] == "Si").mean() * 100
vuln_promedio = df_filtrado["puntaje_vulnerabilidad"].mean()
tiempo_mediano = df_filtrado["tiempo_reaccion_seg"].median()
impacto_total = df_filtrado["impacto_economico_mxn"].sum()

diff_tasa = tasa_infeccion - 20
diff_vuln = vuln_promedio - 50
diff_tiempo = tiempo_mediano - 55

k1, k2, k3, k4 = st.columns(4)

with k1:
    clase_d1 = "kpi-delta-bad" if diff_tasa > 0 else "kpi-delta-ok"
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🦠 Tasa de Ejecución del Señuelo</div>
        <div class="kpi-value">{tasa_infeccion:.1f}%</div>
        <div class="{clase_d1}">{diff_tasa:+.1f}% vs meta (20%)</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    clase_d2 = "kpi-delta-bad" if diff_vuln > 0 else "kpi-delta-ok"
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🎯 Vulnerabilidad Promedio</div>
        <div class="kpi-value">{vuln_promedio:.1f} <span style="font-size:1rem;color:#A99EC9">/ 100 pts</span></div>
        <div class="{clase_d2}">{diff_vuln:+.1f} pts vs umbral (50)</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    clase_d3 = "kpi-delta-bad" if diff_tiempo > 0 else "kpi-delta-ok"
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">⏱️ Tiempo Mediano de Reacción</div>
        <div class="kpi-value">{tiempo_mediano:.1f} seg</div>
        <div class="{clase_d3}">{diff_tiempo:+.1f} s vs meta (55 s)</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">💸 Impacto Económico Potencial</div>
        <div class="kpi-value">${impacto_total:,.0f}</div>
        <div class="kpi-delta-ok" style="background:rgba(181,101,255,0.2);color:#D9A7FF;">MXN · {len(df_filtrado)} eventos</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==============================================================================
# NAVEGACIÓN POR PESTAÑAS (U1 - U6)
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "🧬 1. Contexto y Limpieza (U1-U3)",
    "📊 2. Exploración Descriptiva (U2)",
    "📐 3. Inferencia Estadística (U4)",
    "🎯 4. Segmentación K-means y Acción (U5-U6)"
])

# ------------------------------------------------------------------------------
# TAB 1: CONTEXTO, ÉTICA Y LIMPIEZA ANTES VS DESPUÉS (U1 y U3)
# ------------------------------------------------------------------------------
with tab1:
    st.subheader("Situación Analizada y Protocolo Ético (U1)")
    col_ctx1, col_ctx2 = st.columns([1.35, 1])
    with col_ctx1:
        st.markdown("""
        <div class="cyber-box-pink">
            <h4 style="margin-top:0;color:#FF75B5;">💌 Caso Propio: NovaTech México (Antecedente Técnico: ILOVEYOU)</h4>
            <p style="margin-bottom:0;color:#E6DDFC;">
                En este estudio propio analizamos <strong>350 eventos simulados</strong> de respuesta interna en <em>NovaTech México</em>
                ante correos señuelo con adjuntos maliciosos. Como antecedente técnico, el histórico gusano <em>ILOVEYOU</em> (2000)
                demostró que un simple correo con asunto llamativo y un script adjunto puede causar pérdidas millonarias al sobrescribir
                archivos locales (<code>.jpg</code>, <code>.mp3</code>) y comprometer credenciales empresariales.
            </p>
        </div>
        <div class="cyber-box">
            <h4 style="margin-top:0;color:#C77DFF;">🔒 Protocolo Ético y de Privacidad</h4>
            <ul style="margin-bottom:0;color:#E6DDFC;">
                <li><strong>Transparencia de fuente:</strong> Dataset 100% sintético generado con fines académicos; no expone datos reales filtrados.</li>
                <li><strong>Anonimización:</strong> Registros identificados únicamente con ID técnico (<code>EVT-001</code> a <code>EVT-350</code>).</li>
                <li><strong>Seguridad operativa:</strong> No se crea ni ejecuta malware real; el enfoque es puramente estadístico y preventivo.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_ctx2:
        st.markdown("#### 🗂️ Diccionario de Variables")
        tipos_df = pd.DataFrame({
            "Variable": [
                "departamento / senuelo_usado",
                "capacitacion_previa / abrio_adjunto",
                "horas_capacitacion",
                "tiempo_reaccion_seg",
                "puntaje_vulnerabilidad",
                "impacto_economico_mxn"
            ],
            "Tipo": [
                "Categórica nominal",
                "Categórica binaria",
                "Numérica continua",
                "Numérica continua",
                "Numérica continua",
                "Numérica continua"
            ]
        })
        st.dataframe(tipos_df, use_container_width=True, hide_index=True)

    st.markdown("#### 🔍 Muestra del Dataset Protegido (Columnas reales del CSV)")
    st.caption("Los datos personales (nombres y correos) se excluyen del CSV analítico; cada registro se vincula únicamente mediante su ID técnico (`id_evento`).")
    st.dataframe(
        df_clean[["id_evento", "departamento", "capacitacion_previa", "senuelo_usado", "abrio_adjunto", "horas_capacitacion", "tiempo_reaccion_seg", "puntaje_vulnerabilidad", "impacto_economico_mxn"]].head(5),
        use_container_width=True,
        hide_index=True
    )
    st.subheader("Preparación y Limpieza de Datos: Antes vs. Después (U3)")
    st.markdown(
        "Se aplicaron **tres técnicas justificadas**: **1) Imputación por mediana** (18 nulos en tiempo y 16 en vulnerabilidad, "
        "robusta frente a colas largas), **2) Capping / Winsorización con regla de Tukey (IQR)** para acotar valores extremos sin "
        "eliminar eventos, y **3) Estandarización Z-score** para equilibrar escalas antes de ejecutar K-means."
    )
    comp_limpieza = pd.DataFrame({
        "Métrica Evaluada": [
            "Media Tiempo Reacción (s)",
            "Desv. Est. Tiempo (s)",
            "Máximo Tiempo (s)",
            "Media Impacto (MXN)",
            "Máximo Impacto (MXN)"
        ],
        "Antes (Dataset Crudo)": [
            round(df_raw["tiempo_reaccion_seg"].mean(), 2),
            round(df_raw["tiempo_reaccion_seg"].std(), 2),
            round(df_raw["tiempo_reaccion_seg"].max(), 2),
            round(df_raw["impacto_economico_mxn"].mean(), 2),
            round(df_raw["impacto_economico_mxn"].max(), 2),
        ],
        "Después (Dataset Limpio)": [
            round(df_clean["tiempo_reaccion_seg"].mean(), 2),
            round(df_clean["tiempo_reaccion_seg"].std(), 2),
            round(df_clean["tiempo_reaccion_seg"].max(), 2),
            round(df_clean["impacto_economico_mxn"].mean(), 2),
            round(df_clean["impacto_economico_mxn"].max(), 2),
        ]
    })
    st.dataframe(comp_limpieza, use_container_width=True, hide_index=True)

# ------------------------------------------------------------------------------
# TAB 2: ESTADÍSTICA DESCRIPTIVA Y EXPLORATORIA (U2)
# ------------------------------------------------------------------------------
with tab2:
    st.subheader("Hallazgo U2: Los usuarios sin capacitación tardan 65% más en detectar el correo trampa")
    c_desc1, c_desc2 = st.columns(2)

    with c_desc1:
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        estilizar_ax(ax1)
        sns.histplot(df_filtrado["tiempo_reaccion_seg"], kde=True, color=COLOR_LILA, alpha=0.65, ax=ax1)
        med_val = df_filtrado["tiempo_reaccion_seg"].median()
        ax1.axvline(med_val, color=COLOR_CRITICO, linestyle="--", linewidth=2.2, label=f"Mediana: {med_val:.1f} s")
        ax1.set_title("Distribución del Tiempo de Reacción (Datos Limpios)", fontweight="bold", loc="left", fontsize=11)
        ax1.set_xlabel("Tiempo de reacción (segundos)")
        ax1.set_ylabel("Frecuencia de eventos")
        leg1 = ax1.legend(frameon=True, facecolor=BG_APP, edgecolor=COLOR_CRITICO)
        for text in leg1.get_texts():
            text.set_color("#FFFFFF")
        st.pyplot(fig1)

    with c_desc2:
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        estilizar_ax(ax2)
        paleta = {"No": COLOR_CRITICO, "Si": COLOR_SEGURO}
        sns.boxplot(
            data=df_filtrado, x="capacitacion_previa", y="tiempo_reaccion_seg",
            palette=paleta, ax=ax2, width=0.45
        )
        ax2.set_title("Sin capacitación aumenta y se dispersa el tiempo de respuesta", fontweight="bold", loc="left", fontsize=11)
        ax2.set_xlabel("¿Tuvo capacitación previa?")
        ax2.set_ylabel("Tiempo de reacción (segundos)")
        st.pyplot(fig2)

    st.markdown("#### 🔍 Detección de Anomalías mediante Regla de Tukey (IQR — Dataset Crudo)")
    tukey_df = pd.DataFrame({
        "Variable Analizada": ["tiempo_reaccion_seg", "impacto_economico_mxn"],
        "Q1 (25%)": [44.98, 2309.14],
        "Q3 (75%)": [83.13, 28802.28],
        "IQR (Q3 - Q1)": [38.15, 26493.14],
        "Límite Superior (Q3 + 1.5·IQR)": ["140.35 seg", "$68,541.99 MXN"],
        "Anomalías Detectadas": ["5 eventos extremos (hasta 380 s)", "5 eventos extremos (hasta $124,000 MXN)"]
    })
    st.dataframe(tukey_df, use_container_width=True, hide_index=True)

    st.markdown("#### 📋 Comparativa por Departamento (Vista Filtrada)")
    tabla_depto = df_filtrado.groupby("departamento").agg(
    Eventos=("id_evento", "count"),
    Media_Vulnerabilidad=("puntaje_vulnerabilidad", "mean"),
    Mediana_Tiempo_s=("tiempo_reaccion_seg", "median"),
    DesvEst_Tiempo_s=("tiempo_reaccion_seg", "std"),
    Rango_Tiempo_s=("tiempo_reaccion_seg", lambda x: x.max() - x.min()),
    Impacto_Total_MXN=("impacto_economico_mxn", "sum")
).round(2).reset_index()
    st.dataframe(tabla_depto, use_container_width=True, hide_index=True)

# ------------------------------------------------------------------------------
# TAB 3: ANÁLISIS INFERENCIAL (U4)
# ------------------------------------------------------------------------------
with tab3:
    st.subheader("Hallazgo U4: La capacitación reduce significativamente el índice de vulnerabilidad")

    g_no = df_seg[df_seg["capacitacion_previa"] == "No"]["puntaje_vulnerabilidad"]
    g_si = df_seg[df_seg["capacitacion_previa"] == "Si"]["puntaje_vulnerabilidad"]
    t_res = stats.ttest_ind(g_no, g_si, equal_var=False)
    ic = t_res.confidence_interval(0.95)
    reg = stats.linregress(df_seg["horas_capacitacion"], df_seg["puntaje_vulnerabilidad"])

    col_inf1, col_inf2 = st.columns(2)
    with col_inf1:
        st.markdown(f"""
        <div class="cyber-box-cyan">
            <h4 style="margin-top:0;color:{COLOR_SEGURO};">1. Prueba t de Student (IC 95%)</h4>
            <ul style="color:#E6DDFC;">
                <li><strong>Hipótesis:</strong> H₀: μ_No = μ_Si &nbsp;|&nbsp; H₁: μ_No &gt; μ_Si</li>
                <li><strong>Media Sin Capacitación:</strong> {g_no.mean():.2f} pts &nbsp;|&nbsp; <strong>Con Capacitación:</strong> {g_si.mean():.2f} pts</li>
                <li><strong>Supuestos:</strong> Normalidad verificada (Shapiro p &gt; 0.70) y varianzas desiguales controladas con prueba <em>t</em> de Welch.</li>
                <li><strong>Diferencia de medias:</strong> +{g_no.mean() - g_si.mean():.2f} pts (IC 95%: <strong>[{ic.low:.2f}, {ic.high:.2f}]</strong>)</li>
                <li><strong>Estadístico t:</strong> <code>{t_res.statistic:.2f}</code> &nbsp;|&nbsp; <strong>Valor p:</strong> <code>{t_res.pvalue:.2e}</code></li>
            </ul>
            <p style="margin-bottom:0;color:{COLOR_SEGURO};font-weight:600;">
                ✔ Con p &lt; 0.001 rechazamos H₀: la diferencia es estadísticamente significativa.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col_inf2:
        st.markdown(f"""
        <div class="cyber-box">
            <h4 style="margin-top:0;color:#C77DFF;">2. Regresión Lineal y Correlación de Pearson</h4>
            <ul style="color:#E6DDFC;">
                <li><strong>Modelo:</strong> Vulnerabilidad = {reg.intercept:.2f} {reg.slope:.2f} · Horas</li>
                <li><strong>Pearson (r):</strong> <code>{reg.rvalue:.4f}</code> (correlación negativa fuerte)</li>
                <li><strong>Determinación (R²):</strong> <code>{reg.rvalue**2:.4f}</code> (explica 71.5% de la variabilidad)</li>
            </ul>
            <p style="margin-bottom:0;color:#FF9ECA;font-size:0.9rem;">
                ⚠️ <strong>Limitación:</strong> Correlación no implica causalidad absoluta; influyen también la experiencia técnica y políticas internas del área.
            </p>
        </div>
        """, unsafe_allow_html=True)

    fig3, ax3 = plt.subplots(figsize=(9, 3.8))
    sns.regplot(
        data=df_filtrado, x="horas_capacitacion", y="puntaje_vulnerabilidad",
        scatter_kws={"alpha": 0.65, "color": COLOR_SEGURO, "s": 42},
        line_kws={"color": COLOR_CRITICO, "linewidth": 2.5},
        ax=ax3
    )
    estilizar_ax(ax3)
    ax3.set_title("Cada hora adicional de capacitación reduce ~4.23 puntos el índice de vulnerabilidad", fontweight="bold", loc="left", fontsize=11)
    ax3.set_xlabel("Horas de capacitación acumulada")
    ax3.set_ylabel("Puntaje de vulnerabilidad (0-100)")
    st.pyplot(fig3)

# ------------------------------------------------------------------------------
# TAB 4: SEGMENTACIÓN K-MEANS Y DECISIÓN EJECUTIVA (U5 y U6)
# ------------------------------------------------------------------------------
with tab4:
    st.subheader("Hallazgo U5: K-means (k=2, Silueta = 0.438) separa dos perfiles claros de riesgo")

    col_km1, col_km2 = st.columns([1.35, 1])
    with col_km1:
        fig4, ax4 = plt.subplots(figsize=(6.5, 4.2))
        estilizar_ax(ax4)
        colores_seg = {
            "Perfil Crítico (Alta Exposición)": COLOR_CRITICO,
            "Perfil Preventivo (Respuesta Ágil)": COLOR_SEGURO
        }
        for seg_nombre, grupo in df_filtrado.groupby("segmento_riesgo"):
            ax4.scatter(
                grupo["tiempo_reaccion_seg"],
                grupo["impacto_economico_mxn"],
                label=seg_nombre,
                color=colores_seg[seg_nombre],
                alpha=0.8,
                s=55,
                edgecolors="#0D0A14",
                linewidth=0.5
            )
        ax4.set_title("El Perfil Crítico concentra reacciones lentas y pérdidas > $25,000 MXN", fontweight="bold", loc="left", fontsize=11)
        ax4.set_xlabel("Tiempo de reacción (segundos)")
        ax4.set_ylabel("Impacto económico potencial (MXN)")
        leg4 = ax4.legend(frameon=True, facecolor=BG_APP, edgecolor=COLOR_LILA)
        for text in leg4.get_texts():
            text.set_color("#FFFFFF")
        st.pyplot(fig4)

    with col_km2:
        st.markdown("#### 📐 Selección de *k* por Coeficiente de Silueta")
        sil_df = pd.DataFrame({
            "Clusters (k)": ["k = 2 (Óptimo)", "k = 3", "k = 4", "k = 5"],
            "Coeficiente Silueta": [0.4380, 0.4028, 0.3561, 0.3787]
        })
        st.dataframe(sil_df, use_container_width=True, hide_index=True)
        st.caption("Se eligió k=2 al maximizar la separación y cohesión entre clusters (0.4380).")

    st.markdown("### 🚀 Plan de Acción Diferenciado por Segmento (Decisión Directiva · U6)")
    rec1, rec2 = st.columns(2)
    with rec1:
        st.markdown(f"""
        <div class="cyber-box-pink">
            <h4 style="margin-top:0;color:{COLOR_CRITICO};">🚨 1. Perfil Crítico (Alta Exposición) — Prioridad Alta</h4>
            <ul style="margin-bottom:0;color:#E6DDFC;">
                <li><strong>Diagnóstico:</strong> Vulnerabilidad media de 70.0 pts, reacción lenta (78.4 s) y solo 2.3 h de formación.</li>
                <li><strong>Acción técnica:</strong> Bloqueo automático de adjuntos ejecutables y scripts (<code>.vbs</code>, <code>.bat</code>, <code>.exe</code>) en gateway de correo.</li>
                <li><strong>Acción humana:</strong> Taller práctico obligatorio de 6 horas enfocado en detección de correos señuelo.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with rec2:
        st.markdown(f"""
        <div class="cyber-box-cyan">
            <h4 style="margin-top:0;color:{COLOR_SEGURO};">🛡️ 2. Perfil Preventivo (Respuesta Ágil) — Consolidación</h4>
            <ul style="margin-bottom:0;color:#E6DDFC;">
                <li><strong>Diagnóstico:</strong> Vulnerabilidad baja (43.2 pts), reacción rápida (48.7 s) y &gt;7.5 h de capacitación.</li>
                <li><strong>Acción operativa:</strong> Simulaciones trimestrales de refuerzo con señuelos avanzados.</li>
                <li><strong>Rol estratégico:</strong> Designarlos <em>embajadores de ciberseguridad</em> en sus áreas para escalar alertas tempranas.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)