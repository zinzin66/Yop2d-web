"""Les morceaux de script montrés dans le guide (les mêmes dans toutes les langues : les ordres ne se traduisent pas)."""
CODES = {
 'premier': 'message("Bonjour !")',
 'variables': 'score = score + 1\n\nlocal bonus = 5\nscore = score + bonus',
 'objets': 'self.x = self.x + 1\nself.angle = 45\nself.size = 2\n\nlocal porte = object("Porte")\nporte.visible = false\n\nfor i, e in ipairs(objects("ennemi")) do\n    e:destroy()\nend',
 'update': 'function update(dt)\n    self.angle = self.angle + 180 * dt\nend',
 'wait': 'show("3")\nwait(1)\nshow("2")\nwait(1)\nshow("1")\nwait(1)\nshow()',
 'manette': 'function update(dt)\n    self.x = self.x + joystick_x * 5 * dt\n    self.y = self.y + joystick_y * 5 * dt\n    if button("action") then\n        sound(1)\n    end\nend',
 'doigt': 'function update(dt)\n    if self.touched then\n        self.size = 1.3\n    else\n        self.size = 1\n    end\n\n    local o = touched_object\n    if o then show(o.name) end\nend',
 'camera': 'camera(self)\nzoom(1.5)\nshake(0.4)\n\nself:jump(2)\nself:push(90, 5)',
 'noeud': '-- node: Soigner\n-- input: quantite = 10\n-- outputs: soigne, deja_plein\nif sante >= 100 then return "deja_plein" end\nsante = math.min(100, sante + quantite)\nreturn "soigne"',
 'vert': '-- input: n = 4\nreturn n * 2',
 'partager': 'local force = 0\n\nfunction update(dt)\n    force = joystick_x * 10\n    puissance = force\nend',
}
# Le tableau de tous les ordres : (ordre, clé de son explication)
ORDRES = [
 ('t', 'bases'),
 ('-- note', 'o_note'), ('local n = 0', 'o_local'), ('score = score + 1', 'o_var'), ('get("score")  set("score", 5)', 'o_get'),
 ('if n > 3 then ... else ... end', 'o_if'), ('for i = 1, 10 do ... end', 'o_for'), ('function update(dt) ... end', 'o_update'), ('function on_tap() ... end', 'o_tap'),
 ('wait(1.5)', 'o_wait'), ('stop()', 'o_stop'), ('math.random(1, 6)', 'o_random'), ('time()', 'o_time'), ('calc("len(nom)")', 'o_calc'),
 ('joystick_x  joystick_y', 'o_joy'), ('touch_x  touch_y  touching', 'o_touch'),
 ('touched_object  object_at(2, 3)', 'o_touched_object'), ('tilt_x  tilt_y', 'o_tilt'),
 ('button("jump")  "left"  "right"  "action"', 'o_button'),
 ('t', 'jeu'),
 ('message("Bravo", 2)', 'o_message'), ('show("Gagné !")  show()', 'o_show'), ('print(n)', 'o_print'), ('sound("saut")  sound(1)', 'o_sound'),
 ('music("nom")  music()', 'o_music'), ('scene("Niveau 2")', 'o_scene'), ('call("porte")', 'o_call'), ('run("Mon nœud")', 'o_run'),
 ('t', 'objets'),
 ('self', 'o_self'), ('other', 'o_other'), ('object("Lutin")', 'o_object'), ('objects("ennemi")  objects()', 'o_objects'),
 ('create(self)', 'o_create'), ('self.x  self.y  self.z', 'o_pos'), ('self.width  self.height', 'o_taille'),
 ('self.size  self.angle', 'o_size'), ('self.opacity  self.visible', 'o_opacity'), ('self.text  self.tag  self.name', 'o_text'),
 ('self.life  self.vie', 'o_life'), ('self.speedx  self.speedy', 'o_speed'), ('self:touches(other)', 'o_touches'), ('self.touched', 'o_touched'),
 ('self:push(90, 5)  self:jump(2)', 'o_push'), ('self:destroy()  self.exists', 'o_destroy'),
 ('t', 'camera'),
 ('camera(self)  camera(0, 0)  camera()', 'o_camera'), ('camera_x  camera_y', 'o_camxy'), ('zoom(1.5)  shake(0.4)', 'o_zoom'),
]
# Les mêmes avec des noms ANGLAIS, pour toutes les langues sauf le français (28/12/2026 : un testeur croyait devoir recopier « quantite »)
CODES_EN = {
 'premier': 'message("Hello!")',
 'objets': 'self.x = self.x + 1\nself.angle = 45\nself.size = 2\n\nlocal door = object("Door")\ndoor.visible = false\n\nfor i, e in ipairs(objects("enemy")) do\n    e:destroy()\nend',
 'noeud': '-- node: Heal hero\n-- input: amount = 10\n-- outputs: healed, already_full\nif health >= 100 then return "already_full" end\nhealth = math.min(100, health + amount)\nreturn "healed"',
 'partager': 'local force = 0\n\nfunction update(dt)\n    force = joystick_x * 10\n    power = force\nend',
}
ORDRES_EN = {  # ordre du tableau -> le même en anglais
 'calc("len(nom)")': 'calc("len(player_name)")',
 'message("Bravo", 2)': 'message("Well done", 2)',
 'show("Gagné !")  show()': 'show("You win!")  show()',
 'sound("saut")  sound(1)': 'sound("jump")  sound(1)',
 'music("nom")  music()': 'music("name")  music()',
 'scene("Niveau 2")': 'scene("Level 2")',
 'call("porte")': 'call("door")',
 'run("Mon nœud")': 'run("My node")',
 'object("Lutin")': 'object("Elf")',
 'objects("ennemi")  objects()': 'objects("enemy")  objects()',
 'self.life  self.vie': 'self.life  self.energy',
}
