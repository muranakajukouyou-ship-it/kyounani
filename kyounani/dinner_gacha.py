# -*- coding: utf-8 -*-
"""
今日の夕飯ガチャ
================
「今日何食べよ」で悩んだときに、ボタンを押すと夕飯を1つ決めてくれるアプリ。

- カテゴリ（自炊／外食／テイクアウト／全部）が選べる
- 「胃に優しいモード」をONにすると、重いメニューが出なくなる
- 直前に出たメニューは続けて出ない

実行方法： python dinner_gacha.py
"""

import random
import tkinter as tk
from tkinter import ttk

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
    root.geometry("420x340")
    root.resizable(False, False)

    state = {"last": ""}  # 直前に出たメニュー

    tk.Label(root, text="今日の夕飯ガチャ", font=("", 16, "bold")).pack(pady=(16, 4))
    tk.Label(root, text="悩んだら、ガチャに決めてもらおう").pack()

    # カテゴリ選択
    var_category = tk.StringVar(value="全部")
    frame_cat = tk.Frame(root)
    frame_cat.pack(pady=(14, 0))
    tk.Label(frame_cat, text="カテゴリ：").pack(side="left")
    box = ttk.Combobox(
        frame_cat, textvariable=var_category, values=CATEGORIES, state="readonly", width=12
    )
    box.pack(side="left")

    # 胃に優しいモード
    var_gentle = tk.BooleanVar(value=False)
    tk.Checkbutton(root, text="胃に優しいモード（重いものは出ない）", variable=var_gentle).pack(pady=(8, 0))

    # 結果表示
    var_result = tk.StringVar(value="？？？")
    tk.Label(root, textvariable=var_result, font=("", 18, "bold"), fg="#a33327").pack(pady=(18, 4))
    var_last = tk.StringVar(value="")
    tk.Label(root, textvariable=var_last, fg="#888888").pack()

    def spin():
        result = choose_menu(var_category.get(), var_gentle.get(), state["last"])
        state["last"] = result
        var_result.set(result)
        var_last.set(f"（さっき出たのは：{result}）" if result else "")

    tk.Button(
        root,
        text="ガチャを回す",
        font=("", 13, "bold"),
        width=16,
        command=spin,
    ).pack(pady=(14, 0))

    root.mainloop()


if __name__ == "__main__":
    main()
