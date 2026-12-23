# import csv
# with open("aman786.csv","w")as ptr:
#     var=csv.writer(ptr)
#     var.writerow(["eid","ename","esal"])
#     var.writerows([[101,"aashik",10000],[102,"najis",95000]])

# import csv
# with open("aman786.csv","w",newline="")as ptr:
#     var=csv.writer(ptr)
#     var.writerow(["eid","ename","esal"])
#     var.writerows([[101,"aashik",10000],[102,"najis",95000]])


# import csv
# with open("aman786.csv","r")as ptr:
#     res=csv.reader(ptr)
#     data=list(res)
#     print(data)


import csv
with open("aman786.csv","a",newline="")as ptr:
    var=csv.writer(ptr)
    var.writerow([103,"uday",80000])