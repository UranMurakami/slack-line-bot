"""
継続実行スクリプト
アプリケーションを継続的に実行し、エラー時に自動再起動
"""
import subprocess
import sys
import time
import os
from datetime import datetime

def run_continuously():
    """アプリケーションを継続実行"""
    
    print("🔄 継続実行モード")
    print("=" * 40)
    print("アプリケーションを継続的に実行します")
    print("エラーが発生した場合は自動で再起動します")
    print("終了するには Ctrl+C を押してください")
    print()
    
    restart_count = 0
    max_restarts = 10  # 最大再起動回数
    
    try:
        while restart_count < max_restarts:
            try:
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] アプリケーションを起動中...")
                
                # メインアプリケーションを実行
                result = subprocess.run([sys.executable, 'main.py'], check=True)
                
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] アプリケーションが正常終了しました")
                break
                
            except subprocess.CalledProcessError as e:
                restart_count += 1
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] アプリケーションがエラーで終了しました (再起動回数: {restart_count})")
                print(f"エラーコード: {e.returncode}")
                
                if restart_count < max_restarts:
                    print(f"5秒後に再起動します...")
                    time.sleep(5)
                else:
                    print(f"最大再起動回数 ({max_restarts}) に達しました")
                    break
                    
            except KeyboardInterrupt:
                print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ユーザーによって停止されました")
                break
                
    except Exception as e:
        print(f"❌ 予期しないエラー: {str(e)}")
    
    print("✅ 継続実行を終了しました")

if __name__ == "__main__":
    run_continuously()
