class Solution(object):
    def strStr(self, haystnack, needle):
        n=len(haystnack)
        m=len(needle)
        for i in range(n-m+1):
            if haystnack[i:i+m]==needle:
                return i
        return -1
            

