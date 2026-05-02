# 1-masala
print(""" Chaqna, chaqna, kichkina yulduz,
         Siz kimligingizga qanday hayronman!
                 Dunyodan juda balandda,
                 Osmondagi olmos kabi.
 Chaqna, chaqna, kichkina yulduz,
         Siz kimligingizga qanday hayronman """)

# 2-masala
import sys
print("Python version")
print(sys.version)
print("Version info.")
print(sys.version_info)

# 3-masala 
import datetime
now = datetime.datetime.now()
print("Joriy sana va vaqt : ")

print(now.strftime("%Y-%m-%d %H:%M:%S"))

# 4-masala
from math import pi
r = float(input("Doira radiusini kiriting : "))
area = pi * r ** 2
print("Radiusli aylana maydoni " + str(r) + " is: " + str(area))

# 5-masala
# fname = input("Ismingizni kiritng: ")
# lname = input("Familyangizni kiriting: ")
# print("Assalomu aleykum"   +  lname + " " + fname)

# 6-masala
values = input("Vergul bilan ajratilgan bir nechta raqamlarni kiritng: ")
list = values.split(",")
tuple = tuple(list)
print('List : ', list)
print('Tuple : ', tuple)

# 7-masala
filename = input("Fayl nomini kiriting: ")
f_extns = filename.split(".")
print("Fayl kengaytmasi : " + repr(f_extns[-1]))

# 8-masala
color_list = ["Red", "Green", "White", "Black"]
print("%s %s" % (color_list[0], color_list[-1]))

# 9-masala
exam_st_date = (11, 12, 2014)
print("Imtihon boshlanadi : %i / %i / %i" % exam_st_date)

# 10-masala
a = int(input("Butun sonni kiritng: "))
n1 = int("%s" % a)
n2 = int("%s%s" % (a, a))
n3 = int("%s%s%s" % (a, a, a))

print(n1 + n2 + n3)