class Solution:
    def decodeString(self, s: str) -> str:
        count_stack = []
        string_stack = []
        current_string = []
        k = 0

        for char in s:
            if char.isdigit():
                k = k * 10 + int(char)
            elif char == "[":
                count_stack.append(k)
                string_stack.append("".join(current_string))
                current_string = []
                k = 0
            elif char == "]":
                repeat_count = count_stack.pop()
                prev_string = string_stack.pop()
                expanded = "".join(current_string) * repeat_count
                current_string = [prev_string + expanded]
            else:
                current_string.append(char)

        return "".join(current_string)