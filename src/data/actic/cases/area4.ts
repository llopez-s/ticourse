import { station } from './station';

export const area4 = {
  '4.1.2': station(
    'En la simulació, el servei de cites necessita saber qui té torn a primera hora. La cartellera pot esperar. Identifica les dades mínimes per continuar, comprova qui autoritza l’alternativa i assaja la recuperació en una còpia separada. Una còpia que no s’ha obert encara és una incògnita.',
    [
      'L’Oficina obre en deu minuts i l’agenda no respon. El pla preveu un llistat local de només lectura, protegit i amb accés de recepció. La còpia de les 8.00 s’ha validat i la de les 8.30 està incompleta.',
      'Una actualització ha deixat la pàgina informativa sense instruccions accessibles. Les cites internes funcionen. El protocol admet una pàgina de contingència revisada. La darrera versió amb etiquetes correctes és la 12.',
      'El mòdul de recordatoris envia avisos dobles. El pla permet aturar-ne temporalment la cua sense tocar les cites. La còpia anterior al canvi inclou l’estat de cada enviament i el registre de confirmacions.',
    ],
    [
      'Prioritza segons l’impacte',
      'Conserva el servei que ja funciona i cobreix el que falta amb l’alternativa aprovada. Evita ampliar una interrupció local a tot el sistema.',
      [
        'Atendre els torns immediats amb la consulta de contingència',
        'Suspendre tota l’atenció fins a recuperar l’aplicació',
        'Ajornar la consulta alternativa fins després dels primers torns',
      ],
      [
        'Restituir la informació pública accessible mantenint l’agenda',
        'Aturar també les cites internes encara que funcionin',
        'Mantenir la portada incompleta fins a la revisió mensual',
      ],
      [
        'Evitar nous duplicats preservant les reserves i els estats d’enviament',
        'Cancel·lar les cites que ja han rebut dos avisos',
        'Repetir tota la tramesa per assegurar la recepció',
      ],
    ],
    [
      'Guia l’activació de la mesura',
      'Aplica només el procediment previst per al rol. Verifica amb una acció de prova que el control queda actiu.',
      [
        'Recepció obre la vista restringida i comprova que no permet editar',
        'Obrir el llistat en edició per a tota l’oficina',
        'Donar per bona la vista sense verificar-ne els permisos',
      ],
      [
        'Comunicació activa la portada alternativa i prova els enllaços amb teclat',
        'Publicar només una captura de les instruccions originals',
        'Obrir el document com a administradora sense provar la vista pública',
      ],
      [
        'La responsable pausa la cua simulada i confirma que no surten avisos',
        'Buidar l’historial abans de pausar els avisos',
        'Modificar cada cita manualment mentre la cua continua',
      ],
    ],
    [
      'Tria la còpia i la prova',
      'Una còpia recent pot ser incompleta. Contrasta la versió restaurada amb un registre fiable i una tasca funcional.',
      [
        'Obrir la de les 8.00 aïllada i contrastar els primers torns amb els rebuts',
        'Fer servir la de les 8.30 perquè és més recent',
        'Substituir l’agenda per la còpia validada abans de contrastar les altes',
      ],
      [
        'Extreure la 12 en proves i verificar la navegació del formulari',
        'Recuperar la versió posterior sense etiquetes',
        'Comprovar només que la portada té els colors habituals',
      ],
      [
        'Recuperar a part els estats previs al canvi i comparar els identificadors ja notificats',
        'Reenviar tots els recordatoris de la còpia més recent',
        'Restaurar les cites sense comprovar els avisos anteriors',
      ],
    ],
  ),
  '4.1.7': station(
    'La pantalla diu «restauració completa», però la taula només té 46 de les 50 cites del registre de control. Mantén la versió en proves i reconcilia els quatre casos. La reobertura necessita una comprovació funcional i una decisió del responsable designat.',
    [
      'El protocol d’agenda exigeix congelar canvis abans de restaurar en proves. El registre signat té 42 cites. La còpia P mostra 42 identificadors vàlids i la Q només 38. Queden dues altes manuals posteriors encara sense incorporar.',
      'El protocol de sales demana activar la consulta de contingència abans d’aïllar la taula d’assignacions. La còpia R associa dues cites al mateix seient i hora. La S té 16 assignacions sense conflicte. El control de sala confirma 16 seients diferents.',
      'El protocol de cues demana suspendre els avisos abans de reproduir els estats en proves. La còpia T té dues confirmacions sense referència a cap cita. La U conté totes les referències, amb 8 enviades i 3 pendents.',
    ],
    [
      'Escull la primera seqüència autoritzada',
      'Segueix l’ordre del pla corresponent. Una restauració simultània a noves escriptures pot perdre canvis o duplicar accions.',
      [
        'Aturar edicions, registrar el tall i obrir l’entorn separat',
        'Restaurar al servei obert mentre es fan altes',
        'Reobrir l’agenda abans de registrar el tall',
      ],
      [
        'Activar la consulta alternativa i aïllar les assignacions',
        'Aïllar primer la taula i buscar després una alternativa',
        'Corregir la taula en directe sense activar la consulta',
      ],
      [
        'Pausar notificacions i simular els estats sense trameses',
        'Reproduir els enviaments abans de suspendre la cua',
        'Reiniciar les notificacions amb tots els estats com a pendents',
      ],
    ],
    [
      'Descarta la còpia inconsistent',
      'Comprova la quantitat, la unicitat i les relacions abans de seleccionar una versió. Anota quin control ha fallat.',
      [
        'Descartar Q perquè falten quatre identificadors de control',
        'Descartar P perquè encara no inclou les dues altes manuals',
        'Triar Q pel menor nombre de registres per revisar',
      ],
      [
        'Descartar R pel conflicte de recurs i hora',
        'Descartar S perquè no reprodueix l’assignació duplicada',
        'Validar R només pel total de files',
      ],
      [
        'Descartar T perquè hi ha confirmacions sense cita',
        'Descartar U perquè hi queden avisos pendents',
        'Admetre T si el total de confirmacions és més alt',
      ],
    ],
    [
      'Coordina la prova de reobertura',
      'Concilia qualsevol alta feta durant el tall i comprova què veu cada rol. Només la persona designada pot donar per superada la prova.',
      [
        'Incorporar les dues altes a P, verificar 44 cites i provar una consulta',
        'Donar el vistiplau a P amb 42 cites i oblidar les dues altes',
        'Afegir les dues altes directament a Q i confirmar-ne 40',
      ],
      [
        'Validar 16 seients diferents a S i provar la detecció d’una col·lisió',
        'Obrir R movent una cita sense consultar-ne l’hora',
        'Comptar 16 files sense revisar seient i hora',
      ],
      [
        'Verificar 11 estats a U, amb 3 pendents i cap reenviament dels 8 ja atesos',
        'Declarar els 11 avisos com a pendents i reiniciar-los',
        'Reobrir després de revisar només els 8 ja enviats',
      ],
    ],
  ),
  '4.1.8': station(
    'L’equip rep un àudio que sembla de la direcció i demana alterar el procediment de reobertura. Un enregistrament convincent pot haver estat sintetitzat. Contrasta la petició pel canal habitual del servei, documenta qui l’autoritza i prova el canvi en un entorn aïllat.',
    [
      'La causa registrada és una còpia que havia deixat de completar-se. Una veu sintètica demana desactivar els avisos de fallada. El pla atribueix les còpies a operacions, l’aprovació a direcció i la comprovació a recepció.',
      'El risc és publicar una agenda sense la revisió d’accés. Una imatge generada simula un vistiplau. La fitxa del cas exigeix el registre formal de publicació. La responsable de privacitat aprova i una persona de prova revisa la vista pública.',
      'El risc és que el calendari d’obertura quedi desfasat. Un missatge automàtic fals atribueix a un proveïdor un canvi d’horari. La coordinació de sala aprova les franges i consergeria comprova l’entrada.',
    ],
    [
      'Relaciona risc i prevenció',
      'Actua sobre la causa documentada. Cada mesura ha de disposar d’un indicador que avisi si deixa de funcionar.',
      [
        'Control de finalització de còpies i restauració de mostra',
        'Comprovar només que la tasca s’ha iniciat',
        'Confiar en la mida de l’última còpia sense recuperar-ne una mostra',
      ],
      [
        'Revisió de permisos abans de cada publicació',
        'Revisar l’accés només després de rebre una queixa',
        'Comprovar només la maquetació de l’agenda',
      ],
      [
        'Reconciliació de l’agenda amb el calendari de sala',
        'Verificar només els colors del calendari',
        'Donar per vàlids els horaris de l’any anterior',
      ],
    ],
    [
      'Contrasta la comunicació generada',
      'La semblança d’una veu, imatge o estil no prova l’origen. Utilitza una via independent coneguda i demana l’evidència prevista al cas.',
      [
        'Confirmar amb direcció per l’extensió habitual sense silenciar cap alerta',
        'Silenciar els avisos mentre es consulta la gravació',
        'Considerar l’aprovació vàlida si la veu resulta familiar',
      ],
      [
        'Cercar el vistiplau al registre de publicació en comptes d’acceptar la captura',
        'Arxivar la imatge com a única evidència d’aprovació',
        'Acceptar el vistiplau si la imatge conté el logotip',
      ],
      [
        'Consultar amb coordinació el calendari oficial de franges',
        'Aplicar l’horari rebut fins que algú el qüestioni',
        'Consultar només el missatge reenviat pel proveïdor',
      ],
    ],
    [
      'Registra l’autorització',
      'La traça ha de vincular responsable, decisió i versió. Evita interpretar un avís com una aprovació.',
      [
        'Operacions proposa la pauta i direcció registra l’aprovació',
        'Recepció aprova el canvi després d’obrir una cita',
        'Operacions aprova la pròpia proposta sense deixar registre',
      ],
      [
        'Privacitat deixa signada la versió revisada de permisos',
        'Publicació valida els seus permisos sense passar per privacitat',
        'L’usuari de prova autoritza l’agenda per haver-la pogut llegir',
      ],
      [
        'Coordinació anota la versió i l’hora d’efecte del calendari',
        'Consergeria canvia l’horari sense validació de sala',
        'El proveïdor substitueix el calendari sense indicar-ne la vigència',
      ],
    ],
    [
      'Prova el control abans d’activar-lo',
      'Assaja un cas que hagi de passar i un que hagi de fallar. Observa si el control detecta la fallada real.',
      [
        'Simular un lot incomplet i comprovar que s’emet l’avís',
        'Executar només una còpia completa i observar l’hora d’inici',
        'Silenciar l’alerta per veure si desapareix de la pantalla',
      ],
      [
        'Provar una agenda pública amb un camp restringit i comprovar que queda ocult',
        'Obrir la vista interna amb el rol de privacitat',
        'Provar una agenda que no conté cap camp restringit',
      ],
      [
        'Simular una reserva en dia tancat i comprovar el rebuig',
        'Fer una única reserva en un dia obert',
        'Verificar que apareix el nom de la sala a la portada',
      ],
    ],
    [
      'Presenta la cadena de resposta',
      'Diferencia qui detecta, qui pren la decisió i qui valida el servei des de la perspectiva usuària.',
      [
        'Operacions avisa, direcció decideix i recepció consulta una cita restaurada',
        'Recepció aprova i operacions revisa el seu propi resultat',
        'Direcció prova la pantalla i es dona per feta la recuperació',
      ],
      [
        'Publicació alerta, privacitat autoritza i una identitat de prova inspecciona el resultat',
        'L’equip editor publica i aprova la seva pròpia vista interna',
        'Privacitat es limita a llegir una captura de la persona editora',
      ],
      [
        'El servei de reserves alerta, coordinació resol i consergeria valida l’horari',
        'Consergeria aprova i el proveïdor comprova només el correu',
        'El servei actualitza les reserves sense avisar la sala',
      ],
    ],
  ),
  '4.2.3': station(
    'Una llista de cites mostra el correu de la persona anterior en una pantalla compartida. En el protocol fictici, s’atura la visualització i es comunica el fet pel canal intern restringit. L’hora, la pantalla, la versió i una prova amb dades inventades permeten investigar-lo sense copiar dades de ningú.',
    [
      'Una exportació pública de l’enquesta inclou el camp telèfon. La fitxa interna assigna les publicacions a la bústia restringida de privacitat. L’error apareix a l’exportació, no al formulari.',
      'Dos usuaris de prova d’una aula comparteixen sense voler la darrera resposta de l’enquesta al quiosc. El protocol de l’aula demana retirar la pantalla del servei i obrir una incidència privada de suport identificada com a privacitat.',
      'La mateixa llista de distribució ha enviat dues vegades un resum a un grup que no hi té accés. El procediment indica suspendre la tramesa i trucar al contacte intern de guàrdia del directori.',
    ],
    [
      'Activa el canal del cas',
      'Redueix l’exposició i utilitza el canal previst pel responsable del servei. Evita reenviar la informació afectada a una llista general.',
      [
        'Retirar la descàrrega i avisar la bústia restringida de publicacions',
        'Canviar el formulari i deixar el fitxer públic intacte',
        'Esperar la revisió mensual amb la descàrrega activa',
      ],
      [
        'Tancar temporalment el quiosc i enviar un tiquet privat de suport',
        'Reiniciar el quiosc i reobrir-lo sense incidència',
        'Traslladar-ho al canal general d’activitats de l’aula',
      ],
      [
        'Aturar la programació i contactar amb la guàrdia pel directori intern',
        'Canviar el títol del següent missatge sense suspendre els enviaments',
        'Deixar la programació activa fins a la reunió mensual',
      ],
    ],
    [
      'Documenta com es repeteix',
      'Recull els passos, el moment i el component que falla amb identificadors de prova. La còpia de dades reals pot provocar una altra exposició.',
      [
        'Nom de columna, versió de l’exportador i prova amb una fila sintètica',
        'Descriure només la versió del formulari',
        'Comunicar únicament que hi ha un problema sense identificar la columna',
      ],
      [
        'Dues sessions fictícies consecutives, hora i estat de la pantalla en sortir',
        'Anotar el model de pantalla sense registrar la successió de sessions',
        'Provar només la primera sessió en un quiosc buit',
      ],
      [
        'Referències de les dues trameses, regla de grup i horari, sense adjuntar respostes',
        'Comptar missatges sense indicar la regla de destinació',
        'Registrar només l’hora del darrer resum',
      ],
    ],
  ),
  '4.2.4': station(
    'En treure els noms encara pot quedar una única persona de més de 90 anys en un carrer. Combina intervals d’edat i zones més àmplies. Revisa si un subtotal o una segona taula permeten tornar a deduir aquell valor. Els llindars següents són requisits del projecte de pràctica.',
    [
      'El portal obert vol resumir l’enquesta per zona. Al carrer Blau només viu una persona de més de 80 anys. La fitxa exigeix grups de cinc o més i cautela amb els totals.',
      'L’equip intern vol conèixer els horaris amb més dificultats. En el torn de les 7 h hi ha una única persona que parla una llengua minoritària. No cal saber-ne l’idioma per canviar els torns.',
      'Una entitat externa ha de comparar durades de tràmit. Una hora d’arribada al segon i un codi de taulell permeten reconèixer una visita concreta. L’acord només admet durades agrupades.',
    ],
    [
      'Localitza la combinació crítica',
      'Considera què coneix l’audiència fora de la taula. Un identificador indirecte pot aparèixer en creuar dues variables innocents.',
      [
        'Carrer i edat molt alta',
        'Zona agrupada i mes d’enquesta',
        'Nom del districte i nombre total de respostes',
      ],
      [
        'Franja concreta i llengua minoritària',
        'Horari d’obertura i total diari',
        'Nombre de torns i mitjana general',
      ],
      [
        'Hora exacta i identificador de taulell',
        'Interval de durada i mes del trimestre',
        'Nombre de taulells i temps mitjà del dia',
      ],
    ],
    [
      'Delimita audiència i finalitat',
      'Publicar en obert, prendre decisions internes o compartir amb un col·laborador suposa necessitats d’informació diferents.',
      [
        'Públic general que consulta resultats territorials',
        'Personal que necessita identificar cada participant',
        'Entitats que classifiquen perfils individuals per carrer',
      ],
      [
        'Equip que redistribueix els horaris d’atenció',
        'Equip de traducció que estudia les llengües individuals',
        'Públic general que consulta casos d’atenció individuals',
      ],
      [
        'Entitat que analitza intervals de temps de servei',
        'Empresa que analitza expedients individuals',
        'Servei que classifica rendiment per número de taulell',
      ],
    ],
    [
      'Prepara i comprova la vista',
      'Aplica la reducció als camps de treball i a les descàrregues. Revisa grups petits, totals i filtres als quals accedeix el destinatari.',
      [
        'Agrupar carrers i edats fins al mínim i verificar les diferències entre totals',
        'Treure els noms i deixar l’edat exacta per carrer',
        'Amagar el grup petit i publicar totals que permeten restar-lo',
      ],
      [
        'Ometre la llengua, agrupar torns escassos i provar la vista de l’equip',
        'Conservar la llengua per identificar el torn a revisar',
        'Canviar els noms per codis però mantenir la combinació única',
      ],
      [
        'Lliurar franges de durada sense hora ni taulell i revisar les freqüències',
        'Treure el nom i publicar les marques de temps al segon',
        'Lliurar cada durada individual amb un codi nou de visita',
      ],
    ],
  ),
  '4.2.7': station(
    'La fitxa fictícia d’un projecte diu que dues persones poden editar i la resta només comentar. Obre la vista de cada rol amb una mostra. Prova que el comentari és possible i l’edició no. Conserva la versió de la pauta i el moment de la revisió.',
    [
      'La fitxa de l’enquesta exigeix lectura per a l’equip revisor durant set dies, sense enllaços públics. L’eina R admet caducitat per grup i la S només enllaços oberts. L’equip editor ha de continuar treballant.',
      'El conveni fictici permet analitzar només totals per districte. L’entitat col·laboradora no pot veure cap fila. L’eina T envia la taula sencera i la U publica una vista agregada sense opció d’obrir el detall.',
      'El protocol de rectificació permet editar una sola fitxa assignada i exigeix traça de canvis. L’eina V ofereix restricció per registre i historial. La W comparteix la carpeta sencera en edició sense historial.',
    ],
    [
      'Recomana permisos',
      'Dona el mínim accés funcional per a la feina indicada. Fes constar tant els usuaris com la durada i el nivell de detall.',
      [
        'Lectura temporal als revisors i edició separada per als autors',
        'Edició temporal per a tots els revisors',
        'Lectura permanent per a tothom, també per a qui redacta',
      ],
      [
        'Lectura externa només de l’informe agregat',
        'Llegir totes les files amb els noms ocults',
        'Permetre descarregar el detall només durant un dia',
      ],
      [
        'Edició acotada al registre assignat i supervisió de l’historial',
        'Editar qualsevol fitxa de la carpeta i anotar el resultat al final',
        'Lectura de totes les fitxes sense permís de rectificació',
      ],
    ],
    [
      'Explica la condició determinant',
      'Relaciona cada opció amb una exigència escrita de la fitxa. Evita convertir una preferència pròpia en una obligació general.',
      [
        'Vigència d’una setmana i cap accés anònim',
        'Qualsevol enllaç és vàlid si dura una setmana',
        'Els revisors han de tenir els mateixos permisos que els editors',
      ],
      [
        'Prohibició de lliurar microdades a l’entitat',
        'Es permeten les files si s’eliminen els noms',
        'S’autoritza el detall sempre que no s’imprimeixi',
      ],
      [
        'Cada rectificació ha de deixar autoria i versió',
        'N’hi ha prou que l’última versió sigui correcta',
        'Qualsevol persona de l’equip pot modificar tot el conjunt',
      ],
    ],
    [
      'Selecciona l’eina del cas',
      'Compara la configuració efectiva amb la necessitat. Una funcionalitat anunciada però absent al compte disponible no és suficient.',
      [
        'R amb grup de revisió i caducitat activada',
        'S amb un avís de caducitat al missatge',
        'R amb accés permanent de revisió',
      ],
      [
        'U amb el desglossament individual deshabilitat',
        'T ocultant columnes amb el format de la taula',
        'T amb lectura de tot el fitxer i filtres per districte',
      ],
      [
        'V amb rol limitat per fitxa i traça activa',
        'W amb instruccions de tocar només una fila',
        'V amb historial però edició per a tota la carpeta',
      ],
    ],
    [
      'Deixa una prova periòdica',
      'Dissenya una comprovació que una altra persona pugui repetir amb dades de prova. Revisa-la també després d’un canvi de permisos.',
      [
        'Provar accés de grup el primer dia i denegació després del setè',
        'Obrir el document només amb el compte editor',
        'Verificar l’accés el primer dia i no revisar-ne la caducitat',
      ],
      [
        'Intentar obrir el detall des de la vista externa i la seva exportació',
        'Revisar el total només des del compte intern',
        'Comprovar el gràfic sense provar l’exportació',
      ],
      [
        'Editar la mostra autoritzada, comprovar la traça i confirmar el bloqueig de la resta',
        'Comprovar una edició sense consultar la versió anterior',
        'Provar totes les accions des del compte de supervisió',
      ],
    ],
  ),
  '4.3.5': station(
    'Una configuració familiar és útil si respon a un risc conegut i es revisa quan canvien les necessitats. Acorda què es protegeix, explica què es registra i deixa una via per demanar ajuda o corregir un bloqueig indegut.',
    [
      'L’aula rep un grup que comença a navegar amb acompanyament. El pla acordat limita les categories de contingut durant quatre sessions. Una eina filtra continguts i l’altra només controla horaris.',
      'Una família demana limitar únicament les notificacions nocturnes durant un mes. El dispositiu ofereix hores de silenci i un segon programa registra tot el que s’escriu. El pla no autoritza llegir converses.',
      'Un grup més autònom utilitza eines de creació. El projecte només restringeix compres sense autorització durant el trimestre. Un servei permet confirmar compres i l’altre bloqueja tot el navegador.',
    ],
    [
      'Adapta la configuració',
      'Pren el perfil i la data de revisió del pla acordat. Evita aplicar el límit d’un grup a totes les persones de l’aula.',
      [
        'Filtre de categories al perfil inicial i revisió a la quarta sessió',
        'Limitar l’horari durant quatre sessions sense filtrar categories',
        'Deixar el filtre actiu en tots els perfils indefinidament',
      ],
      [
        'Franja nocturna en el perfil acordat i revisió al cap d’un mes',
        'Silenciar tots els avisos les 24 hores',
        'Aplicar l’horari a tots els perfils sense data de revisió',
      ],
      [
        'Confirmació de compra durant el trimestre i revisió al tancament',
        'Bloquejar totes les pàgines del navegador durant el trimestre',
        'Desactivar també les eines gratuïtes de creació',
      ],
    ],
    [
      'Compara la cobertura',
      'Un límit temporal, un filtre de contingut i una restricció de transaccions cobreixen riscos diferents. Revisa també quines dades registra cada eina.',
      [
        'El filtre actua per contingut i l’horari només per moment d’ús',
        'El límit horari tria les categories permeses',
        'El filtre de categories fixa per si sol la durada de la sessió',
      ],
      [
        'Les hores de silenci eviten avisos sense accedir al contingut dels missatges',
        'El registre de text és imprescindible per ajornar avisos',
        'El mode de silenci esborra els missatges rebuts',
      ],
      [
        'La confirmació de pagament conserva la navegació que el bloqueig impediria',
        'El bloqueig del navegador deixa disponibles els editors web',
        'Demanar confirmació impedeix qualsevol accés a recursos gratuïts',
      ],
    ],
    [
      'Ofereix ajuda amb autonomia',
      'La persona afectada ha de saber per què una funció està limitada i com demanar una revisió sense exposar l’activitat privada.',
      [
        'Canal amb l’educadora per revisar una pàgina educativa bloquejada',
        'Mantenir qualsevol error del filtre fins al final del curs',
        'Demanar que s’abandoni l’activitat quan es bloquegi un recurs',
      ],
      [
        'Revisió conjunta d’excepcions urgents sense llegir converses',
        'Silenciar tots els contactes sense revisar les excepcions',
        'Resoldre cada incidència demanant el contingut de la conversa',
      ],
      [
        'Canal de sol·licitud de material amb revisió per la persona responsable',
        'Denegar qualsevol material sense opció de revisió',
        'Autoritzar totes les compres per evitar consultes',
      ],
    ],
  ),
  '4.3.6': station(
    'El cost d’un equip inclou manteniment, energia i fabricació. Un ordinador reparable pot conservar anys d’ús. Compara el mateix servei i demana dades sobre el consum i les condicions de treball si es proposa traslladar-lo al núvol. Les mesures d’ús les acorda el grup.',
    [
      'L’aula de lectura queda encesa dues hores buida. Els ordinadors reben actualitzacions i una bateria nova permet tres anys més de servei. Proposen generar resums d’IA de tots els llibres cada matí encara que gairebé ningú els consulta.',
      'Els equips de disseny fan càlculs llargs sense supervisió. Les pantalles es poden apagar sense aturar la tasca. Una estació ja no té suport ni recanvis. Una eina d’IA promet reduir temps, però no informa sobre consum ni treball de revisió.',
      'El grup d’atenció necessita ampliació de pantalla i temps flexible. Suspendre la sessió massa aviat esborra el formulari. L’equip modular admet una ampliació de memòria. El núvol obliga a repetir peticions quan falla la connexió.',
    ],
    [
      'Combina estalvi i ús real',
      'Distingeix tancar una tasca, apagar la pantalla i suspendre l’equip. Comprova que els ajustos no introdueixin barreres o pèrdues de feina.',
      [
        'Apagada programada quan l’aula queda buida després de desar',
        'Deixar tots els ordinadors encesos per si arriba un grup',
        'Apagar cada equip a una hora fixa sense permetre desar',
      ],
      [
        'Apagar pantalles quan continuen els càlculs necessaris',
        'Suspendre l’equip quan no hi ha moviment del ratolí',
        'Mantenir totes les pantalles enceses durant el càlcul nocturn',
      ],
      [
        'Avís accessible, possibilitat d’ampliar el temps i recuperació de l’esborrany',
        'Tancar el formulari després d’un minut sense tocar el teclat',
        'Bloquejar el zoom per ajustar la sessió al temps mitjà',
      ],
    ],
    [
      'Examina l’impacte de la IA',
      'Compara el cost per resultat útil. Inclou generacions innecessàries, dependència de connexió, accés i condicions de les persones que intervenen en el servei.',
      [
        'Comparar generació diària amb peticions reals i hores de validació de resums',
        'Comptar només el volum de resums generats',
        'Donar per fet l’estalvi si cap usuari fa una petició manual',
      ],
      [
        'Demanar dades d’energia i de revisió humana per validar l’estalvi promès',
        'Acceptar com a estalvi net els minuts que anuncia el proveïdor',
        'Mesurar només quant triga en lliurar el primer esborrany',
      ],
      [
        'Mesurar les repeticions i l’exclusió de qui té connexió deficient',
        'Comptar només peticions completades a la primera',
        'Mesurar el temps mitjà amb connexió estable i extrapolar-lo',
      ],
    ],
    [
      'Decideix què renovar',
      'Compara servei equivalent, vida útil restant i possibilitat de mantenir l’equip. Preveu reutilització o gestió adequada dels components retirats.',
      [
        'Substituir la bateria i verificar l’autonomia després de reparar',
        'Renovar tots els equips amb bateria gastada',
        'Retirar els equips que encara tenen recanvis i suport',
      ],
      [
        'Planificar el relleu de l’estació sense suport i aprofitar components útils',
        'Mantenir indefinidament l’estació sense suport',
        'Substituir totes les estacions encara que només en falli una',
      ],
      [
        'Provar l’ampliació de memòria i mesurar si resol el coll d’ampolla',
        'Canviar el parc complet abans de mesurar la memòria',
        'Afegir capacitat de disc sense comprovar-ne l’ús',
      ],
    ],
    [
      'Acorda pauses i avisos',
      'Comprova amb les persones usuàries si l’avís arriba en un moment oportú i permet reprendre la tasca. Evita imposar un únic ritme.',
      [
        'Recordatori abans de tancar l’aula i una pausa entre grups de lectura',
        'Avís quan ja s’ha tancat la sessió',
        'Interrompre el grup de lectura sense marge per desar',
      ],
      [
        'Avís de final de procés i pauses planificades sense interrompre el càlcul',
        'Parar cada càlcul quan comença una pausa',
        'Exigir presència continuada davant de la pantalla',
      ],
      [
        'Recordatoris configurables, llegibles i ajornables durant el tràmit',
        'Avís visual de dos segons sense opció d’ajornar',
        'Pausa obligatòria que torna el formulari al principi',
      ],
    ],
  ),
  '4.4.2': station(
    'En cercar el seu nom, una dissenyadora troba una biografia vigent i un telèfon personal a l’acta antiga d’una jornada. Pot editar la biografia, però la jornada la gestiona una altra entitat. Identifica qui controla cada rastre i comprova des d’una vista pública què ha canviat.',
    [
      'A la xarxa professional encara consta un càrrec antic. El web del col·legi té la biografia correcta i el projecte continua vigent.',
      'Una fotografia d’una reunió privada apareix al perfil públic d’una entitat. La propietària del perfil personal l’ha amagat, però la còpia externa continua visible sense el permís acordat.',
      'Un catàleg conserva la fitxa correcta d’una ponència i un enllaç antic ha desaparegut. El cercador encara mostra un fragment amb l’enllaç trencat i el repositori ofereix un identificador persistent.',
    ],
    [
      'Tria què cal fer amb el rastre',
      'Separa informació útil desactualitzada, informació que no s’hauria de difondre i evidència professional vàlida. Determina qui pot modificar cada origen.',
      [
        'Corregir el càrrec i preservar la biografia vigent',
        'Retirar la biografia vigent i conservar el càrrec antic',
        'Eliminar totes les referències al projecte actiu',
      ],
      [
        'Demanar a l’entitat que retiri la fotografia externa',
        'Treure només l’etiqueta al perfil personal',
        'Amagar la còpia personal sense tractar l’àlbum públic',
      ],
      [
        'Mantenir la ponència, substituir l’URL i sol·licitar la revisió del fragment obsolet',
        'Eliminar la ponència encara que la fitxa sigui correcta',
        'Demanar només una nova indexació sense corregir l’enllaç',
      ],
    ],
    [
      'Comprova els dos canals',
      'Fer un canvi en un perfil no modifica les còpies ni els índexs d’altres serveis. Valida els dos punts des d’una vista sense privilegis.',
      [
        'Comparar càrrec i dates al perfil professional i al col·legi',
        'Comparar l’avatar i els colors de cada perfil',
        'Revisar el web del col·legi sense obrir la xarxa professional',
      ],
      [
        'Revisar l’àlbum públic de l’entitat i les etiquetes del perfil personal',
        'Mirar la fotografia només des del perfil que l’ha amagat',
        'Comprovar només el missatge privat de retirada',
      ],
      [
        'Obrir la fitxa del repositori i repetir la consulta pública al cercador',
        'Provar l’enllaç des d’una pestanya que ja el tenia obert',
        'Verificar només el títol que es mostra al cercador',
      ],
    ],
  ),
  '4.4.3': station(
    'Una entrada ha arribat a 600 comptes, ha rebut deu comentaris i apareix en tres mencions d’altres perfils. Són tres mètriques diferents. Abans de triar què optimitzar, concreta si vols descoberta, diàleg o que altres persones facin referència a la feina.',
    [
      'Una restauradora vol que més museus descobreixin el seu treball amb paper. La fitxa va arribar a 810 comptes únics, va generar 23 clics i dues mencions.',
      'Una docent vol que altres formadores debatin una rúbrica oberta. L’activitat té 250 visualitzacions, 12 comentaris rellevants i cinc comparticions.',
      'Un estudi de cartografia vol que altres col·lectius l’identifiquin quan reutilitzen un mapa. Hi ha 9 publicacions que el citen explícitament i 300 impressions de la fitxa.',
    ],
    [
      'Defineix el resultat desitjat',
      'Fixa públic i acció abans de triar una mètrica. L’indicador de descoberta no demostra una conversa o una atribució.',
      [
        'Ampliar la descoberta entre equips de conservació',
        'Sumar encàrrecs de tota mena fora del sector',
        'Augmentar únicament el nombre de publicacions pròpies',
      ],
      [
        'Obtenir retorn argumentat de professionals de la formació',
        'Maximitzar la reproducció passiva de la presentació',
        'Incrementar el nombre de fitxers allotjats',
      ],
      [
        'Reconèixer les referències al treball cartogràfic en altres canals',
        'Multiplicar les impressions de la portada',
        'Augmentar la freqüència de publicació de l’estudi',
      ],
    ],
    [
      'Millora la recuperació',
      'Inclou especialitat, tipus d’aportació i una destinació verificable. Utilitza el vocabulari del públic destinatari.',
      [
        '«Conservació de paper» i fitxes de restauració amb exemples',
        'Utilitzar només el nom de pila i cap especialitat',
        'Etiquetar totes les fitxes amb «art» sense especificar el suport',
      ],
      [
        '«Rúbrica d’avaluació formativa» amb accés a la versió comentable',
        'Publicar només una imatge sense el nom de la rúbrica',
        'Compartir el títol sense accés a la versió que es debat',
      ],
      [
        'Nom oficial de l’estudi, identificador del mapa i model de crèdit',
        'Fer servir una signatura diferent a cada mapa',
        'Identificar el mapa només pel color i l’any',
      ],
    ],
    [
      'Interpreta l’indicador principal',
      'L’abast únic, la suma d’accions i les mencions explícites no són intercanviables. Cal investigar si els comptes pertanyen al públic desitjat.',
      [
        '810 comptes assolits, amb la seva professió encara per confirmar',
        '810 professionals de museu confirmats',
        '23 clics equivalents a 23 museus nous',
      ],
      [
        '12 aportacions al debat, que cal valorar pel contingut',
        '250 debats diferents iniciats',
        'Cinc comparticions que demostren acord amb la rúbrica',
      ],
      [
        '9 publicacions que identifiquen l’estudi, pendents de revisar l’atribució',
        '300 atribucions verificades a l’estudi',
        'Nou cites que proven 300 reutilitzacions',
      ],
    ],
  ),
  '4.4.4': station(
    'Abans de publicar una mostra, crea una fitxa amb objectiu, contribució pròpia, participació de tercers, permís i data de revisió. Compara què pot veure una visita anònima amb el que rep una persona convidada. Si detectes un perfil imitador, fes servir els canals de comunicació oficials.',
    [
      'Una il·lustradora renova el portafolis després de cada exposició. Té esbossos privats, obres autoritzades i fotos on es reconeix públic. Un perfil sense relació amb ella replica l’avatar i demana encàrrecs al seu nom.',
      'Una tècnica de dades actualitza exemples cada trimestre. Els originals contenen respostes de clients. Té un quadern amb dades inventades i una empresa ha publicat un antic domini que ara imita el seu servei.',
      'Un educador prepara candidatures a centres cada inici de curs. Té una guia pròpia, activitats d’alumnat amb noms i un directori privat de famílies. Rep avisos d’un compte que envia a les famílies missatges en nom seu.',
    ],
    [
      'Programa el manteniment',
      'Vincula la revisió a la vigència del material, els permisos i la renovació de l’activitat professional. Comprova els enllaços a cada cicle.',
      [
        'Tancar cada exposició revisant crèdits i drets d’imatge',
        'Revisar el portafolis només abans de la primera mostra',
        'Renovar només els colors i deixar els permisos sense revisar',
      ],
      [
        'Cada trimestre renovar la mostra de dades i provar l’entorn',
        'Fer una revisió anual només dels noms de fitxer',
        'Canviar els exemples sense tornar a executar-los',
      ],
      [
        'Abans del curs actualitzar les guies i retirar referències a grups anteriors',
        'Preparar les guies quan hagi acabat el curs',
        'Conservar les dades de tots els grups per a les candidatures',
      ],
    ],
    [
      'Valora l’efecte sobre altres persones',
      'Una feina pròpia pot incloure rastres de tercers. Contrasta quina informació es dedueix de la versió publicada i dels fitxers vinculats.',
      [
        'La fotografia podria revelar qui va assistir a l’acte',
        'La imatge només afecta l’autora encara que s’hi vegin cares',
        'La manca de peus de foto fa que les persones siguin anònimes',
      ],
      [
        'El fitxer font podria associar respostes a clients',
        'Cap resposta es pot vincular a ningú si es canvia el nom del fitxer',
        'El format de taula impedeix qualsevol identificació',
      ],
      [
        'Les activitats podrien exposar la identitat i el rendiment de l’alumnat',
        'La guia pròpia identifica automàticament totes les famílies',
        'Treure només el nom del centre evita identificar els alumnes',
      ],
    ],
    [
      'Escull una mostra adequada',
      'Mostra una habilitat professional verificable sense incloure registres aliens ni material sense permís.',
      [
        'Obres autoritzades i procés creatiu amb crèdits',
        'Esbossos privats i fotos del públic sense revisar',
        'Totes les fotos d’exposició perquè l’accés era públic',
      ],
      [
        'Quadern reproduïble amb dades íntegrament sintètiques',
        'Full original amb les columnes de client amagades',
        'Captura de respostes reals amb inicials',
      ],
      [
        'Guia didàctica pròpia amb solucions elaborades per l’educador',
        'Treballs signats de l’alumnat sense revisar els permisos',
        'Exemples amb el directori privat com a annex de contacte',
      ],
    ],
    [
      'Preveu la suplantació i comunica-la',
      'Estableix un canal oficial de referència, conserva evidències mínimes i avisa pel procediment del servei. Evita redifondre contingut enganyós.',
      [
        'Enllaçar el canal d’encàrrecs real i informar la xarxa del perfil imitador',
        'Canviar només l’avatar propi i esperar',
        'Donar per vàlid el perfil que té més seguidors',
      ],
      [
        'Corregir els enllaços antics amb l’empresa i avisar del domini aliè al canal propi',
        'Conservar els enllaços antics fins a la renovació següent',
        'Fer que el públic comprovi el domini sense cap avís',
      ],
      [
        'Advertir mitjançant el canal del centre i traslladar la incidència a la coordinació',
        'Respondre només al compte que envia els avisos',
        'Comentar-ho en un perfil personal sense informar el centre',
      ],
    ],
    [
      'Separa públics i valida’ls',
      'Revisa la vista externa i la restringida. Comprova si enllaços creuats o permisos heretats revelen material exclòs.',
      [
        'Galeria pública sense l’àlbum privat ni les fotos del públic',
        'Galeria amb accés a totes les carpetes originals',
        'Separació només per noms d’àlbum sense revisar-ne la visibilitat',
      ],
      [
        'Demostració oberta sense accés a la carpeta interna de clients',
        'Demostració amb enllaços de lectura a respostes reals',
        'Mateixos permisos a la mostra i a la carpeta interna',
      ],
      [
        'Portafolis de centre sense enllaços al directori familiar ni a l’aula privada',
        'Carpeta pública que hereta enllaços a les parts privades',
        'Vista de l’educador com a única comprovació d’accés',
      ],
    ],
  ),
  '4.5.1': station(
    'Dues entitats discrepen sobre l’ús d’una plaça. Identifica el desacord concret i aplica a tothom la mateixa norma. Pots reconèixer el perjudici, demanar una rectificació i proposar una prova acotada sense donar la raó per endavant a cap part.',
    [
      'Una associació creu que el calendari afavoreix sempre l’altra. Un moderador ha respost amb una burla. El codi del fòrum rebutja les desqualificacions personals, també si les escriu l’equip.',
      'Dos equips discuteixen sobre una autoria. Tots dos publiquen fragments de missatges privats. La norma prohibeix publicar correspondència sense acord.',
      'Un grup vol ampliar l’horari i un altre necessita silenci a la tarda. Ambdues aportacions són respectuoses. Uns membres demanen esborrar els comentaris minoritaris.',
    ],
    [
      'Actua segons la norma',
      'Distingeix conductes prohibides de desacords raonats. Aplica la mateixa regla a persones usuàries, entitats i moderació.',
      [
        'Retirar la burla del moderador mantenint la crítica al calendari',
        'Retirar la crítica però deixar la resposta de moderació',
        'Tancar el fil sense revisar la conducta de l’equip',
      ],
      [
        'Apartar els fragments privats de totes dues parts i mantenir el debat d’autoria',
        'Ocultar només els missatges d’un dels grups',
        'Donar per autoritzats els fragments perquè els dos equips en publiquen',
      ],
      [
        'Conservar les dues posicions i recordar el dret a discrepar',
        'Eliminar les aportacions que han rebut menys suports',
        'Limitar les intervencions a qui defensa l’ampliació',
      ],
    ],
    [
      'Proposa una mediació',
      'Recull els dos interessos i concreta un procediment, una responsabilitat i un moment de revisió.',
      [
        'Comparar el repartiment de franges i pactar una rotació de prova',
        'Mantenir el calendari sense examinar els torns',
        'Sotmetre la burla a votació i arxivar la discrepància',
      ],
      [
        'Revisar els crèdits amb les dues entitats en un espai restringit i consensuar el peu',
        'Triar l’autoria que tingui més comentaris',
        'Publicar el peu provisional sense revisar la contribució de cadascú',
      ],
      [
        'Assajar horaris diferenciats i recollir el retorn d’activitats i descans',
        'Recollir només el nombre de visites a la tarda',
        'Fixar un únic horari abans d’escoltar les dues parts',
      ],
    ],
  ),
  '4.5.2': station(
    'En la campanya de la Samira cada recurs té una fitxa d’origen. Llegeix la llicència de la versió que utilitzes, identifica la transformació i comprova si la pots difondre en aquell canal. Si el web canvia, conserva l’evidència dels permisos de la còpia obtinguda i revisa la nova versió per separat.',
    [
      'L’entitat vol que tothom adapti una infografia amb reconeixement, també per a usos comercials, sense exigir la mateixa llicència. La font és CC BY 4.0 i l’equip pot obrir les il·lustracions que ha creat.',
      'El col·lectiu vol difondre una adaptació d’una fitxa CC BY-SA 4.0 conservant les mateixes condicions en les adaptacions. Ha creat un diagrama propi i té autorització de totes les coautories.',
      'La campanya exigeix que es puguin redistribuir els seus originals amb crèdit, sense difondre’n adaptacions. Vol traduir i publicar una guia externa amb CC BY-ND 4.0, però no hi ha cap altre permís. També té un text íntegrament propi autoritzat.',
    ],
    [
      'Relaciona finalitat i llicència',
      'BY exigeix reconeixement. SA incorpora condicions de compartició de les adaptacions. ND limita la difusió de versions adaptades i no és una llicència oberta per a remescles.',
      ['CC BY 4.0', 'CC BY-NC 4.0', 'CC BY-SA 4.0'],
      ['CC BY-SA 4.0', 'CC BY 4.0', 'CC BY-ND 4.0'],
      ['CC BY-ND 4.0', 'CC BY-SA 4.0', 'CC BY 4.0'],
    ],
    [
      'Comprova la publicació prevista',
      'Una adaptació necessita permís per difondre-la. Mantén identificació de la font, enllaç a la llicència i indicació dels canvis quan correspongui.',
      [
        'Adaptar amb crèdit i indicació de canvis sense imposar una clàusula SA',
        'Exigir compartir igual i prohibir ús comercial',
        'Ometre l’autoria si es canvien els colors',
      ],
      [
        'Acreditar i distribuir l’adaptació amb la mateixa BY-SA prevista',
        'Substituir la condició de compartir igual per una prohibició comercial',
        'Publicar amb atribució però sense respectar la condició SA',
      ],
      [
        'Obtenir autorització addicional per publicar la traducció o substituir la guia',
        'Publicar la traducció només amb un avís de canvis',
        'Considerar que traduir equival a distribuir la guia intacta',
      ],
    ],
    [
      'Delimita els materials propis',
      'Pots oferir permisos sobre drets que controles. No estenguis la llicència del conjunt a elements aliens sense comprovar-los individualment.',
      [
        'Publicar les il·lustracions originals amb atribució',
        'Publicar els gràfics amb prohibició d’ús comercial',
        'Impedir que les il·lustracions es modifiquin',
      ],
      [
        'Incorporar el diagrama coautoritzat a la fitxa compartida en igualtat de condicions',
        'Eliminar els crèdits dels coautors en afegir el diagrama',
        'Exigir que la fitxa adaptada es distribueixi sense més canvis',
      ],
      [
        'Distribuir el text propi íntegre i separar el document extern',
        'Estendre el permís del text propi a la traducció aliena',
        'Presentar la guia externa com si també fos de la campanya',
      ],
    ],
  ),
  '4.5.5': station(
    'El fòrum ordena per interaccions i mostra primer una discussió polèmica. Quedar al capdamunt no vol dir tenir més suport. Contrasta altres ordres, explica la moderació i posa un enllaç al canal on les propostes es poden registrar formalment.',
    [
      'Circula una data falsa del ple al canal més comentat. La plataforma municipal admet preguntes fins dijous i dona un número de registre. El mur es classifica per nombre de respostes.',
      'Una proposta de rampa queda invisible perquè els perfils només reben publicacions dels contactes. El portal del barri permet presentar millores amb ubicació i descripció. Un comentari inicial ha confós l’entrada del carrer de dalt amb la de baix.',
      'El resum d’un debat elabora recomanacions amb IA a partir de reaccions recents. Una idea presentada dilluns queda fora de la llista de divendres. El procés oficial permet esmenes fins al tancament amb referència a la proposta inicial.',
    ],
    [
      'Aconsella una intervenció responsable',
      'Abans de donar visibilitat a un contingut comprova el fet principal, evita exposar persones i identifica l’espai útil per a la decisió.',
      [
        'Enllaçar la convocatòria vigent sense amplificar el missatge erroni',
        'Copiar la data falsa a tots els grups per preguntar si és correcta',
        'Triar la data del missatge més compartit',
      ],
      [
        'Difondre la necessitat de l’accés amb una imatge sense persones identificables',
        'Reenviar la ubicació inicial sense comprovar l’accés',
        'Limitar l’avís als contactes que ja coneixen la proposta',
      ],
      [
        'Recuperar la proposta original i explicar que el resum automàtic és parcial',
        'Considerar que la idea de dilluns s’ha retirat',
        'Difondre la llista automàtica com a acta definitiva',
      ],
    ],
    [
      'Guia una aportació formal',
      'El canal de conversa i el de participació poden ser diferents. Identifica els camps necessaris i comprova que l’aportació consti al procés.',
      [
        'Enviar la pregunta dins de termini i conservar la referència de registre',
        'Publicar la pregunta només al mur',
        'Enviar-la divendres i conservar la captura del mur',
      ],
      [
        'Obrir una proposta de millora amb punt exacte i descripció de la barrera',
        'Escriure una opinió general sense identificar l’entrada',
        'Marcar només el centre del barri sense descriure la barrera',
      ],
      [
        'Presentar l’esmena vinculada al codi de la idea de dilluns',
        'Obrir un fil sense vincle a la proposta inicial',
        'Afegir reaccions quan ja hagi acabat el termini',
      ],
    ],
    [
      'Rectifica de manera verificable',
      'Assenyala què has corregit, amb quina evidència i quan. Preserva les opinions divergents si compleixen les normes.',
      [
        'Fixar la data correcta, la font del ple i l’hora de rectificació',
        'Esborrar el text sense indicar quina data és correcta',
        'Corregir l’hora del comentari sense citar la convocatòria',
      ],
      [
        'Corregir l’accés al mapa i demanar verificació a qui hi passa',
        'Substituir l’adreça només en el títol i deixar el punt antic',
        'Eliminar el mapa sense identificar quina entrada es demana',
      ],
      [
        'Afegir la contribució omesa al resum i documentar la revisió humana',
        'Repetir el resum amb les mateixes reaccions recents',
        'Afegir una idea nova sense contrastar el registre de dilluns',
      ],
    ],
    [
      'Explica la selecció algorítmica',
      'Un sistema que prioritza reaccions, xarxes de contactes o novetat pot fer invisibles altres aportacions. Compara amb una llista completa del període.',
      [
        'El debat intens empeny la data falsa cap amunt sense fer-la certa',
        'Una notícia puja perquè l’ha validat l’ajuntament',
        'La primera posició demostra que és la data més recent',
      ],
      [
        'Els cercles de contactes limiten la descoberta fora del grup inicial',
        'La manca de visites demostra que la rampa és innecessària',
        'Tots els perfils reben la mateixa selecció de continguts',
      ],
      [
        'El pes de la recència desplaça idees antigues tot i ser pertinents',
        'La IA ha comprovat que la proposta ja està resolta',
        'Totes les dates tenen el mateix pes en la selecció',
      ],
    ],
  ),
};
