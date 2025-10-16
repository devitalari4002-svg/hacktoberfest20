class Solution:
    def addBinary(self, a: str, b: str) -> str:
        ia=int(a, 2)
        ib=int(b,2 )
        sum=ia+ib
        return bin(sum)[2:]
