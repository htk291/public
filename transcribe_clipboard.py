import whisper
import sys
import pyperclip
from pydub import AudioSegment
import os

# 音声ファイルのパスを引数で指定
if len(sys.argv) < 2:
    print("Usage: python transcribe_clipboard.py <path_to_audio_file>")
    sys.exit(1)

input_path = sys.argv[1]
output_path = "converted_audio.wav"

# M4AをWAVに変換
if input_path.lower().endswith(".m4a"):
    print("🔄 M4A を WAV に変換中...")
    audio = AudioSegment.from_file(input_path, format="m4a")
    audio.export(output_path, format="wav")
    print("✅ 変換完了: converted_audio.wav")
    input_path = output_path

# Whisper モデルの読み込み（mediumを使用）
model = whisper.load_model("small")

# 音声を文字起こし（日本語指定）
print("⏳ 文字起こし中...")
result = model.transcribe(input_path, language="ja")
transcribed_text = result["text"]

# クリップボードにコピー
pyperclip.copy(transcribed_text)
print("✅ 文字起こし完了！クリップボードにコピーしました。")

# テキストファイルに保存
output_text_path = os.path.splitext(input_path)[0] + ".txt"
with open(output_text_path, "w", encoding="utf-8") as f:
    f.write(transcribed_text)
print(f"📄 文字起こし結果を保存しました: {output_text_path}")

# 変換したWAVファイルを削除（元がM4Aの場合）
if input_path == output_path:
    os.remove(output_path)
    print("🗑️ 一時ファイル削除済み。")
œ