from itertools import zip_longest
names=["virat","rohit","dhoni","abd"]
jersy_no=[18,45,7,17]
country=["ind","ind","ind","sa"]
ipl_team=["RCB","MI"]
res=list(zip_longest (names,jersy_no,country,ipl_team,fillvalue="#"))
print(res)