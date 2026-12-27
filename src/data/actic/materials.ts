import type { Mission } from './curriculum';

export type Resource = { name: string; body?: string };
interface Material {
  focus: string;
  first: string;
  again: string;
  why: string;
  solution: string;
  files: Resource[];
}

// Small, fixed teaching datasets. They never contain learner input.
// The binary workbook is distributed unchanged in public/actic.
export const materials: Record<string, Material> = {
  '1.1': {
    focus: '1.1.1',
    first:
      'Omple la fitxa de fonts. Comprova si es pot afirmar que al Port es va llegir un 50 % més el segon trimestre.',
    again:
      'A la Vall, comprova la frase «un 20 % més de persones». Desa la consulta, els filtres i el motiu pel qual descartes una dada.',
    why: 'Al Port es comparen 240 préstecs amb 160 persones, magnituds diferents. Per comptar persones cal comparar 168 amb 160. L’augment és del 5 % i la font no permet afirmar quant han llegit.',
    solution:
      'A la Vall, 108 respecte de 90 són un 20 % més de persones amb préstec. El butlletí cita 130 operacions. Desa la versió de la sèrie i la unitat per poder repetir la comprovació.',
    files: [
      {
        name: 'fonts.csv',
        body: `codi;document;lloc;trimestre;mesura;valor;edició
F1;Registre de sales;Port;T1;persones amb préstec;160;v2
F2;Resum de premsa;Port;T2;préstecs;240;v1
F3;Registre de sales;Port;T2;persones amb préstec;168;v2
F4;Registre de sales;Vall;T1;persones amb préstec;90;v2
F5;Butlletí;Vall;T2;préstecs;130;v1
F6;Registre de sales;Vall;T2;persones amb préstec;108;v2`,
      },
      {
        name: 'historial.txt',
        body: `Arxiu simulat de la biblioteca

Cerca inicial
"lectura" OR "préstecs"    32 documents
"Registre de sales" AND "persones amb préstec"    4 documents

Copia la fitxa per a cada seu
Data de consulta   ____
Consulta i filtres de lloc i període   ____
Codis de font, edició i autoritat   ____
Unitat i denominador   ____
Xifra contrastada   ____
Dada exclosa i motiu   ____
Conclusió i límit   ____`,
      },
    ],
  },
  '1.2': {
    focus: '1.2.5',
    first:
      'Importa el catàleg i els préstecs del lot 1. Conserva els zeros inicials. Crea una vista amb el títol de cada préstec i aparta els orfes.',
    again:
      'Afegeix els dos fitxers del lot 2, revisa els orfes i prepara una vista de consulta per a l’altra seu sense identificadors de lector.',
    why: 'Fes servir el codi d’exemplar com a text i clau única. Els exemplars 001 i 002 comparteixen títol. Dels quatre préstecs inicials, tres s’enllacen i P04 queda pendent.',
    solution:
      'El segon lot dona d’alta l’exemplar 008. Ara hi ha cinc préstecs vàlids i P06 pendent. Conserva’l per revisar el codi. La vista pública pot comptar préstecs per títol i excloure el camp lector.',
    files: [
      {
        name: 'llibres-1.csv',
        body: `exemplar;títol;seu
001;Riu amunt;Est
002;Riu amunt;Oest
005;Nits d’estiu;Oest`,
      },
      {
        name: 'prestecs-1.csv',
        body: `préstec;exemplar;lector
P01;001;X7
P02;002;X8
P03;001;X9
P04;008;X6`,
      },
      {
        name: 'llibres-2.csv',
        body: `exemplar;títol;seu
008;Un dia de vent;Est
010;La lluna;Oest`,
      },
      {
        name: 'prestecs-2.csv',
        body: `préstec;exemplar;lector
P05;010;X8
P06;012;X9`,
      },
    ],
  },
  '1.3': {
    focus: '1.3.2',
    first:
      'A Abril, prova les tres accions de la columna D. Revisa les fórmules de les columnes E a H. Canvia les places de Llegir 10 de dues a tres.',
    again:
      'A Maig, torna a començar amb els valors originals. Afegeix Q12 a Còmic 17 i Q15 a Coral 11 a les files 16 i 17. Decideix si cal ampliar un torn o tots dos.',
    why: 'A l’abril hi ha cinc reserves vàlides, dues de repetides i una sense torn. Llegir 10 en té tres. Amb tres places queda complet i no hi cal afegir places. La clau combina codi i torn normalitzats.',
    solution:
      'Al maig, Q12 ja tenia plaça al còmic. Q15 eleva la demanda de la coral a quatre. Amb tres places a Coral i dues a Còmic, a cada torn li falta una plaça. Retén la fila sense persona fins que es pugui validar.',
    files: [{ name: 'reserves.xlsx' }],
  },
  '2.1': {
    focus: '2.1.6',
    first:
      'Calcula la taxa de resposta per barri i canal a la primera ronda. Escriu un avís de menys de 140 caràcters per al canal amb menys resposta.',
    again: 'Compara les dues rondes del Nord. Decideix quina dada et falta per atribuir un canvi al nou missatge.',
    why: 'Al Nord responen el 10 % al correu i el 30 % al cartell. Al Sud, el 20 % i el 25 %. El correu del Nord és prioritari. Exemple d’avís curt amb acció i termini «Tria l’horari del casal abans del dia 8. Respon al formulari o truca al punt de barri».',
    solution:
      'Al Nord, el correu passa al 25 % i el cartell al 30 %. Cal saber si la composició dels grups i el període d’observació es mantenen. Una millora de quinze punts per si sola no demostra causalitat.',
    files: [
      {
        name: 'resposta.csv',
        body: `ronda;barri;canal;persones contactades;respostes
1;Nord;correu;200;20
1;Nord;cartell;40;12
1;Sud;correu;120;24
1;Sud;cartell;80;20
2;Nord;correu;160;40
2;Nord;cartell;70;21`,
      },
      {
        name: 'pla.txt',
        body: `Pla del casal

Objectiu   Triar un horari abans del dia 8
Barri i barrera   ____
Canal i alternativa accessible   ____
Text de l’avís   ____
Responsable de moderació   ____
Mesura, denominador i finestra   ____
Comprovació per a la següent ronda   ____`,
      },
    ],
  },
  '2.2': {
    focus: '2.2.6',
    first:
      'Compara les dues branques amb l’acta inicial. Incorpora només els canvis compatibles i crea una entrada d’historial per a cada decisió.',
    again:
      'Obre la resolució de la coordinació. Fes una segona versió, conserva la traça i assigna a les entitats un permís de lectura amb comentaris.',
    why: 'La proposta d’horari entra en conflicte. Mantén les 17 h com a referència provisional, marca el desacord, afegeix el torn de preguntes i conserva la transcripció. Evita triar la branca amb la data més tardana sense consultar l’equip.',
    solution:
      'La coordinació confirma les 18 h i la sala B. Crea una nova versió amb la confirmació i ambdues aportacions. Des del compte de prova de cada entitat, comprova que es pot comentar i que el text aprovat queda protegit.',
    files: [
      {
        name: 'actes.txt',
        body: `Versió 1, compartida
Sala A | 17 h | Benvinguda i votació | Acta escrita

Branca del casal, basada en la versió 1
Sala A | 18 h | Benvinguda, preguntes i votació | Acta escrita

Branca del club, basada en la versió 1
Sala A | 19 h | Benvinguda i votació | Acta escrita i transcripció

La presidència ha de confirmar qualsevol canvi d’hora.`,
      },
      {
        name: 'registre.csv',
        body: `versió;base;responsable;camp;acord o pendent;motiu
1;inicial;secretaria;tots;aprovat;reunió anterior
2;1;;;;
3;2;;;;`,
      },
      {
        name: 'resolucio.txt',
        body: `Obre després de combinar els canvis.
Acord de coordinació, ronda 2
La sala A és plena. Es confirma la sala B a les 18 h. Es mantenen la resta de millores.`,
      },
    ],
  },
  '2.3': {
    focus: '2.3.1',
    first:
      'Revisa el formulari i compara la participació amb el nombre de persones convidades. Proposa un canal de reforç i reformula la pregunta.',
    again:
      'Incorpora la segona ronda de respostes noves. Decideix si l’horari guanyador representa igualment els dos grups.',
    why: 'A la primera ronda participen el 50 % de les persones convidades del Centre i el 10 % de la Riba. Ofereix una via presencial a la Riba amb la mateixa pregunta neutral «Quin torn et permetria venir?» i una opció alternativa.',
    solution:
      'Amb les noves respostes participa el 40 % de la Riba. Al Centre guanya el matí amb 35 de 50 i a la Riba la tarda amb 30 de 40. El total de 45 a 45 amaga preferències oposades. Publica el desglossament i proposa alternar torns.',
    files: [
      {
        name: 'formulari.txt',
        body: `Consulta del casal
Pregunta inicial   Oi que prefereixes el matí, quan és més agradable?
Respostes   Matí / Tarda
Camp obligatori   Adreça de casa
Només s’utilitzarà el barri per comparar la participació.

Redisseny
Finalitat i data de tancament   ____
Pregunta   ____
Opcions i alternativa   ____
Canal equivalent   ____
Retorn a les persones participants   ____`,
      },
      {
        name: 'consulta.csv',
        body: `ronda;barri;convidades totals;matí noves;tarda noves
1;Centre;100;35;15
1;Riba;100;4;6
2;Centre;100;0;0
2;Riba;100;6;24`,
      },
    ],
  },
  '3.1': {
    focus: '3.1.4',
    first:
      'Obre la plantilla amb un editor que admeti encapçalaments. Assigna els estils, genera l’índex, vincula els totals de T1 i crea un peu per a la taula.',
    again:
      'Torna a generar l’informe amb T2. Afegeix la secció «Canvis de calendari» abans de les conclusions. Actualitza l’índex i les referències en una còpia per distribuir.',
    why: 'Aplica el primer nivell al títol i el segon a les seccions. A T1, 84 de 120 són el 70 %. El percentatge global s’obté dels totals. Guarda la plantilla sense dades vinculades privades.',
    solution:
      'A T2, 102 de 120 són el 85 %. L’índex ha d’incloure la nova secció. Comprova l’enllaç a la taula i obre la còpia exportada lluny de la font per detectar vincles trencats.',
    files: [
      {
        name: 'informe.md',
        body: `# Ús del taller

Període ____

[Insereix aquí l’índex automàtic]

## Abast

Tallers actius, període i font ____

## Ocupació

[Insereix la taula vinculada i un peu amb numeració dinàmica]

## Conclusions

[Insereix una referència creuada a la taula i indica l’ocupació ponderada]`,
      },
      {
        name: 'tallers.csv',
        body: `trimestre;taller;places;assistents
T1;Tall;80;60
T1;Gravat;40;24
T2;Tall;60;54
T2;Gravat;60;48`,
      },
    ],
  },
  '3.2': {
    focus: '3.2.4',
    first:
      'Construeix una guia local de tres seccions. Reutilitza el dibuix original del recinte, prepara un text alternatiu i conserva el crèdit de la fitxa.',
    again:
      'Trasllada la guia a l’aula virtual simulada, que admet text amb encapçalaments però bloqueja les imatges externes i els marcs incrustats. Fes una comprovació sense xarxa.',
    why: 'Conserva una ruta relativa per al plànol i un text que expliqui com arribar al taulell. Inclou el nom de l’obra, l’autoria, la font i la llicència de la fitxa. Identifica les modificacions.',
    solution:
      'Puja el recurs autoritzat amb la guia o descriu l’itinerari en text. Substitueix el vídeo amb permís només presencial per instruccions pròpies. Comprova la lectura lineal, els crèdits i cada enllaç després del trasllat.',
    files: [
      {
        name: 'guia.md',
        body: `# Primera visita al taller

## Com arribar-hi

[Plànol i itinerari equivalent en text]

## Què has de portar

[Escriu una llista de materials i una alternativa al vídeo de sala]

## Reserva de plaça

[Explica el procés i com demanar suport]

## Crèdits

[Obra, autoria, font, condicions i canvis]`,
      },
      {
        name: 'recinte.svg',
        body: `<svg xmlns="http://www.w3.org/2000/svg" width="520" height="260" viewBox="0 0 520 260" role="img" aria-labelledby="t d">
<title id="t">Accés al taulell del taller</title>
<desc id="d">Des de l’entrada, avança fins a l’aula i gira a la dreta cap al taulell.</desc>
<rect width="520" height="260" fill="#f3f6eb"/>
<path d="M75 194V80H365" fill="none" stroke="#146451" stroke-width="9"/>
<path d="M343 60L371 80L343 100" fill="none" stroke="#146451" stroke-width="9"/>
<g fill="#203545" font-size="21" font-family="sans-serif"><text x="34" y="226">Entrada</text><text x="51" y="53">Aula</text><text x="386" y="86">Taulell</text></g>
</svg>`,
      },
      {
        name: 'permisos.txt',
        body: `Exercici amb autoria i condicions simulades
Plànol «Recinte»   Aina Camps, dossier del taller, recinte.svg. CC BY 4.0, https://creativecommons.org/licenses/by/4.0/deed.ca
Vídeo de benvinguda   Arxiu de sala. Autoritzat només per a projecció presencial. El fitxer no forma part del paquet.
Guia   L’autoria del text correspon al grup redactor. Documenta les aportacions.`,
      },
    ],
  },
  '3.3': {
    focus: '3.3.2',
    first:
      'Obre el model paramètric en un editor de text o a OpenSCAD. Calcula la ranura per a la lleixa A, conserva les dues parets i comprova les dimensions a la vista prèvia.',
    again:
      'Adapta la mateixa peça a la lleixa B. Calcula l’amplada total i comprova el límit del volum virtual. Explica què caldria comprovar abans d’un ús real.',
    why: 'La ranura fa 18 + 2 × 0,4 = 18,8 mm. Amb dues parets de 3 mm fan 24,8 mm d’amplada. La base queda sota el buit. La peça es pot observar amb la base al pla de treball.',
    solution:
      'Amb 22 mm de lleixa i 0,5 mm de marge per costat, la ranura fa 23 mm. Amb parets de 4 mm l’amplada arriba a 31 mm i supera el límit virtual de 30 mm. Tria el perfil de 40 mm o revisa el disseny amb el taller. Una simulació no certifica resistència ni ajust físic.',
    files: [
      {
        name: 'suport.scad',
        body: `// Model virtual d’estudi, mesures en mil·límetres.
// Sense ús estructural. Modifica els quatre primers paràmetres.
lleixa = 18;
marge = 0.4;
paret = 3;
fons = 20;
base = 4;
altura = 16;
ranura = lleixa + 2 * marge;
amplada = ranura + 2 * paret;
echo(ranura = ranura, amplada = amplada);
difference() {
  cube([amplada, fons, altura]);
  translate([paret, -1, base])
    cube([ranura, fons + 2, altura]);
}`,
      },
      {
        name: 'cotes.csv',
        body: `lleixa;gruix_mm;marge_per_costat_mm;paret_mm;fons_mm;amplada_disponible_mm
A;18;0.4;3;20;30
B;22;0.5;4;25;30
B amb perfil ample;22;0.5;4;25;40`,
      },
    ],
  },
  '3.4': {
    focus: '3.4.2',
    first:
      'Programa una regla o fes servir un full de càlcul. Si falta la lectura, retorna «Revisa». Si la sala està tancada, denega el pas encara que hi hagi lloc. Amb sala oberta, només admet si l’ocupació és inferior al límit.',
    again:
      'Amb el segon lot, afegeix el control de lectures negatives i la prioritat del tancament fins i tot si falta la lectura. Torna a executar els casos del primer lot.',
    why: 'Les sortides A1 a A4 són Admet, Espera, Tancada i Revisa. Amb l’aforament just al límit cal esperar. La comparació és estricta.',
    solution:
      'Executa el tancament abans de comprovar la lectura. B1 és Tancada, B2 és Revisa, B3 és Espera i B4 és Admet. Cap prova del primer lot ha de canviar.',
    files: [
      {
        name: 'entrades.csv',
        body: `cas;oberta;ocupació;límit
A1;sí;8;9
A2;sí;9;9
A3;no;1;9
A4;sí;;9
B1;no;;6
B2;sí;-1;6
B3;sí;7;6
B4;sí;5;6`,
      },
      {
        name: 'sortides.csv',
        body: `cas;esperada;obtinguda;coincideix
A1;Admet;;
A2;Espera;;
A3;Tancada;;
A4;Revisa;;
B1;Tancada;;
B2;Revisa;;
B3;Espera;;
B4;Admet;;`,
      },
    ],
  },
  '4.1': {
    focus: '4.1.7',
    first:
      'Organitza en una línia temporal la interrupció i les comprovacions. Escull una còpia per obrir en l’entorn simulat. Justifica quantes cites falten.',
    again:
      'Arriba un registre independent de les últimes cites i una còpia encara sense provar. Prepara la conciliació, l’autorització de reobertura i un pla de retorn.',
    why: 'La còpia C2 està validada a les 10 h i recupera 46 cites. L’últim comptador sobre paper en registra 49. Comprova la lectura i una reserva de prova en una còpia de treball abans d’obrir.',
    solution:
      'Incorpora R47, R48 i R49 una sola vegada. Verifica 49 identificadors únics, permisos i cancel·lació de la cita de prova. Registra el vistiplau de la responsable. Guarda C2 intacta per poder repetir la restauració si falla un control.',
    files: [
      {
        name: 'cronologia.txt',
        body: `Exercici de continuïtat en un entorn aïllat fictici

09.00  Còpia C1
10.00  Còpia C2
10.12  Còpia C3
10.14  El comptador de recepció indica 49 cites
10.15  El servei s’atura per una avaria del disc
10.20  Atenció alternativa amb tiquets numerats
10.30  L’equip pot obrir una còpia en una aula de prova

Segona ronda
10.35  Recepció lliura els tiquets R46, R47, R48 i R49. R46 ja era dins de C2.
10.36  C3 encara no ha superat la prova de lectura.`,
      },
      {
        name: 'copies.csv',
        body: `codi;hora;cites;lectura;abast
C1;09.00;40;validada;R01 a R40
C2;10.00;46;validada;R01 a R46
C3;10.12;48;pendent;R01 a R48`,
      },
    ],
  },
  '4.2': {
    focus: '4.2.4',
    first:
      'Crea una taula pública amb les respostes favorables per zona. En aquest exercici, el centre només publica grups amb cinc respostes o més. Elimina els codis i revisa si pots deduir grups petits per diferència.',
    again:
      'Incorpora la ronda B i revisa els permisos. Comprova si es pot mantenir el detall per zona sense exposar ningú mitjançant altres camps o taules anteriors.',
    why: 'A la ronda A hi ha quatre registres del Parc i tres del Riu. Publica el total conjunt de cinc respostes favorables sobre set, sense detall de zona ni d’edat. Preserva l’original amb accés restringit.',
    solution:
      'Amb la ronda B cada zona té cinc registres i tres respostes favorables. Revisa si publicar alhora les dues rondes permet inferir detalls. La regla de cinc és didàctica i per si sola no garanteix anonimat. Dona accés públic només al resum revisat.',
    files: [
      {
        name: 'enquesta.csv',
        body: `ronda;codi;zona;edat;favorable
A;X01;Parc;18;sí
A;X02;Parc;29;sí
A;X03;Parc;62;no
A;X04;Parc;43;sí
A;X05;Riu;37;sí
A;X06;Riu;54;no
A;X07;Riu;22;sí
B;X08;Parc;35;no
B;X09;Riu;76;no
B;X10;Riu;27;sí`,
      },
      {
        name: 'permisos.csv',
        body: `rol;necessitat;original;taula de treball;resum
coordinació;rectificar respostes;;;
anàlisi;calcular totals;;;
comunicació;preparar un cartell;;;
públic;consultar conclusions;;;`,
      },
    ],
  },
  '4.3': {
    focus: '4.3.6',
    first:
      'Calcula el consum setmanal dels dos equips amb el seu ús actual. Proposa un canvi que redueixi el consum sense tallar la lectura assistida de l’aula.',
    again:
      'El segon grup utilitza el lector de pantalla durant més temps. Recalcula la demanda amb l’horari B i proposa un criteri de renovació que tingui en compte la reparació.',
    why: 'Multiplica els watts de cada mode per les hores corresponents i divideix per mil. L’equip E1 gasta 1,3 kWh i E2 en gasta 0,95. Programa la suspensió en hores realment inactives i prova-la amb el lector.',
    solution:
      'En passar a l’horari E2, E1 consumeix 1,85 kWh i B, 1,35. Comprova compatibilitat, vida útil, disponibilitat de peces i impacte de fabricar abans de substituir l’equip que consumeix més.',
    files: [
      {
        name: 'consum.csv',
        body: `horari;equip;W actiu;hores actiu;W en repòs;hores en repòs
A;E1;60;20;5;20
A;E2;45;20;2.5;20
B;E1;60;30;5;10
B;E2;45;30;2.5;10`,
      },
      {
        name: 'equips.txt',
        body: `E1   Pantalla gran, altaveus, peces disponibles i teclat adaptat.
E2   Pantalla petita, lector compatible, peces disponibles durant un any.
Les hores restants es consideren d’apagada completa en aquest exercici.
Condició comuna   La lectura assistida no es pot interrompre per inactivitat del teclat.
Anota una prova amb usuari, una mesura energètica i un criteri per revisar l’acord.`,
      },
    ],
  },
  '4.4': {
    focus: '4.4.3',
    first:
      'Llegeix les fitxes com si hi arribessis des d’un cercador. Identifica una dada que sobra al perfil laboral, una mostra que cal revisar i una via de contacte adequada.',
    again:
      'Compara les visites i les consultes útils de cada versió. Formula una hipòtesi que puguis observar un altre mes sense relacionar els perfils personals.',
    why: 'Substitueix el contacte privat pel de l’equip. Revisa el consentiment sobre la fotografia i prepara una mostra amb dades fictícies. Comprova el resultat des de la vista pública i demana que s’actualitzi la referència antiga.',
    solution:
      'La primera versió rep 4 consultes útils de 200 visites, el 2 %. La segona en rep 6 de 150, el 4 %. Observa un mes comparable i registra el canal d’entrada abans d’atribuir la diferència a la nova biografia.',
    files: [
      {
        name: 'perfils.txt',
        body: `Persona fictícia   N. S.
Perfil personal   Fotos familiars per a contactes, telèfon privat.
Perfil professional antic   Enllaç al compte personal, contacte privat, mostra d’una fitxa de client.
Perfil professional nou   Descripció d’experiència, bústia de l’equip i fotografia de grup amb permís pendent.
Cercador simulat   Encara destaca el perfil antic.

Redacta una biografia de tres línies amb una mostra pròpia i una via de contacte professional.`,
      },
      {
        name: 'abast.csv',
        body: `versió;visites;consultes;consultes útils
antiga;200;21;4
nova;150;11;6`,
      },
    ],
  },
  '4.5': {
    focus: '4.5.2',
    first:
      'Prepara una campanya adaptada que es distribuirà amb finalitat comercial. Afegeix crèdits i decideix com moderar els dos comentaris sense esborrar una crítica legítima.',
    again:
      'A la ronda B arriba una infografia nova que només es pot difondre sense modificacions. Explica què pots fer amb cada versió i quina evidència guardes.',
    why: 'Pots adaptar el mapa amb atribució, enllaç a la llicència i indicació dels canvis. Exclou la foto amb restricció no comercial o demana permís específic. Conserva la pregunta sobre el pressupost i retira la dada personal segons les normes del fòrum.',
    solution:
      'Identifica les dues versions de la infografia. Respecta les condicions de l’exemplar que utilitzes. Pots adaptar la versió A amb atribució. Per adaptar i distribuir la versió B, demana permís o crea un recurs propi. Arxiva autoria, data, font, condicions i canvis.',
    files: [
      {
        name: 'permisos.csv',
        body: `ronda;obra;autoria fictícia;versió;condicions;document
A;Mapa;Ada Pla;1;CC BY 4.0;https://creativecommons.org/licenses/by/4.0/deed.ca
A;Foto;Pol Puig;1;CC BY-NC 4.0;https://creativecommons.org/licenses/by-nc/4.0/deed.ca
A;Infografia;Núria Mas;1;CC BY 4.0;https://creativecommons.org/licenses/by/4.0/deed.ca
B;Infografia;Núria Mas;2;CC BY-ND 4.0;https://creativecommons.org/licenses/by-nd/4.0/deed.ca`,
      },
      {
        name: 'comentaris.txt',
        body: `Norma de participació   S’admeten crítiques i preguntes. Cal retirar dades personals de tercers i indicar una via de reclamació privada.
Comentari 1   Per què s’ha duplicat la despesa en cartells? Podeu penjar els imports?
Comentari 2   Parleu amb la veïna del segon al [telèfon privat omès].

Redacta una resposta pública i una anotació de moderació amb la informació mínima.`,
      },
    ],
  },
  '5.1': {
    focus: '5.1.6',
    first:
      'Dibuixa al plànol les connexions de l’aula. Assigna cada equip a un grup d’accés. El personal ha d’imprimir i les visites només necessiten internet.',
    again:
      'Afegeix l’aula B. Sis persones treballaran a la vegada a 4 Mb/s cadascuna. Comprova el límit de l’enllaç de 20 Mb/s i busca una alternativa.',
    why: 'Situa la impressora al grup del personal, deixa la connexió de visites separada i comprova les dues experiències amb comptes de prova. Afegeix un commutador per connectar tres dispositius a les dues preses. L’equip compartit conserva un espai de treball separat per persona.',
    solution:
      '6 × 4 són 24 Mb/s abans de deixar marge. L’enllaç de 20 és insuficient. Compara el de 40 amb una distribució en torns i comprova cobertura i ús simultani abans de recomanar un canvi.',
    files: [
      {
        name: 'equips.csv',
        body: `codi;rol;ús;connexió disponible
P1;personal;gestió i impressió;cable
P2;personal;gestió i impressió;sense fil
I1;impressora;treballs interns;cable
V1;visites;consulta web;sense fil
C1;compartit;ús per torns;cable
B1 a B6;visites;vídeo formatiu;sense fil`,
      },
      {
        name: 'planol.svg',
        body: `<svg xmlns="http://www.w3.org/2000/svg" width="600" height="320" viewBox="0 0 600 320" role="img" aria-labelledby="t d">
<title id="t">Plànol esquemàtic de les dues aules</title><desc id="d">Aula A al costat esquerre amb dues preses a l’oest. Aula B a la dreta, separada per una paret amb una porta central.</desc>
<rect width="600" height="320" fill="white"/>
<g stroke="#175563" stroke-width="5" fill="#e3f2f1"><rect x="20" y="20" width="560" height="280"/><path d="M320 20V125M320 195V300"/></g>
<g fill="#183c4c" font-family="sans-serif" font-size="21"><text x="140" y="60">Aula A</text><text x="409" y="60">Aula B</text><text x="38" y="132">Presa 1</text><text x="38" y="238">Presa 2</text><text x="350" y="164">Sis places de vídeo</text></g>
</svg>`,
      },
    ],
  },
  '5.2': {
    focus: '5.2.2',
    first:
      'Ajuda una persona a presentar l’expedient A. Indica quina eina cobreix la identificació, com revisarà el document i on trobarà el justificant.',
    again:
      'A l’expedient B cal signatura i falla l’eina habitual. Proposa una via admesa amb el lector de pantalla i explica com comprovar que la tramesa no s’ha duplicat.',
    why: 'L’eina L identifica i admet teclat. En aquesta simulació A només demana identificació. La persona pot revisar l’esborrany, enviar-lo, descarregar el rebut i comparar-ne el codi amb l’historial.',
    solution:
      'Per a B, l’eina S està fora de servei. El punt assistit admet signatura i lector. Comprova primer si ja hi ha rebut. La persona interessada manté el control de l’acceptació i de qualsevol dada privada.',
    files: [
      {
        name: 'eines.csv',
        body: `eina;identifica;signa;teclat;lector;estat ronda B
L;sí;no;sí;sí;disponible
S;sí;sí;sí;sí;fora de servei
Punt assistit;sí;sí;sí;sí;disponible`,
      },
      {
        name: 'expedient.txt',
        body: `Tràmit completament fictici. No introdueixis credencials ni dades reals.
A   Consulta i presentació d’una sol·licitud de material. Requereix identificació. Esborrany A31.
B   Acceptació de la cessió. Requereix signatura admesa. Esborrany B07. Interrupció després de prémer Envia.
Historial de prova   A31 té rebut després de la presentació. B07 continua en esborrany.
Guia de suport   Indica què ha de veure la persona en cada pas i com pot tornar enrere.`,
      },
    ],
  },
  '5.3': {
    focus: '5.3.1',
    first:
      'Calcula la diferència entre el nivell requerit i l’observat. Escull dues accions d’aprenentatge per al primer mes amb una prova d’autonomia per a cadascuna.',
    again:
      'L’equip canvia d’eina. Reordena el pla amb la columna de requisits nous. Acorda una data i una evidència de millora per persona.',
    why: 'A la primera ronda els desajustos més grans són dues unitats per a P1 a Informes i per a P2 a Formularis. Acorda un exemple, una pràctica i una repetició autònoma en un altre cas.',
    solution:
      'Amb el canvi, P2 té un desajust de tres en Formularis i P3 de dos en Accessibilitat. P1 baixa a un. Prioritza P2 i P3, conserva el suport de P1 i revisa la tasca amb un fitxer nou al cap d’una setmana.',
    files: [
      {
        name: 'competencies.csv',
        body: `persona;tasca;observat;requerit inicial;requerit nou
P1;Informes;1;3;2
P2;Formularis;0;2;3
P3;Accessibilitat;1;2;3
P4;Reunions;2;2;2`,
      },
      {
        name: 'seguiment.txt',
        body: `Escala interna de 0 a 3
0   Encara no ho ha provat
1   Necessita un exemple
2   Ho fa sense guia
3   Ho sap ensenyar en casos diferents

Persona i objectiu   ____
Objecte de pràctica i suport   ____
Evidència en un altre cas   ____
Data, responsable i revisió   ____`,
      },
    ],
  },
  '5.4': {
    focus: '5.4.3',
    first:
      'Calcula les medianes dels temps de resposta abans i després del canvi amb vint persones. Redacta una nota amb el símptoma, el canvi aïllat i la dada observable.',
    again:
      'Repeteix el càlcul amb quaranta persones. El criteri local demana una mediana màxima de 3 segons i cap interrupció. Decideix si pots tancar el cas.',
    why: 'A càrrega comparable la mediana baixa de 5 a 2 segons. La primera comprovació supera la prova. Registra el canvi de planificació i conserva la configuració anterior per si cal revertir-lo.',
    solution:
      'Amb quaranta persones la mediana és de 5 segons i hi ha una interrupció. Mantén el cas obert, documenta les condicions i prepara una prova que modifiqui una sola variable abans de tornar a avisar l’equip.',
    files: [
      {
        name: 'mesures.csv',
        body: `fase;persones;mostra;segons;interrupcions
abans;20;1;5;0
abans;20;2;7;0
abans;20;3;4;0
després;20;1;2;0
després;20;2;3;0
després;20;3;2;0
ampliació;40;1;4;0
ampliació;40;2;5;0
ampliació;40;3;9;1`,
      },
      {
        name: 'incidencia.txt',
        body: `Servei   Agenda de l’aula
Símptoma   La vista de reserves tarda a obrir-se durant l’actualització dels informes.
Canvi únic   Els informes es preparen després de l’horari de classe.
Condicions de tancament   Mediana màxima de 3 segons i cap interrupció en l’ús previst.
Evidència per càrrega   ____
Pròxima prova i criteri de retorn   ____
Missatge de seguiment   ____`,
      },
    ],
  },
};

export function worksheet(m: Mission): Resource {
  const d = materials[m.code];
  return {
    name: 'guia-' + m.id + '.txt',
    body: [
      'Alertópolis    ACTIC avançat    ' + m.code + '    ' + m.title,
      'Pràctica opcional amb dades fictícies. Treballa sobre una còpia i conserva els originals.',
      'Fitxers    ' + d.files.map((f) => f.name).join(', '),
      'Primera prova',
      d.first,
      'Segona prova',
      d.again,
      'Abans de continuar, explica com saps que el resultat és correcte. Anota un error que faria canviar la decisió.',
      'Solució comentada',
      d.why,
      d.solution,
      'Comprova-ho dins del curs al bloc ' + d.focus + '. La descàrrega no envia cap resposta.',
    ].join('\n\n'),
  };
}

export function resourceUrl({ name, body }: Resource, base: string) {
  if (body === undefined) return base + 'actic/' + name;
  const type = name.endsWith('.csv') ? 'text/csv' : name.endsWith('.svg') ? 'image/svg+xml' : 'text/plain';
  const prefix = type === 'text/csv' ? '\uFEFF' : '';
  return 'data:' + type + ';charset=utf-8,' + encodeURIComponent(prefix + body.replaceAll('\n', '\r\n') + '\r\n');
}
