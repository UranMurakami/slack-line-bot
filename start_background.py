"""
バックグラウンド実行スクリプト
アプリケーションをバックグラウンドで継続実行
"""
import subprocess
import sys
import os
import time
import signal
from datetime import datetime

def start_background():
    """バックグラウンドでアプリケーションを起動"""
    
    print("🚀 バックグラウンド実行モード")
    print("=" * 40)
    print("アプリケーションをバックグラウンドで起動します")
    print("終了するには Ctrl+C を押してください")
    print()
    
    try:
        # メインアプリケーションを起動
        process = subprocess.Popen(
            [sys.executable, 'main.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        print(f"✅ アプリケーションを起動しました (PID: {process.pid})")
        print("📱 Slackメッセージを監視中...")
        print("⏹️  終了するには Ctrl+C を押してください")
        print()
        
        # プロセスの出力を監視
        while True:
            # プロセスが終了していないかチェック
            if process.poll() is not None:
                print("❌ アプリケーションが予期せず終了しました")
                stdout, stderr = process.communicate()
                if stderr:
                    print(f"エラー出力: {stderr}")
                break
            
            # 出力を読み取り
            try:
                line = process.stdout.readline()
                if line:
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] {line.strip()}")
            except:
                pass
            
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n⏹️  終了中...")
        if 'process' in locals():
            process.terminate()
            process.wait()
        print("✅ アプリケーションを終了しました")
    except Exception as e:
        print(f"❌ エラー: {str(e)}")

if __name__ == "__main__":
    start_background()
