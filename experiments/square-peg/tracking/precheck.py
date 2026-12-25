import audit,json,multiprocessing,pathlib
def work(case):
 data=audit.polygon(case)
 hits,k,j=audit.independent(data)
 return (case['id'],len(hits),k,j)
if __name__=='__main__':
 with multiprocessing.Pool(5) as pool:
  for r in pool.imap_unordered(work,json.load(open('results/inputs.json'))):
   print(*r,flush=True)
