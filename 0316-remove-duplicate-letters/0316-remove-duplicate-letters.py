class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last_index={}
        for i,ch in enumerate(s):
            last_index[ch]=i
        stack=[]
        in_stack=set()
        for i,ch in enumerate(s):
            if ch in in_stack:
                continue
            while stack and stack[-1]>ch and last_index[stack[-1]]>i:
                in_stack.remove(stack.pop())
            stack.append(ch)
            in_stack.add(ch)
        return ''.join(stack)