import type { ClassifyData, LabMeta, OrderData } from '../labs';
import { withLabGuide } from '../lab-guides';
import { OP1_CLASSIFY_DATA, OP1_LABS, OP1_ORDER_DATA } from './labs-op1';
import { OP2_CLASSIFY_DATA, OP2_LABS, OP2_ORDER_DATA } from './labs-op2';
import { OP5_CLASSIFY_DATA, OP5_LABS, OP5_ORDER_DATA } from './labs-op5';
import { OP3_CLASSIFY_DATA, OP3_LABS, OP3_ORDER_DATA } from './labs-op3';
import { OP4_CLASSIFY_DATA, OP4_LABS, OP4_ORDER_DATA } from './labs-op4';
import { OP6_CLASSIFY_DATA, OP6_LABS } from './labs-op6';

/** Registro de labs de la pista «Redes y ENS» (escenario: Consorcio Provincial de Arcedo). */
export const OP_LABS: LabMeta[] = [...OP1_LABS, ...OP2_LABS, ...OP3_LABS, ...OP4_LABS, ...OP5_LABS, ...OP6_LABS].map(withLabGuide);

export const OP_CLASSIFY_DATA: Record<string, ClassifyData> = {
  ...OP1_CLASSIFY_DATA,
  ...OP2_CLASSIFY_DATA,
  ...OP3_CLASSIFY_DATA,
  ...OP4_CLASSIFY_DATA,
  ...OP5_CLASSIFY_DATA,
  ...OP6_CLASSIFY_DATA,
};

export const OP_ORDER_DATA: Record<string, OrderData> = { ...OP1_ORDER_DATA, ...OP2_ORDER_DATA, ...OP3_ORDER_DATA, ...OP4_ORDER_DATA, ...OP5_ORDER_DATA };
