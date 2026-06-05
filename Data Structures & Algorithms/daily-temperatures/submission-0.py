class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        tempStack = []
        for i,t in enumerate(temperatures):
            while tempStack and tempStack[-1][0] < temperatures[i]:
                stackT, stackInd = tempStack.pop()
                result[stackInd] = i - stackInd
            tempStack.append((t,i))
        return result


