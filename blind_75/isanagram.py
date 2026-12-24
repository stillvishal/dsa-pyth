class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        a = "".join(sorted(s))

        b = "".join(sorted(t))
        if (a == b):
            return True
        else:
            return False


#optimal
from collections import Counter
class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)




a = "caac"
b = "cacc"