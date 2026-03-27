
#basic datatypes and syntax in python
'''Here are your **notes in paragraph form**, clearly separated by concepts:

---

### **1. Basic Data Types and `type()` Function**

In Python, every value has a specific data type such as integer, float, string, etc. The built-in function `type()`
is used to identify the data type of a variable or value. For example, `type("helloworld")` returns string type,
`type(123)` returns integer type, and `type(520.3)` returns float type. This function is very useful for debugging
and understanding what kind of data you are working with.

---

### **2. Integer Conversion (`int()` Function)**

The `int()` function is used to convert a value into an integer type. When a floating-point number like `12.33` is
converted using `int()`, the decimal part is removed, and only the whole number remains. For instance, `int(12.33)`
becomes `12`. This is useful when you need whole numbers for calculations or indexing.

---

### **3. Float Conversion (`float()` Function)**

The `float()` function is used to convert a value into a floating-point number. It can also convert strings that
contain decimal values into float type. For example, the string `'123.44'` can be converted using `float('123.44')`,
which results in the float value `123.44`. This is helpful when handling numeric input from users.

---

### **4. String Creation in Python**

Strings in Python can be created using single quotes (`' '`), double quotes (`" "`), or triple quotes
(`''' '''` or `""" """`). All three methods are valid and used based on the situation.
For example, `'hi'`, `"welcome to"`, and `"""python"""` are all strings. Triple quotes are especially
useful for multi-line strings.

---

### **5. String Conversion (`str()` Function)**

The `str()` function is used to convert other data types, such as integers or floats, into strings.
For example, converting a number like `12.33` using `str(12.33)` changes its type from float to string.
This is useful when you need to concatenate numbers with text or display them.

---

### **6. Complex Numbers**

Python also supports complex numbers, which are written in the form `a + bj`, where `j` represents the
imaginary part. For example, `2 + 8j` is a complex number. The `type()` function will identify it as a
complex data type. These are mainly used in advanced mathematics and engineering applications.

---

### **7. Boolean Data Type**

The boolean data type has only two values: `True` and `False`. It is often used in comparisons and
conditional statements. For example, `2 == 8` returns `False`, while `'hi' == 'hi'` returns `True`.
These comparisons help in decision-making in programs.

---

### **8. Escape Sequences**

Escape sequences are special characters used in strings to format output. For example, `\n` is used to
create a new line. In the given code, `"hi \nwelcome \nto my repository"` prints each word on a new line.
Escape sequences help improve readability and formatting of text output.

---

### **9. Printing Multiple Lines in One Line**

By default, the `print()` function adds a new line after each statement. However, using the `end` parameter,
we can print multiple outputs on the same line. For example, `print("hi", end=" ")` ensures the next output
continues on the same line separated by a space.

---

### **10. Printing Variables with Text**

Python allows printing multiple values together using commas. For example, `print('Length', i, 'breath', j)`
prints both text and variable values in a single statement. This is useful for displaying formatted information.

---
'''

(type("helloworld"))
type(123)
type(520.3)
print(type(-76))
#int function
n=12.33
z=int(n)
print(type(n))
print(type(z))
print(z)
#float function
#meaning: Float function cused to convert the string into float type
#example
m='123.44'
float(m)
print(float(m))
#string type in python can be created using single double and triple quotes
#example
q='hi'
w="welcome to"
e="""python"""
print(type(q),q)
print(type(w),w)
print(type(e),e)
#strfunction
#use case it used to convert number into a string
print(type(n))
print(type(str(n)))
#complex number
r=2+8j
print(type(r))
#boolean
print(2==8)
print('hi'=='hi')

#excape sequence
print("hi \nWelcome \nTo my repository \n!\"\keep learing and grow high\"")

#print multiple line in one line
print("hi")
print("welcome")
print("coding")
print("hi",end=" ")
print("welcome",end=" ")
print("coding")



