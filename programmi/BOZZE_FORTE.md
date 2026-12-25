# Bozze Reel FORTE con la "divisa" (preparate il 23/11/2026)

Tre Reel pronti da produrre nei prossimi giorni, uno al giorno, al posto di un Reel normale. Seguono le regole di STRATEGIA.md, sezione 11, "Divisa FORTE e protagonista anonimo".
- Voce ufficiale ElevenLabs, sempre sotto i 600 caratteri del giorno: controllare prima con `python3 tools/voce.py check "…"`.
- Durata prevista 35-45 s.
- Per tutti e tre: `"particles": false`, `"grade": "bn"`, prima scena con il riferimento in `impact` oro, poi scene `"style": "caption"` che seguono la voce. Ultima scena: «Alzati. Dio non ha finito con te.»
- I tagli (`cuts`) vanno allineati alla voce generata: ascoltarla e mettere un taglio alla fine di ogni frase.
- Annotare in CONTENT_LOG.md come "Esperimento: divisa FORTE".

---

## 1. Serie "Alzati" – Parte 1 · Proverbi 24,16 — **usata il 2026-11-24**
- Note d'uso: voce 471 caratteri con tag (28,3 s + 4,6 s di pause aggiunte = Reel 36 s); clip rallentata 1,4x con `"pingpong": true`; didascalia della bozza sostituita ("Sette volte a terra. Otto volte in piedi." ricalca un proverbio famoso) con "Non conto le cadute. Conto le volte che mi ha rialzato."
- **Clip:** `clips/uomo-cappuccio-lago-nuvole.mp4` (darken 0,3).
- **Testo CEI:** verificato su CEI 2008: «perché se il giusto cade sette volte, egli si rialza».
- **Voce (372 caratteri):**
  > Proverbi 24,16. «Se il giusto cade sette volte, egli si rialza.» Non dice che non cadrai. Dice che ti rialzerai. Sono caduto anch'io: nel lavoro, nelle parole sbagliate, nella paura di non farcela. E ogni volta che ero a terra, Dio era lì, più vicino di quanto pensassi. Allora oggi non conto le cadute. Conto le volte che mi ha rialzato. Alzati. Dio non ha finito con te.
- **Scene a schermo:**
  1. `*PROVERBI 24,16*`
  2. Se il giusto cade sette volte,
  3. egli si rialza.
  4. Non dice che non cadrai.
  5. Dice che ti rialzerai.
  6. Oggi non conto le cadute.
  7. Conto le volte che mi ha rialzato.
  8. Alzati. Dio non ha finito con te.
- **Didascalia:** "Sette volte a terra. Otto volte in piedi." + riga vuota + "Invialo a chi oggi è a terra 🤍" + i 5 hashtag fissi.

## 2. "Per chi combatte" · Salmo 23,4 — **usata il 2026-11-26** (come carosello IG 3 slide e TikTok 6 immagini, senza Reel né voce per la sezione 12)
- **Clip:** `clips/persona-strada-notte.mp4` (darken 0,25).
- **Testo CEI:** «Anche se vado per una valle oscura, non temo alcun male, perché tu sei con me». Riverificare su bibbiaedu.it prima di produrre.
- **Voce (358 caratteri):**
  > Salmo 23,4. «Anche se vado per una valle oscura, non temo alcun male, perché tu sei con me.» Il salmo non promette che non ci saranno valli oscure. Promette che non le attraverserai da solo. C'è chi stanotte è in una corsia d'ospedale, chi aspetta una telefonata, chi non dorme per un figlio. Se sei tu, ascolta: il buio è vero. Ma lui è più vicino del buio.
- **Scene a schermo:**
  1. `*SALMO 23,4*`
  2. Anche se vado per una valle oscura,
  3. non temo alcun male,
  4. perché tu sei con me.
  5. Non promette che non ci saranno valli oscure.
  6. Promette che non le attraverserai da solo.
  7. Il buio è vero. Ma lui è più vicino del buio.
  8. Alzati. Dio non ha finito con te.
- **Didascalia:** "Non da solo." + riga vuota + "Scrivi il nome di chi sta attraversando la sua valle 🙏" + i 5 hashtag fissi.

## 3. "Verità che fa bene" · Romani 8,31 — **usata il 2026-11-28**
- Note d'uso: voce 484 caratteri con tag (30,2 s, Reel 36 s) con la chiusura «Alzati. Dio non ha finito con te.» aggiunta alla voce; clip `uomo-vetta-braccia-alba` solo nei primi 9 s (`"clip_end": 9`: dopo 9,5 s si vede il volto di profilo), rallentata 1,4x avanti-indietro; scene a schermo più fitte (13) per seguire la voce.
- **Clip:** ~~`clips/uomo-collina-tramonto-silhouette.mp4`~~ usata il 26/11 nel TikTok (regola delle 3 settimane): usare `clips/uomo-vetta-braccia-alba.mp4` oppure `clips/uomo-terrazza-mare-nuvole.mp4` (darken 0,3). Nota del 26/11 sera.
- **Testo CEI:** «Se Dio è per noi, chi sarà contro di noi?». Riverificare su bibbiaedu.it prima di produrre.
- **Voce (349 caratteri):**
  > Romani 8,31. «Se Dio è per noi, chi sarà contro di noi?» Lo diciamo facilmente, in chiesa, quando va tutto bene. Poi arriva la lettera che non volevi, la diagnosi, la porta che si chiude. E lo dimentichiamo. Ma questa frase non è stata scritta per i giorni facili. È stata scritta per oggi. Per te. Chi è contro di te non ha l'ultima parola. Dio sì.
- **Scene a schermo:**
  1. `*ROMANI 8,31*`
  2. Se Dio è per noi,
  3. chi sarà contro di noi?
  4. Non è stata scritta per i giorni facili.
  5. È stata scritta per oggi. Per te.
  6. L'ultima parola è di Dio.
  7. Alzati. Dio non ha finito con te.
- **Didascalia:** "Non per i giorni facili." + riga vuota + "Salvalo per il giorno in cui avrai paura 🔖" + i 5 hashtag fissi.

---
**Hashtag fissi (proposta):** #fedecristiana #paroladidio #preghiera #gesù #dio (+1 a tema, per esempio #salmo23).

**Nota tecnica (24/11):** nel Reel con la voce mettere `"snap_beats": false` (altrimenti i tagli si spostano sui beat della musica e i sottotitoli non seguono la voce) e, per clip più corte del video, `"slow": 1.3-1.5` e `"pingpong": true` nel `bg`. Su Instagram usare solo i 5 hashtag fissi (limite di 5); il sesto a tema va su TikTok e YouTube.

---
## Bozze nuove (scritte il 27/11/2026, stesse regole della divisa)

## 4. Serie "Alzati" – Parte 2 · Pietro (Giovanni 21,17) — **usata il 2026-11-30** (solo TikTok 08:30 e Facebook 18:00: su Instagram il 30/11 c'era già il Reel "vegliate" spostato dal 29/11)
- Note d'uso: Gv 21,17 verificato su CEI 2008 (Opus Dei: «Signore, tu conosci tutto; tu sai che ti voglio bene»; vatican.va riporta la CEI 1974 «tu sai tutto»). Voce 440 caratteri con tag (28,8 s), Reel 35 s, clip `uomo-pontile-alba` B/N rallentata 1,3x avanti-indietro, 12 scene. Aggiunto «per tre volte» alla domanda di Gesù. File: media/2026-11-30/reel_pietro.mp4. **Su Instagram non è ancora uscito:** si può usare lo stesso file nel prossimo giorno REEL (2/12) senza nuova voce, con didascalia IG nuova.
- **Clip:** una tra `uomo-pontile-alba`, `uomo-cammina-pontile-nebbia`, `persona-riva-torrente-montagna` (darken 0,3; verificare che non si veda il volto).
- **Testo CEI:** «Signore, tu conosci tutto; tu sai che ti voglio bene» (Gv 21,17). Verificare parola per parola prima di produrre.
- **Voce (bozza, circa 400 caratteri con tag):**
  > Giovanni 21,17. «Signore, tu conosci tutto; tu sai che ti voglio bene.» Pietro aveva detto tre volte: non lo conosco. Tre volte. E Gesù non gli chiede di spiegare. Gli chiede soltanto: mi vuoi bene? Forse anche tu pensi di averlo deluso troppe volte. Ascolta: il tuo errore non è la fine della tua storia con Lui. Alzati. Dio non ha finito con te.
- **Scene a schermo:** `*GIOVANNI 21,17*` · Signore, tu conosci tutto; · tu sai che ti voglio bene. · Pietro aveva detto tre volte: non lo conosco. · E Gesù non gli chiede di spiegare. · Gli chiede soltanto: mi vuoi bene? · Il tuo errore non è la fine della tua storia con Lui. · Alzati. Dio non ha finito con te.
- **Didascalia:** "Tre volte a terra. Tre volte amato." + "Invialo a chi pensa di aver deluso Dio 🤍" + 5 hashtag fissi.

## 5. "Per chi combatte" · Isaia 41,10 (per chi ha perso il lavoro)
- **Clip:** `uomo-casa-diroccata-albero` oppure `uomo-albero-solitario-alba` (darken 0,3).
- **Testo CEI:** «Non temere, perché io sono con te; non smarrirti, perché io sono il tuo Dio» (Is 41,10, prima parte). Verificare prima di produrre. Nota: Is 41,10 usato il 17/11 in un altro format (più di 4 settimane prima va bene).
- **Voce (bozza, circa 420 caratteri con tag):**
  > Isaia 41,10. «Non temere, perché io sono con te; non smarrirti, perché io sono il tuo Dio.» Questo è per te che stamattina non hai un posto dove andare. Per te che hai mandato l'ennesimo curriculum e nessuno ha risposto. Il tuo valore non l'ha deciso chi ti ha lasciato a casa. L'ha deciso Dio. E Lui non ti ha licenziato. Alzati. Dio non ha finito con te.
- **Scene a schermo:** `*ISAIA 41,10*` · Non temere, perché io sono con te; · non smarrirti, perché io sono il tuo Dio. · Per te che stamattina non hai un posto dove andare. · Il tuo valore non l'ha deciso chi ti ha lasciato a casa. · L'ha deciso Dio. · Alzati. Dio non ha finito con te.
- **Didascalia:** "Il tuo valore non l'ha deciso un colloquio." + "Invialo a chi sta cercando lavoro 🙏" + 5 hashtag fissi.


**Nota del 28/11 sera:** domenica 29/11 giorno CUORE (I domenica di Avvento, Reel con voce non FORTE). Prossimo Reel FORTE con divisa: lunedì 30/11 con la bozza 4 (Gv 21,17) o 5 (Is 41,10); restano da verificare sul testo CEI 2008 prima di produrle.


**Nota del 29/11 sera:** prossimo giorno REEL su Instagram: mercoledì 2/12. Opzioni: (a) Reel Pietro già pronto (media/2026-11-30/reel_pietro.mp4, mai uscito su IG) senza consumare voce; (b) bozza 5 (Is 41,10, lavoro), da verificare sul testo CEI 2008. Bozze libere: 5 (Is 41,10) e 6 (Is 40,31, scritta stasera); entrambe da verificare sul CEI 2008.

## 6. "Verità che fa bene" · Isaia 40,31 (per chi è stanco) — bozza scritta il 29/11/2026 — **usata il 2026-12-22**
- **Clip:** `uomo-albero-tramonto-campo` oppure `uomo-terrazza-mare-nuvole` (darken 0,3; verificare che non si veda il volto).
- **Testo CEI:** «quanti sperano nel Signore riacquistano forza, mettono ali come aquile, corrono senza affannarsi, camminano senza stancarsi» (Is 40,31). **Da verificare parola per parola sul CEI 2008 prima di produrre.**
- **Voce (bozza, circa 430 caratteri con tag):**
  > Isaia 40,31. «Quanti sperano nel Signore riacquistano forza, mettono ali come aquile.» Non dice: quelli che non si stancano mai. Dice: quelli che sperano. Puoi essere stanco del lavoro, delle notti senza sonno, di dover essere forte per tutti. La stanchezza non è mancanza di fede. È il punto esatto dove Dio ti ridà le forze. Alzati. Dio non ha finito con te.
- **Scene a schermo:** `*ISAIA 40,31*` · Quanti sperano nel Signore · riacquistano forza, · mettono ali come aquile. · Non dice: quelli che non si stancano mai. · Dice: quelli che sperano. · La stanchezza non è mancanza di fede. · È il punto dove Dio ti ridà le forze. · Alzati. Dio non ha finito con te.
- **Didascalia:** "La stanchezza non è mancanza di fede." + "Invialo a chi deve essere forte per tutti 🤍" + 5 hashtag fissi.


**Nota del 30/11 sera:** 1/12 giorno CAROSELLO (nessun Reel FORTE: video CUORE Lc 10,21 su TikTok e Facebook). Mercoledì 2/12 giorno REEL: su Instagram il Reel Pietro già pronto (media/2026-11-30/reel_pietro.mp4); per TikTok 08:30 e Facebook serve la bozza 5 (Is 41,10) o 6 (Is 40,31), da verificare sul CEI 2008. Residuo voce del 30/11: 237 caratteri (la voce per il 2/12 si genera domani sera con un nuovo limite di 600).


## 7. "Verità che fa bene" · Matteo 15,32 (per chi è stanco) — scritta e **usata il 2026-12-02**
- Scritta al posto della bozza 6 perché Is 40,31 non si è potuto verificare sul CEI 2008; Mt 15,32 è il Vangelo del giorno (Opus Dei). Voce 468 caratteri con tag (28,3 s), Reel 35 s, clip `uomo-albero-tramonto-campo` B/N rallentata 1,3x avanti-indietro, 12 scene. File: media/2026-12-02/reel_compassione.mp4.
- **Didascalia IG:** "Ti vede stanco. E non ti manda via vuoto." + "Invialo a chi deve essere forte per tutti" + 5 hashtag fissi.

**Nota del 1/12 sera:** bozze libere: 5 (Is 41,10, lavoro) e 6 (Is 40,31, stanchezza: tenerla per mercoledì 9/12, quando Is 40,25-31 è la prima lettura, ma il tema "stanchezza" è appena stato usato: valutare se cambiare l'angolo). Entrambe da verificare sul CEI 2008. Riserva senza voce per IG: Reel Pietro (media/2026-11-30/reel_pietro.mp4). Prossimo giorno REEL: venerdì 4/12.

**Nota del 2/12 sera:** 3/12 giorno CAROSELLO: carosello FORTE con divisa sul Vangelo del giorno (Mt 7,25, casa sulla roccia) e video FORTE a colori con voce su TikTok/Facebook, nessuna bozza usata. Prossimo giorno REEL: venerdì 4/12 → bozza 5 (Is 41,10, lavoro; verificare sul CEI 2008) o una nuova sul Vangelo del giorno. Clip della divisa libere: 7 (usata oggi uomo-casa-diroccata-albero nel carosello).

## 8. Serie "Alzati" – Parte 3 · Luca 5,24 (gli amici che aprono il tetto) — scritta e **usata il 2026-12-07**
- Vangelo del giorno (Lc 5,17-26), verificato su Opus Dei (testo liturgico CEI 2008). Voce 434 caratteri con tag (27,4 s), Reel 35 s, due clip B/N montate: uomo-albero-solitario-alba (fermo, 1,7x) poi uomo-cammina-pontile-nebbia sull'ultimo «Alzati». Caption in alto (cy 820) per non coprire il soggetto. File: media/2026-12-07/reel_alzati_tetto.mp4.
- **Didascalia IG:** "Se non riesci a stare in piedi, lasciati portare." + "Invialo all'amico che ti ha portato quando non ce la facevi" + 5 hashtag fissi.

**Nota del 6/12:** 4-6/12 nessun contenuto (attività fallite). Bozze libere: 5 (Is 41,10, lavoro) e 6 (Is 40,31, stanchezza: tenerla per mercoledì 9/12, quando Is 40,25-31 è la prima lettura; verificare sul CEI 2008). Prossimo giorno REEL: mercoledì 9/12. Clip della divisa libere: 5 → chieste 7 clip nuove a Pixabay il 6/12 (da verificare).

## 9. "Verità che fa bene" · Matteo 11,28 (il giogo si porta in due) — scritta e **usata il 2026-12-09**
- Vangelo del giorno (Mt 11,28-30), verificato su Opus Dei (testo liturgico CEI 2008). Scritta al posto della bozza 6 (Is 40,31): la stanchezza era già stata trattata il 2/12 e nella preghiera del proprietario dell'8/12, quindi angolo nuovo sul "giogo". Voce 457 caratteri con tag (29,1 s), Reel 35 s, due clip B/N: persona-riva-torrente-montagna (1,7x) → uomo-pxb202753 (1,2x) su «Dall'altra parte del giogo c'è Lui». Caption cy 700. File: media/2026-12-09/reel_giogo.mp4.
- **Didascalia IG:** "Un giogo non si porta da soli." + "Invialo a chi porta tutto sulle sue spalle" + 5 hashtag fissi.

**Nota dell'8/12 sera:** bozze libere: 5 (Is 41,10, lavoro) e 6 (Is 40,31; da verificare sul CEI 2008). Prossimi giorni REEL: venerdì 11/12 e domenica 13/12 (guida Avvento settimana 3, Gaudete). Clip della divisa libere: 6.

**Nota del 9/12 sera:** 10/12 giorno CAROSELLO (carosello e video CUORE su Is 41,13 "ti tengo per la destra"), nessuna bozza usata. Bozze libere: 5 (Is 41,10, lavoro; verificare il CEI 2008 parola per parola – il 9/12 l'edizione 2008 di Isaia 41 non era leggibile online, solo quella su vatican.va) e 6 (Is 40,31). Prossimi giorni REEL: venerdì 11/12 e domenica 13/12 (guida Avvento settimana 3, Gaudete). Clip della divisa libere: 6.

## 10. "Verità che fa bene" · Matteo 11,19 (non devi accontentare tutti) — scritta e **usata il 2026-12-11**
- Vangelo del giorno (Mt 11,16-19), verificato su Opus Dei (testo liturgico CEI 2008). Voce 443 caratteri con tag (28,5 s), Reel 35 s, due clip B/N: persona-albero-bianconero (2x, a capo chino) → uomo-pxb202743 (1x) su «Le chiacchiere passano». Caption cy 700. File: media/2026-12-11/reel_non_piacere_a_tutti.mp4.
- **Didascalia IG:** "Nemmeno Lui ha accontentato tutti." + "Invialo a chi vive col fiato sospeso per il giudizio degli altri" + 5 hashtag fissi.

**Nota del 10/12 sera:** bozze libere: 5 (Is 41,10, lavoro: il 10/12 è già uscito Is 41,13 "ti tengo per la destra", quindi aspettare almeno fino a gennaio) e 6 (Is 40,31; da verificare sul CEI 2008). Idea nuova: Is 43,2 («Se dovrai attraversare le acque…», da verificare sul CEI 2008). Prossimi giorni REEL: domenica 13/12 (guida Avvento settimana 3, Reel slideshow) e martedì 15/12. Clip della divisa libere: 8 (4 nuove verificate il 10/12).

**Nota dell'11/12 sera:** 12/12 giorno CAROSELLO (carosello e video CUORE "Dio è passato nel tuo anno", Mt 17,12), nessuna bozza usata. Bozze libere: 5 (Is 41,10, lavoro; verificare il CEI 2008) e 6 (Is 40,31). Prossimo giorno REEL: domenica 13/12 = guida Avvento settimana 3 (Gaudete) come Reel slideshow; poi martedì 15/12 Reel FORTE con divisa. Clip della divisa libere: 8.

**Nota del 12-13/12:** il 13/12 nessun contenuto (attività serale del 12/12 senza traccia). 14/12 giorno REEL.

## 11. "Per chi combatte" · Giovanni 1,5 (la notte, San Giovanni della Croce) — scritta e **usata il 2026-12-14**
- Gv 1,5 verificato sul testo liturgico CEI 2008 (Opus Dei, Vangelo Gv 1,1-18). Voce 416 caratteri con tag (26,3 s), Reel 35 s, due clip B/N: uomo-pxb160975 (bosco nella nebbia, 1,7x) → uomo-pxb298105 (corsa verso il sole, 1,36x) su «Nessuna notte è più forte di Lui». Velatura 0,5, caption cy 700. File: media/2026-12-14/reel_tenebre_non_hanno_vinto.mp4.
- **Didascalia IG:** "Il buio è vero. Ma non ha vinto." + "Invialo a chi stanotte non riesce a dormire" + 5 hashtag fissi.
- Scartate stasera per verifica impossibile del CEI 2008: Michea 7,8 («Se sono caduto, mi rialzerò; se siedo nelle tenebre, il Signore sarà la mia luce» – ottima per la serie "Alzati", riprovare con una fonte CEI 2008) e Salmo 25,4-5.

**Nota del 13/12 sera:** bozze libere: 5 (Is 41,10, lavoro: aspettare gennaio) e 6 (Is 40,31); idee: Mi 7,8 e Is 43,2 (verificare sul CEI 2008). Prossimo giorno REEL: mercoledì 16/12. Clip della divisa libere: 6 (alla prossima scesa sotto 6, chiedere clip nuove).

## 12. "Verità che fa bene" · Luca 7,20 (il dubbio di Giovanni Battista) — scritta e **usata il 2026-12-16**
- Vangelo del giorno, parole di Lc 7,20 controllate su Opus Dei. Voce 438 caratteri con tag (27,1 s + pause), Reel 35 s, quattro clip B/N: uomo-pxb210786 → uomo-prega-chiesa-luce (0,75-2,8 s) → uomo-pxb212477 → uomo-terrazza-mare-nuvole su «Non hai perso la fede». Velatura 0,38, caption cy 1380. File: media/2026-12-16/reel_dubbio_giovanni.mp4.
- **Didascalia IG:** "Non hai perso la fede. Hai fatto la domanda alla persona giusta." + "Invialo a chi oggi si vergogna dei suoi dubbi" + 5 hashtag fissi.

**Nota del 15/12 sera:** 17/12 giorno FOTO (sez. 17), prossimo giorno REEL venerdì 18/12. Bozze libere: 5 (Is 41,10, aspettare gennaio) e 6 (Is 40,31); idee: Mi 7,8 e Is 43,2 (verificare sul CEI 2008). Clip della divisa libere: uomo-pxb212476 e, dal 17/12, altre 7 (quelle del 26/11).

**Nota del 16/12 sera:** 17/12 giorno FOTO (famiglia, Mt 1,16), nessuna bozza usata. Prossimo giorno REEL: venerdì 18/12. Bozze libere: 5 (Is 41,10, aspettare gennaio) e 6 (Is 40,31); idee: Mi 7,8 e Is 43,2. Per verificarle ora c'è una fonte CEI 2008 leggibile: scrutatio.it (vedi TENDENZE 16/12). Clip della divisa libere dal 17/12: 8.

## 13. Serie "Alzati" – Parte 4 · Matteo 1,20 (Giuseppe, i piani cambiati in una notte) — scritta e **usata il 2026-12-18**
- Vangelo del giorno, Mt 1,20 controllato su Opus Dei e Avvenire. Voce 499 caratteri con tag (31,3 s + 2,9 s di pause), Reel 36,5 s, tre clip B/N: persona-strada-notte (1,2x) → uomo-solo-campo-temporale (6,8-13,3 s) → uomo-cammina-verso-sole su «Se quest'anno i tuoi piani sono saltati». Velatura 0,36, caption cy 520. File: media/2026-12-18/reel_giuseppe_non_temere.mp4.
- **Didascalia IG:** "Non ha detto una parola. Ha fatto il passo." + "Invialo a chi quest'anno ha visto saltare i suoi piani" + 5 hashtag fissi.

**Nota del 17/12 sera:** 19/12 giorno FOTO; domenica 20/12 giorno REEL = guida Avvento "settimana 4 di 4"; 21/12 contenuto CUORE "per chi vive un Natale difficile" (giorno FOTO). Bozze libere: 5 (Is 41,10, aspettare gennaio) e 6 (Is 40,31); idee: Mi 7,8 e Is 43,2 (verificare sul CEI 2008). Clip della divisa libere dal 19/12: 6 (uomo-collina-tramonto-silhouette, uomo-molo-faro-nebbia, uomo-pxb282995, uomo-pxb99730 – soggetto tagliato al bordo destro –, uomo-pxb212476, uomo-vetta-braccia-alba); uomo-cappuccio-lago-nuvole ha un difetto sulla spalla. Dal 21/12 torna libera anche uomo-pontile-alba.

## 14. "Verità che fa bene" · Luca 1,37 (per chi si è sentito dire "non c'è niente da fare") — scritta e **usata il 2026-12-20**
- **Riferimento a schermo:** *LUCA 1,37* (verificato su Opus Dei e Avvenire, testo della liturgia italiana: «nulla è impossibile a Dio»).
- **Voce (469 caratteri con tag):** [slowly] [reverently] Nulla è impossibile a Dio. [pause] L'angelo lo dice a una ragazza di Nazaret… davanti a una cosa che nessuno avrebbe creduto. [intense] Forse anche a te, quest'anno, hanno detto: non c'è niente da fare. Da un medico. Da un avvocato. Da chi ti ha chiuso la porta. [pause] [confident] Ma non sono loro ad avere l'ultima parola. L'ultima parola è di Dio. [warmly] E Lui non ha ancora finito di parlare. [pause] Alzati. Dio non ha finito con te.
- **Clip:** uomo-molo-faro-nebbia → uomo-pxb212476 (solo 0-4,5 s: dopo gira la testa) → uomo-pxb99730 → uomo-vetta-braccia-alba.

**Nota del 19/12 sera:** 21/12 giorno FOTO (CUORE "per chi vive un Natale difficile"). Bozze libere: 5 (Is 41,10, aspettare gennaio) e 6 (Is 40,31); idee: Mi 7,8 e Is 43,2. Clip della divisa libere dal 21/12: 3 (+ uomo-pontile-alba dal 21/12) → richieste 7 clip nuove il 19/12.

**Nota del 21/12 sera:** bozza 6 usata il 22/12 con apertura "Mancano tre giorni a Natale. E tu ci arrivi stanco." (esperimento "finestra con la data"); Is 40,31 letto su vatican.va (Bibbia CEI dell'archivio, non dichiarata 2008). Voce 521 caratteri con tag, Reel 38 s, clip uomo-pxb160973 → uomo-pxb149591 → uomo-pxb212474 → uomo-pontile-alba. Prossimo giorno REEL: giovedì 24/12 (vigilia). Bozze libere: 5 (Is 41,10, aspettare gennaio); idee Mi 7,8 («Se sono caduto, mi rialzerò; se siedo nelle tenebre, il Signore è la mia luce», da verificare CEI) e Is 43,2. Clip della divisa libere dal 23/12: uomo-collina-tramonto-silhouette, uomo-pxb282995, uomo-albero-tramonto-campo (dal 23/12), uomo-casa-diroccata-albero (dal 24/12); uomo-cappuccio-lago-nuvole ha un difetto sulla spalla.

## 15. "Verità che fa bene" · Luca 2,7 (per chi arriva a Natale con la vita in disordine) — scritta e **usata il 2026-12-24**
- Lc 2,7 letto sul libretto vaticano della Messa della notte di Natale e su Opus Dei (testo liturgico italiano). Voce 480 caratteri con tag (31,1 s), Reel 35 s, due clip B/N: uomo-casa-diroccata-albero (1,53x) → uomo-albero-tramonto-campo (1,35x) su «Se stanotte il tuo cuore è un disordine». Velatura 0,46, caption cy 600/480. File: media/2026-12-24/reel_vigilia_disordine.mp4.
- **Didascalia IG:** "Stanotte è Natale. E la tua vita non è in ordine." + "Invialo a chi stanotte si sente fuori posto" + 5 hashtag fissi.

**Nota del 23/12 sera:** resta un solo Reel FORTE, sabato 26/12 (Santo Stefano), poi lo stop del 28/12 (STRATEGIA sez. 19). Clip della divisa libere per il 26/12: uomo-collina-tramonto-silhouette, uomo-pxb282995, uomo-cappuccio-lago-nuvole (difetto sulla spalla). Bozze libere: 5 (Is 41,10); idee Mi 7,8 e Is 43,2 (verificare sul CEI 2008). Per Santo Stefano un'idea adatta: At 7,60 «Signore, non imputare loro questo peccato» (perdonare chi ti ha fatto male), da verificare.

## 16. "Verità che fa bene" · Atti 7,60 (per chi il giorno dopo Natale porta dentro parole come pietre) — scritta e **usata il 2026-12-26**
- At 7,59-60 letto sul libretto delle letture del 26/12 di Città Nuova e sulla meditazione di Opus Dei (testo liturgico italiano, stesse parole: «Signore, non imputare loro questo peccato»). Voce 488 caratteri con tag (28,8 s), Reel 34 s, due clip B/N: uomo-pxb282995 (1,36x) → uomo-collina-tramonto-silhouette (1,05x) su «Perdonare non vuol dire…». Velatura 0,56, caption cy 560/600. File: media/2026-12-26/reel_santo_stefano_pietre.mp4.
- **Voce:** [intense] Il giorno dopo Natale... la Chiesa ricorda un uomo preso a sassate. [pause] Si chiamava Stefano. [slowly] [reverently] Piegò le ginocchia e gridò a gran voce: Signore, non imputare loro questo peccato. [pause] [firmly] Forse anche tu, ieri, a tavola... hai ricevuto parole come pietre. [warmly] Perdonare non vuol dire che non ti ha fatto male. Vuol dire che quella pietra... non la porti più tu. [confident] La metti nelle mani di Dio. [pause] Alzati. Dio non ha finito con te.
- **Didascalia IG:** "Il giorno dopo Natale. E qualcuno ti ha tirato parole come pietre." + "Invialo a chi da ieri si porta dentro una parola che pesa" + 5 hashtag fissi.

**Nota del 25/12 sera:** questo è stato l'ultimo Reel FORTE con la divisa (dal 28/12 niente più video né voce, STRATEGIA sez. 19). Bozze rimaste non usate: 5 (Is 41,10); idee Mi 7,8 e Is 43,2. Possono servire come testi per il post del giorno (immagine o carosello) dal 28/12.
