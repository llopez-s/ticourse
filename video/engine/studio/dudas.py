"""One page with only the takes that need a human ear, before the costly 3D images.

The page never decides. It copies the answers as text; `--respuestas archivo.txt` binds each one to the exact
WAV that was heard, so a new take asks again and an old answer never approves it.
"""

import html
import json
import re
from datetime import datetime
from pathlib import Path
from alignment import words
from cache import atomic, load, publish, require
from numerals import expand_digits

LEDGER = "escucha.json"
ANSWER = re.compile(r"^(?P<uid>[A-Za-z0-9-]+) (?P<sha>[0-9a-f]{10}) (?P<what>vale|repetir)(?: · (?P<note>.+))?$")
PLAIN = {
    "cotejar dicción u omisión": "El programa ha entendido otra cosa",
    "comprobar lectura alternativa con el guion": "Se lee distinto de como está escrito",
    "palabra sin duración en ASR": "Puede faltar una palabra",
    "baja confianza ASR": "Alguna palabra no se entiende bien",
    "timbre": "La voz no se parece del todo a la de referencia",
    "pausa": "Hay una pausa larga",
    "posible aspiración o sibilante": "Se oye una respiración o un silbido",
    "nivel": "Suena más fuerte o más floja que las demás",
    "borde sonoro": "El principio o el final pueden estar cortados",
    "acento: ce o zeta como ese": "Una ce o una zeta suena como ese",
}


def seconds(value):
    return f"{value:.1f} s".replace(".", ",")


def quoted(rows):
    return ", ".join(f"«{x['word'].strip('.,?!¿¡')}»" for x in rows)


def reasons(found, accent):
    """Plain sentences, each with the seconds worth hearing when they are known."""
    out = []
    for flag in found["flags"]:
        text, at = PLAIN.get(flag, flag), []
        if flag == "cotejar dicción u omisión":
            # «2» for «dos» is only spelling: the other words of the same take are what matters.
            rows = [d for d in found["differences"] if words(expand_digits(d["heard"])) != words(d["expected"])]
            if rows:
                text += ": " + "; ".join(f"«{d['heard'] or '—'}» donde pone «{d['expected'] or '—'}»" for d in rows)
        elif flag == "pausa":
            text += f" ({seconds(found['pause'])})"
        elif flag == "posible aspiración o sibilante":
            at = [a for a, _ in found["breaths"]]
        elif flag.startswith("acento"):
            at = [x["at"] for x in accent.get("seseo", [])]
            text += ": " + quoted(accent.get("seseo", []))
        out.append(dict(text=text, at=at))
    for what, title in (("doubtful", "Ce o zeta dudosa"), ("weak", "Ese final floja")):
        rows = accent.get(what, [])
        if rows:
            out.append(dict(text=f"{title}: {quoted(rows)}", at=[x["at"] for x in rows]))
    return out


def parse(text):
    """Answers copied from the page. Any other line is an error, except the title and empty ones."""
    answers = {}
    for line in text.lstrip("\ufeff").splitlines():
        line = line.strip()
        if not line or line.startswith("Escucha ·"):
            continue
        match = ANSWER.match(line)
        require(match, "Respuesta que no entiendo · " + line)
        require(match["uid"] not in answers, "Respuesta repetida · " + match["uid"])
        answers[match["uid"]] = match.groupdict()
    require(answers, "El archivo no trae respuestas")
    return answers


def answered(job):
    file = Path(job.home) / LEDGER
    return load(file) if file.is_file() else {}


def approved(job, uid, digest):
    row = answered(job).get(uid, {})
    return row.get("decision") == "vale" and row.get("sha256") == digest


def record(job, digests, text):
    """Save a person's answers next to the hash of what they heard. All of them or none."""
    ledger = answered(job)
    now = datetime.now().isoformat(timespec="seconds")
    for uid, row in parse(text).items():
        require(uid in digests, "Esa toma no está en el guion · " + uid)
        require(digests[uid].startswith(row["sha"]), "La toma ha cambiado, hay que oírla otra vez · " + uid)
        ledger[uid] = dict(sha256=digests[uid], decision=row["what"], note=row["note"] or "", at=now)
    atomic(Path(job.home) / LEDGER, ledger)
    return ledger


def pending(report, accent, digests, ledger):
    """Takes to hear now with their reasons, and the ones where the accent could not be measured."""
    ask, unmeasured = {}, []
    for uid, digest in digests.items():
        row, old = accent.get(uid, {}), ledger.get(uid, {})
        same = old.get("sha256") == digest
        if same and old["decision"] == "vale":
            continue
        why = reasons(report[uid], row)
        if old.get("decision") == "repetir":
            note = f": «{old['note']}»" if old["note"] else ""
            why.insert(0, dict(text=("Pediste repetirla" if same else "Toma nueva, pediste repetirla") + note, at=[]))
        if why:
            ask[uid] = why
        elif row and not row.get("judged"):
            unmeasured.append(uid)
    return ask, unmeasured


def card(uid, digest, text, name, why):
    def reason(row):
        jumps = [
            f' <button type="button" class="ir" data-at="{max(0, t - 1):.2f}">Oír {seconds(t)}</button>'
            for t in row["at"]
        ]
        return "<li>" + html.escape(row["text"]) + "".join(jumps) + "</li>"

    listed = "<ul>" + "".join(map(reason, why)) + "</ul>" if why else ""
    return (
        f'<article data-uid="{uid}" data-sha="{digest[:10]}"><h2>{uid}</h2><p>{html.escape(text)}</p>{listed}'
        f'<audio preload="none" controls src="{name}" aria-label="Toma {uid}"></audio>'
        '<div class="voto"><button type="button" data-voto="vale" aria-pressed="false">Vale</button>'
        '<button type="button" data-voto="repetir" aria-pressed="false">Repetir</button>'
        f'<input aria-label="Nota de {uid}" placeholder="Qué falla (si quieres)"></div></article>'
    )


def write(job, waves, texts, report, accent):
    """Always the same address: dudas/index.html. The audio only gets a constant gain."""
    from listen import match_level, shared_level

    digests = {uid: job.cache.digest(path) for uid, path in waves.items()}
    if job.cfg.get("answers"):
        record(job, digests, job.cfg["answers"])
    ledger = answered(job)
    ask, unmeasured = pending(report, accent, digests, ledger)
    folder = Path(job.home) / "dudas"
    revision = job.cache.version("listen.py")
    cards = {}
    for i, uid in enumerate([*ask, *unmeasured]):
        job.checkpoint()
        job.progress(i, len(ask) + len(unmeasured), uid)
        target = shared_level([waves[uid]])
        audio = job.cache.artifact("audicion", ".wav", [revision, digests[uid], target])
        if not audio.valid:
            audio.commit(**match_level(waves[uid], audio.temp, target))
        name = f"{uid}-{digests[uid][:10]}.wav"
        publish(audio.file, folder / name)
        cards[uid] = card(uid, digests[uid], texts[uid], name, ask.get(uid, []))
    heard = [ledger[uid]["decision"] for uid, d in digests.items() if ledger.get(uid, {}).get("sha256") == d]
    others = ""
    if unmeasured:
        others = (
            f"<details><summary>Otras {len(unmeasured)} sin aviso, pero sin medir el acento. "
            "Escucha la melodía y las eses</summary>" + "".join(cards[uid] for uid in unmeasured) + "</details>"
        )
    fields = {
        "@TITULO@": html.escape(job.cfg["title"]),
        "@CUENTA@": f"{len(ask)} de {len(waves)} tomas con alguna duda. Ya tienen tu «vale»: {heard.count('vale')}.",
        "@TARJETAS@": "".join(cards[uid] for uid in ask) or "<p>No queda ninguna duda por escuchar.</p>",
        "@OTRAS@": others,
        "@CLAVE@": json.dumps(f"escucha:{job.slug}:{job.scope}"),
        "@CABECERA@": json.dumps(f"Escucha · {job.slug} · {job.scope}", ensure_ascii=False),
    }
    page = folder / "index.html"
    atomic(page, re.sub("|".join(fields), lambda m: fields[m[0]], PAGE))
    print("  Tomas por escuchar ·", len(ask), "·", page)
    again = [uid for uid, d in digests.items() if ledger.get(uid, {}).get("sha256") == d and ledger[uid]["decision"] == "repetir"]
    if again:
        print("  Por repetir ·", ", ".join(again))
    return page


PAGE = r"""<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Tomas por escuchar · @TITULO@</title>
<style>
body{margin:0 auto;max-width:46rem;padding:2rem 1rem 14rem;background:#081525;color:#f5faff;font:1.1rem/1.5 system-ui}
h1{font-size:1.6rem;line-height:1.25;margin:0}h2{color:#60edf8;font-size:1rem;margin:0}
article{padding:1.3rem 0;border-top:1px solid #33506a}article p{margin:.4rem 0}
ul{margin:.4rem 0;padding-left:1.2rem;color:#ffc467}audio{width:100%;margin:.5rem 0}
button,input,textarea{font:inherit;color:inherit;background:#10263f;border:1px solid #5b7c99;border-radius:.4rem;padding:.4rem .8rem;min-height:2.6rem;box-sizing:border-box}
input::placeholder{color:#a9bed0;opacity:1}
button{cursor:pointer}.ir{font-size:.95rem;padding:.1rem .6rem;min-height:2rem;color:#f5faff}
.voto{display:flex;flex-wrap:wrap;gap:.6rem}.voto input{flex:1 1 12rem;min-width:0}
[aria-pressed=true][data-voto=vale]{background:#1d6b46;border-color:#7be0ad}
[aria-pressed=true][data-voto=repetir]{background:#8f361c;border-color:#ffb59d}
:focus-visible{outline:3px solid #ffc467;outline-offset:2px}
summary{cursor:pointer;padding:1rem 0;color:#ffc467}
footer{position:fixed;inset:auto 0 0;background:#0d2036;border-top:1px solid #33506a;padding:.8rem 1rem}
footer div{max-width:46rem;margin:auto;display:flex;flex-wrap:wrap;gap:.6rem;align-items:center}
textarea{width:100%;height:4.2rem;font-size:.9rem}
</style>
<h1>@TITULO@</h1><p>@CUENTA@</p>
<p>Pulsa «Vale» o «Repetir» en cada una. Al acabar, copia las respuestas y pégalas en la conversación.
En el vídeo la toma puede ir algo más despacio.</p>
@TARJETAS@@OTRAS@
<footer><div><strong id="cuenta" role="status"></strong><button type="button" id="copiar">Copiar respuestas</button>
<textarea id="texto" readonly aria-label="Respuestas para copiar"></textarea></div></footer>
<script>
const clave=@CLAVE@,cabecera=@CABECERA@,tomas=[...document.querySelectorAll('article')]
let votos={};try{votos=JSON.parse(localStorage.getItem(clave))||{}}catch{}
const id=t=>t.dataset.uid+' '+t.dataset.sha
function pinta(){
  const lineas=[]
  for(const t of tomas){
    const v=votos[id(t)]||{}
    for(const b of t.querySelectorAll('[data-voto]'))b.setAttribute('aria-pressed',b.dataset.voto===v.que)
    if(v.que)lineas.push(id(t)+' '+v.que+(v.nota?' · '+v.nota:''))
  }
  const dudas=tomas.filter(t=>!t.closest('details')),hechas=dudas.filter(t=>(votos[id(t)]||{}).que).length
  document.querySelector('#cuenta').textContent=hechas+' de '+dudas.length+' dudas respondidas'
  document.querySelector('#texto').value=lineas.length?[cabecera,...lineas].join('\n'):''
  try{localStorage.setItem(clave,JSON.stringify(votos))}catch{}
}
for(const t of tomas){
  const nota=t.querySelector('input'),audio=t.querySelector('audio')
  nota.value=(votos[id(t)]||{}).nota||''
  nota.oninput=()=>{votos[id(t)]={...votos[id(t)],nota:nota.value.replace(/\s+/g,' ').trim()};pinta()}
  t.onclick=e=>{
    const b=e.target.closest('button');if(!b)return
    if(b.dataset.at){
      const ir=()=>{audio.currentTime=Number(b.dataset.at);audio.play()}
      if(audio.readyState)ir();else{audio.addEventListener('loadedmetadata',ir,{once:true});audio.load()}
      return
    }
    const v=votos[id(t)]||{}
    votos[id(t)]={...v,que:v.que===b.dataset.voto?'':b.dataset.voto};pinta()
  }
}
document.addEventListener('play',e=>{for(const a of document.querySelectorAll('audio'))if(a!==e.target)a.pause()},true)
document.querySelector('#copiar').onclick=async e=>{
  const texto=document.querySelector('#texto'),boton=e.currentTarget;texto.select()
  try{await navigator.clipboard.writeText(texto.value)}catch{document.execCommand('copy')}
  boton.textContent='Copiado';setTimeout(()=>boton.textContent='Copiar respuestas',1500)
}
pinta()
</script></html>"""
