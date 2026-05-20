# O-TASK (PYTHON)

# Shunday function yozing, u har xil valuelardan iborat array 
# qabul qilsin va List ichidagi sonlar yigindisini hisoblab 
# chiqqan javobni qaytarsin.
# MASALAN: calculate_summary([10, "10", {son: 10}, true, 35]) return 45

# Masalaning yeshimi:

def calculate_summary(arr):
    total = 0

    for item in arr:
        if type(item) in [int, float]:
            total += item

    return total


result = calculate_summary([10, "10", {"son": 10}, True, 35])

print(result)

# M-TASK (PYTHON)

# Shunday function yozing, u string qabul qilsin va string 
# palindrom yani togri oqilganda ham, orqasidan oqilganda ham 
# bir hil oqiladigan soz ekanligini aniqlab boolean qiymat qaytarsin.
# MASALAN: palindrom_check("dad") return True;  palindrom_check("son") return False;

# Masalani yechimi:
# def palindrom_check(text):
#     return text == text[::-1]


# print(palindrom_check("dad"))   
# print(palindrom_check("son"))   
# print(palindrom_check("kiyik")) 
# print(palindrom_check("Omon"))  



# K-TASK (PYTHON)

# Shunday function yozing, u string qabul qilsin va 
# string ichidagi eng uzun sozni qaytarsin.
# MASALAN: find_longest("I come from Uzbekistan") return "Uzbekistan"

# Masalaning yechimi:
# def find_longest(text):
#     words = text.split()          
#     longest = max(words, key=len)
#     return longest


# print(find_longest("I come from Uzbekistan"))

# I-TASK (PYTHON)

# Shunday function tuzing, unga string argument pass bolsin. 
# Function ushbu agrumentdagi digitlarni yangi stringda return qilsin
# MASALAN: get_digits("m14i1t") return qiladi "141"

# Masalaning yechimi:

# def get_digits(text):
#     digits = []

#     for char in text:
#         if char.isdigit():
#             digits.append(char)

#     return "".join(digits)

# print(get_digits("m14i1t"))

# print("===========")
# G-TASK (PYTHON)

# Shunday function tuzingki unga integerlardan iborat array pass 
# bolsin va function bizga osha arrayning eng katta qiymatiga tegishli 
# birinchi indexni qaytarsin.
# MASALAN: get_highest_index([5, 21, 12, 21, 8]) return qiladi 1 sonini.

# Masalani yechimi

# def get_highest_index(nums):
#       return nums.index(max(nums))

# result = get_highest_index([5, 21, 12, 21, 8])
# print("result:", result) 
