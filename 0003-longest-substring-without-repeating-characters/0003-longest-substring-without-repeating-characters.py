class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        converted = list(s)

        catch = []
        pointer1 = 0
        pointer2 = 0
        calculation = 0
        find_greater = [0]

        while pointer2 < len(converted):

            if converted[pointer2] not in catch:
                catch.append(converted[pointer2])
                calculation += 1
                pointer2 += 1

            else:
                find_greater.append(calculation)

                catch.remove(converted[pointer1])
                pointer1 += 1
                calculation -= 1

        find_greater.append(calculation)

        return max(find_greater)