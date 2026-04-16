# --conding:utf-8--
import os
import sys

MAX_INT = 2 ** 32 - 1
bIsRightNum = False
strLine = ""
os.system("cls")
print("Input an unsigned integer number:")
try:
    nDecNum = int(input())
    bIsRightNum = nDecNum >= 0 and nDecNum <= MAX_INT
except Exception:
    bIsRightNum = False
if (not bIsRightNum):
    print("Invalid number format")
    exit(0)
print("Lower case ? (y/n)")
chAnswer = os.read(0, 1)
bLowerCase = (chAnswer == b"y" or chAnswer == b"Y")
nTempVal = nDecNum
while (nTempVal > 0):
    chHexDigit = "\0"
    nHexDigit = nTempVal % 16
    if (nHexDigit >= 0 and nHexDigit <= 9):
        chHexDigit = chr(nHexDigit + ord("0"))
    elif (nHexDigit >= 10 and nHexDigit <= 15 and bLowerCase):
        chHexDigit = chr(nHexDigit - 10 + ord("a"))
    elif (nHexDigit >= 10 and nHexDigit <= 15):
        chHexDigit = chr(nHexDigit - 10 + ord("A"))
    strLine = chHexDigit + strLine
    nTempVal //= 16
if (len(strLine) == 0):
    strLine = "0"
print(f"The hexadecimal equivalent of the decimal number "
      f"{nDecNum} is {strLine}")
