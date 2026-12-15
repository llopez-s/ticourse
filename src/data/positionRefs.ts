/**
 * Detects wording that only makes sense if the options keep their authored order.
 * Every quiz, mock and review screen shuffles the options, so «la tercera opción»
 * or "option B" points the learner at the wrong text. Test and audit tooling only:
 * nothing in the app imports this file.
 */
const ORD_ES = '(?:primer[ao]?|segund[ao]|tercer[ao]?|cuart[ao]|quint[ao]|[uú]ltim[ao]|pen[uú]ltim[ao])s?';
// «respuesta» is left out on purpose: «la primera respuesta del servidor» is protocol wording.
const NOUN_ES = '(?:opci[oó]n|opciones|alternativas?|distractor(?:es)?)';
const ORD_EN = '(?:first|second|third|fourth|fifth|last|final)';
const NOUN_EN = '(?:options?|choices?|alternatives?|distractors?)';
const VERB_EN = '(?:is|are|was|were|describes?|confuses?|mix(?:es)?|reach(?:es)?|refers?|names?|gives?|states?)';
const VERB_ES = '(?:es|son|era|describen?|confunden?|mezclan?|tientan?|corresponden?|ser[ií]an?|usan?|dan|da)';

const RULES: [string, RegExp][] = [
  // «la tercera opción», «las dos primeras opciones»
  ['ordinal', new RegExp(`\\b${ORD_ES}\\s+(?:de\\s+las\\s+)?${NOUN_ES}\\b`, 'iu')],
  // «la opción tercera»
  ['ordinal', new RegExp(`\\b${NOUN_ES}\\s+${ORD_ES}\\b`, 'iu')],
  ['ordinal', new RegExp(`\\b${ORD_EN}\\s+(?:two\\s+|three\\s+)?${NOUN_EN}\\b`, 'i')],
  // "the last answer is wrong", but not "a requirement survives the first answer"
  ['ordinal', new RegExp(`\\b${ORD_EN}\\s+(?:two\\s+|three\\s+)?answers?\\s+${VERB_EN}\\b`, 'i')],
  // «es falsa la primera», «las dos primeras tientan»
  ['ordinal', /\b(?:es|son)\s+(?:falsas?|correctas?|incorrectas?|ciertas?|v[aá]lidas?)\s+las?\s+(?:primera|segunda|tercera|cuarta|[uú]ltima)s?\b/iu],
  ['ordinal', new RegExp(`\\blas\\s+(?:dos|tres)\\s+(?:primeras|[uú]ltimas)\\s+${VERB_ES}\\b`, 'iu')],
  // «opción B», "options A and C". Case-sensitive letter, so «respuesta a incidentes» and
  // "answer a question" never match. Digits are left out: «la opción 42 de DHCP» is a real name.
  ['letter', /\b(?:[Oo]pci[oó]n|[Oo]pciones|[Aa]lternativas?|[Oo]ptions?|[Cc]hoices?|[Dd]istractor(?:es|s)?)\s+[A-E](?![\p{L}\p{N}.])/u],
  ['letter', /\b(?:[Rr]espuestas?|[Aa]nswers?)\s+[A-E](?![\p{L}\p{N}'’.-])(?:\s*(?:,|y|o|and|or|es|is|son|are|\)|$))/u],
  // «B) y D)» used as labels for two options
  ['letter', /(?<![\p{L}\p{N}])[A-E]\)\s*(?:,|y|o|and|or)\s+[A-E]\)/u],
  // "the other options are ransomware, rootkits and bloatware respectively": a list in option order.
  // Only when the sentence talks about the options: «80 y 443 respectivamente» is ordinary prose.
  ['order', /\b(?:options?|choices?|distractors?|alternatives?|opciones|alternativas|distractores)\b[^.]*\b(?:respectively|in\s+that\s+order|respectivamente|(?:en|por)\s+ese\s+orden)\b/iu],
  // «todas las anteriores», "none of the above"
  ['above', /\b(?:todas|ninguna|cualquiera|ambas)\s+(?:de\s+)?las\s+anteriores\b/iu],
  ['above', /\b(?:las|la)\s+(?:opci[oó]n|opciones|respuestas?|alternativas?)\s+(?:anterior(?:es)?|siguientes?|de\s+arriba|de\s+abajo)\b/iu],
  ['above', /\b(?:all|none|both|any|neither|either)\s+of\s+the\s+above\b/i],
  ['above', /\bthe\s+(?:option|choice|answer|alternative)s?\s+(?:above|below)\b|\bthe\s+(?:above|previous|preceding|following|next)\s+(?:option|choice|answer|alternative)s?\b/i],
];

/** Returns the offending fragments, empty when the text is order-independent. */
export function positionRefs(text: string): string[] {
  const found: string[] = [];
  for (const [kind, rule] of RULES) {
    const match = rule.exec(text);
    if (match) found.push(`${kind}: «${match[0].trim()}»`);
  }
  return found;
}
