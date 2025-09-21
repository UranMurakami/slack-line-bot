#!/usr/bin/env python3
"""
ユーザー名表示のテストスクリプト
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import Config
from slack_client import SlackClient

def test_user_names():
    """ユーザー名表示をテスト"""
    print("🧪 ユーザー名表示テスト")
    print("=" * 50)
    
    # 設定を読み込み
    config = Config()
    
    # Slackクライアントを初期化
    slack_client = SlackClient(config.slack_bot_token)
    
    print("🔍 最新のメッセージを取得中...")
    
    # 最新のメッセージを取得
    messages = slack_client.get_latest_messages(
        config.slack_channel_id,
        5  # 5件取得
    )
    
    if messages:
        print(f"✅ {len(messages)}件のメッセージを取得")
        print()
        
        for i, message in enumerate(messages, 1):
            user_id = message.get('user', '不明')
            text = message.get('text', '')[:50] + "..." if len(message.get('text', '')) > 50 else message.get('text', '')
            timestamp = message.get('timestamp', '')
            
            # 実際のユーザー名を取得
            user_name = slack_client.get_user_info(user_id)
            
            print(f"{i}. 👤 {user_name} ({user_id})")
            print(f"   ⏰ {timestamp}")
            print(f"   💬 {text}")
            print()
    else:
        print("❌ メッセージを取得できませんでした")
    
    print("✅ ユーザー名表示テスト完了")

if __name__ == "__main__":
    test_user_names()
