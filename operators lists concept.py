Python 3.12.1 (tags/v3.12.1:2305ca5, Dec  7 2023, 22:03:25) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#list
a=[4,6.7,"sujith",5+9j,True,False]
print(a)
[4, 6.7, 'sujith', (5+9j), True, False]
a=["python","java","c","c++"]
a.append("html")
a
['python', 'java', 'c', 'c++', 'html']
a.append("css","js")
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    a.append("css","js")
TypeError: list.append() takes exactly one argument (2 given)
a.apppend(["css","js"])
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a.apppend(["css","js"])
AttributeError: 'list' object has no attribute 'apppend'. Did you mean: 'append'?
#extend()
a=["apple","banana","grapes"]
a.extend(["mango","kiwi"])
print(a)
['apple', 'banana', 'grapes', 'mango', 'kiwi']
a.insert(1'"berry")
         
SyntaxError: unterminated string literal (detected at line 1)
a.insert(1,"berry")
         
a
         
['apple', 'berry', 'banana', 'grapes', 'mango', 'kiwi']
a.index("grapes")
         
3
#sort
         
a=['black','red','white']
         
\
         a.sort()
         
SyntaxError: unexpected indent
a.sort()
         
a
         
['black', 'red', 'white']
b=["hyd","bng","vja"]
         
b.sort()
         
b
         
['bng', 'hyd', 'vja']
c=[7,52,25,99,2,77]
         
c.sort()
         
c
         
[2, 7, 25, 52, 77, 99]
a=["c","ds","ml","ai"]
         
a.reverse()
         
a
         
['ai', 'ml', 'ds', 'c']
a=["html","css","js","bs"]
         
a.pop()
         
'bs'
a
         
['html', 'css', 'js']
a.pop("js")
         
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a.pop("js")
TypeError: 'str' object cannot be interpreted as an integer
a.pop(2)
         
'js'
a
         
['html', 'css']
a=["code","cource","codegnan"]
         
a.clear()
         
a
         
[]
b=[]
         
b.append("sujith")
         
b
         
['sujith']
a=["hi","hello","how"]
         
a.copy
         
<built-in method copy of list object at 0x0000026CEF11F1C0>
a.copy()
         
['hi', 'hello', 'how']
b=a.copy()
         
b
         
['hi', 'hello', 'how']
c="hello"
         
len(c)
         
5
d=["hello"]
         
len(d)
         
1
lan(a)
         
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    lan(a)
NameError: name 'lan' is not defined. Did you mean: 'len'?
len()
         
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    len()
TypeError: len() takes exactly one argument (0 given)
len(a)
         
3
a.count("how")
         
1
#tuple()
         
a=(5,8.9,"python",4+9j,true,false)
         
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    a=(5,8.9,"python",4+9j,true,false)
NameError: name 'true' is not defined. Did you mean: 'True'?
type(a)
         
<class 'list'>
len(a)
         
3
a.count(true)
         
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    a.count(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
a.count(true)
         
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    a.count(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
a.count(True)
         
0
#sets
         
a={3,7.8,"java",6+9j,True,Flase}
         
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    a={3,7.8,"java",6+9j,True,Flase}
NameError: name 'Flase' is not defined. Did you mean: 'False'?
a={3,7.8,"java",6+9j,True,False}
         
type(a)
         
<class 'set'>
a
         
{False, True, (6+9j), 3, 'java', 7.8}
a={4,7,9,10,20}
         
a.add(50)
         
a
         
{50, 4, 20, 7, 9, 10}
#issubset()
         
a={2,3,4,5,6,7,8}
         
b={8,9,10,11,12}
         
a.issubset(b)
         
False
a={1,2,3,4,5,6,7}
         
b={4,5,6,7}
         
b.issubset(a)
         
True
a.issubset(b)
         
False
a.issuperset(b)
         
True
#union()
         
a={4,5,6,7,8,9,10,11}
         
b={5,6,7,8,9,10,11,12)
         
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
a.union()
         
{4, 5, 6, 7, 8, 9, 10, 11}
b
         
{4, 5, 6, 7}
#intersection
         
a=8,9,10,11,12,13,14
         



>>> 

... 
>>> #
...          
>>> a={2,4,6,8,10,12,14}
...          
>>> b={5,6,7,8,9,10,11)
...          
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
>>> b={5,6,7,8,9,10,11}
...          
>>> a.update(b)
...          
>>> a
...          
{2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14}
>>> a
...          
{2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14}
>>> b
...          
{5, 6, 7, 8, 9, 10, 11}
>>> b.update(a)
...          
>>> b
...          
{2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14}
>>> a
...          
{2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14}
>>> #symmetric diffrence
...          
>>> a={4,5,6,7,8,9,10}
...          
>>> b={1,2,3,4,5,6,7,8}
...          
>>> a.symmetric_difference(b)
...          
{1, 2, 3, 9, 10}
>>> b.symmetric_difference(a)
...          
{1, 2, 3, 9, 10}
>>> b
...          
{1, 2, 3, 4, 5, 6, 7, 8}
