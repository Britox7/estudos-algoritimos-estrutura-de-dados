class Solution:
    def reverseString(self, String):
        leftPointer = 0
        rightPointer = 0
        result = " "

        while rightPointer < len(String):
            if rightPointer != " ":
                rightPointer += 1
            else:
                result += String[leftPointer:rightPointer][::-1];
                rightPointer += 1
                leftPointer = rightPointer

        result += String[leftPointer:rightPointer][::-1];
        return result[1:]

print(Solution().reverseString("Algoritimos"))
        ## Kaue br

