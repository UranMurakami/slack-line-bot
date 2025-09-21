#!/usr/bin/env python3
"""
80文字基準のAI要約機能をテストするスクリプト
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import Config
from notification_manager import NotificationManager
from slack_client import SlackClient
from line_client import LineClient

def test_80char_logic():
    """80文字基準のロジックをテスト"""
    print("🧪 80文字基準のAI要約機能テスト")
    print("=" * 50)
    
    # 設定を読み込み
    config = Config()
    
    # クライアントを初期化
    slack_client = SlackClient(config.slack_bot_token)
    line_client = LineClient(config.line_channel_access_token)
    
    # 通知管理クラスを初期化
    notification_manager = NotificationManager(config, slack_client, line_client)
    
    # テスト用のメッセージデータを作成
    test_messages = [
        {
            'ts': '1234567890.123',
            'user': 'U1234567890',
            'text': 'おはよう',  # 短いメッセージ（80文字未満）
            'timestamp': '2025-09-15 18:49:31'
        },
        {
            'ts': '1234567891.123',
            'user': 'U1234567891',
            'text': '【業務連絡】明日の定例会議は10時より第2会議室にて実施します。資料は事前に配布済みですので、各自必ず内容を確認し、質問や意見を整理のうえご参加ください。また、会議資料の準備もお願いします。',  # 長いメッセージ（80文字以上）
            'timestamp': '2025-09-15 18:50:15'
        },
        {
            'ts': '1234567892.123',
            'user': 'U1234567892',
            'text': 'こんばんは',  # 短いメッセージ（80文字未満）
            'timestamp': '2025-09-15 18:54:31'
        }
    ]
    
    print("📝 テストメッセージ:")
    for i, msg in enumerate(test_messages, 1):
        text_len = len(msg['text'])
        print(f"  {i}. {msg['user']}: {msg['text'][:50]}{'...' if len(msg['text']) > 50 else ''} ({text_len}文字)")
    
    print("\n🔍 80文字基準での分類:")
    
    # 80文字以上のメッセージと80文字未満のメッセージを分離
    long_messages = [msg for msg in test_messages if len(msg['text']) >= 80]
    short_messages = [msg for msg in test_messages if len(msg['text']) < 80]
    
    print(f"  📏 80文字以上のメッセージ: {len(long_messages)}件")
    for msg in long_messages:
        print(f"    - {msg['user']}: {len(msg['text'])}文字")
    
    print(f"  📝 80文字未満のメッセージ: {len(short_messages)}件")
    for msg in short_messages:
        print(f"    - {msg['user']}: {len(msg['text'])}文字")
    
    print("\n🤖 AI要約機能の状態:")
    if notification_manager.ai_summarizer:
        print("  ✅ AI要約機能が有効")
        print(f"  📊 モデル: {config.ai_model}")
        
        # AI要約のテスト（80文字以上のメッセージのみ）
        if long_messages:
            print(f"\n🧪 AI要約テスト（{len(long_messages)}件の長いメッセージ）:")
            try:
                ai_summary = notification_manager.ai_summarizer.summarize_messages(long_messages)
                print(f"  📝 要約結果:\n{ai_summary}")
            except Exception as e:
                print(f"  ❌ AI要約エラー: {str(e)}")
        else:
            print("  ⚠️ 80文字以上のメッセージがないため、AI要約は実行されません")
    else:
        print("  ❌ AI要約機能が無効")
        print("  💡 config.envでUSE_AI_SUMMARY=trueとOPENAI_API_KEYを設定してください")
    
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
    
    if short_messages:
        print(f"📝 短いメッセージ（{len(short_messages)}件）:")
        for message in short_messages:
            user = notification_manager._clean_user_id(message.get('user', '不明'))
            text = notification_manager._clean_message_text(message.get('text', ''))
            print(f"👤 {user}: {text}")
    
    print("\n✅ テスト完了")

if __name__ == "__main__":
    test_80char_logic()
