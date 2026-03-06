def keywordSegmentation(user_query, marketing_keywords_dictionary):
    word_set = set(marketing_keywords_dictionary)
    memo = {}

    def dfs(start):
        if start == len(user_query):
            return [""]

        if start in memo:
            return memo[start]

        result = []

        for end in range(start + 1, len(user_query) + 1):
            word = user_query[start:end]
            if word in word_set:
                for tail in dfs(end):
                    if tail:
                        result.append(word + " " + tail)
                    else:
                        result.append(word)

        memo[start] = result
        return result

    return dfs(0)


def main():
    # Example 1
    user_query = "nepaltrekkingguide"
    marketing_keywords_dictionary = ["nepal", "trekking", "guide", "nepaltrekking"]
    result1 = keywordSegmentation(user_query, marketing_keywords_dictionary)
    print("Possible segmentations (Example 1):", result1)   
    # Example 2
    user_query = "visitkathmandunepal"
    marketing_keywords_dictionary = ["visit", "kathmandu", "nepal", "visitkathmandu", "kathmandunepal"]
    result2 = keywordSegmentation(user_query, marketing_keywords_dictionary)
    print("Possible segmentations (Example 2):", result2)
    # Example 3
    user_query = "everesthikingtrail"
    marketing_keywords_dictionary = ["everest", "hiking", "trail"]
    result3 = keywordSegmentation(user_query, marketing_keywords_dictionary)
    print("Possible segmentations (Example 3):", result3)   

if __name__ == "__main__":
    main()
