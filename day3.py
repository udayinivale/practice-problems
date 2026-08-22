#sort
a=[1,2,5,6.2,7,-1,0,-2,10]
a.sort()
print(a)

#sorted
list_a=["@","a","&","gap"]
a=sorted(list_a,reverse=True)
print(a)

#tuple
a=(1,2,[1,2])
b=[1,2,(3,4)]
print(list(a))
print(tuple(b))

a="colour"
print(list(a))


a=[1,2,3,"uday",5]
is_part= "uday" in a
print(is_part)

tuple_a=(1,2,"satyam")
s1,s2,s3=tuple_a
print(s1)
print(s2)
print(s3)

#a=1,
#coma indicates tuple type

#sets
#set range is known as sequence
#removing known as discard,sometimes we do use remove 
#adding union and intersection gives the whole length of a a and b 
a={1,2,3,4,5}
b={3,4,5,6,7}
print("union:",(a)|(b))#union
print("intersection:",(a)&(b))#interscetion
print("diff:",a-b)#diff
print("symmetric diff:",a^b)#symmetric diff

#dictonaries
dict_a={"name":"teja","age":"15"}
print(dict_a.get("city"))#'none' with get, without get 'error'
result="name" in dict_a #bool
print(result)
dict_a["city"]="goa"  #adding new element
print(dict_a)
dict_a["age"]=25    #changing the value
print(dict_a)
print(dict_a.keys()) #return keys in list format
print(dict_a.items())#return both in tuple format
#for converting into dict we use dict()  
list_a=[
    ('name','teja'),
    ['age',25],
    ('roll_no',15)
]
dict_a=dict(list_a)
print(dict_a)


#functions
def book(title,author,pages=100):
    print(f"{title}:{pages}pages:{author}")
book("python","udayini")
book("sql",250)
book("go","udayini",pages=80)



