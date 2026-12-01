# -*- coding: utf-8 -*-
"""
今日の夕飯ガチャ
================
「今日何食べよ」で悩んだときに、ボタンを押すと夕飯を1つ決めてくれるアプリ。

- カテゴリ（全部／自炊／外食／テイクアウト）は中華風の札（プラーク）型ボタンで選ぶ
  （選んだ札が赤地に金枠になる）
- 「胃に優しいモード」は逆さ福の画像ボタンでON／OFF（ONで濃い赤、OFFで淡い色）
- 直前に出たメニューは続けて出ない
- 上部に中華風パンダのバナー画像、下部の実行ボタンも逆さ福の画像ボタン

実行方法： py dinner_gacha.py
※ 画像6枚（bg_banner.png / fuku_button.png / gentle_on.png / gentle_off.png /
   plaque_on.png / plaque_off.png）をこのファイルと同じフォルダに置くこと
"""

import os
import random
import tkinter as tk

# メニューの一覧： (名前, カテゴリ, 胃に優しいか)
MENUS = [
    # 自炊
    ("カレー", "自炊", True),
    ("鍋", "自炊", True),
    ("肉じゃが", "自炊", True),
    ("親子丼", "自炊", True),
    ("生姜焼き", "自炊", True),
    ("焼き魚と味噌汁", "自炊", True),
    ("野菜炒め", "自炊", True),
    ("麻婆豆腐", "自炊", True),
    ("パスタ", "自炊", True),
    ("うどん", "自炊", True),
    ("そば", "自炊", True),
    ("チャーハン", "自炊", True),
    ("お茶漬け", "自炊", True),
    ("雑炊", "自炊", True),
    ("スープとパン", "自炊", True),
    ("ハンバーグ", "自炊", False),
    ("唐揚げ", "自炊", False),
    # 外食
    ("松屋", "外食", True),
    ("吉野家", "外食", True),
    ("すき家", "外食", True),
    ("うどん屋", "外食", True),
    ("そば屋", "外食", True),
    ("定食屋", "外食", True),
    ("ファミレス", "外食", True),
    ("回転寿司", "外食", True),
    ("カレー屋", "外食", True),
    ("ハンバーガー", "外食", False),
    ("ラーメン屋", "外食", False),
    ("中華料理屋", "外食", False),
    ("イタリアン", "外食", False),
    ("焼き鳥屋", "外食", False),
    ("焼肉屋", "外食", False),
    # テイクアウト
    ("コンビニ弁当", "テイクアウト", True),
    ("スーパーのお惣菜", "テイクアウト", True),
    ("寿司パック", "テイクアウト", True),
    ("おにぎりと味噌汁", "テイクアウト", True),
    ("サンドイッチ", "テイクアウト", True),
    ("牛丼のテイクアウト", "テイクアウト", False),
    ("ピザ", "テイクアウト", False),
    ("唐揚げ弁当", "テイクアウト", False),
]

CATEGORIES = ["全部", "自炊", "外食", "テイクアウト"]

BG = "#fff2df"  # バナー画像の地色に合わせたクリーム色
RED = "#c0392b"  # 中華風の赤
DARK = "#5a3a1a"  # 文字色（こげ茶）


def choose_menu(category, gentle_only, last_name):
    """条件に合うメニューをランダムに1つ選んで返す。"""
    candidates = []
    for name, cat, gentle in MENUS:
        if category != "全部" and cat != category:
            continue
        if gentle_only and not gentle:
            continue
        if name == last_name:
            continue  # 直前と同じものは続けて出さない
        candidates.append(name)
    if not candidates:
        return "（候補がありません）"
    return random.choice(candidates)


def main():
    root = tk.Tk()
    root.title("今日の夕飯ガチャ")
    root.resizable(False, False)  # 窓の大きさは中身に合わせて自動
    root.configure(bg=BG)

    base_dir = os.path.dirname(os.path.abspath(__file__))

    # バナー画像
    banner = tk.PhotoImage(file=os.path.join(base_dir, "bg_banner.png"))
    root.banner = banner  # 画像が消えないよう参照を残す
    tk.Label(root, image=banner, bg=BG).pack()

    state = {"last": "", "category": "全部", "gentle": False}

    tk.Label(
        root, text="今日の夕飯ガチャ", font=("", 16, "bold"), bg=BG, fg="#b03a2e"
    ).pack(pady=(10, 4))
    tk.Label(root, text="悩んだら、ガチャに決めてもらおう", bg=BG, fg="#8a5a2b").pack()

    # ---- カテゴリ選択（中華風の札型ボタン。選んだ札が赤地に金枠になる） ----
    tk.Label(root, text="カテゴリ", font=("", 11, "bold"), bg=BG, fg=DARK).pack(
        pady=(10, 2)
    )
    img_plaq_on = tk.PhotoImage(file=os.path.join(base_dir, "plaque_on.png"))
    img_plaq_off = tk.PhotoImage(file=os.path.join(base_dir, "plaque_off.png"))
    root.img_plaq_on = img_plaq_on
    root.img_plaq_off = img_plaq_off
    frame_cat = tk.Frame(root, bg=BG)
    frame_cat.pack()
    cat_buttons = {}

    def refresh_categories():
        for cat, btn in cat_buttons.items():
            if cat == state["category"]:
                btn.configure(image=img_plaq_on, fg="#fff2df")
            else:
                btn.configure(image=img_plaq_off, fg=RED)

    def select_category(cat):
        state["category"] = cat
        refresh_categories()

    for i, cat in enumerate(CATEGORIES):
        b = tk.Button(
            frame_cat,
            image=img_plaq_off,
            text=cat,
            compound="center",  # 画像の真ん中に文字を重ねる
            font=("", 12, "bold"),
            fg=RED,
            bg=BG,
            activebackground=BG,
            relief="flat",
            borderwidth=0,
            cursor="hand2",
            command=lambda c=cat: select_category(c),
        )
        b.grid(row=i // 2, column=i % 2, padx=4, pady=4)  # 2×2に並べる
        cat_buttons[cat] = b
    refresh_categories()

    # ---- 胃に優しいモード（逆さ福の画像ボタンでON／OFF） ----
    img_on = tk.PhotoImage(file=os.path.join(base_dir, "gentle_on.png"))
    img_off = tk.PhotoImage(file=os.path.join(base_dir, "gentle_off.png"))
    root.img_on = img_on
    root.img_off = img_off
    var_gentle_text = tk.StringVar(value="胃に優しいモード：OFF")

    def toggle_gentle():
        state["gentle"] = not state["gentle"]
        btn_gentle.configure(image=img_on if state["gentle"] else img_off)
        var_gentle_text.set(f"胃に優しいモード：{'ON' if state['gentle'] else 'OFF'}")

    btn_gentle = tk.Button(
        root,
        image=img_off,
        textvariable=var_gentle_text,
        compound="left",  # 画像の右に文字（縦幅を節約）
        font=("", 11, "bold"),
        fg=DARK,
        bg=BG,
        activebackground=BG,
        relief="flat",
        borderwidth=0,
        cursor="hand2",
        command=toggle_gentle,
    )
    btn_gentle.pack(pady=(8, 0))

    # ---- 結果表示 ----
    var_result = tk.StringVar(value="？？？")
    tk.Label(root, textvariable=var_result, font=("", 18, "bold"), fg=RED, bg=BG).pack(
        pady=(10, 2)
    )
    def spin():
        result = choose_menu(state["category"], state["gentle"], state["last"])
        state["last"] = result  # 「続けて出さない」判定用にだけ覚えておく（表示はしない）
        var_result.set(result)

    # ---- 実行ボタン（逆さ福の画像ボタン） ----
    fuku = tk.PhotoImage(file=os.path.join(base_dir, "fuku_button.png"))
    root.fuku = fuku
    tk.Button(
        root,
        image=fuku,
        text="ガチャを回す",
        compound="top",
        font=("", 12, "bold"),
        fg=RED,
        bg=BG,
        activebackground=BG,
        relief="flat",
        borderwidth=0,
        cursor="hand2",
        command=spin,
    ).pack(pady=(8, 12))

    root.mainloop()


if __name__ == "__main__":
    main()
