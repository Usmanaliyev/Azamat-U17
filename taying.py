# from typing import List,Dict
# # numbers:List[int]=[1,2,3,4]
# # # user_ages:Dict[str,int]={"Ali":20,"Vali":25}
# # numbers.append("hello")
# # print(numbers)
# from typing import Optional
# def greed (Azamat:str)->str:
#     return f" Hello ,{Azamat}"
# def add(x:int,y:int)->int:
#     return x+y
# def maybe_age(age:Optional[int]=None)->str:
#     return f"

# from typing import Union
#
# def process(value: Union[int, str]):
#     if isinstance(value, int):
#         print(value + 10)
#     else:
#         print(value.upper())

# def parol_kiritish():
#     parol="1234"
#     def tekshirish(kiritilgan):
#         return kiritilgan ==parol
#
#     return tekshirish
# parol_funksiyasi=parol_kiritish()
# print(parol_funksiyasi("1234"))
# print(parol_funksiyasi("4567"))


#
# def matnni_qayta_ishlash(matn):
#     def clean_text():
#
# def hisoblagich():
#     son=0
#     def qoshish():
#         nonlocal son
#         son+=1
#         if son > 5:
#             son = 1
#         return son
#     return qoshish
# hisob =hisoblagich()
# print(hisob())
# print(hisob())
# print(hisob())
# print(hisob())
# print(hisob())
# print(hisob())
# print(hisob())



# import time
# def time_decorator(func):
#     def wrapper(*agrs,**kwargs):
#         start=time.time()
#         result=func(*agrs,**kwargs)
#         end=time.time()
#         print("ishlash vaqti:",end-start)
#         return result
#     return wrapper()

#
# def sanash(func):
#     n=0
#     def ichki():
#         nonlocal n
#         n+=1
#         print("chaqirildi:", n, "marta")
#         func()
#     return ichki
# def salom():
#     print("salom")
#
# salom()
# salom()
# import time
# def vaqt(func):
#     def ichki():
#         start=time.time()
#         func()
#         end=time.time()
#         print("Vaqt:",end -start)
#     return ichki
# def test():
#     time.sleep(2)
#
# test()

# def musbat(func):
#     def ichki(a,b):
#         if a>0 and b>0:
#             func(a,b)
#         else:
#             print("xatolik: manfiy son")
#     return ichki
# def add(a,b):
#     print(a+b)
# add(5,2)
# add(0,-1)


# def admin(func):
#     def ichki(role):
#         if role=="admin":
#             func(role)
#         else:
#             print("Ruxsat yoq")
#     return ichki
# def delete(role):
#     print("ochirildi")
#
# delete("admin")
# delete("user")




