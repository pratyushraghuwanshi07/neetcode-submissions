class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        my_dict_s = {}
        my_dict_t = {}

        if len(s) == len(t):
            for char in s:
                my_dict_s[char] = my_dict_s.get(char, 0) + 1
            for char in t:
                my_dict_t[char] = my_dict_t.get(char, 0) + 1
            for char in my_dict_s.keys():
                if char not in my_dict_t or my_dict_s[char] != my_dict_t[char] :
                    return False
            return True

            
        
        return False

        