import os
import pandas as pd
import streamlit as st
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Configuration de la page
st.set_page_config(
    page_title="Palstream",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
/* Chips du multiselect */
[data-baseweb="tag"] {
    background-color: #C9954E !important;
}
[data-baseweb="tag"] span {
    color: #1E2A1E !important;
    font-weight: 600 !important;
}
[data-baseweb="tag"] svg {
    fill: #1E2A1E !important;
}
[data-baseweb="tag"]:hover {
    background-color: #B8843D !important;
}

/* Tableaux Palstream */
.palstream-table {
    width: 100%;
    border-collapse: collapse;
    background-color: #2A3A2A;
    border-radius: 4px;
    overflow: hidden;
    margin-top: 0.5rem;
}
.palstream-table thead tr {
    background-color: #3B5D3B;
    border-bottom: 2px solid #C9954E;
}
.palstream-table th {
    padding: 0.8rem 1rem;
    color: #F0EAD6;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    font-weight: 600;
}
.palstream-table th.text-left { text-align: left; }
.palstream-table th.text-center { text-align: center; }
.palstream-table th.text-right { text-align: right; }
.palstream-table tbody tr.row-even { background-color: #2A3A2A; }
.palstream-table tbody tr.row-odd { background-color: #243228; }
.palstream-table td {
    padding: 0.7rem 1rem;
    color: #F0EAD6;
}
.palstream-table td.text-left { text-align: left; }
.palstream-table td.text-center { text-align: center; }
.palstream-table td.text-right { text-align: right; }
.palstream-table td.muted { opacity: 0.85; }
.palstream-table td.rank {
    color: #C9954E;
    font-weight: 700;
    font-size: 1.1rem;
    text-align: center;
}
.palstream-table td.name {
    color: #F0EAD6;
    font-weight: 500;
}
.palstream-table td.score {
    color: #C9954E;
    font-weight: 700;
    text-align: right;
}
</style>
""", unsafe_allow_html=True)

# Connexion à la base de données
load_dotenv()

@st.cache_resource
def get_engine():
    """Crée un moteur SQLAlchemy connecté à la base palworld_database."""
    return create_engine(
        f"mysql+mysqlconnector://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
    )

@st.cache_data
def run_query(sql):
    """Exécute une requête SQL et renvoie un DataFrame pandas."""
    return pd.read_sql(sql, get_engine())


# Navigation
PAGES = ["Accueil", "Explorer un Pal", "Comparer des Pals", "Top des Pals", "Analyses clés"]

st.sidebar.title("Palstream")
st.sidebar.markdown("Exploration des données du jeu Palworld")
st.sidebar.markdown("---")

page = st.sidebar.radio("Navigation", PAGES, label_visibility="collapsed")


# Pages
if page == "Accueil":
    st.title("Palstream")
    st.markdown(
        "**Palstream** explore les 138 créatures du monde de **Palworld** "
        "pour répondre à une question : *quels Pals capturer, élever et "
        "envoyer au combat selon les objectifs du joueur ?*"
    )
    st.markdown(
        "L'application s'appuie sur 6 jeux de données issus du datamining "
        "du jeu, nettoyés et restructurés en base relationnelle. Elle "
        "transforme cette donnée brute en outil de décision."
    )

    st.markdown("---")

    # KPIs avec mise en évidence custom
    st.markdown("### Le dataset en chiffres")
    
    nb_pals = run_query("SELECT COUNT(*) AS n FROM combat_attribute")["n"][0]
    nb_categories = run_query("SELECT COUNT(DISTINCT genus_category) AS n FROM combat_attribute")["n"][0]
    nb_elements = run_query("SELECT COUNT(DISTINCT element_1) AS n FROM combat_attribute")["n"][0]
    nb_zones = run_query("SELECT COUNT(DISTINCT refresh_area) AS n FROM refresh_min_appearance WHERE refresh_area IS NOT NULL")["n"][0]

    kpi_style = """
    <div style="
        background-color: #2A3A2A;
        border-left: 4px solid #C9954E;
        padding: 1.2rem;
        border-radius: 4px;
        text-align: center;
    ">
        <div style="font-size: 0.85rem; color: #F0EAD6; opacity: 0.7; text-transform: uppercase; letter-spacing: 0.05em;">{label}</div>
        <div style="font-size: 2.5rem; color: #C9954E; font-weight: 700; line-height: 1.2; margin-top: 0.3rem;">{value}</div>
    </div>
    """

    col1, col2, col3, col4 = st.columns(4)
    col1.markdown(kpi_style.format(label="Pals analysés", value=nb_pals), unsafe_allow_html=True)
    col2.markdown(kpi_style.format(label="Catégories biologiques", value=nb_categories), unsafe_allow_html=True)
    col3.markdown(kpi_style.format(label="Éléments", value=nb_elements), unsafe_allow_html=True)
    col4.markdown(kpi_style.format(label="Zones d'apparition", value=nb_zones), unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Comment naviguer")
    st.markdown(
        "- **Explorer un Pal** — Consulter la fiche complète d'une créature : "
        "combat, travail au campement, zones d'apparition.\n"
        "- **Comparer des Pals** — Mettre plusieurs Pals côte à côte pour "
        "départager des candidats à l'équipe.\n"
        "- **Top des Pals** — Classements par puissance, polyvalence, "
        "vitesse de travail.\n"
        "- **Analyses clés** — Lectures transversales du dataset : "
        "performance par élément, pépites accessibles, profils complets."
    )

elif page == "Explorer un Pal":
    st.title("Explorer un Pal")
    st.markdown(
        "Sélectionnez une créature pour consulter sa fiche complète. "
        "Toutes les statistiques sont comparées à la moyenne du dataset "
        "pour situer le Pal."
    )

    # Récupération de la liste des Pals
    df_pals_list = run_query("SELECT pal_id, name FROM combat_attribute ORDER BY name")
    pal_names = df_pals_list["name"].tolist()

    selected_name = st.selectbox("Choisir un Pal", pal_names, index=0)
    selected_id = df_pals_list[df_pals_list["name"] == selected_name]["pal_id"].iloc[0]

    st.markdown("---")

    # Récupération des données complètes du Pal
    pal_data = run_query(f"""
        SELECT c.*, j.total_skills, j.food_intake, j.handling_speed,
               j.make_a_fire, j.watering, j.planting, j.generate_electricity,
               j.manual, j.collection, j.logging, j.mining, j.pharmaceutical,
               j.cool_down, j.pasture, j.carry,
               j.ranch_items, j.night_shift
        FROM combat_attribute c
        LEFT JOIN job_skill j ON c.pal_id = j.pal_id
        WHERE c.pal_id = {selected_id}
    """).iloc[0]

    # Moyennes du dataset pour comparaison
    averages = run_query("""
        SELECT AVG(hp) AS avg_hp, AVG(melee_attack) AS avg_melee,
               AVG(remote_attack) AS avg_remote, AVG(defense) AS avg_defense,
               AVG(support) AS avg_support
        FROM combat_attribute
    """).iloc[0]

    # En-tête : nom + tags
    element_display = pal_data["element_1"] if pal_data["element_2"] in [None, "None", ""] else f"{pal_data['element_1']} / {pal_data['element_2']}"
    
    st.markdown(f"""
        <div style="background-color: #2A3A2A; padding: 1.5rem; border-radius: 4px; border-left: 4px solid #C9954E; margin-bottom: 1.5rem;">
            <h2 style="margin: 0; color: #F0EAD6; font-size: 2rem;">{pal_data['name']}</h2>
            <div style="margin-top: 0.5rem; color: #F0EAD6; opacity: 0.8;">
                Taille <strong>{pal_data['volume_size']}</strong> &nbsp;·&nbsp;
                Rareté <strong>{pal_data['rarity']}</strong> &nbsp;·&nbsp;
                Élément <strong>{element_display}</strong> &nbsp;·&nbsp;
                Catégorie <strong>{pal_data['genus_category'].replace('EPalGenusCategoryType::', '')}</strong>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Section combat
    st.subheader("Statistiques de combat")
    
    stat_card = """
    <div style="background-color: #2A3A2A; padding: 1rem; border-radius: 4px; text-align: center; border-left: 3px solid #C9954E;">
        <div style="font-size: 0.75rem; color: #F0EAD6; opacity: 0.7; text-transform: uppercase; letter-spacing: 0.05em;">{label}</div>
        <div style="font-size: 1.8rem; color: #C9954E; font-weight: 700; line-height: 1.2; margin: 0.2rem 0;">{value}</div>
        <div style="font-size: 0.75rem; color: #F0EAD6; opacity: 0.6;">moyenne : {avg}</div>
    </div>
    """

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.markdown(stat_card.format(label="HP", value=pal_data["hp"], avg=round(averages["avg_hp"], 0)), unsafe_allow_html=True)
    c2.markdown(stat_card.format(label="Mêlée", value=pal_data["melee_attack"], avg=round(averages["avg_melee"], 0)), unsafe_allow_html=True)
    c3.markdown(stat_card.format(label="Distance", value=pal_data["remote_attack"], avg=round(averages["avg_remote"], 0)), unsafe_allow_html=True)
    c4.markdown(stat_card.format(label="Défense", value=pal_data["defense"], avg=round(averages["avg_defense"], 0)), unsafe_allow_html=True)
    c5.markdown(stat_card.format(label="Support", value=pal_data["support"], avg=round(averages["avg_support"], 0)), unsafe_allow_html=True)

    # Score combiné
    combat_power = pal_data["hp"] + pal_data["melee_attack"] + pal_data["remote_attack"] + pal_data["defense"] + pal_data["support"]
    avg_power = sum([averages["avg_hp"], averages["avg_melee"], averages["avg_remote"], averages["avg_defense"], averages["avg_support"]])
    
    st.markdown(f"""
        <div style="background-color: #2A3A2A; padding: 1rem; border-radius: 4px; margin-top: 1rem; text-align: center;">
            <span style="color: #F0EAD6; opacity: 0.7;">Score de combat combiné : </span>
            <span style="color: #C9954E; font-size: 1.4rem; font-weight: 700;">{combat_power}</span>
            <span style="color: #F0EAD6; opacity: 0.6;"> &nbsp;(moyenne : {round(avg_power, 0):.0f})</span>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Section travail
    st.subheader("Travail au campement")

    competences = {
        "Transport": pal_data["carry"],
        "Artisanat": pal_data["manual"],
        "Cueillette": pal_data["collection"],
        "Bûcheronnage": pal_data["logging"],
        "Minage": pal_data["mining"],
        "Feu": pal_data["make_a_fire"],
        "Plantation": pal_data["planting"],
        "Refroidir": pal_data["cool_down"],
        "Pharmacie": pal_data["pharmaceutical"],
        "Arrosage": pal_data["watering"],
        "Élevage": pal_data["pasture"],
        "Électricité": pal_data["generate_electricity"],
    }

    competences_actives = {k: v for k, v in competences.items() if v is not None and v > 0}

    if competences_actives:
        cols = st.columns(min(len(competences_actives), 4))
        for i, (skill, level) in enumerate(sorted(competences_actives.items(), key=lambda x: -x[1])):
            with cols[i % 4]:
                st.markdown(f"""
                    <div style="background-color: #2A3A2A; padding: 0.8rem; border-radius: 4px; text-align: center; margin-bottom: 0.5rem;">
                        <div style="color: #F0EAD6; font-size: 0.85rem;">{skill}</div>
                        <div style="color: #C9954E; font-size: 1.5rem; font-weight: 700;">Niveau {level}</div>
                    </div>
                """, unsafe_allow_html=True)
    else:
        st.info("Ce Pal n'a aucune compétence de travail au campement.")

    # Détails additionnels
    detail_items = []
    if pal_data["night_shift"] == "yes":
        detail_items.append("Travaille la nuit")
    if pal_data["ranch_items"]:
        detail_items.append(f"Produit au ranch : {pal_data['ranch_items']}")
    if pal_data["food_intake"]:
        detail_items.append(f"Consomme {pal_data['food_intake']} portions par cycle")
    if pal_data["handling_speed"]:
        detail_items.append(f"Vitesse de travail : {pal_data['handling_speed']}")

    if detail_items:
        st.markdown("<br>", unsafe_allow_html=True)
        for item in detail_items:
            st.markdown(f"- {item}")

elif page == "Comparer des Pals":
    st.title("Comparer des Pals")
    st.markdown(
        "Sélectionnez 2 à 4 Pals pour visualiser leurs caractéristiques "
        "côte à côte. Les meilleures valeurs de chaque ligne sont mises "
        "en évidence pour faciliter la comparaison."
    )

    # Liste des Pals
    df_pals_list = run_query("SELECT pal_id, name FROM combat_attribute ORDER BY name")
    pal_names = df_pals_list["name"].tolist()

    selected_pals = st.multiselect(
        "Choisir les Pals à comparer (entre 2 et 4)",
        pal_names,
        default=pal_names[:2],
        max_selections=4,
    )

    if len(selected_pals) < 2:
        st.warning("Sélectionnez au moins 2 Pals pour lancer la comparaison.")
    else:
        st.markdown("---")

        # Récupération des données
        placeholders = ", ".join([f"'{n}'" for n in selected_pals])
        df_compare = run_query(f"""
            SELECT 
                c.name,
                c.volume_size,
                c.rarity,
                c.element_1,
                c.hp,
                c.melee_attack,
                c.remote_attack,
                c.defense,
                c.support,
                c.hp + c.melee_attack + c.remote_attack + c.defense + c.support AS combat_power,
                c.running_speed,
                j.total_skills,
                j.food_intake,
                j.handling_speed
            FROM combat_attribute c
            LEFT JOIN job_skill j ON c.pal_id = j.pal_id
            WHERE c.name IN ({placeholders})
            ORDER BY FIELD(c.name, {placeholders})
        """)

        # Préparation du tableau : on transpose pour avoir les Pals en colonnes
        rows = [
            ("Taille", "volume_size", "text"),
            ("Rareté", "rarity", "max"),
            ("Élément", "element_1", "text"),
            ("HP", "hp", "max"),
            ("Attaque mêlée", "melee_attack", "max"),
            ("Attaque distance", "remote_attack", "max"),
            ("Défense", "defense", "max"),
            ("Support", "support", "max"),
            ("Score combat", "combat_power", "max"),
            ("Vitesse course", "running_speed", "max"),
            ("Compétences totales", "total_skills", "max"),
            ("Consommation", "food_intake", "min"),
            ("Vitesse travail", "handling_speed", "max"),
        ]

        # Construction d'un tableau HTML stylisé
        html = """
        <table style="width: 100%; border-collapse: collapse; background-color: #2A3A2A; border-radius: 4px; overflow: hidden;">
            <thead>
                <tr style="background-color: #3B5D3B; border-bottom: 2px solid #C9954E;">
                    <th style="padding: 0.8rem 1rem; text-align: left; color: #F0EAD6; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.05em;">Caractéristique</th>
        """
        for name in df_compare["name"]:
            html += f'<th style="padding: 0.8rem 1rem; text-align: center; color: #F0EAD6; font-size: 0.95rem;">{name}</th>'
        html += "</tr></thead><tbody>"

        for row_idx, (label, col, comparison) in enumerate(rows):
            bg = "#2A3A2A" if row_idx % 2 == 0 else "#243228"
            html += f'<tr style="background-color: {bg};">'
            html += f'<td style="padding: 0.7rem 1rem; color: #F0EAD6; opacity: 0.8; font-weight: 500;">{label}</td>'

            values = df_compare[col].tolist()

            # Trouver la valeur "gagnante"
            if comparison in ("max", "min") and all(v is not None for v in values):
                try:
                    numeric_values = [float(v) for v in values]
                    best_value = max(numeric_values) if comparison == "max" else min(numeric_values)
                except (TypeError, ValueError):
                    best_value = None
            else:
                best_value = None

            for v in values:
                if v is None or (isinstance(v, float) and pd.isna(v)):
                    display = "—"
                    style = "color: #F0EAD6; opacity: 0.4;"
                else:
                    display = str(v)
                    if best_value is not None and float(v) == best_value and len(set(numeric_values)) > 1:
                        style = "color: #C9954E; font-weight: 700;"
                    else:
                        style = "color: #F0EAD6;"
                html += f'<td style="padding: 0.7rem 1rem; text-align: center; {style}">{display}</td>'
            html += "</tr>"

        html += "</tbody></table>"
        st.markdown(html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.caption(
            "En orange : la meilleure valeur de chaque ligne. "
            "Pour la consommation, c'est la valeur la plus basse qui est mise en avant "
            "(un Pal qui mange peu est plus économique)."
        )

elif page == "Top des Pals":
    st.title("Top des Pals")
    st.markdown(
        "Classements des Pals selon différents critères stratégiques. "
        "Filtrez par taille ou rareté pour cibler les Pals correspondant "
        "à votre style de jeu."
    )

    criteres = {
        "Puissance de combat": ("c.hp + c.melee_attack + c.remote_attack + c.defense + c.support", "Score combat"),
        "HP (encaisseur)": ("c.hp", "HP"),
        "Attaque mêlée": ("c.melee_attack", "Mêlée"),
        "Attaque à distance": ("c.remote_attack", "Distance"),
        "Défense (tank)": ("c.defense", "Défense"),
        "Support (soigneur)": ("c.support", "Support"),
        "Vitesse de course": ("c.running_speed", "Vitesse"),
        "Polyvalence (compétences totales)": ("j.total_skills", "Compétences"),
        "Vitesse de travail": ("j.handling_speed", "Vitesse travail"),
    }

    col_critere, col_taille, col_rarete = st.columns([2, 1, 1])

    with col_critere:
        critere_label = st.selectbox("Critère de classement", list(criteres.keys()))
    with col_taille:
        taille_filter = st.selectbox("Filtrer par taille", ["Toutes", "XS", "S", "M", "L", "XL"])
    with col_rarete:
        rarete_filter = st.selectbox("Filtrer par rareté", ["Toutes", "1-3 (commune)", "4-7 (moyenne)", "8+ (rare)"])

    critere_sql, critere_short = criteres[critere_label]

    where_clauses = [f"{critere_sql} IS NOT NULL"]
    if taille_filter != "Toutes":
        where_clauses.append(f"c.volume_size = '{taille_filter}'")
    if rarete_filter == "1-3 (commune)":
        where_clauses.append("c.rarity BETWEEN 1 AND 3")
    elif rarete_filter == "4-7 (moyenne)":
        where_clauses.append("c.rarity BETWEEN 4 AND 7")
    elif rarete_filter == "8+ (rare)":
        where_clauses.append("c.rarity >= 8")

    where_sql = " AND ".join(where_clauses)

    query = f"""
        SELECT c.name AS Pal, c.volume_size AS Taille, c.rarity AS Rareté, 
               c.element_1 AS Élément, {critere_sql} AS {critere_short}
        FROM combat_attribute c
        LEFT JOIN job_skill j ON c.pal_id = j.pal_id
        WHERE {where_sql}
        ORDER BY {critere_short.replace(' ', '_') if ' ' in critere_short else critere_short} DESC
        LIMIT 10
    """
    
    # Note : on doit re-faire le ORDER BY proprement
    query = f"""
        SELECT c.name AS Pal, c.volume_size AS Taille, c.rarity AS Rareté, 
               c.element_1 AS Élément, {critere_sql} AS score
        FROM combat_attribute c
        LEFT JOIN job_skill j ON c.pal_id = j.pal_id
        WHERE {where_sql}
        ORDER BY score DESC
        LIMIT 10
    """

    df_top = run_query(query)
    df_top = df_top.rename(columns={"score": critere_short})
    
    # Réindexation avec rang à partir de 1
    df_top.index = range(1, len(df_top) + 1)
    df_top.index.name = "Rang"

    st.markdown("---")

    if len(df_top) == 0:
        st.warning("Aucun Pal ne correspond à ces filtres.")
    else:
        st.markdown(f"### Top {len(df_top)} — {critere_label}")

        # Affichage avec styler pandas pour mettre en évidence la colonne score
        styled = df_top.style.set_properties(
            subset=[critere_short],
            **{"color": "#C9954E", "font-weight": "700"}
        )

        st.dataframe(
            styled,
            use_container_width=True,
            height=420,
        )

elif page == "Analyses clés":
    st.title("Analyses clés")
    st.markdown(
        "Trois lectures transversales du dataset pour orienter "
        "vos choix stratégiques : quel élément privilégier, où "
        "trouver les Pals au meilleur rapport puissance/accessibilité, "
        "et quels Pals offrent une vraie polyvalence combat-travail."
    )

    st.markdown("---")


    # Analyse 1 : Performance par élément
    
    st.subheader("Performance moyenne au combat par élément")
    st.markdown(
        "Le score de combat est la somme des HP, attaque mêlée, "
        "attaque à distance, défense et support. La moyenne est "
        "calculée sur l'ensemble des Pals de chaque élément."
    )

    df_elements = run_query("""
        SELECT 
            element_1 AS Élément,
            COUNT(*) AS Nb_Pals,
            ROUND(AVG(hp + melee_attack + remote_attack + defense + support), 1) AS Score_moyen
        FROM combat_attribute
        GROUP BY element_1
        ORDER BY Score_moyen DESC
    """)

    st.bar_chart(
        df_elements.set_index("Élément")["Score_moyen"],
        color="#C9954E",
        height=350,
    )
    
    st.caption(
        f"L'élément **{df_elements.iloc[0]['Élément']}** domine avec "
        f"un score moyen de **{df_elements.iloc[0]['Score_moyen']}**. "
        f"L'écart entre le meilleur et le moins bon élément est de "
        f"{int(df_elements.iloc[0]['Score_moyen'] - df_elements.iloc[-1]['Score_moyen'])} points."
    )

    st.markdown("---")


    # Analyse 2 : Pépites (puissance / rareté)

    
    st.subheader("Les pépites : puissance accessible")
    st.markdown(
        "Les Pals à faible rareté (≤ 5) mais puissance élevée sont "
        "les meilleurs investissements en début et milieu de partie : "
        "faciles à obtenir, performants au combat."
    )

    df_pepites = run_query("""
        SELECT 
            name AS Pal,
            rarity AS Rareté,
            hp + melee_attack + remote_attack + defense + support AS Score_combat
        FROM combat_attribute
        WHERE rarity <= 5
        ORDER BY Score_combat DESC
        LIMIT 10
    """)
    df_pepites.index = range(1, len(df_pepites) + 1)
    df_pepites.index.name = "Rang"

    styled_pepites = df_pepites.style.set_properties(
        subset=["Score_combat"],
        **{"color": "#C9954E", "font-weight": "700"}
    )

    st.dataframe(styled_pepites, use_container_width=True, height=400)

    st.caption(
        f"Le top des pépites est mené par **{df_pepites.iloc[0]['Pal']}** "
        f"(rareté {df_pepites.iloc[0]['Rareté']}, score {df_pepites.iloc[0]['Score_combat']}). "
        f"Ces Pals dépassent la moyenne globale du dataset (≈ 468) tout en restant accessibles."
    )

    st.markdown("---")


    # Analyse 3 : Profils complets (combat + travail)
    
    st.subheader("Les profils complets : combat et travail")
    st.markdown(
        "Certains Pals excellent à la fois au combat et au campement. "
        "Le tableau ci-dessous liste les Pals qui dépassent **500 en score "
        "de combat** ET **8 en compétences cumulées** — les couteaux suisses "
        "du bestiaire."
    )

    df_double = run_query("""
        SELECT 
            c.name AS Pal,
            c.hp + c.melee_attack + c.remote_attack + c.defense + c.support AS Score_combat,
            j.total_skills AS Compétences,
            c.rarity AS Rareté
        FROM combat_attribute c
        JOIN job_skill j ON c.pal_id = j.pal_id
        WHERE c.hp + c.melee_attack + c.remote_attack + c.defense + c.support >= 500
          AND j.total_skills >= 8
        ORDER BY (c.hp + c.melee_attack + c.remote_attack + c.defense + c.support) + j.total_skills * 30 DESC
        LIMIT 10
    """)
    df_double.index = range(1, len(df_double) + 1)
    df_double.index.name = "Rang"

    styled_double = df_double.style.set_properties(
        subset=["Score_combat", "Compétences"],
        **{"color": "#C9954E", "font-weight": "700"}
    )

    st.dataframe(styled_double, use_container_width=True, height=400)

    st.caption(
        "Ces Pals sont rares (rareté 7-10) mais offrent le meilleur retour "
        "sur investissement pour un joueur qui veut une équipe polyvalente "
        "sans multiplier les captures. **Anubis** se distingue particulièrement : "
        "il combine puissance brute et utilité au campement."
    )