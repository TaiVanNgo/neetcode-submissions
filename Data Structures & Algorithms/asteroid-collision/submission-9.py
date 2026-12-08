class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st = [] # result

        for a in asteroids:
            if a > 0:
                st.append(a)

            else: # a < 0
                if len(st) == 0:
                    # if the stack is empty, negative a always survived
                    st.append(a)
                else: # not empty
                    # the negative ast will compete with the ast in st
                    # three conditions in the loop
                    # 1. the stack is not empty yet
                    # 2. the top value still positive
                    # 3. the a_size is not zero

                    a_size = abs(a) # the size of negative a
                    while len(st) > 0 and st[-1] > 0 and a_size:
                        if st[-1] > a_size:
                            # positive won, negative a out
                            a_size = 0
                        elif st[-1] < a_size:
                            # positive out, negative a won
                            st.pop()
                        else: 
                            # tie, both out
                            a_size = 0
                            st.pop()
                        
                    # After competing, if the negative a is still alive, 
                    # -> Bring it to the stack
                    if a_size:
                        st.append(a)
        
        return st


                    
                        


