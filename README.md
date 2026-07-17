# 📑 Calcolo Accantonamento Riserva Legale

Tool sviluppato in Python e Streamlit per il calcolo dell'accantonamento alla riserva legale secondo la normativa civilistica italiana.

## Descrizione

L'applicazione consente di determinare:

- il regime normativo applicabile in base alla forma giuridica;
- l'accantonamento teorico sulla base dell'utile dell'esercizio;
- l'importo effettivamente da destinare alla riserva legale;
- il raggiungimento dei limiti previsti dalla normativa;
- la nuova consistenza della riserva legale;
- la quota residua di utile disponibile.

## Società gestite

Il tool considera:

- SRL
- SRLS
- SPA
- SAPA

## Funzionalità

✅ Calcolo automatico dell'accantonamento  
✅ Gestione regime speciale SRL/SRLS con capitale inferiore a € 10.000  
✅ Calcolo limite della riserva legale  
✅ Prospetto dettagliato dei calcoli  
✅ Generazione testo per nota integrativa XBRL  
✅ Generazione proposta di destinazione dell'utile  

## Tecnologie utilizzate

- Python
- Streamlit
- Pandas

## Installazione locale

Clonare il repository:

```bash
git clone https://github.com/NOMEUTENTE/calcolo-riserva-legale.git