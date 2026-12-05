class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []  # [mass, direction]

        for c in asteroids:
            mass = abs(c)
            direction = 1 if c > 0 else -1
            alive = True

            # Collision only happens when:
            # stack asteroid moves right and current asteroid moves left.
            while (
                alive
                and stack
                and stack[-1][1] == 1
                and direction == -1
            ):
                if stack[-1][0] == mass:
                    stack.pop()
                    alive = False
                elif stack[-1][0] < mass:
                    stack.pop()
                    # Current asteroid survives and may collide again.
                else:
                    alive = False

            if alive:
                stack.append([mass, direction])

        return [mass * direction for mass, direction in stack]