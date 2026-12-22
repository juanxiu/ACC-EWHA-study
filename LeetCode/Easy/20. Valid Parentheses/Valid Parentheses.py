class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """

        stack = [] 
        
        for ch in s:

            if ch in "({[":
                stack.append(ch) 
                
        
            while stack: 
                top = stack[-1] # 마지막 원소
                
                if ch in ")}]": 
                
                    # 현재 문자 ch == 마지막 원소 top 
                    if top == '(' and ch == ')':
                        stack.pop()
                    elif top == '{' and ch == '}':
                        stack.pop()
                    elif top == '[' and ch == ']':
                        stack.pop()
                        
                    else: 
                        return False 
                    
                    # 닫힌 괄호가 짝을 못 찾았다면 False 리턴해야할 것 같은데 
            
                
                # 종료 조건
                break 
                    
            
            # 닫힌 괄호만 있다면 
            else: 
                return False 
            
        
        # 문자열 순회 종료되었을 때  
        if not stack: 
            return True
        return False 
        
            
            

print(Solution().isValid("()"))

            

            





        