"""
ngrok使用方法ガイド
詳細な手順とトラブルシューティング
"""
import os
import subprocess
import sys

def ngrok_usage_guide():
    """ngrok使用方法ガイド"""
    
    print("📚 ngrok使用方法ガイド")
    print("=" * 50)
    
    print("🚀 ステップ1: ngrokのインストール")
    print("1. https://ngrok.com/ にアクセス")
    print("2. 'Sign up' でアカウントを作成（無料）")
    print("3. 'Download' でngrokをダウンロード")
    print("4. 解凍して適切な場所に配置")
    print("5. 環境変数PATHに追加（オプション）")
    
    print("\n🔑 ステップ2: ngrokの認証")
    print("1. ngrokアカウントにログイン")
    print("2. 'Your Authtoken' ページでトークンを取得")
    print("3. コマンドラインで実行:")
    print("   ngrok config add-authtoken YOUR_AUTH_TOKEN")
    
    print("\n🌐 ステップ3: ngrokの起動")
    print("1. 新しいターミナルを開く")
    print("2. 以下のコマンドを実行:")
    print("   ngrok http 8000")
    print("3. 表示されるURL（例: https://abc123.ngrok.io）をコピー")
    
    print("\n📱 ステップ4: LINE Developers Consoleで設定")
    print("1. https://developers.line.biz/console/ にアクセス")
    print("2. 作成したチャンネルをクリック")
    print("3. 'Messaging API' タブをクリック")
    print("4. 'Webhook settings' セクションを探す")
    print("5. 'Webhook URL' にngrokのURLを入力:")
    print("   https://abc123.ngrok.io/webhook")
    print("6. 'Use webhook' をオンにする")
    print("7. 'Verify' ボタンをクリック")
    
    print("\n🧪 ステップ5: テスト")
    print("1. スマートフォンでLINE公式アカウントにメッセージを送信")
    print("2. ローカルサーバーでメッセージを受信")
    print("3. ユーザーIDを確認")
    
    print("\n💡 重要なポイント:")
    print("- ngrokは無料で使用できます")
    print("- ローカルサーバーが必要です")
    print("- Webhookの設定が必要です")
    print("- セキュリティに注意してください")
    
    print("\n🔧 トラブルシューティング:")
    print("- ngrokが起動しない → 認証トークンを確認")
    print("- Webhookが受信されない → URL設定を確認")
    print("- ユーザーIDが取得できない → メッセージ送信を確認")
    
    print("\n📊 便利なコマンド:")
    print("- ngrok http 8000 → ポート8000でトンネル作成")
    print("- ngrok http 8000 --subdomain=myapp → カスタムサブドメイン")
    print("- ngrok http 8000 --region=ap → アジア太平洋リージョン")

if __name__ == "__main__":
    ngrok_usage_guide()
