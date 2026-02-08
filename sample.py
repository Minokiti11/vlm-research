from SoccerNet.Downloader import SoccerNetDownloader
import os
import time

SN_DIR = os.path.join("data", "SoccerNet")

downloader = SoccerNetDownloader(LocalDirectory=SN_DIR)

def log_step(message: str) -> None:
	timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
	print(f"[{timestamp}] {message}")

# log_step("Start: download labels (Labels-v2.json)")
# start_time = time.perf_counter()

# 1) まずラベル（どの試合があるか、イベント時刻など）
# downloader.downloadGames(files=["Labels-v2.json"], split=["train", "valid", "test"])

# elapsed = time.perf_counter() - start_time
# log_step(f"Done: download labels (elapsed {elapsed:.1f}s)")

log_step("Start: download spotting-2023 data task")
start_time = time.perf_counter()

# 2) Action and replay Images（静止画データ）
#   研究の導入実験として、これを「クリップの代表フレーム」として使うのが速いです。
#   ※ SoccerNetの"Data"ページにある「Action and replay Images」に相当
#   pipの機能としては downloadDataTask を使うのが簡単です（2023タスク等）
downloader.downloadDataTask(task="spotting-2023", split=["train", "valid", "test"])

elapsed = time.perf_counter() - start_time
log_step(f"Done: download spotting-2023 (elapsed {elapsed:.1f}s)")

log_step(f"All done. Data saved to: {SN_DIR}")