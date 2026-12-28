"""Les morceaux de script du guide « Créer un nœud avec un script » (les mêmes dans toutes les langues : les ordres ne se traduisent pas)."""
CODES = {
 'soigner': '-- node: Soigner\n-- input: quantite = 10\n-- outputs: soigne, deja_plein\nif sante >= 100 then return "deja_plein" end\nsante = math.min(100, sante + quantite)\nreturn "soigne"',
 'viser': '-- node: Viser\n-- input: cible = object\n-- input: mode = lent | vite\nif cible == nil then return end\nlocal pas = 1\nif mode == "vite" then pas = 3 end\nif cible.x > self.x then self.x = self.x + pas else self.x = self.x - pas end',
 'vert': '-- input: n = 4\nreturn n * 2',
}
# Les mêmes avec des noms ANGLAIS, pour toutes les langues sauf le français (28/12/2026 : un testeur croyait devoir recopier « quantite »)
CODES_EN = {
 'soigner': '-- node: Heal hero\n-- input: amount = 10\n-- outputs: healed, already_full\nif health >= 100 then return "already_full" end\nhealth = math.min(100, health + amount)\nreturn "healed"',
 'viser': '-- node: Aim\n-- input: target = object\n-- input: mode = slow | fast\nif target == nil then return end\nlocal step = 1\nif mode == "fast" then step = 3 end\nif target.x > self.x then self.x = self.x + step else self.x = self.x - step end',
}
