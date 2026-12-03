class Solution:
    def checkValidString(self, s: str) -> bool:
        left = [] 
        star = [] # 

        for i,c in enumerate(s): #go through each character
            if c == '(': #if its open we add to index to left stack
                left.append(i)
            elif c == '*':# if its star we add star index to star stack
                star.append(i)
            else:
                if not left and not star: #if we find a closing bracket and theres no previous left or stars it has to be false
                    return False
                #we find possible matching bracket starting from left stack because star could be a closing ) or empty string
                if left:
                    left.pop()
                else:
                    star.pop()
        #at this point we only have left ( or stars left:
        while left and star:
            if star.pop() < left.pop():
                return False
        return len(left) == 0