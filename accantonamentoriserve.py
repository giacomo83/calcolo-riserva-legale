import streamlit as st
import pandas as pd

st.set_page_config(page_title="Calcolo Accantonamento Riserva Legale", layout="centered")

st.title("📑 Calcolo Acc. Riserva Legale")
st.caption("Creato da Giacomo Bertè")
st.markdown("""
Il tool calcola automaticamente l'accantonamento obbligatorio
alla riserva legale secondo la normativa vigente.
""")

societa = st.selectbox(
    "Forma giuridica",
    [
        "SRL",
        "SRLS",
        "SPA",
        "SAPA"
    ]
)

capitale = st.number_input(
    "Capitale sociale (€)",
    min_value=0.0,
    step=100.0,
    format="%.2f"
)

riserva = st.number_input(
    "Riserva legale esistente (€)",
    min_value=0.0,
    step=100.0,
    format="%.2f"
)

utile = st.number_input(
    "Utile dell'esercizio (€)",
    min_value=0.0,
    step=100.0,
    format="%.2f"
)

if st.button("Calcola"):

    if utile <= 0:
        st.error("L'utile deve essere maggiore di zero.")
        st.stop()

    # ==========================
    # REGIME SPECIALE
    # ==========================

    if (societa == "SRL" or societa == "SRLS") and capitale < 10000:

        norma = "Art. 2463, comma 5 c.c."
        regime = "Regime speciale capitale inferiore a €10.000"

        limite = 10000 - capitale

        descrizione_limite = (
        "Obiettivo: capitale sociale + riserva = €10.000"
        )

        accantonamento_teorico = utile * 0.20

    # ==========================
    # REGIME ORDINARIO
    # ==========================

    else:

        norma = "Art. 2430 c.c."
        regime = "Regime ordinario"

        limite = capitale * 0.20

        descrizione_limite = (
        "Limite riserva legale: 20% del capitale sociale"
        )

        accantonamento_teorico = utile * 0.05

    # ==========================
    # CALCOLI COMUNI
    # ==========================

    mancante = max(0, limite - riserva)

    accantonamento = min(accantonamento_teorico, mancante)

    nuova_riserva = riserva + accantonamento

    utile_residuo = utile - accantonamento

    # ==========================
    # RISULTATO
    # ==========================

    st.divider()

    st.header("Risultato")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Accantonamento teorico",
            f"€ {accantonamento_teorico:.2f}"
        )

    with col2:
        st.metric(
            "Accantonamento obbligatorio",
            f"€ {accantonamento:.2f}"
        )

    st.info(f"Normativa applicata: {norma}")
    st.write(f"**Regime:** {regime}")

    st.divider()

    st.subheader("Calcoli effettuati")

    df = pd.DataFrame({
        "Descrizione": [
        "Capitale sociale",
        "Riserva legale iniziale",
        descrizione_limite,
        "Importo ancora da accantonare",
        "Utile dell'esercizio",
        "Accantonamento teorico",
        "Accantonamento obbligatorio",
        "Nuova riserva legale",
        "Utile residuo"
        ],

        "Calcolo": [
        "",
        "",
        "Capitale sociale × 20%",
        "Limite riserva - Riserva iniziale",
        "",
        f"Utile × {'20%' if 'speciale' in regime else '5%'}",
        "Importo limite riserva legale",
        "Riserva iniziale + Accanton. obbligatorio",
        "Utile - Accantonamento obbligatorio"
        ],

        "Valore": [
        f"€ {capitale:.2f}",
        f"€ {riserva:.2f}",
        f"€ {limite:.2f}",
        f"€ {mancante:.2f}",
        f"€ {utile:.2f}",
        f"€ {accantonamento_teorico:.2f}",
        f"€ {accantonamento:.2f}",
        f"€ {nuova_riserva:.2f}",
        f"€ {utile_residuo:.2f}"
        ]
})


    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Motivazione")

    st.write(f"""
**ACCANTONAMENTO TEORICO:**

€ {utile:.2f} × {"20%" if "speciale" in regime else "5%"} = **€ {accantonamento_teorico:.2f}**

**ACCANTONAMENTO OBBLIGATORIO:**

L'accantonamento obbligatorio determinato secondo la normativa è pari a **€ {accantonamento:.2f}.**
""")

    if accantonamento < accantonamento_teorico:

        st.success(
            "L'accantonamento obbligatorio è inferiore a quello teorico "
            "perché la riserva legale raggiunge il limite previsto dalla legge."
        )

    elif accantonamento == 0:

        st.success(
            "La riserva legale ha già raggiunto il limite previsto dalla legge."
        )

    else:

        st.success(
            "L'accantonamento teorico coincide con l'accantonamento obbligatorio."
        )

    st.warning(
        "Il calcolo riguarda esclusivamente l'accantonamento minimo obbligatorio previsto dalla normativa."
    )

    st.divider()

    st.subheader("📄 Proposta di destinazione dell’utile in N.I. XBRL")

    utile_destinato = utile_residuo

    testo_xbrl = f"""
Proposta di destinazione dell’utile di esercizio

Sulla base di quanto esposto si propone di destinare l’utile di esercizio,
ammontante a complessivi euro {utile:.0f}, come segue:

- euro {accantonamento:.0f} alla riserva legale;

- euro {utile_destinato:.0f} alla restante destinazione deliberata dall’assemblea
(dividendi, riserva straordinaria o altre destinazioni consentite).

La destinazione proposta consente il rispetto degli obblighi di accantonamento
previsti dalla normativa civilistica vigente.
"""

    st.code(
        testo_xbrl,
        language="text"
    )

    st.divider()

    st.subheader("📄 Informativa sulla riserva legale per N.I. XBRL")

    testo_riserva = f"""
Informativa sulla riserva legale

Ai sensi della normativa civilistica vigente, la società ha provveduto alla
destinazione di una quota dell'utile dell'esercizio alla riserva legale,
secondo i criteri previsti dalla disciplina applicabile in relazione alla
forma giuridica adottata e alla consistenza del capitale sociale.

L'importo teorico dell'accantonamento determinato sulla base della normativa
di riferimento ammonta a euro {accantonamento_teorico:.0f}.

Tenuto conto della riserva legale già iscritta in bilancio e del limite previsto
dalla normativa applicabile, l'importo effettivamente destinato alla riserva
legale nell'esercizio ammonta a euro {accantonamento:.0f}.

A seguito della destinazione deliberata, la riserva legale risulta pari a euro
{nuova_riserva:.0f}, nel rispetto dei limiti previsti dalla normativa vigente.
"""

    st.code(
        testo_riserva,
        language="text"
    )