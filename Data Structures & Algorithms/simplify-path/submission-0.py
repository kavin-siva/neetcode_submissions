class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        for cur in path.split("/"):
            if cur == "..":
                if stack:
                    stack.pop()
            elif cur != "" and cur != ".":
                stack.append(cur)

        return "/" + "/".join(stack)

        