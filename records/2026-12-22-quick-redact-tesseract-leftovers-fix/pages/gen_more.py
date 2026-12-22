"""gen_real.py's pages with other seeds: gen_more.py OUT GEN_REAL SEEDBASE"""
import sys
src=open(sys.argv[2]).read().replace('items(1000 + k)','items(%d + k)'%int(sys.argv[3])).replace("Path(sys.argv[1])","Path(%r)"%sys.argv[1])
exec(compile(src,'gen','exec'))
