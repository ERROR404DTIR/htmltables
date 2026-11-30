#!/usr/bin/env python3
import argparse,csv,io,json,sys
from html.parser import HTMLParser
class Tables(HTMLParser):
 def __init__(self): super().__init__(); self.tables=[]; self.table=None; self.row=None; self.cell=None
 def handle_starttag(self,t,a):
  if t=='table': self.table=[]
  elif self.table is not None and t=='tr': self.row=[]
  elif self.row is not None and t in ('td','th'): self.cell=''
 def handle_data(self,d):
  if self.cell is not None: self.cell+=d
 def handle_endtag(self,t):
  if t in ('td','th') and self.cell is not None: self.row.append(' '.join(self.cell.split())); self.cell=None
  elif t=='tr' and self.row is not None: self.table.append(self.row); self.row=None
  elif t=='table' and self.table is not None: self.tables.append(self.table); self.table=None
def process(text):
 p=Tables(); p.feed(text); out=[]
 for i,rows in enumerate(p.tables,1):
  width=max(map(len,rows),default=0); rows=[r+['']*(width-len(r)) for r in rows]; s=io.StringIO(); csv.writer(s).writerows(rows); out.append({'table':i,'rows':len(rows),'columns':width,'csv':s.getvalue()})
 return out
def main():
 a=argparse.ArgumentParser(description='Extract HTML tables as CSV'); a.add_argument('file'); a.add_argument('-o','--output',help='JSON report path'); x=a.parse_args()
 try:
  result=json.dumps(process(open(x.file,encoding='utf-8').read()),ensure_ascii=False,indent=2)
  if x.output: open(x.output,'w',encoding='utf-8').write(result+'\\n')
  else: print(result)
 except OSError as e: print(f'error: {e}',file=sys.stderr); return 2
 return 0
if __name__=='__main__': raise SystemExit(main())
