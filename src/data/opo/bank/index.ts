import type { Question } from '../../../lib/types';
import { OP1_BANK } from './op1';
import { OP2_BANK } from './op2';
import { OP3_BANK } from './op3';
import { OP4_BANK } from './op4';
import { OP5_BANK } from './op5';
import { OP6_BANK } from './op6';

// Banco reservado del simulacro de «Redes y ENS»: preguntas que nunca salen en
// el test de una lección, para que el simulacro mida y no solo recuerde.
// `sampleExam` llena cada bloque primero desde aquí. No importa tracks.ts.
export const OPO_BANK: Question[] = [
  ...OP1_BANK,
  ...OP2_BANK,
  ...OP3_BANK,
  ...OP4_BANK,
  ...OP5_BANK,
  ...OP6_BANK,
];
