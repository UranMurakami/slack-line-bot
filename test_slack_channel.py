"""
Slackチャンネル接続テスト
Botがチャンネルに参加しているか確認
"""
from slack_client import SlackClient
from dotenv import load_dotenv時差があります
import os

def test_slack_channel():
    """Slackチャンネル接続をテスト"""
    
    # 設定を読み込み
    load_dotenv('config.env')
    
    bot_token = os.getenv('SLACK_BOT_TOKEN')
    channel_id = os.getenv('SLACK_CHANNEL_ID')
    
    print("🔍 Slackチャンネル接続テスト")
    print("=" * 40)
    print(f"Bot Token: {bot_token[:20]}...")
    print(f"Channel ID: {channel_id}")
    print()
    
    # Slackクライアントを初期化
    client = SlackClient(bot_token)
    
    # 接続テスト
    print("1. Bot接続テスト...")
    if client.test_connection():
        print("✅ Bot接続成功")
    else:
        print("❌ Bot接続失敗")
        return
    
    # チャンネル情報取得テスト
    print("\n2. チャンネル情報取得テスト...")
    try:
        response = client.client.conversations_info(channel=channel_id)
        channel_name = response['channel']['name']
        print(f"✅ チャンネル名: #{channel_name}")
    except Exception as e:
        print(f"❌ チャンネル情報取得エラー: {str(e)}")
        return
    
    # チャンネル履歴取得テスト
    print("\n3. チャンネル履歴取得テスト...")
    try:
        response = client.client.conversations_history(channel=channel_id, limit=1)
        print("✅ チャンネル履歴取得成功")
        print(f"   メッセージ数: {len(response['messages'])}")
    except Exception as e:
        print(f"❌ チャンネル履歴取得エラー: {str(e)}")
        print("\n💡 解決方法:")
        print("1. Botをチャンネルに招待してください")
        print("2. チャンネルで以下のコマンドを実行:")
        print("   /invite @slacklinebot")
        print("3. または、チャンネル設定でBotを追加してください")
        return
    
    print("\n🎉 すべてのテストが成功しました！")
    print("Botは正常にチャンネルに参加しています。")

if __name__ == "__main__":
    test_slack_channel()
