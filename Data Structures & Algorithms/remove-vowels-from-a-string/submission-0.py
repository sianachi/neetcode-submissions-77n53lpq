class Solution:
    def removeVowels(self, s: str) -> str:
        vowels = "aeiou" 
        output = []

        for char in s:
            if char not in vowels:
                output.append(char)
        
        return "".join(output)