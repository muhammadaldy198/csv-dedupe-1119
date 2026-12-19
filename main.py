# CSV dedupe sprint entry: writes the Node program text.
# Hybrid in-place compaction (cand1555), header separated, Set size trick,
# charCodeAt CR strip, first occurrence wins, order preserved.
import os

CODE = """import{readFileSync,writeFileSync,readdirSync}from'node:fs';
const i=process.env.MAKEFUN_INPUT_DIR||'/input',o=process.env.MAKEFUN_OUTPUT_DIR||'/output';
for(const f of readdirSync(i)){
 if(!f.endsWith('.in'))continue;
 const s=readFileSync(i+'/'+f,'utf8');
 if(!s){writeFileSync(o+'/'+f.slice(0,-3)+'.out','');continue}
 const a=s.split('\\n');
 if(!a[a.length-1])a.pop();
 const cr=a[0].charCodeAt(a[0].length-1)===13;
 if(cr)a[0]=a[0].slice(0,-1);
 const seen=new Set();let w=1;
 for(let k=1;k<a.length;k++){
  let r=a[k];
  if(r.charCodeAt(r.length-1)===13)r=r.slice(0,-1);
  const z=seen.size;seen.add(r);
  if(seen.size>z)a[w++]=r;
 }
 a.length=w;
 writeFileSync(o+'/'+f.slice(0,-3)+'.out',a.join('\\n')+'\\n');
}
"""


def main():
    outdir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w") as fh:
        fh.write(CODE)


main()
