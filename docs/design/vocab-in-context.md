# Learning vocabulary from dense texts — exploration (2026-12-24)

**Status:** used for Polish: 23 poems cover 90.5% of the deck (`configs/vocab/poems/polish/`), and `scripts/build_vocab_poems.py` makes a Word file from them. Undecided for the other languages. No quiz deck uses the poems.

## Idea

Words are easier to learn in coherent text than in a list. Two ways to get such text: write poems that must use a given band of a frequency deck, or read real literature that is dense in new words.

## Written poems

| Poem | Target words | Covered | Length |
|---|---|---|---|
| Chinese, 日与月 | top 100 | 100 of 100 | one poem |
| German, "Ein Haus, vier Stimmen" | top 300 | 300 of 300 | four linked poems, about 990 words |
| German, "Das Motorrad" | positions 3000–3100, not cognates | 55 of 55 (46 cognates left out) | about 390 words |
| German, "Das Fundbüro" | whole deck, as many as possible | 637 of 4,794 (365 not cognates) | 100 lines, 956 words |
| Polish, 23 poems (`configs/vocab/poems/polish/`) | 90% of the deck | 4,451 of 4,920 (90.5%) | 1,583 lines, 13,674 words |

- A narrow, high band was easier than the top 300: specific nouns suggest a story, and all earlier words can be used around them.
- "Das Motorrad" has one target word per 7 words of text.
- Drafts always missed words or used words above the band. A script check against the deck is necessary. Coverage used a hand-made list of forms.
- Words outside the band that stayed in: *aufsteigen* (3737), and *Bremse*, *Straße*, *Fahrer/-in*, which are not in the deck. The *Straße* gap in the German deck is not explained.
- No native speaker has checked the poems. No recall test has been done.

## Real texts

Samples of 4,000 words, up to 6 per text, evenly spaced; the values are means. Lemmas come from spaCy `de_core_news_sm`. MATTR is the mean type-token ratio over 500-word windows. "Off deck" is the share of running words that are nouns, verbs, adjectives or adverbs and are not in `vocab_german_common` (4,794 words).

| Text | Gutenberg id | Samples | Lemmas | MATTR | Off deck |
|---|---|---|---|---|---|
| Mann TodVenedig | 12108 | 6 | 1521 | 0.634 | 18.7% |
| Goethe Faust2 | 2230 | 6 | 1464 | 0.634 | 17.4% |
| Goethe RoemElegien | 7875 | 2 | 1457 | 0.641 | 16.7% |
| News 2024(shuffled) | — | 6 | 1413 | 0.587 | 11.6% |
| Heine Wintermaerchen | 6079 | 4 | 1406 | 0.602 | 16.8% |
| JeanPaul Schmelzle | 27775 | 6 | 1398 | 0.632 | 17.5% |
| Benn Gehirne | 35435 | 4 | 1369 | 0.594 | 15.8% |
| Novalis Hymnen | 43821 | 3 | 1361 | 0.630 | 17.5% |
| Mann Zauberberg | 65661 | 6 | 1328 | 0.596 | 14.8% |
| Morgenstern Galgenlieder | 33541 | 2 | 1317 | 0.576 | 18.1% |
| DUINO | — | 3 | 1316 | 0.602 | 15.4% |
| Mann Buddenbrooks | 34811 | 6 | 1293 | 0.603 | 15.4% |
| Rilke NeueGedichte | 33863 | 4 | 1280 | 0.589 | 13.8% |
| Goethe Faust1 | 2229 | 6 | 1257 | 0.581 | 13.5% |
| Trakl Dichtungen | 29006 | 5 | 1249 | 0.626 | 21.9% |
| Hoffmann KaterMurr | 38780 | 6 | 1248 | 0.597 | 15.2% |
| Grimmelshausen Simpl | 55171 | 6 | 1240 | 0.599 | 15.4% |
| Doeblin BergeMeere | 75838 | 6 | 1225 | 0.563 | 16.4% |
| Rilke Malte | 2188 | 6 | 1126 | 0.558 | 9.7% |
| Rilke StundenBuch | 24288 | 5 | 1079 | 0.555 | 10.9% |
| Kafka Verwandlung | 22367 | 6 | 1037 | 0.553 | 10.0% |
| Nietzsche Zarathustra | 7205 | 6 | 989 | 0.521 | 13.3% |
| Grimm Maerchen | 77905 | 6 | 860 | 0.483 | 11.8% |

DUINO is the *Duineser Elegien* from the committed decks. The news row is shuffled sentences, which raises its variety, so do not rank it against the books.

### Duineser Elegien, whole work

- 6,451 words, about 1,870 lemmas, about 1,290 of them used once.
- The first 1,000 deck words cover 65% of the text; the full deck covers about 80%.
- Up to 840 content lemmas are not in the deck: about one per 8 words, close to the density of "Das Motorrad".
- Most varied: Fifth, then Tenth. Least varied: Eighth.

### Limits

- Lemma errors on poetic forms (*schaun*, *wär*) and old spellings make the off-deck counts too high.
- Differences below about 50 lemmas are not meaningful.
- Texts with a reputation for dense vocabulary that were not measured: Fischart, *Geschichtklitterung*; Arno Schmidt, *Zettel's Traum*. Only one Jean Paul text was measured.

## If this continues

1. Decide by a small test: learn one band from a poem and a similar band from the matching deck, then compare recall after some days.
2. Rank single poems by the number of new deck words that each one teaches.
3. First reading candidates: Goethe, *Römische Elegien* (short and dense); Mann, *Der Tod in Venedig* (densest measured).
4. A poem could become a `deck-poetry` deck, with the quiz's hover definitions and etymology.

The measurement scripts were temporary and are not in the repo.

## The poems

### 日与月 (Chinese top 100)

```
那年，你从中国去了美国。
你说：“等我，一年后就回来。”
过了一年，又过了一年，
你没回来，我还在等。

我看月时，你在看日。
我们就是日与月：
一个来，一个去，
都在天上，但不能相见。

你在那大公司，做着什么？
他们说：公司要发展，国家要发展。
政府也说，这是最好的一年。
但没有人问：
一个人的心里，要怎么发展？

两个孩子生于那年。
他已经会跑，她开始问问题。
天上有月，水中也有月。
她问：
“它也去美国吗？”
我说：“对。它会去，但它还会回来。”

我想，这个问题很大，
不是因为中国，不是因为美国。
它不由政府，不由公司，
由你，或由我自己。

等人的人，以日为年。
我看月，也被月看着。
地很大，天更大，
而日之所及，月之所及，
都可以为家。

现在，新的一年来了。
你不来，我将去，
并把他和她，把月下的这些年，都给你。
我用三年等你，你用一日等我。

到那日，让我看着你，
可能说得很多，
可能什么都不说。
这样就好。
```

### Ein Haus, vier Stimmen (top 300)

```
# I
Wie groß ist die Welt? Und wo ist ihr Ende?
Wer hat ihr denn ihren Namen gegeben?
Warum hat der Mensch nur zwei kleine Hände
und jeder von uns nur ein einziges Leben?

Ich frage, und Mama sagt: „Später, mein Kind,
ich muss das noch schreiben, ich komme ja gleich.“
Wie lang ist denn gleich? Und woher kommt der Wind?
Und sind wir jetzt arm, oder sind wir schon reich?

Wir lernen, was richtig ist, lernen, was schlecht ist,
wir lesen ein Buch in der Schule, ein Stück.
Doch frag ich, ob alles im Leben gerecht ist,
dann gibt man mir nur meine Frage zurück.

Verlieren ist leicht, und gewinnen ist schwer,
so ist jedes Spiel. Doch mein Freund sagt zu mir:
„Wer immer gewinnt, der hat bald keinen mehr,
der gern mit ihm spielt.“ Nun verlieren wir vier.

Ganz oben im Haus wohnt ein sehr alter Mann,
sein Haar ist so weiß, und er spricht fast kein Wort.
Ich wüsste so gern, ob ich klopfen kann.
Was macht er allein nur den ganzen Tag dort?
# II
Acht Uhr. Die erste Stunde beginnt,
und mit ihr beginnt das erste Problem.
Wir treffen uns online, wo heute alles stattfindet.
„Könnt ihr mich hören? Dürfen wir anfangen?“
„Nein, gerade nicht.“
Mehrere Personen sprechen zur gleichen Zeit:

„Unsere Gruppe hat viel erreicht.“
„Zeigen Sie bitte die zweite Seite!“
„Das neue Recht gilt bereits.“ – „Nein, erst ab Montag.“
„Das ist allerdings ein politisches Thema.“
„Zwar ist es wichtig, jedoch nicht für uns.“
„Doch! Wegen der Folgen!“
„Welche Folgen? In welchem Fall? Nennen Sie ein Beispiel!“
„Etwa drei Euro mehr für jede Stunde.“
„Wer ist gegen die drei Euro? Aus welchem Grund? Und wer bekommt das Geld?“
„Die Leute sowie das Unternehmen.“
„Ein solches Problem gibt es wohl nur im deutschen Recht.“
„Was sagen Sie dazu, Herr Klein? Ist das Ihr letztes Wort?“
„Nicht direkt.“
„Also sind wir uns einig.“
„Klar.“ – „Genau.“ – „Sicher.“ – „Natürlich, ne?“

Ich führe dieses Unternehmen.
Eigentlich führt es mich.
Ich arbeite gern. Es ist eine gute Arbeit,
sie lässt mir nur keine Zeit.
Ich helfe allen, ich sage: „Wir schaffen das“,
ich erkläre alles zweimal,
und während ich spreche, sehe ich auf die Uhr:
eine Minute für das Brot,
eine halbe für mein eigenes Leben.
Ohne mich geht es nicht, sagt man.
Es ist möglich, dass man das nur so meint.

Neben der Uhr steht ein Bild, das mein Kind gemacht hat:
ein Haus, ein Auto, eine Uhr, eine Frau.
Die Uhr darauf ist sehr groß, und die Frau ist klein.
Ich habe gefragt: „Soll ich das sein?“
„Ja, das ist dein Bild“, hat es gesagt,
„damit du dich findest.“

Nächste Woche wird es vielleicht weniger.
Nächsten Monat nehme ich mir frei, für die Familie.
Das sage ich seit zwei Jahren.
Heute habe ich es sogar selbst fast geglaubt.

Dann, kurz vor sieben, ist plötzlich alles aus:
kein Bild, kein Thema, keine Stimmen.
Nur ich
und die Frage, was man im Dunkeln tut.
# III
Als wir in dieses Haus gezogen sind, waren wir jung.
Wir hatten wenig: einen Tisch, ein paar Bücher, uns beide.

Einmal sind wir nach Norden gefahren, bis ans Meer,
in einem Auto, das uns nicht gehörte.
„Wohin?“, habe ich gefragt.
„Einfach hin“, hat sie gesagt, „und dann weiter.“
Wir suchten keinen bekannten Ort,
sondern einen, den niemand kennt.
Am Ende des Weges lag das Wasser,
und die Sonne stand hoch.
Sie ist gelaufen. Ich bin stehen geblieben,
um sie zu sehen. Lange.
Nichts war später noch einmal so schön.

Seit vier Jahren lebe ich allein.
Ich stelle noch immer zwei Tassen auf den Tisch
und denke mir nichts dabei.
Ich setze mich an meinen Platz,
und die andere Tasse bleibt voll.

Ich schreibe unsere Geschichte auf.
Sie ist keine große Sache, kein Film, aber sie ist echt.
Sie besteht aus kleinen Dingen:
die Art, wie sie meinen Namen gesagt hat,
und dass sie statt „Ja“ immer „Warum nicht?“ sagte.
Davon möchte ich etwas erhalten.
Ich versuche es jeden Tag, eine Seite, nicht mehr.
Schwer ist nur der Teil, in dem sie geht.
Dafür finde ich kein Wort.

Über mir ist nur noch der Himmel, unter mir wohnt ein Kind.
Zwischen uns liegt nur Holz, nicht besonders stark,
und doch sind es zwei verschiedene Länder.
Durch das Holz höre ich es laufen, höre ich es fragen.
Ich habe ja auch gar keine Antwort,
aber ich verstehe die Fragen, und ich würde gerne darüber reden.
Ich habe es nur nie gesagt.
Jemand müsste klopfen.
Man braucht dazu nur eine Hand.
Sonst bleibt alles, wie es ist.

Dann, kurz vor sieben, wird es dunkel im Haus,
und zum ersten Mal seit Jahren
höre ich Schritte, die nicht weitergehen.
# IV
Kein Licht auf der Straße, kein Licht in der Stadt,
kein Bild und kein Ton, alles still, alles aus.
Und weil nun kein Mensch etwas Wichtiges hat,
da öffnen sich Türen, ganz leise, im Haus.

Das Kind mit der Kerze geht langsam voran,
die Mutter dahinter, sie hält seine Hand.
Sie klopfen ganz oben beim uralten Mann,
den keiner im Haus bisher wirklich gekannt.

„Sind Sie hier allein?“, fragt das Kind. „Ja, seit Jahren.“
„Wir haben noch Brot, und wir haben jetzt Zeit.“
„Kommt rein! Ich erzähl euch, wie jung wir mal waren,
wir fuhren ans Meer, und das Meer war so weit.“

Sie sitzen zusammen, sie reden, sie lachen,
sie teilen das Brot, und die Kerze brennt klein.
„Das sollten wir“, sagt er, „doch öfter mal machen.“
„Und wenn wieder Licht ist?“ – „Dann kommt einfach rein.“

Dann, kurz vor halb zehn, ist das Licht wieder da,
und alles will weiter, wie immer, sofort.
Das Telefon klingelt. Sie sagt nur: „Ja, ja“,
und bringt es ganz schnell an den dunkelsten Ort.

Wie lang ist denn gleich? Und wie groß ist die Welt?
Ich bin nur ein Haus, doch ich habe gesehn:
so groß wie der Raum, den die Kerze erhellt,
solang dort die Menschen zusammenstehn.
```

### Das Motorrad (3000–3100)

```
Auf dem Friedhof ist der Boden noch nass.
Eine einzige Wolke steht über den Bäumen.
Ich bete nicht. Ich bin Lehrerin,
ich spreche lieber in ganzen Sätzen.
Also, mein lieber Ehemann, hör zu.

Unsere Vereinbarung war klar: Keiner geht zuerst.
Du hast sie nicht eingehalten. Das ärgert mich noch immer.
Hinsichtlich deines Todes gab es keine Abstimmung,
und trotzdem habe ich eine Stimme verloren:
deine.

Kürzlich kam ein Brief von der Stadt.
Anlässlich deines Geburtstags will man dich ehren
und deine Verdienste in einem Buch verzeichnen.
„Quatsch“, hättest du gesagt.
Du hast den Leuten alles wieder zum Laufen gebracht, und zwar umsonst.
Wovon wir leben sollten, hast du nie gefragt.
Das war deine Schwäche. Ich habe sie geliebt.

Getroffen haben wir uns ausgerechnet in einer Vorlesung
über das Bewusstsein.
Du hast geschlafen.
Danach hast du mir Gemüse gebracht statt Blumen,
weil man Blumen nicht essen kann.
Andere wollten die Welt erobern.
Du warst kein edler König auf der Jagd,
nur ein Mann mit Werkzeug und schwarzen Händen.

Und dann dein Motorrad.
Dauernd hast du etwas eingebaut
und Teile gesucht, die längst nicht mehr erhältlich waren.
„Nur noch ein kleiner Austausch, dann fährt es.“
Die Ausstattung: ein Sitz, zwei Räder, keine Bremsen.
„Willst du mich umbringen?“, habe ich geklagt.
„Bitte einsteigen!“, hast du gerufen.
„In ein Motorrad steigt man nicht ein“,
habe ich gesagt. „Man steigt auf.“

Dann hat dein Tod ein Loch in jeden Tag gerissen.
Man fragt mich, wie man so etwas überwindet.
Einen Verlust erleidet man nicht nur einmal,
man erleidet ihn jeden Morgen, beim ersten Kaffee.
Ich saß im Haus wie in Haft.
Jede Hilfe habe ich zurückgewiesen
und vielen Freunden Unrecht getan.

Gestern fand ich bei deinem Werkzeug einen Stift
und ein Blatt Papier. Darauf stand:
„Bewerbung. Gesucht wird eine stellvertretende Fahrerin.
Ich empfehle meine Frau.“
Und darunter noch eine Zeile:
„Sobald das rote Kabel mit dem schwarzen verbunden ist, läuft es.“
Es war der tiefste Einblick in dein Herz,
den du mir je gegeben hast.

Neue Bremsen habe ich besorgt. Ich bin ja nicht du.
Dann haben die zwei Kabel einander gefunden,
und plötzlich war er da, dieser Klang.

Diese Erzählung wird niemand drucken.
Sie ist auch kein Abschied.
Hörst du? Der Motor läuft noch, dort vor dem Tor.
Die Wolke ist weg, die Straße ist frei.
In ein Motorrad steigt man nicht ein.
Ich steige auf.
```

### Das Fundbüro (whole deck, 100 lines)

Counted with Wiktionary inflection tables, plus hand corrections for ambiguous forms and split separable verbs.

```
Im Kellergeschoss des Rathauses, unterhalb einer steilen Treppe,
verwalte ich seit zwölf Jahren treu, was unsere Stadt verliert.
Mein Vorgänger, ein bescheidener Riese mit dünnem Haar und kräftigen Händen,
übergab mir damals Schlüssel, Kasse, Kalender und folgenden Rat:
„Nichts verschwindet endgültig, junger Kollege, es wechselt bloß den Eigentümer.
Urteile niemals, zähle gründlich, und koche starken Kaffee!“
Dann nahm er Hut und Rucksack, nickte, grinste schief
und spazierte langsam hinaus in den dichten Nebel, Richtung Bahnhof.
Drei Wochen später lag sein eigener Hut in meinem Regal,
feucht vom Herbst, ohne Notiz, Namen oder Erklärung.

Links hängen Jacken, Hemden, Anzüge, ein elegantes Kleid mit Flecken;
rechts lagern Taschen, Brillen, Handys, Romane, einzelne Schuhe.
Ganz oben ruht ein türkischer Teppich neben Gitarre, Horn und Fahne,
darunter schläft ein Fahrrad, dem irgendwer die Kette geklaut hat.
Es gibt ein künstliches Bein aus Stahl, sorgfältig gereinigt.
Wer, frage ich mich, betrat damit das Gebäude und verließ es ohne?
Eine blinde Puppe überwacht den Kasten voller Spielzeug,
zwei Messer, eine Kugel, Zigaretten, einen ausländischen Pass,
einen goldenen Ring, in den jemand das Wort „trotzdem“ schnitt,
und eine Dose Erde, auf der geschrieben steht: „Heimat. Bitte nicht öffnen.“

Ab acht Uhr klopfen sie: Bauern, Dichter, Rentner, Polizisten, Soldaten,
ein nervöser Pilot, ein betrunkener Pfarrer, eine schwangere Königin des Karnevals.
Der Schauspieler sucht seinen Text, die Lehrerin ihre Geduld,
ein Trainer den Pokal, den er im Taxi geküsst hat.
Ein dicker Unternehmer verlangt wütend seine Ehre zurück.
„In welcher Größe?“, möchte ich sachlich wissen und greife zum Stift.
Ein freches Mädchen beschreibt aufgeregt seinen grünen Vogel,
der Witze erzählen, beten und angeblich rechnen konnte.
Ich trage alles ein: Länge, Gewicht, Alter, besondere Merkmale,
denn selbst was Flügel besitzt, verdient eine ordentliche Akte.

Selbstverständlich herrschen hier Vorschriften. Gemäß Artikel sieben, Absatz fünf,
beträgt die Frist sechs Monate; die Gebühr richtet sich nach dem Wert.
Wer Ansprüche erhebt, muss Ausweis, Unterschrift und Beweise vorlegen.
Schriftliche Anträge werden geprüft, genehmigt oder höflich abgelehnt;
Beschwerden schickt man umgehend an die zuständige Behörde,
wo sie vermutlich friedlich unter grauem Staub begraben liegen.
Was keiner abholt, wird verkauft, gespendet, gelegentlich verbrannt.
So lautet das Gesetz. Ich habe es mehrfach gebrochen:
Fremde Briefe nämlich, schwer von Trauer, Stolz oder Sehnsucht,
verstecke ich im Ofen, den seit dem Weltkrieg niemand anzündet.

Denn manches lässt sich weder messen noch wiegen noch fotografieren.
Ein Minister gestand, seine Überzeugung sei ihm im Wahlkampf entfallen.
Ein Flüchtling vermisste die Stille, bevor Bomben fielen,
das Dorf am Fluss, die Schafe, Großvaters Honig, den Geruch nach Rauch und Brot.
Ein Professor hatte über Nacht jeglichen Zweifel verloren
und zitterte, weil ihm plötzlich sämtliche Theorien gefielen.
Zwei Geschwister stritten heftig um eine gemeinsame Kindheit;
jeder schwor, der andere habe sie heimlich behalten.
Ich bot ihnen Stühle an, Tee, Kuchen, ein sanftes Lied,
und siehe da: Gegen Mittag lachten beide über denselben verrückten Hund.

Nachts, sobald ich müde die Lampe lösche und abschließe,
beginnt hinter der eisernen Tür ein seltsames Theater.
Die Uhren verhandeln, welche Stunde derzeit gültig sei,
Koffer träumen von Inseln, Palästen, unendlichen Abenteuern,
Socken suchen verzweifelt ihre vermissten Partner,
ein Planet aus Plastik dreht sich stolz vor dem kaputten Spiegel,
und leise, beinahe zart, übt die Gitarre eine traurige Melodie.
Mäuse tanzen, Kerzen leuchten, und niemand bezahlt Eintritt.
Unmöglich, behaupten Sie? Dann verraten Sie mir gefälligst, weshalb
die Puppe morgens stets anders sitzt und der Teppich nach Meer riecht!

Eines Dienstags im Februar, draußen glänzte Eis am Brunnen,
erschien eine winzige Oma, gestützt auf ihren Enkel.
„Mein Ehemann“, begann sie, „starb im Frühling. Herz, Magen, alles zugleich.
Ein halbes Jahrhundert lang hat er mich geärgert, geliebt, mir Suppe serviert.
Jetzt vergesse ich allmählich den Klang seiner Stimme.
Hat sie vielleicht irgendjemand abgegeben?“ Der Junge wurde rot.
Schweigend durchsuchte ich Schränke, Tüten, Säcke, jeden Winkel,
bis endlich ein schwarzes Telefon im untersten Fach zu klingeln anfing.
„Liebling?“, knackte es darin. „Kauf Butter, Eier, Kartoffeln. Und pass auf, es ist glatt!“
Sie weinte nicht. Sie bestätigte den Empfang mit ruhiger Hand.

Und ich? Kein Beruf schützt vor privaten Verlusten.
Meine Mutter sang, während sie putzte, mein Vater reparierte Motoren;
an der nördlichen Küste gehörten uns ein Boot, zwei Kühe, etliche Bäume.
Hinterher kamen Schulden, Krankheit, Umzug, ein hässlicher Prozess.
Auch eine Liebe habe ich verlegt, irgendwo zwischen Grenze und Hauptstadt:
Sie rauchte, trug geliehenen Schmuck, spielte Tennis und log hervorragend.
Am Gleis schenkte sie mir Schokolade und versprach, täglich anzurufen.
Geliefert wurde jedoch nie etwas, außer der Rechnung vom Hotel.
Manchmal fülle ich abends, wenn der Flur leer ist, eine Karte aus,
notiere ihre Adresse, streiche sie durch und wasche die Tassen.

Gestern beschloss nun der Stadtrat mit knapper Mehrheit unser Ende.
Zu teuer, hieß es, geringe Nachfrage, künftig laufe alles digital.
Ein schlanker Experte mit perfekten Zähnen und englischen Begriffen
zeigte bunte Kurven, lobte den Fortschritt und übersah die Menschen.
Ab April entsteht hier ein veganes Restaurant samt Bar und Bildschirmen.
Ich habe weder protestiert noch geheult, sondern Fenster geöffnet,
Blumen gegossen, den Ofen geräumt und jene Briefe,
tausend Stück, mit frischen Marken zur Post gebracht.
Mögen sie ankommen, egal wann, womöglich erst bei den Erben:
Eine Entschuldigung, glaube ich, braucht kein Datum.

Heute ist Freitag, der letzte. Schnee bedeckt Dächer, Brücken, Zäune.
Ich schalte die Heizung ab, umarme die Puppe, hole meinen Mantel.
Da stößt etwas gegen die Scheibe: klein, nass, grün.
Es betet laut, kichert über einen uralten Scherz, rechnet zweimal falsch
und klettert durch die Lücke auf meine Schulter, als wäre ich ein Zweig.
Ich setze den Hut des Alten auf. Er passt, erstaunlich genau.
Sollen andere die Wände abreißen! Ich kenne einen Hof
am Rand der Siedlung und ein Kind, das bestimmt noch wartet.
„Nichts verschwindet endgültig“, erkläre ich unterwegs dem Vogel.
„Trotzdem“, antwortet er, und wir wandern um die Ecke, dem Wind entgegen.
```

### Das Fundbüro, with English

#### Stanza 1

> Im Kellergeschoss des Rathauses, unterhalb einer steilen Treppe,  
> *In the basement of the town hall, below a steep staircase,*
>
> verwalte ich seit zwölf Jahren treu, was unsere Stadt verliert.  
> *I have faithfully managed for twelve years what our city loses.*
>
> Mein Vorgänger, ein bescheidener Riese mit dünnem Haar und kräftigen Händen,  
> *My predecessor, a modest giant with thin hair and strong hands,*
>
> übergab mir damals Schlüssel, Kasse, Kalender und folgenden Rat:  
> *handed over to me back then keys, cash box, calendar and the following advice:*
>
> „Nichts verschwindet endgültig, junger Kollege, es wechselt bloß den Eigentümer.  
> *"Nothing disappears for good, young colleague, it merely changes its owner.*
>
> Urteile niemals, zähle gründlich, und koche starken Kaffee!“  
> *Never judge, count thoroughly, and make strong coffee!"*
>
> Dann nahm er Hut und Rucksack, nickte, grinste schief  
> *Then he took hat and rucksack, nodded, grinned crookedly*
>
> und spazierte langsam hinaus in den dichten Nebel, Richtung Bahnhof.  
> *and strolled slowly out into the thick fog, towards the station.*
>
> Drei Wochen später lag sein eigener Hut in meinem Regal,  
> *Three weeks later his own hat lay on my shelf,*
>
> feucht vom Herbst, ohne Notiz, Namen oder Erklärung.  
> *damp from the autumn, without note, name or explanation.*

- *verwalte ich seit zwölf Jahren*: present tense for something still going on.
- *Urteile* is a command (*urteilen*), not the plural of *das Urteil*.

#### Stanza 2

> Links hängen Jacken, Hemden, Anzüge, ein elegantes Kleid mit Flecken;  
> *On the left hang jackets, shirts, suits, an elegant dress with stains;*
>
> rechts lagern Taschen, Brillen, Handys, Romane, einzelne Schuhe.  
> *on the right are stored bags, glasses, mobile phones, novels, single shoes.*
>
> Ganz oben ruht ein türkischer Teppich neben Gitarre, Horn und Fahne,  
> *At the very top rests a Turkish carpet beside guitar, horn and flag,*
>
> darunter schläft ein Fahrrad, dem irgendwer die Kette geklaut hat.  
> *beneath it sleeps a bicycle whose chain somebody has pinched.*
>
> Es gibt ein künstliches Bein aus Stahl, sorgfältig gereinigt.  
> *There is an artificial leg made of steel, carefully cleaned.*
>
> Wer, frage ich mich, betrat damit das Gebäude und verließ es ohne?  
> *Who, I ask myself, entered the building with it and left without?*
>
> Eine blinde Puppe überwacht den Kasten voller Spielzeug,  
> *A blind doll watches over the box full of toys,*
>
> zwei Messer, eine Kugel, Zigaretten, einen ausländischen Pass,  
> *two knives, a bullet, cigarettes, a foreign passport,*
>
> einen goldenen Ring, in den jemand das Wort „trotzdem“ schnitt,  
> *a golden ring into which someone cut the word "nevertheless",*
>
> und eine Dose Erde, auf der geschrieben steht: „Heimat. Bitte nicht öffnen.“  
> *and a tin of earth on which is written: "Home. Please do not open."*

- *dem … geklaut hat*: the one who is robbed goes in the dative.
- *Kugel* can be "ball", "sphere" or "bullet"; the German leaves it open.
- *Heimat* is stronger than "home": the place you come from and belong to.

#### Stanza 3

> Ab acht Uhr klopfen sie: Bauern, Dichter, Rentner, Polizisten, Soldaten,  
> *From eight o'clock they knock: farmers, poets, pensioners, policemen, soldiers,*
>
> ein nervöser Pilot, ein betrunkener Pfarrer, eine schwangere Königin des Karnevals.  
> *a nervous pilot, a drunken pastor, a pregnant queen of the carnival.*
>
> Der Schauspieler sucht seinen Text, die Lehrerin ihre Geduld,  
> *The actor is looking for his lines, the teacher for her patience,*
>
> ein Trainer den Pokal, den er im Taxi geküsst hat.  
> *a coach for the trophy that he kissed in the taxi.*
>
> Ein dicker Unternehmer verlangt wütend seine Ehre zurück.  
> *A fat businessman furiously demands his honour back.*
>
> „In welcher Größe?“, möchte ich sachlich wissen und greife zum Stift.  
> *"In what size?" I ask, matter-of-factly, and reach for my pen.*
>
> Ein freches Mädchen beschreibt aufgeregt seinen grünen Vogel,  
> *A cheeky girl excitedly describes her green bird,*
>
> der Witze erzählen, beten und angeblich rechnen konnte.  
> *which could tell jokes, pray and, allegedly, do sums.*
>
> Ich trage alles ein: Länge, Gewicht, Alter, besondere Merkmale,  
> *I enter everything: length, weight, age, distinguishing features,*
>
> denn selbst was Flügel besitzt, verdient eine ordentliche Akte.  
> *for even what has wings deserves a proper file.*

- *möchte ich … wissen* is literally "I would like to know".
- *seinen grünen Vogel* is literally "its green bird", because *Mädchen* is neuter.
- *trage … ein* is one split verb, *eintragen*.

#### Stanza 4

> Selbstverständlich herrschen hier Vorschriften. Gemäß Artikel sieben, Absatz fünf,  
> *Naturally, regulations prevail here. According to Article Seven, Paragraph Five,*
>
> beträgt die Frist sechs Monate; die Gebühr richtet sich nach dem Wert.  
> *the time limit is six months; the fee depends on the value.*
>
> Wer Ansprüche erhebt, muss Ausweis, Unterschrift und Beweise vorlegen.  
> *Whoever makes claims must present identification, signature and proof.*
>
> Schriftliche Anträge werden geprüft, genehmigt oder höflich abgelehnt;  
> *Written applications are examined, approved or politely rejected;*
>
> Beschwerden schickt man umgehend an die zuständige Behörde,  
> *complaints are sent immediately to the responsible authority,*
>
> wo sie vermutlich friedlich unter grauem Staub begraben liegen.  
> *where they presumably lie peacefully buried under grey dust.*
>
> Was keiner abholt, wird verkauft, gespendet, gelegentlich verbrannt.  
> *What no one collects is sold, donated, occasionally burned.*
>
> So lautet das Gesetz. Ich habe es mehrfach gebrochen:  
> *So reads the law. I have broken it several times:*
>
> Fremde Briefe nämlich, schwer von Trauer, Stolz oder Sehnsucht,  
> *Other people's letters, you see, heavy with grief, pride or longing,*
>
> verstecke ich im Ofen, den seit dem Weltkrieg niemand anzündet.  
> *I hide in the stove, which no one has lit since the World War.*

- *sich richten nach*: to depend on, to go by.
- *einen Anspruch erheben*: fixed phrase, to make a claim.
- *schickt man*: German uses *man* where English uses the passive.
- *fremd* here means "belonging to someone else".

#### Stanza 5

> Denn manches lässt sich weder messen noch wiegen noch fotografieren.  
> *For some things can be neither measured nor weighed nor photographed.*
>
> Ein Minister gestand, seine Überzeugung sei ihm im Wahlkampf entfallen.  
> *A minister confessed that his conviction had slipped away from him in the election campaign.*
>
> Ein Flüchtling vermisste die Stille, bevor Bomben fielen,  
> *A refugee missed the silence before bombs fell,*
>
> das Dorf am Fluss, die Schafe, Großvaters Honig, den Geruch nach Rauch und Brot.  
> *the village by the river, the sheep, Grandfather's honey, the smell of smoke and bread.*
>
> Ein Professor hatte über Nacht jeglichen Zweifel verloren  
> *A professor had lost all doubt overnight*
>
> und zitterte, weil ihm plötzlich sämtliche Theorien gefielen.  
> *and was trembling, because suddenly he liked every single theory.*
>
> Zwei Geschwister stritten heftig um eine gemeinsame Kindheit;  
> *Two siblings argued fiercely over a shared childhood;*
>
> jeder schwor, der andere habe sie heimlich behalten.  
> *each swore the other had secretly kept it.*
>
> Ich bot ihnen Stühle an, Tee, Kuchen, ein sanftes Lied,  
> *I offered them chairs, tea, cake, a gentle song,*
>
> und siehe da: Gegen Mittag lachten beide über denselben verrückten Hund.  
> *and lo and behold: towards noon both were laughing about the same crazy dog.*

- *lässt sich … messen*: *sich lassen* + infinitive = "can be done".
- *etwas entfällt mir*: it slips my mind. The minister forgot his conviction like a phone number.
- *sei*, *habe*: reported speech, the claims of the speakers.
- *ihm … gefielen*: with *gefallen*, the thing liked is the subject.

#### Stanza 6

> Nachts, sobald ich müde die Lampe lösche und abschließe,  
> *At night, as soon as I wearily put out the lamp and lock up,*
>
> beginnt hinter der eisernen Tür ein seltsames Theater.  
> *a strange theatre begins behind the iron door.*
>
> Die Uhren verhandeln, welche Stunde derzeit gültig sei,  
> *The clocks negotiate which hour is currently valid,*
>
> Koffer träumen von Inseln, Palästen, unendlichen Abenteuern,  
> *suitcases dream of islands, palaces, endless adventures,*
>
> Socken suchen verzweifelt ihre vermissten Partner,  
> *socks search desperately for their missing partners,*
>
> ein Planet aus Plastik dreht sich stolz vor dem kaputten Spiegel,  
> *a plastic planet turns proudly in front of the broken mirror,*
>
> und leise, beinahe zart, übt die Gitarre eine traurige Melodie.  
> *and quietly, almost tenderly, the guitar practises a sad melody.*
>
> Mäuse tanzen, Kerzen leuchten, und niemand bezahlt Eintritt.  
> *Mice dance, candles glow, and nobody pays admission.*
>
> Unmöglich, behaupten Sie? Dann verraten Sie mir gefälligst, weshalb  
> *Impossible, you claim? Then kindly tell me why*
>
> die Puppe morgens stets anders sitzt und der Teppich nach Meer riecht!  
> *the doll is always sitting differently in the morning and the carpet smells of the sea!*

- *müde*: plain adjective where English needs an adverb.
- *verraten*: to betray, but with information, to reveal a secret.
- *gefälligst*: "kindly" in an irritated tone.
- *riechen nach*: to smell of.

#### Stanza 7

> Eines Dienstags im Februar, draußen glänzte Eis am Brunnen,  
> *One Tuesday in February, outside ice gleamed on the fountain,*
>
> erschien eine winzige Oma, gestützt auf ihren Enkel.  
> *a tiny granny appeared, leaning on her grandson.*
>
> „Mein Ehemann“, begann sie, „starb im Frühling. Herz, Magen, alles zugleich.  
> *"My husband," she began, "died in the spring. Heart, stomach, everything at once.*
>
> Ein halbes Jahrhundert lang hat er mich geärgert, geliebt, mir Suppe serviert.  
> *For half a century he annoyed me, loved me, served me soup.*
>
> Jetzt vergesse ich allmählich den Klang seiner Stimme.  
> *Now I am gradually forgetting the sound of his voice.*
>
> Hat sie vielleicht irgendjemand abgegeben?“ Der Junge wurde rot.  
> *Has anybody perhaps handed it in?" The boy turned red.*
>
> Schweigend durchsuchte ich Schränke, Tüten, Säcke, jeden Winkel,  
> *Silently I searched through cupboards, bags, sacks, every corner,*
>
> bis endlich ein schwarzes Telefon im untersten Fach zu klingeln anfing.  
> *until at last a black telephone in the lowest compartment began to ring.*
>
> „Liebling?“, knackte es darin. „Kauf Butter, Eier, Kartoffeln. Und pass auf, es ist glatt!“  
> *"Darling?" it crackled inside. "Buy butter, eggs, potatoes. And watch out, it's slippery!"*
>
> Sie weinte nicht. Sie bestätigte den Empfang mit ruhiger Hand.  
> *She did not cry. She confirmed receipt with a steady hand.*

- *Hat sie … abgegeben*: *sie* is the voice, and the object. The subject is *irgendjemand*.
- *Empfang*: receipt of goods, and also phone or radio reception.

#### Stanza 8

> Und ich? Kein Beruf schützt vor privaten Verlusten.  
> *And I? No profession protects against private losses.*
>
> Meine Mutter sang, während sie putzte, mein Vater reparierte Motoren;  
> *My mother sang while she cleaned, my father repaired engines;*
>
> an der nördlichen Küste gehörten uns ein Boot, zwei Kühe, etliche Bäume.  
> *on the northern coast a boat, two cows, quite a few trees belonged to us.*
>
> Hinterher kamen Schulden, Krankheit, Umzug, ein hässlicher Prozess.  
> *Afterwards came debts, illness, moving house, an ugly lawsuit.*
>
> Auch eine Liebe habe ich verlegt, irgendwo zwischen Grenze und Hauptstadt:  
> *I have mislaid a love, too, somewhere between border and capital:*
>
> Sie rauchte, trug geliehenen Schmuck, spielte Tennis und log hervorragend.  
> *She smoked, wore borrowed jewellery, played tennis and lied superbly.*
>
> Am Gleis schenkte sie mir Schokolade und versprach, täglich anzurufen.  
> *On the platform she gave me chocolate and promised to call daily.*
>
> Geliefert wurde jedoch nie etwas, außer der Rechnung vom Hotel.  
> *Nothing was ever delivered, however, except the bill from the hotel.*
>
> Manchmal fülle ich abends, wenn der Flur leer ist, eine Karte aus,  
> *Sometimes in the evening, when the corridor is empty, I fill out a card,*
>
> notiere ihre Adresse, streiche sie durch und wasche die Tassen.  
> *note down her address, cross it out and wash the cups.*

- *verlegen*: to mislay; also to move, to postpone, to publish.
- *Schulden* (debts) is the plural of *Schuld* (guilt, blame).
- *Gleis*: literally the track, also the station platform.

#### Stanza 9

> Gestern beschloss nun der Stadtrat mit knapper Mehrheit unser Ende.  
> *Yesterday the city council decided on our end by a narrow majority.*
>
> Zu teuer, hieß es, geringe Nachfrage, künftig laufe alles digital.  
> *Too expensive, they said, low demand, in future everything would run digitally.*
>
> Ein schlanker Experte mit perfekten Zähnen und englischen Begriffen  
> *A slim expert with perfect teeth and English terms*
>
> zeigte bunte Kurven, lobte den Fortschritt und übersah die Menschen.  
> *showed colourful curves, praised progress and overlooked the people.*
>
> Ab April entsteht hier ein veganes Restaurant samt Bar und Bildschirmen.  
> *From April, a vegan restaurant will take shape here, complete with bar and screens.*
>
> Ich habe weder protestiert noch geheult, sondern Fenster geöffnet,  
> *I neither protested nor bawled, but opened windows,*
>
> Blumen gegossen, den Ofen geräumt und jene Briefe,  
> *watered flowers, cleared out the stove and took those letters,*
>
> tausend Stück, mit frischen Marken zur Post gebracht.  
> *a thousand of them, with fresh stamps to the post office.*
>
> Mögen sie ankommen, egal wann, womöglich erst bei den Erben:  
> *May they arrive, no matter when, possibly not until the heirs:*
>
> Eine Entschuldigung, glaube ich, braucht kein Datum.  
> *An apology, I believe, needs no date.*

- *hieß es*: "it was said", without naming who said it.
- *laufe*: reported speech again.
- *erst* here means "not until".

#### Stanza 10

> Heute ist Freitag, der letzte. Schnee bedeckt Dächer, Brücken, Zäune.  
> *Today is Friday, the last one. Snow covers roofs, bridges, fences.*
>
> Ich schalte die Heizung ab, umarme die Puppe, hole meinen Mantel.  
> *I switch off the heating, hug the doll, fetch my coat.*
>
> Da stößt etwas gegen die Scheibe: klein, nass, grün.  
> *Then something bumps against the windowpane: small, wet, green.*
>
> Es betet laut, kichert über einen uralten Scherz, rechnet zweimal falsch  
> *It prays loudly, giggles at an ancient joke, gets its sums wrong twice*
>
> und klettert durch die Lücke auf meine Schulter, als wäre ich ein Zweig.  
> *and climbs through the gap onto my shoulder, as if I were a branch.*
>
> Ich setze den Hut des Alten auf. Er passt, erstaunlich genau.  
> *I put on the old man's hat. It fits, astonishingly well.*
>
> Sollen andere die Wände abreißen! Ich kenne einen Hof  
> *Let others tear down the walls! I know a farmyard*
>
> am Rand der Siedlung und ein Kind, das bestimmt noch wartet.  
> *at the edge of the settlement and a child who is surely still waiting.*
>
> „Nichts verschwindet endgültig“, erkläre ich unterwegs dem Vogel.  
> *"Nothing disappears for good," I explain to the bird on the way.*
>
> „Trotzdem“, antwortet er, und wir wandern um die Ecke, dem Wind entgegen.  
> *"Nevertheless," he answers, and we wander round the corner, into the wind.*

- *Sollen andere …!*: "let them, I don't care".
- *bestimmt* here means "surely"; also the participle of *bestimmen*.
- *Trotzdem* is the word cut into the ring in stanza 2.
