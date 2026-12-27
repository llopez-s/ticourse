import { type Activity, single, multi, match, gaps, order } from '../../lib/actic/assessment';

export interface Challenge {
  brief: string;
  materials: string[];
  build: Activity[];
  twist: string;
  adjust: Activity[];
  argue: Activity[];
  model: string;
  checks: string[];
}
export const PHASES = ['Encàrrec', 'Solució', 'Canvi de condicions', 'Justificació', 'Revisió'];
export const TIMES = [10, 55, 25, 15, 15];
export const CHALLENGES: Record<string, Challenge> = {
  ac1: {
    brief:
      'La biblioteca disposa de pressupost per ampliar només una franja. Cal prioritzar el percentatge de places realment ocupades durant quatre setmanes i no identificar cap lector.',
    materials: [
      'Matí · 80 places, 64 entrades registrades i 5 persones en espera.',
      'Tarda · 60 places, 54 entrades registrades i 12 persones en espera.',
      'El catàleg té una fila per sessió i el registre de la porta una per visita. Les inscripcions també tenen un codi de sessió.',
    ],
    build: [
      match(
        'group',
        '1.1.3',
        'Decideix quin paper tindrà cada font al tauler.',
        'Les places defineixen el denominador i les presències comprovades, el numerador. Les opinions i l’espera només contextualitzen.',
        ['Capacitat', 'Presència', 'Context'],
        ['Aforament de cada torn', 0],
        ['Entrades validades a la porta', 1],
        ['Llista d’espera', 2],
        ['Comentaris de l’equip', 2],
      ),
      order(
        '1.2.5',
        'Construeix una sèrie sense multiplicar l’aforament per cada assistent.',
        'Agrupa les visites per sessió abans de reunir-les amb l’aforament de la sessió. Suma places i assistents per franja abans de dividir.',
        [
          'Validar claus i separar visites repetides',
          'Comptar visites vàlides de cada sessió',
          'Enllaçar el recompte de cada sessió amb el seu aforament',
          'Sumar les dues columnes per franja',
          'Dividir els totals comparables',
        ],
      ),
      gaps(
        '1.3.3',
        'Prepara el primer tauler amb les dades rebudes.',
        '64 de 80 equival a un 80 % i 54 de 60 a un 90 %. El resultat inicial afavoreix la tarda.',
        ['Matí', '80 %', '64 %', '75 %'],
        ['Tarda', '90 %', '54 %', '85 %'],
        ['Primera prioritat', 'Tarda', 'Matí', 'Empat'],
      ),
    ],
    twist:
      'La Laia comprova que 12 registres de tarda només són preinscripcions. Les 42 visites restants sí que consten al registre de porta. El matí no canvia.',
    adjust: [
      single(
        '1.3.2',
        'Com actualitzes la regla automàtica?',
        'L’estat d’assistència i l’evidència d’entrada separen intenció i presència. El codi d’inscripció sol no serveix.',
        'Exigir presència acreditada i separar les 12 preinscripcions',
        'Restar les 12 de l’aforament de tarda',
        'Comptar qualsevol sol·licitud amb data',
      ),
      gaps(
        '1.3.7',
        'Recalcula i actualitza la proposta mantenint el criteri aprovat.',
        '42 dividit entre 60 és un 70 %. El matí conserva el 80 % i passa al davant.',
        ['Nova ocupació de tarda', '70 %', '80 %', '87,5 %'],
        ['Prioritat corregida', 'Matí', 'Tarda', 'Mateixa ocupació'],
      ),
    ],
    argue: [
      multi(
        '1.3.7',
        'Quines proves lliures a l’equip perquè pugui defensar la decisió i repetir-la?',
        'Cal separar l’espera de l’ocupació i documentar la revisió amb dades agregades.',
        [
          'Criteri d’exclusió i recomptes abans i després',
          'Consulta desada amb període, claus i comprovació de porta',
          'Percentatges amb el seu nombre de places',
        ],
        ['Noms de les persones amb preinscripció', 'Unificació de la cua i l’entrada en una sola xifra'],
      ),
    ],
    model:
      'Proposta per al matí. L’ocupació comprovada és del 80 % davant del 70 % de la tarda. La cua de tarda mereix una anàlisi pròpia. La consulta conserva les exclusions i no depèn de cap nom personal.',
    checks: [
      'Puc reproduir els dos percentatges.',
      'He distingit demanda i presència.',
      'Puc explicar per què la prioritat ha canviat.',
    ],
  },
  ac2: {
    brief:
      'En Nil ha de tancar una consulta sobre una plaça. L’equip necessita deliberació pública, una votació per persona i alternatives assistides amb les mateixes condicions.',
    materials: [
      'Barri Mar · 180 invitacions. Barri Font · 120. Barri Turó · 100.',
      'Els comentaris es poden editar amb historial. Les paperetes vàlides es compten una sola vegada, sigui quin sigui el canal.',
      'La convocatòria permet ampliar una setmana el termini per a tothom si es detecta una barrera.',
    ],
    build: [
      match(
        'relation',
        '2.1.2',
        'Assigna cada tasca al canal adequat.',
        'La conversa, la custòdia del vot i el suport assistit compleixen funcions diferents.',
        ['Fòrum públic moderat', 'Urna amb control de participació', 'Punt d’ajuda'],
        ['Contrastar propostes', 0],
        ['Registrar la tria', 1],
        ['Resoldre un problema d’accés', 2],
        ['Argumentar una alternativa', 0],
      ),
      match(
        'group',
        '2.2.3',
        'Dona a cada persona el rol just. Només la comissió verifica el recompte.',
        'La separació dels rols evita que moderar continguts doni accés a les decisions individuals.',
        ['Facilitació', 'Comissió', 'Participant'],
        ['Aplicar les normes al fil', 0],
        ['Comprovar els totals', 1],
        ['Presentar una observació pròpia', 2],
        ['Fer pública l’acta validada', 1],
      ),
      single(
        '2.3.3',
        'Quina prova d’accés ha de superar la via assistida?',
        'L’ajuda canvia la manera d’entrar i manté el mateix control de participació.',
        'Poder triar en privat i impedir un segon vot pel web',
        'Permetre un segon vot si la primera entrada ha estat presencial',
        'Fer servir un cens diferent per a cada via',
      ),
    ],
    twist:
      'Arriben 90 respostes de Mar, 60 de Font i només 5 del Turó. El formulari no avança amb teclat al quiosc d’aquest barri. Encara hi ha temps d’activar la pròrroga.',
    adjust: [
      gaps(
        '2.3.1',
        'Mesura la cobertura i corregeix la barrera.',
        'Han respost el 50 %, el 50 % i el 5 %. Corregir el control, provar-lo i donar temps en igualtat de condicions permet reobrir la participació.',
        ['Taxa del Turó', '5 %', '12,5 %', '50 %'],
        [
          'Mesura',
          'Reparar el pas, provar-lo i prorrogar per a tothom',
          'Repetir vint vegades els cinc vots',
          'Tancar amb la primera mostra',
        ],
      ),
      multi(
        '2.1.7',
        'Coordina l’avís de continuïtat en tots els canals.',
        'L’adreça de referència, la correcció del termini i la difusió de proximitat han de ser coherents.',
        [
          'Actualitzar la data al registre de la consulta',
          'Avisar els tres barris i reforçar el punt d’ajuda del Turó',
        ],
        ['Notificar-ho exclusivament a les persones que ja han votat', 'Mantenir les dues dates a la portada'],
      ),
    ],
    argue: [
      single(
        '2.3.5',
        'Què diràs a l’acta provisional?',
        'Cal descriure qui ha participat i les barreres. Una consulta oberta amb resposta desigual no acredita representativitat de tota la població.',
        '155 respostes amb cobertura desigual. Revisarem les taxes després de la correcció.',
        'El 38,75 % de participació reprodueix l’opinió exacta dels 400 convidats.',
        'El Turó no té interès en la plaça perquè ha votat poc.',
      ),
    ],
    model:
      'Recuperem la navegació del quiosc, comprovem que cada persona només pot votar una vegada i anunciem el nou termini pels tres canals. L’informe diferencia les taxes per barri i registra la incidència com a limitació.',
    checks: [
      'He provat una aportació assistida.',
      'He verificat les tres taxes amb els seus denominadors.',
      'He separat la participació de la representativitat.',
    ],
  },
  ac3: {
    brief:
      'L’Aina vol publicar una guia i reservar torns per fabricar un suport virtual. El model ha de mantenir la fixació a 15 mm. No es manipula cap màquina real.',
    materials: [
      'Prestatge de 24 mm i 0,25 mm de joc per costat. La resta de cotes són fixes.',
      'El gestor permet vídeo amb subtítols, instruccions en HTML i imatges pròpies. Cal poder completar el procés sense àudio.',
      'Taller de quatre places amb tres reserves confirmades. El programa ha de rebutjar duplicats abans de comptar.',
    ],
    build: [
      gaps(
        '3.3.2',
        'Ajusta el plànol simulat.',
        'El joc és de 0,5 mm en total. L’eix de fixació no s’escala.',
        ['Amplada de la ranura', '24,5 mm', '24,25 mm', '23,5 mm'],
        ['Fixació', '15 mm', '15,5 mm', '14,5 mm'],
      ),
      order(
        '3.4.1',
        'Programa l’alta d’una petició individual. El protocol filtra primer els camps buits i després els duplicats.',
        'La capacitat s’avalua en decidir l’alta. El rebut només arriba després d’haver deixat constància del resultat.',
        [
          'Validar els camps imprescindibles',
          'Detectar una reserva existent',
          'Consultar si queden places',
          'Registrar confirmació o espera segons la decisió',
          'Mostrar el rebut de l’estat registrat',
        ],
      ),
      multi(
        '3.2.4',
        'Prepara l’explicació de la maniobra.',
        'Inclou els passos visibles i allò que diu la locució. Revisa el resultat al gestor de destinació.',
        ['Guia HTML amb diagrames descrits', 'Subtítols revisats i prova de reproducció en silenci'],
        ['Pista d’àudio com a única indicació de la cota', 'Cotes disponibles només en passar el ratolí'],
      ),
    ],
    twist:
      'La peça de prova només deixa 24,1 mm de buit real quan el model en preveu 24,5. El simulador manté un desviament constant de −0,4 mm. Una altra persona acaba de confirmar la quarta plaça.',
    adjust: [
      single(
        '3.3.4',
        'Quina cota introdueixes per simular la compensació abans de tornar a provar?',
        'Si el buit resultant és sempre 0,4 mm inferior, una ranura modelada de 24,9 hauria de donar 24,5. Cal comprovar-ho al simulador.',
        '24,9 mm sense tocar la fixació',
        '24,1 mm i reducció de tota la peça',
        '25,3 mm perquè cal sumar dos cops la desviació',
      ),
      single(
        '3.4.2',
        'Arriba una petició nova. Com tractes el canvi de disponibilitat?',
        'Torna a llegir l’ocupació immediatament abans de confirmar i registra l’estat en una sola operació.',
        'Amb quatre de quatre, registrar una única entrada en espera',
        'Confirmar amb les tres places ocupades que mostrava la pantalla inicial',
        'Autoritzar una cinquena reserva i actualitzar el límit després',
      ),
    ],
    argue: [
      multi(
        '3.1.5',
        'Selecciona les evidències per aprovar la guia revisada.',
        'La guia ha de reflectir la versió comprovada, conservar els enllaços accessibles i documentar la prova d’aforament.',
        [
          'Referència dinàmica a la nova figura i alternativa de text comprovada',
          'Plànol amb cota compensada i mesura resultant diferenciades',
          'Prova d’entrada en espera amb quatre places ocupades',
        ],
        ['Afirmació que la peça s’ha fabricat físicament', 'Captura de la primera maqueta sense resultats'],
      ),
    ],
    model:
      'El model es modifica només a la ranura fins als 24,9 mm. Es comproven 24,5 mm de buit al simulador i la fixació a 15 mm. La cinquena persona queda en espera. L’índex, la figura i la versió sense so corresponen al mateix disseny.',
    checks: [
      'Sé separar model i resultat simulat.',
      'No he superat l’aforament.',
      'La guia es pot seguir amb el so desactivat.',
    ],
  },
  ac4: {
    brief:
      'La Samira ha de publicar una campanya sobre serveis d’acompanyament. La fitxa interna exigeix només dades agregades de cinc persones o més, crèdits comprovats, opció de rectificar i una comunicació setmanal no urgent.',
    materials: [
      'Dues seus, 18 i 12 respostes respectivament. Una categoria específica només conté una resposta.',
      'El text és propi i està aprovat. La il·lustració de Mar Riu es pot adaptar amb reconeixement. Les peces de tercers necessiten la seva fitxa.',
      'Un grup revisa al matí i el segon treballa a la tarda. Les notícies ordinàries es poden programar.',
    ],
    build: [
      single(
        '4.2.4',
        'Quin resum prepares si no es poden deduir respostes individuals?',
        'Els totals per seu són suficients. Una categoria única o el seu complement revelaria més del que admet la fitxa.',
        'Totals 18 i 12 sense publicar la categoria única ni el seu complement',
        'Totes les categories amb els noms tapats',
        'Totals i totes les categories tret de la petita, perquè es pugui deduir per diferència',
      ),
      multi(
        '4.5.2',
        'Tria els elements del peu de la il·lustració adaptada.',
        'Cal que autoria, font, condicions i canvis de la il·lustració siguin identificables.',
        ['Mar Riu i referència de l’original', 'Permís o llicència i modificacions fetes'],
        ['L’entitat com a única autora del dibuix', 'Únicament el nom del cercador'],
      ),
      single(
        '4.3.6',
        'Com gestiones els avisos ordinaris dels equips?',
        'Una revisió programada dins de cada torn disminueix interrupcions i manté la mateixa versió per a tothom.',
        'Resum setmanal programat dins de cada franja, amb enllaç únic',
        'Un avís al mòbil de tothom per cada canvi',
        'Resum de matinada perquè arribi abans dels dos torns',
      ),
    ],
    twist:
      'En revisar la versió pública, una fotografia nova permet llegir una etiqueta amb nom i telèfon. Desconeixeu també el permís de reutilització del fitxer. Ja hi ha una còpia anterior aprovada.',
    adjust: [
      order(
        '4.1.7',
        'El protocol obliga a retirar la peça, informar abans de restaurar i revisar després la vista pública.',
        'Redueix l’exposició de seguida, coordina l’alerta interna i recupera només una versió verificada.',
        [
          'Retirar temporalment el recurs afectat',
          'Comunicar la incidència pel canal intern',
          'Restituir la versió aprovada',
          'Comprovar pàgina i descàrregues des de la vista pública',
        ],
      ),
      single(
        '4.4.2',
        'Quina decisió pren l’equip sobre la fotografia?',
        'Tapar la dada no resol els permisos d’ús. Substitueix la imatge i revisa la petjada de les còpies publicades.',
        'Usar una alternativa pròpia autoritzada i verificar si en queden còpies accessibles',
        'Difuminar el telèfon i conservar la còpia sense acreditar-ne els permisos',
        'Tornar a publicar l’original amb una referència genèrica',
      ),
    ],
    argue: [
      single(
        '4.5.5',
        'Quina resposta publiques al fòrum quan una usuària assenyala el problema?',
        'Reconeix el problema i la correcció, ofereix un canal reservat i evita reproduir les dades personals.',
        'Agrair l’avís, confirmar la substitució i facilitar el canal de seguiment privat',
        'Adjuntar el fragment de la fotografia perquè tothom pugui comprovar-lo',
        'Eliminar la pregunta respectuosa per evitar més comentaris',
      ),
    ],
    model:
      'Publiquem els totals per seu i la il·lustració acreditada. Retirem la fotografia dubtosa, comprovem la versió recuperada i informem de la correcció sense reproduir dades personals. El resum ordinari respecta els torns.',
    checks: [
      'No es pot reconstruir la categoria única.',
      'Cada recurs té permís identificat.',
      'La rectificació evita tornar a difondre la dada.',
    ],
  },
  ac5: {
    brief:
      'En Pau ha de deixar operativa una aula temporal. El criteri de servei és que 12 persones obrin una activitat en una mediana de 4 segons o menys i la puguin enviar sense ajuda.',
    materials: [
      'La xarxa admet 14 equips. Hi ha 12 places, una estació docent i un panell informatiu. El personal necessita repositori intern i els visitants només el portal.',
      'La persona de suport treballa amb teclat. El servei ofereix un formulari HTML adaptable i una aplicació sense navegació per teclat.',
      'El registre inclou una prova amb dues persones. Temps en segons, 2, 3 i 4. La persona responsable no sap com repetir-la.',
    ],
    build: [
      gaps(
        '5.1.6',
        'Reserva la capacitat de l’aula i configura les visites.',
        'Dotze més dos ocupen les catorze posicions. El perfil visitant ha de quedar limitat al portal.',
        ['Posicions lliures', '0', '1', '2'],
        ['Recurs per a visites', 'Portal públic', 'Repositori docent', 'Panell d’administració'],
      ),
      single(
        '5.2.1',
        'Quina via proves al punt de suport?',
        'El perfil necessita arribar a tots els controls i obtenir la confirmació només amb teclat.',
        'Formulari HTML amb recorregut fins al rebut utilitzant teclat',
        'Aplicació que depèn del ratolí amb una explicació més llarga',
        'Captura estàtica del formulari emplenat',
      ),
      single(
        '5.3.1',
        'Com comproves si la responsable pot assumir la verificació?',
        'Cal definir la tasca i observar-ne una execució independent amb les mateixes condicions del servei.',
        'Que executi la sèrie de prova i interpreti la mediana amb 12 participants',
        'Que reconegui el nom de l’eina de mesura',
        'Que llegeixi l’última acta en veu alta',
      ),
    ],
    twist:
      'Amb 12 persones la lentitud reapareix. La portada carrega imatges originals massa grans. Abans del canvi es mesuren 9, 7 i 8 segons i després de servir mides adaptades, 5, 3 i 4 segons amb les mateixes condicions.',
    adjust: [
      gaps(
        '5.4.3',
        'Compara la càrrega exigida amb el criteri pactat.',
        'La mediana passa de 8 a 4 segons a la mateixa càrrega. La igualtat amb el màxim acordat és admissible.',
        ['Abans', '8 s', '9 s', '3 s'],
        ['Després', '4 s', '3 s', '5 s'],
        [
          'Llindar de temps',
          'Assolit exactament',
          'Incomplert perquè hi ha un valor de 5',
          'Incomplert perquè cal baixar de 4',
        ],
      ),
      multi(
        '5.4.4',
        'Abans de tancar, què falta comprovar amb l’equip?',
        'El temps mesura només una part de la tasca. Prova un enviament complet, documenta la recurrència i verifica que l’ajuda s’acaba.',
        [
          'Que les persones puguin completar l’enviament i consultar el rebut',
          'Que la responsable pugui repetir la mesura i activar l’avís si empitjora',
        ],
        [
          'Que la mitjana d’una prova amb dos equips sigui acceptable',
          'Que una sola persona ràpida pugui veure el títol',
        ],
      ),
    ],
    argue: [
      single(
        '5.4.2',
        'Què ha de dir el procediment de traspàs?',
        'El registre ha de donar prou informació per repetir la comprovació i decidir quan cal assistència.',
        'Càrrega de 12, tres mesures comparables, mediana màxima de 4 s, prova d’enviament, responsable i escalat',
        'Temps més ràpid observat i instrucció de reiniciar sempre',
        'Una captura sense càrrega ni versió i una afirmació de resolució definitiva',
      ),
    ],
    model:
      'L’aula queda a plena capacitat. Les visites només fan servir el portal. La mediana baixa de 8 a 4 segons amb 12 persones. L’acta requereix també l’enviament complet i una prova repetida per qui assumirà la guàrdia.',
    checks: [
      'He igualat el nombre de participants.',
      'He verificat el final del tràmit.',
      'La responsable pot detectar una recaiguda i demanar ajuda.',
    ],
  },
};
