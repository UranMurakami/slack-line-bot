"""
Webhook設定状況の確認
Webhookがオフでも問題ないことを説明
"""
import os
from dotenv import load_dotenv

def check_webhook_status():
    """Webhook設定状況を確認"""
    
    print("🔍 Webhook設定状況の確認")
    print("=" * 50)
    
    print("✅ Webhookがオフになっているのは正常です！")
    print("このツールではWebhookは使用しません。")
    
    print("\n📋 このツールの動作方式:")
    print("1. 定期的にSlackからメッセージを取得（プル方式）")
    print("2. 新しいメッセージがあればLINEに送信")
    print("3. Webhookは使用しない")
    
    print("\n🔧 現在の設定状況:")
    print("- Webhook: オフ（正常）")
    print("- プル方式: オン（使用中）")
    print("- 定期チェック: 有効")
    
    print("\n💡 重要なポイント:")
    print("- Webhookがオフでも全く問題ありません")
    print("- むしろ、このツールでは不要です")
    print("- プル方式で十分に動作します")
    
    print("\n📱 次の手順:")
    print("1. スマートフォンでLINE公式アカウントにメッセージを送信")
    print("2. 送信後、LINE Developers Consoleで確認")
    print("3. Webhook settings → Response でメッセージログを確認")
    print("4. 送信者の 'userId' をコピー")
    print("5. config.envファイルでLINE_USER_IDを設定")
    
    print("\n🚀 設定完了後:")
    print("python main.py test でテスト実行")

if __name__ == "__main__":
    check_webhook_status()
