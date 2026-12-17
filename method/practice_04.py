class pickle:
    def __init__(self):
        self.brand="prabhasi"
    def cost(self,a,b):
        return a*b
p=pickle()
print(p.brand)
res=p.cost(23,45)
print(res)