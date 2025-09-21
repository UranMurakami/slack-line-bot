"""
ngrokセットアップガイド
ローカルでLINEのWebhook通知を受け取るための手順
"""
import os
import subprocess
import sys

def ngrok_setup_guide():
    """ngrokセットアップガイド"""
    
    print("🚀 ngrokセットアップガイド")
    print("=" * 50)
    
    print("📋 ステップ1: ngrokのインストール")
    print("1. https://ngrok.com/ にアクセス")
    print("2. アカウントを作成（無料）")
    print("3. ダウンロードページでngrokをダウンロード")
    print("4. 解凍して適切な場所に配置")
    
    print("\n📋 ステップ2: ngrokの認証")
    print("1. ngrokアカウントの認証トークンを取得")
    print("2. コマンドラインで実行:")
    print("   ngrok config add-authtoken YOUR_AUTH_TOKEN")
    
    print("\n📋 ステップ3: ngrokの起動")
    print("1. ローカルサーバーを起動（例: ポート8000）")
    print("2. 別のターミナルでngrokを起動:")
    print("   ngrok http 8000")
    print("3. 表示されるURL（例: https://abc123.ngrok.io）をコピー")
    
    print("\n📋 ステップ4: LINE Developers Consoleで設定")
    print("1. LINE Developers Consoleにアクセス")
    print("2. 作成したチャンネルをクリック")
    print("3. 'Messaging API' タブをクリック")
    print("4. 'Webhook settings' でngrokのURLを設定")
    print("5. 'Use webhook' をオンにする")
    print("6. 'Verify' ボタンをクリック")
    
    print("\n📋 ステップ5: テスト")
    print("1. スマートフォンでLINE公式アカウントにメッセージを送信")
    print("2. ローカルサーバーでメッセージを受信")
    print("3. ユーザーIDを確認")
    
    print("\n💡 重要なポイント:")
    print("- ngrokは無料で使用できます")
    print("- ローカルサーバーが必要です")
    print("- Webhookの設定が必要です")
    print("- セキュリティに注意してください")

if __name__ == "__main__":
    ngrok_setup_guide()
