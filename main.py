import sys

def _calculate_min_insertions_dp_table(s: str) -> tuple[int, list[list[int]]]:
    """
    Calculates the minimum number of characters to insert into a string
    to make it a palindrome using dynamic programming.
    Returns the minimum insertion count and the filled DP table.
    """
    n = len(s)
    if n <= 1:
        # Base case: empty or single-character string is already a palindrome
        return 0, [[0]] if n == 1 else []

    # dp[i][j] stores the minimum insertions needed for substring s[i...j]
    dp = [[0] * n for _ in range(n)]

    # Fill the DP table for substrings of increasing length
    # Length 1 substrings (i == j) require 0 insertions, already initialized to 0.
    for length in range(2, n + 1):  # Substring length
        for i in range(n - length + 1):  # Starting index
            j = i + length - 1  # Ending index

            if s[i] == s[j]:
                # If characters at ends match, no insertion needed for them.
                # The problem reduces to finding insertions for the inner substring s[i+1...j-1].
                # If length is 2 (e.g., "aa"), inner substring is empty, so 0 insertions.
                dp[i][j] = dp[i + 1][j - 1] if length > 2 else 0
            else:
                # If characters don't match, we must insert one.
                # Option 1: Insert s[j] at the beginning. Cost: 1 + min_insertions(s[i...j-1])
                # Option 2: Insert s[i] at the end. Cost: 1 + min_insertions(s[i+1...j])
                # We take the minimum of these two options.
                dp[i][j] = 1 + min(dp[i][j - 1], dp[i + 1][j])
    
    # The result for the entire string s[0...n-1] is dp[0][n-1]
    return dp[0][n - 1], dp

def _reconstruct_palindrome_from_dp(s: str, dp: list[list[int]]) -> str:
    """
    Reconstructs one possible shortest palindrome string given the original
    string and its pre-calculated DP table for minimum insertions.
    This function demonstrates how the DP choices lead to the palindrome.
    """
    n = len(s)
    if n == 0:
        return ""
    if n == 1:
        return s

    # Recursive helper function to build the palindrome by backtracking through the DP table
    def reconstruct(i: int, j: int) -> str:
        if i > j:
            return ""
        if i == j:
            return s[i]

        if s[i] == s[j]:
            # If characters match, include them and recurse for the inner part
            return s[i] + reconstruct(i + 1, j - 1) + s[j]
        else:
            # If characters don't match, choose the path that required fewer insertions
            # (or either if equal, for a valid palindrome). The DP table guides this choice.
            if dp[i][j - 1] < dp[i + 1][j]:
                # It was cheaper to make s[i...j-1] a palindrome and add s[j] at both ends.
                # So, we prepend and append s[j] and recurse for s[i...j-1].
                return s[j] + reconstruct(i, j - 1) + s[j]
            else:
                # It was cheaper (or equal) to make s[i+1...j] a palindrome and add s[i] at both ends.
                # So, we prepend and append s[i] and recurse for s[i+1...j].
                return s[i] + reconstruct(i + 1, j) + s[i]
    
    return reconstruct(0, n - 1)

def main():
    test_strings = [
        "race",
        "google",
        "madam",
        "a",
        "",
        "ab",
        "abca",
        "topcoderopen",
        "level"
    ]

    print("--- Minimum Insertions to Make a Palindrome ---")
    print("Using Dynamic Programming (DP)")
    print("---------------------------------------------")

    for input_str in test_strings:
        # Calculate minimum insertions and get the DP table
        min_insertions, dp_table = _calculate_min_insertions_dp_table(input_str)
        
        # Build one possible palindrome using the computed DP table
        result_palindrome = _reconstruct_palindrome_from_dp(input_str, dp_table)

        print(f"Input string: '{input_str}'")
        print(f"  Minimum insertions needed: {min_insertions}")
        print(f"  One possible resulting palindrome: '{result_palindrome}'")
        print("-" * 45)

if __name__ == "__main__":
    main()
