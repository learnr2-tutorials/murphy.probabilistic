# Makes inst/tutorials/graph-embeddings/data/karate_edges.csv and karate_members.csv
# from Zachary's (1977) karate club data as transcribed in NetworkX's
# karate_club_graph() (networkx/generators/social.py, BSD-3-Clause), downloaded once from
# https://raw.githubusercontent.com/networkx/networkx/main/networkx/generators/social.py
# Usage: python make_graph_embeddings_data.py <social.py> <out-dir>
import ast, re, sys
import numpy as np
import pandas as pd

src = open(sys.argv[1]).read()
body = src[src.index("def karate_club_graph"):]
club1 = ast.literal_eval(re.search(r"club1 = (\{.*?\})", body).group(1))
matrix = re.search(r'zacharydat = """\\\n(.*?)"""', body, re.S).group(1)
C = np.array([[int(v) for v in line.split()] for line in matrix.splitlines()])
# The transcribed matrix is not quite symmetric. As NetworkX does, a pair is a
# friendship if either entry is nonzero, and its weight is the entry below the
# diagonal, which NetworkX reads last. Only the friendships are kept.
assert C.shape == (34, 34)
i, j = np.nonzero(np.triu(C + C.T))
edges = pd.DataFrame({"member_1": i + 1, "member_2": j + 1})
members = pd.DataFrame({"member": np.arange(1, 35),
                        "club": ["Mr. Hi" if m in club1 else "Officer" for m in range(34)]})
edges.to_csv(f"{sys.argv[2]}/karate_edges.csv", index=False)
members.to_csv(f"{sys.argv[2]}/karate_members.csv", index=False)
print(edges.shape, members["club"].value_counts().to_dict())
