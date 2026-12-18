class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # loop through strs and sort every single word(as a string)
        #set key hashmap as the sorted so we know which list to put in
        # append to its grouped list
        # return the list of the hashmap we stored it in

        from collections import defaultdict

        sortings = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            sortings[key].append(word)

        return list(sortings.values())