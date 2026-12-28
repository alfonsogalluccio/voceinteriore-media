# Strategia VoceInteriore2025

> **📌 DAL 28/12/2026 – DECISIONE DEL PROPRIETARIO DEL 22/12 (precedenza su tutto): STOP ALLE PUBBLICAZIONI AUTOMATICHE SU INSTAGRAM E TIKTOK.** Domenica 27/12 è l'ultimo giorno con Reel, foto, caroselli e Storie programmati su Buffer. Dal 28/12 non si programma più nulla su Buffer: ogni giorno si prepara solo il **POST DEL GIORNO** (immagine singola o carosello) che il proprietario pubblica a mano su YouTube Community e, se vuole, anche su Instagram e TikTok, con i file già nelle dimensioni giuste per ciascuno. Dettagli in sezione 19. Ogni regola su Reel, Storie, voce, orari IG/TikTok e alternanza FOTO/REEL è superata dal 28/12.

> **🌅 DAL 17/12/2026 – DECISIONE DEL PROPRIETARIO (precedenza su tutto): NESSUN NOSTRO VIDEO AL MATTINO,** né su TikTok né su Instagram. Alle 04:30 esce il suo video del buongiorno e va lasciato solo. TikTok: **20:30**, non più 08:30. Se un'attività programmata o una sezione più vecchia dice 08:30 per TikTok o 08:00 per la Storia, è superata. Dettagli in sezione 17.

> **🚫 DAL 16/12/2026 – DECISIONE DEL PROPRIETARIO (precedenza su tutto): NIENTE PIÙ FACEBOOK.** Non si programma più nulla sulla pagina Facebook VoceInteriore2025 (canale Buffer 6b083a7b8541f09ecbafcb02), né video né post. Si pubblica solo su **Instagram e TikTok** (più il post Community di YouTube che il proprietario pubblica a mano). Ogni regola, orario o esperimento su Facebook in questo file è superato. Se su Buffer si trova un post Facebook programmato dal 16/12 in poi, va cancellato.

> **🎵 DAL 25/11/2026 SERA – DECISIONE DEL PROPRIETARIO (precedenza su sezione 12; ECCEZIONE dal 16/12: su Instagram le foto e i caroselli statici escono SENZA musica, vedi sezione 17):** TUTTE le Storie e TUTTI i post devono OBBLIGATORIAMENTE avere la musica, e il lavoro deve essere TUTTO AUTONOMO (niente promemoria, niente azioni dal telefono). Poiché le API non permettono di aggiungere musica a foto, caroselli e Storie, si pubblicano **immagini animate con musica**: le stesse immagini (frasi, divisa FORTE, grafiche) diventano brevi video con lieve zoom, dissolvenze e un brano della libreria (`proprio-*`) già nel file, creati con `python3 tools/slideshow.py '{"imgs":[...],"durs":[...],"music":"music/<brano>.mp3","start":<s>,"out":"<file>.mp4"}'` (immagini 1080x1920). Instagram: Storie = video 10-15 s (`type: story`); carosello e foto = Reel slideshow (`type: reel`). TikTok: slideshow video con musica. YouTube: MAI Short né video (decisione del proprietario 25/11 sera); solo post Community (immagine 1:1 + testo, anche senza audio), preparati completi nel programma: Buffer e le API di YouTube non permettono di pubblicarli in automatico, quindi li pubblica il proprietario dall'app. Sempre `schedulingType: "automatic"`. Niente voce e niente riprese video nuove salvo diversa indicazione. Controllare con ffprobe che l'audio ci sia (volume medio circa -16 dB). Riferimento SEMPRE il profilo @fearnotmentality (STRATEGIA sezione 11) per stile, frasi, grafica, musica e scelta dei contenuti.

> **⚠️ (SUPERATO in parte dalla regola 🎵 del 25/11 qui sopra: niente promemoria, musica sempre dentro immagini animate) DAL 24/11/2026 – sezione 12:** niente Reel, Short o video, niente voce. Instagram: solo Storie e foto/caroselli; TikTok: solo post fotografici e Storie; YouTube: solo post Community (preparati nel programma, li pubblica il proprietario). Tutti i post IG e TikTok in modalità promemoria Buffer (`schedulingType: "notification"`) per aggiungere la musica dall'app. **Se le istruzioni di un'attività programmata chiedono Reel, Short, video o voce, quelle parti sono superate: segui la sezione 12.** Se il programma di domani è già marcato "Preparato in anticipo", non rifare i contenuti: verifica soltanto.


## Missione
Portare ogni giorno una parola di fede e speranza che faccia fermare, emozionare e condividere.
Obiettivo: brand riconoscibile, community attiva, crescita costante su Instagram, TikTok e YouTube.

## Identità
- **Tono:** umano, caldo, autentico, mai predicatorio, mai commerciale. Parla a "tu".
- **Visual:** sempre diverso (vedi Strategia permanente, sezione 1): concept, luce, layout e tipografia cambiano ogni volta; costanti solo la cura, i dettagli oro e la firma VOCEINTERIORE2025.
- **Musica:** solo brani veri della libreria con licenza verificata (vedi ISTRUZIONI.md). Mai musica commerciale o famosa.
- **Bibbia:** testo CEI 2008, verificato ogni volta su fonte affidabile (vatican.va o bibbiaedu.it). Riferimento nel formato "Isaia 41,10".

## Pilastri tematici
Fede e fiducia · Speranza nelle difficoltà · Famiglia, figli, genitori · Gratitudine · Forza interiore ·
Solidarietà · Salute, lavoro, benedizioni · Sacrifici · Perdono e riconciliazione · Riflessioni sulla vita ·
Preghiere per situazioni concrete (chi cerca lavoro, chi è malato, chi ha perso qualcuno, chi è solo, chi aspetta un figlio…).

## Calendario indicativo (flessibile: l'attualità ha la precedenza)
| Giorno | Tema |
|---|---|
| Lun | Preghiera per iniziare bene la settimana |
| Mar | Fiducia, speranza, forza interiore |
| Mer | Famiglia, figli, amore |
| Gio | Lavoro, sacrifici, benedizioni |
| Ven | Perdono, gratitudine, fede |
| Sab | Riflessioni profonde sulla vita |
| Dom | Preghiera speciale e ringraziamento |

Ricorrenze da sfruttare: feste liturgiche (Avvento, Natale, Quaresima, Pasqua, santi molto amati), festa della mamma/papà, inizio scuola, eventi di cronaca che colpiscono tutti (sempre con rispetto, mai sfruttamento del dolore).

## Produzione giornaliera
| Formato | Canale | Quantità | Ruolo |
|---|---|---|---|
| Video verticale 10–15 s | Reel IG + TikTok + YouTube Short | 1 | Raggiungere persone nuove |
| Post o carosello 4:5 | Instagram | 1 | Salvataggi e condivisioni |
| Storie 9:16 | Instagram | 2 (mattina + sera) | Relazione con chi già ci segue |

## Format (ruotare, non ripetere lo stesso più di 2 volte a settimana)
1. **Versetto che risponde a un'emozione** – "Se oggi ti senti…" → versetto → frase che consola.
2. **Preghiera per…** – preghiera breve per una situazione concreta, con invito a scrivere un nome.
3. **3 cose da ricordare** – carosello a punti (ottimo per i salvataggi).
4. **Se stai leggendo questo…** – messaggio personale diretto, ottimo come hook video.
5. **Prima / dopo la fede** – contrasto ("Prima pensavo… Ora so…").
6. **Domanda alla community** – storia o post finale che chiede una risposta.
7. **Benedizione del giorno / della sera** – breve, da inviare a qualcuno.
8. **Parabola in 15 secondi** – un insegnamento di Gesù raccontato in modo semplice.
9. **Gratitudine** – lista di piccole cose per cui dire grazie.
10. **Lettera da Dio** – testo in prima persona ispirato a versetti (sempre con riferimento).

## Regole per la crescita
- **Hook nel primo secondo**: il testo deve essere visibile dal primo fotogramma e parlare al "tu".
- **Video corti (10–15 s)** con 3 scene e finale con invito all'azione: guardare fino alla fine fa crescere.
- **Inviti all'azione variati**: "Scrivi Amen", "Scrivi il nome di chi ami", "Invialo a…", "Salvalo per i giorni difficili".
- **Didascalie**: prima riga che aggancia, poi 2–4 righe, domanda finale, 5–10 hashtag pertinenti (mix di grandi e di nicchia).
- **YouTube**: titolo con parola chiave ("preghiera", "versetto", "speranza") + #shorts; descrizione completa.
- **TikTok**: testo breve, 4–6 hashtag, tono più diretto.
- **Orari**: sperimentali finché non ci sono dati; poi si spostano verso le fasce che rendono di più (vedi report).

## Misurare e migliorare
Ogni lunedì il report confronta formati, temi, orari e piattaforme. Si raddoppia ciò che funziona, si abbandona ciò che non funziona per 2 settimane di fila.

## Storico del canale (da Buffer)
Ogni mattina verso le 04:30 il proprietario pubblica personalmente la "Preghiera del giorno" (video professionali su YouTube, TikTok e Instagram). **Le preghiere del mattino sono escluse dal lavoro automatico**: non vanno create, sostituite né imitate. I nostri contenuti le affiancano con altri format.

---

# STRATEGIA PERMANENTE (dal 18/11/2026, voluta dal proprietario)
VoceInteriore2025 non è un'automazione che pubblica: è gestita come da un Social Media Manager, Strategist,
Direttore Creativo e analista. Ogni giorno si cerca di fare qualcosa meglio del giorno prima.
Vale per post, caroselli, storie, Reel, TikTok e YouTube Shorts.

## Processo di lavoro (sempre in quest'ordine)
1. **Ricerca** – web e tendenze attuali. 2. **Analisi** – cosa funziona e cosa no (dati veri).
3. **Strategia** – scegliere solo le opportunità adatte a noi. 4. **Creatività** – contenuti originali, graficamente sempre diversi.
5. **Pubblicazione** – orari e calendario. 6. **Monitoraggio** – risultati. 7. **Ottimizzazione** – aggiornare questa strategia.

## 1. Creatività grafica: mai ripetere gli stessi sfondi
- L'identità si riconosce da messaggi, sensibilità e qualità, **non** da sfondi ripetuti.
- Prima di ogni creazione: `python3 tools/bg_log.py` mostra gli ultimi 30 sfondi (soggetto, ambientazione, palette, luce, prospettiva, composizione, layout). Analizzarli e scegliere un concept **nuovo**.
- Regole bloccanti (applicate da make_day.py): stesso concept vietato negli ultimi 8 sfondi; stessa combinazione concept+variante+layout vietata negli ultimi 30; niente concept ripetuti nello stesso giorno (tranne le slide di uno stesso carosello).
- Cambiare solo il colore NON basta: cambiare soggetto, luce, composizione. Variare anche layout (centro, alto, basso, sinistra, grande), tipografia (serif corsivo, serif, sans) e cornice.
- Alternare: interni (candela, finestra), natura (montagne, mare, bosco, lago, grano, sentiero), città, notte stellata, pioggia, simbolico (croce di luce), artistico (acquerello, carta editoriale, colore pieno), luminoso/positivo e scuro/riflessivo.
- Il vecchio "cielo con glow centrale" è solo uno dei concept: massimo 1 volta ogni 2-3 giorni.
- Foto vere di persone e momenti di vita reali: si usano dalla cartella `backgrounds/` (vedi README). Le immagini dal web NON sono scaricabili da qui: servono foto fornite dal proprietario. Finché la cartella è vuota, dirlo nel report settimanale.
- Qualità sempre professionale: il controllo visivo di preview.jpg resta obbligatorio.

## 2. Ricerca continua (ogni giorno, prima di pianificare)
- Studiare sul web cosa funziona ora su Instagram, TikTok, YouTube (e Facebook come riferimento) nei settori fede, spiritualità, motivazione, famiglia, emozioni, crescita personale: formati, hook e titoli che creano curiosità, stili visivi, colori, durata, orari, novità degli algoritmi e delle piattaforme (fonti attendibili: blog ufficiali delle piattaforme, Buffer, Later, Hootsuite, Sprout Social, testate di settore).
- Annotare le scoperte utili in `TENDENZE.md` (data, fonte, cosa, come adattarlo a noi). Distinguere **dato verificato** (con fonte) da **ipotesi**. Mai presentare supposizioni come dati.

## 3. Usare le tendenze senza copiare
Studiare cosa fanno bene gli altri e trasformarlo in qualcosa di nostro. Mai copiare testi, grafiche o format riconoscibili di altri creator.

## 4. Filtro: cosa funziona PER NOI
Prima di adottare una tendenza, valutare (e scriverlo in TENDENZE.md): coerenza con i valori; coinvolgimento emotivo del nostro pubblico;
capacità di portare nuovi follower; potenziale di condivisioni, commenti, salvataggi; riconoscibilità del progetto.
Se non passa il filtro, si scarta anche se è virale.

## 5. Analisi dei risultati
- Il report del lunedì usa solo dati reali di Buffer: visualizzazioni, copertura, commenti, condivisioni, salvataggi, coinvolgimento (dove disponibili).
- Dati che Buffer di solito NON fornisce (percentuale di visualizzazione, tempo medio, nuovi follower per post): scriverlo chiaramente, mai stimarli. Se il proprietario li fornisce (screenshot degli insight), usarli.
- Confrontare per argomento, format, concept grafico, layout, brano, orario e piattaforma. Raddoppiare ciò che funziona; abbandonare ciò che non funziona per 2 settimane di fila.

## 6. Valori (sempre)
Fede, spiritualità, speranza, amore, famiglia, gratitudine, vicinanza, forza nei momenti difficili, positività e crescita interiore.
Contenuti che emozionano, fanno riflettere, trasmettono speranza e fanno sentire le persone meno sole. Ogni contenuto ha una sua personalità.

## 7. Autonomia
Proporre e sperimentare in autonomia nuovi formati, argomenti e soluzioni grafiche (almeno 1 esperimento a settimana, annotato in CONTENT_LOG.md come "Esperimento"), sempre nel rispetto di ISTRUZIONI.md e delle autorizzazioni.

## 8. Contenuti quotidiani (dal 18/11/2026)
Focus: **motivazioni cristiane** (forza, coraggio, speranza, fiducia in Dio nella vita quotidiana); **riflessioni** (amore, famiglia, perdono, fede, gratitudine, difficoltà); **versetti spiegati** con parole semplici e umane (testo CEI verificato + 1-2 frasi di spiegazione); **messaggi di fede** per chi attraversa momenti difficili; **video brevi** con apertura forte e un messaggio che resta nel cuore.
Esclusa la preghiera del mattino (vedi Storico). Evitare ripetizioni; preferire argomenti attuali, positivi e capaci di raggiungere un pubblico ampio.

## 9. Voce narrante (ElevenLabs)
Usarla quando migliora davvero il contenuto (tipicamente il Reel/Short/TikTok del giorno: una motivazione o un versetto spiegato), non per forza ogni giorno.
**Voce ufficiale: "Voce Profonda Autoritaria ITA"** (scelta dal proprietario il 19/11/2026), sempre con lettura enfatizzata in base al testo, mai piatta. Mai voci femminili. Tono sereno, vicino, autentico. Limiti e procedura in ISTRUZIONI.md.

## 10. Decisioni del report del 23/11/2026
- **Rotazione format controllata**: prima di scegliere il format del Reel, contare in CONTENT_LOG.md gli ultimi 7 giorni; "Versetto spiegato" e "Versetto che risponde a un'emozione" massimo 2 volte a settimana ciascuno (nella settimana 17-23/11 sono stati 6 su 7).
- **Prova orari 24-26/11 (solo Instagram)**: carosello alle 13:00 e Reel alle 19:30; confronto nel report del 30/11 con la settimana precedente (caroselli 377-1.152 alle 19:30, Reel 390-812 alle 13:00).
- **Avvento (dal 29/11)**: percorso "4 settimane per preparare il cuore", un contenuto-guida ogni domenica, senza collegare i Reel in serie.
- **YouTube**: se lo Short va in errore per limite giornaliero, riprogrammarlo il giorno dopo solo se il testo non è legato alla data; altrimenti adattare il testo.

## 11. Nuova direzione (dal 23/11/2026, voluta dal proprietario): riferimento "Fear Not Mentality"
Il proprietario ha indicato @fearnotmentality come riferimento: prendere ciò che funziona nel suo stile e renderlo **italiano e nostro**, senza copiare.

### Cosa sappiamo del riferimento (analisi del profilo Instagram, 23/11/2026)
Analisi fatta guardando il profilo da un account collegato, senza interagire. Le visualizzazioni sono pubbliche solo per i Reel; per i caroselli Instagram mostra solo mi piace, commenti e ricondivisioni, quindi i caroselli sono ordinati per mi piace.

#### A. Dati osservati
**Profilo:** 520K follower, 869 post, 67 seguiti, spunta blu. Categoria "Abbigliamento (brand)". Bio: "Christian Faith-Based Brand🗡️ / SHOP & Spotify Playlist⬇️", link a fearnotmentality.com e altri 2, Threads. In evidenza: Spotify, Merch, Collabs, Wallpapers. Tre post fissati: foto B/N con la frase "TRAIN WITH PURPOSE. LIVE FEARLESS.", grafica "LISTEN NOW", il Reel da 3,1 Mln. Il fondatore commenta come @fearnotandrew.

**Frequenza (168 Reel letti, dall'8/5/2025 al 19/11/2026):** in media 2-3 Reel a settimana (13-15 al mese tra febbraio e luglio 2026, 9-10 al mese tra agosto e ottobre). Tra ottobre e novembre 2026 si aggiungono circa 2 caroselli a settimana, quindi 4-5 post a settimana in tutto. La domenica pubblica quasi mai (8 Reel su 168). Ora di pubblicazione: soprattutto tra le 3 e le 4 UTC (4-6 del mattino in Italia, secondo l'ora legale).

**Visualizzazioni dei Reel:** mediana 105K e media 177K. Negli ultimi 3 mesi la mediana è 97K, con un minimo di 21,7K e massimi a 660K e 522K.

**I 15 Reel più visti** (visualizzazioni · mi piace / commenti / ricondivisioni / invii · durata · data):
| # | Visual. | Interazioni | Durata | Data | Didascalia | Apertura a schermo (primi 3 s) |
|---|---|---|---|---|---|---|
| 1 | 3,1 Mln (fissato) | 381K / 1.049 / 7.195 / 45.648 | 62 s | 8/5/25 | "Remember, you are a soldier of God." | "ROMANS 8:31 · WHAT [shall we then] SAY…" |
| 2 | 941K | 112K / 412 / 8.381 / 13.092 | 81 s | 25/8/25 | "Focus on God, not your storms." | "WHEN I'M AFRAID · I WILL REMEMBER · PSALM 56" |
| 3 | 854K | 100K / 422 / 2.038 / 13.046 | 62 s | 10/7/25 | "When God calls, answer." | "…THAT DREAM FOR… THAT VISION THAT…" |
| 4 | 827K | 91K / 287 / 5.192 / 7.833 | 60 s | 14/8/25 | "Drill these verses into your heart." | "ROMANS 8:31 · WHAT SHALL WE…" |
| 5 | 761K | 63K / 199 / 5.553 / 5.619 | 23 s | 12/2/26 | "I only follow the Lord." | "NOBODY… LORD" |
| 6 | 706K | 77K / 348 / 7.860 / 10.074 | 60 s | 8/9/25 | "I will fear no evil." | "PSALM 23:4 · …WALK THROUGH THE…" |
| 7 | 660K | 61K / 1.381 / 11.568 / 24.996 | 117 s | 10/9/26 | "This is the hour to take a stand for Christ." + "Speaker: @philipamitchell" | "THE MAN YOU SAID YOU FOLLOW · HE WASN'T A COWARD" |
| 8 | 620K | 22K / 260 / 2.228 / 5.293 | 35 s | 10/7/26 | "It's no longer I who live, but Christ who lives in me. @thenotoriousmma" | Spezzone di conferenza stampa UFC: "Hey Connor, you've spoken about… this week" |
| 9 | 614K | 87K / 352 / 9.199 / 12.474 | 94 s | 11/11/25 | "Be a warrior of God." (audio del brand "Who Can Be Against Us?") | "WHAT SHALL WE…" (di nuovo Romani 8,31) |
| 10 | 612K | 72K / 246 / 6.222 / 8.089 | 60 s | 3/9/25 | "Through the pain, Gods glory will break through." (audio del brand "The Pain") | "I THANK GOD · FOR THE PAIN" |
| 11 | 601K | 50K / 163 / 5.000 / 3.650 | 27 s | 2/7/26 | "My heart will not fear." | "[Salmo 27] verse 1 through 3 · The Lord is my light" |
| 12 | 524K | 60K / 179 / 907 / 10.906 | 40 s | 3/6/25 | "God created you with purpose." + "Speaker: Cliffe Knechtle" | parole singole su un ragazzo nel bosco |
| 13 | 522K | 33K / 191 / 1.855 / 2.581 | 30 s | 12/8/26 | "Remember that." | "YOUR… KEEPING…" su spezzone di film storico (re con maschera d'argento) |
| 14 | 328K | 28K / 276 / 4.030 / 5.809 | 63 s | 11/3/26 | "Get up, my friend." | "PROVERBS 24:16 · FOR THE RIGHTEOUS…" (il giusto cade sette volte e si rialza) |
| 15 | 321K | 32K / 200 / 5.684 / 5.434 | 78 s | 19/8/26 | "Head up, you will overcome warrior." | "PSALM 23:4 · WALK…" |

**I caroselli più recenti** (mi piace / commenti / ricondivisioni):
| Data | Didascalia | Interazioni | Struttura vista |
|---|---|---|---|
| 14/10/26 | "Remember who stands with you." | **88.954 / 450 / 10.201** | slide 1: illustrazione scura (Gesù e un guerriero davanti a giganti) con dialogo "Ready my child?" / "Ready."; slide 2: fondo nero con frase serif bianca ("The giant in front of you is never greater than the God who walks beside you."); slide 3: foto del brand (uomo con cappello "fear no evil") |
| 27/10/26 | "ALL glory to God." | 30.961 / 93 / 4.500 | B/N con testo |
| 11/10/26 | "Glory to God." | 20.740 / 88 / 2.155 | B/N con testo |
| 7/11/26 | "Jesus is King." | 17.591 / 107 / 1.754 | B/N con testo |
| 17/10/26 | "It's always Glory to God." | 12.516 / 62 / 1.706 | B/N con testo |
| 31/10/26 | "Darkness has no dominion here." | 9.853 / 78 / 1.151 | B/N, poster |
| 24/10/26 | "You don't just pray for the harvest. You faithfully sow the seeds…" | 8.269 / 83 / 796 | poster e testo |
| 4/11/26 | "Whatever it takes. I trust you, God." | 6.862 / 17 / 789 | poster e testo |
| 16/11/26 | versetto completo (Romani 8,11) | 4.794 / 31 / 359 | "It's just a Bible verse." → "The verse…" → il versetto → foto del brand |
| 12/11/26 | "Your bravery and service will never be forgotten." (Veterans Day) | 2.979 / 15 / 225 | B/N, soldato |
| 21/10/26 | promo "Fear Not Performance available Sunday" | 411 / 6 / 28 | lancio prodotto |

**Stile grafico (visto):**
- Quasi tutto in bianco e nero o molto desaturato e scuro: notte, bosco d'inverno o d'autunno, tunnel, grate, campo al tramonto.
- Protagonista quasi sempre un uomo con felpa nera e cappuccio, cappello o berretto, spesso di spalle, a capo chino o a mani giunte, e con capi del brand ben visibili ("fear not", "FEAR NO EVIL", "JESUS IS KING").
- Pochi elementi di repertorio: spezzoni di film su Gesù o sulle crociate e di una conferenza stampa UFC.
- Testo nei Reel: sottotitoli bianchi che seguono la voce, 1-3 parole alla volta, al centro-basso. Due famiglie di font: sans-serif maiuscolo spaziato (2025) e serif condensato o corsivo, anche minuscolo (2026).
- Copertine con una sola parola o un riferimento ("SEND", "WILL", "JEREMIAH 29:11", "THROUGH THE VALLEY").
- Nessun colore d'accento.
- Caroselli: fondo nero, una frase serif bianca centrata e piccola, logo in basso; ultima slide con foto del prodotto.

**Durata:** i Reel più visti durano quasi tutti **60-117 s**; solo 4 su 15 stanno sotto i 35 s.

**Voce:** sottotitoli in prima persona ("I will remember", "I thank God for the pain"). Alcuni Reel citano un predicatore nella didascalia ("Speaker: …"). Due Reel usano audio del brand con un titolo ("Who Can Be Against Us?", "The Pain"). Non ho potuto ascoltare l'audio: so cosa viene detto solo dai sottotitoli.

**Didascalie:** una sola frase breve (2-10 parole) che riassume il messaggio, poi tre o quattro "•" su righe separate, poi gli hashtag. Nessun invito esplicito a condividere, commentare o seguire nelle didascalie lette (15 Reel, 11 caroselli e le anteprime della griglia) (l'unico è nella bio: "SHOP & Spotify Playlist⬇️"). Non ho visto la fine dei video, quindi non so se ci sono inviti a schermo nel finale.

**Hashtag:**
- Fino all'autunno 2025 erano 21-28, sempre gli stessi: #christianmotivation #motivation #fearnot #fearless #God #Jesus #jesusisking #faith #manofgod #inspiration #mentality #strong #spirituality #fyp #fypage #foryou #explore #explorepage #explorer #reels #reelsvideo, più qualcuno a tema.
- Dal 2026 sono **5**, quasi fissi: #christianmotivation #motivation #fearless #fearnot #god (a volte #jesus, #trustgod, #nevergiveup). Nei caroselli non ci sono hashtag.

**Commenti più frequenti:**
- Nella grande maggioranza "Amen" ed emoji (🙏🔥❤️🙌).
- Sotto i contenuti più forti arrivano anche:
  - versetti citati dagli utenti ("If the world hates you…" con 684 mi piace, "No weapon formed against me shall prosper");
  - risposte che riprendono la frase del post ("Ready." "Here am I Lord, send me", "Goliath, you are done.", "Fear not");
  - testimonianze personali lunghe, come un papà che racconta la leucemia del figlio di 4 anni finita la chemio (228 mi piace e 18 risposte);
  - "I needed this this morning" e "If you need ANY MOTIVATION THIS IS IT";
  - richieste di merch ("I NEED THAT HAT, AND THAT T SHIRT").
- Qualche commento spam.

#### B. Deduzioni (da verificare con i nostri dati)
- **Il formato che rende:** un versetto letto e "fatto proprio" in prima persona, con il riferimento biblico dichiarato nei primi 1-2 secondi (Rm 8,31; Sal 23,4; Sal 56; Sal 27,1-3; Pr 24,16). Romani 8,31 apre 3 dei 15 Reel migliori: quando un versetto funziona, lo **ripubblicano** con un montaggio nuovo (il n. 1 e il n. 3 hanno la stessa durata e la stessa scena).
- **Il motore della crescita sono gli invii in privato:** il Reel da 3,1 Mln ha 45.648 invii, e quello con più invii dopo di lui (24.996) è il più provocatorio ("The man you said you follow wasn't a coward"): si manda a qualcuno ciò che "parla a lui". Il loro carosello migliore ha 10.201 ricondivisioni con 450 commenti: si condivide più di quanto si commenti.
- **L'identità visiva è più forte di ogni singolo post:** stesso personaggio, stesso buio, stessi vestiti. Si riconosce senza leggere il nome. Il marchio di abbigliamento è il fine commerciale, e i contenuti sono il catalogo.
- **Hook di scontro**, come "The man you said you follow wasn't a coward" (24.996 invii, 1.381 commenti): sfidano chi si dice cristiano ma vive tiepido. È il Reel con più commenti dopo quello fissato.
- **Il calo recente** (mediana scesa a circa 97K e Reel sotto i 60K) arriva insieme a video più brevi e a molti caroselli: non basta per dire che la brevità renda meno, ma i Reel lunghi (60 s e oltre) restano quelli con più visualizzazioni.
- **L'ora (4-6 del mattino italiane) corrisponde alla sera negli Stati Uniti:** pubblicano per il loro pubblico, non per l'Europa. Per noi l'orario va scelto sui nostri dati.
- **Cose da NON imitare:** spezzoni di film e di personaggi famosi (problemi di diritti, e per noi tono sbagliato), immagini di Gesù prese da film, audio in inglese di predicatori.

### Cosa prendiamo (adattato all'Italia)
1. **Un mantra riconoscibile.** Il nostro è **"Alzati. Dio non ha finito con te."**: firma parlata o scritta nei contenuti del registro forte. È radicato nel Vangelo («Alzati», Mc 5,41 · Lc 7,14 · Gv 5,8; da verificare ogni volta sul testo CEI) e non ha un tono militaresco.
2. **Frasi d'impatto brevi.** Massimo 8-10 parole a schermo, al "tu", con una sola parola chiave evidenziata in oro (font `impact`).
3. **Fede come forza.** Il coraggio non è assenza di paura ma fiducia in Dio. Battaglie italiane vere: il lavoro che manca o schiaccia, i figli, la malattia, la separazione, la solitudine, il ricominciare a 40-50 anni, l'ansia. Niente estetica "palestra americana": la nostra "battaglia" è la vita quotidiana delle famiglie.
4. **Coerenza di brand.** Stessa firma, stesse serie riconoscibili, stessi due registri visivi.

### Cosa NON prendiamo
Toni aggressivi o di superiorità, "mentalità vincente" senza grazia, slogan in inglese, frasi già famose di altri creator (mai copiarle: verificare sempre l'originalità con una ricerca), merchandising (non ora).

### Due registri che si alternano (mai solo consolazione)
| Registro | Obiettivo | Stile | Voce |
|---|---|---|---|
| **FORTE** (motivazione cristiana, forza mentale, coraggio, rinascita, verità che scuotono) | condivisioni, commenti, nuovi follower | clip drammatiche (tempesta, vetta, onde, notte, chi lotta), velatura scura, font `impact` maiuscolo con 1 parola in oro, tagli netti | voce ufficiale con tag `[intense]` `[confident]` `[firmly]`, ritmo deciso |
| **CUORE** (profondo, emozionante: famiglia, lutto, perdono, Gesù vicino) | salvataggi, commenti personali | luce calda, scene di vita vera, serif corsivo | voce ufficiale `[softly]` `[warmly]` |
Ritmo settimanale indicativo: **4 giorni FORTE, 3 giorni CUORE** per il Reel. Nello stesso giorno il carosello o le storie possono usare l'altro registro, così il profilo resta vario. Annotare il registro in CONTENT_LOG.md per confrontarli nel report del lunedì.

### Serie fisse (riconoscibili, numerate "Parte 1, 2…")
- **"Alzati"** (FORTE): un personaggio della Bibbia caduto e rialzato, raccontato in 15 s. Hook-scontro, poi la svolta di Dio. Esempi: Pietro ha rinnegato tre volte e Gesù gli affida la Chiesa; Davide era il più piccolo e nessuno lo aveva invitato; Elia voleva morire sotto una ginestra; Giuseppe venduto dai fratelli.
- **"Verità che fa bene"** (FORTE): una frase scomoda ma amorevole che fa pensare ("La tua fede non si vede quando va tutto bene"). Hook da commento e da condivisione.
- **"Allenamento dell'anima"** (FORTE, carosello da salvare): 5-7 regole pratiche di forza interiore cristiana con versetto (per esempio "5 cose che un cristiano forte fa quando tutto crolla").
- **"Lettera da Dio"** (CUORE, carosello): già sperimentata il 23/11, misurare i risultati.
- **"Per chi combatte"** (CUORE/FORTE): messaggio a una persona precisa (chi è in ospedale, chi ha perso il lavoro, il papà separato, la mamma sola).

### Leve di coinvolgimento (da ruotare, una per contenuto)
- **Condivisione:** "Invialo a chi sta combattendo in silenzio" (la più importante per Instagram: invii per copertura).
- **Commento-parola:** "Scrivi IN PIEDI se oggi non molli" e "Scrivi il nome di chi deve leggerlo". Rispondere ai primi commenti (azione del proprietario).
- **Salvataggio:** "Salvalo per il giorno in cui vorrai mollare."
- **Domanda polarizzante gentile:** "Paura o fede: cosa vince oggi in te?"
- **Loop:** l'ultima frase richiama la prima, così si riguarda.
- **Serie:** "Parte 2 domani" solo quando la parte 2 è già pronta.

### Regole di qualità (prima della quantità)
- Un solo Reel al giorno, ma con hook in 1-2 s (frase-scontro o domanda diretta, testo dal primo fotogramma), una sola idea e 10-15 s.
- Ogni frase forte va **verificata come originale** (ricerca web): se esiste già come citazione famosa, riscriverla.
- Mai durezza verso chi soffre: si scuote la paura, non la persona. Ogni contenuto forte deve lasciare speranza.
- Clip per il registro FORTE già in catalogo: uomo-solo-campo-temporale, onde-cielo-tempesta, temporale-fulmini-notte, uomo-vetta-braccia-alba, ragazzo-mani-giunte, uomo-sconforto-croce, vigile-fuoco-maschera, soccorritori-neve, persona-strada-notte, scalinata-parco-salita. Servono altre clip "di lotta e rinascita" (corsa all'alba, mani che lavorano, salita in montagna, uomo che si rialza): chiederle al proprietario nel report settimanale.

### Misurare
Ogni lunedì confrontare FORTE e CUORE per visualizzazioni, invii o condivisioni, salvataggi, commenti e follower. Dopo 2 settimane spostare il rapporto 4/3 verso il registro che rende di più. Obiettivo concreto: portare la visione media dei video da 4,5-6 s a oltre 7 s e le condivisioni dei Reel IG oltre 10.

### Correzioni dopo l'analisi del 23/11 (valgono più delle regole sopra quando sono in conflitto)
1. **Riferimento biblico nel primo secondo.** Aprire con il riferimento a schermo (per esempio "SALMO 23,4" o "ROMANI 8,31"), poi il versetto detto in prima persona ("Anche se cammino in una valle oscura…"), testo CEI sempre verificato. "Alzati" trova un appoggio forte in **Proverbi 24,16** ("il giusto cade sette volte e si rialza"), da usare nella serie "Alzati".
2. **Durata: provare anche i Reel lunghi.** Accanto ai Reel da 10-15 s, ogni settimana 1-2 Reel da 40-60 s con voce narrante continua e sottotitoli che seguono la voce, 1-3 parole alla volta. Confrontare tempo di visione e invii nel report del lunedì.
3. **Stile visivo del registro FORTE:**
   - bianco e nero o molto desaturato, scuro, con un solo soggetto (persona di spalle, mani giunte, strada di notte, bosco d'inverno);
   - sottotitoli bianchi piccoli al centro-basso, invece del testo grande;
   - l'oro resta solo per la parola chiave della copertina.
   Niente spezzoni di film o di personaggi famosi, niente immagini di Gesù tratte da film.
4. **Riprendere i versetti che funzionano.** Quando un Reel supera il doppio della nostra mediana, ripubblicare lo stesso versetto dopo 4-8 settimane con clip e montaggio nuovi (annotarlo in CONTENT_LOG.md).
5. **Caroselli in 3 slide.**
   - Slide 1: scena con un dialogo breve ("Sei pronto, figlio mio?" / "Pronto.").
   - Slide 2: fondo nero con una sola frase serif bianca.
   - Slide 3: chiusura con firma o versetto.
   In alternativa il formato "È solo un versetto della Bibbia." → "Il versetto…" → versetto.
6. **Didascalie corte.** Una frase-sintesi di 2-10 parole, poi l'eventuale invito. **Lui non mette inviti né nella didascalia né nei caroselli, noi sì:** abbiamo pochi follower e ci serve l'invio. Restano attive le leve sopra: una per contenuto, come ultima riga e non come muro di testo.
7. **Hashtag: 5 fissi e coerenti**, sempre gli stessi più 1 a tema (per esempio #fedecristiana #preghiera #vangelodelgiorno #dio #gesù + 1). Basta con le liste lunghe.
8. **Commenti da favorire.** Frasi a cui si risponde con una parola o un versetto ("Scrivi PRONTO", "Rispondi con il tuo versetto della battaglia"). Rispondere alle testimonianze personali (azione del proprietario): sotto il suo post migliore sono la cosa più apprezzata.

### Divisa FORTE e protagonista anonimo (decisione del proprietario, 23/11/2026)
Il proprietario **non compare nei video**. La riconoscibilità che @fearnotmentality ottiene con il suo fondatore la otteniamo con un **protagonista anonimo** e una **"divisa" visiva fissa**, solo per i Reel del registro FORTE. Il registro CUORE resta vario e luminoso come oggi.

**La divisa (sempre uguale, così si riconosce):**
- Fondo: una sola clip con un uomo **senza volto visibile** (di spalle, in silhouette, incappucciato o a mani giunte). Con `"grade": "bn"` va in bianco e nero morbido.
- Niente particelle di luce (`"particles": false`).
- Primo fotogramma: solo il riferimento biblico in `impact`, oro, per esempio `*SALMO 23,4*`. È l'unico oro del video.
- Poi sottotitoli piccoli e bianchi al centro-basso (`"style": "caption"`) che seguono la voce, una frase per scena.
- Voce ufficiale ElevenLabs in prima persona: versetto CEI detto per intero, poi 3-5 frasi semplici e concrete sulla vita italiana (lavoro, ospedale, figli, solitudine).
- Ultima scena sempre: «Alzati. Dio non ha finito con te.»
- Durata 35-45 s, un Reel FORTE con la divisa 3 volte a settimana.

**Perché non contraddice la sezione 1 ("mai ripetere gli sfondi"):** la clip cambia ogni volta, mentre restano fissi trattamento, protagonista e tipografia. Valgono sempre le regole delle 3 settimane per la stessa clip e degli 8 sfondi.

**Clip adatte già in catalogo** (uomo senza volto in primo piano):
uomo-cappuccio-lago-nuvole (attenzione: difetto d'immagine sulla spalla, guardare i fotogrammi) · persona-riva-torrente-montagna · persona-strada-notte · uomo-solo-campo-temporale · uomo-collina-tramonto-silhouette · uomo-molo-faro-nebbia · uomo-cammina-pontile-nebbia · uomo-casa-diroccata-albero · uomo-albero-solitario-alba · uomo-albero-tramonto-campo · uomo-pontile-alba · uomo-cammina-verso-sole · uomo-vetta-braccia-alba (solo i primi 9 s: `"clip_end": 9`) · uomo-terrazza-mare-nuvole · uomo-prega-chiesa-luce (solo 0,75-2,8 s: nel resto si vede il profilo) · persona-albero-bianconero · uomo-pxb282995 (bosco d'inverno, Pixabay) · uomo-pxb99730 (inginocchiato davanti alla croce, Pixabay) · uomo-pxb202743 (strada di campagna all'alba, di spalle, Pixabay, 6/12) · uomo-pxb202753 (sentiero all'alba, di spalle, Pixabay, 6/12) · uomo-pxb212476 (bosco, di spalle con cappuccio, Pixabay, 6/12) · uomo-pxb212477 (strada sterrata tra i pini, di spalle, Pixabay, 10/12) · uomo-pxb210786 (entra nel bosco al tramonto con lo zaino, di spalle, Pixabay, 10/12) · uomo-pxb298105 (silhouette che corre nella nebbia verso il sole, Pixabay, 10/12) · uomo-pxb160975 (bosco di pini nella nebbia, di spalle, Pixabay, 10/12) · uomo-pxb212474 (scavalca un tronco caduto nel bosco, di spalle, Pixabay, 20/12) · uomo-pxb149591 (si allontana su un sentiero di campagna d'inverno, di spalle, Pixabay, 20/12) · uomo-pxb160973 (si allontana nella nebbia, di spalle, Pixabay, 20/12).
Dal 23/11 le nuove clip arrivano in automatico da Pixabay (ISTRUZIONI.md, "Nuove clip automatiche"): l'attività serale le richiede quando ne restano meno di 6 libere e le verifica una per una.

**Caroselli FORTE con la stessa divisa:** slide 1 con un fotogramma B/N di una di queste clip e la frase-hook; slide 2 nera con una sola frase serif bianca; slide 3 con versetto e firma.

**Bozze pronte:** `programmi/BOZZE_FORTE.md` (Proverbi 24,16 · Salmo 23,4 · Romani 8,31).

### Come si integra con il piano 24-30/11 (sezione 10)
Le decisioni del report restano valide. L'esperimento "affermazione forte nel primo fotogramma" si fa nel registro FORTE con font `impact`. I format nuovi della rotazione ("Se stai leggendo questo…", "Parabola in 15 secondi", "Preghiera per…") si possono girare in entrambi i registri. Per le ricorrenze delicate (25/11, violenza sulle donne) si usa il registro CUORE (dignità e protezione) e mai toni da battaglia.

## 12. NUOVE REGOLE DI PUBBLICAZIONE (dal 24/11/2026, decisione del proprietario)
**Aggiornamento 25/11 sera (precedenza su questa sezione):** musica obbligatoria su tutto e lavoro tutto autonomo → immagini animate con musica in automatico (vedi avviso 🎵 in testa al file). Restano valide: niente voce, frasi e divisa FORTE/CUORE, orari, varietà.

Valgono più di ogni regola precedente (sezioni 8-11 comprese) in caso di conflitto.

**Niente video.** Nessun Reel, Short o video in nessuna nuova programmazione. La divisa FORTE, la voce ElevenLabs e le clip si usano solo come fotogramma/immagine di sfondo, mai come video. Il registro FORTE/CUORE e il riferimento @fearnotmentality (frasi brevi, assolute, mantra «Alzati. Dio non ha finito con te.») restano validi, applicati alle immagini.

**Instagram:** solo Storie e post fotografici (immagine singola o carosello, 4:5 1080x1350). Ogni contenuto ha una frase emozionante, significativa e coinvolgente. Sempre musica di sottofondo.
**TikTok:** solo post fotografici (photo mode, 1080x1920, 5-6 immagini) e Storie. Immagini curate con frasi profonde, motivazionali e spirituali. Sempre musica di sottofondo.
**YouTube:** solo post della scheda Community (testo, immagine 1:1 fino a 10, sondaggio con max 4 opzioni da 65 caratteri, quiz). Mai Short o video.

**Limiti tecnici verificati (24/11/2026):**
- Musica: le API di Instagram e TikTok non permettono a Buffer di aggiungere musica a foto, caroselli e Storie ([Buffer Help](https://support.buffer.com/en-us/articles/adding-music-stickers-and-other-effects-to-instagram-and-tiktok-posts-G5QrWfQL4k); [Instagram Audio API](https://developers.facebook.com/docs/instagram-platform/content-publishing/audio-api/) solo per i Reels). Quindi **tutti i post Instagram e TikTok si programmano in modalità promemoria** (`schedulingType: "notification"`): all'orario il proprietario riceve la notifica dell'app Buffer, apre il post e aggiunge dall'app la musica (e gli sticker sondaggio/domanda nelle Storie). Nel programma del giorno indicare per ogni contenuto il **mood musicale e le parole da cercare nella libreria dell'app** (mai titoli inventati).
- TikTok Storie: Buffer non le gestisce in automatico; si programma un promemoria con testo che inizia "Da pubblicare come STORIA TikTok".
- YouTube Community: Buffer accetta solo video su YouTube, quindi il post Community si prepara completo nel programma del giorno (testo, opzioni del sondaggio o immagine in media/AAAA-MM-GG/) e lo pubblica il proprietario dall'app YouTube.

**Programmazione quotidiana (orari ben distribuiti, dai dati Buffer 10-24/11):**
| Ora | Canale | Contenuto |
|---|---|---|
| 08:00 | Instagram | Storia 1 (Vangelo/frase del mattino) – dato: Storie del mattino 175 visualizzazioni medie contro 151 della sera |
| 08:30 | TikTok | post fotografico 5-6 immagini – deduzione: il pubblico TikTok del proprietario è molto più attivo al mattino (13.570 visualizzazioni medie 7-10 contro 1.103 dei nostri video alle 20:30) |
| 09:00 | YouTube | post Community (sondaggio 2-3 volte a settimana, altrimenti immagine + testo) – pubblicato dal proprietario |
| 12:30 | Instagram | carosello 5-7 slide (test: alle 19:30 i caroselli calavano, 520 → 182 di copertura) |
| 19:30 | Instagram | foto singola con frase forte (miglior contenuto statico nostro: 1.166 visualizzazioni, 17/11) |
| 21:00 | Instagram | Storia 2 con domanda/sondaggio |
| 21:15 | TikTok | Storia (stessa immagine della Storia 2 o una dedicata) |
Rivedere gli orari ogni lunedì nel resoconto settimanale.

**Varietà:** temi alternati (fede, speranza, motivazione, famiglia, riflessioni sulla vita, difficoltà), mai la stessa frase o lo stesso sfondo; controllo del formato prima di ogni programmazione (4:5 per IG feed, 9:16 per Storie e TikTok, 1:1 per YouTube).

## 12. Canali dal 26/11/2026 (decisione del proprietario)
- Buffer: Instagram (6afb11adece6dfde5fe4ec9a), TikTok (6afb1233ece6dfde5fe4f23c) e **pagina Facebook VoceInteriore2025 (6b083a7b8541f09ecbafcb02, type page)**. Mai il profilo personale del proprietario.
- YouTube tolto da Buffer: niente Short. Ogni giorno solo il post Community (immagine 1:1 + testo) che il proprietario pubblica a mano alle 09:00 (promemoria alle 08:53).
- Facebook: Reel verticali (i Reel del giorno, con testo scritto apposta), didascalia con frase-sintesi, invito a condividere/commentare, 2-3 hashtag. Primo giorno: 26/11 (Reel FORTE Salmo 23,4 alle 18:00, Reel Luca 21,28 alle 21:00); orari da affinare con i dati.

## 13. Instagram più leggero dal 29/11/2026 (decisione del proprietario) – HA LA PRECEDENZA su sezioni 8-12
Obiettivo: non appesantire il profilo. Su Instagram ogni giorno solo:
| Ora | Contenuto |
|---|---|
| 08:00 | Storia del mattino |
| 21:00 | Storia della sera |
| **un solo contenuto nel feed, a giorni alterni:** | |
| 12:30 | giorno CAROSELLO: carosello 5-7 slide (orario migliore per i caroselli, dati 24-26/11) |
| 19:30 | giorno REEL: un Reel (orario migliore per i Reel, dati 24-26/11) |

- Mai carosello e Reel nello stesso giorno, niente foto singole aggiuntive nel feed. (La preghiera del mattino del proprietario resta sua e non conta.)
- Alternanza: si guarda su Buffer cosa è uscito nel feed Instagram il giorno prima. Se ieri c'era un Reel → oggi carosello; se ieri c'era un carosello → oggi Reel. Calendario di partenza: 29/11 carosello, 30/11 Reel, 1/12 carosello, 2/12 Reel e così via.
- I Reel FORTE con la divisa cadono nei giorni REEL di Instagram.
- TikTok, pagina Facebook e post Community YouTube: invariati (sezioni 11-12). Il video del giorno si può comunque usare su TikTok e Facebook anche nei giorni carosello di Instagram.

## 14. Decisioni del report del 30/11/2026
- **Orari confermati su Instagram** (prova 24-26/11): Reel alle 19:30 (561-1.447 visualizzazioni contro 390-812 alle 13:00) e caroselli alle 12:30 (557-1.009 contro 377 del calo serale).
- **Reel FORTE con divisa = format principale** per visualizzazioni, tempo di visione e condivisioni (IG 11,9 s medi contro 6,4 s; TikTok 1.689 visualizzazioni medie contro 884). Restano 3 a settimana.
- **Prova TikTok al mattino 1-7/12:** i contenuti FORTE su TikTok alle 08:30 (26/11 mattino 2.201 contro 999-1.751 delle 20:30). Confronto nel report del 7/12.
- **Facebook alle 21:00 invece delle 18:00 (1-7/12)**, con testo scritto apposta e domanda vera a cui si risponde con una parola (niente "engagement bait"). Se dopo 4 post la copertura resta sotto 100, chiedere al proprietario di controllare il post del 28/11 sulla pagina.
- **Nei giorni CAROSELLO almeno 1 volta a settimana un post CUORE "frase-consolazione"** sul modello del 25/11 (frase concreta e tenera + versetto + invito al salvataggio: 4.136 visualizzazioni, 43 salvataggi, 5 follower).
- **Avvento:** ogni domenica la guida "settimana N di 4"; se la domenica è giorno REEL su IG, esce come Reel slideshow.
- **Varietà:** layout "sinistra" e "basso" almeno 3 volte a settimana; libreria musicale di soli 4 brani propri: chiedere al proprietario brani nuovi.

## 15. Decisioni del report del 7/12/2026
- **TikTok alle 08:30 diventa la regola** per FORTE e CUORE (prova 1-7/12: FORTE al mattino in media 4.036 visualizzazioni contro 1.689 dei FORTE serali). Le 20:30 non si usano più.
- **Facebook, una variabile alla volta:** 7-10/12 video pubblicati come **post** (non Reel) alle 21:00. Se superano 100 di copertura si tiene il tipo post; se no, 11-13/12 si prova anche l'orario 07:00. I nostri Reel FB 30/11-3/12 hanno avuto 8-10 di copertura, mentre la preghiera del proprietario (post) il 5/12 è arrivata a 3.685.
- **Avvento:** la settimana 2 (6/12) è saltata per il blocco delle attività. Il 13/12 (Gaudete, giorno REEL) esce la guida "settimana 3 di 4: la gioia" come Reel slideshow. 8/12 Immacolata = carosello CUORE "frase-consolazione".
- **Esperimento 12/12:** carosello CUORE "bilancio dell'anno con Dio" (tendenza di dicembre adattata).
- **Frase-consolazione:** la foto con frase del proprietario del 30/11 (19.192 visualizzazioni, 174 salvataggi, 69 follower) conferma il format del 25/11. Resta almeno 1 a settimana nei giorni CAROSELLO.

## 16. Decisioni del report del 14/12/2026
- **Facebook alle 07:00 (15-18/12)**, sempre come post video. Il tipo "post" il 7-10/12 ha portato la copertura a 137-220 (contro 8-10 dei Reel), ma dall'11/12 la pagina intera è tornata a 0-9, anche i post del proprietario. Se alle 07:00 torna sopra 100 si tiene; altrimenti resta il problema di pagina (controllo del proprietario in Meta Business Suite).
- **TikTok 08:30 per FORTE e CUORE, alternati.** Il CUORE del 12/12 (bilancio dell'anno, Mt 17,12) ha fatto 7.150 visualizzazioni e 87 condivisioni, oltre il doppio della mediana: ripubblicare lo stesso tema con montaggio nuovo tra metà gennaio e inizio febbraio.
- **Reel FORTE con divisa** resta il format principale su Instagram (media 867 visualizzazioni e 11,7 s contro 556 e 7,4 s dei caroselli animati, 5ª settimana di fila).
- **Esperimento 16-24/12:** Storie del mattino "Novena · giorno N di 9" (conto alla rovescia adattato dalle tendenze di dicembre).
- **Ricorrenze:** 20/12 IV domenica di Avvento = guida "settimana 4 di 4" (giorno REEL, Reel slideshow); 21/12 contenuto CUORE "per chi vive un Natale difficile".
- **Varietà:** basta un solo brano per tutti i Reel FORTE (proprio-musica usato 4 volte su 4): alternarlo con i brani CC0 epici. Layout "alto" troppo usato (12 su 43): più "sinistra" e "grande".

## 17. RISTRUTTURAZIONE dal 16/12/2026 (decisioni del proprietario del 15/12) – HA LA PRECEDENZA su sezioni 8-16 e sull'avviso 🎵 del 25/11 dove sono in conflitto
**Obiettivo unico: più follower.** Analisi completa in `reports/2026-12-15-analisi-follower.md`.

**Perché si cambia (dati Buffer 17/11-15/12):**
- Il solo post nostro che ha portato follower è la **foto statica con frase del 25/11** «Dio conta anche i tuoi capelli. Figurati le tue lacrime.»: 12.169 visualizzazioni, 127 salvataggi, 79 condivisioni, **25 follower**. La foto del proprietario del 30/11 «Non ogni porta chiusa è un rifiuto»: 34.962 visualizzazioni, 292 salvataggi, 673 condivisioni, **125 follower**.
- Da quando tutto esce come video animato con musica (26/11), nessun nostro contenuto Instagram ha superato 1.513 visualizzazioni; nell'ultima settimana i Reel e i caroselli animati sono scesi a 764 visualizzazioni di media. Buffer non dà i follower per i video.
- Le Storie restano a circa 90 visualizzazioni e meno di 1 risposta: le vedono solo i follower, non ne portano di nuovi.

**Canali:** solo Instagram e TikTok (Facebook chiuso dal 16/12). YouTube: solo il post Community a mano.

**Instagram, ogni giorno:**
| Giorno | Ora | Contenuto |
|---|---|---|
| giorno REEL (a giorni alterni) | 19:30 | Reel FORTE con divisa (sezione 11), con voce e musica, invariato |
| giorno FOTO (a giorni alterni) | 19:30 | **foto statica SENZA musica** (`post.jpg` 1080x1350, Buffer `type: "post"`), oppure carosello statico 3-5 slide (`slide_n.jpg`) al massimo 1 volta a settimana |
| tutti i giorni | 21:00 | **una sola Storia** (la Storia delle 08:00 è tolta), con una domanda a cui rispondere in privato |
- Alternanza come prima: ieri Reel → oggi FOTO; ieri FOTO → oggi Reel. Il primo giorno FOTO è il 17/12 (16/12 giorno REEL).
- **I caroselli animati e i video CUORE su Instagram sono tolti** (media 556 visualizzazioni, 0-5 salvataggi).

**La foto (il format su cui puntiamo):** modello del 25/11 e del 30/11.
- Una frase grande, concreta e tenera, 8-15 parole, che "parla a una persona" (per chi è stanco, per chi ha una sedia vuota, per chi aspetta una risposta…). Massimo 1 parola in evidenza.
- Sfondo pulito e leggibile, sempre diverso (regole sugli sfondi invariate).
- Didascalia: prima riga = la frase; poi 2-3 righe di spiegazione con il versetto CEI; poi un solo invito: **salvataggio** ("Salvala per quando ne avrai bisogno") o **invio** ("Mandala a chi aspetta una risposta"). Hashtag 5 fissi.
- Ogni frase va verificata come originale con una ricerca web (mai frasi famose di altri).

**TikTok:** 1 video al giorno alle **20:30** (decisione del proprietario del 16/12, vedi "NIENTE VIDEO AL MATTINO" qui sotto; sostituisce le 08:30). I modelli da seguire sono il CUORE del 12/12 (8.834 visualizzazioni, 106 condivisioni) e le preghiere del proprietario (27.954 visualizzazioni medie nell'ultima settimana). Quindi:
- tema personale e concreto, titolo che nomina la persona ("Per chi…", "Se quest'anno…");
- invito a commentare con una parola ("Scrivi AMEN se…");
- FORTE e CUORE alternati; il FORTE con divisa resta il video dei giorni REEL.

**NIENTE VIDEO AL MATTINO (decisione del proprietario, 16/12/2026) – HA LA PRECEDENZA su ogni altra indicazione di orario, comprese le sezioni 12-16 e le "08:30" scritte nelle attività programmate:**
- Il proprietario pubblica ogni mattina verso le 04:30 il suo video del buongiorno (la preghiera) su tutti i social. Un nostro video poco dopo gli toglie spazio: quindi **nessun nostro video al mattino, né su TikTok né su Instagram** (né Reel né Storie).
- Orari: TikTok **20:30**; Instagram feed 19:30; Storia 21:00. Il post Community YouTube delle 09:00 resta: è un'immagine e lo pubblica lui a mano.
- Le 20:30 sono una scelta nostra (il proprietario ha chiesto solo "non al mattino"): è l'orario serale per cui abbiamo già dati. FORTE alle 20:30: media 1.689 visualizzazioni, contro 4.036 alle 08:30 (report 7/12). È normale aspettarsi numeri più bassi sui nostri video: la priorità è la preghiera. Non riproporre il mattino solo per questo.
- Da controllare ogni lunedì: visualizzazioni medie su TikTok della preghiera del proprietario prima e dopo il 17/12, e dei nostri video alle 20:30.

**Misura (ogni lunedì):**
- follower dalle foto (Buffer li dà per le immagini);
- visualizzazioni, salvataggi e invii;
- **follower totali IG e TikTok dagli screenshot degli insight che manda il proprietario** (Buffer non li fornisce).

**Obiettivo al 28/12:** almeno 2 foto sopra le 3.000 visualizzazioni e con follower guadagnati. Se dopo 2 settimane la foto non supera il Reel FORTE, si torna a valutare.

**Ricerca prima di ogni foto o carosello (richiesta del proprietario, 15/12):**
- Prima di scrivere, cerca 3-5 post o caroselli di fede che stanno andando bene, anche in **inglese e spagnolo** (lì ci sono molti contenuti di qualità), oltre che in italiano. Per ognuno annota in TENDENZE.md: fonte, format, numero di slide, tipo di frase o hook, struttura (problema → versetto → consolazione…) e numeri, se visibili.
- Poi si **adatta in italiano**: stesso tipo di format, stessa struttura e stesso tema che funziona, ma frasi e grafica nostre. Mai tradurre parola per parola il testo di un altro creator né rifare la sua grafica. I versetti biblici (CEI) si possono citare sempre.
- Motivo: Instagram dal 30/4/2026 non raccomanda più i contenuti ripubblicati o quasi uguali a quelli di altri (vedi TENDENZE.md, Social Media Today), e un testo tradotto alla lettera resta di chi l'ha scritto.
- Instagram e TikTok non sono leggibili direttamente da qui. Si usano articoli, risultati di ricerca e i post che il proprietario manda come screenshot (salvati in `riferimenti/` con una riga di analisi in TENDENZE.md).

**Format "PAGINA EVIDENZIATA" (dal riferimento del proprietario del 15/12, @elhakabod, 18.800 mi piace in 6 giorni):**
- È una foto ravvicinata di una pagina di Bibbia, con il riferimento in maiuscolo spaziato e la frase chiave evidenziata a pennarello (arancio o giallo). Le righe intorno sono tagliate ai bordi, come in una foto vera.
- Didascalia lunga e calda, in questo ordine:
  1. la riflessione ispirata al versetto;
  2. il contesto (a chi fu scritto e in che momento);
  3. "Forse oggi stai…";
  4. una frase da ricordare;
  5. la chiusura di speranza.
  Hashtag 5 fissi.
- Si crea con `python3 tools/pagina_bibbia.py '{"ref":"GEREMIA 29,11","prima":"…","evidenzia":"…","dopo":"…","out":"post.jpg","seed":N,"colore":"arancio"}'`. Il risultato è un'immagine statica 1080x1350, `type: "post"`, senza musica. Va messo abbastanza testo in "prima" e "dopo" (2-4 righe ciascuno), così la pagina è piena.
- **Regola ferma:**
  - Evidenziato e righe intorno sono SOLO testo biblico vero, CEI 2008, verificato parola per parola.
  - Mai mettere parole nostre presentandole come Bibbia. Il post di riferimento lo fa (la frase evidenziata non è in Ger 29,11) e un commento lo ha subito segnalato ("Eso no dice en Jeremías 29:11").
  - Le parole nostre stanno solo nella didascalia.
- È uno spunto, non un obbligo (proprietario, 15/12): si usa nei giorni FOTO solo quando il tema e il versetto si prestano, a rotazione con la foto-frase, e si giudica dai risultati. Gli screenshot che il proprietario manda di post con molti mi piace e visualizzazioni vanno in `riferimenti/`: si valutano con il filtro "funziona per noi?" e si adattano, non si copiano.

## 18. Decisioni del report del 21/12/2026 (valgono insieme alla sezione 17)
- **TikTok alle 20:30 confermato:** il 17-20/12 media 3.673 visualizzazioni, contro una mediana di 1.343 alle 08:30 nella settimana prima. Titolo "Per chi…" e chiusura **"Scrivi AMEN se anche tu…"** sempre: il 19/12 ha fatto 217 commenti.
- **Foto, ultima prova (22-28/12):** le foto del 17 e 19/12 erano legate al Vangelo del giorno e hanno fatto 219 e 397 visualizzazioni, con 0 follower. Dal 23/12 la frase deve stare in piedi da sola, universale e tenera, rivolta a una persona precisa (modello 25/11 e 30/11). Il Vangelo va solo in didascalia, con invito all'invio. Layout diverso da "alto". **Se al 28/12 nessuna foto supera le 3.000 visualizzazioni**, il report propone di cambiare l'alternanza in 4 Reel FORTE e 3 foto a settimana.
- **Ricorrenze:** Novena 7-9 il 22-24/12; Natale 25/12 (giorno FOTO, Lc 2,10, da verificare CEI); Santo Stefano 26/12; Santa Famiglia 27/12; Santi Innocenti 28/12. Tema guida: il Natale per chi lo vive con fatica.
- **Esperimento "finestra con la data"** (Volume, 21x): 22/12 hook TikTok "Mancano 3 giorni a Natale. Se…"; 27/12 CUORE "Gli ultimi giorni del 2026: cosa lasci a Dio prima che finisca l'anno?". Il bilancio Mt 17,12 resta da ripubblicare a gennaio.
- **Storie:** la Novena chiude il 24/12. Ha fatto in media 59 visualizzazioni, contro 83-140 della settimana prima, quindi dal 25/12 si propone una Storia breve con sondaggio o domanda.
- **Layout:** "alto" usato 4 volte in 5 giorni (17-21/12). Va alternato con sinistra, grande e basso.
- **Clip:** restano 6 libere per la divisa e ogni FORTE ne usa 3-4. Il 26/12 l'attività serale fa una nuova richiesta automatica a Pixabay (massimo 8 video, ricerche diverse da quella del 19/12).

## 19. Dal 28/12/2026: solo il POST DEL GIORNO, pubblicato a mano (decisione del proprietario del 22/12) – HA LA PRECEDENZA su tutto il resto
- **Fino a domenica 27/12 compresa:** tutto come prima (sezioni 17-18), Reel, foto e Storie su Buffer.
- **Dal 28/12:** niente più Buffer, niente Reel, niente Storie, niente voce ElevenLabs. Se su Buffer c'è un post programmato dal 28/12 in poi, va cancellato.
- **Ogni giorno un solo post**, preparato la sera prima, che il proprietario pubblica a mano alle 09:00 su YouTube (Community) e, se vuole, anche su Instagram e TikTok.
- **Formato:** immagine singola oppure carosello. Il carosello "a volte", quando il tema si presta (lista, percorso, versetto spiegato in passi): indicativamente 2-3 volte a settimana, massimo 10 slide (limite che va bene su tutte e tre le piattaforme), di solito 5-7.
- **Dimensioni (stessa grafica, adattata, testo mai tagliato):**
  - YouTube Community: **1:1, 1080x1080**
  - Instagram (feed/carosello): **4:5, 1080x1350**
  - TikTok (foto/carosello): **9:16, 1080x1920**, con il testo lontano dai bordi in basso e a destra (lì TikTok mette didascalia e pulsanti).
- **Nomi dei file in media/AAAA-MM-GG/:** immagine singola → `youtube_community.jpg`, `instagram_post.jpg`, `tiktok_post.jpg`; carosello → `youtube_1.jpg…youtube_N.jpg`, `instagram_1.jpg…`, `tiktok_1.jpg…`, più `anteprima.jpg` (tutte le slide affiancate).
- **Testi:** uno per piattaforma: testo breve per YouTube (versetto o frase + domanda; sondaggio 2-4 opzioni facoltativo, solo con immagine singola), didascalia Instagram (gancio, riflessione, invito all'invio, 5 hashtag fissi), didascalia TikTok (titolo "Per chi…", chiusura "Scrivi AMEN se anche tu…", hashtag). Musica consigliata da aggiungere a mano nell'app per IG e TikTok (mood e parole da cercare).
- **Restano valide:** ricerca prima di scrivere, varietà grafica (bg_log), versetti verificati CEI 2008 parola per parola, CONTENT_LOG, filtro "funziona per noi?", niente copia di altri creator.
- **Misura (corretta il 28/12):** Buffer vede anche i post pubblicati a mano dall'app (compaiono come `via: network` in list_posts, con visualizzazioni, condivisioni e salvataggi), ma per quelli non dà i follower: i follower arrivano solo dagli screenshot degli insight che manda il proprietario. Per riconoscere i nostri post, la prima riga del testo va lasciata come la prepariamo.

## 20. Decisioni del report del 28/12/2026 (valgono insieme alla sezione 19)
- **Prova foto chiusa:** 4 foto statiche senza musica (21-27/12) a 121-580 visualizzazioni, 0 follower; 3 settimane di fila a 0 follower. La foto-frase statica senza musica non si ripropone: ogni immagine o carosello del post del giorno ha sempre il suggerimento di musica da aggiungere nell'app (le immagini del proprietario con musica fanno 1.596-2.813 visualizzazioni, le nostre su Buffer 4-6 volte meno).
- **Caroselli 3 volte a settimana** nella settimana 29/12-4/1 (29/12 "5 cose da lasciare nel 2026", 31/12 esperimento, 2/1 versetto spiegato in passi); immagine singola negli altri giorni.
- **Esperimento 31/12:** slide 1 "Mancano poche ore alla fine del 2026" (finestra con la data: FORTE 22/12 il nostro migliore, 7.151 su TikTok; Volume 27/12 33x) + ultima slide "Cosa chiedi a Dio per il 2027? Scrivilo in una parola" (trend "What's your wish for 2027?"). Misura: commenti.
- **Ricorrenze:** 31/12 fine anno/Te Deum; 1/1 Maria Madre di Dio e Giornata della pace (Nm 6,24-26, verificare CEI); 3/1 II domenica dopo Natale. Tema guida: "lascia a Dio il 2026, affidagli il 2027", sempre per una persona precisa.
- **Gancio:** "Per chi…" e "Scrivi AMEN" restano la firma TikTok, ma la prima riga/slide deve variare (7 su 7 uguali nella settimana 21-27/12).
- **Da decidere dal proprietario:** 1 Reel FORTE a settimana pubblicato a mano (era il format più visto). Se lo ripristina, rifare prima una richiesta di clip a Pixabay: è libera solo 1 clip della lista (uomo-cappuccio-lago-nuvole, con difetto).
