import { station } from './station';

export const area3 = {
  '3.1.2': station(
    'L’Aina ha de publicar un informe en un formulari amb resum breu, adjunt i font de dades. Si comença pel disseny del PDF, pot oblidar el límit de caràcters o perdre la taula editable. Primer fa una llista de camps i prova d’exportar un exemple a la destinació real.',
    [
      'L’editor del butlletí demana 500 caràcters de resum, un PDF accessible i una taula CSV. Hi ha un paquet ofimàtic local amb estils i exportació etiquetada, sense cost addicional. El taller necessita repetir l’informe trimestralment.',
      'L’intranet demana pàgines HTML que tres persones puguin actualitzar per separat. El gestor inclòs al contracte té rols i historial. L’editor de maquetació de pagament només exporta imatges.',
      'L’equip prepara un dossier imprès en dues llengües. La impremta exigeix marques de tall i sagnat. El programa de maquetació disponible té plantilles reutilitzables però només dues llicències simultànies.',
    ],
    [
      'Dibuixa l’estructura del lliurament',
      'El canal de publicació determina quines peces cal conservar per separat i quins límits cal comprovar abans de redactar.',
      [
        'Extracte curt, document estructurat i annex de dades',
        'PDF com a imatge amb l’annex incrustat',
        'Resum de 500 paraules i taula només en format ofimàtic',
      ],
      [
        'Seccions web autònomes amb responsable i historial',
        'Pàgina única en imatge amb text sobreimprès',
        'Tres còpies locals del mateix fitxer sense historial',
      ],
      [
        'Pàgines mestres i dues versions per a impremta',
        'Una única imatge bilingüe ajustada als marges del paper',
        'Dues versions web sense zones de tall',
      ],
    ],
    [
      'Compara capacitats i cost',
      'Compta llicències, temps de conversió i funcionalitats imprescindibles. Una opció que no exporta el resultat requerit queda descartada.',
      [
        'Paquet local ja instal·lat, comprovant etiquetes i CSV',
        'Adquirir un editor que només exporta imatges',
        'Fer servir una impressora PDF sense comprovar les etiquetes',
      ],
      [
        'Gestor web contractat amb edició per rols',
        'Pagar per l’editor que exporta una imatge per pàgina',
        'Fer servir un únic compte compartit per als tres autors',
      ],
      [
        'Maquetador amb sagnat i torns per a les dues places',
        'Obrir el maquetador a tres equips simultàniament',
        'Escollir un processador de text que no admet sagnat',
      ],
    ],
    [
      'Defensa com reutilitzaràs la feina',
      'Conserva una font editable, la correspondència entre peces i una prova de reedició que l’equip pugui repetir.',
      [
        'Plantilla amb camps vinculats i proves d’exportació a cada trimestre',
        'Arxivar només el PDF final per editar-lo cada trimestre',
        'Duplicar l’informe amb enllaços fixos al primer trimestre',
      ],
      [
        'Blocs web reutilitzables amb període de revisió per autor',
        'Canviar els fitxers HTML de producció sense historial',
        'Generar una imatge de cada secció i tornar a escriure’n el contingut',
      ],
      [
        'Models de pàgina i textos enllaçats per llengua amb recursos d’impressió',
        'Guardar només el PDF imprès com a base de les dues edicions',
        'Incrustar les dues llengües al fons d’una mateixa imatge',
      ],
    ],
  ),
  '3.1.4': station(
    'Canviar els títols a mà deixa incoherències quan apareix una secció nova. Edita l’estil compartit i comprova’l sobre dues seccions. Si una taula no es renova, distingeix una còpia estàtica d’un vincle trencat abans d’intentar actualitzar els camps.',
    [
      'L’informe fa servir Títol 2 per a cada taller. Una IA diu que s’han fet 36 sessions i la taula verificada en suma 30. El full d’origen s’ha mogut a una carpeta compartida i l’informe encara en conserva la ruta antiga.',
      'Les notes de peu han de tenir cos 11 a tot el document. La IA confon 8 punts percentuals amb un 8 % relatiu. La taula està enllaçada però el rang fix acaba a la fila 12 i ara hi ha 19 files.',
      'Les llegendes de gràfic necessiten numeració uniforme. Un resum automàtic ha substituït dues dades sense mesura per zeros. El suposat vincle és en realitat una captura de pantalla.',
    ],
    [
      'Mostra la modificació comuna',
      'Identifica la funció semàntica que es repeteix. Canviar-ne l’estil a la plantilla permet conservar l’estructura quan afegeixes contingut.',
      [
        'Modificar Títol 2 i crear un apartat de prova',
        'Aplicar negreta al primer títol i copiar-ne el format a mà',
        'Modificar l’estil del cos de text per a tot el document',
      ],
      [
        'Ajustar l’estil del text de nota i inserir una nota nova',
        'Canviar la mida del número volat de les notes',
        'Seleccionar només les notes actuals i posar-les a 11',
      ],
      [
        'Configurar l’estil de llegenda amb numeració de camp',
        'Afegir el número manualment a la primera llegenda',
        'Numerar els paràgrafs de tot el document',
      ],
    ],
    [
      'Corregeix la síntesi contrastant la font',
      'Recalcula les magnituds amb la versió vigent. Distingir totals, variacions i valors absents evita conclusions inventades.',
      [
        'Substituir 36 per les 30 sessions verificades i citar el rang',
        'Mantenir 36 perquè és el recompte més recent del resum',
        'Fer la mitjana de 30 i 36 per conciliar les fonts',
      ],
      [
        'Escriure punts percentuals i donar els percentatges de partida',
        'Conservar «8 %» i ometre el percentatge de partida',
        'Multiplicar l’indicador de partida per 1,08 sense contrastar-lo',
      ],
      [
        'Restituir els dos valors absents i explicar-ne el tractament',
        'Donar per bones les dues mesures nul·les',
        'Substituir els buits per la mitjana sense anotar-ho',
      ],
    ],
    [
      'Escriu la prova d’actualització',
      'Deixa un canvi controlat del qual coneguis el resultat esperat. Executa la renovació i comprova el document exportat.',
      [
        'Reobrir des d’un altre equip i comprovar que troba el full compartit',
        'Comprovar que es veu la còpia desada abans del trasllat',
        'Obrir el full de càlcul sense obrir l’informe',
      ],
      [
        'Afegir una vintena fila fictícia i comprovar que entra al total',
        'Canviar el color de la fila 12 i tornar a obrir el full',
        'Verificar només la suma inicial de les dotze primeres files',
      ],
      [
        'Canviar una dada de l’original i verificar que ara també canvia a l’informe',
        'Comparar l’aspecte de la captura amb l’original sense canvis',
        'Comprovar que la fotografia es veu en imprimir',
      ],
    ],
    [
      'Repara el bloqueig',
      'El paràmetre a corregir depèn de l’estat del vincle. Canviar la freqüència de refresc no repara una font inexistent.',
      [
        'Reassignar la ruta del fitxer d’origen',
        'Refrescar les dades sense modificar la ruta antiga',
        'Incrustar la darrera còpia i eliminar el vincle',
      ],
      [
        'Convertir el rang en una taula que creixi amb les files',
        'Ampliar el límit fix a la fila 19 i considerar-lo permanent',
        'Incloure només les files noves en una segona còpia independent',
      ],
      [
        'Substituir la imatge per una taula vinculada amb capçaleres',
        'Enllaçar el fitxer d’imatge de la captura',
        'Afegir al peu un enllaç a la carpeta d’origen',
      ],
    ],
  ),
  '3.1.5': station(
    'Escriu una referència creuada a una figura i insereix-ne una altra abans. Actualitza tots els camps. Si canvia la numeració i la referència encara obre la figura correcta, la unió és dinàmica. Comprova també l’ordre que rep un lector de pantalla.',
    [
      'Una secció nova apareix com a text normal i l’índex salta de nivell 1 a nivell 3. Cal recuperar la navegació del document.',
      'Es mou una fotografia amb peu numerat. El text encara diu «figura 4» tot i que ara és la 3. La imatge explica la seqüència i necessita descripció.',
      'Una taula passa a una pàgina nova. El text diu «vegeu pàgina 8» i els encapçalaments no es repeteixen. Cal poder consultar-la en un PDF etiquetat.',
    ],
    [
      'Actualitza l’enllaç intern',
      'Tria com a destinació l’element estable, no el número visible. Força un canvi i actualitza els camps per comprovar el vincle.',
      [
        'Assignar Títol 2 a la secció i regenerar el sumari complet',
        'Escriure una entrada nova a mà dins de l’índex',
        'Actualitzar només els números de pàgina',
      ],
      [
        'Inserir referència al camp de numeració de la llegenda',
        'Substituir el 4 per un 3 escrit directament',
        'Vincular al número de pàgina en comptes del de figura',
      ],
      [
        'Referenciar la pàgina del marcador de taula i actualitzar-la',
        'Canviar el 8 a mà cada vegada que es mogui la taula',
        'Vincular el text a un número de pàgina fix',
      ],
    ],
    [
      'Comprova la lectura accessible',
      'Repassa la jerarquia, la relació entre descripció i imatge i l’associació de capçaleres. Torna-ho a comprovar a la sortida final.',
      [
        'Recórrer els nivells de l’esquema i activar cada entrada de l’índex',
        'Comprovar l’espaiat visual de l’índex imprès',
        'Llegir només el títol del document exportat',
      ],
      [
        'Situar imatge i peu en ordre lògic i revisar l’alternativa textual',
        'Marcar la fotografia com a decorativa',
        'Repetir el número de la figura com a única descripció',
      ],
      [
        'Marcar capçaleres reals, repetir-les i verificar l’ordre per cel·les',
        'Repetir la primera fila com a text visual sense etiqueta',
        'Substituir la taula per una imatge d’alta resolució',
      ],
    ],
  ),
  '3.2.1': station(
    'En reduir una coberta de 1.200 a 320 píxels, un títol que forma part de la fotografia es torna diminut. Separa el text de la imatge, assigna jerarquia amb estils i prova la lectura amb ampliació. Conserva els crèdits de la fotografia fins i tot si només n’has fet un retall.',
    [
      'La guia en mòbil porta un títol incrustat en una foto de Joana Mas que es pot retallar amb atribució. El text es talla en vertical i el botó queda fora de pantalla.',
      'La portada del quadern tècnic té tres il·lustracions del col·lectiu Tinta amb colors adaptables i crèdit obligatori. La jerarquia es basa només en vermell i verd. Cal provar-la sense color.',
      'El bàner de formació conté una icona creada per l’Aina i una adaptació de l’equip que n’ha canviat el traç. A una ampliació del 200 %, els dos blocs de text se superposen perquè tenen altura fixa.',
    ],
    [
      'Reorganitza la jerarquia',
      'Deixa el missatge principal en text real, respecta l’ordre visual i elimina la dependència d’una única pista gràfica.',
      [
        'Títol abans de la fotografia retallada i acció principal visible',
        'Reduir tota la portada com si fos una sola imatge',
        'Mantenir el títol dins la foto i fixar l’ample original',
      ],
      [
        'Numeració, mides i subtítols per separar els tres nivells',
        'Augmentar la saturació del vermell i del verd',
        'Diferenciar els passos només amb tons del mateix color',
      ],
      [
        'Una columna flexible amb alçades automàtiques i separació relativa',
        'Fixar els dos blocs a l’alçada que ocupen al 100 %',
        'Retallar les línies que excedeixin el contenidor',
      ],
    ],
    [
      'Conserva el crèdit',
      'Fes constar autoria, procedència, condicions i canvis de la peça concreta. Una modificació no esborra els drets de partida.',
      [
        'Foto de Joana Mas, font, condicions i indicació del retall',
        'Fer constar com a autora l’entitat que publica la guia',
        'Atribuir la foto només al cercador on s’ha trobat',
      ],
      [
        'Il·lustracions de Tinta, origen, permís i paleta modificada',
        'Indicar l’autoria només a l’arxiu intern',
        'Signar les il·lustracions només amb l’equip que n’ha canviat els colors',
      ],
      [
        'Icona de l’Aina, font, permís i adaptació del traç per l’equip',
        'Substituir el nom de l’autora pel de qui ha canviat el traç',
        'Atribuir a l’Aina també l’adaptació feta per l’equip',
      ],
    ],
    [
      'Transfereix el sistema visual',
      'Documenta una regla reproduïble en una plantilla amb un exemple que mostri també el cas que fallava.',
      [
        'Component de portada amb text separat i punt de retall configurable',
        'Imatge de portada fixa amb el títol dibuixat',
        'Plantilla amb l’acció principal a coordenades fixes',
      ],
      [
        'Estils de nivell amb número, forma i contrast a més del color',
        'Tres colors corporatius amb la mateixa forma i posició',
        'Llegenda que identifica els passos només pel color',
      ],
      [
        'Reixeta adaptable amb blocs que creixen amb el text',
        'Dues caixes amb altura en píxels i text amagat si no hi cap',
        'Imatge plana dels dos blocs ajustada a una columna',
      ],
    ],
    [
      'Compara dues versions',
      'Reprodueix la barrera inicial a les dues composicions amb la mateixa tasca. Registra si es comprèn el contingut i es pot actuar.',
      [
        'Localitzar l’acció de començar a 320 píxels en vertical',
        'Obrir el disseny només en horitzontal a 1.366 píxels',
        'Mesurar només el pes de la imatge de portada',
      ],
      [
        'Reconèixer l’ordre de les tres fases en escala de grisos',
        'Comparar els valors de saturació amb la pantalla en color',
        'Confirmar que els tons coincideixen amb la marca',
      ],
      [
        'Llegir tots dos blocs al 200 % sense text tapat',
        'Verificar el bàner al 100 % i 125 %',
        'Mesurar només l’amplada del primer bloc al 200 %',
      ],
    ],
  ),
  '3.2.3': station(
    'La pàgina «Recursos 3» no diu per què serveix. Agrupa la informació segons què vindrà a fer una persona, com reservar una màquina o descarregar un plànol. Prova que els filtres retornin una versió vigent i descarta etiquetes gairebé idèntiques.',
    [
      'El gestor tindrà una secció per reservar espais. Cal que una persona nova sàpiga com triar sala i trobar franges adaptades a mobilitat reduïda.',
      'Arriben 40 models modificables. Cal localitzar peces per màquina, material i versió, amb llicència visible abans de descarregar.',
      'Després de cada sessió es publiquen preguntes freqüents de suport. Cada entrada ha de ser fàcil de trobar a partir del símptoma i ha de remetre a la revisió vigent.',
    ],
    [
      'Ordena el recorregut',
      'Ordena les pàgines per la tasca de la persona usuària. Crea punts d’entrada diferents per reservar, reutilitzar i resoldre problemes.',
      [
        'Triar espai, comprovar condicions, reservar i verificar el rebut',
        'Confirmar la reserva abans de mostrar les condicions',
        'Enviar una sol·licitud de sala sense confirmació ni rebut',
      ],
      [
        'Explorar peces, revisar compatibilitat, consultar drets i obtenir el fitxer',
        'Baixar totes les peces abans de veure’n les condicions',
        'Triar per popularitat sense mostrar la màquina admesa',
      ],
      [
        'Detectar el símptoma, seguir comprovacions i demanar ajuda si persisteix',
        'Ordenar les respostes per data i ocultar els símptomes',
        'Obrir una incidència nova abans de veure les comprovacions',
      ],
    ],
    [
      'Dissenya les metadades',
      'Una llista controlada de camps millora la recuperació. Fes una cerca de prova i revisa tant els resultats absents com els sobrers.',
      [
        'Sala, franja, aforament i característiques d’accés',
        'Nom de la sala i fotografia sense horari',
        'Dia, franja i preu sense informació d’accés',
      ],
      [
        'Equip compatible, material, revisió, autoria i condicions d’ús',
        'Nom del dissenyador i mida del fitxer',
        'Màquina, nom del model i total de baixades',
      ],
      [
        'Paraules del problema, entorn, data de verificació i responsable',
        'Data original i nombre de visites',
        'Codi intern del departament i autor inicial',
      ],
    ],
  ),
  '3.2.4': station(
    'El web pot enllaçar un vídeo que l’aula virtual bloqueja. Abans del trasllat prepara una taula d’equivalències de recursos i permisos. Fes una importació petita, reprodueix-la sense so i recorre-la amb teclat en un compte d’alumne de prova.',
    [
      'L’aula virtual admet MP4 i subtítols VTT, però no incrustacions externes. La demostració pròpia explica un gest ràpid. El taller disposa de permís per copiar i adaptar el vídeo i els fotogrames amb crèdit.',
      'La destinació és un lector de guies fora de línia. Admet HTML i PNG locals, sense reproducció multimèdia. Una seqüència fotogràfica cedida només es pot reproduir íntegra, amb crèdit i sense retalls.',
      'El lloc nou admet animació vectorial amb controls i una descripció visible en HTML. L’antic clip enllaçat és d’un tercer sense permís de còpia. L’equip pot crear una demostració original amb gràfics propis.',
    ],
    [
      'Combina els canals',
      'El contingut essencial d’una maniobra ha de quedar disponible sense àudio. Reprodueix també els canvis visuals rellevants en text quan faci falta.',
      [
        'Vídeo propi subtitulat, transcripció i fotogrames comentats',
        'Vídeo sense subtítols amb música de fons',
        'Transcripció parlada sense imatges del gest',
      ],
      [
        'Seqüència íntegra d’imatges amb instruccions de text adjacents',
        'Vídeo de la seqüència amb instruccions orals',
        'Una sola fotografia retallada amb fletxes afegides',
      ],
      [
        'Gràfic original amb pausa, descripció del moviment i versió estàtica',
        'Còpia del clip antic amb una pausa programada',
        'Animació contínua sense controls ni text',
      ],
    ],
    [
      'Configura l’exportació',
      'Comprova el format i la capacitat del reproductor a la destinació. Un fitxer vàlid pot fallar en un entorn que no l’admet.',
      [
        'MP4 local amb la pista VTT associada',
        'Reproductor extern incrustat amb VTT',
        'MP4 sense pista de text ni fitxer associat',
      ],
      [
        'Directori HTML amb PNG i rutes relatives',
        'HTML amb fotografies servides des d’un web remot',
        'Reproductor de diapositives que requereix un connector',
      ],
      [
        'Vector compatible amb controls i descripció en HTML',
        'GIF en bucle amb la descripció dibuixada dins',
        'Vídeo de tercers incrustat sense alternativa',
      ],
    ],
    [
      'Revisa la integritat',
      'Prova el paquet en les mateixes condicions que tindrà l’alumnat. Comprova l’ordre de les peces, els peus i les referències després de migrar.',
      [
        'Obrir com a alumne, activar subtítols i seguir les marques temporals',
        'Revisar el vídeo mut al programa d’edició',
        'Comprovar que el VTT existeix sense provar la sincronització',
      ],
      [
        'Desconnectar la xarxa i seguir cada enllaç entre pàgines i peus de foto',
        'Comprovar els enllaços amb connexió i memòria cau',
        'Obrir només la primera imatge del directori',
      ],
      [
        'Recórrer controls, alternativa estàtica i text associat només amb teclat',
        'Provar el botó de pausa només amb ratolí',
        'Mirar la primera pantalla sense accionar cap control',
      ],
    ],
    [
      'Resol els drets',
      'Distingir reproducció, adaptació i enllaç evita traslladar permisos que no tens. Registra l’autorització i els crèdits de la versió final.',
      [
        'Documentar el permís d’adaptació i acreditar els fotogrames extrets',
        'Treure els crèdits dels fotogrames perquè són imatges fixes',
        'Atribuir les captures a l’eina d’edició',
      ],
      [
        'Conservar les fotos sense modificar i mantenir-ne el crèdit',
        'Retallar les vores mantenint l’autoria',
        'Reproduir només les fotografies més útils',
      ],
      [
        'Substituir el clip pel recurs original i documentar-ne l’autoria',
        'Convertir el vídeo aliè a vector i citar-ne el títol',
        'Desar una còpia del clip de tercers perquè és accessible al web',
      ],
    ],
    [
      'Posa a prova dues explicacions',
      'Escull una tasca observable i compara si els recursos complementaris ajuden a identificar el punt crític amb el canal disponible.',
      [
        'Comptar encerts en aturar el gest amb vídeo sol o amb fotograma anotat',
        'Comparar els minuts totals de reproducció',
        'Triar la versió amb més visualitzacions',
      ],
      [
        'Comparar l’ordre de muntatge amb text sol i amb la sèrie de fotos',
        'Comparar el pes dels dos directoris de fitxers',
        'Mesurar només quantes fotografies s’obren',
      ],
      [
        'Provar si la direcció del moviment s’entén amb la vista fixa i amb el control de pausa',
        'Comparar la resolució de les dues versions',
        'Recomptar les pauses sense saber què han entès',
      ],
    ],
  ),
  '3.3.2': station(
    'En un suport virtual, un taulell de 20 mm i un joc total de 0,6 mm necessiten una ranura de 20,6 mm. Si escales tot el model, també es mou el forat de fixació. Bloqueja’n la posició i parametritza només la ranura. Les cotes d’aquest simulador són fictícies.',
    [
      'La prestatgeria té 18 mm. Necessites 0,2 mm lliures a cada costat. El forat queda fix a 12 mm de la base. Un assistent suggereix eliminar una nervadura que el plànol marca com a obligatòria.',
      'L’encaix rep un perfil de 22 mm amb 0,5 mm de marge total. L’eix de fixació és invariable. Una IA proposa una cavitat interior en una zona marcada com a buidable, amb un mínim de paret de 3 mm.',
      'Un passador virtual de 5 mm requereix un joc radial de 0,15 mm. Cal mantenir la distància entre centres. La proposta automàtica redueix uniformement totes les cotes un 8 %.',
    ],
    [
      'Ajusta exclusivament la cota lliure',
      'Un marge per cara o radial s’aplica dues vegades al diàmetre o l’amplada. Si el marge ja és total, suma’l una vegada.',
      [
        'Ranura de 18,4 mm i posició del forat bloquejada',
        'Ranura de 18,2 mm i posició del forat fixa',
        'Ampliació proporcional incloent la cota de 12 mm',
      ],
      [
        'Ranura de 22,5 mm amb l’eix original',
        'Ranura de 23 mm afegint mig mil·límetre a cada costat',
        'Ranura de 21,5 mm i eix desplaçat',
      ],
      [
        'Diàmetre interior de 5,3 mm sense desplaçar els centres',
        'Forat de 5,15 mm i centres immòbils',
        'Diàmetre de 5,3 mm amb els centres escalats',
      ],
    ],
    [
      'Avalua l’estalvi proposat',
      'El consum de material només es compara entre solucions que respecten totes les restriccions del plànol. Mantén la prova dins del simulador.',
      [
        'Descartar la supressió de la nervadura exigida',
        'Acceptar l’eliminació si el visor mostra menys volum',
        'Substituir la nervadura per un canvi de color del model',
      ],
      [
        'Simular la cavitat i mesurar les parets abans de comparar volums',
        'Aprovar la cavitat basant-se només en el volum total',
        'Mantenir 3 mm de mitjana encara que hi hagi punts de 2 mm',
      ],
      [
        'Rebutjar l’escala global perquè modifica les distàncies fixes',
        'Reduir també la distància entre centres un 8 %',
        'Aprovar l’escala si el pes virtual disminueix',
      ],
    ],
  ),
  '3.3.3': station(
    'Selecciona la màquina virtual abans de laminar. Dos perfils amb el mateix nom de material poden tenir volums i resolucions diferents. Comprova l’orientació, els contorns de la primera capa i les dimensions de l’encaix al visor. Aquest exercici no substitueix la formació de taller.',
    [
      'Perfil virtual P amb base de 120 × 90 mm. La peça ocupa 85 × 110 mm. El visor carrega una base de 200 × 200 mm. Cal revisar l’historial de calibratge. La IA recomana encongir-ho tot per encabir-ho.',
      'Perfil virtual Q amb broquet de 0,6 mm i paret mínima admesa de dues línies. El visor mostra el perfil antic de 0,4 mm. El registre demana verificar el canvi de broquet. La IA proposa una paret de 0,8 mm perquè passi amb menys material.',
      'Perfil virtual R amb taller en mil·límetres i alçada màxima de 80 mm. La peça de 6 cm s’importa com a 6 mm i el visor conserva el perfil en polzades. El registre exigeix revisar l’eix vertical. La IA l’amplia fins als 80 mm.',
    ],
    [
      'Escull el perfil i la comprovació prèvia',
      'Contrasta el perfil amb la fitxa de la màquina virtual i el registre de manteniment. El nom del fitxer no acredita la configuració.',
      [
        'P de 120 × 90 i verificació del calibratge registrat',
        'Base de 200 × 200 i darrera captura del visor',
        'Perfil P amb els valors de calibratge d’un altre equip',
      ],
      [
        'Q de 0,6 i correspondència amb el canvi anotat',
        'Perfil antic de 0,4 amb el registre de Q',
        'Perfil Q de 0,6 sense contrastar el canvi',
      ],
      [
        'R de 80 d’alçada i registre de l’eix vertical',
        'Perfil en polzades amb una alçada límit de 80 unitats',
        'Perfil R comprovant només l’amplada de la base',
      ],
    ],
    [
      'Resol la discrepància',
      'Comprova si ha canviat l’àrea útil, l’amplada del traç o la interpretació de les unitats. Recalcula la vista després del canvi.',
      [
        'Substituir la base de 200 per la de 120 × 90',
        'Conservar la base de 200 i reduir el dibuix al 60 %',
        'Modificar només el nom del perfil al visor',
      ],
      [
        'Recalcular els traços amb el broquet virtual de 0,6',
        'Canviar l’etiqueta del broquet sense recalcular',
        'Duplicar les línies del perfil de 0,4 mm',
      ],
      [
        'Unificar les unitats del model i del visor a mil·límetres',
        'Mantenir les unitats de la importació i canviar el títol',
        'Canviar només el visor a polzades',
      ],
    ],
    [
      'Aplica la restricció del cas',
      'La solució ha de cabre al volum útil i preservar els paràmetres funcionals. Torna a mesurar el resultat virtual.',
      [
        'Girar 90° per ocupar 110 × 85 sense escalar',
        'Conservar 85 × 110 perquè l’àrea total és suficient',
        'Escalar fins a 85 × 90 alterant les proporcions',
      ],
      [
        'Reservar 1,2 mm com a mínim per a dues línies completes',
        'Exigir 0,8 mm prenent el broquet antic',
        'Demanar 0,6 mm per les dues línies juntes',
      ],
      [
        'Fixar l’alçada a 60 mm després de corregir la conversió',
        'Conservar els 6 mm de la importació',
        'Portar l’alçada a 80 mm perquè hi cap',
      ],
    ],
    [
      'Comprova la proposta de la IA',
      'Compara dimensions i encaix amb el plànol, sense donar per bona la previsualització més barata o més gran.',
      [
        'Contrastar el forat després de girar i rebutjar la reducció uniforme',
        'Reduir fins que la vista general sembli correcta',
        'Acceptar el canvi d’escala perquè el contorn hi cap',
      ],
      [
        'Descartar 0,8 perquè el perfil de dues línies exigeix més gruix',
        'Acceptar 0,8 mm perquè supera l’amplada d’una línia',
        'Aplicar 0,8 mm si es redueix l’altura de capa',
      ],
      [
        'Rebutjar que el màxim d’alçada es converteixi en la mida objectiu',
        'Ampliar fins a 80 mm i considerar arreglada la conversió',
        'Acceptar qualsevol mida inferior al límit del visor',
      ],
    ],
  ),
  '3.3.4': station(
    'Construeix una base paramètrica amb una ranura a una distància fixa de la vora. Fes una secció del volum i recorre les capes a banda i banda de la ranura. Un renderitzat sòlid pot amagar que un buit no travessa la peça.',
    [
      'Cal una placa virtual de 40 × 20 × 4 mm amb forat passant de 6 mm a 10 mm de la vora esquerra. En simular l’encaix el forat conserva la mida però apareix un fons de 0,5 mm.',
      'El suport en U té amplada exterior de 30 mm i parets laterals de 3 mm. El joc total previst és 1 mm per a una peça de 23 mm. El visor mostra una paret de 2 mm i l’altra de 4.',
      'El topall consta d’una base i d’un ressalt de 8 mm. El ressalt ha de començar a 12 mm de la vora. La prova d’encaix el situa a 13 mm sense cap error en l’alçada.',
    ],
    [
      'Construeix el volum',
      'Pensa quines parts s’afegeixen i quines es resten. A la vista per capes busca continuïtat en les unions i obertura en els buits.',
      [
        'Extrudir la placa i sostreure un cilindre que la travessi',
        'Afegir el cilindre a la cara superior',
        'Buidar el cercle fins a una profunditat de 3,5 mm',
      ],
      [
        'Buidar el centre del prisma i revisar la secció en U',
        'Treure una franja lateral oberta d’un extrem a l’altre',
        'Representar el buit central amb un canvi de material',
      ],
      [
        'Unir base i ressalt i inspeccionar la capa de transició',
        'Restar el ressalt de la base',
        'Deixar els dos volums separats per una capa buida',
      ],
    ],
    [
      'Verifica les cotes funcionals',
      'Les cotes de posició són tan importants com les de mida. Mesura des de la referència indicada al plànol.',
      [
        'Diàmetre 6, centre a 10 i pas complet pels 4 de gruix',
        'Radi 6, centre a 10 i gruix 4',
        'Diàmetre 6, fons de 0,5 i distància correcta',
      ],
      [
        'Buit de 24 i dues parets iguals de 3',
        'Buit de 24 i suma de parets 6 sense mesurar cada costat',
        'Buit de 25 i dues parets de 2,5',
      ],
      ['Altura 8 i inici del ressalt a 12', 'Altura 8 amb l’inici a 13', 'Altura 12 i inici del ressalt a 8'],
    ],
    [
      'Fes la segona versió',
      'Canvia una sola restricció i repeteix la prova que havia fallat. Conserva una còpia del primer resultat per comparar-la.',
      [
        'Allargar només l’operació de buidatge fins a l’altra cara',
        'Eixamplar el forat mig mil·límetre',
        'Aprimar tota la placa fins a 3,5 mm',
      ],
      [
        'Centrar el buit sense canviar-ne l’amplada',
        'Eixamplar el buit un mil·límetre cap a cada banda',
        'Reduir la paret de 4 i mantenir l’altra a 2',
      ],
      [
        'Desplaçar l’inici un mil·límetre cap a la vora',
        'Reduir l’altura del ressalt un mil·límetre',
        'Desplaçar l’inici un mil·límetre cap a l’interior',
      ],
    ],
  ),
  '3.3.5': station(
    'Un equip necessita una silueta plana i ja disposa d’un servei de tall compatible. Un contorn vectorial tancat pot ser suficient. Si el mateix encàrrec exigeix un conducte corbat intern, revisa el procés. Justifica la tècnica segons la geometria, el volum disponible i la prova de mostra.',
    [
      'Volen trenta rètols plans de cartró amb contorn tancat. El servei extern admet planxes senceres. A l’aula no hi ha espai per a una màquina de tall.',
      'Demanen una única peça amb una cavitat interior corba al simulador. La caixa límit de la peça és més petita que el volum útil d’una impressora virtual del centre.',
      'Demanen un panell més gran que el volum de qualsevol equip disponible. El disseny admet dividir-se per les juntes i l’espai de muntatge només s’allibera els caps de setmana.',
    ],
    [
      'Guia la primera prova',
      'Tria el procés que conserva els trets funcionals i prepara una mostra representativa abans de comprometre tot el lot.',
      [
        'Validar un contorn vectorial i enviar un rètol de mostra al servei de tall',
        'Enviar trenta imatges de trama sense revisar el contorn',
        'Demanar el lot complet sense fer cap mostra',
      ],
      [
        'Generar el sòlid, laminar-lo i resseguir la cavitat a les capes',
        'Comprovar només la caixa exterior del sòlid',
        'Exportar el contorn superior com a única secció',
      ],
      [
        'Separar mòduls amb juntes i provar l’encaix d’un parell',
        'Escalar el panell fins a cabre en un sol volum',
        'Produir tots els mòduls sense comprovar les juntes',
      ],
    ],
    [
      'Compara les alternatives',
      'Considera la superfície d’instal·lació, el volum útil i el lloc on es farà el muntatge. Evita recomanar equips físics sense verificar-ne les condicions.',
      [
        'Tall extern de planxes davant d’instal·lar un equip que no hi cap',
        'Comprar un equip per instal·lar a l’aula sense espai',
        'Imprimir trenta volums de plàstic en lloc del cartró previst',
      ],
      [
        'Fabricació additiva simulada davant de tall pla que no resol el conducte',
        'Retallar una sola planxa amb el perímetre exterior',
        'Triar un gravat superficial per reproduir la cavitat interna',
      ],
      [
        'Producció modular i muntatge programat davant d’una peça única fora de volum',
        'Encarregar el panell sencer a l’equip més gran del centre',
        'Dividir el panell i planificar el muntatge un dia feiner',
      ],
    ],
  ),
  '3.4.1': station(
    'Representa amb blocs la regla «per a cada petició vàlida, si queden places confirma i resta una plaça». En text, conserva l’ordre de la comprovació i de l’actualització. Prova la llista [A, buit, B] amb una plaça. Només A pot consumir-la.',
    [
      'Hi ha tres places, una petició per persona i una fila buida entre P i Q. Cal assignar per ordre d’arribada i ignorar la fila sense identificador.',
      'Només hi ha una plaça per entitat. Arriben E1, E1 i E2, amb quatre places disponibles. Cal evitar el doble descompte, encara que la segona petició tingui un comentari diferent.',
      'El torn s’ha tancat. Arriben R, un camp buit i S. Les peticions vàlides han de quedar en espera sense modificar l’ocupació.',
    ],
    [
      'Descompon el procés',
      'Escriu primer les condicions que poden descartar una entrada. Separa la validació del registre final i actualitza els comptadors una vegada.',
      [
        'Llegir codi, saltar buits, comprovar places, confirmar',
        'Descomptar una plaça abans de llegir cada codi',
        'Aturar el procés en trobar la primera fila buida',
      ],
      [
        'Llegir entitat, consultar el conjunt d’acceptades i afegir només les noves',
        'Comparar cada línia sencera, inclòs el comentari',
        'Restar una plaça per registre i eliminar duplicats al final',
      ],
      [
        'Filtrar buits, detectar el tancament i posar les vàlides a la cua',
        'Comprovar places, confirmar i després revisar si és obert',
        'Passar totes les entrades a espera, inclosos els buits',
      ],
    ],
    [
      'Tradueix el bloc decisiu a pseudocodi',
      'Una condició ha de mantenir la mateixa negació i el mateix abast que el bloc visual. Prova cada branca amb una fila petita.',
      [
        'Si codi vàlid i lliures > 0, confirma i resta 1',
        'Si hi ha files, confirma i resta 1',
        'Si falta el codi, atura el recorregut',
      ],
      [
        'Si entitat no és al conjunt i hi ha plaça, registra-la una vegada',
        'Si canvia el comentari, registra una entitat nova',
        'Si queden places, accepta encara que l’entitat ja hi sigui',
      ],
      [
        'Si codi vàlid i torn tancat, afegeix a espera i continua',
        'Si el torn està tancat, descarta totes les peticions',
        'Si el codi és vàlid, resta plaça i envia a la cua',
      ],
    ],
    [
      'Simula el resultat',
      'Recorre la seqüència i compara places inicials, acceptacions i saldo final. Un camp buit mai no es converteix en una reserva.',
      [
        'Dues confirmacions i una plaça lliure',
        'Tres confirmacions i cap plaça lliure',
        'Una confirmació i dues places lliures',
      ],
      [
        'Dues entitats confirmades i dues places lliures',
        'Tres confirmacions i una plaça lliure',
        'Una entitat confirmada i tres places lliures',
      ],
      [
        'Cap confirmació i dues persones a la cua',
        'Cap confirmació i tres entrades a la cua',
        'Dues confirmacions i cap entrada a la cua',
      ],
    ],
  ),
  '3.4.2': station(
    'En un comptador d’ocupació, entrar quan ocupació ≤ límit admet una persona de més. Empra ocupació < límit abans de sumar i prova les dues vores. Si el que comptaves era places lliures, el signe de la comparació seria diferent.',
    [
      'La sala Oest admet 12 persones. Amb 12 dins encara s’accepta una entrada perquè la condició és ocupació ≤ 12. La nova sala Nord admet 9.',
      'El comptador representa places lliures. Amb 0 encara es confirma una reserva perquè s’admet lliures ≥ 0. La segona sala té 6 places i 4 ja ocupades.',
      'Les peticions són de grup. Amb 7 persones dins i aforament 8, un grup de 2 entra perquè només es comprova si ocupació < límit. La nova sala admet 10 i ja hi ha 8 persones.',
    ],
    [
      'Repara la condició',
      'Escriu explícitament què representa la variable i si la comprovació és anterior o posterior a l’entrada. La mida d’un grup també consumeix capacitat.',
      [
        'ocupació < límit per a entrada individual',
        'ocupació ≤ límit per a entrada individual',
        'ocupació + 1 < límit',
      ],
      [
        'lliures > 0 abans de restar una plaça',
        'lliures ≥ 0 abans de restar una plaça',
        'lliures > 1 per a qualsevol entrada',
      ],
      [
        'ocupació + mida del grup ≤ límit',
        'ocupació < límit sense llegir la mida',
        'ocupació + mida del grup < límit',
      ],
    ],
    [
      'Adapta la inicialització',
      'No reutilitzis una xifra de la sala antiga. Llegeix la configuració vigent i diferencia aforament, ocupació i saldo.',
      [
        'Carregar límit 9 i llegir l’ocupació de Nord',
        'Mantenir 12 fins a omplir la sala Nord',
        'Carregar 9 com a ocupació inicial i com a límit',
      ],
      [
        'Iniciar lliures a 6 − 4, és a dir, 2',
        'Començar amb sis places lliures',
        'Carregar les quatre ocupades com a saldo lliure',
      ],
      [
        'Iniciar límit 10, ocupació 8 i llegir la mida de cada grup',
        'Carregar 10 de límit i assumir grups d’una persona',
        'Iniciar l’ocupació a zero perquè canvia la sala',
      ],
    ],
    [
      'Explica la prova de frontera',
      'Prova una entrada que omple exactament la sala i una de posterior que l’excediria. Conserva els dos resultats a l’acta de prova.',
      [
        'Amb 8 se n’admet una i amb 9 es rebutja la següent',
        'Amb 9 encara n’entra una i es tanca amb 10',
        'Amb 8 ja es rebutja qualsevol entrada',
      ],
      [
        'Amb 1 es confirma i amb 0 no es pot tornar a restar',
        'Amb 0 es confirma la reserva i s’atura a −1',
        'Amb 1 es bloqueja l’última plaça',
      ],
      [
        'Amb 8 un grup de 2 hi cap i un de 3 ha d’esperar',
        'Amb 8 es rebutgen tant els grups de 2 com els de 3',
        'Amb 8 s’accepta un grup de 3 perquè queden places',
      ],
    ],
  ),
  '3.4.3': station(
    'Un comptador virtual rep entrades i sortides. L’indicador de sala plena s’ha d’encendre quan l’ocupació és igual o superior a l’aforament. És una regla diferent de la que autoritza una entrada. Una lectura impossible s’ha de contrastar abans de canviar l’estat.',
    [
      'El sensor envia el total de persones. El límit és 15. Una lectura de −2 interromp la sèrie. Un assistent recomana avisar només per sobre de 15.',
      'La font envia places lliures. La sala té 20 places. Apareix un saldo de 23 places. La IA proposa usar el llindar fix de cinc lliures per indicar sala plena.',
      'Un dispositiu emet +1 per entrada i −1 per sortida, amb un número de seqüència. El límit és 8. El mateix paquet +1 arriba dues vegades. La IA recomana sumar sempre tots els paquets.',
    ],
    [
      'Vincula la dada al senyal de ple',
      'Identifica la unitat del sensor abans d’escriure la regla. Una mesura directa, un saldo i un increment requereixen operacions diferents.',
      [
        'Activar amb total ≥ 15',
        'Activar només quan el total és superior a 15',
        'Sumar cada lectura de total a l’anterior',
      ],
      [
        'Activar quan el saldo vàlid arriba a 0',
        'Activar quan el saldo baixa a 5',
        'Activar quan el saldo arriba a 20',
      ],
      [
        'Acumular esdeveniments únics i activar a partir de 8',
        'Sumar cada paquet rebut fins i tot si es repeteix',
        'Interpretar cada +1 com si fos el total de la sala',
      ],
    ],
    [
      'Construeix una sèrie límit',
      'Prova per sota, al límit i per sobre. Si un valor és invàlid, conserva el darrer estat fiable i demana comprovació.',
      ['Totals 14, 15 i 16', 'Totals 12, 13 i 14', 'Totals 14, 16 i 18 sense provar la igualtat'],
      [
        'Saldos 1, 0 i −1 amb l’últim marcat com a incidència',
        'Saldos 6, 5 i 4',
        'Saldos 1, 0 i −1, tots considerats vàlids',
      ],
      [
        'Partir de 7 i simular dues entrades diferents fins a 9',
        'Partir de 7 i enviar dues vegades el mateix paquet com si fossin dues entrades',
        'Partir de 5 i provar només dues sortides',
      ],
    ],
    [
      'Tracta la incoherència',
      'Un valor físicament impossible i un missatge duplicat demanen respostes diferents. No corregeixis la sèrie sense conservar la incidència.',
      [
        'Aïllar el total negatiu i contrastar l’últim recompte',
        'Convertir −2 en dues persones presents',
        'Reiniciar el total a zero sense registrar el salt',
      ],
      [
        'Rebutjar un saldo superior a la capacitat i revisar la configuració',
        'Acceptar 23 com a nova capacitat',
        'Substituir el 23 per 20 sense documentar la discrepància',
      ],
      [
        'Comptar la seqüència repetida una vegada i registrar la repetició',
        'Descartar per sempre qualsevol increment +1 posterior',
        'Sumar totes dues còpies perquè provenen del mateix dispositiu',
      ],
    ],
    [
      'Refuta o confirma la proposta',
      'Busca una entrada que faria prendre una decisió errònia i repeteix-la després de modificar el límit o el flux.',
      [
        'Mostrar que el signe estricte falla amb 15 i assajar després el límit 12',
        'Provar només les lectures 14 i 16',
        'Validar el llindar estricte només amb aforament superat',
      ],
      [
        'Comprovar que cinc lliures no vol dir ple ni amb capacitat 20 ni amb 10',
        'Aprovar l’avís de ple si queden cinc places',
        'Interpretar cinc places lliures com un 5 % en totes les sales',
      ],
      [
        'Comparar un paquet duplicat i un de nou amb el mateix increment',
        'Comparar dos dispositius sense provocar cap repetició',
        'Sumar dos paquets amb el mateix número per mantenir el total rebut',
      ],
    ],
  ),
  '3.4.4': station(
    'Per distribuir torns pot bastar una regla transparent amb l’hora d’arribada. Si es proposa una predicció, compara les entrades necessàries, l’error per grup i la possibilitat que algú pugui corregir el resultat. No demanis dades personals simplement perquè una eina les admet.',
    [
      'Un predictor d’afluència pot usar totals per hora o trajectes individuals. El servei només vol dimensionar personal i falten comptatges presencials de dues seus.',
      'Un assistent de reserva pot tractar ordres de veu o opcions textuals. Part de l’alumnat té dificultat de parla i el proveïdor de veu conserva gravacions.',
      'Un sistema recomana horaris segons reserves anteriors o preferències expressades ara. Les persones noves no tenen historial i una recomanació anterior va descartar el torn nocturn.',
    ],
    [
      'Compara dades d’entrada',
      'Determina quina informació millora realment el resultat i quant temps es conservarà. Evita recollir identificadors quan l’objectiu és col·lectiu.',
      [
        'Previsió amb totals horaris en lloc de trajectes personals',
        'Seguir cada trajecte personal encara que bastin totals',
        'Recollir els itineraris amb noms per assignar els torns del personal',
      ],
      [
        'Reserva amb controls de text davant del servei que desa veu',
        'Fer obligatòria la veu per reduir el nombre de clics',
        'Enregistrar les ordres i oferir després la transcripció',
      ],
      [
        'Preferències actuals declarades davant de perfils basats en historial',
        'Repetir sempre les franges reservades prèviament',
        'Prendre el torn més popular com a preferència individual',
      ],
    ],
    [
      'Preveu l’exclusió i la revisió',
      'Busca qui no apareix en les dades o no pot fer servir la interfície. Oferir una revisió efectiva requereix una via d’accés i una persona responsable.',
      [
        'Incloure les seus sense sensor i revisar la previsió amb cada responsable',
        'Excloure les seus sense sensor de totes les previsions',
        'Comptar l’absència de mesures com a demanda zero',
      ],
      [
        'Permetre una via escrita accessible i reservar amb assistència si falla',
        'Fer una segona prova que també exigeix parlar',
        'Oferir només ajuda per telèfon després de fallar l’ordre de veu',
      ],
      [
        'Mostrar totes les franges a persones noves i permetre corregir la recomanació',
        'Amagar el torn nocturn si no té reserves prèvies',
        'Exigir historial abans de mostrar cap franja',
      ],
    ],
  ),
  '3.4.5': station(
    'Una persona en pràctiques veu «si x < 8, y=y+1». Canvieu x i y per noms que descriguin el que compten i substituïu el 8 per un paràmetre. Abans d’acceptar una reescriptura automàtica, executeu les mateixes proves amb l’original i amb el canvi.',
    [
      'L’exemple anomena n tant el nombre de persones com el de peticions. L’IA ha suposat que totes les peticions són individuals. Una família de tres ha d’ocupar tres places.',
      'Hi ha el valor 16 en quatre punts de la regla. La sala ha canviat a 12 places i la IA només n’ha substituït una aparició. Cal mostrar el mateix límit al formulari i al comptador.',
      'Una funció comprova l’identificador, envia un rebut i resta una plaça. Si falta el codi, l’assistent proposa enviar igualment el rebut. Cal impedir efectes abans de validar.',
    ],
    [
      'Millora la llegibilitat i justifica-ho',
      'Els noms, les constants i la separació de funcions fan visibles diferents errors. Demana que una altra persona pugui predir el resultat d’una prova.',
      [
        'Separar midaGrup i nombrePeticions i simular una reserva familiar',
        'Canviar n per total en tots dos usos',
        'Mantenir una plaça per petició i afegir un comentari sobre famílies',
      ],
      [
        'Crear un paràmetre únic de capacitat i revisar totes les vistes',
        'Reemplaçar només la primera aparició de 16',
        'Duplicar un valor de 12 a cada vista sense origen comú',
      ],
      [
        'Separar validar de confirmar i provar una entrada buida',
        'Deixar l’enviament primer i validar al final',
        'Restar la plaça i avisar del codi incorrecte després',
      ],
    ],
    [
      'Refina l’encàrrec a la IA',
      'Descriu l’entrada, la restricció i un contraexemple. Comprova el que retorna en un entorn simulat amb casos correctes i incorrectes.',
      [
        '«Cada petició té mida. Amb 2 lliures, rebutja un grup de 3». Provar també mida 2',
        '«Compta una família com una petició». Provar només una persona',
        '«Accepta mentre hi hagi places». Provar sempre grups d’una persona',
      ],
      [
        '«Llegeix el límit de la sala a tots els punts». Provar 12 i 16 sense editar el codi',
        '«Canvia el títol a 12». Revisar la captura inicial',
        '«Substitueix el primer 16». Comprovar només el formulari',
      ],
      [
        '«No enviïs cap rebut abans de validar». Provar un codi buit i un de vàlid',
        '«Envia primer el rebut». Provar que arriba amb el camp buit',
        '«Valida si queda temps». Provar només reserves completes',
      ],
    ],
  ),
};
