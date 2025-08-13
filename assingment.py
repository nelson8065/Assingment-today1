# qn1
def reverse_string(s):
    return s[::-1]
    
print("1:",reverse_string("Python"))

# qn.2

def in_range(num,start,end):
    return start <= num <= end
print("2", in_range(5,1,10))

# qn.3
def count_vowels_consonants(s):
    vowels = "aeiouAEIOU"
    v_count = sum(1 for ch in s if ch in vowels)
    c_count = sum(1 for ch in s if ch.isalpha()and ch not in vowels)
    return v_count,c_count
print("3:",count_vowels_consonants("hello World"))

# qn 4
def distinct_list(lst):
    return list(set(lst))
print("4",distinct_list([1,2,2,3,4,4]))

# qn5
def squares_list():
    return[x**2 for x in range(1,21)]
print("5:",squares_list())

# qn6  

def outer_function():
    def inner_function():
        return "Hello from inner function"
    return inner_function()
print("6:",outer_function())

# qn 7 
def sample_fuction():
    a = 30
    b = 40
    c = 50
    import inspect
    print("7", len(inspect.signature(sample_fuction).parameters))

# qn 8 
def count_even_odd(lst):
    even = [x for x in lst if x % 2 ==0]
    odd =[x for x in lst if x % 2 !=0]
    return even,odd
print("8:",count_even_odd([1,2,3,4,5,6]))

# qn 9 
def power (n,p):
    if p == 0:
        return 1
    return n * power(n,p-1)
print("9:",power(2,3))
print("9:",power(5,2))

# qn 10 

def sort_sentence(sentence):
    words = sentence.split()
    words.sort()
    return" ".join(words)

print("10:",sort_sentence("this is a python lap"))

# qn 11

from collections import Counter
def most_common_char(s):
    count = Counter(s.replace(" ", ""))
    return count.most_common(1)[0]
print("11:", most_common_char("hello world"))


# qn 12
import datetime
def validate_date(date_str):
    try:
        datetime.datetime.strptime(date_str, "%d/%m/%Y")
        return True
    except ValueError:
        return False

print("12:", validate_date("12/08/2025"))

# qn 13
def capitalize_name(name):
    name = list(name)
    if len(name) >= 1:
        name[0] = name[0].upper()
    if len(name) >= 4:
        name[3] = name[3].upper()
    return "".join(name)

print("13:", capitalize_name("python"))

# qn 14
def reverse_words(sentence):
    words = sentence.split()
    return " ".join(reversed(words))

print("14:", reverse_words("I am learning python"))

# qn 15
def same_start_letter(two_words):
    w1, w2 = two_words.split()
    return w1[0].lower() == w2[0].lower()

print("15:", same_start_letter("Hello Hi"))
print("15:", same_start_letter("Hello World"))





