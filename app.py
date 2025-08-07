import streamlit as st
import random
import time

# --- アプリケーションの基本設定 ---
# ページのタイトルとレイアウトを設定します。
st.set_page_config(page_title="カードパック開封シミュレーター", layout="wide")

st.title("カードパック開封シミュレーター")
st.write("好きなパックを選んで、クリックで開封しよう！")

# --- カードとパックのデータ準備 ---
# 将来的には、このリストにご自身のカードの情報を追加・変更してください。
# 例: {"name": "リザードン", "image_url": "images/charizard.jpg", "rarity": "SR"}
CARD_DATABASE = [
    {"name": "フシギダネ", "image_url": "https://picsum.photos/seed/1/300/420"},
    {"name": "ヒトカゲ", "image_url": "https://picsum.photos/seed/2/300/420"},
    {"name": "ゼニガメ", "image_url": "https://picsum.photos/seed/3/300/420"},
    {"name": "ピカチュウ", "image_url": "https://picsum.photos/seed/4/300/420"},
    {"name": "イーブイ", "image_url": "https://picsum.photos/seed/5/300/420"},
    {"name": "カビゴン", "image_url": "https://picsum.photos/seed/6/300/420"},
    {"name": "ミュウ", "image_url": "https://picsum.photos/seed/7/300/420"},
    {"name": "コイキング", "image_url": "https://picsum.photos/seed/8/300/420"},
    {"name": "メタモン", "image_url": "https://picsum.photos/seed/9/300/420"},
    {"name": "ゲンガー", "image_url": "https://picsum.photos/seed/10/300/420"},
]

# パックのデータ (こちらもご自由にカスタマイズしてください)
PACK_DATA = {
    "pack_A": {"name": "伝説の始まり", "image_url": "https://picsum.photos/seed/A/250/350"},
    "pack_B": {"name": "未知なる力", "image_url": "https://picsum.photos/seed/B/250/350"},
    "pack_C": {"name": "未来への挑戦", "image_url": "https://picsum.photos/seed/C/250/350"},
}

# --- セッション管理 (アプリの状態を保持するための仕組み) ---
# st.session_stateに変数を初期化しておくと、ボタンクリックなどで再実行されても値が保持されます。
if 'screen' not in st.session_state:
    st.session_state.screen = 'select_pack'  # 現在表示している画面を管理
if 'drawn_cards' not in st.session_state:
    st.session_state.drawn_cards = []  # 引いたカードのリストを保持
if 'current_card_index' not in st.session_state:
    st.session_state.current_card_index = 0  # 現在表示しているカードの番号を保持

# --- 画面ごとの処理を分岐 ---

# ① パック選択画面
if st.session_state.screen == 'select_pack':
    st.header("① パックを選択してください")
    cols = st.columns(len(PACK_DATA))
    
    # 用意したパックの数だけ繰り返し表示
    for i, (pack_id, pack_info) in enumerate(PACK_DATA.items()):
        with cols[i]:
            st.image(pack_info["image_url"], caption=pack_info["name"])
            # ボタンが押されたら、状態を'opening_pack'に変更して再実行
            if st.button(f"{pack_info['name']}を開ける", key=pack_id):
                st.session_state.screen = 'opening_pack'
                st.rerun()

# ②-③ パック開封演出 兼 カードを引く処理
elif st.session_state.screen == 'opening_pack':
    st.header("パックを開封中...")
    # プログレスバーで開封している雰囲気を演出
    my_bar = st.progress(0)
    for percent_complete in range(100):
        time.sleep(0.01) # 少し待つ
        my_bar.progress(percent_complete + 1)
    
    # CARD_DATABASEから5枚のカードをランダムに引く（重複なし）
    st.session_state.drawn_cards = random.sample(CARD_DATABASE, 5)
    st.session_state.current_card_index = 0
    # 状態を'view_cards'に変更して再実行
    st.session_state.screen = 'view_cards'
    st.rerun()

# ④ 1枚ずつカードを見る画面
elif st.session_state.screen == 'view_cards':
    idx = st.session_state.current_card_index
    card = st.session_state.drawn_cards[idx]
    
    st.header(f"④ カードを確認中 ({idx + 1}/5枚目)")
    
    col1, col2 = st.columns(2)
    with col1:
        # カードの裏面のダミー画像
        st.image("https://picsum.photos/seed/back/300/420", caption="カードの裏面")

    with col2:
        # 引いたカードの画像
        st.image(card["image_url"], caption=card["name"])
    
    st.subheader(f"「{card['name']}」を引いた！")

    # 最後のカードかどうかでボタンのテキストを変更
    button_text = "次のカードへ" if idx < 4 else "結果を見る"
    if st.button(button_text):
        if idx < 4:
            # まだカードが残っている場合
            st.session_state.current_card_index += 1
        else:
            # 最後のカードの場合、結果表示画面へ
            st.session_state.screen = 'show_results'
        st.rerun()

# ⑤ 最終結果表示画面
elif st.session_state.screen == 'show_results':
    st.header("⑤ 今回の結果")
    st.balloons() # お祝いのアニメーション
    
    # 5枚のカードを並べて表示
    cols = st.columns(5)
    for i, card in enumerate(st.session_state.drawn_cards):
        with cols[i]:
            st.image(card["image_url"], caption=card["name"])
    
    st.subheader("おめでとうございます！以下の5枚のカードを手に入れました。")
    card_names = ", ".join([card["name"] for card in st.session_state.drawn_cards])
    st.write(card_names)
    
    # 最初からやり直すためのボタン
    if st.button("もう一度パックを開ける"):
        # 全ての状態を初期値に戻す
        st.session_state.screen = 'select_pack'
        st.session_state.drawn_cards = []
        st.session_state.current_card_index = 0
        st.rerun()
