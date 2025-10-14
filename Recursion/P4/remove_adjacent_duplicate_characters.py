def remove_adjacent_duplicate(s, ch):
    """
    Recursively removes adjacent duplicates from s
    and returns the new string. `ch` serves as the
    'last removed character' (can be None at the top level).
    """
    # If length of string is 0 or 1, nothing to remove
    if len(s) <= 1:
        return s

    i = 0
    # Iterate over the string to find runs of adjacent equal characters
    while i < len(s):
        if i + 1 < len(s) and s[i] == s[i + 1]:
            # Found a run starting at i; advance j to the end of this run
            j = i
            while j + 1 < len(s) and s[j] == s[j + 1]:
                j += 1

            # Determine the "last char" context (previous char if exists, else ch)
            last_char = s[i - 1] if i > 0 else ch

            # Recursively process the substring after the run [j+1 .. end)
            rem_str = remove_adjacent_duplicate(s[j + 1 :], last_char)

            # Keep the prefix before the run
            s = s[:i]

            # Recursively remove all adjacent characters formed by the removal
            # of the run, considering the boundary between s (prefix) and rem_str
            while len(rem_str) > 0 and len(s) > 0 and rem_str[0] == s[-1]:
                # Check if this is the repeated character that matches the
                # last char of the parent string; if rem_str[0] != ch and
                # equals s[-1], keep consuming from rem_str
                while (
                    len(rem_str) > 0
                    and (ch is None or rem_str[0] != ch)
                    and rem_str[0] == s[-1]
                ):
                    rem_str = rem_str[1:]
                # Remove the last character from s (collapse the boundary pair)
                s = s[:-1]

            # Concatenate the stabilized remainder
            s = s + rem_str

            # Continue scanning from the end of the previous run
            i = j
        else:
            i += 1

    return s


# Usage (optional):
print(remove_adjacent_duplicate("azxxzy", None))          # -> "ay"
print(remove_adjacent_duplicate("geeksforgeeg", None))    # -> "gksfor"
print(remove_adjacent_duplicate("caaabbbaacdddd", None))  # -> ""
print(remove_adjacent_duplicate("acaaabbbacdddd", None))  # -> "acac"