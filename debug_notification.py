"""
通知問題の診断スクリプト
SlackメッセージがLINEに送信されない問題を調査
"""
from slack_client import SlackClient
from line_client import LineClient
from dotenv import load_dotenv
import os
import time

def debug_notification():
    """通知問題を診断"""
    
    print("🔍 通知問題の診断")
    print("=" * 50)
    
    # 設定を読み込み
    load_dotenv('config.env')
    
    bot_token = os.getenv('SLACK_BOT_TOKEN')
    channel_id = os.getenv('SLACK_CHANNEL_ID')
    line_token = os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
    line_user_id = os.getenv('LINE_USER_ID')
    
    print(f"Slack Bot Token: {bot_token[:20]}...")
    print(f"Slack Channel ID: {channel_id}")
    print(f"LINE User ID: {line_user_id}")
    print()
    
    # Slackクライアントを初期化
    slack_client = SlackClient(bot_token)
    
    # LINEクライアントを初期化
    line_client = LineClient(line_token)
    
    # 1. Slack接続テスト
    print("1. Slack接続テスト...")
    if slack_client.test_connection():
        print("✅ Slack接続成功")
    else:
        print("❌ Slack接続失敗")
        return
    
    # 2. LINE接続テスト
    print("\n2. LINE接続テスト...")
    if line_client.test_connection():
        print("✅ LINE接続成功")
    else:
        print("❌ LINE接続失敗")
        return
    
    # 3. 最新メッセージの取得テスト
    print("\n3. 最新メッセージの取得テスト...")
    try:
        messages = slack_client.get_latest_messages(channel_id, 5)
        print(f"✅ メッセージ取得成功: {len(messages)}件")
        
        if messages:
            print("最新のメッセージ:")
            for i, msg in enumerate(messages[:3], 1):
                user = msg.get('user', '不明')
                text = msg.get('text', '')[:50]
                timestamp = msg.get('timestamp', '')
                print(f"  {i}. [{timestamp}] {user}: {text}")
        else:
            print("⚠️  メッセージが見つかりません")
            
    except Exception as e:
        print(f"❌ メッセージ取得エラー: {str(e)}")
        return
    
    # 4. LINE送信テスト
    print("\n4. LINE送信テスト...")
    test_message = f"🧪 診断テスト - {time.strftime('%H:%M:%S')}"
    if line_client.send_message(line_user_id, test_message):
        print("✅ LINE送信成功")
    else:
        print("❌ LINE送信失敗")
        return
    
    # 5. 即通知モードの動作テスト
    print("\n5. 即通知モードの動作テスト...")
    print("新しいメッセージをチェック中...")
    
    try:
        # 最新のメッセージを取得
        new_messages = slack_client.get_latest_messages(channel_id, 1)
        
        if new_messages:
            message = new_messages[0]
            user = message.get('user', '不明')
            text = message.get('text', '')
            timestamp = message.get('timestamp', '')
            
            # メッセージをLINEに送信
            formatted_message = f"📢 Slack通知\n\n👤 {user}\n⏰ {timestamp}\n\n💬 {text}"
            
            if line_client.send_message(line_user_id, formatted_message):
                print("✅ 即通知テスト成功")
                print(f"送信内容: {text[:30]}...")
            else:
                print("❌ 即通知テスト失敗")
        else:
            print("⚠️  新しいメッセージが見つかりません")
            
    except Exception as e:
        print(f"❌ 即通知テストエラー: {str(e)}")
    
    print("\n💡 診断結果:")
    print("- すべてのテストが成功した場合、アプリケーションは正常に動作しています")
    print("- 問題がある場合は、具体的なエラーメッセージを確認してください")

if __name__ == "__main__":
    debug_notification()
