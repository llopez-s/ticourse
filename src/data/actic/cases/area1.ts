import { station } from './station';

export const area1 = {
  '1.1.1': station(
    'La Laia escriu «lectura» i rep notícies sobre clubs de novel·la. En demanar «préstec domiciliari» al camp de títol del portal estadístic i fixar municipi i any, en queden tres sèries. Copia els filtres, la data de consulta i l’enllaç permanent. Una altra seu pot reproduir la cerca i detectar si la taula canvia.',
    [
      'Necessites préstecs infantils de 2025 només de Riu Clar. El cercador general barreja entitats i anuncis. El portal local permet filtrar per barri, any i edat, i ofereix un enllaç permanent.',
      'Cal trobar actes anteriors a 1980 que parlin de sales de lectura. El portal actual comença el 2000. L’hemeroteca té text complet i permet descarregar la llista de resultats, però no guarda filtres a l’URL.',
      'Voleu saber quan surt una nova edició de l’estudi català d’hàbits lectors. El catàleg d’estudis permet seguir una sèrie per identificador. El títol canvia cada any.',
    ],
    [
      'Delimita els resultats',
      'L’abast pot ser territorial, cronològic o una sèrie. El filtre ha d’excloure material que no pugui respondre la pregunta.',
      [
        'Àrea infantil, barri i exercici exacte',
        'Barri i any sense limitar la franja d’edat',
        'Infantil de tota la ciutat dins del 2025',
      ],
      [
        'Frase «sala de lectura», variants en plural i data límit',
        '«Sala de lectura» només al títol, sense data',
        '«Lectura» a qualsevol camp des de 1980',
      ],
      [
        'Identificador de la col·lecció, totes les edicions',
        'Títol exacte de l’edició de 2025',
        'Identificador bibliogràfic d’un volum concret',
      ],
    ],
    [
      'Tria el punt d’accés',
      'La cobertura i la unitat d’indexació decideixen quina eina és adequada. Comprova els anys i els camps abans de descartar cap resultat.',
      [
        'Portal de dades amb desglossament territorial',
        'Cercador general ordenat per rellevància',
        'Informe municipal agregat per províncies',
      ],
      [
        'Hemeroteca amb fons històric digitalitzat',
        'Cercador del portal actual limitat a actes',
        'Índex dels titulars de l’última dècada',
      ],
      [
        'Catàleg amb seguiment de publicacions seriades',
        'Repositori tancat d’una edició de l’estudi',
        'Índex anual de notícies de cada biblioteca',
      ],
    ],
    [
      'Prepara el seguiment',
      'Prova en una finestra nova si es recuperen els mateixos filtres. Un resultat exportat fixa una versió i una subscripció avisa de novetats.',
      [
        'Desar URL permanent, criteris i data de tall',
        'Copiar l’adreça de la portada i l’any',
        'Guardar només la primera pantalla de resultats',
      ],
      [
        'Anotar l’expressió i l’interval i annexar l’exportació datada',
        'Compartir la URL de la sessió actual',
        'Exportar el recompte sense consulta ni interval',
      ],
      [
        'Activar un avís de sèrie i documentar-ne l’identificador',
        'Subscriure’s al títol exacte de l’edició actual',
        'Desar el PDF de l’any amb una data de lectura',
      ],
    ],
  ),
  '1.1.3': station(
    'Una estadística de 3.600 préstecs pot descriure 900 lectors. Si busques persones, cal una sèrie que compti cada persona una vegada durant el període. Obre la metodologia, comprova qui ha recollit les dades i identifica si exclou algú.',
    [
      'La biblioteca vol comptar lectors diferents amb carnet que han fet almenys un préstec aquest trimestre. El consorci publica un registre trimestral revisat. Les persones sense carnet no hi apareixen.',
      'Un informe ha d’estimar quantes persones del municipi llegeixen també fora de la biblioteca. L’institut d’estadística acaba de publicar una enquesta amb mostra, ponderacions i marge d’error.',
      'Vols descriure com varia l’ús de la sala cada hora aquesta setmana. Els sensors publiquen entrades per hora, poden registrar reentrades i dimecres no han funcionat entre les 16 i les 17.',
    ],
    [
      'Localitza la sèrie',
      'Una persona, una resposta ponderada i una entrada són unitats diferents. Cerca la que correspon a la pregunta i verifica l’interval.',
      [
        'Usuaris actius únics del consorci',
        'Total trimestral de préstecs dels carnets',
        'Carnets donats d’alta durant el trimestre',
      ],
      [
        'Enquesta d’hàbits de lectura de la població resident',
        'Persones que han retirat llibres del servei municipal',
        'Lectures declarades en una xarxa social de lectors',
      ],
      [
        'Recompte horari dels accessos de l’equipament',
        'Resum diari d’usuaris únics',
        'Reserves setmanals de llocs de lectura',
      ],
    ],
    [
      'Completa la nota de qualitat',
      'Anota el responsable, la cobertura temporal i el biaix que queda. L’autoritat de la font no elimina aquestes limitacions.',
      [
        'Consorci, trimestre tancat, cobertura restringida a carnets actius',
        'Consorci, tots els veïns, trimestre tancat',
        'Registre de carnets, recompte anual sense restriccions',
      ],
      [
        'Institut, edició vigent, incertesa del mostreig i no resposta',
        'Institut, recompte exhaustiu, sense incertesa',
        'Mostra voluntària sense ajustar per població',
      ],
      [
        'Servei de sensors, setmana actual, reentrades i buit de mesura',
        'Sensors, usuaris diferents i cap franja sense dades',
        'Sensors, dimecres sense visites de 16 a 17 h',
      ],
    ],
  ),
  '1.1.5': station(
    'Una companya rep «Tothom prefereix llegir en paper» com a conclusió automàtica. Li mostres que 18 respostes de 30 només descriuen les respostes obtingudes. Demaneu a l’assistent una taula que vinculi cada afirmació amb un passatge i obriu junts els originals. Traieu del text el que no podeu verificar.',
    [
      'La companya només troba botigues quan investiga el preu del préstec digital. Hi ha un plec públic. La IA afirma que el proveïdor és «el més econòmic» sense comparar alternatives.',
      'Cercant l’abandonament lector en adolescents no apareix cap resultat perquè el descriptor oficial és «joves». Una IA atribueix un 32 % a una pàgina concreta d’una enquesta.',
      'Dos articles d’opinió afirmen que un club ha millorat «molt» la comprensió. No tens puntuacions. Necessites estudis amb una mesura abans i després, tant favorables com desfavorables.',
    ],
    [
      'Ajusta la cerca',
      'Diagnostica si el problema és excés comercial, vocabulari o biaix de la pregunta. Canviar de tècnica ha de resoldre el problema concret.',
      [
        'Restringir a contractació pública i codi d’expedient',
        'Comparar tarifes de botigues per descàrrega',
        'Buscar la marca i ordenar per preu',
      ],
      [
        'Combinar sinònims i descriptor controlat de població',
        'Mantenir «adolescents» com a única frase exacta',
        'Afegir «joves» amb un I que obligui a trobar tots dos termes',
      ],
      [
        'Cercar avaluacions pretest i posttest sense filtrar pel signe',
        'Afegir «èxit» com a descriptor obligatori',
        'Limitar la cerca a enquestes de satisfacció finals',
      ],
    ],
    [
      'Reformula i comprova la petició a la IA',
      'Dona una tasca delimitada i demana que assenyali buits. Comprova al document original l’evidència exacta que necessites.',
      [
        '«Extreu cost i unitat de cada lot del plec». Revisar-los a l’expedient',
        '«Ordena els preus de les botigues». Comparar el primer amb el plec',
        '«Confirma que és el més econòmic». Demanar tres respostes',
      ],
      [
        '«Identifica la pregunta i la base del 32 %». Recalcular a la taula original',
        '«Repeteix el càlcul». Acceptar-lo si torna a donar el 32 %',
        '«Resumeix la pàgina». Comprovar només el títol de l’estudi',
      ],
      [
        '«Separa estudis amb mesures prèvies i finals». Verificar els mètodes',
        '«Llista les millores més grans». Llegir-ne els titulars',
        '«Estima la millora mitjana a partir dels dos articles»',
      ],
    ],
    [
      'Redacta el comentari',
      'Una valoració necessita comparador i criteri. Una xifra amb denominador és contrastable, encara que pugui ser falsa.',
      [
        'El superlatiu exigeix costos comparables dels altres proveïdors',
        'Un plec públic certifica que el cost és el més baix',
        'El preu per lot és suficient encara que variï el volum',
      ],
      [
        'La proporció es pot contrastar si coincideixen mostra, grup i pregunta',
        'La pàgina citada ja valida la xifra del 32 %',
        'Que aparegui la mateixa xifra en un altre grup la confirma',
      ],
      [
        'El judici de millora encara no està sustentat amb puntuacions',
        'Dos testimonis coincidents permeten quantificar l’efecte',
        'L’absència de puntuacions demostra que el club no ha funcionat',
      ],
    ],
    [
      'Deixa un exemple repetible',
      'Una guia operativa conté els passos, els camps i un resultat que una altra persona pugui validar.',
      [
        'Model de fitxa de lot amb cost unitari i enllaç al plec',
        'Llista de noms comercials amb els preus totals',
        'Captura del primer lot sense unitat ni enllaç',
      ],
      [
        'Glossari de descriptors i exemple de recàlcul d’una proporció',
        'Llista de resultats sense les expressions de cerca',
        'Captura del 32 % sense base de càlcul',
      ],
      [
        'Plantilla de comparació d’instruments, moments i grup de contrast',
        'Recull de titulars favorables amb les dates',
        'Taula de puntuacions finals sense mesura d’inici',
      ],
    ],
  ),
  '1.1.6': station(
    'Si un titular diu «La lectura es duplica» i la fitxa passa de 2 a 4 clubs, s’ha duplicat el nombre de clubs. Encara no sabem res sobre hores de lectura. Conserva el titular com a exemple, enllaça les dues versions i descriu l’error amb la unitat original.',
    [
      'Un fullet diu «Èxit sense precedents, 900 participants». L’esborrany mensual compta 900 inscripcions i el tancament, 610 assistències. Avalua presència real. El balanç es tanca l’últim dia de cada mes.',
      '«Un de cada dos veïns hi dona suport», diu una campanya. Van contestar 40 persones de les 400 convidades i 20 hi van votar a favor. La consulta continua oberta fins divendres.',
      'Una nota anuncia «Retallada del 50 %» comparant els 200 préstecs d’un any sencer amb els 100 del primer semestre següent. El portal es revisa cada sis mesos i disposa de valors semestrals.',
    ],
    [
      'Localitza l’origen de la discrepància',
      'Comprova successivament definició, denominador i finestra temporal. Conserva els dos originals per justificar el diagnòstic.',
      [
        'Comparar els estats d’alta i de presència al registre',
        'Sumar les llistes de reserves i assistències',
        'Comprovar només la data d’impressió del fullet',
      ],
      [
        'Distingir les respostes rebudes del nombre d’invitacions',
        'Comptar invitacions retornades com a vots negatius',
        'Contrastar únicament els vots a favor i en contra',
      ],
      [
        'Contrastar les dates inicial i final dels dos totals',
        'Comprovar que 100 és la meitat de 200',
        'Comparar només la data de publicació de les notes',
      ],
    ],
    [
      'Assenyala la prova clau a l’equip',
      'La dada útil és la que respon a la pregunta de l’equip. Una font pot ser correcta però mesurar una altra cosa.',
      [
        'Full de presència validat per l’organització',
        'Llista ordenada de les inscripcions inicials',
        'Informe de places ofertes per sessió',
      ],
      [
        'Fitxa de participació i cobertura de la consulta',
        'Gràfic de percentatges sense nombre de respostes',
        'Total d’invitacions sense seguiment de la participació',
      ],
      [
        'Taules de la mateixa font amb períodes equivalents',
        'Nota de premsa amb totals arrodonits',
        'Dues fonts amb definicions diferents de préstec',
      ],
    ],
    [
      'Programa la propera revisió',
      'Tria el moment en què la informació pot canviar i assigna un responsable. La vigència depèn del calendari de la font.',
      [
        'Tancament mensual, amb avís a coordinació',
        'El dia que s’obrin les inscripcions',
        'El primer dilluns de cada mes abans de tancar dades',
      ],
      [
        'L’endemà de tancar la votació, amb revisió de la mostra',
        'Divendres al matí abans dels darrers vots',
        'Quan s’arribi al primer 50 % favorable',
      ],
      [
        'Publicació semestral i actualització de la sèrie',
        'Cada mes calculant una estimació com si fos definitiva',
        'En canviar de curs, sense mirar si hi ha dades noves',
      ],
    ],
    [
      'Decideix què publicar',
      'Si les bases no són comparables, explicita les limitacions o refés el càlcul. Elimina la conclusió que la font no permet.',
      [
        '610 assistències i 900 inscripcions en camps separats',
        '900 assistents, dels quals 610 confirmats',
        '1.510 participacions entre inscrits i presents',
      ],
      [
        '20 de 40 respostes favorables, participació del 10 %',
        '50 % del veïnat favorable',
        '20 vots favorables i 380 contraris',
      ],
      [
        'Els dos primers semestres quan siguin disponibles',
        'Una caiguda interanual confirmada del 50 %',
        '200 préstecs anuals nous extrapolant el primer semestre sense avisar',
      ],
    ],
    [
      'Explica la intenció possible del titular',
      'Explica l’efecte de la selecció interessada sense atribuir motivacions com a fets demostrats.',
      [
        'Infla l’abast fent passar reserves per presència',
        'Mostra la proporció real d’ocupació',
        'Destaca la fidelització de 900 participants diferents',
      ],
      [
        'Generalitza el suport d’una minoria que ha respost',
        'Mesura el suport sobre el cens complet',
        'Atribueix un vot negatiu als qui no han respost',
      ],
      [
        'Pot crear alarma oposant una fracció temporal a un any complet',
        'Mostra el descens entre dos períodes iguals',
        'Demostra que s’ha reduït el pressupost a la meitat',
      ],
    ],
  ),
  '1.2.1': station(
    'Si dues seus desen «programa_final.pdf», en ajuntar-les desapareix l’origen. Crea un identificador de projecte, afegeix la seu, usa dates ordenables i guarda les versions de treball en un lloc diferent de la còpia aprovada. Prova que una altra persona pugui trobar el fitxer correcte.',
    [
      'Les seus Nord i Sud fan el mateix projecte L07. El primer criteri de consulta és el projecte i després la seu. Cal lliurar la tercera versió encara en revisió de Nord.',
      'La xarxa rep memòries de cada any. L’auditoria consulta un exercici sencer i només vol documents signats. Arriba la versió aprovada de Sud de 2025.',
      'La fonoteca rep l’original i la transcripció de cada entrevista. Les cerques comencen pel codi E24. Arriba una nova transcripció provisional que s’ha de poder comparar amb l’àudio mestre.',
    ],
    [
      'Defineix el primer nivell',
      'El primer camp ha de reduir els candidats segons la consulta més freqüent. Una mateixa peça pot aparèixer en altres vistes sense duplicar l’original.',
      ['Projecte, seu i fase', 'Seu, fase i projecte', 'Fase, any i projecte'],
      [
        'Any comptable, seu i tipus de document',
        'Seu, any i número d’entrada',
        'Tipus de fitxer i estat de signatura',
      ],
      [
        'Identificador d’entrevista i tipus de representació',
        'Format de fitxer, locutor i data',
        'Carpeta general de transcripcions per autor',
      ],
    ],
    [
      'Assigna l’estat',
      'Una versió de treball canvia. Una versió aprovada s’ha de poder citar sense que se’n modifiqui el contingut. Un derivat remet al mestre.',
      [
        'Espai de revisió amb historial i comentaris',
        'Publicació definitiva per a totes dues seus',
        'Substitució de la segona versió sense guardar-la',
      ],
      [
        'Repositori definitiu en lectura amb evidència d’aprovació',
        'Carpeta de treball oberta a noves revisions',
        'Bústia de recepció amb eliminació automàtica',
      ],
      [
        'Derivats en revisió connectats al mestre preservat',
        'Substituir l’àudio per la transcripció més recent',
        'Transcripció definitiva sense relació amb l’enregistrament',
      ],
    ],
    [
      'Mostra un nom a l’equip',
      'Un nom estable evita «finalíssim». Combina identificador, context i estat per distingir objectes que podrien col·lidir.',
      ['L07_NORD_esborrany_v03.odt', 'L07_NORD_aprovat_v03.odt', 'L07_SUD_revisio_v03.odt'],
      ['2025_SUD_memoria_signada.pdf', '2025_SUD_memoria_pendent.odt', '2024_SUD_memoria_signada.pdf'],
      ['E24_transcripcio_revisio_v02.txt', 'E24_audio_mestre_v02.txt', 'E24_transcripcio_definitiva_v02.txt'],
    ],
  ),
  '1.2.5': station(
    'Un sol llibre pot tenir molts préstecs. Assigna una clau estable a cada exemplar, no al títol. Desa aquesta clau en cada préstec i activa la comprovació que existeixi. Comptar files abans i després d’una importació detecta pèrdues, però cal revisar també duplicats i dates.',
    [
      'Dues còpies de «Camins» comparteixen ISBN. Cal llistar les encara no retornades de la seu Est. Un codi d’exemplar desconegut i una devolució anterior a la sortida s’han colat a l’arxiu.',
      'Una obra té diverses edicions i cada edició pot tenir diversos exemplars. Vols veure totes les edicions en català des del 2020. Hi ha un exemplar que remet a una edició absent i dos registres amb la mateixa clau d’edició.',
      'Un préstec pot tenir renovacions successives. Busca les segones renovacions dels préstecs encara oberts. Hi ha una renovació òrfena i dues línies que diuen ser la primera del mateix préstec.',
    ],
    [
      'Vincula les taules',
      'Tria la clau del registre pare al qual apunta cada detall. La clau no pot variar quan canvia el títol ni quan s’ordena la taula.',
      ['Exemplar.id → Préstec.exemplar', 'Obra.ISBN → Préstec.exemplar', 'Exemplar.títol → Préstec.id'],
      ['Edició.id → Exemplar.edició', 'Obra.id → Exemplar.edició', 'Edició.any → Exemplar.id'],
      ['Préstec.id → Renovació.préstec', 'Exemplar.id → Renovació.préstec', 'Préstec.id → Renovació.ordinal'],
    ],
    [
      'Construeix el filtre',
      'Per exigir dues condicions simultànies, uneix-les amb I. Una data de retorn absent indica préstec obert en aquest catàleg.',
      ['Seu Est I retorn sense informar', 'Seu Est O retorn sense informar', 'Seu Est I retorn informat'],
      [
        'Llengua català I any igual o superior a 2020',
        'Català I any superior a 2020',
        'Català O any igual o superior a 2020',
      ],
      ['Número 2 I préstec sense retorn', 'Número 2 O préstec sense retorn', 'Número 2 I préstec retornat'],
    ],
    [
      'Valida la referència',
      'La integritat referencial rebutja la fila dependent si no existeix el registre pare. Resol l’excepció a l’àrea d’importació abans de publicar.',
      [
        'Revisar el préstec fins a localitzar-ne l’exemplar',
        'Relacionar-lo amb la primera còpia del mateix ISBN',
        'Crear una còpia activa sense validar la seu',
      ],
      [
        'Retenir la còpia que no té una edició identificada',
        'Crear una edició buida amb la primera data disponible',
        'Relacionar la còpia amb l’última edició del títol',
      ],
      [
        'Separar la renovació fins a recuperar el préstec',
        'Associar-la al préstec més recent de la persona',
        'Assignar-la al primer préstec amb data coincident',
      ],
    ],
    [
      'Afegeix la segona restricció',
      'Comprova la coherència temporal i la unicitat al nivell adequat. Una combinació de camps també pot actuar com a clau.',
      [
        'Retorn igual o posterior a la sortida, o buit',
        'Retorn obligatori per a tots els registres',
        'Sortida posterior al retorn si hi ha dues dates',
      ],
      [
        'Identificador d’edició únic abans de la càrrega',
        'Títol de l’obra únic a tota la taula d’edicions',
        'Clau duplicable si la llengua és diferent',
      ],
      [
        'Parella préstec i ordinal de renovació única',
        'Ordinal únic a tota la taula de renovacions',
        'Només una renovació per codi de préstec',
      ],
    ],
  ),
  '1.2.6': station(
    'Crea una carpeta de proves amb tres fitxes fictícies. Entra a la vista de cada rol i comprova quines accions s’accepten i quines es rebutgen. Registra qui pot editar, qui pot proposar canvis i com es recupera una versió.',
    [
      'El voluntariat detecta errades i la persona responsable decideix quines correccions aplica. Els exemplars originals han de quedar intactes.',
      'Dues catalogadores treballaran alhora a la mateixa fitxa editable. Els visitants només han de poder llegir l’última versió aprovada.',
      'La segona seu publicarà cada divendres una selecció revisada. Fins a l’autorització de la coordinadora el personal en pràctiques només ha de veure els materials assignats al seu grup.',
    ],
    [
      'Configura els rols',
      'Separa consulta, proposta, edició i publicació. Comprova els permisos heretats amb una identitat de prova de cada grup.',
      [
        'Comentaris del voluntariat i edició de la responsable',
        'Edició del voluntariat i validació posterior',
        'Només lectura per al voluntariat sense canal de propostes',
      ],
      [
        'Coedició interna i vista pública de lectura del document aprovat',
        'Una editora i una revisora amb permís de lectura',
        'Coedició interna i accés públic al document viu',
      ],
      [
        'Accés per grup de pràctiques i publicació reservada a coordinació',
        'Carpeta única per a tots els grups de pràctiques',
        'Permís de publicació de cada grup en acabar la seva part',
      ],
    ],
    [
      'Dissenya una prova i un criteri d’èxit',
      'Una prova ha d’incloure una operació permesa i una de prohibida. Desa l’estat abans i després per poder comparar-los.',
      [
        'Es pot suggerir una correcció però no reescriure l’original',
        'El voluntariat pot aplicar la correcció directament',
        'La responsable obre el document però no es prova el rol de voluntariat',
      ],
      [
        'Dues edicions compatibles conviuen i l’esborrany no és públic',
        'Les catalogadores poden desar còpies independents',
        'Un visitant veu immediatament l’últim canvi intern',
      ],
      [
        'El grup no veu encàrrecs aliens i només l’aprovació obre la selecció',
        'L’accés funciona des del compte de coordinació',
        'El grup pot fer pública la selecció si és divendres',
      ],
    ],
  ),
  '1.2.7': station(
    'Al traspàs, una drecera a l’escriptori de l’autora deixa de funcionar. Refés el recorregut des d’un compte nou, descriu el lloc d’origen i les dependències i mantén una equivalència temporal dels noms antics.',
    [
      'El personal consulta cada dia préstecs vençuts. El tauler es basa en una consulta a una taula compartida i l’etiqueta «fora de termini» s’ha substituït per «vençut».',
      'El personal d’una altra seu obre les portades des d’un catàleg importat. Els enllaços absoluts apunten al disc d’una persona. La categoria «material gràfic» ara es divideix en il·lustració i fotografia.',
      'La sala d’estudi rep diàriament l’informe d’ocupació per correu. La tasca automàtica depèn d’un compte personal i les sales A i B han passat a ser una única sala Gran.',
    ],
    [
      'Escurça l’accés',
      'Una vista desada, un enllaç estable o una tramesa programada resolen necessitats diferents. Prova el camí des de la nova seu.',
      [
        'Vista compartida amb el filtre de venciment',
        'Exportació estàtica de tots els préstecs del mes',
        'Accés directe a la taula sencera sense filtre',
      ],
      [
        'Accés a la portada des de cada fitxa mitjançant una ruta compartida',
        'Drecera al disc personal que conté les portades',
        'Carpeta de portades sense relació amb les fitxes',
      ],
      [
        'Enviament programat del resum a la llista de la sala',
        'Drecera a l’informe a l’ordinador de l’autor',
        'Reenviament manual setmanal del correu rebut',
      ],
    ],
    [
      'Documenta les dependències',
      'Una dependència és qualsevol peça sense la qual la consulta deixa de funcionar. Indica responsable, permisos i prova de recuperació.',
      [
        'Taula d’origen, camps, filtre i permisos de consulta',
        'Nom i posició de la icona del tauler',
        'Data de l’última exportació i color de la vista',
      ],
      [
        'Carpeta comuna, rutes relatives i noms de recursos',
        'Unitat de disc personal i nom de qui la va crear',
        'Nom del catàleg sense les ubicacions de les imatges',
      ],
      [
        'Programador, identitat de servei autoritzada i llista de distribució',
        'Contrasenya d’una persona i avís al seu correu',
        'Assumpte del missatge i hora, sense compte d’execució',
      ],
    ],
    [
      'Explica la migració',
      'Una equivalència directa permet redirigir. Una divisió requereix revisar casos. Una fusió ha de conservar l’origen històric.',
      [
        'Substitució d’una etiqueta per una d’equivalent',
        'Conservar dues categories actives per al mateix venciment',
        'Eliminar els préstecs amb l’etiqueta antiga',
      ],
      [
        'Revisió de cada imatge per assignar una de dues classes',
        'Assignar «fotografia» a tot el material gràfic',
        'Canviar el nom de totes dues classes per un terme genèric',
      ],
      [
        'Taula de correspondència amb data de fusió i noms anteriors',
        'Canviar totes les dades històriques a Gran i perdre l’origen',
        'Conservar tres sales actives i sumar-ne l’ocupació',
      ],
    ],
  ),
  '1.3.3': station(
    'La biblioteca té 20 places i 26 peticions. Si només mostres el 100 % d’ocupació amagues sis peticions. Posa les dues magnituds amb la mateixa unitat i escala. El zero significa que hi ha hagut mesura i cap reserva. Un guió pot indicar que falta el registre.',
    [
      'A l’abril, el club de còmic té 18 peticions i 12 places al matí, i 12 peticions i 12 places a la tarda. Un tercer torn no ha enviat les dades. Compara torns.',
      'Seguiu el taller de ràdio de gener a juny, sempre amb 15 places. Falta el mes de març i les sol·licituds pugen a 21 al juny. Vols detectar quan s’ha superat la capacitat.',
      'Cal repartir els espais dels tallers de maig segons espera i assistència confirmada. La taula conté 8 confirmats i 2 en espera a poesia, 10 i 0 a dansa. Els estats són excloents.',
    ],
    [
      'Filtra la taula d’origen',
      'Defineix quin camp mantens fix i quin és l’eix de comparació. Evita sumar franges o mesos aliens.',
      [
        'Abril i còmic, agrupat per torn',
        'Abril i tots els clubs, agrupats per franja',
        'Còmic de tot el trimestre amb total mensual',
      ],
      [
        'De gener a juny i ràdio, agrupat per mes',
        'Gener a juny, només mesos amb més de 15 peticions',
        'Tota la ràdio agregada en un trimestre',
      ],
      [
        'Maig, agrupat per taller i estat de reserva',
        'Maig, excloent totes les llistes d’espera',
        'Tallers i estats de tot l’any sense filtrar el mes',
      ],
    ],
    [
      'Tracta l’eix i els buits',
      'Una sèrie temporal ha de conservar l’ordre i les absències. Els recomptes comparats en barres surten de zero i mantenen una escala comuna.',
      [
        'Torns en categories amb la tercera marca «sense dades»',
        'Mantenir el tercer torn amb zero peticions',
        'Repartir el total conegut entre els tres torns',
      ],
      [
        'Calendari complet amb discontinuïtat visible al març',
        'Unir febrer i abril amb una línia contínua',
        'Omplir el març amb zero sol·licituds',
      ],
      [
        'Unitats absolutes des de zero i espera nul·la explícita a dansa',
        'Treure el taller de dansa perquè no té espera',
        'Començar l’eix a vuit per destacar les diferències',
      ],
    ],
    [
      'Escull el gràfic',
      'Les barres agrupades comparen magnituds per categoria. Una línia mostra evolució. L’apilament serveix quan la suma de parts té sentit.',
      [
        'Parelles de barres de places i peticions per franja',
        'Sectors amb la suma de peticions i places',
        'Línia del total mensual de peticions',
      ],
      [
        'Línia de peticions i referència horitzontal de 15',
        'Gràfic de sectors amb el pes de cada mes',
        'Barres apilant la capacitat sobre les peticions',
      ],
      [
        'Barres apilades de confirmats i llista d’espera',
        'Barres del total de sol·licituds sense separar estats',
        'Dues línies temporals acumulades sense distingir tallers',
      ],
    ],
  ),
  '1.3.4': station(
    'El portal registra 120 inicis i 90 finals de formulari en sessions diferents. La pèrdua és de 30 sobre 120, és a dir, el 25 %. Abans d’afegir el lot de demà comprova si la interfície envia només canvis o una còpia completa. Repetir una càrrega no ha de duplicar el resultat.',
    [
      'Cada sessió té un codi com 004. Les reserves l’exporten com a text de tres dígits. En mòbil hi ha 80 inicis i 60 finals, i en ordinador 20 i 18. L’API envia tot el dia de nou cada vespre.',
      'Les dues eines compten el mateix taller però una usa el codi nou i l’altra l’antic. Públic nou, 50 inicis i 40 finals. Públic habitual, 100 i 60. L’API ofereix canvis des de l’última marca temporal.',
      'Els sistemes comparteixen activitat i data, però un desa les dates locals i l’altre en UTC. Hi ha 30 inicis i 27 finals al matí i 70 i 63 a la tarda. Arriba una pàgina de dades cada hora amb un enllaç a la següent.',
    ],
    [
      'Prepara l’encreuament',
      'Alinea primer la representació del camp que fa de clau. Comprova amb dues files conegudes que cap registre hagi canviat de grup.',
      [
        'Llegir els codis com a text i conservar els zeros inicials',
        'Passar només la columna de reserves a nombre',
        'Afegir un zero a tots els codis rebuts',
      ],
      [
        'Aplicar una taula d’equivalències de codis de taller',
        'Comparar literalment el codi nou i l’antic',
        'Fer coincidir els tallers per ordre de fila',
      ],
      [
        'Convertir instants a una zona comuna abans d’agrupar per dia',
        'Retallar cada marca a data abans de convertir-la',
        'Sumar una hora fixa a totes les dates de l’any',
      ],
    ],
    [
      'Compara taxes de finalització',
      'Divideix els finals entre els inicis del mateix grup. Un total major de finals es pot deure només a un volum inicial més gran.',
      ['75 % davant del 90 %', '60 % davant del 18 %', '25 % davant del 10 %'],
      ['80 % davant del 60 %', '40 % davant del 60 %', '20 % davant del 40 %'],
      ['90 % en els dos grups', '27 % al matí i 63 % a la tarda', '30 % al matí i 70 % a la tarda'],
    ],
    [
      'Interpreta les pèrdues',
      'Les pèrdues absolutes i les taxes responen a preguntes diferents. Una diferència de taxes suggereix què investigar, sense demostrar-ne la causa.',
      [
        'La taxa de pèrdua és 15 punts més alta en mòbil',
        'El mòbil perd 18 punts percentuals més',
        'La taxa de pèrdua és més alta a l’ordinador',
      ],
      [
        'El públic habitual perd 20 punts més que el nou',
        'La diferència és de 30 punts percentuals',
        'El públic habitual perd una proporció menor perquè acaba més gent',
      ],
      [
        'Set pèrdues a la tarda i tres al matí amb la mateixa proporció',
        'La taxa de pèrdua de la tarda supera la del matí en quatre punts',
        'El matí perd tres persones de cada cent i la tarda set',
      ],
    ],
    [
      'Programa la importació simulada',
      'En una instantània substitueix el període. En un flux incremental avança el marcador només quan s’hagi desat el lot. En una consulta paginada recorre les pàgines fins al final.',
      [
        'Reemplaçar el lot diari després de validar-lo cada vespre',
        'Afegir cada lot sencer al de la nit anterior',
        'Esborrar el dia anterior abans de rebre i verificar el lot',
      ],
      [
        'Consultar els canvis, actualitzar per clau i desar el darrer instant confirmat',
        'Avançar la marca abans de comprovar si la càrrega s’ha completat',
        'Afegir cada canvi com si fos una sessió nova',
      ],
      [
        'Seguir la paginació cada hora i comprovar que no es dupliquin pàgines',
        'Importar només la primera pàgina de cada hora',
        'Rellegir cada hora totes les pàgines i concatenar els resultats',
      ],
    ],
  ),
  '1.3.6': station(
    'Una condició «demanda superior a 8» ha de donar silenci amb 7 i 8, i activar l’avís amb 9. Fes una prova de frontera. Si el límit varia, llegeix-lo de la cel·la corresponent i torna a calcular.',
    [
      'Una sessió té 12 places a la columna C i 14 peticions a la D. La demanda de cada fila s’ha de comparar amb les places del mateix torn.',
      'Dues aules comparteixen una capacitat màxima de 30 persones. Ara hi ha 14 i 16 peticions, a D2 i D3. Configura un sol avís per al conjunt.',
      'La sala pot oferir 20 places, però n’ha de reservar 3 per acompanyants. Hi ha 18 peticions ordinàries. C2 és la capacitat, D2 la demanda i E2 la reserva.',
    ],
    [
      'Configura la regla d’alerta',
      'Abans de comparar amb un signe superior estricte, calcula la capacitat real i quina unitat està sotmesa al límit. La igualtat no genera avís.',
      [
        'D2 > C2, activa per a aquest torn',
        'D2 > $C$2, fixant la capacitat per a tots els torns',
        'C2 > D2, inactiva amb 14',
      ],
      [
        'D2 + D3 > 30, queda inactiva',
        'D2 + D3 ≥ 30, activa just al límit',
        'D2 > 15 o D3 > 15, activa pel segon grup',
      ],
      ['D2 > C2 − E2, activa amb 18', 'D2 > C2, inactiva amb 18', 'D2 − E2 > C2, inactiva amb 18'],
    ],
  ),
  '1.3.7': station(
    'Tres sessions amb 8, 8 i 14 assistents fan una mitjana de 10. Si la primera tenia 10 places i la darrera 25, el volum sol no mostra l’aprofitament. Ensenya el filtre, els recomptes i les exclusions. Després demana a una companya que repeteixi l’anàlisi sense veure la resposta.',
    [
      'Compara dos torns de poesia d’abril. Un té 9/10 places ocupades i l’altre 10/20. Només hi ha una persona a la categoria «altres». La plantilla de maig té les mateixes columnes.',
      'El portal de maig barreja cancel·lacions i assistències a lectura. Una sessió té dues respostes de satisfacció i una altra en té quaranta. El mes vinent el camp estat es dirà situació. Una combinació d’edat i torn identifica un menor del grup.',
      'Al juny compares demanda per dia d’obertura entre dues seus. La primera obre 10 dies i la segona 25. Falta registrar un festiu. El juliol té un calendari nou i una seu amb una sola inscripció en tot el mes.',
    ],
    [
      'Ensenya a delimitar la mostra',
      'Abans de defensar una decisió, comprova files, cobertura i valors impossibles. Un filtre desat no garanteix que les dades siguin comparables.',
      [
        'Filtrar poesia i abril, validar capacitats i assistents per torn',
        'Tots els clubs d’abril amb places reservades',
        'Poesia de tot l’any amb les assistències d’abril',
      ],
      [
        'Filtrar lectura i presència efectiva, separar les baixes',
        'Incloure qui ha cancel·lat i donar-li la nota mínima',
        'Comptar tots els inscrits com si haguessin assistit',
      ],
      [
        'Creuar els dies oberts de juny amb el calendari i aclarir el festiu',
        'Usar els trenta dies de juny a les dues seus',
        'Treure el festiu de totes dues seus sense verificar el registre',
      ],
    ],
    [
      'Corregeix la mitjana',
      'Ponderar pels denominadors és adequat quan cada plaça, resposta o dia ha de pesar igual. Escriu què representa una observació.',
      [
        '19 de 30 places en lloc de la mitjana simple de 90 % i 50 %',
        '70 % com a mitjana dels dos torns',
        '95 % sobre la capacitat del torn més gran',
      ],
      [
        'Ponderar les valoracions per les 2 i 40 respostes',
        'Donar un 50 % de pes a cada sessió',
        'Ponderar pel nombre de places disponibles',
      ],
      [
        'Expressar la demanda per dia efectivament obert abans de comparar seus',
        'Comparar només la suma mensual de peticions',
        'Dividir la demanda de totes dues seus pels mateixos 25 dies',
      ],
    ],
    [
      'Fes una vista compartible',
      'Traure els noms és insuficient si un grup o la combinació de camps permet identificar algú. Comprova també què es pot deduir per diferència.',
      [
        'Agrupar categories petites i evitar totals que revelin el residu',
        'Amagar «altres» mantenint els totals i tota la resta',
        'Eliminar els noms i conservar la categoria amb una sola persona',
      ],
      [
        'Eliminar el creuament edat i torn i revisar possibles inferències',
        'Canviar el nom per un àlies mantenint edat i torn',
        'Publicar el detall de cada torn amb la data de naixement parcial',
      ],
      [
        'Presentar la zona agrupada sense detallar la seu gairebé buida',
        'Mostrar el total i totes les altres seus per separat',
        'Canviar el nom de la seu per un codi conservant l’únic registre',
      ],
    ],
    [
      'Facilita la repetició',
      'Indica què canvia entre execucions i deixa una comprovació independent amb una mostra. Separa els paràmetres de les fórmules.',
      [
        'Canviar el paràmetre de mes i contrastar un torn manualment',
        'Duplicar les xifres d’abril sota la capçalera de maig',
        'Canviar només el títol del gràfic',
      ],
      [
        'Actualitzar l’equivalència de la columna i recomptar les baixes',
        'Executar la consulta anterior i ignorar la columna que falta',
        'Canviar la capçalera sense comprovar com es codifiquen les baixes',
      ],
      [
        'Carregar el calendari vigent i validar el divisor de dies',
        'Mantenir els dies oberts de juny com a dada fixa',
        'Usar els dies naturals de juliol com a divisor',
      ],
    ],
  ),
};
