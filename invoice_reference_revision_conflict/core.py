
from collections import defaultdict

def run(data):
    rows=data["rows"]
    if not isinstance(rows,list) or len(rows)>20000:
        raise ValueError("rows")
    versions=defaultdict(set)
    for row in rows:
        ident,revision,currency,amount=row["id"],row["revision"],row["currency"],row["minor_units"]
        if any(not isinstance(v,str) or not v for v in (ident,currency)) or type(revision) is not int or revision<0 or type(amount) is not int:
            raise ValueError("fields")
        versions[ident,revision].add((currency,amount))
    return {"conflicts":[dict(id=i,revision=r,variants=[list(v) for v in sorted(pairs)]) for (i,r),pairs in sorted(versions.items()) if len(pairs)>1]}
