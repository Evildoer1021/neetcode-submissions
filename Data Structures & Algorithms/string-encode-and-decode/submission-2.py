class Solution:

    def encode(self, strs: List[str]) -> str:
        encoding = ""
        for string in strs:
            encoding += ':)'
            encoding += string
        return encoding
    def decode(self, s: str) -> List[str]:
        decoding = s.split(':)')
        return decoding[1:]
