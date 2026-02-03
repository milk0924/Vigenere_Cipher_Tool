import string
import gradio as gr

# アルファベット設定
alphabet = list(string.ascii_lowercase)
length = len(alphabet)

# ビジュネル方陣の生成
def row(start_alphabet):
    row_list = []
    start_index = alphabet.index(start_alphabet)
    for i in range(length):
        index = (start_index + i) % length
        row_list.append(alphabet[index])
    return row_list

vigenere_square = [row(ch) for ch in alphabet]

# 暗号化関数
def encrypt(plaintext, key):
    plaintext = list(plaintext.lower())
    key = list(key.lower())

    key_index = [alphabet.index(i) for i in key]
    key_li = [key_index[i % len(key_index)] for i in range(len(plaintext))]

    plaintext_li = []
    for i in plaintext:
        if i in alphabet:
            plaintext_li.append(alphabet.index(i))
        else:
            plaintext_li.append(i)

    encrypted_words = []
    for i in range(len(plaintext_li)):
        if isinstance(plaintext_li[i], int):
            encrypted_word = (vigenere_square[plaintext_li[i]])[key_li[i]]
            encrypted_words.append(encrypted_word)
        else:
            encrypted_words.append(plaintext_li[i])

    return ''.join(encrypted_words)

# 復号化関数
def decrypt(ciphertext, key):
    ciphertext = list(ciphertext.lower())
    key = list(key.lower())

    key_index = [alphabet.index(i) for i in key]
    key_li = [key_index[i % len(key_index)] for i in range(len(ciphertext))]

    decrypted_words = []
    for i in range(len(ciphertext)):
        if ciphertext[i] in alphabet:
            decrypted_word = alphabet[(vigenere_square[key_li[i]]).index(ciphertext[i])]
            decrypted_words.append(decrypted_word)
        else:
            decrypted_words.append(ciphertext[i])

    return ''.join(decrypted_words)

# Gradioインターフェース用の関数
def process(mode, text, key):
    if mode == "暗号化":
        return encrypt(text, key)
    elif mode == "復号化":
        return decrypt(text, key)
    else:
        return "モードが正しくありません"

# Gradio UIの構築
app = gr.Interface(
    fn=process,
    inputs=[
        gr.Radio(choices=["暗号化", "復号化"], label="モードを選択"),
        gr.Textbox(label="入力テキスト"),
        gr.Textbox(label="鍵（英字のみ）")
    ],
    outputs=gr.Textbox(label="結果"),
    title="ビジュネル暗号"
)

app.launch()
