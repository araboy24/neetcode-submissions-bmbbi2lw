class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for word in strs:
            s += str(len(word)) + ' ' + word
        return s

    def decode(self, s: str) -> List[str]:
        op = []
        i = 0
        while i < len(s):
            spaceIndex = s.index(' ', i)
            wordLength = int(''.join(s[i:spaceIndex]))
            start = i+len(str(wordLength))+1
            end = i+len(str(wordLength))+1+wordLength
            op.append(s[start:end])
            i = end
        return op
