import { OFFICIAL_EXAM } from '../../data/actic/curriculum';

export default function ExamRules() {
  return (
    <details className="ac-card">
      <summary>Com funciona la prova i com la corregim</summary>
      <div className="ac-stack">
        <p>
          Les instruccions publicades per la Generalitat per al nivell avançat s’apliquen a les sol·licituds des
          del 15 de setembre de 2026. Hi ha 60 activitats en 100 minuts i el llindar és global. El temps ampliat de
          125 minuts és una opció d’entrenament. No demanem el motiu de la tria.
        </p>
        <ol className="ac-steps">
          <li>
            Llegeix el cas i selecciona les opcions. Pots fer servir el tabulador, les fletxes, l’espai i Retorn.
            En ordenar, tria una acció i fes servir Puja, Baixa o Treu.
          </li>
          <li>
            «Valida» registra la resposta i et porta a la següent pendent. Anar a una altra activitat també
            registra el que has fet. Si canvies una resposta validada, torna a validar-la.
          </li>
          <li>
            Marca dubtes per tornar-hi. Les marques no aturen el rellotge ni el final automàtic. Cada acció d’una
            simulació queda registrada en el moment de fer-la.
          </li>
          <li>
            La prova acaba quan valides les 60 activitats, confirmes «Acaba» o s’esgota el temps. Amb el temps
            exhaurit, un canvi de la pantalla visible encara sense registrar queda fora de la correcció.
          </li>
        </ol>
        <h3>Puntuació orientativa</h3>
        <p>
          La nostra distribució dona 570 punts possibles i situa el 70 % en 399 punts. Les quotes per format i àrea
          i els criteris de crèdit parcial, excepte els coeficients publicats dels passos, són decisions
          d’entrenament.
        </p>
        <ul className="ac-bullets">
          <li>
            <b>8 punts</b> per cert o fals i tria simple, tot o res. En la tria múltiple restem a la proporció
            d’encerts la proporció de distractors marcats, amb un mínim de zero. Marcar una de dues respostes bones
            i cap error aporta quatre punts.
          </li>
          <li>
            <b>10 punts</b> per agrupació, aparellament, relació simple i buits, a parts iguals entre els elements.
            En la relació múltiple fem la mitjana de tries múltiples per fila. Si una fila no té distractors,
            compta la proporció d’encerts.
          </li>
          <li>
            <b>12 punts</b> en ordenació, segons la proporció de passos previs respectats. Quan hi ha accions
            independents, les pots intercanviar.
          </li>
          <li>
            <b>12 punts</b> en simulació, repartits per igual. Cada pas val el 100 %, el 50 % o el 25 % de la seva
            part segons si l’encertes al primer, segon o tercer intent. Si esgotessis els intents, el pas valdria
            zero i podries continuar.
          </li>
        </ul>
        <p>
          Les activitats en blanc valen zero. El resultat es decideix abans d’arrodonir. Una àrea fluixa genera una
          recomanació de repàs.
        </p>
        <a href={OFFICIAL_EXAM} className="ac-link">
          Instruccions de la Generalitat
        </a>
      </div>
    </details>
  );
}
