# bai 3
def giathua(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result
print(giathua(4))
 #   4!
 # bai 7
 # chuỗi đối xứng radar / radar
def doi_xung(s):
    return s == s[::-1]

print(doi_xung("radar"))
print(doi_xung("hi"))