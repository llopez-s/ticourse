/** Every scenario has its own alternatives. The two distractors describe
 * plausible errors in that same brief. Display order is shuffled per decision. */
type Actions = [best: string, alternative: string, alternative2: string];
export type Decision = [label: string, rule: string, guided: Actions, first: Actions, second: Actions];
export interface Station {
  example: string;
  scenarios: [string, string, string];
  choices: Decision[];
}
export function station(example: string, scenarios: Station['scenarios'], ...choices: Decision[]): Station {
  return { example, scenarios, choices };
}
