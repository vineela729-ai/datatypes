Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #data type conversions
>>> #int
>>> int(6)
6
>>> int(8.4)
8
>>> int("pooja")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("pooja")
ValueError: invalid literal for int() with base 10: 'pooja'
>>> int(6+9j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(6+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> int(False)
0
