import { DOMAIN1_SEEDS } from './exam-seeds-d1';
import { DOMAIN2_SEEDS } from './exam-seeds-d2';
import { DOMAIN3_SEEDS } from './exam-seeds-d3';
import { DOMAIN4_SEEDS } from './exam-seeds-d4';
import { DOMAIN5_SEEDS } from './exam-seeds-d5';
import { EXAM_PRACTICALS } from './practicals';
import { SECURITY_OBJECTIVES } from './objectives';
import { question, text, type Option } from './helpers';
import type { ExamSeed } from './exam-seed';
import { LEARNING_REVISION, type AssessmentForm } from '../../lib/securityLearning';
/** Seeds per domain, in slot order: 11/20/15/22/18 (+ the PBQs give 11/20/16/25/18). */
export const EXAM_SEEDS_BY_DOMAIN: ExamSeed[][] = [DOMAIN1_SEEDS, DOMAIN2_SEEDS, DOMAIN3_SEEDS, DOMAIN4_SEEDS, DOMAIN5_SEEDS];
export const EXAM_FORMS:AssessmentForm[]=['A','B','C'].map((form,variant)=>{
  const items=EXAM_SEEDS_BY_DOMAIN.flatMap((seeds,d)=>seeds.map((s,i)=>{
    const domain=d+1; const k=s.cases[variant]; const objective=SECURITY_OBJECTIVES.find(o=>o.id===s.objective)!;
    return question(`exam2-${form}-d${domain}-${i+1}`,s.objective,domain,text(k.prompt,k.prompt),
      k.options.map((label,n)=>[label,label,k.reasons[n]] as Option),k.answers,{lessonId:objective.lessons[0]},'analyze');
  }));
  return {id:`form-${form}`,revision:LEARNING_REVISION,title:`Security+ · forma ${form}`,minutes:90,items:[...EXAM_PRACTICALS[form],...items]};
});
