#!/usr/bin/env python3
"""
AI要約機能のデバッグスクリプト
メッセージ処理の詳細を確認
"""

import os
import json
from dotenv import load_dotenv
from slack_client import SlackClient
from message_processor import MessageProcessor
from ai_summarizer import AISummarizer

def debug_ai_summary():
    """AI要約機能のデバッグ"""
    print("🔍 AI要約機能デバッグ")
    print("=" * 50)
    
    # 設定読み込み
    load_dotenv('config.env')
    
    # クライアント初期化
    slack_client = SlackClient(os.getenv('SLACK_BOT_TOKEN'))
    ai_summarizer = AISummarizer(os.getenv('OPENAI_API_KEY'))
    message_processor = MessageProcessor(ai_summarizer)
    
    # 通知状態読み込み
    state_file = 'notification_state.json'
    if os.path.exists(state_file):
        with open(state_file, 'r', encoding='utf-8') as f:
            state = json.load(f)
        last_check_time = float(state.get('last_check_time', 0))
        sent_messages = set(state.get('sent_messages', []))
        print(f"📊 最終チェック時刻: {last_check_time}")
        print(f"📊 送信済みメッセージ数: {len(sent_messages)}")
        print(f"📊 送信済みメッセージ: {list(sent_messages)[:5]}...")
    else:
        last_check_time = 0
        sent_messages = set()
        print("📊 通知状態ファイルなし")
    
    # Slackメッセージ取得
    print("\n🔍 Slackメッセージ取得中...")
    try:
        messages = slack_client.get_new_messages_since(os.getenv('SLACK_CHANNEL_ID'), str(last_check_time))
        print(f"📊 取得したメッセージ数: {len(messages)}")
        
        if messages:
            print("\n📋 取得したメッセージ:")
            for i, msg in enumerate(messages[:5], 1):
                ts = msg.get('ts', 'N/A')
                user = msg.get('user', 'N/A')
                text = msg.get('text', 'N/A')[:50] + "..." if len(msg.get('text', '')) > 50 else msg.get('text', 'N/A')
                print(f"  {i}. ts={ts}, user={user}, text={text}")
        
        # 重複除外処理のシミュレーション
        print("\n🔍 重複除外処理:")
        new_messages = []
        for message in messages:
            message_id = message.get('ts')
            if message_id and message_id not in sent_messages:
                new_messages.append(message)
                print(f"  ✅ 新しいメッセージ: {message_id}")
            else:
                print(f"  ❌ 重複メッセージ: {message_id}")
        
        print(f"\n📊 新しいメッセージ数: {len(new_messages)}")
        
        # AI要約条件チェック
        print(f"\n🤖 AI要約条件チェック:")
        print(f"  - ai_summarizer存在: {ai_summarizer is not None}")
        print(f"  - 新しいメッセージ数 > 1: {len(new_messages) > 1}")
        print(f"  - AI要約実行条件: {ai_summarizer is not None and len(new_messages) > 1}")
        
        if new_messages:
            print(f"\n📝 メッセージ処理結果:")
            result = message_processor.process_messages(messages)
            print(f"結果の長さ: {len(result)}文字")
            print(f"結果の先頭100文字: {result[:100]}...")
            
            # AI要約が使用されたかチェック
            if "🤖 AI要約通知" in result:
                print("✅ AI要約が使用されました")
            elif "📢 Slack通知まとめ" in result:
                print("⚠️ 従来の要約が使用されました")
            else:
                print("❓ 不明な要約形式")
        
    except Exception as e:
        print(f"❌ エラー: {str(e)}")

if __name__ == "__main__":
    debug_ai_summary()
