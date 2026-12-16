// Lerninhalte: Norwegisch (Bokmål) für deutschsprachige Anfänger.
// n = Norwegisch, d = Deutsch, h = Aussprachehilfe (optional, deutsche Lautschrift-Annäherung)
window.LESSONS = [
  {
    id: 1, city: 'Oslo', title: 'Hallo!', topic: 'Begrüßen und bedanken',
    tip: 'Norweger sagen sehr oft „takk“. Nach dem Essen sagt man sogar „takk for maten“ (danke für das Essen).',
    sound: 'Das „d“ am Wortende ist oft stumm: god klingt wie „gu“, ha det wie „ha de“.',
    words: [
      { n: 'hei', d: 'hallo', h: 'hai' },
      { n: 'god morgen', d: 'guten Morgen', h: 'gu MORN' },
      { n: 'god dag', d: 'guten Tag', h: 'gu daag' },
      { n: 'ha det', d: 'tschüss', h: 'HA-de' },
      { n: 'ha det bra', d: 'mach’s gut', h: 'HA-de braa' },
      { n: 'takk', d: 'danke' },
      { n: 'tusen takk', d: 'vielen Dank', h: 'TÜÜ-sen takk' },
      { n: 'ja', d: 'ja' },
      { n: 'nei', d: 'nein', h: 'nai' },
      { n: 'unnskyld', d: 'Entschuldigung', h: 'ÜN-schüll' }
    ],
    sentences: [
      { n: 'Hei, god morgen!', d: 'Hallo, guten Morgen!' },
      { n: 'Nei takk.', d: 'Nein danke.' },
      { n: 'Ha det bra!', d: 'Mach’s gut!' }
    ]
  },
  {
    id: 2, city: 'Drammen', title: 'Wer bist du?', topic: 'Sich vorstellen',
    tip: 'Verben haben im Präsens nur eine Form für alle Personen: jeg heter, du heter, hun heter. Viel einfacher als im Deutschen!',
    sound: 'Bei „hv“ ist das h stumm: hva klingt wie „wa“, hvor wie „wur“.',
    words: [
      { n: 'jeg', d: 'ich', h: 'jai' },
      { n: 'du', d: 'du', h: 'dü' },
      { n: 'og', d: 'und', h: 'o' },
      { n: 'hva', d: 'was', h: 'wa' },
      { n: 'heter', d: 'heiße / heißt', h: 'HEE-ter' },
      { n: 'Hva heter du?', d: 'Wie heißt du?', h: 'wa HEE-ter dü' },
      { n: 'Jeg heter Anna.', d: 'Ich heiße Anna.', h: 'jai HEE-ter Anna' },
      { n: 'Hvor kommer du fra?', d: 'Woher kommst du?', h: 'wur KOM-mer dü fraa' },
      { n: 'Jeg kommer fra Tyskland.', d: 'Ich komme aus Deutschland.', h: 'jai KOM-mer fraa TÜSK-lan' },
      { n: 'Hyggelig å møte deg!', d: 'Schön, dich kennenzulernen!', h: 'HÜG-geli o MÖÖ-te dai' }
    ],
    sentences: [
      { n: 'Hva heter du?', d: 'Wie heißt du?' },
      { n: 'Jeg kommer fra Tyskland.', d: 'Ich komme aus Deutschland.' },
      { n: 'Hei, jeg heter Anna.', d: 'Hallo, ich heiße Anna.' }
    ]
  },
  {
    id: 3, city: 'Kristiansand', title: 'Zahlen 1–10', topic: 'Zählen',
    tip: 'Beim Zählen sagt man „en“ (eins). Vor sächlichen Wörtern heißt es „ett“: ett barn (ein Kind).',
    sound: 'å klingt wie das o in „offen“ oder „Ofen“: åtte = „OT-te“.',
    words: [
      { n: 'en', d: 'eins', h: 'een' },
      { n: 'to', d: 'zwei', h: 'tuu' },
      { n: 'tre', d: 'drei', h: 'tree' },
      { n: 'fire', d: 'vier', h: 'FII-re' },
      { n: 'fem', d: 'fünf' },
      { n: 'seks', d: 'sechs' },
      { n: 'sju', d: 'sieben', h: 'schüü' },
      { n: 'åtte', d: 'acht', h: 'OT-te' },
      { n: 'ni', d: 'neun', h: 'nii' },
      { n: 'ti', d: 'zehn', h: 'tii' }
    ],
    sentences: [
      { n: 'Jeg er ti år.', d: 'Ich bin zehn Jahre alt.' },
      { n: 'Jeg har fem kroner.', d: 'Ich habe fünf Kronen.' },
      { n: 'En, to, tre!', d: 'Eins, zwei, drei!' }
    ]
  },
  {
    id: 4, city: 'Stavanger', title: 'Im Café', topic: 'Bestellen und bezahlen',
    tip: 'Unbestimmter Artikel: „en“ für männliche und weibliche Wörter, „et“ für sächliche. en kaffe, et vann. Ein Wort für „bitte“ beim Bestellen gibt es kaum, man hängt einfach „takk“ an.',
    sound: '„gj“ klingt wie „j“: gjerne = „JÄR-ne“.',
    words: [
      { n: 'en kaffe', d: 'ein Kaffee', h: 'en KAF-fe' },
      { n: 'en te', d: 'ein Tee' },
      { n: 'et vann', d: 'ein Wasser', h: 'et wann' },
      { n: 'en bolle', d: 'ein Hefebrötchen', h: 'en BOL-le' },
      { n: 'med melk', d: 'mit Milch' },
      { n: 'Jeg vil gjerne ha …', d: 'Ich hätte gern …', h: 'jai wil JÄR-ne ha' },
      { n: 'Hva koster det?', d: 'Was kostet das?', h: 'wa KOS-ter de' },
      { n: 'kroner', d: 'Kronen', h: 'KRUU-ner' },
      { n: 'vær så god', d: 'bitte schön (beim Geben)', h: 'wär-scho-GU' },
      { n: 'kort', d: 'Karte (zum Bezahlen)', h: 'kort' }
    ],
    sentences: [
      { n: 'Jeg vil gjerne ha en kaffe.', d: 'Ich hätte gern einen Kaffee.' },
      { n: 'En te med melk, takk.', d: 'Einen Tee mit Milch, bitte.' },
      { n: 'Hva koster det?', d: 'Was kostet das?' }
    ]
  },
  {
    id: 5, city: 'Bergen', title: 'Familie', topic: 'Über die Familie sprechen',
    tip: 'Der bestimmte Artikel wird hinten angehängt: en bror → broren (der Bruder), et barn → barnet (das Kind). Weibliche Wörter können auch „ei“ haben: ei/en søster.',
    sound: 'ø klingt wie das deutsche ö: søster = „SÖS-ter“.',
    words: [
      { n: 'mor', d: 'Mutter', h: 'muur' },
      { n: 'far', d: 'Vater', h: 'faar' },
      { n: 'en bror', d: 'ein Bruder', h: 'en bruur' },
      { n: 'en søster', d: 'eine Schwester', h: 'en SÖS-ter' },
      { n: 'et barn', d: 'ein Kind', h: 'et baarn' },
      { n: 'foreldre', d: 'Eltern', h: 'for-ÄL-dre' },
      { n: 'en familie', d: 'eine Familie', h: 'en fa-MII-lie' },
      { n: 'en venn', d: 'ein Freund', h: 'en wenn' },
      { n: 'jeg har', d: 'ich habe', h: 'jai haar' },
      { n: 'familien min', d: 'meine Familie', h: 'fa-MII-lien min' }
    ],
    sentences: [
      { n: 'Jeg har en bror og en søster.', d: 'Ich habe einen Bruder und eine Schwester.' },
      { n: 'Dette er familien min.', d: 'Das ist meine Familie.' },
      { n: 'Jeg har to barn.', d: 'Ich habe zwei Kinder.' }
    ]
  },
  {
    id: 6, city: 'Ålesund', title: 'Einkaufen', topic: 'Im Supermarkt',
    tip: 'Fisch ist in Ålesund überall: Die Stadt ist eine der großen Fischereihäfen Norwegens. Achtung, „dyr“ heißt teuer und auch Tier!',
    sound: '„kj“ klingt wie das „ch“ in „ich“: kjøpe = „CHÖÖ-pe“.',
    words: [
      { n: 'et brød', d: 'ein Brot', h: 'et brö' },
      { n: 'en ost', d: 'ein Käse', h: 'en ust' },
      { n: 'melk', d: 'Milch' },
      { n: 'en fisk', d: 'ein Fisch' },
      { n: 'et eple', d: 'ein Apfel', h: 'et EP-le' },
      { n: 'en butikk', d: 'ein Laden', h: 'en bü-TIKK' },
      { n: 'kjøpe', d: 'kaufen', h: 'CHÖÖ-pe' },
      { n: 'billig', d: 'günstig', h: 'BIL-li' },
      { n: 'dyr', d: 'teuer', h: 'dür' },
      { n: 'Hvor mye koster det?', d: 'Wie viel kostet das?', h: 'wur MÜ-e KOS-ter de' }
    ],
    dialogue: [
      { who: 'A', n: "Hei! Kan jeg hjelpe deg?", d: "Hallo! Kann ich dir helfen?" },
      { who: 'B', n: "Ja, takk. Hvor mye koster fisken?", d: "Ja, danke. Wie viel kostet der Fisch?" },
      { who: 'A', n: "Den koster hundre kroner.", d: "Er kostet hundert Kronen." },
      { who: 'B', n: "Det er dyrt. Har du noe billig?", d: "Das ist teuer. Hast du etwas Günstiges?" },
      { who: 'A', n: "Ja, osten er billig i dag.", d: "Ja, der Käse ist heute günstig." },
      { who: 'B', n: "Fint, jeg kjøper ost og brød.", d: "Gut, ich kaufe Käse und Brot." }
    ],
    sentences: [
      { n: 'Jeg kjøper brød og ost.', d: 'Ich kaufe Brot und Käse.' },
      { n: 'Fisken er dyr.', d: 'Der Fisch ist teuer.' },
      { n: 'Hvor mye koster melk?', d: 'Wie viel kostet Milch?' }
    ]
  },
  {
    id: 7, city: 'Trondheim', title: 'Wo ist …?', topic: 'Nach dem Weg fragen',
    tip: 'Fragewörter: hva (was), hvor (wo), hvem (wer), når (wann), hvorfor (warum). Die meisten beginnen mit hv und einem stummen h.',
    sound: '„sj“ klingt wie „sch“: stasjonen = „sta-SCHUU-nen“.',
    words: [
      { n: 'hvor', d: 'wo', h: 'wur' },
      { n: 'Hvor er …?', d: 'Wo ist …?', h: 'wur är' },
      { n: 'til venstre', d: 'nach links', h: 'til WEN-stre' },
      { n: 'til høyre', d: 'nach rechts', h: 'til HÖI-re' },
      { n: 'rett fram', d: 'geradeaus' },
      { n: 'stasjonen', d: 'der Bahnhof', h: 'sta-SCHUU-nen' },
      { n: 'toalettet', d: 'die Toilette', h: 'tu-a-LET-te' },
      { n: 'her', d: 'hier', h: 'här' },
      { n: 'der', d: 'dort', h: 'där' },
      { n: 'langt', d: 'weit', h: 'langt' }
    ],
    dialogue: [
      { who: 'A', n: "Unnskyld, hvor er stasjonen?", d: "Entschuldigung, wo ist der Bahnhof?" },
      { who: 'B', n: "Gå rett fram og så til venstre.", d: "Geh geradeaus und dann nach links." },
      { who: 'A', n: "Er det langt?", d: "Ist es weit?" },
      { who: 'B', n: "Nei, det er ikke langt. Fem minutter.", d: "Nein, es ist nicht weit. Fünf Minuten." },
      { who: 'A', n: "Tusen takk!", d: "Vielen Dank!" },
      { who: 'B', n: "Bare hyggelig!", d: "Gern geschehen!" }
    ],
    sentences: [
      { n: 'Hvor er stasjonen?', d: 'Wo ist der Bahnhof?' },
      { n: 'Det er til venstre.', d: 'Es ist links.' },
      { n: 'Gå rett fram.', d: 'Geh geradeaus.' }
    ]
  },
  {
    id: 8, city: 'Bodø', title: 'Tage und Zeit', topic: 'Wochentage und Zeitangaben',
    tip: 'Das Verb steht immer an zweiter Stelle (wie im Deutschen): „I dag er det fredag.“ Wochentage schreibt man klein.',
    sound: 'ø in lørdag und søndag klingt wie „ö“: „LÖÖR-da“, „SÖN-da“.',
    words: [
      { n: 'i dag', d: 'heute', h: 'i daag' },
      { n: 'i morgen', d: 'morgen', h: 'i MORN' },
      { n: 'i går', d: 'gestern', h: 'i goor' },
      { n: 'mandag', d: 'Montag', h: 'MAN-da' },
      { n: 'fredag', d: 'Freitag', h: 'FREE-da' },
      { n: 'lørdag', d: 'Samstag', h: 'LÖÖR-da' },
      { n: 'søndag', d: 'Sonntag', h: 'SÖN-da' },
      { n: 'en uke', d: 'eine Woche', h: 'en ÜÜ-ke' },
      { n: 'nå', d: 'jetzt', h: 'noo' },
      { n: 'Hva er klokka?', d: 'Wie spät ist es?', h: 'wa är KLOK-ka' }
    ],
    dialogue: [
      { who: 'A', n: "Hva er klokka?", d: "Wie spät ist es?" },
      { who: 'B', n: "Klokka er ti.", d: "Es ist zehn Uhr." },
      { who: 'A', n: "Skal vi ta en kaffe i dag?", d: "Wollen wir heute einen Kaffee trinken?" },
      { who: 'B', n: "I dag har jeg ikke tid. Men i morgen?", d: "Heute habe ich keine Zeit. Aber morgen?" },
      { who: 'A', n: "Ja, i morgen er fint.", d: "Ja, morgen passt gut." },
      { who: 'B', n: "Vi ses i morgen!", d: "Bis morgen!" }
    ],
    sentences: [
      { n: 'I dag er det fredag.', d: 'Heute ist Freitag.' },
      { n: 'Vi ses i morgen!', d: 'Bis morgen!' },
      { n: 'Hva er klokka nå?', d: 'Wie spät ist es jetzt?' }
    ]
  },
  {
    id: 9, city: 'Lofoten', title: 'Das Wetter', topic: 'Über das Wetter reden',
    tip: 'Ein norwegisches Sprichwort: „Det finnes ikke dårlig vær, bare dårlige klær.“ Es gibt kein schlechtes Wetter, nur schlechte Kleidung.',
    sound: '„rt“ und „rn“ verschmelzen zu einem Laut, bei dem die Zunge nach hinten gebogen wird: varmt, nordlys.',
    words: [
      { n: 'været', d: 'das Wetter', h: 'WÄÄ-re' },
      { n: 'Det er kaldt.', d: 'Es ist kalt.', h: 'de är kalt' },
      { n: 'Det er varmt.', d: 'Es ist warm.', h: 'de är warmt' },
      { n: 'sol', d: 'Sonne', h: 'suul' },
      { n: 'Det regner.', d: 'Es regnet.', h: 'de RÄI-ner' },
      { n: 'Det snør.', d: 'Es schneit.', h: 'de snöör' },
      { n: 'vind', d: 'Wind', h: 'winn' },
      { n: 'fint vær', d: 'schönes Wetter', h: 'fiint wäär' },
      { n: 'nordlys', d: 'Nordlicht', h: 'NUUR-lüs' },
      { n: 'i dag', d: 'heute', h: 'i daag' }
    ],
    dialogue: [
      { who: 'A', n: "Hvordan er været i Lofoten?", d: "Wie ist das Wetter auf den Lofoten?" },
      { who: 'B', n: "Det er kaldt, og det snør.", d: "Es ist kalt, und es schneit." },
      { who: 'A', n: "Ser du nordlys?", d: "Siehst du Nordlicht?" },
      { who: 'B', n: "Ja, i går så jeg nordlys!", d: "Ja, gestern habe ich Nordlicht gesehen!" },
      { who: 'A', n: "Så fint! Her regner det.", d: "Wie schön! Hier regnet es." }
    ],
    sentences: [
      { n: 'I dag er det kaldt.', d: 'Heute ist es kalt.' },
      { n: 'Det er fint vær i dag.', d: 'Heute ist schönes Wetter.' },
      { n: 'Det snør i Lofoten.', d: 'Es schneit auf den Lofoten.' }
    ]
  },
  {
    id: 10, city: 'Tromsø', title: 'Ich spreche Norwegisch', topic: 'Sprachen und Verständigung',
    tip: 'Verneinung: „ikke“ steht nach dem Verb. Jeg forstår ikke (ich verstehe nicht). Fragen bildet man, indem das Verb nach vorne kommt: Snakker du tysk?',
    sound: 'Das Wort „ikke“ klingt wie „IK-ke“, das e am Ende wird immer kurz gesprochen.',
    words: [
      { n: 'snakke', d: 'sprechen', h: 'SNAK-ke' },
      { n: 'norsk', d: 'Norwegisch', h: 'noschk' },
      { n: 'tysk', d: 'Deutsch', h: 'tüsk' },
      { n: 'engelsk', d: 'Englisch', h: 'ENG-elsk' },
      { n: 'litt', d: 'ein bisschen' },
      { n: 'sakte', d: 'langsam', h: 'SAK-te' },
      { n: 'lære', d: 'lernen', h: 'LÄÄ-re' },
      { n: 'Jeg forstår ikke.', d: 'Ich verstehe nicht.', h: 'jai for-STOOR IK-ke' },
      { n: 'Kan du gjenta?', d: 'Kannst du das wiederholen?', h: 'kan dü JEN-ta' },
      { n: 'Snakker du engelsk?', d: 'Sprichst du Englisch?', h: 'SNAK-ker dü ENG-elsk' }
    ],
    dialogue: [
      { who: 'A', n: "Hei! Snakker du norsk?", d: "Hallo! Sprichst du Norwegisch?" },
      { who: 'B', n: "Ja, litt. Jeg lærer norsk.", d: "Ja, ein bisschen. Ich lerne Norwegisch." },
      { who: 'A', n: "Hvor kommer du fra?", d: "Woher kommst du?" },
      { who: 'B', n: "Jeg kommer fra Tyskland.", d: "Ich komme aus Deutschland." },
      { who: 'A', n: "Du snakker godt norsk!", d: "Du sprichst gut Norwegisch!" },
      { who: 'B', n: "Takk! Kan du snakke litt sakte?", d: "Danke! Kannst du etwas langsamer sprechen?" },
      { who: 'A', n: "Ja, selvfølgelig.", d: "Ja, selbstverständlich." }
    ],
    sentences: [
      { n: 'Jeg snakker litt norsk.', d: 'Ich spreche ein bisschen Norwegisch.' },
      { n: 'Snakker du tysk?', d: 'Sprichst du Deutsch?' },
      { n: 'Kan du snakke sakte?', d: 'Kannst du langsam sprechen?' }
    ]
  }
];

// Aussprache-Trainer: die typischen Stolpersteine für Deutschsprachige
window.SOUNDS = [
  { s: 'æ', d: 'Wie ein offenes „ä“ in „Bär“.', ex: [['være', 'sein'], ['lære', 'lernen'], ['vær', 'Wetter']] },
  { s: 'ø', d: 'Wie das deutsche „ö“.', ex: [['søster', 'Schwester'], ['brød', 'Brot'], ['søndag', 'Sonntag']] },
  { s: 'å', d: 'Wie das „o“ in „offen“ oder „Ofen“.', ex: [['åtte', 'acht'], ['nå', 'jetzt'], ['går', 'gestern']] },
  { s: 'o', d: 'Oft wie ein deutsches „u“!', ex: [['god', 'gut'], ['bok', 'Buch'], ['sol', 'Sonne']] },
  { s: 'u', d: 'Zwischen „ü“ und „u“, mit gespitzten Lippen.', ex: [['du', 'du'], ['tusen', 'tausend'], ['uke', 'Woche']] },
  { s: 'kj', d: 'Wie das „ch“ in „ich“.', ex: [['kjøpe', 'kaufen'], ['kino', 'Kino'], ['kirke', 'Kirche']] },
  { s: 'skj / sj', d: 'Wie „sch“. Auch „sk“ vor i, y und ø.', ex: [['skje', 'Löffel'], ['stasjon', 'Bahnhof'], ['ski', 'Ski']] },
  { s: 'hv / hj', d: 'Das h ist stumm.', ex: [['hva', 'was'], ['hvor', 'wo'], ['hjem', 'nach Hause']] },
  { s: 'ei / øy', d: 'ei wie „äi“, øy wie „öi“.', ex: [['nei', 'nein'], ['hei', 'hallo'], ['høyre', 'rechts']] },
  { s: 'rs', d: 'Wird zu „sch“.', ex: [['norsk', 'Norwegisch'], ['Lars', 'Lars'], ['vers', 'Vers']] },
  { s: 'stummes -d / -g', d: 'Am Wortende oft nicht gesprochen.', ex: [['god', 'gut'], ['jeg', 'ich'], ['fredag', 'Freitag']] }
];
