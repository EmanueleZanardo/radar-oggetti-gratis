# Radar oggetti gratis

Annunci gratuiti verificati da bacheche CH e IT, raccolti in un unico elenco con link diretto alla pagina originale di ogni annuncio.

- **Dataset:** 279 annunci al 1 novembre 2026 (138 tutti.ch, 135 subito.it, 6 bakeca.it)
- **Sito online:** https://emanuelezanardo.github.io/radar-oggetti-gratis/ (GitHub Pages dal ramo main, ogni push aggiorna il sito; Vercel non usato perché il team è bloccato)
- **Sito:** apri `index.html` (funziona anche in locale, dati incorporati) oppure usa `annunci.json` come sorgente dati.
- **Raggio:** circa 70 km in linea d'aria da Campione d'Italia: Ticino e province di Como, Varese, Lecco, Monza-Brianza, Milano.
- **Inclusi:** veicoli, elettrodomestici funzionanti, mobili funzionali, attrezzi, elettronica funzionante, materiali riutilizzabili, gratis e bassissimo costo caso per caso.
- **Esclusi:** antiquariato, soprammobili, quadri, gioielli, beauty, gadget inutili, articoli per bambini, oggetti danneggiati o non funzionanti.
- **Avvertenza:** gli annunci sono di terze parti e possono scadere o essere già ritirati. Verifica sempre disponibilità, condizioni e luogo sulla pagina originale prima di muoverti.

## Aggiornamento

Il dataset viene rigenerato dalle scansioni periodiche (tutti.ch, subito.it, bakeca.it, anibis e simili), con dedup per URL e rimozione dei morti/scaduti. Per aggiornare il sito: sostituire `annunci.json` e rigenerare `index.html` con lo stesso formato (titolo, categoria, luogo, fonte, url, immagine, descrizione, data).

## Offertissime (prodotti nuovi)

Sezione in cima al sito con offerte di prodotti **nuovi** a prezzo stracciato (prima ricerca: friggitrici ad aria ≤ 70 €).

- **Dati:** `offerte.json` (titolo, negozio, prezzo, prezzo_pieno, valida_da, valida_fino, zona, note, url).
- **Aggiornare:** modificare `offerte.json` e lanciare `python3 aggiorna_offerte.py` (filtra per `max_prezzo`, ordina per prezzo e incorpora i dati in `index.html`).
- Le offerte scadute (`valida_fino` passata) vengono nascoste automaticamente dal sito.
