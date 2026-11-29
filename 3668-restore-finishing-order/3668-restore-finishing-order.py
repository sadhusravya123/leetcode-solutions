class Solution(object):
    def recoverOrder(self, order, friends):
        result = []
        for participant in order:
            if participant in friends:
                result.append(participant)
        return result
        