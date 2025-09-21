"""
チャンネルタイプ確認用スクリプト
現在の設定状況を詳しく確認します
"""
import os
from dotenv import load_dotenv

def check_channel_setup():
    """チャンネル設定状況を確認"""
    
    load_dotenv()
    
    print("🔍 LINEチャンネル設定確認")
    print("=" * 50)
    
    # 設定値を確認
    channel_access_token = os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
    
    if not channel_access_token:
        print("❌ LINE_CHANNEL_ACCESS_TOKENが設定されていません")
        print("config.envファイルで設定してください")
        return
    
    print("✅ Channel Access Token: 設定済み")
    print(f"   トークン: {channel_access_token[:20]}...")
    
    # トークンの形式を確認
    if channel_access_token.startswith('otm'):
        print("✅ トークン形式: 正しい（Messaging API用）")
    else:
        print("⚠️  トークン形式: 確認が必要")
    
    print("\n📋 次の確認手順:")
    print("1. LINE Developers Consoleにアクセス")
    print("2. 作成したチャンネルを確認")
    print("3. チャンネルタイプが 'Messaging API' か確認")
    print("4. チャンネル設定が完了しているか確認")
    
    print("\n🔧 問題がある場合の対処法:")
    print("- チャンネルタイプが間違っている → 正しいチャンネルを作成")
    print("- 設定が不完全 → チャンネル設定を完了")
    print("- 権限がない → 管理者権限でログイン")
    print("- ブラウザの問題 → キャッシュをクリア、別ブラウザで試す")

if __name__ == "__main__":
    check_channel_setup()
