# 美术资源放置目录

按 `docs/pugc-preproduction/xinsheng/10-美术资源需求清单.md` 的 id 放置：

```
resources/art/
  characters/   actor_jiu.png  actor_ling.png  actor_crow_sentry.png ...
  props/        prop_stump_solid.png  prop_vine_gate.png ...
  env/          env_floor.png  env_wall.png  env_room_bg_z1.png ...
  ui/           ui_panel.png  ui_btn_normal.png ...
  fx/           fx_flower_bloom.png ...
  icons/        icon_print_chirp.png ...
```

规则：
- 文件名 = 素材 id，扩展名 .png，32-bit RGBA
- 尺寸严格等于清单标称值（1x，不缩放）
- 四周至少 4px 全透明边
- 存在即自动替换占位图形；缺失则安全回退（Art.has 判定）
- 角色类若提供整张立绘，代码就不再额外绘制喙/眼睛/尾羽等零件
