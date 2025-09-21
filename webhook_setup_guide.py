"""
Webhook設定完了後のユーザーID取得ガイド
Editボタンがある場合の対処法
"""
import os
from dotenv import load_dotenv

def webhook_setup_guide():
    """Webhook設定完了後の手順"""
    
    print("🔧 Webhook設定完了後の手順")
    print("=" * 50)
    
    print("✅ Editボタンが見つかりました！")
    print("これは良い兆候です。設定を完了させましょう。")
    
    print("\n📋 次の手順:")
    print("1. 'Edit' ボタンをクリック")
    print("2. Webhook URLに以下を入力（テスト用）:")
    print("   https://httpbin.org/post")
    print("3. 'Update' または 'Save' ボタンをクリック")
    print("4. 設定が保存される")
    print("5. 'Verify' ボタンが表示される")
    
    print("\n📱 ユーザーID取得:")
    print("1. スマートフォンでLINE公式アカウントにメッセージを送信")
    print("2. 送信後、LINE Developers Consoleで確認")
    print("3. Webhook settings → Response でメッセージログを確認")
    print("4. 送信者の 'userId' をコピー")
    
    print("\n💡 重要なポイント:")
    print("- Webhook URLは一時的な設定です")
    print("- 実際のWebhook機能は使用しません")
    print("- ユーザーIDを取得するためだけの設定です")
    print("- 後で設定を無効化できます")
    
    print("\n🔧 設定が完了したら:")
    print("1. config.envファイルでLINE_USER_IDを設定")
    print("2. python main.py test でテスト実行")
    print("3. 正常に動作することを確認")

if __name__ == "__main__":
    webhook_setup_guide()
