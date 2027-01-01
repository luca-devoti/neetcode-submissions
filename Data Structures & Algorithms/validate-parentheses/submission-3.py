class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            ")": "(", 
            "]": "[", 
            "}": "{"
        }
        data_read = []

        for c in s:
            if c in ")]}":
                if len(data_read) == 0:
                    return False
                elif data_read[-1] != brackets[c]:
                    return False
                else:
                    data_read.pop()
            elif c in "([{":
                data_read.append(c)
            else:
                pass
        if not data_read:
            return True
        else:
            return False
        