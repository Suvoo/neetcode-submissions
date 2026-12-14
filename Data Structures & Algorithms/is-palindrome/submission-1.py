class Solution:
    def isPalindrome(self, s: str) -> bool:

        s=s.upper()
        s1=''
        for i in range(len(s)):
            if (ord(s[i])>=65 and ord(s[i])<=90) or (ord(s[i])>=48 and ord(s[i])<=52):
                s1+=s[i]


        i,j=0,len(s1)-1
        print(s1)
        while i<len(s1) and j>0:
            print(s1[i],s1[j])
            if s1[i]!=s1[j]:
                return False
            i+=1
            j-=1
        return True