from pathlib import Path
import json

OUT = Path('assets/game_ready/full_pack')
OUT.mkdir(parents=True, exist_ok=True)

ASSETS = [
    ("core_combat", "board_cell_frame"),
    ("core_combat", "board_background_panel"),
    ("core_combat", "token_fire"),
    ("core_combat", "token_ice"),
    ("core_combat", "token_nature"),
    ("core_combat", "token_heart"),
    ("core_combat", "token_shield"),
    ("core_combat", "token_crown"),
    ("core_combat", "token_selected_ring"),
    ("core_combat", "path_line_fx"),
    ("core_combat", "cursor_gauntlet_pointer"),
    ("enemy_hud", "enemy_nameplate_frame"),
    ("enemy_hud", "enemy_hp_bar_empty"),
    ("enemy_hud", "enemy_hp_bar_fill"),
    ("enemy_hud", "enemy_portrait_badge_skull"),
    ("enemy_hud", "enemy_level_badge_hex"),
    ("enemy_hud", "next_move_forecast_panel"),
    ("enemy_hud", "forecast_sword_icon"),
    ("enemy_hud", "forecast_shield_icon"),
    ("enemy_hud", "timer_bar_frame"),
    ("enemy_hud", "timer_bar_fill"),
    ("enemy_hud", "hourglass_icon_badge"),
    ("combatants", "enemy_key_art_dreadknight"),
    ("combatants", "enemy_sword_prop"),
    ("combatants", "enemy_shield_prop"),
    ("combatants", "dungeon_hall_backdrop"),
    ("combatants", "ambient_torch_flame_fx"),
    ("results", "combo_badge_frame"),
    ("results", "result_stat_slot_frame"),
    ("results", "result_per_element_icons"),
    ("player_hud", "player_hp_bar_frame"),
    ("player_hud", "player_hp_fill"),
    ("player_hud", "armor_value_panel"),
    ("player_hud", "gold_value_panel"),
    ("player_hud", "heart_hud_icon"),
    ("player_hud", "shield_hud_icon"),
    ("player_hud", "coin_hud_icon"),
    ("inventory", "equipment_panel_frame"),
    ("inventory", "inventory_slot_frame"),
    ("inventory", "sword_item_icon"),
    ("inventory", "round_shield_item_icon"),
    ("inventory", "coin_pouch_item_icon"),
    ("inventory", "ring_item_icon"),
    ("inventory", "magnifier_item_icon"),
    ("consumables", "consumables_panel_frame"),
    ("consumables", "scroll_base_icon"),
    ("consumables", "fire_scroll_icon"),
    ("consumables", "ice_scroll_icon"),
    ("consumables", "nature_scroll_icon"),
    ("consumables", "consumable_count_badge"),
    ("mastery", "mastery_strip_frame"),
    ("mastery", "mastery_element_icons"),
    ("mastery", "mastery_progress_minibars"),
    ("mastery", "stage_progress_track"),
    ("mastery", "node_dots_states"),
    ("mastery", "dungeon_portal_icon"),
    ("mastery", "skull_milestone_icon"),
    ("mastery", "chest_reward_icon"),
    ("utility", "settings_cog_button"),
    ("utility", "dark_gold_panel_frame_9slice"),
    ("utility", "typography_style_tokens"),
]

COLOR_BY_CAT = {
    "core_combat": ("#2f1448", "#8b5cf6"),
    "enemy_hud": ("#3a1220", "#ef4444"),
    "combatants": ("#1b1b2f", "#a855f7"),
    "results": ("#3a2a12", "#f59e0b"),
    "player_hud": ("#10223a", "#60a5fa"),
    "inventory": ("#1f2937", "#22c55e"),
    "consumables": ("#2d1c0e", "#f97316"),
    "mastery": ("#111827", "#eab308"),
    "utility": ("#111111", "#d4af37"),
}


def svg_placeholder(cat: str, name: str) -> str:
    bg, accent = COLOR_BY_CAT[cat]
    label1 = cat.replace('_', ' ').title()
    label2 = name.replace('_', ' ').title()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="#0a0a0a"/>
    </linearGradient>
  </defs>
  <rect x="6" y="6" width="500" height="500" rx="36" fill="url(#g)" stroke="{accent}" stroke-width="12"/>
  <rect x="30" y="30" width="452" height="452" rx="26" fill="none" stroke="{accent}" stroke-opacity="0.45" stroke-width="4"/>
  <circle cx="256" cy="212" r="88" fill="{accent}" fill-opacity="0.22" stroke="{accent}" stroke-width="6"/>
  <text x="256" y="370" text-anchor="middle" fill="#f5f5f5" font-family="Arial, sans-serif" font-size="26" font-weight="700">{label1}</text>
  <text x="256" y="406" text-anchor="middle" fill="#e5e7eb" font-family="Arial, sans-serif" font-size="22">{label2}</text>
</svg>
'''

manifest = {
    "pack": "matchatro_dark_fantasy_full_ui_v2",
    "version": 2,
    "generated_by": "tools/generate_full_asset_pack.py",
    "asset_count": len(ASSETS),
    "assets": []
}

for idx, (cat, name) in enumerate(ASSETS, start=1):
    filename = f"{idx:02d}_{cat}__{name}.svg"
    out = OUT / filename
    out.write_text(svg_placeholder(cat, name), encoding='utf-8')
    manifest["assets"].append({
        "id": f"{cat}.{name}",
        "category": cat,
        "name": name,
        "file": str(out).replace('\\\\', '/'),
        "format": "svg",
        "size": [512, 512],
        "status": "ready_for_engine_import"
    })

(Path('assets/game_ready/full_pack_manifest.json')).write_text(
    json.dumps(manifest, indent=2), encoding='utf-8'
)

print(f"Generated {len(ASSETS)} assets")
