#print("Python is so easy")
#print('Pyton\'s is so easy')
#print('"Python"')
#if 11>2:
   # print("Eleven is greater than two")
    #print("None of your buisness") this is comment



#variable 
#x=str(7)
#y=int(7)
#z=float(7)

#print(x)
#print(y)
#print(z)




x=7
y="Python"


#print(type(x))
#print(type(y))

#variable ismi _ veya harfle başlar.


#x,y,z="Apple" , "Banana" , "Green"

#print(x,y,z)

#print(x)
#print(y)
#print(z)

#a=b=c="red"
#print(a)
#print(c)

#name="icardi"
#lastname=name

#print(lastname)

#colors=["black","red","green"]
#x,y,z=colors
#print(x)
#print(y)    
#print(z)



#output variables

#x="python"
#y="is"
#z="wonderful"

#print(x+y+z) #böyle boşluksuz yazar bosluk istersen variableda bosluk yap

#x="python "
#y="is "
#z="wonderful"
#print(x+y+z)







#Global variasbles : funcitionun içinde veya dısında kullanılabilir
#functionun içinde olan variable local variabledir
#functionun içinde olan bir local variable ı global a global koduyla dönüştürüp functionunun dışında kullanabilirsin
'''
text="marvellous"

def  myFunction():
   
   text="fantasic"
   print("Pyton is "+text )
    
myFunction() 

#

print("Pyton is "+text )'''

'''
number=7
#print(number)
number=19
#print(19)

number=number*2
print(number)'''



# name="Coga" # data type string str
# age=19 #int integer
# weight=78.13 # float 
# comp=2j #complex

# toplama ile int ve str birleştiremezsim tür dönüşümü yapabilirsin
#print("isim:",name,"yaş:",age,"kilo",weight,"karmaşık sayı",comp)

 #print("isim",name+"yaş:",age+"kilo",weight+"karmasık",comp) yanlıs
'''
print("isim ",name+ " yaş ",str(age)+" kilo ",str(weight)+" karmasık ",str(comp))

print(type(name))
print(type(age))
print(type(weight))
print(type(comp))'''

'''
myList=["Apple","Banana","Chery","Waterwalon"]
print(myList)
print(type(myList))'''

#myTuple deki değeler değiştirilemez listedekiler değiştirilebilirken tuple dakiler değiştirilemez önce list e donüştürülmeli
'''
myRange=range(10) # 10 a kadar sayı dizisi oluştur
print(myRange) # * sunu koy acıkca
print(*myRange)
print(type(range))

myDict={"name":"Coga","age" :19} # dick data type 
print(myDict)'''
 
'''myBool=False  # aktif mi pasif mi
print(type(myBool))
print(myBool)


x=None #null data type
print(x)
print(type(x))
'''




#x=str("Hello Python")
#x=str(8)
#x=str(2.1)
#x=str(False)

'''
x=int(8.1)
x=int(False) # 0 a donüştürdü
x=int(True) #1 '''

'''
x=float(2) #metınsel ıfade floata adonusemsz

x=float("Coga") #mistake


print(x)
print(type(x))

'''

#x=list(("scoda","bwm","audi"))
#x=tuple(("scoda","bwm","audi"))
#x=set(("scoda","bwm","audi"))
#x=frozenset(("scoda","bwm","audi"))  
#x=range(7)   
#x=dict(team="Chealse",captain="Hazard")                            
x=bool(-1)    # bu tür de 0 dışında her değer True dur                            
                               #x=complex(0,-2)


#print(x)
#print(type(x)) 


# \n satır atla satır sayısını verir
'''
x=9
y=2.01 # float türünde E Li yazım da olabilir E 10 üzeri bişeyi ifade eder
z=3j
k=19E4

print("int:",x,"\nfloat:",y,"\ncomplex:",z,"example:",k)
'''
'''

pi=3.14159

radius_of_circle=float(input("radius:"))
area_of_circle=pi*radius_of_circle*radius_of_circle
circumference_of_circle=2*pi*radius_of_circle

print("Area:",area_of_circle)
print("Circumference:",circumference_of_circle)

num1=int(input("enter a first number")) # input data girişi için gerekli funcction
num2=int(input("enter a second number"))

sum=num1 + num2 
print("sum of number:",sum)
'''


'''
import random
 # random.seed(4) değişmeyen random sayı için bunu yaz

print(random.random())                        #rastgele bir sayı cagırır                                  # bu function rastgele sayı sağlar bilgisayar sayacına göre ancak sayıyı kednimiz atarsak o sürekli değişmez       

 
state=random.getstate()                       # random.getstate() altındakı rastgele sayıyı kaydeder

print(random.random())                      
 
random.setstate(state)                       # kaydedilmiş rastgele sayıyı aynenn yazdırır altındaki degısen sayı koduyla

print(random.random())

random.setstate(state)

print(random.random())
random.setstate(state)
print(random.random())
'''

# getranbits(x) x boyutunda bir sayı üret

#import random
'''
random.getrandbits(8) 
print(random.getrandbits(8))

#randrange belli bir aralıkta sayı döndür ve örnek 1,10 aralıgında 1 i dahil eder ancak 10 u dahil etmez 3. parametresinde sayı olursa o sayı kadar arttır demektir 
'''
 #random.randrange(1,10,3)

      #random.randrange(1,10)

#print(random.randrange(1,10,3))
 
#print(random.randint(1,5)) # randindt 1 in yanında 5 ide dahil eder 


'''
import random

myList=["Audi","Bmw","Honda",]
text="python"
print(random.choice(myList))     # CHOİCE functionu kumeden rastgele seçer 
print(random.choice(text)) 

'''
# import random
# myList=["X","Y","M","Z"]
# print(random.choices(myList,weights=[10,1,1,1],k=10))  #choices 3 parametrelidir variable,weights = hangisi daha agırlıklı olsun,k= kac tane deger olsun
'''
import random

myList=["X","Y","M","Z"]
random.shuffle(myList)   #shuffle listedeki dataların yerlerini rastgele değiştirir
print(myList)
''' 

 
# import random
#myList=["X","Y","M","Z"]
#print(random.sample(myList,k=2))   # sample k daki sayı kadar değeri.
#print(random.random()) # random 0 ile 1 arassında rastgele ondalıklı sayı getirir

#print(random.uniform(30,70)) #uniform aralık seçtriri ondalık sayı için

#print(random.triangular(30,70,69)) # 3. parametre ağırlığı nereye vreceğini ifade eder daha çok 69 a yakın floatlar çıksın

#print(random.betavariate(1,8)) # betavariate kodu 1 .paramete ne kadar kucukse 0 a okdr yaklasır ne kadar yuksekse 1 yaklasırc
#print(random.betavariate(8,1))
# print(random.gauss(100,50)) #sayı döndürür


# print("It's alright")
# print('He is called \'big boy\'') #burada \işareti tırnak içinde tırnak kullanmamızı sağlar

# # text="""There is a someone to help
# # living is good
# God is good                         
# multiline strings
# """
# print(text)  


# # cars=["Bmw","X","Y"]
# text="Python, is good"
# # print(cars[0]) #burada sıralamalar 0 dan baslar 0= bmw stringlerde bir arrpay dir
# print(text[7])  
'''
text="Python is weird"
for x in text:  #dongü
    print(x)
    print(len(text)) #len burada boşluklarla beraber karekter sayını verir
    print("python" in text )
    print("Python" in text )     #in kodu variable in icinde bulunuyormu bulunmuyormu bulunuyorsa true tersı ıse false
    search="weird"
    print(search in text )

if search in text:   #if in calısmassı için doggru olması lazım
    print("I am 'coga'")

if "python" in text:
    print("ı am coga")       
     
if "python" not in text:
    print("Dont")                         # not in yokmu kontrolu yapar yok ve dogru yazdırır


 '''
 


# silicing strings saymaya sıfırdan başla


# text="Python is weird"
# print(text[1:5]) #gordugun gibi stringleride array gibi kullanır [1:5] burada 1den baslar 4 dahil yazar 5 i yazmaz
# print(text[:5])  # böyle ise 0 dan başlar 4 e kadar 4 dahil 1
# print(text[5:]) #böyle yaparsan da 5 ten başlayıp son karektere kadar alır
# print(text[-3:-1]) # üstteki kodlarda soldan sağa idi , burada tam tersi sağdan sola ve ilk inkesi alma işi de sağdan sola yön değiştirdi

#string concatenation (birleştirme)

# text="python"
# text1="is weird"
# result=text +" "+ text1 #bunu yap
# #result=text + text1 # böyle yazarsan boşluksuz birleştirir boşluk istersen az sonra örneği geliyor
# print(result)


# modift strings and escape charecters

#text=" Python is doing well "
# print(text.strip())   #pytonda boşluklarda birer karekterdir bu kod sağdan ve soldan dilimleme yapar boşlukları giderir.
# print(text.upper())  #upper büyük harfe donustur
# print(text.lower())  # lower kucuk harf
# print(text.replace("P","a"))  #değiştirme ilk parametre değişecek harf ikincisi neyle değişceği

# text1="Hello, Python! java,c#"
# print(text1.split(","))
# print(text1.split("!"))   # BU KOD split içine yazdıgımız işarete gore bir listedekeki elemanlar gibi ayırır


# # escape characters
# x="Python\n \\ is \"doing\" well" # örnekte belli , backslash tek başına yazamazsın 2 defa yaz ,\n aşağı satıra geç
# y="Amasyaa\rSuluov"  #buradaki \r sağdakini soldaki üzerine yazdırır
# z="He\bllo\b\bPYTHON"  # \b sağdakini soldakninin üzerine kaydırır soldaki silinir  de denir tek tek
# print(z)

#string formatlama
# name="Coga"
# age=34
# text="My name is {},I am {}".format(name,age) #format strgingler ve sayıların birleşmesini tür değiştirmeden sağlar
# text1="My name is {1},I am {0}".format(name,age)   
# text2=f"My name is {name},I am {age}" #buda formatın kısa hali f-stringsp t
# #print(text2)  #   text="my name is coga, I am "+ str(age)(text)
# price=19.1234
# text3=f"The price is {price:.2f} turkish liras"
# print(text3)  
'''
midterm_exam_score=input("ENTER THE MİDTERM EXAM GRADE:")
final_exam_score=input("ENTER THE FİNAL EXAM GRADE:")
average_score=(float(midterm_exam_score) + float(final_exam_score))/2
result=f"your midterm exam score is{midterm_exam_score}\n your final exam score is {final_exam_score}\n your average score is {average_score}\ngood luck :)"
print(result)
'''

# text="Welcome to my world , WELC2OM3E TO MY WORLD"
# result=text.capitalize() # capitalize ilk baştaki harfi büyük yazdırır.
# # print(result)
# result1=text.casefold() # casefold ile lower eş görevli ancak casefold daha gucludur lowera gore daha yavaştır ancak daha fazla karekteri küçük harfe dönüştürebilir ve özel işaretleri 
# # print(result1)

# result2=text.title() # title her kelimenin sadece ilk harfi büyük olacak şekilde tekrar dizayn eder ancak bir kelimeler de sayı varsa sayılardam sonraki her harfide büyük yazar 
# #print(result2) 

# result3=text.swapcase() # swapcase  stringlere tam tersini yapar büyükse küçük küçükse büyük.
# # print(result3)

# result4=text.islower() #tüm harfler kucuk mu dıye  sorar    isupper kodu ise tüm harfler büyük mü diye soracak
# if(result4):
#     print("there isn't any problem")
# else:
#     print("there is a problem")
   

# result5=text.isupper()
# if(result5):
#     print("there is a no problem")
# else:
#     print("warming!")



# text1="Hello Python"

# result6=text1.center(20) #center kodu parantez içine yazdığın değer kadar sağdan ve soldan ortalar.değerin yanı boş ise boşluk alır başka birşey istersem "a" yaz (sayının yanına)
# result7=text1.center(30,"-")
# print(result7)


# bilgisayarda elektrik geçen devreler vardır eğer devrede elektrik yok ise volt 0 dır var ise yaklaşık 5 v dur yanı elektrık gecmedıgınde değer 0 geçtiğinde 1 dir
# print(bin(128)) #2 li sisteme çevirirr
# print(ord("A")) # 10 luk sisteme çevirir
# print((258).bit_length()) # en az gereken bit sayısını bulur 
# text="Ç"
# #=text.encode("ascii") #ascii de Ç YOK yazamazsın encode binary forma dönüştürür.
# result=text.encode("utf-8")
# print(result)

#(int("61",16)) #16 lık sisteme göre 61 i yaz
# resut=('ç'.encode("utf-8")) #encode binary dönüştürür ancak python 16 lık gösterir 
# print(type(resut))
# print(int("c3a7",16)) # int 10 luk sisteme çevir der 
# print(bin(50087))
# print((50087).bit_length())

# text= "Welcome to my world.My world is python"
# result=text.count("world",10,19) # count kodu içinde kaç tane olduğunu sayar aralıkta verebilirsin
# print(result)


# text="Welcome to my world.My world is python"
# result=text.startswith("to") # diyor ki to ile mi başlıyor yanlıssa false dogruysa true 
# print(result)
# result1=text.startswith("c",3,9) #parametreler başlangıc bitiş noktası gibi düşün 
# print(result1)

# result2=text.endswith("my",5,13) # my la mı biiyor sorusunu sorar
# print(result2)
# # # text="Welcome to my world.My world is python."
# text1=1

'''
print(text1.expandtabs(5)) #bosluk 5 olur 
print(text1.expandtabs(10))
print(text.find("world")) #find kodu başlangıç indeksini söyler örneğin w 14 e denk gelir bundada aralık belirtebiliriz 
print(text.find("o",6,15)) # eğer aranan değer yoksa -1 verir varsa pozisyonu verir
print(text.index("earth")) # bu da findin aynısı ancak bu aranan kelıme yoksa kod hata veirir finde ise -1 


text="Welcome to my world.My world is python."
text1="p\ty\tt\th\to\tn" # \t bi tab bosluk bırakır

print(text1.expandtabs()) #bosken 8 bosluk yazar aralara


print(text.find("w")) #find kodu başlangıç indeksini söyler örneğin w 14 e denk gelir bundada aralık belirtebiliriz 
print(text.find("o",6,15))
text="Welcome to my world.My world is python."
text1="p\ty\tt\th\to\tn" # \t bi tab bosluk bırakır

text="Welcome to my world.My world is python."
text1="p\ty\tt\th\to\tn" # \t bi tab bosluk bırakır
t(text1.expandtabs()) #bosken 8 bosluk yazar aralaraprint(text1.expandtabs(5)) #bosluk 5 olur print(text1.expandtabs(10))print(text.find("world")) #find kodu başlangıç indeksini söyler örneğin w 14 e denk gelir bundada aralık belirtebiliriz print(text.find("o",6,15)) # eğer aranan değer yoksa -1 verir varsa pozisyonu verir
# print(text1.expandtabs()) #bosken 8 bosluk yazar aralara

 # bu da findin aynısı ancak bu aranan kelıme yoksa kod hata veirir finde ise -1 


  '''

'''
text="Welcome to my world."
text1="abc"
text2="1232140"
text3="\u0032" # 2 
text4="\u0048" # H
print(text.isalnum()) #sadece harf ve sayı varken true boslul - vb varsa false

print(text1.isalpha()) # bu kod sadece harf olcak ve alfabetik sıra olacak ancak böyle true diğer durumlarda ise false 

print(text.isascii()) # ascii da varmı onu soruyo varsa true ç yok mesela false

print(text.isdecimal()) # sadece sayıdan oluşuyor mu diye soruyor olusuyorsa true olusmuyorsa false 
print(text2.isdecimal())# true # ıcerde bosluk  bile olsa false verir

print(text3.isdecimal()) # sayı  ise true
print(text4.isdecimal()) # harf olduug ıcın false
'''

# text="The price is only {price:.2f} turkish lira" # {} yer tutucu 
# text1="My name is {fname},I'm {age} years old".format(fname="Coga",age=19)
# text2="My name is {0},I'm {1} years old".format("Coga",19) #striner "yazılmalı" indeks kolaylık sağlar değiştirmede 
# text3="My name is {},I'm {} years old.".format("Coga",19) #boylede bir sıkıntı çıkmaz
# # print(text.format(price=70))
# # print(text1)
# print(text2)


# text="we dont have {:<10} children"  #  have den sonra 10 birim boşluk bırak ve sola yakın yaz
# print(text.format(2))
# text1="we dont have {:>10} children"  #sağa hizala
# print(text1.format(2))
# text2="we dont have {:^10} children" # :^ merkeze yaz demek
# print(text2.format(2))

# text="The result is {:=10}" # sayının işaretini sayıdan ayırır sola doğru  , poizitif sayıda artı yı göstermez
# print(text.format(-2))   


# text1="The temperature is between {:+} and {:+} degrees celsius" # bu da sayı pozitif olsa bile + göster demektir 
# print(text1.format(-3,12))

# text1="The temperature is between {:-} and {:-} degrees celsius" # + göstermez 
# print(text1.format(-3,2))  


# texT="The temperature is between {: } and {: }" # eğer boşluk bırakırsan - li sayıda boşluk - yerıne geçer pozitif sayıda ise direkt boşluk yerimne geçer
# print(texT.format(-3,2))

# texd="the universe is {:,} years old" # :, binlik ayırıcıdır 3 basamakta bir , atar
# print(texd.format(13900000000000))
# texd1="the universe is {:_} years old"  #buda :_ bnlik ayrıııcıdır 3 basamataka bir _ atar 
# print(texd1.format(13900000000000))

# texd2="The binary version of {0} is {0:b}" # x:b x i binaryı dönüştür 
# print(texd2.format(6))

# texd3="The binary version of {0} is {0:c}" # x:c x i unicode sistemindeki karektre dönüştürür dönüştür 
# print(texd3.format(350))


# texd2="The binary version of {0} is {0:d}" # x:b x i binaryı dönüştür 
# print(texd2.format(6))

# texd3="we have {:d} children" # 2li sayı sisteminden birşey girersek ondalıklıya dönüşecek 0b ikili sayıların ifade biçimidir 0x ise hexadecımal oldugnu ifade eder 
# print(texd3.format(0b101))


# text3="The price is only {:.2f} turkish lira" # f kaç basamak gösterdıgımızı ıfade eder 2f yani . dan sonra 2 basamak daha göster 
# print(text3.format(123))
# text4="The price is only {:.2f} turkish lira"
# print(text4.format(123.237)) # yuvarladı
# text5="The price is only {:f} turkish lira" #sadece f bırakırsan virgülden sonra 6 basamak getirir.
# print(text5.format(32.1231293044))


# text5="the octal version of {0} is {0:o}" #octal sayıyı böyle göster
# print(text5.format(12))

# tect="the hexadecimal version of {0} is {0:x}" # 0:x hexadecımal gosterır  büüyk X ise büüyk yazar :n düZ NUMBER formatıdır aynen yazar
# print(tect.format(1250))

# text01="your number is {:.0%}"
# print(text01.format(0.52))



# text="129310923"
# x="\u0032" # 0
# y="\u00B2" # üstsel sayı
# # result=text.isdigit() # is digit hepsi rakammı  diye sorar ona göre true false cıkarır
# print(x.isdigit())
# print(y.isdigit()) #bunlarıda gorudugun gıbı sayı olarak kabul eder
# print(int(x,16)) #burdanda sayı oldugu bellı zaten bilgisagar onu sayı gıbı gorur


# a="Coga"
# b="Coga123"
# c="05coga"
# d="coga is"
# e="cooga_is_hero"

# print(a.isidentifier()) #  a dan z ye harfler olabilir 0-9 a rakamlar da olabilir ancak sayıyla başlayamaz ve _ bunu da içerebilir isidentifier = tanımlayıcı
# print(b.isidentifier())
# print(c.isidentifier())
# print(d.isidentifier())
# print(e.isidentifier())

# text="219391293"
# print(text.isnumeric()) # text sadece sayıdan oluşuyorsa ise True diğer türlerde ise False yazdırır (sadece sayı olmalı mesela - li bir sayı veya floatlı bir sayı yazamayız çünkü ozaman sadece sayıdan oluşmuz olmaz işaretler de bizim için bir karekterdir.) üstsel sayılarıda algılar unicode da

# text="Coga \b Bey"
# result=text.isprintable() #ekrana yazdırılabilen karekterlerden oluşuyorsa true değilse false /r /n falan mesela false verir
# print(result)

# text="            "
# result=text.isspace() # isspace kodu ile bir stringdeki metnin içersinin tamamen boş olup olmadığını kontrol ederiz
# print(result)

# text1="Hello , Welcome to Python world." 
# result=text1.istitle() # kelimelerin hepsinin baş harfi büyük ise true değilse false 
# print(result)
# result1=text1.title()
# print(result1)
# result2=result1.istitle()
# print(result2)


# names=("Turkey","USA","Germany")
# result="-".join(names) #join birbirine katar yani tek strinde yazar ve ayrıştırıcı eklmememize olanak sağlar.
# mySeperator="***"
# print(result)
# result1=mySeperator.join(names)
# print(result1)

# text="Cogahan"
# result=text.ljust(15,".") # ljust stringi sola yaslar ve karakter saysııyla birlikte girdiğimiz sayıyı kadar yanındaki charecter den yazar
# print(result,"is my favoriye character")

# result1=text.rjust(15,".") # buda tam tersini yapar
# print(result1,"is my favorite character")



# text="   BMW   "
# result=text.strip() #sağdan soldan ayıklama yapar içi boş olduğu için boşlukları ayıklayacak. eğer ...x... varsa bosluugun içine (.) gireriz onları kaldırır.
# print("of all cars",result,"is ny favorite")
# print("of all cars",text,"is my favorite")  #gördün

# result1=text.lstrip() # left soldaki boşlukları ayıkladı
# print(result1)
# ayıkladı
# result2=text.rstrip()
# print(result2,"LOOK")  # right sağdaki boslugu 


# text="Hello,Python"
# result=str.maketrans("P","z","n") #P NİN YERİNE z yaz demek 3.parametresinde ise cıkarılmak istenen karakterler yazılır
# print(text.translate(result)) # değer değiştirne işlemleri
# myDict={80:84,108:65}
# result1=str.maketrans(myDict)
# print(text.translate(result1))


# text="I could eat strawberry all day"
# result=text.partition("strawberry") # parçalara ayırma kodu strawberrye göre ortada olcak şekilde tuple liste yöntemıyle , eğer içinde olmayan bir string girilirse 2 ve 3 . parcalar bos olur 
# print(result)



# text1="I could eat strawberry strawberry strawberry all day"
# result1=text1.replace("strawberry","pineapple",2)
# print(result1)i

# text1="I could eat strawberry strawberry strawberry all day"
# result1=text1.rpartition("strawberry") # rpartition derki senin () içine yazdığın şey ens son neredeyse orayı baz al merkeze al
# print(result1)

# text1="I could eat strawberry strawberry strawberry all day"
# result1=text1.rfind("strawberry") # () yazılan en son neredeyse onun konumunu getirir.
# print(result1)


# text1="I could eat strawberry all day,banana is my favorite, fruit"
# result2=text1.split(",") # split kare parantezli liste oluşturur içine girdiğimiz karektere göre ikinci parametresi kaç kez parcala sorusuna cevap verir 
# result3=text1.split(",",1)
# print(result2)
# print(result3)

# text1="I could eat strawberry all day \n banana is my favorite \n fruit" #
# result=text1.splitlines(True) #splitlines satıra göre listede ayırır False yaızlırsa \n i yazmaz True yazarsa \n de yazar
# print(result)


# text="70"
# result1=text.zfill(10) #zfill karekterın kendısıyle bırlıkte toplam karakter sayısı 10 olcak sekılde sıfırla doldurur.
# print(result1)




# condition

# if 7>70: #if doğruysa calıstırır yanlıssa allttakı conditionu calıstırır
#     print("firs number is greater than second number")
# elif 70==7:
#     print("firt number and second number are equal")
# else:
#     print("firt number is less than second number")


# print(7>4) #true cıkar
# print(7==1) # false cıkasr 

# x=19
# y=70

# if x>y:
#     print(x,"is greater than",y)
# else:
#     print(x,"is less than",y)


# x=bool("")         #içi " böyle yada direkt boş " boş veya sıfır ise false döner diğer tüm durumlarda ise true döner tuple list onlardada boş ise içinde veri yoksa false 
# print(x)


# y="70"
# print(isinstance(x,int)) #bool mantığı

# num1=3
# num2=4
# result=num1*num2 
# print(result)
# result1=num1/num2 #/ normal böler
# print(result1)
# result2=num1 % num2 # % kalanı verir örnek cevap = 3 
# print(result2)
# result3=num2%num1 #1 
# print(result3)
# result4=num1**num2 # exponent üs alma
# print(result4)
# result5=num1//num2 # cıkan sonucta tam sayıyı yazar örnek 0
# print(result5)
# result6=num2//num1
# print(result6)


# x=7
# x+=25 # atanmış x değerine e 25 i de ekle yeni x değerimiz 32 olsunm
# print(x)

# k=10
# k-=12 #atanıms 10 değerinden 12 yi cıkar yenı sonuc k olsun
# print(k)

# l=5
# l*=3 # 5 ile 3 ü çarp yeni ddeğer l olsun
# print(l)

# z=3
# z/=3 # 3 ü 3 e böl dğer z olsun
# print(z)

# h=5
# h%=4 #  5 i 4 # e böl kalanı yaz
# print(h)

# m=9
# m//=4 # 9 u 4 e böl tam sayıyı yaz
# print(m)

# u=2
# u**=7 # 2 üzerş 7
# print(u)


# x=5 # 00000101 = 5 , 00000011=3 sadece 2 üzeri 0 eşlenir cevaop 1 
# x &=3 # & bu and operatorudur dogru olması ıcın ıkı değer de dogru olmalı yani 1 olmalı bu işlem şudur x i binaryi dönüştür 8 bitte yaz 3 üde yaz sonra bunların rakamlarını birbiriyle eşle ikiside 1 ise onları al diğerleini alma 2 üzeri şeklinde yaz cıktı odur 
# print(x)

# z=5
# z |=3 #  or burdada 0 0 eşleşmeleri dısındakılerı alcaksın ve exponent seklınde toplaucaksın
# print(z)

# a=5
# a ^=3 # bu da xor dur ,or dan tek farklı  1 1 de yanlıstır bunda bu derkı sadece bırı sağlayacak
# print(a)

# x=16 
# x >>=2 # right shift sayıyı 2 nin kuvvetlerine böl demektir yani 2**2 2 üzeri2  aslında bu işlem binary de =2 yani sayıları 2 birim sağa kaydır 
# print(x)

# y=16
# y <<=4 # left shift sayıyıs 2 nin kuvveleriye çarp demek 2 üzeri 4 4 biirm sola kaydır 
# print(y)

#x=10
#print(x :=1) # print(x :=) artık yeni değer bu der

# x=19 bu atamdır x==19 bu ise x 19 a eşit mi onu inceler
# x=19
# y=1
# print(x==y) #sonuc false 

# x=19
# y=19
# if x==y:
#     print(f"{x} and {y} are equal")
# else:
#     print(f"{x} and {y} are not equal")


# x=19
# y=19
# if x!=y:
#     print(f"{x} and {y} are not equal")
# else:
#     print(f"{x} and {y} are  equal")


# x=16
# y=16 
# if x>=y: # aynı mantık x<=y: bu da küçük eşit operatörü
#     print(f"{x} is greater than {y} or {x} and {y} are equal")
# else:
#     print(f"{x} is less than {y}")


#     print(f"{x} is less than {y}")

# x=19
# y=19
# if x!=y:
#     print(f"{x} and {y} are not equal")
# else:
#     print(f"{x} and {y} are  equal")


# x=15
# y=16 
# if x>=y:
#     print(f"{x} is greater than {y} or {x} and {y} are equal")
# else:
#     print(f"{x} is less than {y}")



# realPassword="0555123"
# myPassword=input("Enter the password:")

# if realPassword == myPassword:
#     print("congratulations! It is the correct password")
# else:
#     print("Sorry! That is the wrong password")
 



# number=int(input("Enter a number"))

# if number <0:
#     print("The entered number cannot be less than zero")
# elif number%2==0:
#     print(f"{number} is an even number")
# else:
#     print(f"{number} is an odd number")




# x=7
# print(x>5 and x<9) # ikisinide sağlamalı
# print(x>5 or x<1) # tekini saglasa yeter 

'''
score=int(input("enter the score : "))

if score<50: 
    print("you failed the exam")
elif score>=50 and score <=85: 
    print("you passed the exam")
else:
    print("you are amazing")
'''



#x=9
#print(not(x>3 and x<10)) # and 2 si de doğru değer 1 not değili al demektir yani 0 döncektir yani false 

# score=int(input("enter the score:"))

# if not(score>=50): # score 50 den büyük veya eşit değilse
#     print("you failed the exam")
# else:
#     print("you passed the exam")


# x=["BMW","AUDİ","HONDA"]
# y=["BMW","AUDİ","HONDA"]
# z=x
# print(x is z) # true cunku aynısı
# print(x is y) # false cunku bunlar farklı nesne variable
# print(x==y) # içindekileri karşılaştırır evet true


# x=["BMW","AUDİ","HONDA"]
# y=["BMW","AUDİ","HONDA"]
# z=x
# print(x is not z) # is in değili dir bunlar aynı nesne mi evet aynı nesne ama değili hayır yanı false
# print(x is not y) # 
# print(x==y) 

# fruit=["strawberry","grape","pinapple","banana"]
# print("apple" in fruit) #in varmı diye sorar var true 
# print("orange" not in fruit) # not in yok mu yok true 

# x=6 & 3 #bit düzeyinde 
# print(x)

# x=6 | 3 
# print(x)

# x=~245
# print(x) # ~ işaretbir fazlasının değilini getirir



# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------


#listeler birden fazla veriyi tek bir variable da saklamak içi kullanılır 
# list tuple set dictionary = array



# listeler köşeli parantezlerle oluşturlur , sıralı, ve her bir item değiştirilebilir ,tekrar tekrar yazılabilir aynı elemanlar,itemleri indeksleme yöntemiyle tutar.
'''
fruit=["Grape","Orange","Strawberry","Pinapple","Melon","Watermelon"]
print(fruit[0]) # 0 dan başlayarak indekslenir seçmek istersen böyle yap 
print(len(fruit)) #listedeki item sayısını bilmek istersen len kullan 

myNumber=[1,2,3,4,5] #listemde sayıları da tutabilirim
myBoolean=[True,False,True] # bool verileride tutabilirim

myList=["coga",120,True] # böyle karmaşık yapılı da tutabilirim
print(myList) # list için illa köşeli paranteze gerek yok şöyle de yapabilirsim
myList1=list(("Grape","Orange","Strawberry","Pinapple","Melon","Watermelon")) # böyle 
print(myList1)

'''
#tuple özellikleri = sıralı , itemler değiştirilemez,ıtemleri tekrar tekrar kullnaaiblriisn
# set özelliklerli = sıralı değil  , değiştirilemez,yinelenemez
#dictionary= sıralı , değiştirilebilir ,yinelenemz 

# fruit=list(("Grape","Orange","Strawberry","Pinapple","Melon","Watermelon"))
# print(fruit[2:5]) # 2. indeksten başla 5 e kadar yaz 5 dahil değil [:5] 0 dan 5 e kdar yaz
# print(fruit[-4:-1]) # bunda sağdan başlıyoruz  bu sefer soldakini yazıyoruz -1 i yazmıyoruz

# fruit[4]="Cherry" #değiştirme
# fruit[1:3]="x","y" # veya ["x","y"]
# print(fruit)
# fruit[1:2]=["Cherry","Banana"]
# print(fruit) # goruyosun tek veri seçmişiz ancak 2 veri değiştirmek istiyoruz bu durumda sectıgımız verı yerıne dırekt 2ını yazar yani veri ekleriz
# print(len(fruit))

# fruit[1:4]=["A"] # 3 veri seçmişiz tek değişken veri var 3 nün yerine A yi yazaar


# fruit=["Grape","Orange","Strawberry","Pinapple","Melon","Watermelon"] + ["amasya","suluova"]
# fruit1=["K","P"]
# fruit1=["X","y"]
# new_fruit=fruit+fruit1
# print(new_fruit)
#fruit.append("İHA") #append listenin sonuna item eklememizi sağlar
#print(fruit)

# fruit.insert(1,"PLANE") # insert konum belirterek eklememizi sağlar 1. indeks artık yazılan olacak arasında sokacak kelimeyi
# print(fruit)
# fruit.extend(fruit1) # extend genişletmek demektir fruit i fruit 1 ile genişlet ayrıca bir listeyi bir tuple dic ile de genişletebiliriz.
# print(fruit)

# new_fruit=fruit 
# new_fruit.append("apple") # burada new frutite ekleme yaptım ancak yukarıdaki denklikten dolayı ikisine de eklenir  bu durumu çözmek için copy kullancaz


# new_fruit=fruit.copy()
# new_fruit.append("apple")
# print(new_fruit) #böylece sorun  cozulur 
# print(fruit)

# new_fruit=list(fruit) #bunlar kopyalamadır yani new fruitte bisey degısdıgınde fruitte degısıklık olmaz ayrıca fruit[:] böylede kopya oluşturabilrisin
# new_fruit.append("apple")



# import copy  #iç içe geçmiş listeler

# list1=[[1,3],[3,4]]
# new_list=copy.deepcopy(list1) #kopyalam sağlar
 
# new_list[0][0]=70
# new_list[0][1]=19
# new_list[1][1]=34

# print(list1) # değişiklik yok
# print(new_list) # değişti


#---------------------------------------------------


# fruit=["Grape","Orange","Strawberry","Pinapple","Melon","Orange","Watermelon"]

# fruit.remove("Strawberry") # en yakın straberyyi kaldırır


# fruit.pop() # pop son öğeyi kaldırır kadlırılan öğeyi görmek içinde aşağıdaki örnek
# result=fruit.pop() #print yap  indeks numarası vererek istediğini kaldırabilirsin
# print(fruit)
# print(result)

# del fruit[2] #del ile indeks seçip kaldırma yapabilirsin ya da tamamen silebilirisn
# del fruit  #liste silindi 

# fruit.clear() #listenin içini temizler yani liste hala var
# print(fruit)

# result=fruit.index("Orange") #en yakın orange nın index numarasını söyler
# print(result)

# result1=fruit.count("Orange") #count listede kaç defa geçtiğini söyler
# print("orange:",result1)


#----------------------------------------------------------sort------------------------------------------------

# fruit=["Grape","Orange","Strawberry","Pinapple","Melon","Orange","Watermelon"]

# myNumbers=[70,19,34,23,7,34] 

# fruit.sort() #adı üstünde sıralama yapar a-z and sayılarda ,harflerde büyük küçük harf duyarlılıgı vardır , kucuk harflerı en sona atar orda sıralar
# myNumbers.sort()

# fruit.sort(key=str.lower)   #key str lower kodu bu duyarlılıgı kaldırır yanı hepsını kucuk harf gıbı gor der 

# fruit.sort(reverse=True) # bu demekkı ters sırala geri , z-a veya sayılardada buyuketn kucuge 
# myNumbers.sort(reverse=True)
# print(fruit)
# print(myNumbers)

'''

def mySort(x): # burada 20 ye yakınlığa göre sıralama yaptırdık 
    return abs(x-20)

myNumbers.sort(key=mySort)
print(myNumbers)'''

# bir listeyi direkt direkt tam tersine çevirmeyi istiyorsak herhangi bir sıralama ölçütü değil direkt tam tersi revese kullan = false

# myNumbers.reverse() # böyle
# print(myNumbers)



#----------------while----------------------

# i=1
# while(i<=7):
#     print(i,"-coga")
#     i+=1
# print("\ndone")


# i=1
# while(i<=7):
#     print(i,end="*") # end kodu yanyana yazdırır
#     i+=1
# print("\ndone")


# i=7
# while(i>=1):
#     print(i,"-coga")
#     i-=1
# print("done")

# i=1
# while(i<=7):
#     print(i,end=" ")
#     if(i==4):
#         break  #donguden tamamlanmadan cık demektır i 4 oldugunda cık
#     i+=1
# print("\nend")


# i=1
# while(i<=7):
#     print(i,end="-")
#     if(i==4):
#         continue  # continue derki benden sonrakilere bakma başa dön döngüye devam et
#     i+=1
# print("\ndone") # yanı 1 2 3 4 4444444444444444444444444444444 sonsuza  kadar



# i=1
# while(i<=7):
#         i+=1
#         if(i==4):
#              continue # kendimnden sonrakini calıstırma
#         print(i,end="-")

# print("\ndone")



# myNumbers=[10,13,9,4,23]

# i=0
# while(i<len(myNumbers)):
#        print(myNumbers[i],end=" ")
#        i+=1
# print("\nThe end")


# i=70
# while(i>0):
#     print(i,end="  ")
#     i-=5
# print("\ncongrulations:)")

# myNumbers=[]
# i=0
# while(i<7):
#     input_number=int(input("enter a integer:"))
#     myNumbers.append(input_number)
#     i+=1
# myNumbers.sort()
# print(myNumbers)
# 
# 
# 
# 
'''
myNumbers=[]
i=0
while(i<7):
     input_number=int(input("enter a integer:"))
     myNumbers.append(input_number)
     i+=1
myNumbers.sort()
x=0
while(x<7):             # liste oldgunu bellı etmeden yazma 
    print(myNumbers[x],end="   ")
    x+=1
print("\nTHE END ")


'''


# start_number=int(input("ENTER THE START NUMBER"))
# end_number=int(input("ENTER THE ENDİNG NUMBER"))

# while(start_number<end_number):
#     if(start_number %2 == 0):
#         print(start_number,end="__")
#     start_number+=1
# print("\nThose are even numbers between two number")


# while(True):
#     name=(input("WHAT İS YOUR NAME?:"))
#     if(name==""):
#         continue
#     else:
#         break
# print(f"It's right,your name is {name} ")



# result=1
# i=1
# number=int(input("ENTER AN İNTEGER:"))
# while(i<=number):
#     result*=i
#     i+=1
# print(f"{number}!={result}")


# fruits=["Grape","Orange","Strawberry","Pinapple","Melon","Orange","Watermelon"]
# # for item in fruits:
# #     print(item)


# fruit=["Grape","Orange","Strawberry","Pinapple","Melon","Orange","Watermelon"]
# i=0
# for item in fruit:
#     print(i,".index",item)
#     i+=1

# myNumbers=(70,123,12,23,34)
# text="python"
# for item in text:
# print(item)


# fruit=["Grape","Orange","Strawberry","Pinapple","Melon","Orange","Watermelon"]
# for item in fruit:
#     print(item)
#     if(item=="Orange"):
#      break #brek ı nereye koydugmuz cok onemlı



# fruit=["Grape","Orange","Strawberry","Pinapple","Melon","Orange","Watermelon"]
# for item in fruit:
#     if(item=="Orange"):
#         continue
#     print(item)


# print(range(8)) range 0 dan 8 e kadar sayılar yazdırır 8 dahil değildir 

# for item in range(1,19,3): # 1 den 19 a kadar yaz ancak 3 3 arttır 
#     print(item,end="  ")
# else:
#     print("\nfor loop finished!")


# number=int(input("ENTER AN İNTEGER")) # TEK SAYILARI YAZMA 
# for item in range(number):
#     if(item%2==0):
#         continue
#     print(item,end=" ")
# else:
#     print("\n     FOR LOPP İS FİNİSHED")





#     number=int(input("ENTER AN İNTEGER")) # TEK SAYILARI YAZMA 
# for item in range(number):
#     if(item%2==1):
#         continue
#     print(item,end=" ")
# else:
#     print("\n     FOR LOPP İS FİNİSHED")

# for item in range(8):
#      if(item%2==0):
#         pass   #burayı normalde boş bırakamyız ama simdilik mesela pass yazabiliriz veya ...
#      else:
#          print(item,end=" ")

#      ... #alternatif



# adjectives=["red","big","tasty"]
# fruits=["grape","strawberry","cherry"]

# for outer in adjectives: #bunu sonra ne oldugunu hatırla sonuca bakıp
#     for inner in fruits:
#         print(outer,inner)


# students=[[183,"Coga"],[192,"Michael"],[123,"Atlas"]]

# for item1,item2 in students:
#     print(f"{item1} numaralı öğrenci {item2}") 


# fruits=["grape","strawberry","cherry"]

# # for index,item in enumerate(fruits,3): # enumerate kodu hem indexi hemde itemi gösteremke için kullanılır 0 dan baslamaak istemiyorsan yanına parametre ekle
# #     print(f"{index}---{item}")


# names=["X","Y","Z"]
# ages=[32,31,33]
# for names,age in zip(names,ages): #iki listeyi tuple ile birleştirir.
#     print(f"{name}-{age}")


'''
import random

random_number=random.randint(1,100) # 1 ie 100 arasında rastgele bir sayı üret 
remaining_attempts=5 # 5 denem hakkı
score=100# başlangıç puanı
attempt_count=0 # deneme sayısı

print("Guess a number between 1 and 100")
print(f"your startingcore:{score}")

while(remaining_attempts>0):
    guess=int(input("YOUR GUESS:"))
    attempt_count+=1
    if(guess<1 or guess>100):
        print("Please! Enter a number between and 100")
        continue
    if(guess==random_number):
        print(f"Congratulations! You guessed the number number correctly on your {attempt_count}.attempt")
        print(f"Your totel score{score}")
        break
    elif(guess<random_number):
        print("try a larger number")
    else:
        print("try a smaller number")
    remaining_attempts-=1
    score-=15
    if(remaining_attempts>0):
        print(f"Remaining attempts:{remaining_attempts}")
        print(f"Current score:{score}")
    else:
        print("Unfortunately! You ran out of attemts! ı am sorry")
        print(f"Your total score:{score}")
else:
    print("Do you want to try again? Sir Dogukan Gulal ")


'''

# is_prime=True
# input_number=int(input("enter a integer : "))
# if(input_number<0):
#     print("You entered a negative number,Please enter a positive number")
# elif(input_number>0 and input_number<2):
#     print("The smallest prime number is 2'dir")
# elif(input_number==0):
#     print("Zero is not a prime number")

# else:
#     for i in range(2,int(input_number**0.5)+1):
#         if(input_number %i==0):
#             is_prime=False
#             break
#     if(is_prime):
#       print(f"{input_number} it is  a prime number")
#     else:
#         print(f"{input_number} it is not   a prime number")



# prime_numbers=[]
# input_number=int(input("enter a integer : "))
# if(input_number<0):
#      print("You entered a negative number,Please enter a positive number")
# elif(input_number>0 and input_number<2):
#       print("The smallest prime number is 2")
# elif(input_number==0):
#        print("Zero is not a prime number")

# else:
#           prime_numbers.append(2)
# for i in range(3,input_number+1,2):
#          for j in range(3,int(i**0.5)+1,2):
#           if(i %j==0):
#               break
# else:

#  prime_numbers.append(i)
# print(f"{prime_numbers}")



# number1=int(input("enter the firt number:"))
# number2=int(input("enter the second number:"))
# smaller=min(number1,number2)

# for i in range(smaller,0,-1):
#     if(number1%i==0  and number2%i==0):
#      gcd=i
#     break
# lcm=(number1*number2)//gcd
# print(f"the gcd od {number1} and {number2} is {gcd}")
# print(f"the lcm of {number1} and {number2} is {lcm}")
'''
fib_element=int(input("Enter the number of fiboracci elements:"))
if(fib_element<=0):
    print("Please! Enter a positive integer")
else:
    fibonacci_series=[]
    first=0
    second=1
    for _ in range(fib_element):
        fibonacci_series.append(first)
        temp=first+ second
        first=second
        second=temp
    print(f"the first {fib_element} elements of the fibonacci series:{fibonacci_series}")

'''


#fruits=["grape","orange","strawberry","melon"]

#for item in range(len(fruits)):
 #   print(fruits[0])
# i=0
# while(i<len(fruits)):
#     print(fruits[i])
#     i+=1


# ----------------------------list comprehenson-----------------------------
# fruits=["grape","orange","strawberry","melon"]

# # new_list=[] #g harfi geçenleri bul döngüsü kolayı var
# # for item in fruits:
# #     if("g"in item): 
# #         new_list.append(item)
# # print(new_list)

# new_list=[item for item in fruits if("g"in item)] # bak tek satırla 
# print(new_list)


# new_list1=[item for item in fruits if(item !="melon")]
# print(new_list1)



# newlist2=[k for k in fruits] #direkt böyle 
# print(newlist2)


# new=[item if item!="melon"else "banana" for item in fruits]
# print(new)


'''
# tek satırlık if kodun varsa böyle yazabilirsin

a=int(input("enter a number"))
b=int(input("enter another number"))
if(a>b): print(f"{a} is greater than{b}") #böyle 
 
print(f"{a} is greater than{b}") if(a>b)else print(f"{a} is less than{b}") # else kullancaksan böyle yapabilirsin


print(f"{a} is greater than{b}") if(a>b)else print(f"{a} and {b} are equal") if(a==b) else print(f"{a} is less than {b}")


'''

# a=1
# b=2
# c=3

# if(c>a and c>b):
#  print("Both of my conditions are correct")
#  if(a==b or c<c):
#   print("X")


 
# if(not a==b):
#  print(f"{a} and {b} are not equal")

#-----------------------
#% 40 midterm     %60 fınal
# midterm=float(input("ENTER THE MİDTERM GRADE:"))
# final_exam=float(input("ENTER THE FİNAL EXAM GRADE:"))

# average=(midterm*0.4)+(final_exam*0.6)

# if(average>=90):
#     letter_grae ="AA"
# elif(average>60):
#     letter_grade ="BA"
# elif(average<50):
#     letter_grade="CB"
# else:
#     letter_grade="FF"
# print(f"your average:{average:.2f}")
# print(f"your letter grade:{letter_grade}")



# import math 
# myNum=int(input("ENTER A NUMBER "))
# square_root=math.sqrt(myNum)

# print(f"{myNum}:{square_root:0.0f}")  # gırılen tam sayının karekoku
'''
import math
myNum=int(input("ENTER A NUMBER"))
square_root=math.sqrt(myNum)

if(square_root==int(square_root)):
    print(f"The square root of {myNum} is an integer : {square_root}")



#şöylede yapabilrisin

myNum=int(input("ENTER A NUMBER"))
square_root=myNum**0.5

if(square_root==int(square_root)):
    print(f"The square root of {myNum} is an integer : {square_root}")

'''



# minutes=int(input("ENTER THE CALL DURATİON İN MİNUTES"))

# fixed_free=50
# free_minutes=4 
# extre_fee_per_minutes=5

# if(minutes<=free_minutes):
#     total_cost=fixed_free
# else:
#     extra_minutes=minutes-free_minutes
#     total_cost=fixed_free + (extra_minutes*extre_fee_per_minutes)
# print(f"total cost for a {minutes} - minute call:{total_cost}")



# myCharacter=input("Enter a character")
# if(len(myCharacter) !=1):
#     print("Please enter only one character")
# else :
#     if(myCharacter.isalpha()):
#         print(f"The character {myCharacter} is a letter")
#     else :
#         print(f"The character {myCharacter} is not letter") tekrar bakılca



'''
fruits=("strawberry","grape","pinapple","cherry","melon","watermelon") #bu bir tuple dır parantezlerden anla değiştirilemez yinelenebilir
print(len(fruits))
#sadece bir öğedebn oluşan bir tuple oluşturmak için , koyulmallı , tuple içinde boolen ve sayılarda olabilir çoklu verileri tekli değikende tutulması olay 
fruit1=("strawberry")
fruits2=("grape",)
print(type(fruit1)) # türlere dikkat
print(type(fruits2))

complex_tuple=("COGA",34,True) #karmasık sekılde aynen boyle kulabılrısın

# tuple ı şöylede kullanabilirsin

fruits3=tuple(("strawberry","grape","pinapple","cherry","melon","watermelon")) # böyle 
print(fruits3)
'''

#fruits=("strawberry","grape","pinapple","cherry","melon","watermelon") 

# print(fruits[3:-1]) # kareli parantezin içine cagırmak istedigini yaz gelsin 1:5 yaparsaan 1 i de alcak ancak 5 i almayacak - yaparsan da sağdan başla kendin gör ifade etmek zor

# search="grape"
# if(search in fruits):
#     print(f"yes,{search} is in the fruits tuple")
# else:
#     print(f"no,{search} is not in the fruits tuple")


# numbers=(2,2,4,5)
# join_tuple=fruits+numbers #2 tuple ı birleştirmek için plus kullan
# print(join_tuple)

# multiply_tuple=numbers*3 # böyle tuple daki verileri 3 katına çıkarabilirsin değer olarak değil yazım olaral
# print(multiply_tuple)


#tuple değiştirilemez ancak hile yapabiliriz tuple ı listeye çevirebilriiz istediğini değiştir sonra tekrar tuple ı çevir

# extra_fruits=("blackberry",) #tek veri varsa virgüğl koyman gerek
 
# temp_fruits=list(fruits)

# temp_fruits[2]="CHANCED" #tuple da veri değiştirme yok yani aynı hileyle liste deki oge ekleme silme komutlarıyla kullan sonra tuple a  geri çevir  yada tuple lar birbirine eklenebilir zaten
# temp_fruits.append("lemon")
# fruits +=   extra_fruits # bak böyle 
# fruits=tuple(temp_fruits)
# print(fruits)


#kaldırmak için liste remove yap yaparsın sen

'''
fruits=("strawberry","grape","pinapple","cherry","melon","watermelon") 
fruist1=("grape","orange","apple")
(x,y,z)=fruist1 # elemanar sayıları eşit olmalı #boylece teklı variable lara donusur eger eleman sayıları esıt degılse * kullancaz
print(x)
print(y)
print(z)

(e,r,*p)=fruits #burada p geriye kalanları yazar ve liste olarak atanır 
print(e)
print(r)
print(p)

'''
###3
# fruits=("strawberry","grape","pinapple","cherry","melon","watermelon") 


# i=len(fruits)-1 #sonuna __ koymamsı ıcın algoritma
# for item in fruits:
#     if(i>0):
#         print(item,end="__")
#     else:
#         print(item)
#     i -=1





# fruits=("strawberry","grape","pinapple","cherry","melon","watermelon") 
# for item in range(len(fruits)):
#     print(fruits[item])



fruits=("strawberry","apple" ,"grape","apple","pinapple","cherry","melon","watermelon") 

# i=0
# while(i<len(fruits)):
#     print(fruits[i])
#     i+=1

#tuple komutları 2tane count,index count= içinde kaç defa oldugnu soyler index ise konumunu verir
# print(fruits.count("apple")) # gordun
# print(fruits.index("apple")) # verdi


#----------------------------------------set-------------------------#
'''
#sıralanmamıs, değiştirilemez,yinelenemez ama tuple dan farklı olarak istediğimşiz zaman verileri kaldırıp ekleyebilriiz
#küme paranteiz
fruits={"strawberry","grape","pinapple","cherry","melon","grape" "watermelon",True,1}
print(fruits) #sıralı değil kafasına göre gelir tekrarlı veri kullancaksan sadece birini yazar mesela true 1 demek bırını yazcak ,setde strıng ınteger boolen beraber kullanılabilir, bir set oluşturmak için set kodunu da kullanbişlrisn
print(len(fruits)) #tekrarlanan verılerı hesaba katmaz

numbers=set((1,2,3,45)) # böyle 
print(type(numbers)) #also print(fruits[0]) falan yapamazsın # içinde varmı yokmu bakmka için in kullan

print("grape" in fruits) # true # not in de kullanabilirsin yokmu sorar # set ek bellek harcamaz ve kumeyı sadeleştirir benzersiz olanları alır # kume işlemlerini de destekler



'''
'''
fruits={"strawberry","grape","pinapple","cherry","melon","watermelon"}
fruits2={"apple","banana","grape"} 
fruits3={"fig","plum"}
fruits.add("wolf") #set de ekleme

fruits.update(fruits2,fruits3) # birbirine ekledi bir listeyi veya tuple da ekleyebilrisin son kume set olur , koyarak birden fazla da ekleyebilrisin #update kumelerdeki birleşim işlemidir
print(fruits) # update yerine | bunu kulalbilirsin

fruits |=fruits2 | fruits3 # bak böyle 
print(fruits)
'''
'''


#kaldırma discard veya remove
fruits={"strawberry","grape","pinapple","cherry","melon","watermelon"}
fruits.remove("grape") #veri zaten yoksa hata verir ancak discard vermez işlem yapmaz
print(fruits)

fruits.discard("strawberry")
print(fruits)


#pop var bu rastgele kaldırır

remove_item=fruits.pop() # kaldıırlan eleman
print(fruits)
print(f"remove item:{remove_item}")

# clear var set in içini boşaltır

fruits.clear() # silmez içini boşaltır silmek içi del kullan
print(fruits)

del fruits
print(fruits)

'''
'''

fruits={"strawberry","grape","pinapple","cherry","melon","watermelon"}
fruits1=("apple","grape","banana","cherry","jam","watermelon")

setnumber1={1,112,34,5}
setnumber2={2,22,45,1}

result=fruits.union(fruits1,setnumber1) # union yeni bir set oluşturur ve  bunun içinde birleştirme yapar ve gorudugn gibi list i birlşetirdik anladınmı
result1=fruits1| fruits1 #böylede olur ancak hata verir çünkü bu set ile list birleştirmez # update orijinli değiştirir
print(result)

'''



setnumber={1,23,42,0,123,45,False} # false 0 false bunlar daortak
setnumber1={1,3,5,0,22}
setnumber2={2,1,0,5,22}
setnumber3={1,3,5}

# result=setnumber1.intersection(setnumber,setnumber2) # yenı bır set de kesısım kumesı olayı eğer list veya tuple ise intersection yine kesisim yapar ancak operatorlerle yaptıgımızda yapamaz set olmalı
# result1=setnumber & setnumber1 & setnumber2 #böylede olur
# print(result)


# setnumber.intersection_update(setnumber1,setnumber2) #intersection update ise var olan üzerinde kesiim yapar farklı kopya bir set olusmaz &= ile yap bunu ama böyle bak &= baska variable & 
# print(setnumber)


# result=setnumber1.difference(setnumber2) #difference setnumbe1 fark setnumber2 dir - bunuda kullanablrısın aynı seylergecerlı yenıbir kume olusturur dıfference_update ise aynı kume uzerınde ıslem yapar 
# result1=setnumber1-setnumber2
# print(result)
# print(result1)
# #dıfference_update ise aynı kume uzerınde ıslem yapar operator -=

# setnumber1 -= setnumber2|setnumber
# # aub den kesisimi cıkaran kod sytmetric_difference ^
# result=setnumber.symmetric_difference(setnumber1)
# result=setnumber^setnumber1
# print(result)
'''
result=setnumber1.copy() # kopya 

#isdisjoint kodu kesisim leri varsa false ,yoksa true

result1=setnumber.isdisjoint(setnumber1)
print(result1)


result2=setnumber3.issubset(setnumber1) #bu ise 3 1 in alt kumesımı tum elemanlarını içerir mi icerirse true icermezse false <= şu
print(result2)



'''


#-----------------------------------dictionary-------------------------^#

# sıralı, değiştirilebilir , yinelenemz key : value  en sonuncusunda , olmaz
'''
car={
    "brand":"skoda",
    "model":"octavie",
    "year":1923, #tekrarlanamaz 
    "electic":True,
    "colors":["red" ,"black"]

}
print(car)

print(car["brand"],car["model"])
'''
 #şöylede yapabilrisin dict 
'''
person=dict(name="coga",age=19,height=180) #verilere köşeli parentezle eriş
print(person["name"])

print(f"{person["name"]}-{person["age"]}")
print(f"{person.get("name")}") #böylede yapaiblrisn

# tüm anahatar değerleri istersen keys
my_keys=person.keys()

person["student"]=True  #yenı ekledim

print(my_keys) # bak anahtar listesini daha üstte atamama ragmen degısıklıgı algıladı

my_values=person.values() #değerleri ulasım
print(my_values)

person["age"]=21
print(my_values) #değişikliği hemen algılar
'''

'''


car={
    "brand":"skoda",
    "model":"octavie",
    "year":1923, #tekrarlanamaz 
    "electic":True,
    "colors":"red"

}

#print(car.items()) # items demekki anatar değer çiftlerini bana bir liste içinde tuplelar ile göster , dict te yaptıgın değişikliği anında yansıtır tekrar atama yapmana gerek yok

# if("color"in car): #vamrı yokmu dıctte 
#     print("yes")
# else:
#     print("no")

#veri değiştiriken sunu da kullan
car["year"]=2024
car.update({"year":2024}) # şöyle


car["new"]="yeni" # dictin ıcınde yoksa dırekt ekler var ise degiştirir. bundada yenı eklemede de yukarıdakı gıbı update kullanabilirsin

###

car.pop("brand") # ısmı verılen anahtar degerı kaldırır
#print(car)


car.popitem() # son eklenen maddeyı kaldırır bir değişkene atarsan bunu kaldırılan ogeyı gosterır
#print(car)

#  clear ile boşaltma ve del ile silme yapabilriisn





############################################dongu

car={
    "brand":"skoda",
    "model":"octavie",
    "year":1923, #tekrarlanamaz 
    "electic":True,
    "colors":["red" ,"black"]

}


# for item in car: # anahtarları cekti
#     print(item) # yada values kullacan

for item in car.values(): #böyle dırekt değeleri ceker
    print(item)
 

for item in car:
    print(car[item]) # böyle değerleri ceker


for keyitem,valueitem in car.items(): #anahtar degerı aynanda yaz
    print(f"{keyitem}--{valueitem}")


car2=car # bu bir kopya değildir carda olacak değişklikler car2 de de olacaktır kopya için car2=car.copy() kullan yada car2=dict(car)


myFriends={ #iç içe dıctıonary
    "friend1":{
        "name":"Kaan"
    },
    "friend2":{
        "name":"Samet"
    }
    
    
    } 
print(myFriends)


for x,y in myFriends.items():
    print(x)
    for i in y:
        print(i+":",y[i])

    
mykeys=["key1","key2","key3"]
myValue=5
result=dict.fromkeys(mykeys,myValue)#dict olusturdu 
print(result)
'''

'''
#------------------------------------------------FUNCTİON
#FUNCTİON amacı aynı ıslevı goren kodları tek bir çatı altında birleştirme ve satırları tekrar tekrar yazma derdınden kurtulma


def my_function():
    print("Hello World") #bunları teker teker tekrar yazma diye function var hepsini tek de yazar ve bi değşiklik istediginde anında etkı eder hepsini değiştiri.
    print("Welcome to My World")
    print("Where have you been?")

my_function



def my_name(name):
    print(name+"  Coga")

my_name("Nazlı")



def fullname(firstname,lastname):
    print(firstname+" "+lastname)
#fullname("Coga") #hata alırsın 2 tane parametre beklıyor sen 1 tane yazıyorsun


# eğer kac tane arguman gonderecegını henuz bılmıyorsan * kullanaz

def fulname(*args):
    print("my real name is "+ args[2]) #hep 2 dekını al
fullname("x","a","coga","h")
'''


'''
def my_name(name3,name2,name1):
    print("my reel name is " + name1) #sıranın bir önemi yok istediğini çekersin anahtar değer çifti örneği
my_name(name1="Coga",name2="irem",name3="aslan")
'''


# def my_name(**keywords): # eğer biilmiyorsan kaç tane anahtar kelime oldugunu ** bırak bu hepsini çekmiş olur
#      print("his lastname is " + keywords["lastname"])
    
# my_name(firstnam="coga",lastname="sword")



# def my_country(country="Türkiye"): #default değer olur functiounun içi boş ise bunu yazar #bir funcitona herhangi bir veri türünde veri girebilriisn
#     print("I am from " +country)

# my_country()
# my_country("Germany")


# def my_fruits_function(food):
#     for item in food:
#         print(item)

# fruits=["grape","apple","pinapple"]

# my_fruits_function(fruits)
'''
def my_math_function(x):
    return x*15  #return burda değeri döndürür print gibi bir işlevi vardir daha functionlarda daha çok return kullanılır

#yada result=my_math_function(x) diceksin değeleri result a atayacak printle result yazdırcaksın
#return çok önemli neden cunku return degerı dondurur print ise direkt yazdırır yanı baska bıyerde kullanamam none hatasını verır 
print(my_math_function(5))


def my_sum(x,y):
    result=x+y
    return result     #bölye 
print(my_sum(my_sum(4,5),11))

'''

# #functionun içi boş olamaz #böyle
# def my_function():
#     ... 
#     pass


# def my_function1(x,/):  # şöyle yaparsan sadece değer girebilriisn x=2 falan yapamazsın sadece "9" mesela konumsal değer
#     print(x)

# my_function1(3)



# def my_function2(*,x): # böyle yaparsan ise anahtar değer olur yanı belirtmen gerekir x=2 falan diye diğer türlü izin vermez 
#     print(x)

# my_function2(x="my") #boyle de olur ,


# def my_functionn(x,y,/,*,a,b):
#     print(x+y+a+b)
# my_functionn(9,2,a=2,b=12)



# def say_hello():
#     print("hello python")


# for item in range(7):
#     say_hello() # kullanabilrisn

'''

def say_hello():
    return "hello python"

for item in range(7):
    print(f"{item+1}-{say_hello()}")


def control_number(number):
    if(number>0):
        return "Positive"
    elif(number<0):
        return "Negative"
    else:
        return "Zero"

print(control_number(-2))
print(control_number(4))
print(control_number(0))
    

def control_number(number):
    if(number>0):
        result="Positive"
    elif(number<0):
        result= "Negative" #yada böyle
    else:
        result= "Zero"
    return result
print(control_number(-2))
print(control_number(4))
print(control_number(0))
    


def square(number):
    return number**2

def sum_and_square(x,y):
    sum_result=x+y
    return square(sum_result) #baska funcitonlarla kullanım

result=sum_and_square(3,4)
print(result)



def outer_funciton(name):
    def greeting():
        return f"hello , {name}"
    return greeting()                       #İİÇ İÇE FUNCTİON

print(outer_funciton("COGA"))




def sum(x,y):
    return x+y

def multiply(x,y):
    return x*y

def celculation(x,y):
    sum_result=sum(x,y)
    multiply_result=multiply(x,y)
    return sum_result,multiply_result
result=celculation(3,5)
print(result)
'''
'''

def m(number):
    return number*7 # bir functionu parametre olarak yazabilirisn

def x(func_name,my_value):
    return func_name(my_value)

result=x(m,10)
print(result)

#----------------------------------------

x="awesome" #global variable hem funcition ıcınde hem dısındal kullanılabiir , local variable ise functionun ıcınde kı variable dır function bittiğinde bellekten silinir 
def my_function():
    x="fantastic"
    print(f"Python is {x}")
my_function() #locali yazdı 

print(x) #awesome yazar 



def my_funciton():
    global x  # global yaparsab böyle function dısındada kullanabilirsin
    x="fantastic"


my_funciton()
print(f"python is {x}")


'''



#recursion kendi kendini çağırabilen function
'''
def fac(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * fac(n-1) # GELEBİLCEK EN KUCUK DEĞERE KADAR GELİR ONDAN SONRA CAPRMAYI YAPAR
    
print(fac(5))
'''

# return 0 sonlandırma komudu

from datetime import datetime,timedelta
'''
date1=datetime(2025,1,15)
date2=datetime(2025,1,8)

difference=date1-date2

print(difference)
print(difference.days) # sadace değer istiyosan dırekt mesela 7 yazsın  bunu kullan

'''
'''
today=datetime.now() # suankı zaman
future_date=today + timedelta(days=7,hours=2,minutes=45,) #saat fakrları gun farkları kullan
print(future_date)

past_date=today-timedelta(days=5,hours=12) #gecmıse gıdılır

print(past_date)

today=datetime.now
start_date=datetime(2025,1,1)

for item in range(14):
    print(start_date+timedelta(days=item))
    '''


from datetime import datetime,timedelta,time,date 


#today=datetime.now()
#print(datetime.isocalendar(today)) #isocalender kacıncı haftada hangi yılda haftanın kacıncı gununde oldugunu soyler.
'''
my_time=time(14,20,23) # saat dk sn
print(my_time) #böyle cagırabılrısın
print(my_time.hour)
print(my_time.minute)
print(my_time.second)

my_date=date(2026,1,19)
combined=datetime.combine(my_date,my_time) #combıne dıyerek saaat ve tarıhı bırlestırebırlızı

print(combined)
'''


######
'''
today=datetime.now()
#updated=today.replace(hour=7,minute=19) #replace ile tarıhler ustunde oynama yapabilirsin gördüğün gibi saat 7 oldu
#print(updated)

my_date=today.time() #sadece zamanı yazdırır
print(my_date)
my_date1=today.date() #sadce tarıhı yazdırdı
print(my_date1) 

'''
import time 

#today=time.time() #1970 den berı gecen sanıye 
#print(time.ctime(today)) # ctime okuyacagımız hale getırır
'''
from datetime import datetime
today=datetime.now()
print(today)

time.sleep(7) # () içindeki sayı kadar bekletır sonra yazar 

today=datetime.now()
print(today)
'''
'''
import time 

start=time.process_time()

for _ in range(10000000):
    pass
end=time.process_time()

print(end-start)

'''

#*************************************************************************#

# object orıented programıng !!!!!

# class = like a vector space 
 
#class MyClass: # class ; class tanımlama komududur like a kume 
 #   x=7 # variable değilde prooerty dıyoruz bu sefer

#obj=MyClass() # cagırdık 

#print(obj.x) #boyle de yazdırdık 


# import datetime
# class Vehicle: # bir class ın içine yazılan functionlara method denır 
#    brand="skoda"
#    model="superb"
#    color="white"

# car_obj=Vehicle()
# print(datetime.datetime.date())
# print("brand=",car_obj.brand)
# print("model=",car_obj.model)
# # print("color=",car_obj.color)


# class Vehicle:
#     def  __init__(self,brand,model,color): #constructor method
#         self.brand=brand
#         self.model=model
#         self.color=color
  
# car1_obj=Vehicle("skoda","superb","white") #2 adet nesne 
# car2_obj=Vehicle("Honda","Civic","Green")
# print(car1_obj.brand,"-",car1_obj.model,"-",car1_obj.color)
# print(car2_obj.brand,"-",car2_obj.model,"-",car2_obj.color)



# class Person:
#     def __init__(self): #yapıcı method 
#         print("This is your destiny")

# p1=Person() # nesneye yaptık p1 nesnesi yapıcı method nesneye otomatık olarak dırekt atanır yani ekstra olaarak cagrılmasına gerek yoktur bu  code ile 

# class Person:
#     def __init__(self,n,a ):
#         self.name=n
#         self.age=a
#     #def __str__(self):
#        # return f"Name:{self.name}\nAge:{self.age}" #dunder magic method buda aynı sekılde izinsiz gonderır.
#     def __repr__(self):
#         return f"Name:{self.name!r}\nAge:{self.age!r}" #burdakı method repr bu ise class hakkında bilgi veriyor gorudung gıbı 'aowdpa' string oldugunu anlıyoruz 
# p2=Person("Bülent Köse",48) # bılgısayarın anlayacagı turden yazdı
# print(p2)



# class Person:
#     def __init__(self,n,a ):
#         self.name=n
#         self.age=a
#     def myİnfo(self):
#         print(f"Hello my name is {self.name}")
#         print(f"I am {self.age} years old ")
# p3=Person("Bülent Köse",48)
# p3.myİnfo()
# p3.age=33 #böyle değiştirebilrisin 
# print(p3.age)

# class içini bos bırakamazsın ... veya pass
# inheritance kalıtım miras alma

# class Person: #parent class ebeveny veya base class temel sınıf 
#     def __init__(self,fname,lname):
#         self.firstname=fname
#         self.lastname=lname
#     def myPrint(self):
#         print(self.firstname,self.lastname)
#class Student(Person): #burda üssteki class dakı tum kodları buraya da gecirmiş olduk child class derived class
#     pass 
# 

# p1=Student("OSİ","MOZİ")
# p1.myPrint()


# class Person: #parent class ebeveny veya base class temel sınıf 
#     def __init__(self,fname,lname):
#          self.firstname=fname
#          self.lastname=lname
#     def myPrint(self):
#          print(self.firstname,self.lastname)
# class Student(Person):
#     def __init__(self,fname,lname): # buraya kendı kodunu eklersen kalıtım yapamazsın
#           super().__init__(fname,lname)
#           self.graduationyear=2021
#     def welcome(self):
#         print(f"welcome {self.firstname} {self.lastname} to the class of {self.graduationyear}")
    
# p1=Student("mete","muhsin")
# p1.myPrint()
# print(p1.graduationyear)
# p1.welcome()

# class Animal: # parent base
#     def speak(self):
#         return "sound"
# class Mouse(Animal): # 1. child 
#     pass
# class Dog(Animal):# 1.
#     def speak(self): # method overriding
#         return "Bark!"
# class Cat(Animal):
#     def speak(self):
#         return "Meow"
# dog=Dog()
# cat=Cat()
# m=Mouse()
# print(dog.speak())
# print(cat.speak())
# print(m.speak())


#coklu class


class FlyingVehicle:# parent base
    def fly(self):
        return "this vehicle can fly"
class WaterVehicle:
    def sail(self):
        return "this vehicle can saile on water"
class AmphibiousCar(FlyingVehicle,WaterVehicle): 
    def drive(self):
        return "this vehicle can also drive on land"

car=AmphibiousCar()
print(car.fly())
print(car.sail())
print(car.drive())






class Animal:
    pass
class Dog(Animal):
    pass 

class Cat(Animal):
    pass 

dog=Dog()
print(isinstance(dog,Dog)) #isistance kodu nereden türediğini anlamımıza yardımcı olur true false seklınde anlarsın
print(isinstance(dog,Animal))
print(isinstance(dog,str))

print(issubclass(Dog,Animal))
print(issubclass(Cat,Animal)) #issubclass ise alt class mı alt kumemı olye dusun onu anlamamızı sağlar
print(issubclass(Dog,Cat))
print(issubclass(Dog,Dog))


#------------------------------------------------------------------------------------
#OOP,ERİŞİM BELİRLEYİCİLER ,KAPSÜLLEME
#PUBLİC,PROTECTED,PRİVATE # bir methoda veya variablea nasıl erişebilceğini öğrenceksin

#public   clas ıcınden veya dısından erısım
#protected _ise sadece clas ıcıersınden veya bu class ı mıras alan alt classlardan erısım saglanabılır 
#private __ sadece tanımlandıgı class ıcersııdnen erısım saglanabılır


#public 

class Car:
    def __init__(self,b,n):
        self.brand=b # public classs variasble 
        self.model=n #same 
    def display_info(self): # public method
        return f"car:{self.brand} {self.model}"
    
c1=Car("skoda","superb")
print(c1.brand)



















    
          
