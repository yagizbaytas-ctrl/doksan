// Birleştirmeden sonra: tüm zamanlara açılınca aynı olan soruları çıkarır,
// Niş'ten Normal'e geçenleri günlük sete ertesi günden itibaren sokar (o günün seti değişmesin).
import fs from 'node:fs';import path from 'node:path';import {execSync} from 'node:child_process';
import {bankaOku,bankaYaz} from '../bank/lib/banka.mjs';
const f=path.resolve(import.meta.dirname,'../../index.html'),h=fs.readFileSync(f,'utf8');let B=bankaOku(h);
const eski=new Map(bankaOku(execSync('git show HEAD:index.html',{cwd:path.dirname(f),maxBuffer:1e8}).toString()).map(p=>[p.id,p]));
const GUN=process.argv[2]||'2026-12-23',CIK=['tm-kk-141-36','slkral59'];
let t=0;for(const p of B){const e=eski.get(p.id);if(e&&e.d==='X'&&p.d!=='X'){p.t=GUN;t++}}
// Bugünün günlük setindeki soruların eski cevapları eski puanıyla kalır (gün içinde oynayanlar arasında fark olmasın)
const BUGUN=(process.argv[3]||'eu-kk-31-27,tm-sat15,eu-ku-16-bel').split(',');
for(const p of B)if(BUGUN.includes(p.id)){const e=eski.get(p.id),m=new Map(e.a.flatMap((a,i)=>a.split('|').map(x=>[x.toLocaleLowerCase('tr'),e.r[i]])));
  const o=p.a.map((a,i)=>[a,a.split('|').map(x=>m.get(x.toLocaleLowerCase('tr'))).find(x=>x!==undefined)??p.r[i]]).sort((x,y)=>x[1]-y[1]);p.a=o.map(x=>x[0]);p.r=o.map(x=>x[1])}
const n=B.length;B=B.filter(p=>!CIK.includes(p.id));
fs.writeFileSync(f,bankaYaz(h,B));console.log(`Çıkarılan ${n-B.length} · ertesi güne bırakılan ${t} · banka ${B.length}`);
