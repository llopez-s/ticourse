# Verificació local de l’ACTIC avançat

## Proves de convalidació

**30 de desembre de 2026** · Branca `feat/actic-proves-convalidacio` a partir de `a2648a7b`. Perfils de prova independents.

| Cas | Resultat de la prova |
| --- | --- |
| Segona oportunitat | Després d’un error a la diagnosi s’obre una pregunta diferent. També s’hi arriba des de la missió. L’esborrany es conserva en recarregar i l’encert convalida el bloc. |
| Prova de missió | A la missió 1.3, 4 de 5 blocs convaliden tota la missió i el pla passa a 57 h. No hi ha correcció ni pistes fins al final. El bloc fallat surt a la llibreta de repàs. |
| Per sota del 80 % | A la missió 1.1, una resposta en blanc deixa la prova en 3 de 4. Els tres encerts queden convalidats i el segon intent només demana la pregunta pendent. |
| Prova de districte | 8 de 10 blocs cobreixen les quatre missions del districte 5. Els cinc reptes continuen pendents. |
| Repte i simulacre | Un repte correcte al primer intent convalida els seus cinc blocs. Al simulacre A, el bloc amb una activitat fallada no es convalida, ni tampoc cap bloc que només tingui un «cert o fals». |
| XP i bancs reservats | Les proves de missió no sumen XP ni marquen lliçons com a fetes. No es descarrega cap banc de simulacre. |
| Pantalles | Llista, presentació, pregunta i resultat a 360 i 1.366 px, i llista a 320 px, sense desbordament horitzontal. |
| Versió anterior | Una còpia amb una prova superada es carrega a la compilació d’`a2648a7b` sense canvis. Aquella versió mostra 4 blocs convalidats perquè no coneix la regla del 80 %. En tornar a la versió nova se’n recuperen els 5. |

Les 70 segones preguntes les ha respost un revisor automàtic sense veure la clau. Va coincidir en 69. La que no coincidia i una cinquantena de detalls de redacció es van corregir després, i aquestes correccions no han tingut una segona revisió a cegues. Cap persona no les ha revisat encara.

La prova `node scripts/check-actic-validation.cjs $url <carpeta-dist-anterior>` comprova les vies noves. La carpeta és opcional i ha de contenir una compilació que ja inclogui l’ACTIC. `check-actic-exam.cjs` comprova la convalidació des del simulacre. Les regles dels llindars són a `src/lib/actic/validation.test.ts`.

## Convalidacions per bloc

**28 de desembre de 2026** · Branca `feat/actic-convalidacions` a partir de `d4963936`. Les comprovacions locals utilitzen perfils de prova independents.

| Cas | Resultat de la prova |
| --- | --- |
| Encert inicial | El bloc 1.1.3 descompta 30 min. El mapa mostra 59 h 30 min i la missió 1.1 queda en 1 h 30 min. |
| Omissió i resposta parcial | Es recupera l’esborrany després de recarregar. En validar una resposta incompleta de tria múltiple, el bloc va a la llibreta i el pla es manté en 60 h. |
| 15 encerts | 15 blocs convalidats i 52 h 20 min distribuïdes en 11 setmanes. |
| 15 + 55 encerts | 70 blocs i 19 missions cobertes, 24 h en 5 setmanes. Els reptes, els simulacres, els XP i les resolucions autònomes queden intactes. L’orientació remet al primer repte. |
| Revisió del pla | Tornar a incloure el primer bloc suma 30 min. Després de recarregar es pot convalidar de nou. La guia HTML, la navegació i el perfil reflecteixen els canvis. |
| Continuïtat | Una còpia JSON amb un encert actiu i un de reincorporat al pla es restaura en un perfil buit. En canviar la versió del curs al mateix navegador i port, un perfil amb 15 encerts a `d4963936` passa de 60 h a 52 h 20 min sense escriure cap canvi al quadern ni als XP. |
| Repàs | Un encert substitueix els errors anteriors del bloc en la proposta del dia. Un error posterior genera repàs i conserva la convalidació. |
| Represa | El mapa torna a l’activitat opcional ajornada amb l’esborrany intacte. Després de cobrir una missió combinant convalidacions i casos autònoms, tornar a incloure un bloc permet reprendre la missió en aquest punt. |
| Guia impresa | Amb tots els encerts, el PDF generat des del navegador mostra 24 h, 5 setmanes, 70 marques de convalidació, 208 caselles per repassar els objectius i 19 casos autònoms. |

La prova `node scripts/check-actic-credits.cjs $url` comprova els fluxos d’ús i `node scripts/check-actic-profile.cjs $url` inclou l’exportació i la restauració. Les proves de `src/lib/actic/credits.test.ts` comproven també el càlcul de les setmanes i la combinació de pràctica i convalidació dins d’una mateixa missió. El recompte del curs exigeix una activitat per indicador i enunciats diferents dels 300 casos de simulacre.

## Primera versió del curs

**27 de desembre de 2026** · Alertópolis · Branca `feat/actic-avancat` a partir de `7097636a5de2137048bc1cc72680e07fdb8223a8`. Els resultats següents corresponen a la versió inicial, abans d’integrar-la a `main`.

El curs es pot recórrer de principi a fi amb perfils locals. La [guia](actic-avancat.md) descriu el calendari, les fonts de la Generalitat i les regles pròpies de puntuació. La [matriu](actic-cobertura.md) permet trobar la missió, el criteri de revisió i els casos d’examen de cada indicador.

### Què es va comprovar a la primera versió

| Àmbit | Resultat observat |
| --- | --- |
| Catàleg | Quatre itineraris. Canvis amb el selector a 320, 360, 390, 768, 1.024, 1.366 i 1.920 px. En seleccionar ACTIC, el document passa al català. En sortir, torna al castellà. Es conserven la lliçó, la millor nota i l’exempció del perfil de prova. |
| Currículum | 19 missions, 70 indicadors i 208 resultats. Són 150 procediments, 53 actituds i 5 coneixements. Els 20 resultats amb IA explícita formen part d’aquests 208. Les claus de nivell 2 i 3 estan separades. |
| Activitats | Els blocs combinen demostració, pràctica guiada i situacions autònomes. Els 69 blocs de decisions ofereixen 207 situacions i 1.230 alternatives incorrectes contextualitzades. El bloc 1.3.2 treballa tres objectius directament en una taula de reserves. |
| Recorregut complet | Un perfil fictici resol la diagnosi de 15 activitats abans que s’introduïssin les convalidacions per bloc. Fa les 38 situacions dels 19 simuladors, completa els 208 objectius sense pistes i supera els cinc reptes mitjançant els controls de la pàgina. Es conserva la revisió en recarregar i no es repeteixen els punts. Cap petició als bancs cronometrats durant aquest recorregut. |
| Ajuda i transferència | A «Reserves que no quadren», un perfil demana suport, tanca el diàleg i recupera el focus, la regla i les seleccions. Resol després una llista diferent sense ajuda. Un segon perfil fa el cas directament. El reforç i l’autoavaluació externa no acrediten domini per si sols. |
| Planificació | Les proves comproven sessions de 5, 10, 20 o 30 minuts, tria alternativa, prioritat de represa d’un simulacre i retorn als 2, 7 i 21 dies. Es conserven el nombre d’intents i les vuit observacions més recents per objectiu. |
| Dos perfils | Amb la mateixa sessió de deu minuts, un error en validació de dades porta al bloc 1.3.2 i un error en privacitat al 4.2.4. S’ha canviat la proposta, s’ha recuperat després de recarregar i s’ha obert la pràctica de la llibreta. L’accés directe a lliçó, diagnosi, llibreta i examen de les tres altres pistes ha conservat l’idioma, la targeta i l’historial en tornar a l’ACTIC. |
| Fitxers | Descàrrega al navegador de 41 recursos i 19 guies, comparats amb els originals. L’arxiu ZIP conté també un índex. S’han verificat els noms, tots els bytes, la codificació de les taules i la integritat del llibre de càlcul. |
| Full de reserves | Abril i Maig, 102 fórmules en total. S’ha verificat el recàlcul en reobrir el llibre i en variar dades de prova. Una còpia recalculada amb LibreOffice Calc conserva els valors esperats de les 102 fórmules i les dues validacions per full. No s’ha obert amb Excel d’escriptori. |
| Quadern | S’han renderitzat i inspeccionat les 27 pàgines. 265 camps amb 208 caselles d’objectius, 15 d’autoavaluació i 42 camps de text. Una còpia emplenada conserva una marca i una anotació en reobrir-la. La impressió de la guia HTML en A4 ha donat 11 pàgines amb 208 caselles, 19 casos autònoms i 19 referències. |
| Accessibilitat | Recorregut amb teclat a 390 i 1.366 px als quatre itineraris, sense incidències a les comprovacions de focus, noms i estructura. Zoom del navegador al 200 % amb una finestra de 1.366 × 768 px. Les set vistes d’ACTIC provades mantenen 683 px d’amplada útil sense desbordament horitzontal de pàgina. |
| Pantalles | 20 vistes i estats per amplada a 320, 390 i 1.366 px. Les 60 execucions d’axe-core no han detectat infraccions. Inclouen el diàleg d’ajuda, la prova en curs, la confirmació i la revisió. |
| Còpies i desament | Es recuperen els casos, les evidències i la prova A tancada. La prova B activa queda al navegador d’origen. Es rebutgen un fitxer danyat i la substitució d’un perfil existent. Amb la quota local esgotada, es mostra l’avís i es pot exportar la feina temporal. |
| Intercanvi de dades | S’ha provat la sincronització amb un servei simulat local. Dos navegadors amb itineraris diferents convergeixen sense canviar l’itinerari actiu, tornar a escriure dades idèntiques, duplicar proves ni traslladar la llibreta específica. També s’han provat desconnexió, retorn de connexió i marcadors de reinici. |
| Retorn a la versió anterior | S’ha exportat el perfil fictici de la compilació de partida amb 85 XP i una lliçó feta. La versió nova l’ha admès, ha desat una pràctica de l’ACTIC i ha generat una segona còpia. En recuperar l’original a la compilació anterior, el perfil era idèntic i la feina d’ACTIC es conservava per separat. |

## Simulacres

El banc té **300 enunciats i 300 explicacions diferents**. Hi ha 60 activitats reservades per a A, 60 per a B i 180 per als tres primers lots addicionals. Cadascun dels cinc simulacres té 12 activitats per àrea i deu formats en total. Les quotes i els criteris de crèdit parcial que la Generalitat no publica són decisions pedagògiques d’Alertópolis.

Amb dades de prova s’han resolt les cinc proves des de la interfície. El simulacre A, amb un error intencionat, ha donat **562/570**. B i els tres lots addicionals han donat **570/570**. No hi ha hagut repeticions entre els 300 casos i el següent sorteig n’ha anunciat 60. La revisió d’A ha conduït a una pràctica relacionada sense descarregar B.

| Cas de referència | Resultat |
| --- | --- |
| Llindar calculat sobre els punts sense arrodonir | 398,99 de 570 queda per sota del 70 %. 399 de 570 hi arriba. |
| 42 encerts complets i 18 blancs | Amb les activitats de menys pes sumen 370 punts. Amb les de més pes sumen 426 punts. |
| Quatre passos de simulació | Encert al primer intent, al segon, al tercer i un pas sense resoldre. La suma dona 5,25 punts de 12. |
| Banc incomplet o inaccessible | Es rebutja el sorteig incomplet. El rellotge encara no corre i es pot tornar a practicar. |
| Temps ordinari i ampliat | 100 i 125 minuts. La recàrrega conserva l’ordre, les marques, la posició, els dos intents gastats i el venciment original. El pas s’atura al tercer intent. |
| Edició en caducar | Es puntua l’última resposta registrada. Un canvi sense validar ni navegar queda fora. La revisió posterior manté un sol resultat. |
| 60 en blanc | A set amplades s’ha comprovat la caducitat, la reobertura del resultat i l’absència de punts d’experiència i d’evidències noves de domini. |

Les proves de temps utilitzen un rellotge controlat de navegador. Els resultats mostren com corregeix el programa. No mesuren el temps real que necessitarà una persona ni serveixen de predicció d’aprovat.

## Compilació i càrrega inicial

L’entorn de prova utilitza Windows, Node 22.24.0, Vitest 3.2.7 i Vite 7.3.8. A la versió inicial hi havia 990 proves superades i una d’omesa. Dues comprovacions van passar del límit de 5 segons, la dels materials de YouTube i la de la cerca d’oposicions. En repetir-les per separat amb un marge més ampli es van completar. Per fer-les més precises, ara es comprova cada vídeo per separat i cada consulta comparteix l’índex de l’itinerari. Es conserven les comprovacions i els límits de temps.

A la branca de treball, `npm run check` ha acabat correctament amb **82 fitxers de proves, 1.196 proves superades i una d’omesa** a `src/data/gcti-deep.test.ts`. La darrera execució amb un màxim de dos processos de prova ha confirmat el resultat. S’han completat la comprovació de tipus i la compilació. Continua l’avís preexistent de Vite sobre blocs de més de 500 kB. El bloc general `course` passa d’uns 3.872 a 3.873 kB i queda fora de les tres entrades mesurades.

Les xifres següents corresponen a càrregues en perfils nous de Chrome contra el servidor local de previsualització, en una finestra de 1.366 × 850 px. Es compten les peticions i la suma dels cossos codificats del mateix origen. La columna JS és una part del total. La mesura no inclou capçaleres ni temps de xarxa.

| Entrada | Peticions | Bytes totals | Bytes JS | Variació del total |
| --- | ---: | ---: | ---: | ---: |
| Inici original | 10 | 151.539 | 128.456 | — |
| Inici amb quatre itineraris | 11 | 156.405 | 133.211 | +4.866 |
| Retorn a oposicions original | 11 | 194.886 | 171.803 | — |
| Retorn a oposicions amb quatre itineraris | 12 | 201.795 | 178.601 | +6.909 |
| Entrada directa a l’ACTIC | 12 | 192.789 | 165.420 | Sense equivalent anterior |

En aquestes mesures, el planificador passa a tenir un fitxer compartit propi. Cap de les tres entrades carrega preguntes de simulacre. Els PDF, ZIP i XLSX opcionals es baixen a petició. S’ha comparat cadascuna de les tres descàrregues del servidor amb el fitxer original, la còpia del projecte i la compilació final. Tots els bytes coincideixen. També s’han revisat els 17 enllaços relatius dels documents i les referències a l’ACTIC del README.

## Com repetir les proves

Des de la carpeta de treball, utilitza Node 22. L’ordre `npm ci` només és necessària per preparar una còpia neta amb les dependències del projecte. La còpia de treball lliurada ja està preparada. Per conservar el progrés, fes servir sempre el mateix navegador, adreça i port.

```powershell
$env:VITEST_MIN_FORKS = '1'
$env:VITEST_MAX_FORKS = '2'
$env:VITEST_MIN_THREADS = '1'
$env:VITEST_MAX_THREADS = '2'
npm run check
node scripts/course-statistics.mjs
git diff --check
```

Per actualitzar la matriu després d’un canvi d’autoria, executa `node scripts/course-statistics.mjs --write`, revisa les diferències i repeteix l’ordre sense `--write`. El recompte comprova indicadors, activitats, durades i separació de bancs.

A Windows, [Obre-ACTIC.cmd](../Obre-ACTIC.cmd) reutilitza el servidor quan ja respon amb aquesta compilació. També permet iniciar el curs després de reiniciar l’ordinador. `.\Obre-ACTIC.cmd --comprova` comprova si el servidor local coincideix amb la compilació sense obrir el navegador. Si prefereixes iniciar-lo des del terminal, mantén aquesta ordre oberta mentre utilitzis el curs.

```powershell
npm run preview -- --host 127.0.0.1 --port 4183 --strictPort
```

### Navegador

Els recorreguts s’han executat amb Playwright 1.66.1 i axe-core 4.14.1 instal·lats en un directori de proves separat. No són necessaris per estudiar. Per preparar un entorn igual sense afegir dependències a l’aplicació, utilitza un altre terminal de PowerShell.

```powershell
$qa = Join-Path $env:TEMP ('actic-qa-' + [guid]::NewGuid())
npm install --prefix $qa --no-save playwright@1.66.1 axe-core@4.14.1
$env:NODE_PATH = Join-Path $qa 'node_modules'
& (Join-Path $qa 'node_modules\.bin\playwright.cmd') install chromium
$url = 'http://127.0.0.1:4183/ticourse/'
node scripts/check-actic-pilot.cjs $url
node scripts/check-actic-journey.cjs $url
node scripts/check-actic-credits.cjs $url
node scripts/check-actic-validation.cjs $url
node scripts/check-actic-course.cjs $url
node scripts/check-actic-exam.cjs $url
node scripts/check-actic-layout.cjs $url
node scripts/check-actic-profile.cjs $url
node scripts/check-switch.cjs $url
node scripts/check-keyboard.cjs $url
node scripts/check-full-exam.cjs $url
node scripts/test-sync-browser.mjs --actic
node scripts/check-actic-start.cjs
```

`check-actic-course.cjs` accepta `--guide` després de l’URL per limitar la prova a la guia. Si es defineix `PRINT_GUIDE` amb la ruta d’un PDF de prova, el navegador hi imprimeix una còpia A4. `check-actic-layout.cjs` accepta la variable `SHOTS` amb una carpeta de captures existent. Els casos de navegador utilitzen perfils temporals i dades fictícies. A la prova de còpies, la vista de resultats i la llista de simulacres tenen la mateixa adreça. Per passar d’A a B cal prémer «Totes les proves». S’ha verificat la transició amb aquest botó.

La prova de zoom requereix el Chromium complet compatible amb extensions. `CH` permet indicar un executable per als altres recorreguts. Per comparar el pes de dues compilacions cal utilitzar el mateix navegador. A la mesura anterior s’ha fet servir Chrome d’escriptori amb un perfil temporal per entrada.

```powershell
$env:FULL_CH = node -p "require('playwright').chromium.executablePath()"
node scripts/check-zoom.cjs local
```

### Materials

`node scripts/export-actic-materials.mjs <carpeta-nova>` exporta les dinou carpetes i l’índex a partir dels mateixos recursos que ofereixen les missions. El manteniment del paquet i del quadern està separat de l’aplicació web. Per verificar-los amb Python 3.12 i pypdf 6.10.0, utilitza la primera ordre. Per generar una nova edició en una carpeta inexistent, la segona ordre necessita a més ReportLab 4.4.9 i les fonts Segoe UI del sistema. Es pot especificar una carpeta de fonts amb `--fonts`.

```powershell
python -X utf8 scripts/package-actic-practice.py --check
python -X utf8 scripts/package-actic-practice.py --output .\edicio-actic
```

S’han provat les dues modalitats. La generació utilitza una carpeta nova i deixa intactes els fitxers per a l’alumnat. Abans d’actualitzar `public/actic/`, revisa les pàgines, els formularis i els enllaços del PDF, i torna a obrir el llibre de reserves amb les fórmules recalculades.

## Còpia i retorn segur

1. Abans de canviar de versió, desa la còpia JSON des del perfil i conserva el directori compilat anterior en una carpeta separada. Si hi ha un simulacre en curs, acaba’l al mateix navegador. El temporitzador manté l’hora límit encara que es tanqui la pàgina.
2. Si falla la importació o la correcció, conserva la darrera còpia vàlida i el perfil actual. Atura l’actualització. Obre la versió anterior en un altre perfil o port i carrega-hi la còpia feta amb aquella versió.
3. Per tornar a l’ACTIC, obre `#/recupera-actic` amb el navegador de destinació buit i importa la còpia nova. L’itinerari ACTIC guarda els intents i el treball detallat al navegador. El servei general només sincronitza camps compartits.
4. Per reproduir la prova amb una compilació anterior ja conservada, utilitza `node scripts/check-actic-rollback.cjs $url <carpeta-dist-anterior>`. Cal una compilació anterior a l’ACTIC, com `7097636a`. La prova treballa en perfils efímers, separats del navegador de l’alumne.

## Límits i revisió amb alumnat

Les **60 hores** són la proposta de dedicació abans de les convalidacions. El calendari complet suma una hora d’acollida, 36 de missions, 10 de reptes, 8 de repàs i 5 de simulacres amb revisió. Les proves addicionals i les pràctiques externes són opcionals. No s’ha fet una prova longitudinal de 60 hores amb persones.

La [fitxa per a la prova amb alumnat](actic-prova-amb-alumnat.md) inclou un encàrrec, una sessió de 45 minuts, solucions per a qui observa i comprovacions amb tecnologia de suport. Per validar la durada i la dificultat, convé observar un grup que necessiti recuperar el nivell mitjà i un grup que ja treballi amb autonomia. Cal registrar temps per format, pistes utilitzades, errors repetits i encert en una situació nova. També queda pendent una prova amb lector de pantalla real. Les comprovacions d’accessibilitat fetes cobreixen estructura, noms, focus, teclat i zoom. La pràctica de fabricació és una simulació, sense cap màquina connectada.

Els enunciats són originals. Els resultats no equivalen a una acreditació oficial.
