import streamlit as st
import random

# ------------------------
# 初期化
# ------------------------
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.answers = []
    st.session_state.questions = []

# ------------------------
# 質問データ
# ------------------------
base_questions = [
    ("やすみじかん、なにしてる？", [
        "A はしりまわってあそぶ",
        "B みんなのようすを見てうごく",
        "C すわってしずかにあそぶ",
        "D きぶんであそびかえる"
    ]),
    ("ともだちとけんかしたら？", [
        "A すぐいいかえす",
        "B いちどきいてからはなす",
        "C あまり気にしない",
        "D あいてにあわせてかえる"
    ]),
    ("ゲームでだいじなのは？", [
        "A はやくかつこと",
        "B まけないこと",
        "C ながくつづけること",
        "D あいてにあわせること"
    ]),
    ("しゅくだいはどうする？", [
        "A いっきにおわらせる",
        "B ていねいにやる",
        "C すこしずつやる",
        "D きぶんでやりかたをかえる"
    ]),
    ("あたらしいあそびをするときは？", [
        "A すぐやってみる",
        "B ルールを見てからやる",
        "C ゆっくりなれる",
        "D みんなにあわせる"
    ]),
]

extra_questions = [
    ("ヒーローになるなら？", [
        "A こうげきでたたかう",
        "B まもりながらたたかう",
        "C ずっとがんばる",
        "D なんでもできる"
    ]),
    ("すきなどうぶつは？", [
        "A ライオン",
        "B ゾウ",
        "C カメ",
        "D サル"
    ]),
    ("ふしぎなちからをみにつけるなら？", [
        "A いっしゅんでパワーアップ",
        "B なんでもまもるバリアー",
        "C どんなダメージもすぐにかいふく",
        "D あいてにあわせていろんなちからがつかえる"
    ]),
]

def generate_questions():
    q = base_questions.copy()
    q.append(random.choice(extra_questions))
    random.shuffle(q)
    return q

# ------------------------
# 判定
# ------------------------
def get_result(answers):
    count = {"A":0, "B":0, "C":0, "D":0}
    for a in answers:
        count[a] += 1

    max_score = max(count.values())
    top = [k for k, v in count.items() if v == max_score]

    if len(top) > 1:
        return "バランス"

    return {
        "A": "アタック",
        "B": "ディフェンス",
        "C": "スタミナ",
        "D": "バランス"
    }[top[0]]

# ------------------------
# 画面分岐
# ------------------------
if st.session_state.step == 0:
    st.title("🌀 ベイブレードしんだん")
    st.write("キミにぴったりのタイプをみつけよう！")

    if st.button("▶ スタート！"):
        st.session_state.questions = generate_questions()
        st.session_state.answers = []
        st.session_state.step = 1
        st.rerun()

elif st.session_state.step <= len(st.session_state.questions):

    q_index = st.session_state.step - 1
    question, options = st.session_state.questions[q_index]

    st.write(f"Q{st.session_state.step}")
    st.subheader(question)

    selected = st.radio(
        "えらんでね！",
        options,
        index=None,
        key=f"q_{q_index}"
    )

    if selected is not None:
        st.session_state.answers.append(selected[0])
        st.session_state.step += 1
        st.rerun()

# ------------------------
# 結果画面（売れる版）
# ------------------------
else:
    result = get_result(st.session_state.answers)

    st.title("🎉 けっか！")

    if result == "アタック":
        st.header("💥 アタックタイプ！")
        st.subheader("キミは…こうげきマスター！")
        st.write("いっしゅんで勝負をきめるスピードタイプ！ドカンと決めよう！🔥")

        st.image("https://m.media-amazon.com/images/I/61MpAh-qOsL._AC_SY450_.jpg", width=200)
        st.write("🔥 ドランソード")
        st.link_button("👉 キミにおすすめ！チェックする", "https://www.amazon.co.jp/dp/B0C52R16P1")

        st.image("https://m.media-amazon.com/images/I/715NtHVPy-L._AC_SY450_.jpg", width=200)
        st.write("🔥 フェニックスウイング")
        st.link_button("👉 もうひとつの強いベイを見る", "https://www.amazon.co.jp/dp/B0CMZSRJ3Q")

    elif result == "ディフェンス":
        st.header("🛡 ディフェンスタイプ！")
        st.subheader("キミは…まもりのたつじん！")
        st.write("どんなこうげきもはねかえす！さいごに勝つのはキミだ！💪")

        st.image("https://m.media-amazon.com/images/I/61N7ksTpjhL._AC_SY450_.jpg", width=200)
        st.write("🛡 ナイトフォートレス")
        st.link_button("👉 キミにおすすめ！チェックする", "https://www.amazon.co.jp/dp/B0GMDYS21K")

        st.image("https://m.media-amazon.com/images/I/71AMNY-FmqL._AC_SY450_.jpg", width=200)
        st.write("🛡 レオンクレスト")
        st.link_button("👉 もうひとつの強いベイを見る", "https://www.amazon.co.jp/dp/B0D91K2WMS")

    elif result == "スタミナ":
        st.header("🔄 スタミナタイプ！")
        st.subheader("キミは…ねばりの王さま！")
        st.write("さいごまでぐるぐる！あきらめない力で勝とう！🔥")

        st.image("https://m.media-amazon.com/images/I/61qO6OBNzBL._AC_SY450_.jpg", width=200)
        st.write("🔄 ウィザードアーク")
        st.link_button("👉 キミにおすすめ！チェックする", "https://www.amazon.co.jp/dp/B0DWSRHP7J")

        st.image("https://m.media-amazon.com/images/I/61aJExH96+L._AC_SY450_.jpg", width=200)
        st.write("🔄 ヘルズサイズ")
        st.link_button("👉 もうひとつの強いベイを見る", "https://www.amazon.co.jp/dp/B0C52C4L3T")

    else:
        st.header("⚡ バランスタイプ！")
        st.subheader("キミは…オールラウンダー！")
        st.write("なんでもできる最強タイプ！あいてにあわせて勝とう！✨")

        st.image("https://m.media-amazon.com/images/I/61WEAT7WNKL._AC_SY450_.jpg", width=200)
        st.write("⚡ エンペラーマイト")
        st.link_button("👉 キミにおすすめ！チェックする", "https://www.amazon.co.jp/dp/B0FV6Y4MH4")

        st.image("https://m.media-amazon.com/images/I/712keT+tMML._AC_SY450_.jpg", width=200)
        st.write("⚡ スコーピオスピア")
        st.link_button("👉 もうひとつの強いベイを見る", "https://www.amazon.co.jp/dp/B0F47G3QJT")

    st.divider()

    st.write("👇 ほかのタイプも見てみる？")

    if st.button("🔁 もういちどやる"):
        st.session_state.step = 0
        st.rerun()