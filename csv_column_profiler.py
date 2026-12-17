import argparse, csv, collections
def profile_rows(rows):
    if not rows: return {}
    out={}
    for col in rows[0]:
        vals=[r.get(col,"") for r in rows]
        present=[v for v in vals if v.strip()!=""]
        nums=[]
        for v in present:
            try: nums.append(float(v))
            except ValueError: pass
        kind="numeric" if present and len(nums)==len(present) else "text"
        info={"rows":len(vals),"missing":len(vals)-len(present),"type":kind,
              "unique":len(set(present))}
        if kind=="numeric" and nums:
            info.update(min=min(nums),max=max(nums),mean=round(sum(nums)/len(nums),4))
        out[col]=info
    return out
def main(argv=None):
    p=argparse.ArgumentParser(description="Profile CSV columns"); p.add_argument("input")
    a=p.parse_args(argv)
    with open(a.input,newline="",encoding="utf-8-sig") as f:
        rows=list(csv.DictReader(f))
    for col,info in profile_rows(rows).items(): print(col,info)
    return 0
if __name__=="__main__": raise SystemExit(main())
