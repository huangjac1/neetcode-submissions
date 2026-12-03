class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        '''
        utilize backtracking and a stack to create strings
        n is number of pairs of parantheses so we 
        return from the bt function when the # of closed and open paren are = n
        open < n then we can add a ( to the string
        if open < cl then we can add a ) to close the pair
        for all decisions we can either choose to add ( or not to and 
        and every ) we can choose to add or not
        '''
        res = []
        stack = []

        def bt(opened,closed):
            if opened == closed == n:
                res.append(''.join(stack))
                return
            
            if opened < n:
                stack.append('(')
                bt(opened+1,closed)
                stack.pop() #we backtrack and try the other way where we dont add (
            if closed < opened:
                stack.append(')')
                bt(opened,closed+1)
                stack.pop() #backtrack
        bt(0,0)
        return res

