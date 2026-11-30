"""Support and ranking are separate; neither is a truth certificate."""
from collections import Counter,defaultdict
from math import isfinite,log1p
def supported_closure(asserted, justifications, withdrawn=()):
    """Least fixed point; alternate justifications survive retraction, bare cycles do not."""
    removed=set(withdrawn)
    current=set(asserted)-removed
    rules=[(target,set(required)) for target,required in justifications]
    while True:
        nxt=current|{target for target,required in rules if target not in removed and required<=current}
        if nxt==current: break
        current=nxt
    return {'supported':sorted(current),'active_reasons':{
        target:[sorted(req) for t,req in rules if t==target and req<=current]
        for target in sorted(current)}}

def taxonomy_ancestors(edges, node):
    """Ancestors in an explicitly acyclic narrower-to-broader graph."""
    parents=defaultdict(set); nodes={node}
    for a,b in edges: parents[a].add(b); nodes.update((a,b))
    def visit(n, path):
        if n in path: raise ValueError("taxonomy contains a cycle")
        if n not in memo:
            edges=[visit(p,path|{n})|{p} for p in parents[n]]
            memo[n]=set().union(*edges)
        return memo[n]
    memo={}
    for n in nodes: visit(n,set())
    return sorted(memo[node])

def bm25(corpus, query, k1=1.2, b=.75):
    """Robertson-style term saturation with positive log(1+IDF ratio), explicit tokenization."""
    if not corpus or not isfinite(k1) or k1<=0 or not isfinite(b) or not 0<=b<=1:
        raise ValueError("invalid corpus or parameters")
    docs={k:Counter(tokens) for k,tokens in corpus.items()}
    q=set(query); n=len(docs); size={k:sum(v.values()) for k,v in docs.items()}
    avg=sum(size.values())/n
    df={t:sum(t in counts for counts in docs.values()) for t in q}
    def score(k):
        if not avg: return 0.
        norm=k1*(1-b+b*size[k]/avg)
        return sum(log1p((n-df[t]+.5)/(df[t]+.5))*docs[k][t]*(k1+1)/(docs[k][t]+norm)
                   for t in sorted(q) if docs[k][t])
    return sorted(((k,score(k)) for k in docs),key=lambda row:(-row[1],row[0]))
