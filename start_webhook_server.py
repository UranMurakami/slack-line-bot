"""
Webhook受信サーバー起動スクリプト
ngrokと組み合わせて自動で起動
"""
import subprocess
import time
import os
import sys
import threading
import requests
from dotenv import load_dotenv

def start_webhook_server():
    """Webhook受信サーバーを起動"""
    print("🚀 Webhook受信サーバーを起動中...")
    
    try:
        # Flaskサーバーを起動
        subprocess.run([sys.executable, 'webhook_server.py'], check=True)
    except KeyboardInterrupt:
        print("\n⏹️  サーバーを停止中...")
    except Exception as e:
        print(f"❌ サーバー起動エラー: {str(e)}")

def check_ngrok_status():
    """ngrokの状態を確認"""
    try:
        response = requests.get('http://localhost:4040/api/tunnels', timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data['tunnels']:
                tunnel = data['tunnels'][0]
                public_url = tunnel['public_url']
                print(f"✅ ngrok URL: {public_url}")
                return public_url
            else:
                print("⚠️  ngrokトンネルが見つかりません")
                return None
        else:
            print("⚠️  ngrokが起動していません")
            return None
    except Exception as e:
        print(f"⚠️  ngrok状態確認エラー: {str(e)}")
        return None

def main():
    """メイン関数"""
    print("🔧 LINE Webhook受信システム")
    print("=" * 50)
    
    # 環境変数を読み込み
    load_dotenv()
    
    print("📋 事前準備:")
    print("1. ngrokをインストール")
    print("2. ngrokアカウントを作成")
    print("3. ngrok認証トークンを設定")
    print("4. 以下のコマンドでngrokを起動:")
    print("   ngrok http 8000")
    print()
    
    # ngrokの状態を確認
    ngrok_url = check_ngrok_status()
    
    if not ngrok_url:
        print("❌ ngrokが起動していません")
        print("以下の手順でngrokを起動してください:")
        print("1. 新しいターミナルを開く")
        print("2. ngrok http 8000 を実行")
        print("3. 表示されるURLをコピー")
        print("4. このスクリプトを再実行")
        return
    
    print(f"✅ ngrok URL: {ngrok_url}")
    print()
    
    print("📱 次の手順:")
    print("1. LINE Developers Consoleにアクセス")
    print("2. 作成したチャンネルをクリック")
    print("3. 'Messaging API' タブをクリック")
    print("4. 'Webhook settings' で以下のURLを設定:")
    print(f"   {ngrok_url}/webhook")
    print("5. 'Use webhook' をオンにする")
    print("6. 'Verify' ボタンをクリック")
    print("7. スマートフォンでLINE公式アカウントにメッセージを送信")
    print()
    
    input("設定完了後、Enterキーを押してサーバーを起動してください...")
    
    # Webhook受信サーバーを起動
    start_webhook_server()

if __name__ == "__main__":
    main()
