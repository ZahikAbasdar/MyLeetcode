class Solution:
    def isNumber(self, s: str) -> bool:
        seen_digit = False
        seen_dot = False
        seen_exp = False

        for i, ch in enumerate(s):
            if ch.isdigit():
                seen_digit = True
            elif ch in "+-":
                # '+' or '-' is valid only at index 0 or right after 'e' or 'E'
                if i > 0 and s[i - 1] not in "eE":
                    return False
                # Must have digits after a sign (either in base or exponent)
                seen_digit = False
            elif ch == ".":
                # At most one dot, and never after an exponent
                if seen_dot or seen_exp:
                    return False
                seen_dot = True
            elif ch in "eE":
                # Exponent requires a preceding digit and cannot repeat
                if seen_exp or not seen_digit:
                    return False
                seen_exp = True
                # Reset so we verify at least one digit appears in the exponent
                seen_digit = False
            else:
                return False

        return seen_digit