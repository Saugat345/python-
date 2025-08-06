# Tuple:
# It is same as data types but it is immutable ie we cannot change the values such as del append
#  Tuple is similar to List except that the objects in tuple are immutable which means we cannot
# change the elements of a tuple once assigned.
# 2. When we do not want to change the data over time, tuple is a preferred data type.
# 3. Iterating over the elements of a tuple is faster compared to iterating over a list
# tup1 = () 
# tup2 = (10,30,60) 
# tup3 = (10.77,30.66,60.89) 
# tup4 = ('one','two' , "three") 
# tup5 = ('Asif', 25 ,(50, 100),(150, 90)) 
# tup6 = (100, 'Asif', 17.765) 
# tup7 = ('Asif', 25 ,[50, 100],[150, 90] , {'John' , 'David'} )
# print(len(tup7))
# print(tup2[0:3])
# print(tup5[1:2[1]])
# print(tup7[4:6])
# tup1 = () 
# tup2 = (10, 30, 60) 
# tup3 = (10.77, 30.66, 60.89) 
# tup4 = ('one', 'two', "three") 
# tup5 = ('Asif', 25, (50, 100), (150, 90)) 
# tup6 = (100, 'Asif', 17.765) 
# tup7 = ('Asif', 25, [50, 100], [150, 90], {'John', 'David'})
# print(len(tup7))             
# print(tup2[0:3])             
# print(tup5[2][1])                
# print(tup7[4:6])   
# print(tup7[2][1])                
# Sets data type
# unordered dat atype
# unordered dat atype
# s=set()
# print(type(s))
# s={10,20,30,40,50,50,50}
# print(s)
# s={1,2,3}
 #s1={3,2,1}
# print(s==s1)
# list=[1,2,3,4,5,6,6]
# print(set(list))
#  Unordered & Unindexed collection of items.
#  Set elements are unique. Duplicate elements are not allowed.
#  Set elements are immutable (cannot be changed).
#  Set itself is mutable. We can add or remove items from it
#it dosent contain immutable data types in elements
# s={10,20,30,40,50,50,50}
# print(len(s))
# print(min(s))
# print(max(s))
# print(sum(s))
# print(sorted(s))
#MEMBERSHIP FUNCTIONS
#{10,23,4,5,66,'suyog'} s=
# print('suyog' not  in s)
# print('suyog' not  in s)
# s={10,23,4,5,66,'suyog'}
# for i in s:

#     print(i)
# FOR ADD IN SETS
# s={10,23,4,5,66,'suyog'}
# # s.add(20)
# s.update(60,70,7)
# print(s)
# Discard dosent throw error but remove throw
#method 1 to calculate union
# print(s1 | s2)
# print(s1 & s2)
# print(s1-s2)
# print(s1.union (s2))
# print(s1.intersection(s2))
# print(s1.difference(s2))
# s1.update(s2)
# print(s1)
# s1={10,20,30,40,'suyog'}
# s2={20,30,40,50,'saugat'}
# s1.intersection_update(s2)
# print(s1)
#DISJOINT,SUBSET,SUPERSET
#DISJOINT=NO COMMON IN BOTH ELEMENTS
# s1={10,20,30,40,'suyog'}
# s2={20,30,40}
# print(s1.isdisjoint(s2))
# print(s2.issubset(s1))
# print(s1.issuperset(s2))
# d={}j
# print(type(d))
# s = {1, 2, 3, 4, 5}
# s1 = {1, 3, 8, 4, 5}
# print(s)
# s.add(10)
# print(s)
# s.update([10, 20, 30])
# print(s)
# s.remove(10)
# print(s)
# s.discard(5)
# print(s)
# s.clear() 
# print(s)          






