Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="python"
len(a)
6
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1
#count
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle")
2
a.count("t")
5
a.count("l")
4
a.count("w")
2
#find a string
a='code"
SyntaxError: unterminated string literal (detected at line 1)
a="code"
a[1]
'o'
a.find("d")
2
a.find("l")
-1
b="hello"
b.find("l")
2
b.find("h")
0
#escape  sequences
#\n->new line
#\t->tab space
a="name\nmobile\tmailid\nclg"
print(a)
name
mobile	mailid
clg
b="name:manohar\nmobileno:9603590492
SyntaxError: unterminated string literal (detected at line 1)
b="name:manohar\nmobileno:9550248966\tmailid:manoharnaidu@.com\nclg;bharath"
print(b)
name:manohar
mobileno:9550248966	mailid:manoharnaidu@.com
clg;bharath
#replace()
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
b=("wait wait until you succeed")
b.replace("wait","work")
'work work until you succeed'
b.replace("wait","work","1")
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    b.replace("wait","work","1")
TypeError: 'str' object cannot be interpreted as an integer
#upper()
a="manohar"
a.upper()
'MANOHAR'
#lower()
b="MANOHAR"
b.lower()
'manohar'
b="BINDU"
b.lower()
'bindu'
c="python"
c.capitalize()
'Python'
a="python course"
a.title()
'Python Course'
 a="java"
 
SyntaxError: unexpected indent
a="java"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True
b="python course"
b.isalpha()
False
c="pythoncourse'
SyntaxError: unterminated string literal (detected at line 1)
c="pythoncourse"
c.isalpha()
True
d=1234

d.isalpha()
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    d.isalpha()
AttributeError: 'int' object has no attribute 'isalpha'
d="1234"
a.isalpha()
True
d.isdigit()
True
e="pooja123"
e.isalnum()
True
e="pooja@123"
e.isalnum()
False
#start with
a="hello python"
a.startwith()
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    a.startwith()
AttributeError: 'str' object has no attribute 'startwith'. Did you mean: 'startswith'?
a.startwith("h")
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    a.startwith("h")
AttributeError: 'str' object has no attribute 'startwith'. Did you mean: 'startswith'?
a.startswith("h")
True
a.endswith("n")
True
a.startswith("y")
False
a.endswith("g")
False
#strip()
#lstrip(),rstrip()
a="        manohar       "
a.strip()
'manohar'
>>> a.lstrip()
'manohar       '
>>> a.rsplit()
['manohar']
>>> a.rstrip()
'        manohar'
>>> #split()
>>> a="python java c c++"
>>> a.split()
['python', 'java', 'c', 'c++']
>>> b="i am in machili"
>>> b.split()
['i', 'am', 'in', 'machili']
>>> c="codegnan"
>>> c.split()
['codegnan']
>>> #join()
>>> a="vja hyd vzg"
>>> "".join(a)
'vja hyd vzg'
>>> b="machili","koka","vzg"
>>> "".join()
Traceback (most recent call last):
  File "<pyshell#100>", line 1, in <module>
    "".join()
TypeError: str.join() takes exactly one argument (0 given)
>>> "".join(b)
'machilikokavzg'
>>> " ".join(b)
'machili koka vzg'
>>> "a".join(b)
'machiliakokaavzg'
>>> a="hello"
>>> b="world"
>>> print(a+b)
helloworld
>>> print(a+" "+b)
hello world
>>> fname="manohar"
>>> lname="gh"
>>> print(fname+lname)
manohargh
>>> print(fname+" "+lname)
manohar gh
>>> print((fname+" "+lname).title())
Manohar Gh
