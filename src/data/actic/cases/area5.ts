import { station } from './station';

export const area5 = {
  '5.1.1': station(
    'En Pau rep un correu que demana «un ordinador millor». Observar la tasca mostra que fan videotrucades alhora que consulten dues pàgines. Defineix una prova en llenguatge d’usuari, aplica-la al material disponible i compara el cost de resoldre el problema concret.',
    [
      'L’equip es desplaça entre aules durant sis hores sense endoll. El portàtil actual dura dues hores. Una bateria nova el faria durar set i la tauleta nova no obre el programa de registre.',
      'La sala fa videoconferències amb dotze persones al voltant d’una taula. L’ordinador funciona bé, però el so del fons és inintel·ligible. Un micròfon de sala és compatible i el nou miniordinador duu el mateix micròfon integrat.',
      'Dues professionals editen plànols que requereixen 16 GB de memòria. Els equips actuals admeten fins a 8 GB. L’estació nova en té 24 i el programari ha superat la prova amb un fitxer habitual.',
    ],
    [
      'Converteix la necessitat en una prova',
      'Una especificació útil inclou la tasca, el context i el resultat mínim. Comprova l’eina real que s’haurà de fer servir.',
      [
        'Completar sis hores de registre itinerant sense recàrrega',
        'Mesurar sis hores en repòs amb el programa tancat',
        'Registrar durant dues hores amb l’endoll disponible',
      ],
      [
        'Entendre les dotze intervencions des de l’altra seu',
        'Escoltar només la persona més pròxima a la càmera',
        'Comprovar que es veu tota la taula a la imatge',
      ],
      [
        'Editar el plànol de mostra amb almenys 16 GB compatibles',
        'Veure una miniatura estàtica del plànol',
        'Obrir el programa sense carregar cap fitxer de treball',
      ],
    ],
    [
      'Argumenta la decisió de compra',
      'Mesura què resol cada opció i quina restricció deixa pendent. Un model més nou no compensa la manca de compatibilitat.',
      [
        'Renovar la bateria i repetir la jornada amb l’aplicació actual',
        'Comprar la tauleta sense provar l’aplicació de registre',
        'Mantenir la bateria de dues hores amb un carregador de paret',
      ],
      [
        'Afegir el micròfon de sala i contrastar els llocs més llunyans',
        'Comprar el miniordinador amb la mateixa captació de so',
        'Substituir només els altaveus de la sala emissora',
      ],
      [
        'Valorar l’estació de 24 GB perquè l’ampliació antiga no arriba al mínim',
        'Ampliar els equips antics fins al màxim de 8 GB',
        'Afegir 16 GB de disc i conservar la memòria actual',
      ],
    ],
  ),
  '5.1.2': station(
    'En un equip compartit, posa els ajustos personals al perfil corresponent. Prova que el teclat, la sortida de so i la mida del text es recuperin en tornar a entrar. Una fitxa amb la funció i un exemple és més útil que una captura de pantalla descontextualitzada.',
    [
      'L’Ada necessita ampliació i contrast elevat. En Biel treballa amb escala normal i dos monitors. Han de conservar les preferències en perfils separats.',
      'La Joana utilitza lector de pantalla amb auriculars. L’Oriol necessita subtítols i altaveus durant formació. Les dues sortides d’àudio estan disponibles.',
      'La Rita usa un teclat amb una sola mà i necessita tecles especials seqüencials. L’Èric utilitza ratolí per a esquerrans i no vol canviar el teclat.',
    ],
    [
      'Prepara els perfils',
      'Configura l’ajust amb cada persona i verifica el perifèric associat. Una preferència global pot interferir amb l’altra sessió.',
      [
        'Contrast i escala al perfil de l’Ada, monitors estesos al d’en Biel',
        'Contrast elevat i zoom global als dos perfils',
        'Escala normal i pantalles duplicades també per a l’Ada',
      ],
      [
        'Veu als auriculars per a la Joana i subtítols amb altaveus per a l’Oriol',
        'Activar el lector pels altaveus i desactivar els subtítols',
        'Aplicar una única sortida a tots dos perfils',
      ],
      [
        'Combinacions seqüencials per a la Rita i botó principal invertit per a l’Èric',
        'Activar només el teclat en pantalla als dos comptes',
        'Intercanviar els botons de tots els perfils i exigir dreceres simultànies',
      ],
    ],
    [
      'Ensenya a reproduir la prova',
      'Dona una tasca observable en un segon equip i verifica què passa després de canviar d’usuari. Registra el nom de la funció i el resultat esperat.',
      [
        'Llegir un formulari ampliat i després moure una finestra entre pantalles amb l’altre perfil',
        'Comprovar la resolució des d’un sol perfil',
        'Canviar els dos ajustos en un mateix compte sense canviar d’usuari',
      ],
      [
        'Escoltar una etiqueta en privat i verificar el text sincronitzat al segon compte',
        'Provar els altaveus amb música i donar per bona la lectura',
        'Verificar només els subtítols amb els auriculars de la Joana',
      ],
      [
        'Executar una drecera per parts i provar el clic principal a l’altre compte',
        'Comprovar una drecera prement totes les tecles alhora',
        'Moure el punter sense provar el botó ni la drecera',
      ],
    ],
  ),
  '5.1.3': station(
    'L’assistent de posada en marxa permet triar llengua, distribució del teclat, compte i configuració inicial. Després de completar-lo, reinicia la sessió virtual i comprova una activitat de l’ús previst. Conserva els privilegis d’administració separats de la feina habitual.',
    [
      'L’ordinador de recepció és permanent, ha de mantenir preferències personals, fer servir teclat català i accedir a la impressora autoritzada de torns.',
      'El terminal de consulta pública torna a l’estat inicial en sortir. Només cal un navegador amb el catàleg i cap dada de la persona anterior.',
      'L’equip d’edició té dues llengües de treball, requereix preferències persistents per membre i ha d’obrir una plantilla compartida sense poder canviar l’original.',
    ],
    [
      'Completa l’assistent virtual i valida el resultat',
      'Tria un perfil segons la persistència i la tasca. Prova després tant la funció necessària com el límit d’accés previst.',
      [
        'Compte estàndard personal, teclat català i pàgina de prova a la impressora de torns',
        'Sessió temporal i tria de teclat a cada inici',
        'Compte compartit i impressora genèrica sense prova',
      ],
      [
        'Sessió temporal restringida al catàleg i comprovació que en sortir s’esborra l’estat local',
        'Perfil permanent que reobre la darrera pestanya personal',
        'Sessió del personal que conserva les dades de la consulta',
      ],
      [
        'Perfils individuals, dues llengües i prova de còpia del model en lectura',
        'Una única sessió amb preferències comunes i accés d’edició a l’original',
        'Perfil temporal amb una llengua i esborrament de les preferències',
      ],
    ],
  ),
  '5.1.5': station(
    'Una sala mesura 90 Mb/s amb cable i 40 sense fil. Per comparar-los, fes servir el mateix equip, servidor, franja i volum. Si canvien la càrrega o la cobertura, no saps quina variable explica el resultat. Els perfils de pràctica són ficticis i ja estan autoritzats.',
    [
      'Un equip fix projecta contingut pesant. Hi ha presa cablejada inclosa al cost. El perfil autoritzat és Aula-Fixa. Tres assajos amb cable donen 88, 90 i 92 Mb/s i sense fil 38, 40 i 42.',
      'Un carretó es mou entre aules. La xarxa del centre cobreix tot el recorregut sense cost extra. El perfil autoritzat és Aula-Mòbil. Les medianes són 95 Mb/s amb cable i 80 sense fil. En calen 30.',
      'Una fira temporal no té línia fixa ni cobertura sense fil del centre. El pla autoritzat Exterior té 8 GB disponibles i en calen 3. Els resultats amb cable s’han pres a la seu buida i els de ràdio a la fira plena.',
    ],
    [
      'Tria la connexió',
      'Comprova la disponibilitat física, el moviment, la quota i el mínim requerit. Un resultat de velocitat elevat pot ser irrellevant si no es pot utilitzar a la destinació.',
      [
        'Connexió per cable de l’aula fixa',
        'Connexió sense fil a 40 Mb/s malgrat tenir cable disponible',
        'Contractació d’una línia mòbil addicional per a l’equip fix',
      ],
      [
        'Xarxa sense fil del centre durant el recorregut',
        'Cable fix obligatori entre aules per guanyar velocitat punta',
        'Nou pla mòbil de pagament encara que el centre ja dona cobertura',
      ],
      [
        'Connexió mòbil prevista per a la fira dins de la quota',
        'Presa cablejada de la seu encara que l’acte es faci a la fira',
        'Xarxa d’aules que no té cobertura a l’exterior',
      ],
    ],
    [
      'Aplica el perfil subministrat',
      'Fes servir el perfil que el centre associa al servei i a la ubicació. Si no hi és, demana al suport que el validi abans de continuar.',
      [
        'Aula-Fixa al punt de projecció',
        'Aula-Mòbil per a l’equip fix',
        'Exterior per al punt de projecció de l’aula',
      ],
      [
        'Aula-Mòbil als dispositius del carretó',
        'Aula-Fixa en totes les parades del carretó',
        'Exterior com a perfil diari de l’aula',
      ],
      [
        'Exterior al terminal de la fira',
        'Aula-Mòbil per al recinte fora de cobertura',
        'Aula-Fixa al terminal desplaçat',
      ],
    ],
    [
      'Interpreta les dades',
      'La mediana de tres mesures ordenades és la central. La diferència en Mb/s no és un percentatge i cal mantenir equivalents les condicions.',
      [
        'La mediana amb cable és 50 Mb/s més alta',
        'La diferència de medianes és de 54 Mb/s',
        'La mediana del cable és de 92 Mb/s',
      ],
      [
        'Hi ha 15 Mb/s de diferència i les dues opcions superen el mínim',
        'Els 15 Mb/s de diferència deixen la xarxa sense fil sota el mínim',
        'La connexió de 80 Mb/s és un 15 % més ràpida',
      ],
      [
        'Les mesures no aïllen l’efecte de la connexió perquè canvien lloc i càrrega',
        'La diferència observada es deu només al tipus de connexió',
        'La prova de la seu buida representa la càrrega de la fira',
      ],
    ],
  ),
  '5.1.6': station(
    'Al plànol del simulador, el personal veu l’espai de treball i la impressora interna. Les visites només veuen els recursos públics. Reserva un codi diferent per a cada dispositiu i comprova quants llocs queden. Un sensor només ha de comunicar la seva mesura al servei que la rep.',
    [
      'L’aula A té vuit posicions virtuals, sis ocupades. Dos nous terminals del personal demanen la posició 7. El sensor d’ambient només envia temperatura i les visites poden consultar el catàleg públic.',
      'L’aula B té cinc posicions, quatre ocupades. La impressora interna i un projector nou demanen la 5. El sensor de porta només comunica un recompte i es permet als visitants projectar en una pantalla pública independent.',
      'L’aula C té dotze posicions, deu ocupades. Dos terminals de consulta i una estació d’edició encara no assignats demanen tots la 11. El sensor d’energia només envia consum agregat. Els convidats només veuen l’agenda.',
    ],
    [
      'Dibuixa les connexions lògiques',
      'Uneix cada dispositiu al recurs de la seva funció. En el diagrama distingeix explícitament els equips interns dels accessibles per les visites.',
      [
        'Terminals de personal a espai de treball i catàleg obert en una vista separada',
        'Catàleg i escriptori intern en un únic espai de visites',
        'Destinar els terminals del personal exclusivament a la vista pública',
      ],
      [
        'Impressora de personal i pantalla de visites en serveis diferenciats',
        'Cua d’impressió i pantalla pública en una sola vista de visites',
        'Assignar la pantalla de visites al servei privat de personal',
      ],
      [
        'Consultes a l’agenda i estació d’edició al repositori intern',
        'Publicar el repositori intern a les dues consultes',
        'Reservar l’edició a les consultes de l’agenda',
      ],
    ],
    [
      'Resol la coincidència i calcula la capacitat',
      'Dues peticions per la mateixa posició no creen cap lloc. Resta les ocupades de les disponibles i deixa en espera els equips que no hi caben.',
      [
        'Assignar 7 i 8 i deixar zero posicions lliures',
        'Assignar 7 als dos equips i deixar 8 lliure',
        'Assignar 7 i 8 i comptar encara una plaça lliure',
      ],
      [
        'Assignar 5 a un equip i ajornar el segon fins que hi hagi una altra posició',
        'Posar la impressora i el projector a la 5 alhora',
        'Reservar les posicions 5 i 6 com si ja existissin',
      ],
      [
        'Assignar 11 i 12 a dues consultes i preveure una plaça addicional per a l’estació',
        'Assignar 11 als tres dispositius i mantenir 12 lliure',
        'Ocupar 11 i 12 i considerar que ja hi caben tots tres',
      ],
    ],
    [
      'Configura el mínim del sensor',
      'Permet únicament l’operació sobre el recurs que requereix la mesura. Comprova que no pugui consultar l’arxiu de treball.',
      [
        'Enviar graus al panell d’ambient',
        'Enviar la temperatura i els noms del personal',
        'Demanar al sensor una llista de consultes del catàleg',
      ],
      [
        'Enviar el nombre d’entrades al comptador',
        'Enviar un registre de persones identificades',
        'Demanar el detall dels treballs d’impressió',
      ],
      [
        'Escriure el consum agregat al registre energètic',
        'Generar un historial de consum per convidat',
        'Enviar els continguts de l’agenda al panell de consum',
      ],
    ],
    [
      'Prova la vista de visites',
      'Verifica amb el perfil fictici que el recurs públic es veu i els recursos privats queden fora de l’abast. Revisa també el perfil de treball.',
      [
        'Catàleg disponible sense l’espai del personal',
        'Acceptar la prova si el personal pot editar el catàleg',
        'Donar per bona una pantalla que també obre l’espai de treball',
      ],
      [
        'Pantalla pública disponible sense cua d’impressió interna',
        'Verificar la projecció des del compte intern exclusivament',
        'Admetre la consulta de la cua interna des del perfil de visita',
      ],
      [
        'Agenda visible sense les opcions d’edició del repositori',
        'Considerar correcta una vista on també apareixen controls d’edició',
        'Fer la prova només amb el compte de l’estació editora',
      ],
    ],
  ),
  '5.1.7': station(
    'Un full amb quatre torns i una regla de prioritat pot resoldre una assignació sense aprenentatge automàtic. Una predicció necessita dades representatives i mesures d’error. Un registre compartit entre entitats serveix per coordinar evidències, però no estima la demanda pel fet de ser distribuït.',
    [
      'Un únic centre reparteix deu places en ordre d’arribada. La regla és pública i no es pot prioritzar cap perfil. Un proveïdor ofereix una predicció amb dades personals.',
      'La xarxa vol anticipar demanda per hora amb dos milions de comptatges agregats. Una IA ajusta personal segons la previsió. Dues seus rurals tenen pocs sensors i sovint queden infradotades.',
      'Tres associacions independents necessiten constància comuna de la cessió de material. Ja tenen una base coordinada. Volen comparar-la amb un registre distribuït i han de poder rectificar errors. No demanen prediccions.',
    ],
    [
      'Compara les tecnologies amb la necessitat',
      'Diferencia automatitzar una regla, gestionar volums alts, predir un resultat i mantenir una traça compartida. Més complexitat comporta obligacions de manteniment.',
      [
        'Cua ordenada i reproduïble sense perfils predictius',
        'Ordenar les sol·licituds segons la previsió d’assistència',
        'Fer un sorteig entre les deu primeres i les deu següents',
      ],
      [
        'Tractament dels comptatges i previsió contrastada amb una referència simple',
        'Usar una previsió general sense comparar-la amb els recomptes',
        'Repartir el personal segons els últims deu accessos del centre més gran',
      ],
      [
        'Comparar governança i rectificació del registre comú i el distribuït',
        'Triar una previsió de retorns en lloc del registre de cessió',
        'Adoptar el registre distribuït sense avaluar les rectificacions',
      ],
    ],
    [
      'Pondera cost i impacte',
      'Estima els recursos addicionals i qui pot quedar en desavantatge. Inclou el cost de corregir errors i fer el servei accessible.',
      [
        'Evitar la recollida i el càlcul innecessaris i oferir entrada assistida a la cua',
        'Adquirir perfils predictius per personalitzar l’ordre',
        'Excloure la participació assistida per reduir el cost',
      ],
      [
        'Mesurar el cost del model i l’error per seu, incloses les menys instrumentades',
        'Avaluar només la mitjana d’error de tota la xarxa',
        'Calcular només el cost inicial i excloure les seus amb menys sensors',
      ],
      [
        'Comparar rèpliques, energia i càrrega de coordinació per a les entitats petites',
        'Comparar només el preu inicial del programari',
        'Afegir rèpliques sense estimar recursos ni manteniment',
      ],
    ],
    [
      'Defineix la revisió',
      'Qualsevol decisió amb efectes sobre persones necessita una explicació útil i una via de correcció adequada al cas. Un indicador tècnic no substitueix aquesta via.',
      [
        'Explicar posició i criteri de recepció i revisar manualment incidències d’ordre',
        'Amagar la posició i confiar en la recomanació personalitzada',
        'Donar per inapel·lable cada assignació automàtica',
      ],
      [
        'Mostrar la incertesa i deixar que cada responsable corregeixi la dotació prevista',
        'Assignar personal sense revisió encara que faltin dades',
        'Avaluar només la seu amb més sensors',
      ],
      [
        'Identificar els responsables del registre i com es resoldrà una cessió impugnada',
        'Tancar l’accés a qualsevol correcció de la cessió',
        'Deixar les reclamacions sense persona responsable',
      ],
    ],
  ),
  '5.2.1': station(
    'En Pau prova un tràmit només amb teclat. El botó «Següent» és visible, però el focus se’n va al peu abans d’arribar-hi. Anota el pas, l’ajust que s’ha provat i la millora esperada. Repeteix la mateixa operació després del canvi.',
    [
      'Una usuària amplia el text al 200 %. Al formulari de pràctica, el botó de confirmació queda darrere del resum fix a la dreta.',
      'Una persona usa control per veu. A la pantalla es veu «Envia» i el nom accessible del botó és «Confirma pas 8». L’ordre «Envia» no activa res.',
      'Amb el lector de pantalla s’anuncia «camp de text» tres vegades i l’error de municipi només es mostra en vermell. Les etiquetes del formulari no estan associades.',
    ],
    [
      'Prova la funció en una tasca concreta',
      'Reprodueix el pas amb el mètode d’interacció de la persona. Evita suposar que un canvi que millora l’aspecte també millora l’accés.',
      [
        'Ampliar al 200 % i recórrer el formulari fins al botó final',
        'Comprovar només la portada al 200 %',
        'Enviar el formulari al 100 % amb el resum amagat',
      ],
      [
        'Pronunciar el nom visible i comparar-lo amb el nom del control',
        'Activar el botó amb el ratolí i escoltar-ne el so',
        'Llegir el nom intern sense provar l’ordre que es veu',
      ],
      [
        'Escoltar cada camp i provocar una errada de municipi de prova',
        'Revisar només els colors dels tres camps',
        'Escoltar l’inici de la pàgina sense provocar cap error',
      ],
    ],
    [
      'Replanteja el pas',
      'Corregeix la barrera a l’origen i repeteix la mateixa tasca. Mantén les altres vies d’accés disponibles.',
      [
        'Reorganitzar el resum en una columna perquè no cobreixi la confirmació',
        'Impedir que l’usuari ampliï el text',
        'Fer el botó més petit sense moure el resum superposat',
      ],
      [
        'Fer coincidir l’etiqueta «Envia» i el nom accessible i tornar a provar la veu',
        'Canviar el color del botó conservant el nom accessible actual',
        'Deixar només una icona i mantenir «Confirma pas 8»',
      ],
      [
        'Vincular les etiquetes i anunciar l’error al costat del camp que cal corregir',
        'Fer el vermell més intens i mantenir els camps sense etiqueta',
        'Afegir el mateix nom als tres camps sense indicar quin té l’error',
      ],
    ],
  ),
  '5.2.2': station(
    'En un tràmit de pràctica, l’accés a l’expedient demana identificació i la presentació requereix una confirmació posterior. Llegeix les condicions del cas i mira quin estat en resulta. La persona fa els passos privats. El simulador no demana cap clau ni executa transaccions.',
    [
      'El servei fictici només demana identificar-se amb un mètode admès per llegir un expedient. Ofereixen també publicar la consulta en un registre descentralitzat obert sense necessitat funcional.',
      'Per presentar una al·legació de prova cal identificar-se, signar el document final i obtenir un rebut. Un servei alternatiu afirma que una anotació descentralitzada substitueix automàticament el rebut, però la fitxa no el reconeix.',
      'Un portal d’entitat exigeix el certificat de representació vigent indicat a la fitxa per signar. El servei experimental no té un procediment clar per corregir una anotació errònia i ofereix una operació irreversible.',
    ],
    [
      'Selecciona l’acció d’acreditació',
      'La identificació dona accés en el primer cas. En les altres fitxes cal signar i, quan s’especifica, acreditar la representació. Segueix els requisits del servei fictici.',
      [
        'Identificació admesa i consulta en lectura',
        'Exigir una signatura per a cada pantalla de lectura',
        'Fer servir una anotació pública com a única via d’entrada',
      ],
      [
        'Identificació, signatura de l’al·legació i comprovació del rebut',
        'Identificar-se i deixar el document com a esborrany',
        'Signar la versió de treball i tancar sense comprovant',
      ],
      [
        'Certificat de representació admès i signatura com a entitat',
        'Presentar la signatura personal sense acreditar representació',
        'Signar amb una representació caducada perquè havia funcionat abans',
      ],
    ],
    [
      'Guia les comprovacions prèvies',
      'Utilitza la fitxa de requisits i deixa que la persona introdueixi les dades privades fora de la pràctica. No s’han de compartir secrets amb qui dona suport.',
      [
        'Verificar la via d’accés i que correspon a l’expedient esperat',
        'Comprovar únicament que la pàgina té el logotip habitual',
        'Revisar la configuració de signatura sense identificar l’expedient',
      ],
      [
        'Llegir el document definitiu i localitzar el pas de registre',
        'Validar només el nom del fitxer provisional',
        'Comprovar el registre sense mirar la versió que se signarà',
      ],
      [
        'Confirmar vigència, representació i compatibilitat de l’entorn simulat',
        'Verificar només el nom comercial de l’entitat',
        'Considerar vàlid qualsevol certificat que encara no hagi caducat',
      ],
    ],
    [
      'Valora l’alternativa sense operar-hi',
      'Comprova la finalitat, el reconeixement al tràmit i els mecanismes de rectificació. Una promesa tecnològica no acredita que el servei accepti el resultat.',
      [
        'Evitar exposar en públic una consulta que només és de lectura privada',
        'Fer pública la consulta per tenir una còpia més',
        'Pressuposar que un registre obert és sempre imprescindible',
      ],
      [
        'Conservar el justificant requerit i descartar l’equivalència no documentada',
        'Substituir el rebut per una captura de l’anotació alternativa',
        'Donar per equivalent qualsevol comprovant datat',
      ],
      [
        'Aturar la proposta fins a aclarir responsabilitat i recuperació d’errors',
        'Donar per resolta la rectificació perquè queda una traça',
        'Acceptar el sistema perquè no permet desfer les operacions',
      ],
    ],
  ),
  '5.2.4': station(
    'Abans d’activar funcions intel·ligents en un dispositiu, escriu quin resultat milloren i quines dades han de sortir de l’aparell. Prova’l amb exemples variats i prepara una alternativa manual. En el simulador únicament es fan servir dades sintètiques.',
    [
      'Un cartell connectat només ha de mostrar el torn següent. Una funció d’IA ofereix reconeixement facial per anticipar l’arribada de visites sense una necessitat establerta.',
      'Un assistent de veu orienta sobre tràmits. Té mode de pulsació i opció d’enviar gravacions a un servei extern. La prova falla més sovint amb varietats dialectals poc representades.',
      'Un termòstat de l’aula pot aprendre horaris amb dades agregades de presència. Quan canvia el calendari escolar encén la climatització en dies buits. Hi ha un selector d’horari manual.',
    ],
    [
      'Limita les funcions del dispositiu',
      'Autoritza exclusivament la informació i l’operació necessàries. Si la funció convencional ja resol l’objectiu, comprova si el model aporta cap benefici.',
      [
        'Lectura del torn des d’una cua sense càmera ni dades biomètriques',
        'Afegir reconeixement facial per mostrar el número de torn',
        'Mostrar el nom complet amb cada torn',
      ],
      [
        'Captació voluntària durant la consulta i opció d’entrada escrita',
        'Fer obligatòria la veu i conservar totes les gravacions',
        'Mantenir la captació oberta entre consultes',
      ],
      [
        'Mesures agregades i ajust d’horari controlat pel responsable',
        'Exigir el nom de cada assistent per regular la temperatura',
        'Eliminar el control manual quan s’activa l’aprenentatge',
      ],
    ],
    [
      'Justifica l’ús de la IA i la revisió',
      'Mesura el benefici real i els errors per context. Valora privacitat, fiabilitat i alternatives per a qui el sistema atén pitjor.',
      [
        'Descartar el reconeixement perquè la pantalla funciona sense identificar cares',
        'Activar la funció perquè ja ve amb el dispositiu',
        'Prioritzar la predicció encara que n’hi hagi prou amb la cua',
      ],
      [
        'Provar diversos accents, revisar la retenció i mantenir suport humà equivalent',
        'Validar només l’accent més representat i extrapolar l’encert',
        'Mesurar només la velocitat mitjana de resposta',
      ],
      [
        'Contrastar el consum amb el calendari vigent i corregir manualment els dies tancats',
        'Mantenir el calendari antic fins que l’eina aprengui sola',
        'Revisar només la temperatura dels dies de classe',
      ],
    ],
  ),
  '5.2.5': station(
    'Una formació útil acaba amb una acció que la persona pot reproduir amb autonomia. Mostra una operació amb dades fictícies, acompanya una segona pràctica i reserva un canvi imprevist per a la prova final. Anota quines recomanacions ha calgut contrastar.',
    [
      'Les persones de recepció coincideixen a l’aula i fan per primer cop la tramesa. Necessiten veure com recuperar el rebut quan es tanca la pantalla. La IA confon la confirmació de lectura amb el justificant oficial del cas.',
      'Els voluntaris treballen en horaris diferents, amb connexió irregular. Han d’aprendre a preparar els adjunts per a un tràmit de pràctica. Els fòrums repeteixen un límit de mida que el servei acaba de canviar.',
      'Les responsables de les seus ja dominen el flux bàsic. Volen ajudar algú quan no funciona la identificació habitual. Una resposta automàtica dona per vàlids tots els mètodes, però el servei només en llista dos.',
    ],
    [
      'Escull el format de la formació',
      'Ajusta el grau d’acompanyament, la necessitat de xarxa i el nivell inicial. Proporciona una manera de tornar a provar el cas.',
      [
        'Taller presencial amb demostració i pràctica per parelles',
        'Presentació teòrica sense practicar la recuperació',
        'Lliurar només un llistat de passos sense obrir l’historial',
      ],
      [
        'Microguia descarregable i retorn asíncron amb exemples',
        'Sessió única en directe amb connexió permanent',
        'Vídeos llargs que només es poden veure en línia',
      ],
      [
        'Laboratori de casos avançats amb intercanvi de rols entre seus',
        'Tornar a explicar el procés bàsic sense incidències',
        'Donar una llista de mètodes sense practicar com orientar algú',
      ],
    ],
    [
      'Contrasta la recomanació comunitària',
      'La comunitat ajuda a trobar excepcions. Valida els consells amb les instruccions vigents i una prova reproduïble abans d’incorporar-los.',
      [
        'Comparar dos exemples de comprovants amb la fitxa del rebut exigit',
        'Donar per bo el missatge que digui «llegit»',
        'Seleccionar el document que suggereixi més vegades l’assistent',
      ],
      [
        'Preguntar per la data del consell i verificar la mida indicada a la fitxa actual',
        'Usar el valor més votat al fòrum encara que sigui anterior',
        'Acceptar la mida d’un tràmit diferent del mateix portal',
      ],
      [
        'Demanar casos documentats i limitar les alternatives a la llista admesa',
        'Donar per bones totes les vies esmentades al fòrum',
        'Assumir que els mètodes d’una altra entitat també hi funcionen',
      ],
    ],
    [
      'Prepara la prova final',
      'Canvia una circumstància i comprova el resultat sense intervenir. Un qüestionari de record no demostra que s’hagi completat el tràmit.',
      [
        'Presentar una mostra nova i localitzar el rebut des de l’historial',
        'Mostrar només l’avís de lectura sense recuperar el rebut',
        'Demanar que repeteixin de memòria el nom del botó',
      ],
      [
        'Preparar un lot diferent dins del límit i verificar que es pot adjuntar',
        'Reproduir el mateix lot antic sense comprovar-ne la mida',
        'Comprovar l’espai del disc sense adjuntar res',
      ],
      [
        'Guiar un perfil fictici per la segona via autoritzada i verificar-ne l’accés',
        'Repetir únicament el mètode habitual',
        'Escollir una via que no apareix a la fitxa del servei',
      ],
    ],
  ),
  '5.2.6': station(
    'Dues eines poden fer la mateixa tasca, però una depèn de connexió permanent i l’altra necessita instal·lació. Calcula el cost del període complet, amb formació i manteniment, i descarta primer les opcions que incompleixin un requisit imprescindible.',
    [
      'Una aula itinerant no té cobertura estable. L’eina local costa 120 € una sola vegada i 30 € de formació. L’eina web costa 8 € al mes i només funciona connectada. Compara un any.',
      'Una associació amb internet estable no pot instal·lar programes. Una aplicació web compatible costa 5 € per usuari i mes per a tres persones. La llicència instal·lable és de 100 € per a l’equip. Compara sis mesos.',
      'Un punt de suport exigeix exportar i migrar les dades sense dependència del proveïdor. La primera eina costa 40 € l’any sense exportació. La segona en costa 65 l’any i 20 de configuració inicial i exporta CSV. Compara dos anys.',
    ],
    [
      'Recomana l’opció viable',
      'El cost més baix no compensa la impossibilitat de treballar, instal·lar o recuperar les dades. Verifica el requisit determinant.',
      [
        'Aplicació local que permet treballar sense xarxa',
        'Eina web pel preu mensual encara que necessiti connexió',
        'Eina web i confiar que sempre hi haurà cobertura',
      ],
      [
        'Aplicació web sense instal·lació als equips',
        'Instal·lar la llicència de grup sense comprovar la restricció',
        'Descartar l’eina web perquè no s’instal·la al disc',
      ],
      [
        'Segona eina amb sortida de dades reutilitzable',
        'Primera eina perquè la quota anual és inferior',
        'Primera eina amb captures de pantalla com a única migració',
      ],
    ],
    [
      'Calcula el cost total comparable',
      'Usa el mateix horitzó temporal per a tots dos productes. Multiplica les quotes pel nombre de persones i períodes i suma els costos inicials una vegada.',
      [
        '150 € de l’opció viable davant dels 96 € de la dependent de xarxa',
        '120 € de l’aplicació local i 96 € de la web',
        '150 € de l’aplicació local i 8 € de la web',
      ],
      [
        '90 € de la web davant dels 100 € de la instal·lable',
        '30 € de la web i 100 € de la instal·lable',
        '90 € de la web i 300 € de la llicència d’equip',
      ],
      [
        '150 € amb exportació davant dels 80 € sense aquesta funció',
        '130 € amb exportació i 80 € sense',
        '170 € amb exportació i 80 € sense',
      ],
    ],
  ),
  '5.3.1': station(
    'En sentir «em costa el gestor», observa una tasca concreta i demana en quin punt es perd la persona. Defineix una acció final, ajuda-la a practicar amb un exemple i prepara una altra prova amb la mateixa dificultat. Prioritza per freqüència, impacte i risc.',
    [
      'Vuit de deu persones publiquen el resum sense comprovar els permisos. Una companya diu que confon la vista del personal amb la pública. Els errors poden exposar dades. Les altres mancances són de presentació visual.',
      'Cinc persones no saben restaurar una versió anterior i refan un informe sencer cada setmana. La resta demana un curs de plantilles, però ja actualitzen bé els documents.',
      'Una persona ha de cobrir el suport accessible cada dia. El nou sistema li impedeix trobar el control amb teclat. Les altres dotze persones volen millorar la velocitat d’escriptura, però poden fer totes les tasques.',
    ],
    [
      'Concreta la dificultat',
      'Canvia una etiqueta general per una observació sobre el pas, l’eina i la conseqüència. Demana que la persona mostri fins on arriba sense ajuda.',
      [
        '«Quina vista fas servir per comprovar què veuria algú extern?»',
        '«Quin tipus de lletra prefereixes?»',
        '«Quants resums publiques cada dia?»',
      ],
      [
        '«En quin moment deixes de trobar la versió que vols recuperar?»',
        '«Quina plantilla voldries canviar?»',
        '«Quants documents tens a la carpeta?»',
      ],
      [
        '«Quin és l’últim control al qual arribes amb el tabulador?»',
        '«Quantes paraules escrius per minut?»',
        '«Quin ratolí et resulta més còmode?»',
      ],
    ],
    [
      'Fixa el criteri per a la setmana vinent',
      'Avalua el mateix resultat amb una mostra diferent. Registra quins passos necessiten ajuda i si hi ha barreres del producte que requereixen suport.',
      [
        'Verificar permisos d’una segona fitxa abans de publicar-la',
        'Assistir a la sessió d’explicació dels permisos',
        'Repetir el nom dels rols de memòria',
      ],
      [
        'Recuperar una versió de prova amb un fragment conegut i obrir-la',
        'Identificar el botó de l’historial sense obrir cap versió',
        'Acabar un informe nou amb el mateix títol',
      ],
      [
        'Arribar al control i completar l’acció amb teclat en un segon formulari',
        'Completar la tasca amb el ratolí de la companya',
        'Reconèixer el control en una captura de pantalla',
      ],
    ],
    [
      'Prioritza l’acció de l’equip',
      'Un risc greu o una barrera que impedeix treballar pot tenir més prioritat que una petició popular. La formació no ha de substituir la correcció d’un defecte.',
      [
        'Començar per la comprovació de permisos i la vista pública',
        'Començar pel color de portada perquè és el canvi més ràpid',
        'Fer una sessió sobre els marges dels informes',
      ],
      [
        'Entrenar primer l’historial per reduir la repetició setmanal del treball',
        'Atendre només la petició majoritària de plantilles',
        'Ensenyar a refer més de pressa els informes perduts',
      ],
      [
        'Resoldre la barrera d’accés i acompanyar la professional abans del curs general',
        'Escollir el curs més votat abans de revisar la barrera',
        'Demanar a una altra persona que faci sempre aquest pas',
      ],
    ],
  ),
  '5.3.2': station(
    'En un butlletí intern apareix «la nova IA ja ho resol tot». En Pau ho converteix en una hipòtesi verificable. Compara una mostra resolta manualment i una d’automàtica, mira els errors importants i consulta la documentació i una avaluació independent abans de canviar la pauta.',
    [
      'El proveïdor promet resumir actes sense omissions. La prova independent troba que en notes llargues sovint es perden responsables i terminis. L’equip necessita una llista fiable d’acords.',
      'Una eina diu que tradueix etiquetes tècniques de forma coherent. El manual permet fixar un glossari i una comunitat ha documentat errors quan el mateix mot té dos sentits.',
      'Una novetat suggereix descripcions alternatives d’imatges. Les notes de versió parlen de fotos generals i una prova amb usuaris assenyala que s’inventa valors als gràfics. L’equip publica dades.',
    ],
    [
      'Dissenya un assaig crític',
      'Defineix abans de provar quina errada seria inacceptable. Inclou situacions difícils i un resultat de referència revisat per persones.',
      [
        'Actes breus i llargues de prova amb matriu d’acord, persona i data conegudes',
        'Resumir només actes curtes sense cap acord',
        'Comparar la longitud dels resums amb l’original sense revisar els terminis',
      ],
      [
        'Parells de frases ambigus amb glossari activat i desactivat',
        'Traduir paraules aïllades sense context',
        'Provar només termes que tenen un únic sentit',
      ],
      [
        'Barres i línies amb dades originals per contrastar cada número descrit',
        'Validar només fotografies de paisatges',
        'Mesurar si les descripcions són llargues sense consultar les dades',
      ],
    ],
    [
      'Decideix què incorpora la pauta',
      'Contrasta què diu que cobreix la font primària amb les limitacions observades de forma independent. Documenta el control que caldrà conservar.',
      [
        'Esborrany de resum amb revisió obligada de responsables i terminis a l’acta',
        'Publicar el resum directament si el text és breu',
        'Revisar només els noms dels projectes',
      ],
      [
        'Glossari del projecte i revisió contextual de termes ambigus',
        'Aplicar sempre la primera traducció del glossari',
        'Triar la traducció més freqüent ignorant el context',
      ],
      [
        'Restringir suggeriments a escenes revisades i descriure gràfics des de la taula original',
        'Acceptar totes les xifres si la frase és coherent',
        'Fer servir la descripció automàtica en lloc de consultar el gràfic',
      ],
    ],
  ),
  '5.4.1': station(
    'Quan una aula diu que no obre el document, prova una còpia de mostra al mateix equip i la mateixa mostra en un segon equip. Canviar una sola variable permet separar una fallada del fitxer, la màquina i el servei. Anota també com verificaràs que el contingut recuperat és complet.',
    [
      'El document X falla en dos equips, però el document Y s’obre a tots dos. El registre original de X descriu 12 pàgines amb un annex final. La còpia de dilluns compleix la fitxa.',
      'Qualsevol fitxer de prova falla en un únic ordinador. A la resta funciona. L’aplicació mostra un format incompatible amb aquella versió. Cal recuperar un full amb quatre pestanyes i total de control 860.',
      'Totes les màquines obren còpies locals però no la carpeta compartida de l’aula. El pla preveu un espai alternatiu autoritzat en lectura. L’arxiu de prova conté tres imatges i el peu «mostra blava».',
    ],
    [
      'Aïlla l’origen més probable',
      'Compara què es manté quan canvies el fitxer, l’equip o la ubicació. Una observació acota la hipòtesi i indica quina prova cal repetir.',
      [
        'La fallada segueix el document X',
        'La fallada queda limitada al primer equip',
        'Cap dels dos equips pot obrir documents',
      ],
      [
        'La fallada segueix l’aplicació d’un equip',
        'El problema és exclusiu del contingut del full',
        'Tots els equips són incompatibles amb el format',
      ],
      [
        'La fallada apareix al recurs compartit',
        'Totes les còpies locals estan malmeses',
        'El problema només afecta una estació',
      ],
    ],
    [
      'Coordina la decisió',
      'L’equip que coneix el component afectat ha de validar el canvi. Registra la comparació inicial, el responsable i la condició per tornar al servei.',
      [
        'Responsable documental recupera X en proves i consigna la versió',
        'Renovar tots dos equips abans de revisar el fitxer',
        'Substituir X per Y perquè s’obre correctament',
      ],
      [
        'Suport de l’equip comprova la compatibilitat amb el full de mostra',
        'Refer totes les dades sense revisar la versió',
        'Canviar els fitxers dels equips on ja funcionen',
      ],
      [
        'Coordinació activa la lectura alternativa i registra l’abast de la incidència',
        'Reinstal·lar els visors locals de totes les aules',
        'Esperar que torni el servei sense aplicar la consulta alternativa',
      ],
    ],
    [
      'Verifica el fitxer recuperat',
      'Obrir el fitxer no n’assegura la integritat. Comprova una característica de final de document o un resultat conegut independent.',
      [
        'Contrastar les dotze pàgines i el contingut de l’annex',
        'Verificar només el nom del document restaurat',
        'Obrir la primera pàgina sense arribar a l’annex',
      ],
      [
        'Comptar quatre pestanyes i recalcular el total de 860',
        'Comprovar només la primera de les quatre pestanyes',
        'Llegir el valor desat sense recalcular el total',
      ],
      [
        'Revisar les tres imatges i el peu específic de control',
        'Verificar només que hi ha tres noms de fitxer',
        'Llegir el peu sense obrir les imatges',
      ],
    ],
  ),
  '5.4.2': station(
    'Una resposta «a mi em funciona» no dona prou informació per actuar. Explica per a quin entorn ha funcionat la solució, una alternativa amb el seu cost i una comprovació final que permeti tancar el cas sense publicar dades privades.',
    [
      'Una aula no pot editar un tipus de document antic. La conversió manté el text però perd fórmules. El visor autoritzat conserva la lectura. L’equip necessita preservar l’original i només consultar-lo.',
      'Un formulari en mòbil es desborda. La vista simplificada permet tramitar sense perdre camps. Girar el dispositiu només funciona en alguns models. L’equip ha contrastat la vista simple en tres amplades.',
      'La connexió de l’aula talla una presentació. Descarregar abans el paquet local funciona amb enllaços interns. El vídeo en línia és més recent però requereix cobertura contínua. S’ha validat la còpia de la sessió actual.',
    ],
    [
      'Justifica les alternatives al fòrum',
      'Descriu el benefici i el límit de cada opció i escull la que resol la necessitat immediata. Explica què queda fora de la prova.',
      [
        'Visor per consultar sense alterar fórmules i conversió en còpia només si després cal editar',
        'Convertir l’original i acceptar que es perdin les fórmules',
        'Descartar el visor autoritzat perquè no permet editar',
      ],
      [
        'Vista simple verificada i rotació com a recurs provisional en models compatibles',
        'Donar la rotació com a solució universal',
        'Amagar els camps que sobresurten a la vista mòbil',
      ],
      [
        'Paquet local vigent per a la sessió i reproducció en línia si hi ha cobertura estable',
        'Recomanar sempre el vídeo en línia per ser el més nou',
        'Fer servir una versió antiga del paquet local sense revisar-la',
      ],
    ],
    [
      'Incorpora la solució al procediment',
      'Inclou el símptoma, el procediment, una comprovació i quan escalar el cas. Elimina dades personals de les captures o exemples.',
      [
        'Registrar format, visor i prova de lectura amb fórmules conservades',
        'Anotar només el nom del fitxer convertit',
        'Documentar una conversió sense comparar les fórmules',
      ],
      [
        'Descriure el canvi de vista i l’enviament de prova a les tres amplades',
        'Recomanar únicament que es giri el telèfon',
        'Provar la vista només en un ordinador de sobretaula',
      ],
      [
        'Afegir revisió de versió, descàrrega prèvia i assaig sense connexió',
        'Enllaçar el vídeo sense preveure talls',
        'Comprovar el paquet només mentre hi ha cobertura',
      ],
    ],
  ),
  '5.4.3': station(
    'Una pàgina triga sis segons amb vint usuaris i tres segons amb només dos. Això no demostra una millora. Mantén càrrega, dispositiu i memòria cau equivalents. Fes diverses passades, observa’n la mediana i deixa un avís per si torna a superar el valor pactat.',
    [
      'La portada conté una foto de 9 MB mostrada a 640 píxels. Amb 20 usuaris i memòria cau buida passa de 6, 8 i 7 segons a 3, 5 i 4. El pla marca avís quan se superen 5 segons dues vegades consecutives.',
      'El directori descarrega 6.000 fitxes per mostrar-ne 25. Amb 12 usuaris i memòria cau calenta passa de 9, 10 i 11 segons a 6, 7 i 8. El límit de servei és 6 segons i cal un avís per cada superació.',
      'L’aula carrega quatre vídeos abans de mostrar les instruccions. Amb 30 usuaris i el mateix perfil passa de 11, 12 i 13 segons a 3, 4 i 5. Cal avisar a partir de 5 segons inclosos en dues mesures d’un total de tres.',
    ],
    [
      'Localitza el recurs limitant',
      'Identifica la transferència que no serveix per a la primera tasca. Prova un canvi mesurable en lloc de modificar diverses capes de cop.',
      [
        'Dimensions i compressió de la imatge principal',
        'Amplada de la finestra com a mesura del pes de la foto',
        'Nombre de lletres del títol de portada',
      ],
      [
        'Nombre de fitxes consultades a l’inici',
        'Nombre de columnes que es veuen dins les 25 primeres fitxes',
        'Color dels encapçalaments de la taula',
      ],
      [
        'Precàrrega de reproduccions encara no sol·licitades',
        'Tipografia del text introductori',
        'Nombre de persones que acaben cada vídeo',
      ],
    ],
    [
      'Calcula les medianes comparables',
      'Ordena les tres lectures de cada sèrie, pren la central i calcula la diferència amb la mateixa càrrega. La millora no implica complir el llindar.',
      ['De 7 a 4 segons amb 20 usuaris', 'De 6 a 3 segons amb 20 usuaris', 'De 8 a 5 segons amb 20 usuaris'],
      ['De 10 a 7 segons amb 12 usuaris', 'De 9 a 6 segons amb 12 usuaris', 'D’11 a 8 segons amb 12 usuaris'],
      ['De 12 a 4 segons amb 30 usuaris', 'D’11 a 3 segons amb 30 usuaris', 'De 13 a 5 segons amb 30 usuaris'],
    ],
    [
      'Programa la vigilància',
      'Configura la finestra, el signe de comparació i el nombre d’incompliments. Desa hora, càrrega i durada perquè l’equip pugui verificar cada avís.',
      [
        'Mesura periòdica i avís després de dues lectures seguides > 5',
        'Avís amb una sola lectura igual o superior a 5',
        'Avís si dues lectures no consecutives superen 5',
      ],
      [
        'Mesura periòdica i avís per cada lectura > 6',
        'Avís cada vegada que el temps arriba a 6',
        'Avís només si la mitjana de tres lectures supera 6',
      ],
      [
        'Finestra de tres registres i avís si almenys dos són ≥ 5',
        'Avís si dues de tres superen estrictament els 5 segons',
        'Avís immediat amb una sola mesura de 5 segons',
      ],
    ],
    [
      'Comprova la millora funcional',
      'Mesura el temps fins a poder fer la tasca, no només els bytes reduïts. Assegura’t que la resta del contingut encara és accessible.',
      [
        'Servir la mida adequada i comprovar qualitat i temps amb la mateixa vista',
        'Reduir l’amplada visual però transferir els 9 MB originals',
        'Eliminar la foto i mesurar només el primer accés en calent',
      ],
      [
        'Paginar de 25 en 25 i verificar que es pot arribar a la darrera fitxa',
        'Descarregar les 6.000 fitxes i amagar-ne 5.975',
        'Lliurar només les 25 primeres sense opció d’avançar',
      ],
      [
        'Carregar cada vídeo en demanar-lo i provar també l’accés als subtítols',
        'Carregar tots els vídeos de fons abans del text',
        'Retirar els subtítols per reduir transferència',
      ],
    ],
  ),
  '5.4.4': station(
    'El suport no acaba quan desapareix l’error. La persona ha de poder repetir l’acció. Si s’ofereix ajuda remota, acorda què es compartirà i durant quant de temps, mantén l’opció d’aturar-la i comprova que queda desconnectada. Aquí tota l’assistència és simulada.',
    [
      'Una professora ja pot projectar des del portàtil. Vol aprendre a reconèixer quan s’ha seleccionat la sortida equivocada. Només autoritza compartir la finestra de configuració de pantalla.',
      'Una tècnica recupera l’accés a una plantilla que obria sempre en lectura. Ha de crear una còpia pròpia per editar. No autoritza cap visió remota i prefereix seguir instruccions per telèfon.',
      'Una alumna pot adjuntar un document després de reduir-ne la mida. Accepta compartir únicament el formulari de pràctica amb un fitxer fictici durant cinc minuts, amb control local.',
    ],
    [
      'Confirma la recuperació',
      'Deixa que la persona faci la tasca completa i indica una prova observable de l’èxit. El tancament ha de respondre al problema inicial.',
      [
        'La professora projecta una diapositiva de mostra i la identifica al segon monitor',
        'Tancar la incidència quan apareix la icona de projecció',
        'Mirar la diapositiva només al portàtil',
      ],
      [
        'La tècnica desa una còpia editable sense canviar la plantilla mestra',
        'Tornar a obrir el mestre en lectura i tancar el cas',
        'Modificar l’original compartit per demostrar que es pot editar',
      ],
      [
        'L’alumna adjunta l’exemple i comprova que consta a la llista del formulari',
        'Veure que el document existeix a la carpeta',
        'Comprovar la mida sense adjuntar-lo al formulari',
      ],
    ],
    [
      'Ensenya a detectar la recurrència',
      'Relaciona un símptoma visible amb una comprovació senzilla que la persona pugui repetir de forma autònoma.',
      [
        'Comparar el mode de projecció i la sortida seleccionada',
        'Comprovar només el nom del fitxer de diapositives',
        'Revisar exclusivament el nivell de bateria',
      ],
      [
        'Reconèixer l’indicador de lectura i revisar si s’ha obert el mestre',
        'Canviar el color de la plantilla quan no s’edita',
        'Distingir els fitxers només per la mida',
      ],
      [
        'Llegir el límit i comparar-lo amb la mida de l’adjunt',
        'Mirar només l’extensió del document',
        'Comparar la mida amb l’espai del disc local',
      ],
    ],
    [
      'Respecta els límits de l’assistència',
      'Qualsevol suport ha de respectar l’abast acceptat i la possibilitat d’interrompre’l. Confirma la fi de la compartició i evita veure informació aliena.',
      [
        'Només configuració de pantalla, aturar la compartició i confirmar la desconnexió',
        'Demanar tota la pantalla per agilitzar la comprovació',
        'Mantenir la finestra compartida després de la sessió',
      ],
      [
        'Guia verbal sense obrir cap sessió remota i comprovació feta per la tècnica',
        'Obrir una connexió de visualització mentre es parla per telèfon',
        'Exigir el control remot per continuar',
      ],
      [
        'Formulari fictici amb control de l’alumna i desconnexió com a màxim al minut cinc',
        'Demanar el control de l’ordinador per acabar abans',
        'Allargar la compartició fins a completar una tramesa real',
      ],
    ],
  ),
};
