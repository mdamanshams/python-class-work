# single level inheritance

# class speaker:
#     def disp_s(self):
#         print("speaker is on........")
# class on(speaker):
#     def disp_on(self):
#         print("playing song using speaker")
# s1=on()
# s1.disp_s()
# s1.disp_on()

#multi level inheritance

# class off:
#     def disp_s(self):
#         print("speaker is off")
# class on(off):
#     def disp_sp(self):
#         print("speaker is on")
# class playing(on):
#     def disp_play(self):
#         print("song is playing from speaker")
# class turn(playing):
#     def disp_turnoff(self):
#         print("turn off speaker")
# t1=turn()
# t1.disp_s()
# t1.disp_sp()
# t1.disp_play()
# t1.disp_turnoff()

#Hierarchical inheritance
#
# class ingredient():
#     def salt(self):
#         print("salt")
#     def chilli(self):
#         print("chilli")
#     def turmeric(self):
#         print("turmeric")
#     def spices(self):
#         print("other spices like cumin, black pepper,clove, bay leaf and many more.......")
#
# class biryani(ingredient):
#     def rice(self):
#         print("Basmati rice as per required")
#     def chicken(self):
#         print("chicken as per required")
#     def oil(self):
#         print("ghee and cooking oil")
#     def marination(self):
#         print("yogurt,cream,milk,spices")
#
# class mattarPaneer(ingredient):
#     def veggie(self):
#         print("mattar as per required")
#     def paneer(self):
#         print("paneer as per required")
#
# print("──── BIRYANI ────")
# b1=biryani()
# b1.rice()
# b1.chicken()
# b1.oil()
# b1.marination()
# b1.salt()
# b1.chilli()
# b1.turmeric()
# b1.spices()
#
# print("──── MATTAR PANEER ────")
# p1=mattarPaneer()
# p1.veggie()
# p1.paneer()
# p1.salt()
# p1.chilli()
# p1.turmeric()
# p1.spices()

#multi level inheritance

# class cloth:
#     def fabric(self):
#         print("polyster neede for durability")
#     def thread(self):
#         print("strong thread")
#
# class plastic:
#     def zip1(self):
#         print("strong zip")
#     def holder(self):
#         print("holder to hold the bag")
#
# class brand:
#     def gear(self):
#         print("brand gear")
#
# class bag(cloth,plastic,brand):
#     def purpose(self):
#         print("to keep books and devices")
#
# b1=bag()
# b1.fabric()
# b1.thread()
# b1.zip1()
# b1.holder()
# b1.gear()
# b1.purpose()

#hybrid inheritance
class person:
    def name(self):
        print("aman")
class student(person):
    def sid(self):
        print("219 student id")
class employee(person):
    def eid(self):
        print("217 employee id")
class workingStudent(student,employee):
    def work(self):
        print("intern in tech mahindra")

e1=workingStudent()
e1.name()
e1.sid()
e1.name()
e1.eid()
e1.name()
e1.work()