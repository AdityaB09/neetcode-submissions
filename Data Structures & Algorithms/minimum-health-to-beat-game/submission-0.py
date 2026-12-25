class Solution:
    def minimumHealth(self, damage: List[int], armor: int) -> int:
        total_damage = 0
        max_damage = 0

        for hit in damage:
            total_damage += hit
            if hit > max_damage:
                max_damage = hit

        return total_damage - min(max_damage, armor) + 1