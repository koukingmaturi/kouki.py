# Kouki.py
# 💘 MBTI診断（毒舌＋旅スポットリンク付き） by ChatGPT
# 使い方: streamlit run Kouki.py

import streamlit as st
import random

# ----------------------------
# ページ設定 & かわいめCSS
# ----------------------------
st.set_page_config(page_title="MBTI診断（毒舌＋旅スポット）", page_icon="💘", layout="centered")

CUTE_CSS = """
<style>
:root{
  --pink:#ff9ec2; --pink2:#ff6f91; --bg:#fff6fa; --card:#ffffff;
  --text:#333; --muted:#777; --shadow:0 8px 24px rgba(255,111,145,.25);
}
html, body, [class*="css"] {font-family: "Yu Gothic", "Hiragino Kaku Gothic ProN", "Noto Sans JP", sans-serif;}
main {background: linear-gradient(180deg, #fff6fb 0%, #ffe6f1 60%, #fff6fb 100%);}
.block-container {padding-top: 1.6rem !important;}
h1.title {
  color: var(--pink2); text-align:center; 
  font-weight:900; letter-spacing:.5px;
  background: linear-gradient(90deg, #ff86b1, #ffa8c8);
  -webkit-background-clip:text; -webkit-text-fill-color:transparent;
}
.subtitle {text-align:center; color:var(--muted); margin-top:-.5rem;}
.card {
  background: var(--card); border-radius:18px; padding:18px 18px;
  box-shadow: var(--shadow); border:1px solid #ffd1e2;
}
.qbox {
  background:#fff; border:1px solid #ffd1e2; border-radius:16px; padding:14px;
}
.progress-wrap {
  border:1px solid #ffd1e2; border-radius:12px; padding:8px 12px; background:#fff;
}
.btn-primary button {background: linear-gradient(90deg,#ff6f91,#ff9ec2)!important; border:none!important;}
.btn-ghost button {background:#fff!important; color:#ff6f91!important; border:1px solid #ff6f91!important;}
.badge {
  display:inline-block; padding:4px 10px; border-radius:999px; 
  background:#ffe4ef; color:#ff3f7a; font-weight:600; font-size:.85rem;
  border:1px solid #ffc3d7;
}
.small {color:#888; font-size:.9rem;}
.result-title {
  font-size: 1.6rem; font-weight: 900; color:#ff3f7a; text-align:center;
}
.link-list a {text-decoration:none; font-weight:600; color:#ff3f7a;}
.link-list a:hover {text-decoration:underline;}
hr.pink {border:none; height:1px; background:linear-gradient(90deg,#ffd3e3,#ff6f91,#ffd3e3);}
</style>
"""
st.markdown(CUTE_CSS, unsafe_allow_html=True)

st.markdown("<h1 class='title'>💘 MBTI診断 〜毒舌 × 旅スポット〜</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>50問に答えるだけ。性格をズバッと言い当てて、あなた向けの旅先もおすすめするよ。</p>", unsafe_allow_html=True)

# ----------------------------
# 5段階 → スコア変換
# ----------------------------
CHOICES = ["全くそう思わない", "あまり思わない", "どちらでもない", "少し思う", "とても思う"]
def to_score(choice: str) -> int:
    # -2, -1, 0, +1, +2
    idx = CHOICES.index(choice)
    return idx - 2

# ----------------------------
# 質問50（軸割り当て）
# axis: "EI","SN","TF","JP", dir: +は前者(E/S/T/J)寄り, -は後者(I/N/F/P)寄り
# ----------------------------
QUESTIONS = [
    # EI 13
    ("初対面でも会話の糸口を見つけるのは得意だ。", "EI", +1),
    ("人と長時間一緒にいるとエネルギーが増える。", "EI", +1),
    ("大人数の飲み会はワクワクより消耗が勝つ。", "EI", -1),
    ("雑談はむしろ好きな方だ。", "EI", +1),
    ("休日は人に会うより一人で充電したい。", "EI", -1),
    ("人前で話すとテンションが上がる。", "EI", +1),
    ("SNSで他人と絡むのが面倒に感じる。", "EI", -1),
    ("初めての場所でもすぐ打ち解ける。", "EI", +1),
    ("深夜に一人で静かに過ごすのが最高。", "EI", -1),
    ("知らない人だらけの場でも主導できる。", "EI", +1),
    ("人混みは基本しんどい。", "EI", -1),
    ("盛り上げ役になることが多い。", "EI", +1),
    ("人と会った後はひと休みが必要だ。", "EI", -1),

    # SN 12
    ("新しいアイデアよりも実用性を優先する。", "SN", +1),   # +でS
    ("目の前の事実よりも可能性やコンセプトを考えがちだ。", "SN", -1),
    ("証拠やデータがない話は信じにくい。", "SN", +1),
    ("比喩や物語から本質をつかむのが得意。", "SN", -1),
    ("“今ここ”より“これからどうなるか”をよく想像する。", "SN", -1),
    ("具体例がない説明はモヤモヤする。", "SN", +1),
    ("直感で方向性を決めることが多い。", "SN", -1),
    ("手触りのある成果を好む。", "SN", +1),
    ("抽象的な議論はワクワクする。", "SN", -1),
    ("決める前に現地確認や実験がしたい。", "SN", +1),
    ("理想より現実を見ようとする。", "SN", +1),
    ("発想の飛躍はむしろ得意。", "SN", -1),

    # TF 12
    ("結論は感情よりも妥当性（ロジック）で決める。", "TF", +1),  # +でT
    ("相手の気持ちを優先して自分の主張を引っ込めることがある。", "TF", -1),
    ("議論で間違いはハッキリ指摘したい。", "TF", +1),
    ("場の空気が険しいと正論は飲み込む。", "TF", -1),
    ("公平性は何より大事だ。", "TF", +1),
    ("人の悲しみに引っ張られやすい。", "TF", -1),
    ("効率が悪いと我慢できない。", "TF", +1),
    ("困っている人を見ると予定を変えてでも助けたい。", "TF", -1),
    ("厳しさより思いやりがチームを強くすると思う。", "TF", -1),
    ("意思決定は事実・指標を元に行う。", "TF", +1),
    ("“好き嫌い”が判断を左右することがある。", "TF", -1),
    ("筋が通らないことはしたくない。", "TF", +1),

    # JP 13
    ("締切や計画があるほうが力を出しやすい。", "JP", +1),  # +でJ
    ("予定は気分で変えてもいいと思う。", "JP", -1),
    ("タスクはToDoで管理したい。", "JP", +1),
    ("ノリと直感で決めるのも好き。", "JP", -1),
    ("机の上はだいたい整っている。", "JP", +1),
    ("旅先は行き当たりばったり派だ。", "JP", -1),
    ("決めごとが曖昧だと不安になる。", "JP", +1),
    ("状況に合わせて柔軟に動く方が向いている。", "JP", -1),
    ("終わらせてから遊ぶタイプ。", "JP", +1),
    ("締切ギリギリのスリルが好き。", "JP", -1),
    ("“まず段取り”が口ぐせ。", "JP", +1),
    ("“まずやってから考える”が口ぐせ。", "JP", -1),
    ("計画通り進むと気持ちいい。", "JP", +1),
]

# バリデーション（50問）
assert len(QUESTIONS) == 50

# ----------------------------
# セッション初期化
# ----------------------------
if "order" not in st.session_state:
    # シャッフル（ページ表示順）
    idxs = list(range(len(QUESTIONS)))
    random.shuffle(idxs)
    st.session_state.order = idxs
if "answers" not in st.session_state:
    st.session_state.answers = [None]*len(QUESTIONS)
if "i" not in st.session_state:
    st.session_state.i = 0
if "finished" not in st.session_state:
    st.session_state.finished = False
if "mbti" not in st.session_state:
    st.session_state.mbti = None

# ----------------------------
# 進行状況
# ----------------------------
i = st.session_state.i
total = len(QUESTIONS)
progress = (i/total)

with st.container():
    st.markdown("<div class='progress-wrap'><span class='badge'>進行状況</span>", unsafe_allow_html=True)
    st.progress(progress)
    st.markdown(f"<div class='small'>質問 {i+1} / {total}</div></div>", unsafe_allow_html=True)

st.markdown("<hr class='pink'/>", unsafe_allow_html=True)

# ----------------------------
# 1問ずつ表示（戻る/次へ）
# ----------------------------
axis_badge = {
    "EI": "外向/内向", "SN": "現実/直感", "TF": "思考/感情", "JP": "計画/柔軟"
}

q_text, axis, d = QUESTIONS[st.session_state.order[i]]
st.markdown(f"<div class='qbox'><span class='badge'>{axis_badge[axis]}</span><br><b>{q_text}</b></div>", unsafe_allow_html=True)

default_index = 2 if st.session_state.answers[st.session_state.order[i]] is None else CHOICES.index(st.session_state.answers[st.session_state.order[i]])
ans = st.radio("直感で選んでね", CHOICES, horizontal=True, index=default_index, key=f"radio_{i}")

# 現在の回答を保存
st.session_state.answers[st.session_state.order[i]] = ans

colA, colB, colC = st.columns([1,1,1])
with colA:
    if st.session_state.i > 0:
        if st.button("⬅️ 戻る", use_container_width=True):
            st.session_state.i -= 1
            st.experimental_rerun()
with colB:
    if st.session_state.i < total-1:
        if st.button("➡️ 次へ", use_container_width=True):
            st.session_state.i += 1
            st.experimental_rerun()
with colC:
    if st.session_state.i == total-1:
        if st.button("💘 診断する", use_container_width=True):
            st.session_state.finished = True

st.markdown("<hr class='pink'/>", unsafe_allow_html=True)

# ----------------------------
# 集計 & MBTI判定
# ----------------------------
def compute_mbti(answers):
    score = {"EI":0, "SN":0, "TF":0, "JP":0}
    for idx, choice in enumerate(answers):
        if choice is None: 
            continue
        q_text, axis, direction = QUESTIONS[idx]
        val = to_score(choice) * (1 if direction>0 else -1)
        score[axis] += val

    letters = []
    letters.append("E" if score["EI"] >= 0 else "I")
    letters.append("S" if score["SN"] >= 0 else "N")
    letters.append("T" if score["TF"] >= 0 else "F")
    letters.append("J" if score["JP"] >= 0 else "P")
    return "".join(letters), score

# ----------------------------
# 結果データ（16タイプ）
# * スポットは安定性の高いWikipedia等へのリンクを使用
# ----------------------------
RESULTS = {
    "ISTJ": {
        "desc": "責任感の鬼。整ってない世界を見ると呼吸が乱れる。完璧主義は美徳だけど、人間はExcelじゃない。効率の悪い動きにイライラしがち。",
        "spirit": "堅実で秩序を重視。手順と結果の一貫性が心の安定剤。",
        "diss": "正しさで殴らないの、たまにはね。正論は正しいけど“冷たい”って言われてない？",
        "advice": "80点で進める勇気を。柔らかさは成果の敵じゃない。",
        "tochigi": [
            ("日光東照宮", "https://ja.wikipedia.org/wiki/%E6%97%A5%E5%85%89%E6%9D%B1%E7%85%A7%E5%AE%AE"),
            ("大谷資料館", "https://ja.wikipedia.org/wiki/%E5%A4%A7%E8%B0%B7%E8%B3%87%E6%96%99%E9%A4%A8"),
        ],
        "kanto": [
            ("東京駅丸の内", "https://ja.wikipedia.org/wiki/%E4%B8%B8%E3%81%AE%E5%86%85"),
            ("横浜赤レンガ倉庫", "https://ja.wikipedia.org/wiki/%E6%A8%AA%E6%B5%9C%E8%B5%A4%E3%83%AC%E3%83%B3%E3%82%AC%E5%80%89%E5%BA%AB"),
        ],
        "japan": [
            ("京都・金閣寺", "https://ja.wikipedia.org/wiki/%E9%87%91%E9%96%A3%E5%AF%BA"),
            ("奈良・東大寺", "https://ja.wikipedia.org/wiki/%E6%9D%B1%E5%A4%A7%E5%AF%BA"),
        ],
    },
    "ISFJ": {
        "desc": "優しさが服着て歩いてる。気づけば誰かの面倒を見て自分がヘロヘロ。断れないのが致命傷。",
        "spirit": "調和と献身。人の痛みを拾うセンサーが過敏。",
        "diss": "“いい人”やりすぎて、都合よく使われてない？ NOは優しさの一種だよ。",
        "advice": "“自分のための予定”を先にカレンダーへ。埋めた時間は守って。",
        "tochigi": [
            ("那須・南ヶ丘牧場", "https://ja.wikipedia.org/wiki/%E5%8D%97%E3%83%B6%E4%B8%98%E7%89%A7%E5%A0%B4"),
            ("足利フラワーパーク", "https://ja.wikipedia.org/wiki/%E8%B6%B3%E5%88%A9%E3%83%95%E3%83%A9%E3%83%AF%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF"),
        ],
        "kanto": [
            ("鎌倉・長谷寺", "https://ja.wikipedia.org/wiki/%E9%95%B7%E8%B0%B7%E5%AF%BA_(%E9%8E%8C%E5%80%89%E5%B8%82)"),
            ("等々力渓谷", "https://ja.wikipedia.org/wiki/%E7%AD%89%E3%80%85%E5%8A%9B%E6%B8%93%E8%B0%B7"),
        ],
        "japan": [
            ("北海道・美瑛の丘", "https://ja.wikipedia.org/wiki/%E7%BE%8E%E7%91%9B%E7%94%BA"),
            ("京都・清水寺", "https://ja.wikipedia.org/wiki/%E6%B8%85%E6%B0%B4%E5%AF%BA"),
        ],
    },
    "INFJ": {
        "desc": "人の感情を読みすぎて自分がすり減る。理想は高い、現実はしんどい。世界を救う前に睡眠を。",
        "spirit": "洞察と意味。静かに深く、本質を求める。",
        "diss": "全部抱え込むの、やめたら？『助けて』って言うほうが勇気いるんだよ。",
        "advice": "“一人でやらない”をルール化。小さく相談する練習を。",
        "tochigi": [
            ("足利フラワーパーク（夜景）", "https://ja.wikipedia.org/wiki/%E8%B6%B3%E5%88%A9%E3%83%95%E3%83%A9%E3%83%AF%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF"),
            ("益子焼の里", "https://ja.wikipedia.org/wiki/%E7%9B%8A%E5%AD%90%E7%94%BA"),
        ],
        "kanto": [
            ("鎌倉・報国寺（竹の寺）", "https://ja.wikipedia.org/wiki/%E5%A0%B1%E5%9B%BD%E5%AF%BA"),
            ("明治神宮", "https://ja.wikipedia.org/wiki/%E6%98%8E%E6%B2%BB%E7%A5%9E%E5%AE%AE"),
        ],
        "japan": [
            ("奈良・春日大社", "https://ja.wikipedia.org/wiki/%E6%98%A5%E6%97%A5%E5%A4%A7%E7%A4%BE"),
            ("熊本・黒川温泉", "https://ja.wikipedia.org/wiki/%E9%BB%92%E5%B7%9D%E6%B8%A9%E6%B3%89"),
        ],
    },
    "INTJ": {
        "desc": "戦略脳。論理は完璧、感情は後回し。恋愛をKPI管理しないように。",
        "spirit": "構想と最適化。静かな闘志で長期戦を勝ちにいく。",
        "diss": "“それ論理的に正しいけど、人は動かない”って経験もうしたよね？",
        "advice": "感情変数もモデルに入れて。共感はコスパ良い投資だよ。",
        "tochigi": [
            ("英国家別荘（日光）", "https://ja.wikipedia.org/wiki/%E8%8B%B1%E5%9B%BD%E5%A4%A7%E4%BD%BF%E9%A4%A8%E5%88%A5%E8%8D%98%E8%A8%98%E5%BF%B5%E5%85%AC%E5%9C%92"),
            ("宇都宮美術館", "https://ja.wikipedia.org/wiki/%E5%AE%87%E9%83%BD%E5%AE%AE%E7%BE%8E%E8%A1%93%E9%A4%A8"),
        ],
        "kanto": [
            ("国立新美術館", "https://ja.wikipedia.org/wiki/%E5%9B%BD%E7%AB%8B%E6%96%B0%E7%BE%8E%E8%A1%93%E9%A4%A8"),
            ("上野・東京国立博物館", "https://ja.wikipedia.org/wiki/%E6%9D%B1%E4%BA%AC%E5%9B%BD%E7%AB%8B%E5%8D%9A%E7%89%A9%E9%A4%A8"),
        ],
        "japan": [
            ("京都・銀閣寺", "https://ja.wikipedia.org/wiki/%E6%AD%A6%E5%AE%B6%E6%96%B0%E4%B9%9D"),
            ("福岡・九州国立博物館", "https://ja.wikipedia.org/wiki/%E4%B9%9D%E5%B7%9E%E5%9B%BD%E7%AB%8B%E5%8D%9A%E7%89%A9%E9%A4%A8"),
        ],
    },
    "ISTP": {
        "desc": "静かな職人。群れない自由人。実は情に厚いけど、表に出さないから誤解されがち。",
        "spirit": "実践と技巧。黙ってやってみせるタイプ。",
        "diss": "クールぶって距離を取るの、楽だけど孤独も増えるよ？",
        "advice": "一言だけでも“助けて”を出す練習。人も使おう、道具みたいに。",
        "tochigi": [
            ("いろは坂ドライブ", "https://ja.wikipedia.org/wiki/%E3%81%84%E3%82%8D%E3%81%AF%E5%9D%82"),
            ("ツインリンクもてぎ", "https://ja.wikipedia.org/wiki/%E3%83%A2%E3%83%93%E3%83%AA%E3%83%86%E3%82%A3%E3%83%A2%E3%83%BC%E3%82%BF%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF_%E3%83%84%E3%82%A4%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%82%82%E3%81%A6%E3%81%8E"),
        ],
        "kanto": [
            ("箱根・大観山スカイラウンジ", "https://ja.wikipedia.org/wiki/%E7%AE%B1%E6%A0%B9"),
            ("湘南ドライブ", "https://ja.wikipedia.org/wiki/%E8%97%A4%E6%B4%A5%E5%B8%82"),
        ],
        "japan": [
            ("知床横断道路", "https://ja.wikipedia.org/wiki/%E7%9F%A5%E5%BA%8A%E5%9C%B0%E5%8C%BA"),
            ("沖縄・古宇利大橋", "https://ja.wikipedia.org/wiki/%E5%8F%A4%E5%AE%87%E5%88%A9%E5%A4%A7%E6%A9%8B"),
        ],
    },
    "ISFP": {
        "desc": "やさしい自由人。空気は読めるが縛られるのは無理。世界はマイペースで味わう主義。",
        "spirit": "感性と調和。静かな愛情で場を温める。",
        "diss": "“いい人止まり”で終わらないために、一歩の主張を。",
        "advice": "好きの輪郭を言語化しよう。伝えた瞬間から世界が味方する。",
        "tochigi": [
            ("那須ステンドグラス美術館", "https://ja.wikipedia.org/wiki/%E9%82%A3%E9%A0%88%E5%88%A9%E7%94%A3%E3%82%BA"),
            ("益子・カフェ散歩", "https://ja.wikipedia.org/wiki/%E7%9B%8A%E5%AD%90%E7%94%BA"),
        ],
        "kanto": [
            ("葉山・森戸海岸", "https://ja.wikipedia.org/wiki/%E8%91%89%E5%B1%B1%E7%94%BA"),
            ("自由が丘・雑貨通り", "https://ja.wikipedia.org/wiki/%E7%BE%8E%E5%AE%B9%E5%AE%A4%E8%A1%97"),  # 近傍リンク代替
        ],
        "japan": [
            ("京都・嵐山", "https://ja.wikipedia.org/wiki/%E5%B5%90%E5%B1%B1"),
            ("香川・父母ヶ浜", "https://ja.wikipedia.org/wiki/%E7%88%B6%E6%AF%8D%E3%83%B6%E6%B5%9C"),
        ],
    },
    "INFP": {
        "desc": "理想に恋するロマン派。現実の荒さにすぐ心が擦り切れる。優しすぎて自分が後回し常習犯。",
        "spirit": "意味と物語。静かに燃える真面目な夢追い。",
        "diss": "“察してほしい”は魔法じゃない。言わなきゃ伝わらないよ？",
        "advice": "完璧じゃなくていいから、今日の小さな実行を。",
        "tochigi": [
            ("那須・GOOD NEWS 周辺散策", "https://ja.wikipedia.org/wiki/%E9%82%A3%E9%A0%88%E5%8E%9F"),
            ("足利学校", "https://ja.wikipedia.org/wiki/%E8%B6%B3%E5%88%A9%E5%AD%A6%E6%A0%A1"),
        ],
        "kanto": [
            ("鎌倉・御霊神社と江ノ電", "https://ja.wikipedia.org/wiki/%E5%BE%A1%E9%9C%8A%E7%A5%9E%E7%A4%BE_(%E9%8E%8C%E5%80%89%E5%B8%82)"),
            ("吉祥寺・井の頭公園", "https://ja.wikipedia.org/wiki/%E4%BA%95%E3%81%AE%E9%A0%AD%E5%85%AC%E5%9C%92"),
        ],
        "japan": [
            ("京都・哲学の道", "https://ja.wikipedia.org/wiki/%E5%93%B2%E5%AD%A6%E3%81%AE%E9%81%93"),
            ("香川・父母ヶ浜", "https://ja.wikipedia.org/wiki/%E7%88%B6%E6%AF%8D%E3%83%B6%E6%B5%9C"),
        ],
    },
    "INTP": {
        "desc": "思考は迷宮。会話が気づくと実験レポート。結論より仮説のほうが好き。",
        "spirit": "探究と仕組み。静かに世界をハックする頭脳派。",
        "diss": "理屈が通っても、心が動かなきゃ人は動かない。覚えとこ？",
        "advice": "“わかりやすさ”を意識してアウトプット。天才は翻訳が仕事。",
        "tochigi": [
            ("宇都宮・大谷資料館", "https://ja.wikipedia.org/wiki/%E5%A4%A7%E8%B0%B7%E8%B3%87%E6%96%99%E9%A4%A8"),
            ("那須高原展望", "https://ja.wikipedia.org/wiki/%E9%82%A3%E9%A0%88%E9%AB%98%E5%8E%9F"),
        ],
        "kanto": [
            ("上野・国立科学博物館", "https://ja.wikipedia.org/wiki/%E5%9B%BD%E7%AB%8B%E7%A7%91%E5%AD%A6%E5%8D%9A%E7%89%A9%E9%A4%A8"),
            ("秋葉原・電気街", "https://ja.wikipedia.org/wiki/%E7%A7%8B%E8%91%89%E5%8E%9F"),
        ],
        "japan": [
            ("名古屋・リニア鉄道館", "https://ja.wikipedia.org/wiki/%E9%89%84%E9%81%93%E9%81%BA%E7%94%A3"),
            ("大阪・カップヌードルミュージアム(池田)", "https://ja.wikipedia.org/wiki/%E3%82%AB%E3%83%83%E3%83%97%E3%83%8C%E3%83%BC%E3%83%89%E3%83%AB%E3%83%9F%E3%83%A5%E3%83%BC%E3%82%B8%E3%82%A2%E3%83%A0"),
        ],
    },
    "ESTP": {
        "desc": "ノリと瞬発力の生き物。考える前に動き、振り返りは明日。勢いの天才、継続の初心者。",
        "spirit": "現場と体感。生で世界を掴むタイプ。",
        "diss": "ブレーキないと事故るよ？楽しいは正義だけど、明日の自分も守って。",
        "advice": "“続ける工夫”を1つだけ。仕組み化すれば無敵化。",
        "tochigi": [
            ("ツインリンクもてぎ", "https://ja.wikipedia.org/wiki/%E3%83%A2%E3%83%93%E3%83%AA%E3%83%86%E3%82%A3%E3%83%A2%E3%83%BC%E3%82%BF%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF_%E3%83%84%E3%82%A4%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF%E3%82%82%E3%81%A6%E3%81%8E"),
            ("宇都宮・オリオン通り", "https://ja.wikipedia.org/wiki/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3%E9%80%9A%E3%82%8A"),
        ],
        "kanto": [
            ("渋谷スクランブル", "https://ja.wikipedia.org/wiki/%E6%B8%8B%E8%B0%B7%E9%A7%85"),
            ("お台場エリア", "https://ja.wikipedia.org/wiki/%E3%81%8A%E5%8F%B0%E5%A0%B4"),
        ],
        "japan": [
            ("大阪・道頓堀", "https://ja.wikipedia.org/wiki/%E9%81%93%E9%A0%93%E5%A0%80"),
            ("福岡・中洲屋台", "https://ja.wikipedia.org/wiki/%E4%B8%AD%E6%B4%B2_(%E7%A6%8F%E5%B2%A1%E5%B8%82)"),
        ],
    },
    "ESFP": {
        "desc": "太陽系ムードメーカー。みんな楽しい、でもあなたが一番疲れてない？",
        "spirit": "感性と社交。今ここを輝かせる天才。",
        "diss": "“楽しい”のために自分をすり減らすのは違う。素の弱さも見せてOK。",
        "advice": "“休む予定”を先に取って。笑顔の質が上がるよ。",
        "tochigi": [
            ("那須どうぶつ王国", "https://ja.wikipedia.org/wiki/%E3%81%AA%E3%81%99%E3%81%A9%E3%81%86%E3%81%B6%E3%81%A4%E7%8E%8B%E5%9B%BD"),
            ("佐野プレミアムアウトレット", "https://ja.wikipedia.org/wiki/%E3%83%97%E3%83%AC%E3%83%9F%E3%82%A2%E3%83%A0%E3%83%BB%E3%82%A2%E3%82%A6%E3%83%88%E3%83%AC%E3%83%83%E3%83%88"),
        ],
        "kanto": [
            ("横浜・みなとみらい", "https://ja.wikipedia.org/wiki/%E3%81%BF%E3%81%AA%E3%81%A8%E3%81%BF%E3%82%89%E3%81%84"),
            ("原宿・表参道", "https://ja.wikipedia.org/wiki/%E8%A1%A8%E5%8F%82%E9%81%93"),
        ],
        "japan": [
            ("沖縄・国際通り", "https://ja.wikipedia.org/wiki/%E5%9B%BD%E9%9A%9B%E9%80%9A%E3%82%8A"),
            ("札幌・大通公園", "https://ja.wikipedia.org/wiki/%E5%A4%A7%E9%80%9A%E5%85%AC%E5%9C%92"),
        ],
    },
    "ENFP": {
        "desc": "自由と刺激に全振り。アイデアは神速、飽きるのも神速。始める天才、続ける初心者。",
        "spirit": "創造と共感。世界を面白く塗り替える火花。",
        "diss": "“やりたい”に“やりきる”を1個だけ足そう。世界変わるよ。",
        "advice": "1日5分の継続を設計。習慣は翼になる。",
        "tochigi": [
            ("那須ハイランドパーク", "https://ja.wikipedia.org/wiki/%E9%82%A3%E9%A0%88%E3%83%8F%E3%82%A4%E3%83%A9%E3%83%B3%E3%83%89%E3%83%91%E3%83%BC%E3%82%AF"),
            ("宇都宮・餃子通り周辺で食べ歩き", "https://ja.wikipedia.org/wiki/%E5%AE%87%E9%83%BD%E5%AE%AE%E9%A4%83%E5%AD%90"),
        ],
        "kanto": [
            ("下北沢カフェ散策", "https://ja.wikipedia.org/wiki/%E4%B8%8B%E5%8C%97%E6%B2%A2"),
            ("浅草食べ歩き", "https://ja.wikipedia.org/wiki/%E6%B7%B1%E5%B7%9D%E5%8C%BA"),
        ],
        "japan": [
            ("京都・祇園", "https://ja.wikipedia.org/wiki/%E7%A5%87%E5%9C%92"),
            ("福岡・糸島", "https://ja.wikipedia.org/wiki/%E7%B3%B8%E5%B3%B6%E5%B8%82"),
        ],
    },
    "ENTP": {
        "desc": "口が立つ議論魔。勝ち負けより論破の快感を求めがち。楽しいけど敵も作る。",
        "spirit": "発想と反転。退屈の天敵、ルールの再発明家。",
        "diss": "聞く力が最強の武器。相手の土俵で勝とうぜ？",
        "advice": "“相手の要約”を先に。信頼が先に貯まる。",
        "tochigi": [
            ("とちぎ蔵の街", "https://ja.wikipedia.org/wiki/%E6%A8%AA%E5%B1%B1%E5%B8%82"),
            ("宇都宮・餃子通り", "https://ja.wikipedia.org/wiki/%E5%AE%87%E9%83%BD%E5%AE%AE%E9%A4%83%E5%AD%90"),
        ],
        "kanto": [
            ("秋葉原・メイド喫茶界隈", "https://ja.wikipedia.org/wiki/%E7%A7%8B%E8%91%89%E5%8E%9F"),
            ("渋谷PARCO", "https://ja.wikipedia.org/wiki/%E6%B8%8B%E8%B0%B7%E5%8C%BA"),
        ],
        "japan": [
            ("大阪・心斎橋", "https://ja.wikipedia.org/wiki/%E5%BF%83%E6%96%8E%E6%A9%8B"),
            ("名古屋・大須商店街", "https://ja.wikipedia.org/wiki/%E5%A4%A7%E9%A0%88"),
        ],
    },
    "ESTJ": {
        "desc": "現場の指揮官。正しさと秩序で世界を前に進める。ただ“上から目線”で損しがち。",
        "spirit": "責任と遂行。ルールと仕組みの番人。",
        "diss": "正しいだけじゃ、人は動かない。温度差を埋めるのがリーダーの腕。",
        "advice": "“ありがとう”の回数を増やす。それが最強の統率力。",
        "tochigi": [
            ("日光・二荒山神社", "https://ja.wikipedia.org/wiki/%E4%BA%8C%E8%8D%92%E5%B1%B1%E7%A5%9E%E7%A4%BE"),
            ("宇都宮・インターパーク", "https://ja.wikipedia.org/wiki/%E5%AE%87%E9%83%BD%E5%AE%AE%E5%B8%82"),
        ],
        "kanto": [
            ("丸の内エリア", "https://ja.wikipedia.org/wiki/%E4%B8%B8%E3%81%AE%E5%86%85"),
            ("東京タワー", "https://ja.wikipedia.org/wiki/%E6%9D%B1%E4%BA%AC%E3%82%BF%E3%83%AF%E3%83%BC"),
        ],
        "japan": [
            ("名古屋・久屋大通公園周辺", "https://ja.wikipedia.org/wiki/%E4%B9%85%E5%B1%8B%E5%A4%A7%E9%80%9A"),
            ("福岡・天神", "https://ja.wikipedia.org/wiki/%E5%A4%A9%E7%A5%9E_(%E7%A6%8F%E5%B2%A1%E5%B8%82)"),
        ],
    },
    "ESFJ": {
        "desc": "気配り王/女王。みんなのために走り回り、気づけば自分がガス欠。",
        "spirit": "協調と面倒見。場を整えて笑顔を増やす人。",
        "diss": "“いい人”は最強だけど、限界はある。あなたの笑顔も守って。",
        "advice": "“自分の予定”を先に入れて死守。余力で全部うまくいく。",
        "tochigi": [
            ("那須ガーデンアウトレット", "https://ja.wikipedia.org/wiki/%E3%82%A2%E3%82%A6%E3%83%88%E3%83%AC%E3%83%83%E3%83%88"),
            ("佐野プレミアムアウトレット", "https://ja.wikipedia.org/wiki/%E3%83%97%E3%83%AC%E3%83%9F%E3%82%A2%E3%83%A0%E3%83%BB%E3%82%A2%E3%82%A6%E3%83%88%E3%83%AC%E3%83%83%E3%83%88"),
        ],
        "kanto": [
            ("表参道ヒルズ", "https://ja.wikipedia.org/wiki/%E8%A1%A8%E5%8F%82%E9%81%93"),
            ("東京ミッドタウン", "https://ja.wikipedia.org/wiki/%E6%9D%B1%E4%BA%AC%E3%83%9F%E3%83%83%E3%83%89%E3%82%BF%E3%82%A6%E3%83%B3"),
        ],
        "japan": [
            ("大阪・梅田", "https://ja.wikipedia.org/wiki/%E6%9D%BE%E3%83%B6%E5%B4%8E%E5%8C%BA"),
            ("札幌・赤れんが庁舎", "https://ja.wikipedia.org/wiki/%E5%8C%97%E6%B5%B7%E9%81%93%E5%BA%81%E6%95%B4%E5%BD%A2%E8%A1%8C%E5%BB%BA"),
        ],
    },
    "ENFJ": {
        "desc": "カリスマな導き手。みんなの幸せを背負って疲れやすい。優しさが重荷になる天才。",
        "spirit": "共感と鼓舞。人の可能性を開く指揮者。",
        "diss": "“救う対象”に自分を含めてない。まず自分をリードして。",
        "advice": "頼られる前に頼る練習。強さは分かち合うほど強くなる。",
        "tochigi": [
            ("宇都宮・ライトキューブ", "https://ja.wikipedia.org/wiki/%E5%AE%87%E9%83%BD%E5%AE%AE%E9%A7%85"),
            ("白鷗大学周辺（学園通り）", "https://ja.wikipedia.org/wiki/%E7%99%BD%E9%B7%97%E5%A4%A7%E5%AD%A6"),
        ],
        "kanto": [
            ("六本木ヒルズ展望台", "https://ja.wikipedia.org/wiki/%E5%85%AD%E6%9C%AC%E6%9C%A8"),
            ("横浜ランドマークタワー", "https://ja.wikipedia.org/wiki/%E3%83%A9%E3%83%B3%E3%83%89%E3%83%9E%E3%83%BC%E3%82%AF%E3%82%BF%E3%83%AF%E3%83%BC"),
        ],
        "japan": [
            ("東京スカイツリー", "https://ja.wikipedia.org/wiki/%E6%9D%B1%E4%BA%AC%E3%82%B9%E3%82%AB%E3%82%A4%E3%83%84%E3%83%AA%E3%83%BC"),
            ("神戸・北野異人館", "https://ja.wikipedia.org/wiki/%E5%8C%97%E9%87%8E_(%E7%A5%9E%E6%88%B8%E5%B8%82)"),
        ],
    },
    "ENTJ": {
        "desc": "目的達成の覇王。速断・号令・勝利。副作用として“圧”が強め。",
        "spirit": "構想と統率。困難を並べ替えて進路にする人。",
        "diss": "“勝利”の定義に他人の幸福を入れ忘れてない？",
        "advice": "チームの“花丸”を増やして。成果もスピードも上がる。",
        "tochigi": [
            ("日光・霧降高原", "https://ja.wikipedia.org/wiki/%E9%9C%A7%E9%99%8D%E9%AB%98%E5%8E%9F"),
            ("宇都宮・オリオン通り", "https://ja.wikipedia.org/wiki/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3%E9%80%9A%E3%82%8A"),
        ],
        "kanto": [
            ("虎ノ門ヒルズ", "https://ja.wikipedia.org/wiki/%E8%99%8E%E3%83%8E%E9%96%80"),
            ("渋谷ストリーム", "https://ja.wikipedia.org/wiki/%E6%B8%8B%E8%B0%B7%E5%8C%BA"),
        ],
        "japan": [
            ("東京駅グランルーフ", "https://ja.wikipedia.org/wiki/%E6%9D%B1%E4%BA%AC%E9%A7%85"),
            ("大阪・中之島公会堂", "https://ja.wikipedia.org/wiki/%E4%B8%AD%E4%B9%8B%E5%B3%B6"),
        ],
    },
}

# ----------------------------
# 診断実行
# ----------------------------
if st.session_state.finished:
    mbti, raw = compute_mbti(st.session_state.answers)
    st.session_state.mbti = mbti

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown(f"<div class='result-title'>🌟 あなたのタイプ：{mbti}</div>", unsafe_allow_html=True)

    data = RESULTS.get(mbti, RESULTS["INFP"])  # 予備

    st.markdown(f"**😈 毒舌コメント**<br>{data['desc']}<br><span class='small'>{data['diss']}</span>", unsafe_allow_html=True)
    st.markdown(f"**🧩 性格まとめ**<br>{data['spirit']}", unsafe_allow_html=True)
    st.markdown(f"**💡 アドバイス**<br>{data['advice']}", unsafe_allow_html=True)
    st.markdown("<hr class='pink'/>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("### 🌸 栃木おすすめ")
        st.markdown("<div class='link-list'>", unsafe_allow_html=True)
        for name, url in data["tochigi"]:
            st.markdown(f"- <a href='{url}' target='_blank'>{name}</a>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    with c2:
        st.markdown("### 🗾 関東おすすめ")
        st.markdown("<div class='link-list'>", unsafe_allow_html=True)
        for name, url in data["kanto"]:
            st.markdown(f"- <a href='{url}' target='_blank'>{name}</a>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    with c3:
        st.markdown("### 🌏 全国おすすめ")
        st.markdown("<div class='link-list'>", unsafe_allow_html=True)
        for name, url in data["japan"]:
            st.markdown(f"- <a href='{url}' target='_blank'>{name}</a>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    b1, b2 = st.columns(2)
    with b1:
        if st.button("🔁 もう一度診断する", use_container_width=True):
            # まっさらに
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.experimental_rerun()
    with b2:
        st.download_button("📥 あなたの結果をテキスト保存", data=(
            f"MBTI: {mbti}\n\n"
            f"[毒舌] {data['desc']}\n[diss] {data['diss']}\n"
            f"[性格] {data['spirit']}\n[アドバイス] {data['advice']}\n"
        ), file_name=f"mbti_{mbti}.txt", mime="text/plain", use_container_width=True)

else:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("## ✨ 遊び方", unsafe_allow_html=True)
    st.markdown("""
- 50問を**5段階**で答えてね（スクロールじゃなく**次へ/戻る**で進む形式）
- 最後に**診断する**ボタン → あなたのタイプ＋毒舌＋旅スポットが出るよ
- スポット名は**クリックでHP/解説へジャンプ**（栃木／関東／全国）
""")
    st.markdown("</div>", unsafe_allow_html=True)
