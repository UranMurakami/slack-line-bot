#!/usr/bin/env python3
"""
AI要約での送り主名表示デバッグスクリプト
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import Config
from notification_manager import NotificationManager
from slack_client import SlackClient
from line_client import LineClient

def debug_ai_summary_display():
    """AI要約での送り主名表示をデバッグ"""
    print("🔍 AI要約での送り主名表示デバッグ")
    print("=" * 50)
    
    # 設定を読み込み
    config = Config()
    
    # クライアントを初期化
    slack_client = SlackClient(config.slack_bot_token)
    line_client = LineClient(config.line_channel_access_token)
    
    # 通知管理クラスを初期化
    notification_manager = NotificationManager(config, slack_client, line_client)
    
    print("📋 現在の設定:")
    print(f"  - 通知モード: {config.notification_mode}")
    print(f"  - AI要約: {'有効' if config.use_ai_summary else '無効'}")
    print()
    
    # テスト用のメッセージデータを作成
    test_messages = [
        {
            'ts': '1234567890.123',
            'user': 'U09A5L3SA4X',
            'text': '【業務連絡】明日の定例会議は10時より第2会議室にて実施します。資料は事前に配布済みですので、各自必ず内容を確認し、質問や意見を整理のうえご参加ください。また、会議資料の準備もお願いします。',
            'timestamp': '2025-09-15 18:49:31'
        },
        {
            'ts': '1234567891.123',
            'user': 'U09A5L3SA4X',
            'text': 'お疲れ様です。本日予定していた納品に関して、先方より一部修正の要望が入りました。内容については別途連絡いたしますので、ご確認をお願いします。',
            'timestamp': '2025-09-15 18:50:15'
        },
        {
            'ts': '1234567892.123',
            'user': 'U09A5L3SA4X',
            'text': 'こんばんは',
            'timestamp': '2025-09-15 18:54:31'
        }
    ]
    
    print("📝 テストメッセージ:")
    for i, msg in enumerate(test_messages, 1):
        text_len = len(msg['text'])
        user_name = notification_manager._clean_user_id(msg['user'])
        print(f"  {i}. {user_name}: {msg['text'][:50]}{'...' if len(msg['text']) > 50 else ''} ({text_len}文字)")
    
    print("\n🔍 80文字基準での分類:")
    
    # 80文字以上のメッセージと80文字未満のメッセージを分離
    long_messages = [msg for msg in test_messages if len(msg['text']) >= 80]
    short_messages = [msg for msg in test_messages if len(msg['text']) < 80]
    
    print(f"  📏 80文字以上のメッセージ: {len(long_messages)}件")
    for msg in long_messages:
        user_name = notification_manager._clean_user_id(msg['user'])
        print(f"    - {user_name}: {len(msg['text'])}文字")
    
    print(f"  📝 80文字未満のメッセージ: {len(short_messages)}件")
    for msg in short_messages:
        user_name = notification_manager._clean_user_id(msg['user'])
        print(f"    - {user_name}: {len(msg['text'])}文字")
    
    print("\n📋 まとめ通知の表示例:")
    print("=" * 30)
    
    # 時間範囲を取得
    start_time = test_messages[-1]['timestamp']
    end_time = test_messages[0]['timestamp']
    time_range = f"{start_time}～{end_time}"
    
    print(f"📢 Slack通知まとめ")
    print(f"⏰ {time_range}")
    print("=" * 30)
    print()
    
    if long_messages and notification_manager.ai_summarizer:
        print(f"🤖 AI要約（{len(long_messages)}件の長いメッセージ）:")
        try:
            ai_summary = notification_manager.ai_summarizer.summarize_messages(long_messages)
            print(ai_summary)
        except Exception as e:
            print(f"AI要約エラー: {str(e)}")
        print()
        
        print("📋 要約対象メッセージ:")
        for message in long_messages:
            user = notification_manager._clean_user_id(message.get('user', '不明'))
            text = notification_manager._clean_message_text(message.get('text', ''))
            # 長いメッセージは冒頭部分のみ表示
            if len(text) > 100:
                text = text[:97] + "..."
            print(f"👤 {user}: {text}")
        print()
    
    if short_messages:
        print(f"📝 短いメッセージ（{len(short_messages)}件）:")
        for message in short_messages:
            user = notification_manager._clean_user_id(message.get('user', '不明'))
            text = notification_manager._clean_message_text(message.get('text', ''))
            print(f"👤 {user}: {text}")
    
    print("\n✅ デバッグ完了")

if __name__ == "__main__":
    debug_ai_summary_display()
