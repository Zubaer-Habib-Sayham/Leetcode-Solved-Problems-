class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if s == " " or s == "":
            return True
        st = ""
        for i in s:
            if i>="0" and i<="9":
                st+=i
            if (i.lower()>="a" and i.lower()<="z"):
                st+=i.lower()
        n = len(st)//2
        for i in range(n):
            if st[i] != st[(i+1)*-1]:
                return False
        return True