Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #float datatype
>>> float(9.8)
9.8
>>> float(8)
8.0
>>> float(vin)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    float(vin)
NameError: name 'vin' is not defined. Did you mean: 'bin'?
>>> float(4+9j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    float(4+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
