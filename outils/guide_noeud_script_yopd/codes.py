"""Les morceaux de script du guide « Créer un nœud avec un script » (les mêmes dans toutes les langues : les ordres ne se traduisent pas)."""
CODES = {
 'soigner': '-- node: Soigner\n-- input: quantite = 10\n-- outputs: soigne, deja_plein\nif sante >= 100 then return "deja_plein" end\nsante = math.min(100, sante + quantite)\nreturn "soigne"',
 'viser': '-- node: Viser\n-- input: cible = object\n-- input: mode = lent | vite\nif cible == nil then return end\nlocal pas = 1\nif mode == "vite" then pas = 3 end\nif cible.x > self.x then self.x = self.x + pas else self.x = self.x - pas end',
 'vert': '-- input: n = 4\nreturn n * 2',
}
