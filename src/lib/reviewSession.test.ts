import { expect, it, vi, afterEach } from 'vitest';
import { readReview, restoreReview, saveReview } from './reviewSession';
import { updateMistake } from './notebook';
import { PROFILE_RESET_STORAGE_KEY } from './storageKeys';

const q = {id:'abc',choices:['Uno','Dos'],prompt:'A',answer:0,domain:'Analysis' as const,explain:'A'};
const row = {q,m:updateMistake(undefined,q,1,1,'2026-01-01')!};
const other = {...row, m:{...row.m,id:'second'}};
function setup() {
  const values = new Map<string,string>();
  vi.stubGlobal('localStorage',{getItem:(k:string)=>values.get(k)??null,
    setItem:values.set.bind(values),removeItem:values.delete.bind(values)});
  return values;
}
afterEach(()=>vi.unstubAllGlobals());

it('restores a bounded order and original answers without writing scores or replaying mistakes',()=>{
  const values = setup();
  const snapshot = saveReview('opo',0,{raw:null},[other,row],[-1,0]);
  expect(values.size).toBe(1);
  expect(restoreReview(readReview('opo',0),[row,other])).toEqual({items:[other,row],answers:[-1,0]});
  expect(readReview('gcti',0).review).toBeUndefined();
  expect(readReview('opo',1).review).toBeUndefined();
  expect(saveReview('opo',0,snapshot,[],[]).raw).toBeNull();
  expect(values.size).toBe(0);
  expect(saveReview('opo',0,{raw:null},Array(11).fill(row),[]).unavailable).toBe(true);
});

it('rejects removed questions, changed signatures and out-of-range choices',()=>{
  setup();
  const saved = saveReview('opo',0,{raw:null},[row],[0]);
  expect(restoreReview(saved,[])).toBeUndefined();
  expect(restoreReview(saved,[{...row,m:{...row.m,signature:7}}])).toBeUndefined();
  expect(restoreReview({...saved,review:{...saved.review!,answers:[2]}},[row])).toBeUndefined();
});

it('keeps damaged, unavailable, stale and newer-profile drafts intact',()=>{
  const values = setup();
  const key = 'alertopolis-review-v1-opo';
  for(const raw of ['{','x'.repeat(4097),'{"generation":0,"items":[],"answers":[]}']){
    values.set(key,raw);
    expect(saveReview('opo',0,readReview('opo',0),[row],[]).unavailable).toBe(true);
    expect(values.get(key)).toBe(raw);
  }
  values.clear();
  const a = saveReview('opo',0,{raw:null},[row],[]);
  const b = saveReview('opo',0,a,[row],[-1]);
  expect(saveReview('opo',0,a,[],[]).unavailable).toBe(true);
  values.set(PROFILE_RESET_STORAGE_KEY,'1');
  expect(saveReview('opo',0,b,[],[]).unavailable).toBe(true);
  expect(values.get(key)).toBe(b.raw);
  vi.stubGlobal('localStorage',{getItem:()=>null,setItem:()=>{throw Error('quota');}});
  expect(saveReview('opo',0,{raw:null},[row],[]).unavailable).toBe(true);
  vi.stubGlobal('localStorage',{getItem:()=>{throw Error('disabled');}});
  expect(readReview('opo',0).unavailable).toBe(true);
});
